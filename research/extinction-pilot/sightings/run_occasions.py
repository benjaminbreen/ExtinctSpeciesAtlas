"""Extinction-date estimates from occasion records, compared with OLE on the same sightings.

python3 research/extinction-pilot/sightings/run_occasions.py dodo [--json]

Each species has a set of readings: which detections count, how contested records are
weighed, and which occasions count as searches. The occasion model (effort_model.averaged)
uses every search; OLE uses only the detection years.
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from effort_model import averaged, prob_extant  # noqa: E402
from estimators import ole  # noqa: E402

DETECT = {'killed', 'seen', 'named', 'described', 'relayed'}


def load(species):
    return json.loads((HERE / f'{species}-occasions.json').read_text())['occasions']


def is_search(o, level):
    """level 'fauna': the source records animals; 'birds': it names a wild bird (dodo only);
    'all': every occasion with a known visit, whatever the source records."""
    if o.get('landed') is False:  # could not land: not a search
        return False
    if o.get('target') == 'absent_stated':
        return o.get('identification') != 'contested'
    if level == 'all':
        return True
    if level == 'birds':
        return bool(o.get('wild_birds'))
    return o.get('recorded_fauna') == 'yes'


def trials_for(occasions, detect, uncertain, level, year_of=None):
    """detect / uncertain: sets of occasion ids counted as certain / uncertain detections.
    Every other occasion that passes is_search counts as a search that found nothing."""
    out = []
    for o in occasions:
        if o.get('year') is None:
            continue
        y = (year_of or {}).get(o['id']) or o.get('year_to') or o['year']
        if o['id'] in detect:
            out.append((y, 1.0, 'detect', o['id']))
        elif o['id'] in uncertain:
            out.append((y, 1.0, 'uncertain', o['id']))
        elif is_search(o, level):
            out.append((y, 1.0, 'miss', o['id']))
    return sorted(out)


def dodo_readings(occ):
    hits = {o['id'] for o in occ if o['target'] in DETECT}
    # Classifications follow the pilot (dodo.json): Pretorius, Marshall and Hoffmann describe
    # the red hen; the runaway's report (via Hugo, 1674), Hugo's 1673 letter to the Cape, Harry
    # and Lamotius are contested; 1662 is the islet record. Only occasions that name the bird count.
    red_hen = {i for i in hits if i.startswith(('1668-marshall', '1669-pretorius', '1673-hoffmann'))}
    runaway = '1674-hugo-voc4011-171266'
    undescribed = {i for i in hits if i.startswith(('1673-hugo-cape', '1681-harry', '1685-lamotius'))}
    contested = undescribed | {runaway}
    base = hits - red_hen - contested
    # The runaway had spent eleven years in the forest by January 1674 (VOC 4011, scan 0411):
    # his two sightings are dated to 1663 at the earliest.
    simon = {runaway: 1663}
    mainland = base - {'1662-arnhem', '1647-japan'}
    # Name study (dodo_names.py): probability that an undescribed dodo-name after 1662 meant a
    # dodo-sized bird; the runaway's cassowary-sized bird keeps 0.5.
    names = json.loads((HERE / 'results' / 'dodo-names.json').read_text())['after_1662']['p_dodo_if_undescribed']
    out = []
    for level in ('fauna', 'birds'):
        out += [
            {'name': f'D. certain and probable records, 1662 islet included; searches: {level}', 'level': level,
             'detect': base, 'uncertain': set(), 'genuine': 0.5},
            {'name': f'E. mainland only (no 1662 islet, no Japan bird); searches: {level}', 'level': level,
             'detect': mainland, 'uncertain': set(), 'genuine': 0.5},
            {'name': f'F. D + runaway, Hugo 1673, Harry, Lamotius as uncertain (each genuine w.p. 0.5); searches: {level}',
             'level': level, 'detect': base, 'uncertain': contested, 'genuine': 0.5, 'year_of': simon},
            {'name': f'F1. D + runaway, Hugo 1673, Harry, Lamotius as genuine; searches: {level}', 'level': level,
             'detect': base | contested, 'uncertain': set(), 'genuine': 0.5, 'year_of': simon},
        ]
        for key, label in (('settlers_and_visitors', 'F2'), ('all_described', 'F3')):
            g = {i: names[key]['p'] for i in undescribed}
            out.append({'name': f"{label}. as F, but Hugo 1673, Harry, Lamotius genuine w.p. {names[key]['p']} "
                                f"(name study, {key.replace('_', ' ')}); runaway 0.5; searches: {level}",
                        'level': level, 'detect': base, 'uncertain': contested, 'genuine': {**g, runaway: 0.5},
                        'year_of': simon})
    return out


def great_auk_readings(occ):
    occ = [o for o in occ if o.get('year') is not None]
    finds = {o['id'] for o in occ if o['target'] in DETECT and o.get('identification') in ('certain', 'probable')}
    late_claims = {o['id'] for o in occ if o['target'] in DETECT and o.get('identification') == 'contested'
                   and o['year'] > 1844}
    iceland = {o['id'] for o in occ if o.get('region') == 'Iceland'}
    return [
        {'name': 'G1. all regions; certain and probable finds', 'level': 'fauna', 'detect': finds,
         'uncertain': set(), 'genuine': 0.5},
        {'name': 'G2. G1 + the seven contested claims after 1844, each genuine w.p. 0.5', 'level': 'fauna',
         'detect': finds, 'uncertain': late_claims, 'genuine': 0.5},
        {'name': 'G3. G1 + the 1852 Grand Banks sighting as genuine (as in Thomas et al. 2019)', 'level': 'fauna',
         'detect': finds | {'1852-grand-banks-drummond-hay'}, 'uncertain': set(), 'genuine': 0.5},
        {'name': 'G4. Iceland only; certain and probable finds', 'level': 'fauna', 'detect': finds & iceland,
         'uncertain': set(), 'genuine': 0.5, 'only': iceland},
    ]


READINGS = {'dodo': dodo_readings, 'great-auk': great_auk_readings}
HORIZON = {'dodo': 1800, 'great-auk': 1900}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('species')
    ap.add_argument('--json', action='store_true')
    args = ap.parse_args()
    occ = load(args.species)
    results = []
    for r in READINGS[args.species](occ):
        pool = [o for o in occ if o['id'] in r['only']] if r.get('only') else occ
        trials = trials_for(pool, r['detect'], r['uncertain'], r['level'], r.get('year_of'))
        post = averaged(trials, horizon=HORIZON[args.species], genuine=r['genuine'])
        years = [t[0] for t in trials if t[2] == 'detect']
        o = ole(years, k=min(10, len(years)))
        row = {'reading': r['name'], 'searches': sum(t[2] == 'miss' for t in trials),
               'detections': len(years), 'last_certain': post['last_certain'],
               'occasion_model': {k: post[k] for k in ('median', 'lower', 'upper', 'mode', 'b_weights')},
               'p_alive_10y_after_last': prob_extant(post, post['last_certain'] + 10),
               'ole': {k: round(o[k], 1) for k in ('estimate', 'lower', 'upper')}}
        results.append(row)
        om = row['occasion_model']
        print(f"{r['name']}\n   searches {row['searches']:3d}, detections {row['detections']:2d}, last {row['last_certain']}"
              f" | occasion model {om['median']} ({om['lower']}-{om['upper']}), b weights {om['b_weights']}"
              f" | OLE {o['estimate']:.0f} ({o['lower']:.0f}-{o['upper']:.0f})"
              f" | P(alive 10 years after last) {row['p_alive_10y_after_last']:.2f}")
    if args.json:
        (HERE / 'results' / f'{args.species}-occasions-results.json').write_text(json.dumps(results, indent=1, default=list) + '\n')


if __name__ == '__main__':
    main()
