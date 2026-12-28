"""Compare new TESS eclipse times of TIC 101816646 with the sealed forecast (doi:10.5281/zenodo.25445862)."""
import json, sys, numpy as np, pandas as pd
f = json.load(open(sys.argv[1]))['101816646']; d = pd.read_csv(sys.argv[2]); OFF = float(sys.argv[3])  # method offset, min
p = np.array(f['params']); C = np.array(f['cov']); T0l, Pl = f['q0']
def kv(t, P, Tp, e):
    M = 2*np.pi*(t-Tp)/P; E = M + e*np.sin(M)
    for _ in range(50): E = E - (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2), np.sqrt(1-e)*np.cos(E/2))
def pred(p, n):
    tt = p[0] + p[1]*n
    for _ in range(3):
        v = kv(tt, p[3], p[4], p[5]); tt = p[0] + p[1]*n + p[2]*(1-p[5]**2)/(1+p[5]*np.cos(v))*np.sin(v+p[6])
    return tt
d['t_corr'] = d.time_btjd - OFF/1440
d['model'] = pred(p, d.E.values); d['lin'] = T0l + Pl*d.E
rng = np.random.default_rng(1); D = rng.multivariate_normal(p, C, 4000, method='eigh')
sd = np.array([pred(x, d.E.values) for x in D]).std(0)*1440*1.5      # x1.5 as in the sealed note
d['O_minus_model'] = (d.t_corr - d.model)*1440; d['O_minus_lin'] = (d.t_corr - d.lin)*1440; d['model_sd'] = sd
d['third_minus_none'] = (d.model - d.lin)*1440
new = d[d.sector > 99]; d.to_csv(sys.argv[4], index=False)
out = {}
for s, g in d.groupby('sector'):
    w = 1/g.err_min**2
    out[int(s)] = dict(n=len(g), mean_O_minus_model=round(float((g.O_minus_model*w).sum()/w.sum()), 2),
                       mean_O_minus_linear=round(float((g.O_minus_lin*w).sum()/w.sum()), 2),
                       stat_err=round(float(np.sqrt(1/w.sum()) * max(1, np.sqrt((((g.O_minus_model-(g.O_minus_model*w).sum()/w.sum())/g.err_min)**2).sum()/(len(g)-1)))), 2),
                       forecast_sd=round(float(g.model_sd.mean()), 2), third_minus_none=round(float(g.third_minus_none.mean()), 2))
print(json.dumps(out, indent=1)); json.dump(out, open(sys.argv[5], 'w'), indent=1)
