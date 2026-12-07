"""Steller's sea cow: what the voyage record and the genomes allow.

python3 research/extinction-pilot/seacow/run_seacow.py [--reps 300]

1. Consumption demand from the voyage record (sightings/seacow-occasions.json): man-months
   spent on Bering and Copper Islands per year, divided by Iakovlev's ration (one animal
   feeds 33 men for a month, via Stejneger 1887). No source counts kills, so the hunt is
   this demand times a multiplier m that absorbs wastage and meat taken away for the
   onward voyage. m = 1 is eating only what was killed and nothing else.
2. For each starting population and growth rate, the share of simulated populations that
   die out inside the documented window: after the last first-hand kill (Korovin, 1762-63)
   and before Bragin's party found none (1773-74). Sauer's 1768 date is second-hand.
3. Without hunting: how long a population declining at the rates the genomic claims could
   imply would last.
4. The occasion model and OLE on the sighting record.
Writes seacow/results.json.
"""
import argparse
import json
import math
import statistics
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'sightings'))
import model  # noqa: E402
from effort_model import averaged, prob_extant  # noqa: E402
from estimators import ole  # noqa: E402

OCC = json.loads((HERE.parent / 'sightings' / 'seacow-occasions.json').read_text())['occasions']
RATION = 33  # man-months per animal
WINDOW = (1763, 1773)  # alive at the end of 1763, gone by the end of 1773
# Life history: Turvey & Risley 2006 adult and calf survival, midpoints of parameters.json
# ranges for maturity and calving interval. Survival is rescaled to each growth rate.
LIFE = {'maturity': 8, 'calving_interval': 3.5, 's_adult': 0.975, 's_calf': 0.90, 'max_age': 70}


def demand(strict=True):
    """Animals eaten per year (m = 1). Parties of unknown size or stay get the median of
    the known ones. Winterings count in the year they end (hunting was mostly in spring);
    multi-year stays are spread over their years. strict drops Basov 1743-44, whom an 1746
    chancery note says did not land."""
    parties = [o for o in OCC if o['kind'] in ('wintering', 'residence', 'hunting_expedition', 'visit')
               and o['year'] < 1800 and (o.get('duration_months') or 0) >= 0]
    sizes = [o['party_size'] for o in parties if o.get('party_size')]
    stays = [o['duration_months'] for o in parties if o.get('duration_months') and o['kind'] == 'wintering']
    med_size, med_stay = statistics.median(sizes), statistics.median(stays)
    out, rows = {}, []
    for o in parties:
        if strict and o['id'] == '1743-basov':
            continue
        if o['kind'] == 'visit' and not o.get('duration_months'):
            continue
        men = o.get('party_size') or med_size
        months = o.get('duration_months')
        if months is None:
            years_span = (o.get('year_to') or o['year']) - o['year']
            months = med_stay if years_span <= 1 else 12 * years_span * 0.75
        mm = men * months
        end = o.get('year_to') or o['year']
        span = list(range(o['year'] + 1, end + 1)) if end - o['year'] > 1 else [end]
        for y in span:
            out[y] = out.get(y, 0) + mm / RATION / len(span)
        rows.append({'id': o['id'], 'men': men, 'months': months, 'imputed': not (o.get('party_size') and o.get('duration_months')),
                     'animals_m1': round(mm / RATION, 1)})
    return out, rows, {'median_party': med_size, 'median_wintering_months': med_stay}


def window_test(N0, lam, m, base, reps, seed=0):
    p = dict(LIFE, N0=N0, lam_background=lam, struck_lost=m)
    res = model.run(p, base, start=1741, end=1800, reps=reps, seed=seed)
    e = res['ext_year']
    return {'N0': N0, 'lam': lam, 'm': m,
            'p_gone_by_1763': float(np.mean(e <= WINDOW[0])),
            'p_in_window': float(np.mean((e > WINDOW[0]) & (e <= WINDOW[1]))),
            'p_alive_after_1773': float(np.mean(e > WINDOW[1])),
            'median_extinction': float(np.median(e)) if np.isfinite(np.median(e)) else None}


def median_extinction(N0, lam, m, base, reps, life=LIFE, seed=0):
    p = dict(life, N0=N0, lam_background=lam, struck_lost=m)
    e = model.run(p, base, start=1741, end=1800, reps=reps, seed=seed)['ext_year']
    return float(np.median(e)), e


def required_multiplier(N0, lam, base, reps, life=LIFE, target=1768.5):
    """Smallest multiplier m whose median extinction year falls by `target`, by bisection
    (median extinction falls as m rises). Also returns the window probabilities at that m."""
    lo, hi = 0.5, 20.0
    if median_extinction(N0, lam, hi, base, reps, life)[0] > target:
        return None
    for _ in range(12):
        mid = (lo + hi) / 2
        if median_extinction(N0, lam, mid, base, reps, life)[0] <= target:
            hi = mid
        else:
            lo = mid
    med, e = median_extinction(N0, lam, hi, base, reps, life)
    return {'N0': N0, 'lam': lam, 'm': round(hi, 2), 'median_extinction': med,
            'p_gone_by_1763': float(np.mean(e <= WINDOW[0])),
            'p_in_window': float(np.mean((e > WINDOW[0]) & (e <= WINDOW[1])))}


