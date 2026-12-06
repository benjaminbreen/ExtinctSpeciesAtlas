"""Check that optional dossier components work with more than one kind of record."""
import copy
from html import escape
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from atlas_data import read
from build_dossier import passage_row
import dossier_evidence as evidence


class EvidenceTests(unittest.TestCase):
    def test_panel_shows_the_translation_and_discloses_the_original(self):
        record = next(r for r in read('passages') if r['id'] == 'sonnerat-bluepigeon')
        excerpt = record['dossier_excerpt']
        preview, original = passage_row(record, {}).split('<details class="passage-original"', 1)
        self.assertIn(f'lang="en">“{escape(excerpt["translation"])}”', preview)
        self.assertIn(excerpt['translation_credit'], preview)
        self.assertIn('Original text · French', original)
        self.assertIn(f'lang="fr">“{escape(excerpt["quote"])}”', original)

    def test_full_extract_marks_the_quoted_words(self):
        record = next(r for r in read('passages') if r['id'] == 'steller-seacow-habits')
        words = record['content']['featured_line']['quote']
        lines = {}
        html = passage_row(record, lines)
        self.assertIn(f'<mark>{escape(words)}</mark>', html)
        for paragraph in record['content']['paragraphs'][1:]:
            self.assertIn(escape(paragraph), html)
        self.assertIn('data-line-crop', html)
        self.assertIn('steller-seacow-habits', lines)
        self.assertNotIn('<details', html)

    def test_translated_extract_marks_both_texts(self):
        record = copy.deepcopy(next(r for r in read('passages') if r['id'] == 'clusius'))
        content = record['content']
        content['highlight'] = {'quote': content['paragraphs'][0][:40], 'translation': content['translation'][0][:40]}
        html = passage_row(record, {})
        main, original = html.split('<details class="passage-original"', 1)
        self.assertIn(f'<mark>{escape(content["translation"][0][:40])}</mark>', main)
        self.assertIn(f'<mark>{escape(content["paragraphs"][0][:40])}</mark>', original)
        self.assertIn('Original text · Latin', original)
        self.assertIn('Strickland', main)

    def test_unannotated_excerpt_keeps_the_transcription_and_edition_link(self):
        record = copy.deepcopy(next(r for r in read('passages') if r['id'] == 'jls-1776'))
        excerpt = record['dossier_excerpt']
        del excerpt['regions']
        del excerpt['scan']
        lines = {}
        html = evidence.comparison([record], lines)
        self.assertIn(excerpt['quote'], html)
        self.assertIn(excerpt['translation'], html)
        self.assertIn(excerpt['credit'], html)
        self.assertIn(excerpt['source_url'], html)
        self.assertNotIn('data-line-id', html)
        self.assertFalse(lines)

    def test_table_uses_the_datasets_fields_and_can_link_an_existing_passage(self):
        rows = [{'id': 'island', 'year': 1800, 'place': 'An island', 'line_id': 'source',
                 'sources': [{'label': 'An account, p. 1', 'url': 'https://example.org/page/1'}]}]
        dataset = {'table': {'rows': 'observations', 'id_prefix': 'observation-', 'columns': [
            {'label': 'Year', 'fields': ['year']}, {'label': 'Locality', 'fields': ['place']}]},
            'observations': rows}
        lines = {'source': {'pages': [{'url': 'https://example.org/page/1'}]}}
        with patch.object(evidence, 'read', return_value=dataset):
            html = evidence.event_table('island-observations', lines, title_id='observations')
        self.assertIn('id="observation-island"', html)
        self.assertIn('Locality', html)
        self.assertIn('An island', html)
        self.assertIn('data-line-id="source"', html)
        self.assertIn('./data/island-observations.json', html)
        self.assertNotIn('Voyage', html)
