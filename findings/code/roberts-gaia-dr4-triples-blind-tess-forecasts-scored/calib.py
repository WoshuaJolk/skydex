"""Same-sector check: time one past sector from Roberts' pipeline light curve and from a TESScut cutout.
usage: python calib.py <rv2 dir> <data dir> <out dir>"""
import sys, os, numpy as np, pandas as pd
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'score.py'), encoding='utf-8').read().split('rows, fits_ = [], []')[0]
exec(src)
L = pd.read_csv(f'{D}/cal/list.csv', dtype={'source_id': str}); out = []
for _, r in L.iterrows():
    sid = r.source_id; P = c.loc[sid, 'P_eclipse_d']; mm = m[m.source_id == sid]
    past = []
    for _, x in mm.iterrows():
        p = os.path.join(D, 'lc', sid, x.mast_uri.split('/')[-1])
        try: t, f = read_lc(p, x.flux_column); past.append((int(x.sector), t, f))
        except Exception: pass
    T0 = past[0][1][0]
    tpl = template(np.concatenate([((t-T0)/P) % 1 for _, t, f in past]), np.concatenate([f for _, t, f in past]))
    t, f = [(t, f) for s, t, f in past if s == r.sector][0]; a, ea = shift(t, f, tpl, P, T0)
    tc, fc = read_cut(f'{D}/cal/{sid}_s{r.sector}.zip'); b_, eb = shift(tc, fc, tpl, P, T0)
    out.append(dict(source_id=sid, TIC=int(c.loc[sid, 'TIC']), sector=r.sector, pipeline_s=a*86400, pipeline_err_s=ea*86400, tesscut_s=b_*86400, tesscut_err_s=eb*86400, diff_s=(b_-a)*86400))
d = pd.DataFrame(out); d.to_csv(f'{O}/calibration_same_sector.csv', index=False); print(d.round(1).to_string())
print('median diff', round(d.diff_s.median(), 1), 's; MAD', round(1.4826*np.median(abs(d.diff_s-d.diff_s.median())), 1), 's')