def occasion_readings():
    hits = {o['id'] for o in OCC if o['target'] in ('killed', 'seen', 'named') and o.get('identification') == 'certain'}
    sauer = {'1768-sauer-last-kill'}
    late = {'1772-burdukovskii-claim', '1846-tolstoi-mys-sighting'}
    return [('first-hand records only (last 1762-63)', hits, set()),
            ('+ Sauer 1768 as genuine', hits | sauer, set()),
            ('+ Sauer 1768 genuine, Burdukovskii and 1846 as uncertain (0.5)', hits | sauer, late)]


def occasion_trials(detect, uncertain, unknown_weight):
    out = []
    for o in OCC:
        y = o.get('year_to') or o['year']
        if o['id'] in detect:
            out.append((y, 1.0, 'detect', o['id']))
        elif o['id'] in uncertain:
            out.append((y, 1.0, 'uncertain', o['id']))
        elif o['target'] == 'absent_stated' or (o['recorded_fauna'] == 'yes' and o['target'] == 'not_mentioned'):
            out.append((y, 1.0, 'miss', o['id']))
        elif unknown_weight and o['kind'] in ('wintering', 'residence', 'hunting_expedition') and o['target'] in ('not_mentioned', 'unknown'):
            out.append((y, unknown_weight, 'miss', o['id']))
    return sorted(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--reps', type=int, default=300)
    args = ap.parse_args()
    results = {}

    base, rows, imputation = demand()
    total = sum(v for y, v in base.items() if y <= 1763)
    results['demand'] = {'by_year': {int(k): round(v, 1) for k, v in sorted(base.items())}, 'parties': rows,
                         'imputation': imputation, 'eaten_1742_1763_m1': round(total, 1),
                         'mean_per_year_1742_1763_m1': round(total / 22, 1)}
    print(f'Animals eaten 1742-1763 at one per 33 man-months (m = 1): {total:.0f} '
          f'({total / 22:.1f} a year); Turvey & Risley\'s non-wasteful series: 499 (24.95 a year)')

    lives = {'base (maturity 8, calving every 3.5 years)': LIFE,
             'fast (maturity 6, calving every 2.5 years)': dict(LIFE, maturity=6, calving_interval=2.5),
             'slow (maturity 10, calving every 5 years)': dict(LIFE, maturity=10, calving_interval=5)}
    req = []
    print('\nMultiplier m (animals dead per animal eaten) needed for a median extinction by 1768')
    for lname, life in lives.items():
        for N0 in (1000, 1500, 2000, 2900):
            for lam in ((0.9973, 1.0, 1.0135, 1.03) if life is LIFE else (1.0, 1.0135)):
                r = required_multiplier(N0, lam, base, args.reps, life)
                if r:
                    r['life'] = lname
                    req.append(r)
                    print(f'  {lname[:4]} N0 {N0:5d} lam {lam:<7g} m {r["m"]:5.2f}  in window {r["p_in_window"]:.2f}'
                          f'  gone by 1763 {r["p_gone_by_1763"]:.2f}')
    results['required_multiplier'] = req

    # Without hunting: a decline of 10x or 100x over the 850 years before 1741 (the period
    # in which Le Duc et al. 2022 say diversity was falling; they give no rate).
    nohunt = []
    for fold in (10, 100):
        lam = fold ** (-1 / 850)
        for N0 in (1000, 2000):
            nohunt.append({'decline_fold_over_850y': fold, 'lam': round(lam, 5), 'N0': N0,
                           'years_to_one_animal': round(math.log(N0) / -math.log(lam))})
    results['no_hunting'] = nohunt
    print('\nWithout hunting:', nohunt)

    occ_out = []
    for name, det, unc in occasion_readings():
        for uw in (0.0, 0.3):
            trials = occasion_trials(det, unc, uw)
            post = averaged(trials, horizon=1879)
            yrs = [t[0] for t in trials if t[2] == 'detect']
            o = ole(yrs, k=min(10, len(yrs)))
            row = {'reading': name, 'unknown_weight': uw, 'searches': sum(t[2] == 'miss' for t in trials),
                   'occasion_model': {k: post[k] for k in ('median', 'lower', 'upper', 'b_weights')},
                   'p_alive_after_1768': prob_extant(post, 1768),
                   'ole': {k: round(o[k], 1) for k in ('estimate', 'lower', 'upper')}}
            occ_out.append(row)
            om = row['occasion_model']
            print(f"{name}; unrecorded winterings weight {uw}: occasion model {om['median']} ({om['lower']}-{om['upper']}),"
                  f" P(alive after 1768) {row['p_alive_after_1768']:.2f} | OLE {o['estimate']:.0f} ({o['lower']:.0f}-{o['upper']:.0f})")
    results['occasion_model'] = occ_out
    (HERE / 'results.json').write_text(json.dumps(results, indent=1) + '\n')


if __name__ == '__main__':
    main()
