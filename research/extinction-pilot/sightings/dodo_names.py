"""Summarise the names used for Mauritius's flightless birds, 1598-1696.

python3 research/extinction-pilot/sightings/dodo_names.py

Reads early-accounts-birds.json (1598-1638) and dodo-names.json (1638-1696) and writes
results/dodo-names.json. After 1662 three writers describe the bird they call by a
dodo-name as hen-sized and one (a runaway, via Hugo) as cassowary-sized. The share used
for the undescribed records (Hugo 1673, Harry, Lamotius) is the rule-of-succession
probability (k + 1) / (n + 2) that such a use meant a dodo-sized bird, from the described uses.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    early = json.loads((HERE / 'early-accounts-birds.json').read_text())['accounts']
    early = [a for a in early if a['year'] < 1638 and a.get('describes_animals') == 'yes']
    uses = json.loads((HERE / 'dodo-names.json').read_text())['uses']
    out = {'1598-1637': {'accounts_describing_animals': len(early),
                         'dodo_named': sum(bool(a['mentions'].get('dodo')) for a in early),
                         'hen_named_separately': sum(bool(a['mentions'].get('dodo')) and bool(a['mentions'].get('red_hen'))
                                                     for a in early)}}
    late = [u for u in uses if u['year'] > 1662 and u['dodo_name']]
    described = [u for u in late if u['described_as'] != 'none']
    undescribed = [u['id'] for u in late if u['described_as'] == 'none']
    settlement = [u for u in described if u['role'] in ('resident', 'visitor')]
    k_all = sum(u['described_as'] == 'dodo-sized' for u in described)
    k_set = sum(u['described_as'] == 'dodo-sized' for u in settlement)
    out['1638-1696'] = [{k: u[k] for k in ('id', 'year', 'role', 'dodo_name', 'hen_name', 'described_as', 'read_basis')}
                        for u in uses]
    out['after_1662'] = {
        'dodo_name_uses': len(late),
        'described': {u['id']: u['described_as'] for u in described},
        'undescribed': undescribed,
        'hen_name_uses_by_settlers_or_visitors': [u['id'] for u in uses if u['year'] > 1662 and u['hen_name']],
        'p_dodo_if_undescribed': {
            'settlers_and_visitors': {'k': k_set, 'n': len(settlement), 'p': round((k_set + 1) / (len(settlement) + 2), 3)},
            'all_described': {'k': k_all, 'n': len(described), 'p': round((k_all + 1) / (len(described) + 2), 3)}},
    }
    (HERE / 'results' / 'dodo-names.json').write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n')
    print(json.dumps(out['1598-1637']))
    for u in out['1638-1696']:
        print(f"{u['year']}  {u['id']:18s} {u['role']:11s} dodo-name: {str(u['dodo_name']):20s} hen-name: {str(u['hen_name']):24s} size: {u['described_as']:10s} [{u['read_basis']}]")
    print(json.dumps(out['after_1662'], indent=1))


if __name__ == '__main__':
    main()
