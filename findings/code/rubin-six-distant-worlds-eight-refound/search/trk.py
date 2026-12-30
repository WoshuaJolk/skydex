# joins the dots of each slow drifter into one night-track, and finds the nearest distance at which it would still be bound to the Sun
import sys,glob,re; import numpy as np,pandas as pd,multiprocessing as mp
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
import one; from kep import obs,GM
AS=206264.806; Z=np.geomspace(1.2,400,260)
def job(a):
    fn,SG=a; g=one.run((fn,SG))
    if g is None or not len(g): return None
    d=one.load(fn); n=int(re.search(r'n(\d+)',fn)[1]); u,inv=np.unique(np.r_[g.i.values,g.j.values],return_inverse=True); m=len(g); c=connected_components(coo_matrix((np.ones(m),(inv[:m],inv[m:])),shape=(len(u),)*2))[1]; out=[]
    for k in range(c.max()+1):
        s=np.sort(u[c==k]); q=d.iloc[s].drop_duplicates('visit')
        for _ in range(4):
            if len(q)<2: break
            t0=q.mjd.mean(); T=(q.mjd.values-t0)*24; cd=np.cos(np.radians(q.dec.mean())); X=((q.ra.values-q.ra.values[0]+180)%360-180)*cd*3600; Y=(q.dec.values-q.dec.values[0])*3600; A=np.c_[np.ones(len(q)),T]; bx,by=(np.linalg.lstsq(A,v,rcond=None)[0] for v in (X,Y)); e=np.hypot(X-A@bx,Y-A@by); 
            if len(q)>2 and e.max()>max(.4,3*np.median(e)): q=q[e<e.max()]
            else: break
        if len(q)<2: continue
        sn=.13/np.sqrt(np.sum((T-T.mean())**2)); ra0=q.ra.values[0]+bx[0]/3600/cd; de0=q.dec.values[0]+by[0]/3600; a,b=np.radians(ra0),np.radians(de0)
        L=np.array([np.cos(b)*np.cos(a),np.cos(b)*np.sin(a),np.sin(b)]); E=np.array([-np.sin(a),np.cos(a),0]); N=np.cross(L,E); h=.02; O=obs(np.array([t0-h,t0,t0+h])); Ve=SG*(O[2]-O[0])/(2*h); R=O[1]
        rate=(bx[1]*E+by[1]*N)*24/AS; vt=Z[:,None]*rate+(Ve-(Ve@L)*L); w=np.linalg.norm(vt,axis=1); slack=2.5*sn*24/AS*Z; X3=R+Z[:,None]*L; rh=np.linalg.norm(X3,axis=1); ok=np.maximum(0,w-slack)<np.sqrt(2*GM/rh)
        if not ok.any(): continue
        # best guess: speed nearest to a circular, forward orbit
        circ=np.sqrt(GM/rh); pro=np.cross(X3,vt)[:,2]>0; cost=np.abs(np.log(np.maximum(w,1e-6)/circ))+np.where(pro,0,1.); cost[~ok]=99; b_=cost.argmin(); mg=q.mag.median()
        out.append(dict(night=n,nd=len(q),t=t0,ra=ra0%360,dec=de0,vx=bx[1],vy=by[1],sn=sn,sig=np.hypot(bx[1],by[1])/sn,span=np.ptp(T),rms=np.sqrt(np.mean(e**2)),zmin=Z[ok].min(),zb=Z[b_],zmax=Z[ok].max(),mag=mg,dm=np.ptp(q.mag),H=mg-5*np.log10(Z[b_]*rh[b_]),Hmin_=mg-5*np.log10(Z[ok].min()*rh[ok].min()),el=np.degrees(np.arccos(np.clip(-L@R/np.linalg.norm(R),-1,1))),ids=q.measurement_id.tolist()))
    return pd.DataFrame(out)
if __name__=='__main__':
    F=sorted(glob.glob('yr/n*.parquet'))
    for SG in (1,-1):
        with mp.get_context('spawn').Pool(5) as p: G=pd.concat([x for x in p.map(job,[(f,SG) for f in F],chunksize=1) if x is not None],ignore_index=True)
        G.to_pickle(f'trk{SG}.pkl'); f=G[(G.zmin>26)&(G.rms<.3)]; print('real' if SG==1 else 'control','tracks',len(G),'| surely distant',len(f),'with 3+ dots',(f.nd>=3).sum(),'| H<5',(f.H<5).sum(),'| nights',f.night.nunique())
        print(f.sort_values('nd',ascending=False).head(int(sys.argv[1]) if len(sys.argv)>1 else 12).drop(columns=['ids','Hmin_','t']).round(2).to_string(index=False))
