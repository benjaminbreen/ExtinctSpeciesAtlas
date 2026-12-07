"""Stochastic population model for Steller's sea cow on the Commander Islands, 1741 onward.

A female-only, age-structured model with yearly steps and demographic stochasticity:
- births: each adult female (age >= maturity) calves with probability 1/calving_interval,
  half of calves female;
- survival: calves (age 0) survive with s_calf, older animals with s_adult, up to max_age;
- background trend: survival of all ages is scaled so that the population would change by
  `lam_background` per year without hunting (1.0 = stable; <1 = the declining population
  some readings of the genomic data imply);
- inbreeding: fecundity and calf survival are reduced by a factor (1 - inbreeding_cost);
- hunting: in each year the recorded kill (from the voyage record), multiplied by the
  struck-and-lost factor, is removed; half the animals killed are female, taken at random
  among animals aged 1 and over. If fewer animals exist than the hunters would take, all are
  taken (the record cannot then be met, which is tallied).

Survival values are rescaled so that the life table without hunting gives exactly
lam_background; the inputs set the shape of the life table, not its growth rate.
"""
import numpy as np


def leslie_lambda(s_calf, s_adult, fec, maturity, max_age):
    """Growth rate of the female life table (dominant eigenvalue)."""
    n = max_age + 1
    L = np.zeros((n, n))
    for a in range(n):
        if a >= maturity:
            L[0, a] = fec
        if a + 1 < n:
            L[a + 1, a] = s_calf if a == 0 else s_adult
    vals, vecs = np.linalg.eig(L)
    i = np.argmax(vals.real)
    v = np.abs(vecs[:, i].real)
    return vals[i].real, v / v.sum()


def calibrate(p):
    """Scale survival so that the life table grows at p['lam_background']; returns rates and
    the stable age distribution."""
    fec = 0.5 / p['calving_interval'] * (1 - p.get('inbreeding_cost', 0.0))
    s_calf0 = p['s_calf'] * (1 - p.get('inbreeding_cost', 0.0))
    target = p.get('lam_background', 1.0)
    lo, hi = 0.0, 1.5
    for _ in range(60):
        k = (lo + hi) / 2
        lam, _ = leslie_lambda(min(s_calf0 * k, 0.999), min(p['s_adult'] * k, 0.999), fec, p['maturity'], p['max_age'])
        lo, hi = (k, hi) if lam < target else (lo, k)
    k = (lo + hi) / 2
    s_calf, s_adult = min(s_calf0 * k, 0.999), min(p['s_adult'] * k, 0.999)
    lam, stable = leslie_lambda(s_calf, s_adult, fec, p['maturity'], p['max_age'])
    return {'fec': fec, 's_calf': s_calf, 's_adult': s_adult, 'lam': lam, 'stable': stable,
            'scale': k, 'feasible': abs(lam - target) < 1e-3}


def run(p, kills, start=1741, end=1900, reps=1000, seed=0):
    """Simulate `reps` populations. `kills` maps year -> animals landed (both sexes).

    Returns the share extinct by given years, the extinction-year distribution, and how
    often the recorded kills could not be met (population ran out first)."""
    rng = np.random.default_rng(seed)
    c = calibrate(p)
    n_age = p['max_age'] + 1
    years = np.arange(start, end + 1)
    ext_year = np.full(reps, np.inf)
    shortfall = np.zeros(reps, dtype=bool)
    traj = np.zeros((reps, len(years)))
    for r in range(reps):
        females = rng.multinomial(int(round(p['N0'] / 2)), c['stable']).astype(np.int64)
        for i, y in enumerate(years):
            total = females.sum()
            traj[r, i] = 2 * total
            if total == 0:
                ext_year[r] = min(ext_year[r], y)
                continue
            # hunting
            k = kills.get(int(y), 0) * p.get('struck_lost', 1.0)
            if k > 0:
                take_f = rng.binomial(int(round(k)), 0.5)
                pool = females.copy()
                pool[0] = 0
                if take_f > pool.sum():
                    shortfall[r] = True
                    take_f = pool.sum()
                if take_f > 0:
                    removed = rng.multivariate_hypergeometric(pool, take_f)
                    females -= removed
            # breeding then survival
            mothers = females[p['maturity']:].sum()
            calves = rng.binomial(mothers, c['fec'])
            surv = np.empty(n_age, dtype=np.int64)
            surv[0] = rng.binomial(females[0], c['s_calf'])
            surv[1:] = rng.binomial(females[1:], c['s_adult'])
            females = np.concatenate([[calves], surv[:-1]])
            if females.sum() == 0:
                ext_year[r] = y + 1
    return {'calibration': {k: (float(v) if np.ndim(v) == 0 else None) for k, v in c.items()},
            'ext_year': ext_year, 'shortfall': shortfall, 'trajectories': traj, 'years': years}


def summary(res, by=(1768, 1780, 1800, 1850)):
    e = res['ext_year']
    finite = e[np.isfinite(e)]
    return {'p_extinct_by': {y: float(np.mean(e <= y)) for y in by},
            'median_extinction': float(np.median(e)) if np.mean(np.isfinite(e)) > 0.5 else None,
            'p_kills_not_met': float(res['shortfall'].mean()),
            'lam_without_hunting': res['calibration']['lam'],
            'n_extinct': int(len(finite))}
