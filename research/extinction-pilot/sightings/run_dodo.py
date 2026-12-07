"""Dodo extinction-date estimates under different readings of the sighting record.

python3 research/extinction-pilot/sightings/run_dodo.py [--json]
"""
import itertools
import json
import sys
from pathlib import Path

from estimators import ole, solow1993

HERE = Path(__file__).resolve().parent
RECORDS = json.loads((HERE / 'dodo.json').read_text(encoding='utf-8'))['records']
BY_ID = {r['id']: r for r in RECORDS}
SIGHTING = {'described', 'named', 'relayed'}


def years(select):
    """One sighting per independent group (voyage or stay), at its year."""
    groups = {r['group']: r['year'] for r in RECORDS if r['evidence'] in SIGHTING and select(r)}
    return sorted(groups.values())


# Roberts & Solow 2003, Nature 426: 245: the ten most recent sightings they used.
ROBERTS_SOLOW_2003 = [1662, 1638, 1631, 1628, 1628, 1611, 1607, 1602, 1601, 1598]


def published_certain(r):
    """Records Cheke & Parish 2020 count as dodos: certain assignment, in their Table A1."""
    return r['assignment'] == 'dodo' and not r.get('new') and r['id'] != '1625-wassenaer'


SCENARIOS = {
    'A. Certain records (Cheke & Parish 2020 reading)':
        lambda r: published_certain(r) and r['place'] != 'captive_outside',
    'B. A + probable name-only records already in print':
        lambda r: r['assignment'] in ('dodo', 'dodo_probable') and not r.get('new')
        and r['place'] != 'captive_outside',
    'C. B + new 1615 VOC journal record':
        lambda r: r['assignment'] in ('dodo', 'dodo_probable') and r['place'] != 'captive_outside',
    'D. C + 1647 Japan bird':
        lambda r: r['assignment'] in ('dodo', 'dodo_probable'),
    'E. Mainland only (C without the 1662 islet record)':
        lambda r: r['assignment'] in ('dodo', 'dodo_probable') and r['place'] == 'mainland',
    'F. Late reading: D + all contested records as dodos':
        lambda r: r['assignment'] in ('dodo', 'dodo_probable', 'contested'),
}
CONTESTED = [r['id'] for r in RECORDS if r['assignment'] == 'contested']


def contested_grid():
    """OLE with every subset of the contested late records added to scenario D."""
    base = SCENARIOS['D. C + 1647 Japan bird']
    rows = []
    for n in range(len(CONTESTED) + 1):
        for subset in itertools.combinations(CONTESTED, n):
            result = ole(years(lambda r: base(r) or r['id'] in subset), k=10)
            rows.append({'added': list(subset), 'estimate': result['estimate'], 'lower': result['lower'],
                         'upper': result['upper'],
                         'last': result['last']})
    return rows


def main():
    out = {'replication': {'published': 'estimate 1690, 95% interval (1669, 1797), shape 0.39',
                           'computed': ole(ROBERTS_SOLOW_2003),
                           'with_1674_published': '1700 (1679, 1790)',
                           'with_1674_computed': ole(ROBERTS_SOLOW_2003 + [1674])},
           'scenarios': {}, 'contested_grid': contested_grid()}
    for name, select in SCENARIOS.items():
        ys = years(select)
        out['scenarios'][name] = {
            'sighting_years': ys,
            'ole_k10': ole(ys, k=10),
            'ole_all': ole(ys),
            'solow1993_to_1700': solow1993(ys, 1700),
        }
    if '--json' in sys.argv:
        print(json.dumps(out, indent=2, default=float))
        return
    rep = out['replication']
    for label, key in (('Roberts & Solow 2003', 'computed'), ('  with 1674', 'with_1674_computed')):
        r = rep[key]
        print(f'{label}: {r["estimate"]:.1f} ({r["lower"]:.1f}, {r["upper"]:.1f}), v={r["shape_v"]:.3f}')
    print(f'  published: {rep["published"]}; with 1674: {rep["with_1674_published"]}\n')
    for name, r in out['scenarios'].items():
        a, b, s = r['ole_k10'], r['ole_all'], r['solow1993_to_1700']
        print(f'{name}\n  years: {r["sighting_years"]}')
        print(f'  OLE k=10: {a["estimate"]:.0f} ({a["lower"]:.0f}–{a["upper"]:.0f}; v={a["shape_v"]:.2f})'
              f'   OLE all {b["k"]}: {b["estimate"]:.0f} (upper {b["upper"]:.0f})'
              f'   Solow 1993: p(extant 1700)={s["p"]:.3f}, upper {s["upper"]:.0f}')
    print('\nContested late records added to D (OLE, k=10):')
    for row in out['contested_grid']:
        print(f'  {", ".join(row["added"]) or "(none)":40s} {row["estimate"]:.0f} ({row["lower"]:.0f}–{row["upper"]:.0f})')


if __name__ == '__main__':
    main()
