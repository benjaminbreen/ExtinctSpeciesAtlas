"""Publication checks for data relationships and generated local navigation."""
import copy
import json
import re
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from atlas_data import read, validate, authorities
from build_site import Links, outputs, check_links, species_entry
from build_dossier import related_editions, render as render_dossier


class RecordNavigation(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.tabs = []
        self.panels = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if 'data-source-tab' in attributes:
            self.tabs.append(attributes)
        if 'data-source-panel' in attributes:
            self.panels.append(attributes)


class PublicationTests(unittest.TestCase):
    def setUp(self):
        self.passages = copy.deepcopy(read('passages'))

    def test_duplicate_passage_is_rejected(self):
        self.passages.append(copy.deepcopy(self.passages[0]))
        with self.assertRaisesRegex(ValueError, 'Duplicate passage'):
            validate(passages=self.passages)

    def test_unknown_authority_is_rejected(self):
        self.passages[0]['authority_id'] = 'missing-author'
        with self.assertRaisesRegex(ValueError, 'unknown authority'):
            validate(passages=self.passages)

    def test_catalog_cannot_point_to_wrong_source(self):
        self.passages[0]['catalog']['href'] = './source-newton.html'
        with self.assertRaisesRegex(ValueError, 'links disagree'):
            validate(passages=self.passages)

    def test_broken_annotation_is_rejected(self):
        self.passages[0]['content']['note_targets'][0][1] = 'A phrase absent from this passage'
        with self.assertRaisesRegex(ValueError, 'note target missing'):
            validate(passages=self.passages)

    def test_unknown_source_relationship_is_rejected(self):
        self.passages[0]['research']['relationships'] = [{'type': 'translation_of', 'passage_id': 'missing'}]
        with self.assertRaisesRegex(ValueError, 'invalid related passage'):
            validate(passages=self.passages)

    def test_indexed_reference_does_not_become_full_source_page(self):
        result = outputs()
        for record in self.passages:
            if record['content'] is None:
                self.assertNotIn(f'source-{record["id"]}.html', result)
                home = next(s for s in read('species') if s['id'] == record['species_ids'][0])
                self.assertIn(record['catalog']['href'].replace('&', '&amp;'), result[home['page'] or home['shared_page']])

    def test_authority_lists_cover_each_indexed_passage_once(self):
        self.assertEqual(sum(len(a['works']) for a in authorities()), len(self.passages))

    def test_count_uses_records_and_distinct_places(self):
        auk = next(s for s in read('species') if s['id'] == 'great-auk')
        # Removing a second St Kilda account changes the source count but not the place count.
        reduced = [r for r in self.passages if r['id'] != 'pennant']
        self.assertIn('4 sources · 3 places', species_entry(auk, reduced))

    def test_broken_local_anchor_blocks_publication(self):
        with self.assertRaisesRegex(ValueError, 'missing anchor'):
            check_links({'test.html': '<a href="./index.html#nonexistent-anchor">Broken</a>'})

    def test_seacow_line_links_resolve_to_their_printed_pages(self):
        pages = outputs()
        dossier = pages['seacow.html']
        match = re.search(r'<script id="line-reader-data" type="application/json">(.*?)</script>', dossier)
        lines = json.loads(match[1])
        self.assertEqual(set(re.findall(r'data-line-id="([^"]+)"', dossier)), set(lines))
        self.assertEqual(lines['steller-seacow-capture']['pages'][0]['shortLabel'], 'p. 199')
        self.assertEqual([p['shortLabel'] for p in lines['nordenskiold-seacow']['pages']], ['p. 277', 'p. 278'])
        for record in self.passages:
            if (record['content'] or {}).get('featured_line'):
                self.assertIn(f'data-line-id="{record["id"]}"', pages[record['page']])

    def test_voyages_have_cited_scans_and_credited_translations(self):
        for voyage in read('seacow-voyages')['voyages']:
            with self.subTest(voyage=voyage['id']):
                self.assertTrue(voyage['sources'])
                self.assertTrue(voyage['line']['pages'])
                if voyage['line'].get('translation'):
                    self.assertTrue(voyage['line']['translation_credit'])

    def test_duplicate_html_ids_are_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Duplicate HTML id'):
            check_links({'test.html': '<p id="same"></p><p id="same"></p>'})

    def test_source_index_links_to_its_passages_in_publication_order(self):
        pages = outputs()
        species = read('species')
        for entry in [s for s in species if s.get('dossier')]:
            sid = entry['id']
            with self.subTest(species=sid):
                navigation = RecordNavigation(pages[entry['page']])
                # A page shared by two species lists the passages of both.
                members = {sid} | {s['id'] for s in species if s.get('shared_page') == entry['page']}
                records = [r for r in self.passages if members & set(r['species_ids'])]
                dates = {r['id']: r['catalog']['sort_year'] for r in records}
                for group in read('dossiers/' + sid).get('comparisons', []):
                    dates[group['id']] = dates[group['root']]
                    for edition in related_editions(group['root'], records):
                        del dates[edition['id']]
                keys = [p['id'].removeprefix('dossier-panel-') for p in navigation.panels]
                self.assertCountEqual(keys, dates.keys())
                self.assertEqual([dates[key] for key in keys], sorted(dates.values()))
                self.assertEqual(len(navigation.tabs), len(navigation.panels))
                for tab, panel in zip(navigation.tabs, navigation.panels):
                    self.assertEqual(tab['href'], '#' + panel['id'])
                    self.assertEqual(tab['aria-controls'], panel['id'])
                    self.assertEqual(panel['aria-labelledby'], tab['id'])
                    self.assertNotIn('hidden', panel, 'All passages should be available without JavaScript')

    def test_shared_dossiers_group_editions_and_open_only_requested_material(self):
        pages = outputs()
        sea = pages['seacow.html']
        pigeon = pages['bluepigeon.html']
        self.assertEqual(sea.count('class="compared-passage"'), 3)
        self.assertNotIn('class="compared-passage"', pigeon)
        self.assertNotIn('class="event-table"', pigeon)
        for html in (sea, pigeon):
            self.assertIn('./dossier.css', html)
            # Only cited tables open on arrival; source details and reading stay closed.
            self.assertEqual(re.findall(r'<details id="([^"]+)"[^>]*\bopen\b', html),
                             [t['id'] for t in read('dossiers/' + ('seacow' if html is sea else 'bluepigeon')).get('tables', [])])
        for i in range(4):
            self.assertIn(f'id="source-panel-{i}"', sea)
        for sid in ('seacow', 'bluepigeon'):
            anchors = Links(pages[sid + '.html']).ids
            self.assertTrue({r['id'] for r in self.passages if sid in r['species_ids']} <= anchors)

    def test_scan_column_follows_each_source_on_dossiers_without_a_map(self):
        pages = outputs()
        for sid in ('dodo', 'aurochs', 'solitaire', 'bluebuck'):
            with self.subTest(species=sid):
                html = pages[sid + '.html']
                navigation = RecordNavigation(html)
                figures = re.findall(r'<figure(?: hidden)? class="dossier-scan" data-scan-for="([^"]+)"', html)
                self.assertEqual(figures, [p['id'] for p in navigation.panels])
                self.assertEqual(len(re.findall(r'<figure class="dossier-scan"', html)), 1)
                self.assertNotIn('great-auk.css', html)
                self.assertNotIn('id="places-map"', html)
        self.assertIn('id="images"', pages['dodo.html'])
        # Herbert stays the default source; three 1615 journal entries now precede him.
        self.assertIn('data-default-source="4"', pages['dodo.html'])

    def test_minimal_dossier_publishes_a_single_external_reference(self):
        species = next(s for s in read('species') if s['id'] == 'silphium')
        record = next(r for r in self.passages if r['id'] == 'silphium-hippocratic')
        config = {'description': 'An aromatic plant of Cyrenaica.', 'place': 'Cyrenaica',
                  'status': {'href': '#' + record['id'], 'label': 'Identity unresolved'}}
        with patch('build_dossier.read', side_effect=lambda key: config if key == 'dossiers/silphium' else read(key)):
            html = render_dossier(species, [record])
        navigation = RecordNavigation(html)
        self.assertEqual(len(navigation.tabs), 1)
        self.assertEqual(len(navigation.panels), 1)
        self.assertEqual(navigation.tabs[0]['href'], '#' + navigation.panels[0]['id'])
        self.assertIn(record['authority_work']['label'], html)
        self.assertIn(record['catalog']['href'], Links(html).links)
        self.assertNotIn('id="places-map"', html)
        self.assertNotIn('#places-map', Links(html).links)
        self.assertNotIn('class="detail-hero-figure"', html)
        self.assertNotIn('data-line-id=', html)

    def test_comparison_follows_quoted_editions_and_excludes_bibliographic_mentions(self):
        source = next(r for r in self.passages if r['id'] == 'jls-1776')
        indirect = copy.deepcopy(source)
        indirect.update(id='indirect')
        indirect['research']['relationships'] = [{'type': 'copies', 'passage_id': 'coxe-1780'}]
        mention = copy.deepcopy(indirect)
        mention.update(id='mention', content=None)
        del mention['dossier_excerpt']
        another = copy.deepcopy(indirect)
        another.update(id='discussion')
        another['research']['relationships'][0]['type'] = 'discusses'
        ids = {r['id'] for r in related_editions(source['id'], self.passages + [indirect, mention, another])}
        self.assertEqual(ids, {'jls-1776', 'coxe-1780', 'nordenskiold-1881', 'indirect'})

    def test_missing_scan_blocks_publication(self):
        record = next(r for r in self.passages if r['id'] == 'herbert')
        record['content']['scans'][1]['src'] = './assets/missing-page.webp'
        with self.assertRaisesRegex(ValueError, 'missing scan image'):
            validate(passages=self.passages)

    def test_translation_requires_credit(self):
        record = next(r for r in self.passages if r['id'] == 'clusius')
        del record['content']['translation_credit_html']
        with self.assertRaisesRegex(ValueError, 'translation credit required'):
            validate(passages=self.passages)

    def test_reader_omits_absent_notes_and_sets_language(self):
        html = outputs()['source-clusius.html']
        self.assertIn('lang="la"', html)
        self.assertIn('<h2>English</h2>', html)
        self.assertNotIn('href="#notes"', html)
        self.assertNotIn('id="fn-1"', html)

    def test_scan_controls_include_all_recorded_pages(self):
        result = outputs()
        for record in self.passages:
            content = record['content'] or {}
            scans = content.get('scans', [])
            if len(scans) > 1:
                html = result[record['page']]
                for scan in scans:
                    self.assertIn('data-scan-src="' + scan['src'] + '"', html)

    def test_committed_pages_match_build(self):
        root = Path(__file__).resolve().parents[1]
        for name, html in outputs().items():
            with self.subTest(page=name):
                self.assertEqual((root/name).read_text(encoding='utf-8'), html)

    def test_notes_cannot_include_another_species_passage(self):
        notes = copy.deepcopy(read('research-notes'))
        notes[0]['notes'][0]['passage_ids'] = ['pennant-bluebuck']
        with self.assertRaisesRegex(ValueError, 'cross-species'):
            validate(notes=notes)

    def test_notes_require_a_transcription_and_a_scan(self):
        record = next(r for r in self.passages if r['id'] == 'tyssen-warrah')
        record['content']['scans'] = []
        with self.assertRaisesRegex(ValueError, 'require a transcribed passage and scans'):
            validate(passages=self.passages)

    def test_no_reviewer_fields_are_published(self):
        for record in self.passages:
            self.assertNotIn('reviewed_by', record['research'], record['id'])
            self.assertNotIn('reviewed_on', record['research'], record['id'])

    def test_notes_share_passage_text_and_exclude_research_metadata(self):
        from html import escape
        result = outputs()
        for group in read('research-notes'):
            html = result[group['page']]
            for note in group['notes']:
                for pid in note['passage_ids']:
                    record = next(r for r in self.passages if r['id'] == pid)
                    for paragraph in record['content']['paragraphs']:
                        self.assertIn(escape(paragraph), html)
                    self.assertIn(record['page'], html)

    def test_species_without_dossier_can_link_to_notes(self):
        warrah = dict(next(s for s in read('species') if s['id'] == 'warrah'), page=None, status_mode='literal')
        row = species_entry(warrah, self.passages)
        self.assertIn('href="./research-notes-warrah.html"', row)
        self.assertIn('Research notes', row)
        self.assertNotIn('Dossier in preparation', row)

    def test_two_species_can_share_one_dossier_page(self):
        species = {s['id']: s for s in read('species')}
        row = species_entry(species['domed'], self.passages)
        self.assertIn('href="./rodrigues-tortoises.html"', row)
        self.assertNotIn('Research notes', row)
        page = outputs()['rodrigues-tortoises.html']
        self.assertIn('Rodrigues giant tortoises', page)
        self.assertIn('id="dumeril-bibron-1835-peltastes"', page)


if __name__ == '__main__':
    unittest.main()
