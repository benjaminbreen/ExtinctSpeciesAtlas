"""Test extinction-date estimators on simulated records with a given pattern of effort.

python3 research/extinction-pilot/sightings/simulate.py [--reps 300] [--json out.json]

For an effort series (occasions per year), a true extinction year and a detection rate,
simulate which occasions detect the species, then apply OLE (Roberts & Solow 2003),
Solow's 1993 test and the occasion model in effort_model.py. Reports, per method:
coverage of the 95% interval, median error of the point estimate, and how often the upper
bound falls before the true extinction year (declaring a surviving species extinct too
early). The effort series can be synthetic (below) or taken from an occasion file.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from effort_model import averaged, posterior  # noqa: E402
from estimators import ole, solow1993  # noqa: E402


def synthetic(name, start=0, end=100):
    years = np.arange(start, end)
    if name == 'constant':
        return {int(y): 3 for y in years}
    if name == 'falling':  # effort thins out before the end
        return {int(y): max(0, int(round(5 * (1 - (y - start) / (end - start)) + 0.5))) for y in years}
    if name == 'rising':  # effort grows (settlement)
        return {int(y): int(round(1 + 5 * (y - start) / (end - start))) for y in years}
    if name == 'gap':  # an unrecorded stretch shortly before the end
        return {int(y): (0 if 55 <= y < 70 else 3) for y in years}
    raise ValueError(name)


def effort_from_occasions(path, unknown_weight=0.0):
    data = json.loads(Path(path).read_text())
    counts = {}
    for o in data['occasions']:
        if o.get('recorded_fauna') == 'yes' or o.get('target') in ('killed', 'seen', 'named', 'described', 'absent_stated') \
                or unknown_weight > 0:
            y = o.get('year_to') or o['year']
            counts[y] = counts.get(y, 0) + 1
    return counts


def simulate_once(effort, true_T, p0, b, rng, hetero=0.0, shape='power'):
    """hetero > 0 draws each occasion's detection from a beta distribution around the mean
    (concentration 1/hetero), which the occasion model does not assume. shape 'step' keeps
    detection at p0 until the last fifth of the record, then at p0/5: also not in the model."""
    start = min(effort)
    trials, sightings = [], []
    for y in sorted(effort):
        for _ in range(effort[y]):
            if y < true_T:
                if shape == 'step':
                    p = p0 if y < true_T - 0.2 * (true_T - start) else p0 / 5
                else:
                    p = p0 * ((true_T - y) / (true_T - start)) ** b
                if hetero > 0 and 0 < p < 1:
                    c = 1 / hetero
                    p = rng.beta(p * c, (1 - p) * c)
                hit = rng.random() < p
            else:
                hit = False
            trials.append((y, 1.0, 'detect' if hit else 'miss', ''))
            if hit:
                sightings.append(y)
    return trials, sightings


def evaluate(effort, true_T, p0, b, reps, horizon, seed=1, model_bs=(), **sim):
    rng = np.random.default_rng(seed)
    rows = {k: [] for k in ['OLE', 'Solow 1993'] + [f'Occasion model b={x:g}' for x in model_bs]
            + ['Occasion model, b averaged']}
    used = 0
    for _ in range(reps):
        trials, s = simulate_once(effort, true_T, p0, b, rng, **sim)
        if len(s) < 5:
            continue
        used += 1
        try:
            r = ole(s, k=min(10, len(s)))
            rows['OLE'].append((r['estimate'], r['lower'], r['upper']))
        except (ValueError, np.linalg.LinAlgError, ZeroDivisionError):
            pass
        if len(set(s)) > 1:
            r = solow1993(s, end=horizon)
            rows['Solow 1993'].append((r['estimate'], max(s), r['upper']))
        for x in model_bs:
            r = posterior(trials, horizon=horizon, b=x, p_grid=80)
            rows[f'Occasion model b={x:g}'].append((r['median'], r['lower'], r['upper']))
        r = averaged(trials, horizon=horizon, p_grid=80)
        rows['Occasion model, b averaged'].append((r['median'], r['lower'], r['upper']))
    out = {}
    for k, v in rows.items():
        if not v:
            continue
        a = np.array(v)
        # The extinction happens during year true_T - 1 (last year alive) to true_T.
        truth = true_T - 0.5
        out[k] = {'n': len(v), 'median_error': float(np.median(a[:, 0] - truth)),
                  'coverage': float(np.mean((a[:, 1] <= true_T) & (a[:, 2] >= true_T - 1))),
                  'upper_too_early': float(np.mean(a[:, 2] < true_T - 1)),
                  'median_upper_minus_truth': float(np.median(a[:, 2] - truth))}
    return {'reps_used': used, 'methods': out}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--reps', type=int, default=200)
    ap.add_argument('--json')
    ap.add_argument('--misspecified', action='store_true',
                    help='simulate with per-occasion heterogeneity and a step decline')
    args = ap.parse_args()
    results = []
    for pattern in ['constant', 'falling', 'rising', 'gap']:
        effort = synthetic(pattern)
        sims = ([{'hetero': 0.5, 'shape': 'step'}, {'hetero': 0.5, 'shape': 'power'}] if args.misspecified
                else [{'shape': 'power', 'b': 0.0}, {'shape': 'power', 'b': 1.0}])
        for sim in sims:
            b = sim.pop('b', 1.0)
            r = evaluate(effort, true_T=80, p0=0.3, b=b, reps=args.reps, horizon=160, **sim)
            results.append({'effort': pattern, 'true_T': 80, 'p0': 0.3, 'b_true': b, **sim, **r})
            print(f'\n{pattern:9s} b_true={b:g} {sim}  (records with >=5 sightings: {r["reps_used"]})')
            for m, s in r['methods'].items():
                print(f'  {m:28s} coverage {s["coverage"]:.2f}  median error {s["median_error"]:+6.1f}  '
                      f'upper bound before truth {s["upper_too_early"]:.2f}')
    if args.json:
        Path(args.json).write_text(json.dumps(results, indent=1) + '\n')


if __name__ == '__main__':
    main()
