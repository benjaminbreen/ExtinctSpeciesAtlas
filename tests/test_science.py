"""Checks for the scientific-studies section of the species pages."""
import copy
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import build_science

STUDY = {
    'id': 'smith-2020-bones', 'authors': ['Ann Smith', 'Bo Jones', 'Cy Lee', 'Di Wu'], 'year': 2020,
    'title': 'Bones of <i>Raphus cucullatus</i>', 'journal': 'Journal', 'volume': '3', 'pages': '1–9',
    'url': 'https://doi.org/10.1/x', 'doi': '10.1/x', 'topic': 'anatomy', 'summary': 'A study.',
    'findings': ['One result.'], 'datasets': [{'label': 'Scans', 'url': 'https://example.org/d', 'repository': 'Repo'}],
}
RECORDS = [{'id': 'herbert', 'catalog': {'sort_author': 'Herbert', 'anchor': 'source-herbert'}}]


def science(*studies):
    return {'dodo': {'searched': '2026-12-07', 'studies': list(studies)}}


def fake_read(studies):
    return lambda name: [] if name == 'passages' else science(*studies)


class ScienceSection(unittest.TestCase):
    def render(self, *studies):
        with patch.object(build_science, 'read', side_effect=fake_read(studies)):
            return build_science.render('dodo', RECORDS)

    def test_renders_study_with_data_and_italic_title(self):
        html = self.render(STUDY)
        self.assertIn('id="study-smith-2020-bones"', html)
        self.assertIn('Bones of <i>Raphus cucullatus</i>', html)
        self.assertIn('Smith et al.', html)
        self.assertIn('>1 dataset<', html)
        self.assertIn('7 Dec 2026', html)
        self.assertIn('Read the paper', html)

    def test_title_markup_other_than_italics_is_escaped(self):
        html = self.render(dict(STUDY, title='<b>Bold</b> claim'))
        self.assertIn('&lt;b&gt;Bold&lt;/b&gt;', html)

    def test_unknown_topic_is_rejected(self):
        with self.assertRaises(ValueError):
            self.render(dict(STUDY, topic='astrology'))

    def test_dataset_needs_a_web_link(self):
        bad = copy.deepcopy(STUDY)
        bad['datasets'][0]['url'] = 'javascript:alert(1)'
        with self.assertRaises(ValueError):
            self.render(bad)

    def test_atlas_passage_links_must_exist(self):
        with self.assertRaises(ValueError):
            self.render(dict(STUDY, historical_sources='Uses accounts.', atlas_passages=['nobody']))
        html = self.render(dict(STUDY, historical_sources='Uses accounts.', atlas_passages=['herbert']))
        self.assertIn('<a href="#source-herbert">Herbert</a>', html)

    def test_headline_replaces_summary_in_collapsed_row(self):
        html = self.render(dict(STUDY, headline='Bones were heavy.'))
        self.assertIn('study-lede-headline">Bones were heavy.<', html)
        self.assertIn('<p class="study-summary">A study.</p>', html)

    def test_later_work_tag_needs_a_known_type_and_a_qualification(self):
        html = self.render(dict(STUDY, qualification='Later disputed.', later_work='disputed'))
        self.assertIn('>Disputed<', html)
        self.assertIn('<strong>Later work</strong>', html)
        with self.assertRaises(ValueError):
            self.render(dict(STUDY, later_work='disputed'))
        with self.assertRaises(ValueError):
            self.render(dict(STUDY, qualification='x', later_work='refuted'))

    def test_year_bars_filter_by_year(self):
        later = dict(STUDY, id='smith-2024-skull', year=2024)
        third = dict(STUDY, id='smith-2024-feet', year=2024)
        html = self.render(STUDY, later, third)
        self.assertIn('aria-label="2024: 2 studies"', html)
        self.assertIn('data-year="2020"', html)
        self.assertEqual(html.count('science-bar-empty'), 3)

    def test_specimens_link_to_studies(self):
        specimen = {'id': 'oxford', 'name': 'Head', 'holder': 'Museum', 'catalogue': 'OUM 1', 'studies': ['smith-2020-bones']}
        block = {'dodo': {'searched': '2026-12-07', 'studies': [STUDY], 'specimens': [specimen]}}
        with patch.object(build_science, 'read', side_effect=lambda name: [] if name == 'passages' else block):
            html = build_science.render('dodo', RECORDS)
        self.assertIn('id="specimen-oxford"', html)
        self.assertIn('<a href="#specimen-oxford">Head, OUM 1</a>', html)
        specimen['studies'] = ['nobody']
        with patch.object(build_science, 'read', side_effect=lambda name: [] if name == 'passages' else block):
            with self.assertRaises(ValueError):
                build_science.render('dodo', RECORDS)

    def test_passage_links_back_to_studies(self):
        study = dict(STUDY, atlas_passages=['herbert'], historical_sources='Uses Herbert.')
        with patch.object(build_science, 'read', side_effect=fake_read([study])):
            html = build_science.passage_studies('dodo', ['herbert'])
            self.assertIn('<a href="#study-smith-2020-bones">Smith et al. 2020</a>', html)
            self.assertEqual(build_science.passage_studies('dodo', ['cauche']), '')

    def test_surname_particles(self):
        self.assertEqual(build_science.short_authors(['Diana Le Duc', 'B C']), 'Le Duc & C')
        self.assertEqual(build_science.surname('Anneke H. van Heteren'), 'van Heteren')

    def test_species_without_studies_has_no_section(self):
        with patch.object(build_science, 'read', return_value={}):
            self.assertEqual(build_science.render('dodo', RECORDS), '')


if __name__ == '__main__':
    unittest.main()
