"""Author's three-body model (Zenodo 25111993), evaluated at the times of ASAS-3 and ASAS-SN."""
import ctypes,json,numpy as np,pandas as pd,os
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
H=os.path.dirname(os.path.abspath(__file__));Z=os.environ.get('BUNDLE',H+'/bundle')
lib=ctypes.CDLL(H+'/lib.so');dp=ctypes.POINTER(ctypes.c_double);ip=ctypes.POINTER(ctypes.c_int)
F=lib.eval_exact_v2;F.restype=ctypes.c_int
F.argtypes=[dp]+[ctypes.c_int]*4+[ctypes.c_double]*4+[dp,dp,ctypes.c_int,dp,dp,dp,ctypes.c_int,dp,dp,dp,ip,dp,dp,dp,dp]
z={k:v for k,v in np.load(Z+'/data/stage2_v2_fit_inputs.npz').items()}
S=json.load(open(Z+'/data/stage2_v2_summary.json'))['branches']
TR=float(z['T_REF']);TG=float(z['T_GAIA_REF']);D=lambda a:np.ascontiguousarray(a,float)
p=lambda a:a.ctypes.data_as(dp)
def ev(th,t=(),b=(),branch=0,h=0.055,x=0.0):
    """extra times t (BJD_TDB) with bands b; returns metrics of the author's data and the model flux at t"""
    m=z['clean_rv_mask'].astype(bool);tr,vr,er=[D(z[k][m]) for k in('t_rv_all','v_rv_all','e_rv_all')]
    n=len(t);T=D(np.r_[z['t_ph'],np.asarray(t,float)-TR]);f=D(np.r_[z['f_ph'],np.ones(n)]);e=D(np.r_[z['e_ph'],np.full(n,1e9)])
    B=np.ascontiguousarray(np.r_[z['b_ph'],np.asarray(b,int)],np.int32);X=D(np.r_[z['x_ph'],np.full(n,x)])
    o=np.zeros(24);pm=np.zeros(len(T));th=D(th);mu=D(z['mu8']);C=D(z['C8_inv'])
    rc=F(p(th),branch,0,0,1,0.,h,TR,TG,p(mu),p(C),len(tr),p(tr),p(vr),p(er),len(T),p(T),p(f),p(e),B.ctypes.data_as(ip),p(X),p(o),None,p(pm))
    return rc,o,pm[len(z['t_ph']):]
def asas3(f=H+'/asas3.csv'):
    d=pd.read_csv(f);c=SkyCoord(84.94057*u.deg,-21.05439*u.deg);lco=EarthLocation.from_geodetic(-70.692,-29.015,2280)
    # HJD (UTC) -> BJD (TDB): both light-time corrections are close to each other
    t=Time(d.hjd.values,format='jd',scale='utc',location=lco)
    d['t']=t.tdb.jd+(t.light_travel_time(c,'barycentric')-t.light_travel_time(c,'heliocentric')).to_value('day')
    d['mag'],d['err']=d.m1,d.e1;d['dm']=d.mag-d.groupby('ds').mag.transform('median');d['src']='ASAS-3';d['b']=2
    return d[d.g.isin(['A','B'])][['t','dm','err','src','b','ds']]
def asn(f=H+'/asassn.csv'):
    d=pd.read_csv(f,comment='#');d=d[(d.quality==0)&(d.detected==1)&(d.mag_err<.1)].copy()
    d['dm']=d.mag-d.groupby(['camera','field','band']).mag.transform('median');d=d.rename(columns={'bjd':'t','mag_err':'err'});d['src']='ASAS-SN '+d.band;d['b']=np.where(d.band=='V',2,4);d['ds']=d.camera
    return d[['t','dm','err','src','b','ds']]
