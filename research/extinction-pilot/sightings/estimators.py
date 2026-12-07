"""Extinction-date estimators for a dated sighting record.

Sighting times are years. Each function takes a list of sighting years, one per independent
sighting (two independent sightings in one year appear twice, as in Roberts & Solow 2003),
and returns a dict.
"""
from math import exp, lgamma, log

import numpy as np


def ole(years, k=None, alpha=0.05):
    """Optimal linear estimation (Roberts & Solow 2003; Solow 2005, Math. Biosci. 195: 47-55).

    Uses the k most recent sightings t1 > t2 > ... > tk. The joint distribution of the
    most recent sightings is approximated by a Weibull form with shape v, estimated from
    the spacing of the sightings; the extinction time is a weighted sum of them.
    """
    t = sorted(years, reverse=True)
    if k is not None:
        t = t[:k]
    k = len(t)
    if k < 3:
        raise ValueError('OLE needs at least three sightings')
    t1, tk = t[0], t[-1]
    v = sum(log((t1 - tk) / (t1 - t[i])) for i in range(1, k - 1)) / (k - 1)
    lam = np.empty((k, k))
    for i in range(1, k + 1):
        for j in range(1, i + 1):
            value = exp(lgamma(2 * v + i) + lgamma(v + j) - lgamma(v + i) - lgamma(j))
            lam[i - 1, j - 1] = lam[j - 1, i - 1] = value
    e = np.ones(k)
    inv_e = np.linalg.solve(lam, e)
    w = inv_e / (e @ inv_e)
    estimate = float(w @ np.array(t, dtype=float))
    # Approximate two-sided 1 - alpha interval, as reported by Roberts & Solow 2003.
    s_lower = (-log(1 - alpha / 2) / k) ** -v
    s_upper = (-log(alpha / 2) / k) ** -v
    lower = t1 + (t1 - tk) / (s_lower - 1)
    upper = t1 + (t1 - tk) / (s_upper - 1)
    return {'method': 'OLE', 'k': k, 'shape_v': v, 'estimate': estimate, 'lower': lower, 'upper': upper,
            'last': t1, 'sightings_used': t}


def solow1993(years, end, alpha=0.05):
    """Stationary Poisson model (Solow 1993, Ecology 74: 962-964), conditioned on the first
    sighting (Strauss & Sadler 1989). Assumes a constant sighting rate until extinction,
    which a record driven by ship visits and settlement does not satisfy.

    p: probability of a gap at least as long as the observed one after the last sighting,
    up to `end`, if the species were still extant at `end`.
    """
    t = sorted(set(years))
    start, last = t[0], t[-1]
    n = len(t) - 1  # sightings after the first
    span = last - start
    p = (span / (end - start)) ** n
    return {'method': 'Solow 1993', 'n': n, 'end': end, 'p': p,
            'estimate': start + span * (n + 1) / n, 'upper': start + span / alpha ** (1 / n), 'last': last}
