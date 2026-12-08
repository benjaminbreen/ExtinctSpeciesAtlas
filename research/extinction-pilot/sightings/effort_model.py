"""Extinction-date inference from a record of observation occasions.

Each occasion is a documented opportunity to observe the species: a voyage, an inspection,
a register kept for a season. While the species survives, an occasion detects it with
probability p_t; after extinction it cannot (no false records unless the record is marked
uncertain, see below). The extinction year T is the first year in which the species is gone.

Model
    p_t = p0 * ((T - t) / (T - t_start)) ** b   for t < T, else 0
b = 0 keeps detection constant until extinction; b > 0 lets it fall as the population
declines. p0 has a uniform prior, integrated numerically; T has a uniform prior over the
years from the last certain detection + 1 to `horizon`.

Uncertain detections (identification "contested", or "probable" if asked) are genuine with
probability `genuine` (a number, or a dict from occasion id to a number, 0.5 for ids not in
it); every combination of genuine/false is weighed. A false detection
counts as an occasion that did not detect the species.

An occasion may carry a relative detection strength q (fifth element of a trial), so
that p_t = p0 * q * decline; p0's prior is uniform on (0, 1 / max q).

Only occasions that recorded animals ("recorded_fauna": "yes") count as searches by
default; occasions with unknown coverage can be given a weight below 1.
"""
from itertools import product

import numpy as np

DETECT = {'killed', 'seen', 'named', 'described'}


def occasions_to_trials(occasions, unknown_weight=0.0, uncertain=('contested',), use_relayed=False):
    """Reduce an occasion list to (year, weight, status) trials.

    status: 'detect' (certain), 'uncertain' (detection that may be false), 'miss'.
    Occasions whose coverage is unknown and do not detect the species get weight
    `unknown_weight` (0 drops them).
    """
    trials = []
    detect = set(DETECT) | ({'relayed'} if use_relayed else set())
    for o in occasions:
        year = o.get('year_to') or o['year']
        hit = o.get('target') in detect
        if hit:
            status = 'uncertain' if o.get('identification') in uncertain else 'detect'
            trials.append((year, 1.0, status, o['id']))
        elif o.get('recorded_fauna') == 'yes' or o.get('target') == 'absent_stated':
            trials.append((year, 1.0, 'miss', o['id']))
        elif unknown_weight > 0:
            trials.append((year, unknown_weight, 'miss', o['id']))
    return trials


def posterior(trials, horizon, b=0.0, genuine=0.5, p_grid=200, start=None, p_fixed=None):
    """Posterior over the extinction year T. Returns years, probabilities and summaries."""
    if not trials:
        raise ValueError('no trials')
    years = np.array([t[0] for t in trials], dtype=float)
    weights = np.array([t[1] for t in trials])
    # Optional fifth element: relative detection strength q of the occasion (default 1).
    q = np.array([t[4] if len(t) > 4 else 1.0 for t in trials], dtype=float)
    status = [t[2] for t in trials]
    start = min(years) if start is None else start
    certain = [y for y, s in zip(years, status) if s == 'detect']
    if not certain:
        raise ValueError('no certain detection')
    first_T = int(max(certain)) + 1
    Ts = np.arange(first_T, horizon + 1)
    ps = (np.arange(p_grid) + 0.5) / p_grid / q.max()  # keeps p0 * q within (0, 1)
    if p_fixed is not None:  # detection of an occasion with q = 1, taken as known
        ps = np.array([min(p_fixed, 1 / q.max())])
    unc = [i for i, s in enumerate(status) if s == 'uncertain']
    g = {i: (genuine.get(trials[i][3], 0.5) if isinstance(genuine, dict) else genuine) for i in unc}
    log_post = np.full(len(Ts), -np.inf)
    for combo in product([True, False], repeat=len(unc)):
        hit = np.array([s == 'detect' for s in status])
        for i, real in zip(unc, combo):
            hit[i] = real
        prior = np.prod([g[i] if r else 1 - g[i] for i, r in zip(unc, combo)]) if unc else 1.0
        last_hit = years[hit].max()
        for k, T in enumerate(Ts):
            if last_hit >= T:
                continue
            alive = years < T
            frac = np.clip((T - years[alive]) / max(T - start, 1e-9), 0, 1) ** b * q[alive]
            pt = np.outer(ps, frac)  # p_grid x occasions
            h = hit[alive]
            w = weights[alive]
            ll = (np.log(np.clip(pt[:, h], 1e-300, 1)) * w[h]).sum(1) + \
                 (np.log(np.clip(1 - pt[:, ~h], 1e-300, 1)) * w[~h]).sum(1)
            m = ll.max()
            val = m + np.log(np.exp(ll - m).mean()) + np.log(prior)
            log_post[k] = np.logaddexp(log_post[k], val)
    top = log_post.max()
    prob = np.exp(log_post - top)
    log_evidence = float(top + np.log(prob.sum()) - np.log(len(Ts)))
    prob /= prob.sum()
    cdf = np.cumsum(prob)
    q = lambda x: int(Ts[np.searchsorted(cdf, x)])
    return {'years': Ts.tolist(), 'prob': prob.tolist(), 'mode': int(Ts[prob.argmax()]),
            'median': q(0.5), 'lower': q(0.025), 'upper': q(0.975),
            'mean': float((Ts * prob).sum()), 'b': b, 'genuine': genuine,
            'last_certain': first_T - 1, 'n_trials': len(trials),
            'n_uncertain': len(unc), 'log_evidence': log_evidence}


def summarise(Ts, prob, **extra):
    Ts, prob = np.asarray(Ts), np.asarray(prob)
    cdf = np.cumsum(prob)
    q = lambda x: int(Ts[min(np.searchsorted(cdf, x), len(Ts) - 1)])
    return {'years': Ts.tolist(), 'prob': prob.tolist(), 'mode': int(Ts[prob.argmax()]), 'median': q(0.5),
            'lower': q(0.025), 'upper': q(0.975), 'mean': float((Ts * prob).sum()), **extra}


def averaged(trials, horizon, bs=(0.0, 0.5, 1.0, 2.0, 4.0), **kw):
    """Average the posterior over decline shapes b, weighted by their marginal likelihood
    (equal prior on each b)."""
    fits = [posterior(trials, horizon, b=b, **kw) for b in bs]
    ev = np.array([f['log_evidence'] for f in fits])
    w = np.exp(ev - ev.max())
    w /= w.sum()
    prob = sum(wi * np.array(f['prob']) for wi, f in zip(w, fits))
    return summarise(fits[0]['years'], prob, b_weights=dict(zip(map(float, bs), w.round(4).tolist())),
                     last_certain=fits[0]['last_certain'], n_trials=fits[0]['n_trials'],
                     n_uncertain=fits[0]['n_uncertain'])


def prob_extant(post, year):
    """Posterior probability that the species survived to the end of `year`."""
    return float(sum(p for T, p in zip(post['years'], post['prob']) if T > year))
