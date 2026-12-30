# one-night search: dots that drift the way a world at 28-400 au must drift because the Earth moves
import numpy as np,pandas as pd,glob,re,sys,multiprocessing as mp
from scipy.spatial import cKDTree; from kep import obs,GM
AS=206264.806; SG=1
def load(fn):
    d=pd.read_parquet(fn)
    if len(d)<5: return None
    d=d.astype({'ra':float,'dec':float,'mjd':float}).dropna(subset=['ra','dec','mjd'])
    for c in ('isnegative','isdipole','pixelflags_streakcenter','pixelflags_edge'): d=d[~(d[c].astype(str).str.lower().isin(['true','1','1.0']))]
    d=d.drop_duplicates('measurement_id'); d=d[d.reliability.astype(float)>.5]; d['mag']=31.4-2.5*np.log10(np.clip(d.psfflux.astype(float),1,None)); return d[d.mag<24.3].sort_values('mjd').reset_index(drop=True)
def run(a):
    fn,SG=a
    n=int(re.search(r'n(\d+)',fn)[1]); d=load(fn)
    if d is None or len(d)<5: return None
    a,b=np.radians(d.ra.values),np.radians(d.dec.values); U=np.c_[np.cos(b)*np.cos(a),np.cos(b)*np.sin(a),np.sin(b)]; t=d.mjd.values; m=d.mag.values; vis=d.visit.values
    P=cKDTree(U).query_pairs(12/AS,output_type='ndarray')
    if not len(P): return None
    i,j=P[:,0],P[:,1]; sw=t[i]>t[j]; i,j=np.where(sw,j,i),np.where(sw,i,j); dt=(t[j]-t[i])*24; ok=(dt>.2)&(vis[i]!=vis[j])&(np.abs(m[i]-m[j])<1.0); i,j,dt=i[ok],j[ok],dt[ok]
    if not len(i): return None
    g=np.linspace(t.min()-.01,t.max()+.01,60); OG=obs(g); O=lambda x: np.c_[[np.interp(x,g,OG[:,k]) for k in range(3)]].T
    L=U[i]+U[j]; L/=np.linalg.norm(L,axis=1)[:,None]; E=np.cross([0,0,1],L); E/=np.linalg.norm(E,axis=1)[:,None]; N=np.cross(L,E); D=U[j]-U[i]; Oi=O(t[i]); dO=O(t[j])-Oi
    x=np.sum(D*E,1)*AS/dt; y=np.sum(D*N,1)*AS/dt                      # measured drift, arcsec/h
    px=-SG*np.sum(dO*E,1)*AS/dt; py=-SG*np.sum(dO*N,1)*AS/dt            # drift of a still object at 1 au
    p=np.hypot(px,py); sn=.13*np.sqrt(2)/dt; par=(x*px+y*py)/p; per=np.abs(x*py-y*px)/p; ir=par/p; el=np.degrees(np.arccos(np.clip(-np.sum(L*(-Oi/np.linalg.norm(Oi,axis=1)[:,None])*-1,1),-1,1)))
    el=np.degrees(np.arccos(np.clip(np.sum(L*(-Oi),1)/np.linalg.norm(Oi,axis=1),-1,1)))
    r=1/np.clip(ir,1e-4,1); vo=np.sqrt(2*GM/np.clip(r,5,None))*AS/24/r       # escape speed at that distance, arcsec/h
    k=(ir>1/400)&(ir<1/26)&(par>4.5*sn)&(per<vo+3*sn)&(p>60)
    o=pd.DataFrame(dict(night=n,i=i,j=j,ra=d.ra.values[i],dec=d.dec.values[i],t=t[i],dt=dt,x=x,y=y,sn=sn,r=r,per=per,p=p,el=el,mag=(m[i]+m[j])/2,dm=m[j]-m[i]))[k]; return o
if __name__=='__main__':
    F=sorted(glob.glob('yr/n*.parquet'))
    for SG in (1,-1):
        with mp.get_context('spawn').Pool(5) as p: G=pd.concat([x for x in p.map(run,[(f,SG) for f in F],chunksize=1) if x is not None],ignore_index=True)
        G['H']=G.mag-10*np.log10(G.r); G.to_pickle(f'one{SG}.pkl'); print('real' if SG==1 else 'control','pairs',len(G),'| elongation>130:',(G.el>130).sum(),'| and H<5.5:',((G.el>130)&(G.H<5.5)).sum(),'| nights',G.night.nunique())
