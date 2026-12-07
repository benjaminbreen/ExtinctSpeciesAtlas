"""Solow & Beet (2014) Model 2, ported from the R code used by Snyderman et al. 2026.

Source: research/extinction-pilot/data/raw/snyderman2026/github-repo/Sightings/
SolowandBeet(loadinbefore).R (functions solowbeet, likelihood.all, likelihood.integrated,
likelihood.each, logfact, logcomb). The port keeps their grid conventions so that the
integrand can be compared value by value with their published table.

Data: (year, code) pairs, code 1 = certain, anything else = uncertain; one row per year.
Model 2: certain sightings at rate lambda before extinction; valid uncertain sightings also
before extinction; false uncertain sightings at a constant rate over the whole period up to
`end`. omega (the share of uncertain sightings that are valid, in their parametrisation) is
integrated out numerically.
"""
from math import exp, lgamma, log

import numpy as np


def logfact(x):
    return lgamma(x + 1) if x > 0 else 0.0


def logcomb(a, b):
    return logfact(b) - logfact(a) - logfact(b - a)


def likelihood_each(omega, TE, n, m, mc, model=2):
    z = (1 - omega) / omega
    part0 = (logfact(mc - 1) + logfact(n - mc - 1) + mc * log(1 / TE) + mc * log(TE + z)) if model == 2 else 0.0
    out = 0.0
    for j in range(mc, m + 1):
        out += exp(part0 + logcomb(j - mc, m - mc) + (n - j) * log(z) - n * log(TE + z))
    return out


def solow_beet(data, end, increment=0.01, increment2=0.01, model=2):
    """Returns grid years, the integrand p(t | TE) (uniform prior), and summaries.

    The summaries follow Snyderman et al. (grid point with the largest integrand) and add
    the posterior median and the central 95% credible interval, which they do not report."""
    years = np.array([d[0] for d in data], dtype=float)
    certain = np.array([d[1] == 1 for d in data])
    t_min = years.min()
    t_cert = years[certain].max() if certain.any() else t_min
    n = len(years)
    tL = (t_cert - t_min) / (end - t_min)
    tL = round(tL / increment2) * increment2
    tLV = np.arange(tL + increment, 1 - increment / 2 + 1e-12, increment2)
    dvec = (years - t_min) / (end - t_min)
    omegas = np.arange(increment / 2, 1 - increment / 2 + 1e-12, increment)
    integrand = np.zeros(len(tLV))
    for i, TE in enumerate(tLV):
        inside = dvec <= TE
        m = int(inside.sum())
        mc = int((inside & certain).sum())
        if TE > tL:
            integrand[i] = increment * sum(likelihood_each(w, TE, n, m, mc, model) for w in omegas)
    grid_years = t_min + tLV * (end - t_min)
    post = integrand / integrand.sum()
    cdf = np.cumsum(post)
    pick = lambda q: float(grid_years[min(np.searchsorted(cdf, q), len(cdf) - 1)])
    return {'years': grid_years.tolist(), 'integrand': integrand.tolist(),
            'max_integrand_year': float(grid_years[integrand.argmax()]),
            'median': pick(0.5), 'lower': pick(0.025), 'upper': pick(0.975),
            'last_certain': float(t_cert), 'n': n,
            'bayes_factor_extinct': float(integrand.sum() * increment2 / integrand[-1]) if integrand[-1] > 0 else None}
