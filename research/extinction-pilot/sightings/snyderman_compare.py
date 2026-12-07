"""Snyderman et al. 2026: their great auk sightings, with and without documented searches.

python3 research/extinction-pilot/sightings/snyderman_compare.py

1. Reproduces their Solow & Beet Model 2 runs (solow_beet.py) from their sighting sheets
   (figshare si_003.xlsx, read to data/raw/snyderman2026/si_003.json).
2. Restricts their range-wide list to 1780 onward (where our occasion record starts) and
   runs Solow & Beet on that window.
3. Runs the occasion model on the same sightings, first without and then with the searches
   from great-auk-occasions.json that found no birds (landings, residences, inquiries),
   to see what the documented effort changes.
Their scores: 1 specimen (certain), 2 confirmed sighting, 3 unconfirmed. Like their code,
only score 1 is certain. Records with scores 2-3 up to the last certain record (1844) are
counted as detections; later ones as uncertain (each genuine with probability 0.5).
Writes results/snyderman-compare.json.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from effort_model import averaged, prob_extant  # noqa: E402
from solow_beet import solow_beet  # noqa: E402

RAW = HERE.parent / 'data' / 'raw' / 'snyderman2026' / 'si_003.json'
END = 1870  # their observation period ends in 1870
START = 1780


def sheet(d, name):
    return [(int(float(r['A'])), int(float(r['B']))) for r in d[name][1:] if r.get('A')]


def searches(region=None):
    occ = json.loads((HERE / 'great-auk-occasions.json').read_text())['occasions']
    out = []
    for o in occ:
        if o.get('year') is None or o.get('landed') is False:
            continue
        if region and o.get('region') not in region:
            continue
        silent = o['target'] == 'absent_stated' and o.get('identification') != 'contested' or \
            (o['target'] == 'not_mentioned' and o['recorded_fauna'] == 'yes')
        if silent:
            out.append((o.get('year_to') or o['year'], 1.0, 'miss', o['id']))
    return out


def as_trials(data, last_certain):
    out = []
    for y, code in data:
        status = 'detect' if code == 1 or y <= last_certain else 'uncertain'
        out.append((y, 1.0, status, f'snyderman-{y}'))
    return out


def summarise(post):
    return {k: post[k] for k in ('median', 'lower', 'upper')} | {'p_alive_after_1850': prob_extant(post, 1850)}


def main():
    d = json.loads(RAW.read_text())
    results = {'reproduction': {}, 'window': {}}
    for name, label in (('Entire Range (wo date ranges)', 'range-wide'), ('North-West Atlantic', 'northwest'),
                        ('North-East Atlantic', 'northeast')):
        r = solow_beet(sheet(d, name), end=END)
        results['reproduction'][label] = {k: r[k] for k in ('max_integrand_year', 'median', 'lower', 'upper', 'last_certain', 'n')}
        print(f"Solow & Beet, {label}, 1527-1870: peak {r['max_integrand_year']:.1f}, median {r['median']:.1f} "
              f"(95% {r['lower']:.1f}-{r['upper']:.1f})")

    regions = {'range-wide': ('Entire Range (wo date ranges)', None),
               'northwest': ('North-West Atlantic', {'Newfoundland', 'Gulf of St Lawrence', 'Greenland', 'New England', 'Labrador'}),
               'northeast': ('North-East Atlantic', {'Iceland', 'Scotland', 'Faroe', 'Ireland', 'Norway', 'France'})}
    print()
    for label, (name, region) in regions.items():
        data = [x for x in sheet(d, name) if x[0] >= START]
        sb = solow_beet(data, end=END)
        last_certain = max(y for y, c in data if c == 1)
        sightings_only = as_trials(data, last_certain)
        with_searches = sorted(sightings_only + [t for t in searches(region) if t[0] >= START])
        out = {'sightings': len(data), 'last_certain': last_certain,
               'solow_beet': {k: sb[k] for k in ('median', 'lower', 'upper')},
               'occasion_sightings_only': summarise(averaged(sorted(sightings_only), horizon=END - 1)),
               'occasion_with_searches': summarise(averaged(with_searches, horizon=END - 1)),
               'searches_added': sum(t[2] == 'miss' for t in with_searches)}
        results['window'][label] = out
        print(f"{label}, {START}-{END}: {len(data)} sighting years, last certain {last_certain}, "
              f"{out['searches_added']} searches that found nothing")
        print(f"   Solow & Beet:                {sb['median']:.1f} ({sb['lower']:.1f}-{sb['upper']:.1f})")
        for k in ('occasion_sightings_only', 'occasion_with_searches'):
            s = out[k]
            print(f"   {k.replace('_', ' '):28s} {s['median']} ({s['lower']}-{s['upper']}), P(alive after 1850) {s['p_alive_after_1850']:.2f}")
    # Their last certain Northwest record is the 1821 'Disko or Fiskernaes' specimen, which
    # Thomas et al. 2019 list as Icelandic. Treat it as uncertain instead.
    data = [(y, 3 if y == 1821 else c) for y, c in sheet(d, 'North-West Atlantic') if y >= START]
    last_certain = max(y for y, c in data if c == 1)
    tr = as_trials(data, last_certain)
    nw = {'last_certain': last_certain, 'solow_beet': {k: v for k, v in solow_beet(data, end=END).items() if k in ('median', 'lower', 'upper')},
          'occasion_sightings_only': summarise(averaged(sorted(tr), horizon=END - 1)),
          'occasion_with_searches': summarise(averaged(sorted(tr + [t for t in searches(regions['northwest'][1]) if t[0] >= START]),
                                                      horizon=END - 1))}
    results['window']['northwest, 1821 Disko record uncertain'] = nw
    print(f"\nnorthwest with the 1821 Disko record uncertain: last certain {last_certain}")
    print(f"   Solow & Beet: {nw['solow_beet']}")
    for k in ('occasion_sightings_only', 'occasion_with_searches'):
        print(f"   {k}: {nw[k]}")
    (HERE / 'results' / 'snyderman-compare.json').write_text(json.dumps(results, indent=1) + '\n')


if __name__ == '__main__':
    main()
