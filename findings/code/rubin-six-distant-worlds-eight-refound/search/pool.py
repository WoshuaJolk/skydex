import pandas as pd,numpy as np
from idt import ident
for s in (1,-1):
    G=pd.read_pickle(f'trk{s}.pkl'); f=G[(G.rms<.3)&(G.zb>25)&(G.el>130)&(G.dm<1)]; print('real' if s==1 else 'control',len(f),pd.crosstab(np.digitize(f.el,[135,150,165]),f.nd>=3).values.tolist(),f.night.value_counts().head(8).to_dict())
G=pd.read_pickle('trk1.pkl'); f=G[(G.rms<.3)&(G.zb>25)&(G.el>130)&(G.dm<1)].copy()
o=pd.read_pickle('who.pkl'); import pickle; P=pickle.load(open('chase.pkl','rb'))[1]; used=set().union(*[set(P[k].measurement_id) for k in o.key]); f=f[[not(set(x)&used) for x in f.ids]].reset_index(drop=True); print('new tracks not yet looked at',len(f)); f=ident(f); f.to_pickle('pool.pkl')
print('official',(f.mpc!='').sum(),'not checked',(f.mpc=='NOT CHECKED').sum(),'unmatched',(f.mpc=='').sum()); u=f[f.mpc=='']; print(u.night.value_counts().to_dict()); print(u.sort_values('H').head(25)[['night','nd','ra','dec','vx','vy','sn','zmin','zb','zmax','mag','H','el']].round(2).to_string(index=False))
