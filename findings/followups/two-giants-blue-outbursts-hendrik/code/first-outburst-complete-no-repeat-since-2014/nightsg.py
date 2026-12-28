"""ASAS-SN g nights of a star as flux relative to its quiet level, each camera on its own level"""
import pandas as pd,numpy as np
def nights(f,q0=(58350,58560),q1=(59050,60400)):
    d=pd.read_csv(f,comment='#');d=d[(d.aperture==d.aperture.min())&(d.band=='g')&(d.flux_err>0)&(d.quality!=99)].copy();d['mjd']=d.bjd-2400000.5
    d=d[d.flux_err<d.flux_err.median()*3];q=d[d.mjd.between(*q0)|d.mjd.between(*q1)];ref=q.groupby('camera').flux.median();d['f']=d.flux/d.camera.map(ref);d['e']=d.flux_err/d.camera.map(ref);d=d[np.isfinite(d.f)]
    n=d.groupby([d.mjd.round(),'camera']).agg(t=('mjd','mean'),f=('f','median'),n=('f','size'),e=('e','median'));n['e']=n.e/np.sqrt(n.n);n=n[n.f.between(-1,5)]
    g=n.groupby(level=0).apply(lambda k:pd.Series(dict(t=k.t.mean(),f=np.average(k.f,weights=1/k.e**2),e=(1/(1/k.e**2).sum())**.5,n=k.n.sum())));s=g[(g.t.between(*q1))];sc=1.48*np.median(abs(s.f-s.f.median())/s.e);g['e']*=max(sc,1);return g.reset_index(drop=True)
if __name__=='__main__':
    n=nights('g1.csv');k=n[n.t.between(58500,59050)];b=k.groupby((k.t//7)*7).apply(lambda q:pd.Series(dict(t=q.t.mean(),f=np.average(q.f,weights=1/q.e**2),e=(1/(1/q.e**2).sum())**.5)))
    print(' '.join(f'{t:.0f}:{f:.2f}±{e:.2f}' for t,f,e in b.values));n.round(4).to_csv('nights_g1.csv',index=False)
