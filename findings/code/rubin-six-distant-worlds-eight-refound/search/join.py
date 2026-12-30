# is an unlisted 2026 object the same as a known 2025 one? fit one orbit to both sets of sightings
import pickle,json,requests,os,time,sys,numpy as np,pandas as pd,multiprocessing as mp,concurrent.futures as cf
from astropy.time import Time; from astropy.coordinates import EarthLocation,get_body_barycentric; import astropy.units as u
from scipy.optimize import least_squares; from kep import radec,EPS
GMB=0.01720209895**2*1.0013418; AS=206264.806
def bobs(t):  # barycentric place of Rubin, times in TAI
    t=np.atleast_1d(t); T=Time(t,format='mjd',scale='tai'); loc=EarthLocation.from_geodetic(-70.7494*u.deg,-30.2446*u.deg,2663*u.m); e=get_body_barycentric('earth',T); g=loc.get_gcrs_posvel(T)[0]; return np.array([(e.x+g.x).to_value(u.au),(e.y+g.y).to_value(u.au),(e.z+g.z).to_value(u.au)]).T
def prop(y,T):
    X,V=y[:3],y[3:]; r=np.linalg.norm(X); a=1/(2/r-V@V/GMB); n=np.sqrt(GMB/abs(a)**3); 
    if a<0: return X+V*T[:,None]
    s=X@V/np.sqrt(GMB*a); ec=1-r/a; M=n*T; E=M.copy()
    for _ in range(30): E-=(E-ec*np.sin(E)+s*(1-np.cos(E))-M)/(1-ec*np.cos(E)+s*np.sin(E))
    f=1-a/r*(1-np.cos(E)); g=T+(np.sin(E)-E)/n; return f[:,None]*X+g[:,None]*V
def res(y,t,t0,ra,dec,O,w):
    T=t-t0; Q=prop(y,T)-O; lt=np.linalg.norm(Q,axis=1)*.0057755183; Q=prop(y,T-lt)-O; d=np.linalg.norm(Q,axis=1); a=np.degrees(np.arctan2(Q[:,1],Q[:,0])); b=np.degrees(np.arcsin(Q[:,2]/d)); return np.r_[((a-ra+180)%360-180)*np.cos(np.radians(dec))*3600/w,(b-dec)*3600/w]
def orbit(t,ra,dec,z0s,w):
    O=bobs(t); t0=t.mean(); best=None; k=np.argsort(t); i,j=k[0],k[-1]; un=lambda a,d:np.array([np.cos(np.radians(d))*np.cos(np.radians(a)),np.cos(np.radians(d))*np.sin(np.radians(a)),np.sin(np.radians(d))])
    for z in z0s:
        A=O[i]+z*un(ra[i],dec[i]); B=O[j]+z*un(ra[j],dec[j]); V=(B-A)/(t[j]-t[i]); y0=np.r_[A+V*(t0-t[i]),V]
        if V@V>2*GMB/np.linalg.norm(A): V*=np.sqrt(GMB/np.linalg.norm(A))/np.linalg.norm(V); y0=np.r_[A+V*(t0-t[i]),V]
        try: s=least_squares(res,y0,args=(t,t0,ra,dec,O,w),x_scale=np.r_[np.ones(3)*1.,np.ones(3)*1e-4],method='trf',max_nfev=150)
        except Exception: continue
        if best is None or s.cost<best.cost: best=s
    return best,t0
def elem(y):
    X,V=y[:3],y[3:]; R=np.array([[1,0,0],[0,np.cos(EPS),np.sin(EPS)],[0,-np.sin(EPS),np.cos(EPS)]]); X,V=R@X,R@V; r=np.linalg.norm(X); a=1/(2/r-V@V/GMB); h=np.cross(X,V); e=np.linalg.norm(np.cross(V,h)/GMB-X/r); return a,e,a*(1-e),np.degrees(np.arccos(h[2]/np.linalg.norm(h))),r
def mpcobs(d):
    fn='mo/'+d.replace(' ','_')+'.json'
    if not os.path.exists(fn):
        for _ in range(3):
            try:
                r=requests.get('https://data.minorplanetcenter.net/api/get-obs',json={'desigs':[d],'output_format':['ADES_DF']},timeout=60); 
                if r.status_code==200: open(fn,'w').write(r.text); break
            except Exception: pass
            time.sleep(1.5)
    try: j=json.load(open(fn)); x=pd.DataFrame(j[0]['ADES_DF']); 
    except Exception as e: return None
    x['t']=Time(x.obstime.str.replace('Z','').tolist(),scale='utc').tai.mjd; x['ra']=x.ra.astype(float); x['dec']=x.dec.astype(float); return x
def one_(a):
    lab,A,known,X,z=a; t=np.r_[A.mjd.values.astype(float),X.t.values]; ra=np.r_[A.ra.values,X.ra.values]; dec=np.r_[A.dec.values,X.dec.values]; w=np.r_[np.full(len(A),.1),np.where(X.stn=='X05',.1,.35)]; s,t0=orbit(t,ra,dec,[z*.9,z,z*1.1],w)
    if s is None: return None
    q=res(s.x,t,t0,ra,dec,bobs(t),1.); n=len(t); e=np.hypot(q[:n],q[n:]); a_,ec,qq,inc,r=elem(s.x); return dict(obj=lab,known=known,n26=len(A),n25=len(X),rms26=np.sqrt(np.mean(e[:len(A)]**2)),rms25=np.sqrt(np.mean(e[len(A):]**2)),worst=e.max(),arc=np.ptp(t),a=a_,e=ec,q=qq,inc=inc,r=r)
if __name__=='__main__':
    os.makedirs('mo',exist_ok=True); o,P=pickle.load(open('fin.pkl','rb')); d=pd.read_pickle('tno_all.pkl'); J=[]
    for i,r in o.iterrows():
        ra,de,D=radec(d,r.t); s=np.hypot(((ra-P[r.lab].ra.mean()+180)%360-180)*np.cos(np.radians(r.dec)),de-P[r.lab].dec.mean())*60; arc=d.data_arc.fillna(5).values; k=np.where((s<np.where(arc<120,150,15))&(D>r.zlo*.7)&(D<r.zhi*1.4))[0]; J+=[(r.lab,d.pdes[j],D[j],s[j]) for j in k]
    N=sorted({x[1] for x in J}); 
    with cf.ThreadPoolExecutor(4) as ex: X=dict(zip(N,ex.map(mpcobs,N)))
    print(len(J),'pairs to test;',len(N),'known objects, sightings found for',sum(v is not None for v in X.values()),flush=True)
    K=[(l,P[l],n,X[n],z) for l,n,z,s in J if X[n] is not None and len(X[n])]
    with mp.get_context('spawn').Pool(8) as p: R=[x for x in p.map(one_,K,chunksize=4) if x]
    v=pd.DataFrame(R); sp={(l,n):s for l,n,z,s in J}; v['off']=[sp[(a,b)] for a,b in zip(v.obj,v.known)]; v.to_pickle('join.pkl'); v=v.sort_values('worst'); pd.set_option('display.width',240); b=v.groupby('obj').head(2).sort_values(['obj','worst']); print(b.round(3).to_string(index=False)); print('objects with no pair tested:',sorted(set(o.lab)-set(v.obj)))
