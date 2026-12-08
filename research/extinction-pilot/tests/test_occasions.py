"""Tests for the occasion model, the sea cow population model and the occasion files."""
import json
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'sightings'))
sys.path.insert(0, str(ROOT / 'seacow'))

import model  # noqa: E402
from effort_model import averaged, posterior, prob_extant  # noqa: E402


class OccasionModel(unittest.TestCase):
    def test_no_mass_before_last_certain_detection(self):
        trials = [(y, 1.0, 'detect', '') for y in range(1700, 1720, 2)] + [(1725, 1.0, 'miss', '')]
        post = posterior(trials, horizon=1800)
        self.assertEqual(post['years'][0], 1719)
        self.assertAlmostEqual(sum(post['prob']), 1.0, places=6)

    def test_searches_after_last_detection_narrow_the_interval(self):
        record = [(y, 1.0, 'detect', '') for y in range(1700, 1740)]
        sparse = averaged(record + [(1760, 1.0, 'miss', '')], horizon=1850)
        dense = averaged(record + [(y, 1.0, 'miss', '') for y in range(1741, 1800) for _ in range(3)], horizon=1850)
        self.assertLess(dense['upper'], sparse['upper'])
        self.assertLess(prob_extant(dense, 1760), prob_extant(sparse, 1760))

    def test_uncertain_detection_lies_between_dropped_and_accepted(self):
        record = [(y, 1.0, 'detect', '') for y in range(1700, 1740, 2)] + \
                 [(y, 1.0, 'miss', '') for y in range(1741, 1790, 2)]
        drop = averaged(record, horizon=1850)
        keep = averaged(record + [(1760, 1.0, 'detect', '')], horizon=1850)
        maybe = averaged(record + [(1760, 1.0, 'uncertain', '')], horizon=1850, genuine=0.5)
        self.assertLessEqual(drop['median'], maybe['median'])
        self.assertLessEqual(maybe['median'], keep['median'])


    def test_weaker_searches_give_wider_intervals(self):
        record = [(y, 1.0, 'detect', '', 1.0) for y in range(1700, 1740, 2)]
        strong = averaged(record + [(y, 1.0, 'miss', '', 1.0) for y in range(1741, 1790)], horizon=1850)
        weak = averaged(record + [(y, 1.0, 'miss', '', 0.2) for y in range(1741, 1790)], horizon=1850)
        self.assertLess(strong['upper'], weak['upper'])

    def test_fixed_detection_lower_means_later_upper_bound(self):
        record = [(1700, 1.0, 'detect', ''), (1705, 1.0, 'detect', '')] + \
                 [(y, 1.0, 'miss', '') for y in range(1706, 1760)]
        high = averaged(record, horizon=1850, p_fixed=0.4, bs=(0.0,))
        low = averaged(record, horizon=1850, p_fixed=0.05, bs=(0.0,))
        self.assertLess(high['upper'], low['upper'])


class SeaCowModel(unittest.TestCase):
    LIFE = {'maturity': 8, 'calving_interval': 3.5, 's_adult': 0.975, 's_calf': 0.90, 'max_age': 70}

    def test_calibration_hits_target_growth(self):
        for lam in (0.9973, 1.0, 1.0135):
            c = model.calibrate(dict(self.LIFE, lam_background=lam))
            self.assertAlmostEqual(c['lam'], lam, places=3)

    def test_heavier_hunting_ends_population_sooner(self):
        p = dict(self.LIFE, N0=1000, lam_background=1.0)
        kills = {y: 15 for y in range(1742, 1770)}
        light = model.run(dict(p, struck_lost=2), kills, reps=60, end=1800)['ext_year']
        heavy = model.run(dict(p, struck_lost=5), kills, reps=60, end=1800)['ext_year']
        self.assertGreater(sum(e <= 1770 for e in heavy), sum(e <= 1770 for e in light))

    def test_turvey_risley_kills_follow_ration_formula(self):
        # Turvey & Risley 2006, Table 1: year, men, months, provisioning, estimated kill.
        rows = [(30, 8, 0, 37), (30, 12, 1, 164), (50, 9, 1, 250), (30, 11, 0, 50), (50, 8.5, 1, 247),
                (26, 16, 1, 158), (34, 10, 0, 52), (30, 8, 1, 146), (40, 8, 1, 194), (30, 9.5, 0, 44),
                (33, 6, 1, 150), (4, 12, 0, 8), (34, 8, 0, 42), (38, 9, 1, 190), (39, 8, 1, 190),
                (45, 9.5, 0, 65), (38, 8.5, 1, 188), (45, 9.5, 1, 229), (45, 9, 0, 62)]
        for men, months, prov, kill in rows:
            self.assertEqual(math.ceil(5 * men * (months + 24 * prov) / 33), kill)
        self.assertEqual(sum(r[3] for r in rows), 2466)


