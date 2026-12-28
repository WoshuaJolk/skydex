"""Phase test (P8 of Meads' sealed prediction) with the Gaia DR4 orbits of 3139169816871390976.
O-C = c0 + c1*E + A * [ (1-e^2)/(1+e cos nu) sin(nu+w) + e sin w ]   (light-travel time, Irwin 1952)
P, T_peri, e and w are fixed to Gaia DR4; only c0, c1 and A are fitted (linear least squares).
DR4 t_periastron is relative to the reference epoch J2017.5 = JD 2457936.875.
"""
import os, json
import numpy as np, pandas as pd
from scipy.stats import chi2 as C2
from scipy.optimize import least_squares
H = os.path.dirname(os.path.abspath(__file__))
d = pd.read_csv(os.path.join(H, 'times.csv')).sort_values('bjd')
t, E, y, s = d.bjd.values, d.E.values, d.oc_min.values, d.err_min.values
JREF = 2457936.875

def shape(t, P, Tp, e, w):
    M = 2 * np.pi * (t - Tp) / P
    Ea = M.copy()
    for _ in range(50): Ea = Ea - (Ea - e * np.sin(Ea) - M) / (1 - e * np.cos(Ea))
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(Ea / 2), np.sqrt(1 - e) * np.cos(Ea / 2))
    w = np.radians(w)
    return (1 - e**2) / (1 + e * np.cos(nu)) * np.sin(nu + w) + e * np.sin(w)

def linfit(X):
    W = 1 / s; A = X * W[:, None]; b = y * W
    p, *_ = np.linalg.lstsq(A, b, rcond=None)
    cov = np.linalg.inv(A.T @ A); r = y - X @ p
    return p, np.sqrt(np.diag(cov)), float(np.sum((r / s) ** 2))

one = np.ones_like(E); Ec = E - E.mean()
res = {}
p, pe, c = linfit(np.c_[one, Ec]); res['linear'] = dict(chi2=c, dof=len(y) - 2)
p, pe, c = linfit(np.c_[one, Ec, Ec**2]); res['quadratic'] = dict(chi2=c, dof=len(y) - 3)
cases = {
    'DR4 astrometric orbit, w_EB = w_phot + 180 (Meads rule)': (1655.548, JREF - 722.443, 0.5668, 221.33 + 180),
    'DR4 astrometric orbit, w_EB = w_phot': (1655.548, JREF - 722.443, 0.5668, 221.33),
    'DR4 RV orbit of the bright star, w_EB = w_RV + 180': (1704.475, JREF - 794.661, 0.4717, 29.11 + 180),
}
for k, (P, Tp, e, w) in cases.items():
    p, pe, c = linfit(np.c_[one, Ec, shape(t, P, Tp, e, w)])
    res[k] = dict(chi2=c, dof=len(y) - 3, A_min=p[2], A_err=pe[2], P_d=P, Tp=Tp, e=e, w_EB=w % 360)
# Monte Carlo over the DR4 errors (astrometric orbit, Meads rule)
rng = np.random.default_rng(1); cs = []; As = []
for _ in range(2000):
    P = rng.normal(1655.548, 90.03); Tp = JREF + rng.normal(-722.443, 34.03); e = np.clip(rng.normal(0.5668, 0.1454), 0, 0.95); w = rng.normal(221.33, 9.38) + 180
    p, pe, c = linfit(np.c_[one, Ec, shape(t, P, Tp, e, w)]); cs.append(c); As.append(p[2])
cs = np.array(cs); As = np.array(As)
res['MC astrometric (Meads rule)'] = dict(chi2_median=float(np.median(cs)), chi2_16_84=[float(np.percentile(cs, 16)), float(np.percentile(cs, 84))], frac_pass=float(np.mean(cs <= C2.ppf(0.99, len(y) - 3))), frac_A_positive=float(np.mean(As > 0)))
# free light-travel-time fit for comparison
def rfree(q):
    P, Tp, e, w, c0, c1, A = q
    return (y - (c0 + c1 * Ec + A * shape(t, P, Tp, np.clip(e, 0, 0.95), w))) / s
best = None
for P0 in (1300, 1650, 2000, 2600):
    for w0 in (0, 90, 180, 270):
        r = least_squares(rfree, [P0, 2457200, 0.3, w0, 0, 0, 15], bounds=([800, 2455000, 0, -720, -100, -1, 0], [5000, 2461000, 0.95, 720, 100, 1, 200]))
        if best is None or r.cost < best.cost: best = r
res['free LTT fit'] = dict(chi2=2 * best.cost, dof=len(y) - 7, P_d=best.x[0], e=best.x[2], w=best.x[3] % 360, A_min=best.x[6])
res['chi2_99pct_threshold_dof7'] = float(C2.ppf(0.99, len(y) - 3))
# expected amplitude from DR4 masses: a_EB sin i / c with m3 = m1 (bright star) 1.03-1.37, inner pair 0.98-2.80 Msun
amps = []
for _ in range(5000):
    m3 = rng.uniform(1.03, 1.37); m12 = rng.uniform(0.98, 2.80); P = rng.normal(1655.5, 90) / 365.25
    a = ((m3 + m12) * P**2) ** (1 / 3); aeb = a * m3 / (m3 + m12); i = np.radians(rng.normal(96.58, 2.22))
    amps.append(aeb * abs(np.sin(i)) * 499.005 / 60)
res['expected_A_min_from_DR4_masses'] = [float(np.percentile(amps, q)) for q in (2.5, 50, 97.5)]
json.dump(res, open(os.path.join(H, 'ltt_result.json'), 'w'), indent=1, default=float)
for k, v in res.items(): print(k, {a: (round(b, 3) if isinstance(b, float) else b) for a, b in v.items()} if isinstance(v, dict) else v)
