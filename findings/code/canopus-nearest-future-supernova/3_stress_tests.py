# repeats the simulation with one assumption changed at a time (600 draws each, four at once)
from simulate import *; import tracks; from concurrent.futures import ProcessPoolExecutor
OLD={'Chi Ophiuchi':{8:-19.,9:2.9},'Kappa Scorpii A':{8:-14.,9:3.4},'Kappa Scorpii B':{8:-14.,9:3.4}}
TESTS=[('standard',{},''),('Galaxy model B',dict(model='B'),''),('explode above 8.0 Suns',dict(thr=(8.,.3)),''),('explode above 9.5 Suns',dict(thr=(9.5,.3)),''),('explode above 10.5 Suns',dict(thr=(10.5,.3)),''),
('catalogue speeds Chi Oph -19, Kappa Sco -14',dict(over=OLD),''),('Zeta Oph speed -9',dict(over={'Zeta Ophiuchi':{8:-9.}}),''),('cool giants kept',dict(cool=True),''),('temperatures looser',dict(wide=.03),''),('another random seed',dict(seed=5),''),
('star models without rotation',{},'n'),('star models with rotation',{},'r')]
def one(t):
    name,kw,rot=t
    S=dict(tracks.R)
    if rot: tracks.R['n']=tracks.R['r']=S[rot]
    o,T,D=run(N=600,**kw); tracks.R.update(S); s=name.ljust(46)
    for tm in (2,10):
        X=np.where(T<tm,D,np.inf); k=X.argmin(0); md=X.min(0); ok=np.isfinite(md); c=pd.Series(o.name.values[k[ok]]).value_counts().head(3)/len(md)
        s+=f'| {tm} Myr: {np.median(md):.0f} pc, <50 {np.mean(md<50):.3f} <75 {np.mean(md<75):.3f} <100 {np.mean(md<100):.2f} '+', '.join(f'{a} {b:.2f}' for a,b in c.items())+' '
    return s
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex:
        for s in ex.map(one,TESTS): print(s,flush=True)
