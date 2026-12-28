"""Forecast of the primary-eclipse O-C (minutes, relative to BJD 2458504.38648 + 0.6764915 E)
for TESS sector 111 (estimated BJD 2461318-2461345, about Oct-Nov 2026) and Meads' season E = 4263,
using the Gaia DR4 orbits with errors propagated (2000 draws, c0, c1 and A refitted each time)."""
import os, json, numpy as np, pandas as pd
import ltt as L   # reuses shape(), data and linfit (prints its own results first)
rng = np.random.default_rng(2)
T0, P0 = 2458504.38648, 0.6764915
tgt = {'TESS S111 (BJD ~2461331)': 2461331.0, 'Meads season E=4263 (BJD 2461388)': T0 + 4263 * P0, 'E=4803 (BJD 2461753)': T0 + 4803 * P0}
def draws(kind):
    out = {k: [] for k in tgt}
    for _ in range(2000):
        if kind == 'rv':
            P = rng.normal(1704.475, 59.78); Tp = L.JREF + rng.normal(-794.661, 38.70); e = np.clip(rng.normal(0.4717, 0.0910), 0, 0.95); w = rng.normal(29.11, 9.85) + 180
        else:
            P = rng.normal(1655.548, 90.03); Tp = L.JREF + rng.normal(-722.443, 34.03); e = np.clip(rng.normal(0.5668, 0.1454), 0, 0.95); w = rng.normal(221.33, 9.38)
        X = np.c_[L.one, L.Ec, L.shape(L.t, P, Tp, e, w)]
        p, pe, c = L.linfit(X)
        p = rng.multivariate_normal(p, np.linalg.inv((X / L.s[:, None]).T @ (X / L.s[:, None])))
        for k, tt in tgt.items():
            E = np.round((tt - T0) / P0)
            out[k].append(p[0] + p[1] * (E - L.E.mean()) + p[2] * L.shape(np.array([tt]), P, Tp, e, w)[0])
    return {k: [round(float(np.percentile(v, q)), 1) for q in (2.5, 16, 50, 84, 97.5)] for k, v in out.items()}
res = {'RV orbit (w_EB = w_RV + 180)': draws('rv'), 'astrometric orbit (w_EB = w_phot)': draws('astro')}
json.dump(res, open(os.path.join(L.H, 'forecast.json'), 'w'), indent=1)
print(json.dumps(res, indent=1))
