"""Check the geographic index and its links into existing species records."""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from atlas_basemap import HEIGHT, WIDTH, project
from atlas_data import read
from build_locator import render

ROOT = Path(__file__).resolve().parents[1]


class LocatorTests(unittest.TestCase):
    def test_all_six_voyages_have_destinations(self):
        config = read('dossiers/seacow')['map']
        linked = {entry['target'] for place in config['places'] for entry in place['entries']}
        dataset = read('seacow-voyages')
        for voyage in dataset['voyages']:
            self.assertIn(dataset['table']['id_prefix'] + voyage['id'], linked)
        for edition in ('jls-1776', 'coxe-1780', 'nordenskiold-1881'):
            self.assertIn(edition, linked)

    def test_group_and_individual_pin_destinations(self):
        html = render(read('dossiers/seacow')['map'])
        self.assertIn('href="#map-place-bering-island" data-place="bering-island" data-locator-group', html)
        self.assertIn('href="#nordenskiold-seacow" data-place="cape-tolstoy" data-locator-entry', html)

    def test_collection_and_museum_share_source(self):
        config = read('dossiers/bluepigeon')['map']
        places = {p['id']: p for p in config['places']}
        self.assertNotEqual(places['savanne']['coordinates'], places['port-louis']['coordinates'])
        for key in ('savanne', 'port-louis'):
            self.assertEqual(places[key]['entries'][0]['target'], 'oustalet-bluepigeon')

    def test_sheet_must_contain_its_marker(self):
        config = read('dossiers/bluepigeon')['map']
        config['places'][0]['coordinates'] = [0, 0]
        with self.assertRaisesRegex(ValueError, 'outside mauritius'):
            render(config)

    def test_pacific_map_spans_date_line(self):
        kamchatka, y = project('north-pacific', 156.5, 52.8)
        unalaska, _ = project('north-pacific', -166.5, 53.9)
        self.assertTrue(0 < kamchatka < unalaska < WIDTH)
        self.assertTrue(0 < y < HEIGHT)
        self.assertEqual(project('north-pacific', -180, 54), project('north-pacific', 180, 54))

    def test_script_classes_are_styled_on_every_page_that_loads_it(self):
        script = (ROOT / 'atlas-locator.js').read_text(encoding='utf-8')
        created = set(re.findall(r"className = '([\w-]+)'", script))
        created |= set(re.findall(r"classList\.(?:add|toggle)\('([\w-]+)'", script))
        self.assertIn('locator-current', created)
        pages = [p for p in sorted(ROOT.glob('*.html')) if 'src="./atlas-locator.js' in p.read_text(encoding='utf-8')]
        self.assertTrue(pages)
        for page in pages:
            sheets = re.findall(r'href="\./([\w-]+\.css)', page.read_text(encoding='utf-8'))
            css = '\n'.join((ROOT / sheet).read_text(encoding='utf-8') for sheet in sheets)
            for name in sorted(created):
                with self.subTest(page=page.name, css_class=name):
                    self.assertRegex(css, r'\.' + re.escape(name) + r'(?![\w-])')
