"""Offline numerical checks of Webb imaging and motion, from archived fit tables."""
from pathlib import Path
import os,numpy as np,pandas as pd
os.chdir(Path(__file__).resolve().parent)
import trial
def test():
 b=pd.read_csv('blind.csv')
 assert len(b)==2 and (~b.rev & b.passed & b.distinct & b.hits.eq(12)).all()
 census=pd.read_csv('search.csv')
 print('Groups examined, all passing forward and reverse',len(census),census.passes.sum()-census.reverse.sum(),census.reverse.sum())
 print('Blind scores',b.combined.round(3).values)
 f=pd.read_csv('future.csv');f=f[f.tag==b.tag.iloc[1]]
 assert f.inside.all() and not (f.already|f.searched).any()
 print('Covered predictions',f.rho.nunique(),f.obs_id.nunique())
 h=pd.read_csv('holdout_difference.csv').iloc[0]
 assert h['ge']==0 and h.N==106351 and h.pos==12
 print('Holdout rank and best comparison',h.score,h.best)
 q=pd.read_csv('ramp.csv');p=pd.read_csv('phasefit.csv')
 z=pd.read_csv('centroid-strict.csv')
 assert set(z.obs_id)==set(q.obs_id) and len(z)==24
 print('Largest independent centroid offset vs extraction seed, arcsec',z.offset.max())
 print('Centers separated by',24*np.diff(p.mjd)[0],'hours. Time span',24*np.ptp(q.mjd.to_numpy()))
 print('Separation in arcseconds',np.hypot(np.diff(p.ra)[0]*np.cos(np.radians(p.de.mean())),np.diff(p.de)[0])*3600)
 for k,s in zip(('first','second','all'),[slice(12),slice(12,24),slice(24)]):
    x=q.iloc[s];u=x[['raw','cross']].sum().values/np.sqrt(len(x))
    v=pd.read_csv(k+'-scores.csv');assert np.allclose(v.iloc[0].values,u,atol=2.e-6)
    ctrl=v.along[1:].dropna()
    print(k,'along and across',u.round(4),'compared with',len(ctrl),'max',ctrl.max())
    assert u[0]>ctrl.max()
 m,X=trial.main()
 assert 35.5<X['rho']<35.6
 for k in ('standard','raw','spacious'):
    g=pd.read_csv(k+'-grid.csv').query('esc < 1')
    a=g[g.chi<=g.chi.min()+3.842]
    print(k,'profile limits, au',a.rho.min(),a.rho.max())
    if k=='standard':
        assert len(g)>200
        for i in np.linspace(0,len(g)-1,5).astype(int):
            r=g.iloc[i]
            chi=m.optimize(r.rho,r.rad)['chi']
            assert abs(chi-r.chi)<.002
 w=pd.read_csv('mpc.csv')
 assert np.allclose(np.hypot(w['first'],w.second)/np.sqrt(2),w.combined)
 print('Nearest nominal MPC orbit',w.name.iloc[0],w.combined.iloc[0])
 print(pd.read_csv('moving-main.csv').query("part=='all'")[['band','flux','sigma']].round(2).to_string(index=False))

q=pd.read_csv('ramp.csv')
a=pd.read_csv('centroid-strict.csv').merge(q[['obs_id','tag','mjd','band','vr','vd']])
data=[]
for (tag,k),n in a.groupby(['tag','band']):
 n=n.sort_values('mjd')
 W=n.iloc[0];d=n.iloc[-1]
 u=np.array([W.vr,W.vd]);u/=np.linalg.norm(u)
 delta=np.array([(d.ra-W.ra)*np.cos(np.radians(W.de)),d.de-W.de])*3600
 data.append([tag,k,(d.mjd-W.mjd)*86400,delta@u,delta@[-u[1],u[0]]])
x=pd.DataFrame(data,columns=['tag','band','dt_s','along','across']);print(x.round(4).to_string(index=False))

assert len(x)==8 and x.along.min()>.217 and x.across.abs().max()<.018
if __name__=='__main__':test()

assert len(pd.read_csv('cone.csv'))==21
a=pd.read_csv('separations.csv')
assert len(a)==16 and (a.sampled==6433).all() and a.offset_arcsec.min()>1880
b=pd.read_csv('roman-distance.csv')
assert len(b)==265 and b.offset_arcsec.min()>579
print("Verified saved proximity checks for 21 cards and 265 Roman rows.")
