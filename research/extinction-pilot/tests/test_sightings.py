"""Checks for the extinction-date estimators and the dodo sighting record."""
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / 'sightings'
sys.path.insert(0, str(HERE))
from estimators import ole, solow1993  # noqa: E402
import run_dodo  # noqa: E402


class Estimators(unittest.TestCase):
    def test_ole_reproduces_roberts_and_solow_2003(self):
        # Published: shape 0.39, estimate 1690, 95% interval (1669, 1797).
        r = ole(run_dodo.ROBERTS_SOLOW_2003)
        self.assertAlmostEqual(r['shape_v'], 0.39, delta=0.01)
        self.assertEqual(round(r['estimate']), 1690)
        self.assertEqual(round(r['lower']), 1669)
        self.assertAlmostEqual(r['upper'], 1797, delta=3)

    def test_ole_with_1674_claim(self):
        # Published: 1700 (1679, 1790).
        r = ole(run_dodo.ROBERTS_SOLOW_2003 + [1674])
        self.assertEqual(round(r['estimate']), 1700)
        self.assertEqual(round(r['lower']), 1679)

    def test_solow1993_regular_record(self):
        r = solow1993([0, 10, 20, 30], 60)
        self.assertAlmostEqual(r['p'], 0.125)
        self.assertEqual(r['estimate'], 40)


class Record(unittest.TestCase):
    def test_records_are_typed(self):
        data = json.loads((HERE / 'dodo.json').read_text(encoding='utf-8'))
        ids = set()
        for r in data['records']:
            self.assertNotIn(r['id'], ids)
            ids.add(r['id'])
            self.assertIn(r['evidence'], {'described', 'named', 'relayed', 'absence'})
            self.assertIn(r['assignment'], {'dodo', 'dodo_probable', 'contested', 'red_hen'})
            self.assertIn(r['place'], {'mainland', 'islet', 'captive_outside'})
            self.assertTrue(r['sources'] and r['basis'] and r['group'])

    def test_sources_exist_in_baseline_or_ledger(self):
        root = HERE.parent
        known = {r['record_id'] for r in json.loads((root / 'harness/baselines/dodo.json').read_text())['records']}
        known |= {json.loads(line)['id'] for line in (root / 'ledger/records.jsonl').read_text().splitlines() if line}
        for r in run_dodo.RECORDS:
            for source in r['sources']:
                self.assertIn(source, known, r['id'])


if __name__ == '__main__':
    unittest.main()
