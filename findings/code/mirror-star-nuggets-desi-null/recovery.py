"""Counts the planted spectra that came back, per model and signal-to-noise bin: data/plant_models.parquet -> recovery_models.csv"""
import pandas as pd

d = pd.read_parquet('data/plant_models.parquet')
d = d[d.sn > 0]
d['share'] = d.D / (d.c0 - d.npix)
rows = []
for j, g in d.groupby('j'):
    for sn, k in g.groupby(pd.cut(g.sn, [0, 2, 3, 4, 5, 6, 7, 8, 10, 12, 16, 20, 30, 999]), observed=True):
        rows.append(dict(M_G=round(k.MGm.iloc[0], 3), bp_rp=round(k.colm.iloc[0], 3), sn_from=sn.left, sn_to=sn.right, sn_median=round(k.sn.median(), 3),
                         planted=len(k), recovered=int(k.ok.sum()), misfit_above_0p548=int((k.ok & (k.share > .548)).sum())))
pd.DataFrame(rows).to_csv('recovery_models.csv', index=False)