class SolowBeetPort(unittest.TestCase):
    RAW = ROOT / 'data' / 'raw' / 'snyderman2026' / 'si_003.json'

    @unittest.skipUnless(RAW.exists(), 'Snyderman et al. 2026 data not downloaded (Git-ignored)')
    def test_port_reproduces_published_integrand(self):
        import numpy as np
        from solow_beet import solow_beet
        d = json.loads(self.RAW.read_text())
        data = [(int(float(r['A'])), int(float(r['B']))) for r in d['North-West Atlantic'][1:] if r.get('A')]
        pub = [(float(r['B']), float(r['C'])) for r in d['Solow & Beet Extinction Estimat'][1:]
               if r.get('A', '').strip() == 'North-West'] if 'Solow & Beet Extinction Estimat' in d else \
              [(float(r['B']), float(r['C'])) for k, v in d.items() if k.startswith('Solow') for r in v[1:]
               if (r.get('A') or '').strip() == 'North-West']
        ours = solow_beet(data, end=1870)
        a = np.array([x[1] for x in pub]); b = np.array(ours['integrand'])
        self.assertEqual(len(a), len(b))
        self.assertLess(np.max(np.abs(a / a.sum() - b / b.sum())), 1e-6)


class OccasionFiles(unittest.TestCase):
    TARGETS = {'killed', 'seen', 'named', 'described', 'relayed', 'absent_stated', 'not_mentioned', 'unknown'}

    def test_files_follow_schema(self):
        for species in ('dodo', 'great-auk', 'seacow', 'aurochs'):
            path = ROOT / 'sightings' / f'{species}-occasions.json'
            if not path.exists():
                continue
            occ = json.loads(path.read_text())['occasions']
            ids = [o['id'] for o in occ]
            self.assertEqual(len(ids), len(set(ids)), species)
            for o in occ:
                self.assertIn(o['target'], self.TARGETS, (species, o['id']))
                self.assertIn(o['recorded_fauna'], ('yes', 'no', 'unknown'), (species, o['id']))
                self.assertTrue(o['sources'], (species, o['id']))
                self.assertIn(o.get('geese_reading'), (None, 'wild', 'kept', 'unclear', 'none', 'absent_stated'), o['id'])


class EarlyAccounts(unittest.TestCase):
    def test_ratio_file_matches_account_counts(self):
        accounts = json.loads((ROOT / 'sightings' / 'early-accounts-birds.json').read_text())['accounts']
        ratio = json.loads((ROOT / 'sightings' / 'results' / 'dodo-geese-ratio.json').read_text())
        read = [a for a in accounts if not a['read_basis'].startswith('not read')]
        pre = [a for a in read if a['year'] < 1620]
        for key, rows in (('all_read', read), ('pre_1620', pre)):
            c = ratio['counts'][key]
            self.assertEqual(c['accounts'], len(rows), key)
            self.assertEqual(c['dodo'], sum(bool((a.get('mentions') or {}).get('dodo')) for a in rows), key)
            self.assertEqual(c['geese'], sum(bool((a.get('mentions') or {}).get('geese')) for a in rows), key)


class DodoNames(unittest.TestCase):
    def test_names_file_links_to_occasions_and_results_match(self):
        occ = {o['id'] for o in json.loads((ROOT / 'sightings' / 'dodo-occasions.json').read_text())['occasions']}
        uses = json.loads((ROOT / 'sightings' / 'dodo-names.json').read_text())['uses']
        for u in uses:
            self.assertIn(u['described_as'], ('dodo-sized', 'hen-sized', 'none'), u['id'])
            self.assertIn(u['role'], ('resident', 'visitor', 'runaway', 'shipwrecked', 'official'), u['id'])
            if u['occasion']:
                self.assertIn(u['occasion'], occ, u['id'])
        res = json.loads((ROOT / 'sightings' / 'results' / 'dodo-names.json').read_text())['after_1662']
        late = [u for u in uses if u['year'] > 1662 and u['dodo_name']]
        self.assertEqual(res['dodo_name_uses'], len(late))
        self.assertEqual(sorted(res['undescribed']), sorted(u['id'] for u in late if u['described_as'] == 'none'))


if __name__ == '__main__':
    unittest.main()
