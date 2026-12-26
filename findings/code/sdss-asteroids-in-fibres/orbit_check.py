"""orbit_check.py MPCORB.DAT.gz de440s.bsp > orbit_check.csv : closest approach of all 641 passes, by a second orbit code (not the one that made passes.csv).
MPCORB.DAT.gz: Minor Planet Center (minorplanetcenter.net/iau/MPCORB), ours was from 22 December 2026. de440s.bsp: JPL (naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets).
uv run --with numpy,scipy,astropy,jplephem python orbit_check.py ...   About 2 minutes, one processor. Forces: Sun (with its relativity term), eight planets, Moon, Ceres, Pallas, Vesta. Seen from Apache Point."""
import gzip,csv,os,sys,numpy as np
from scipy.integrate import DOP853
from jplephem.spk import SPK
from astropy.time import Time
from astropy.coordinates import EarthLocation
import astropy.units as u
from astropy.utils import iers; iers.conf.auto_download=False; iers.conf.auto_max_age=None
H=os.path.dirname(os.path.abspath(__file__)); P=list(csv.DictReader(open(os.path.join(H,'passes.csv')))); K=SPK.open(sys.argv[2]); AU=149597870.7; GS=.01720209895**2; c=299792.458*86400/AU; d2=86400**2/AU**3; rad=np.radians
gm=np.array([132712440041.279419,22031.868551,324858.592,398600.435507,4902.800118,42828.375816,126712764.1,37940584.8418,5794556.4,6836527.10058])*d2; BIG={'(1) Ceres':62.6284,'(2) Pallas':13.6656,'(4) Vesta':17.2882}
def bodies(t): e=K[0,3].compute(t); return np.array([K[0,10].compute(t),K[0,1].compute(t),K[0,2].compute(t),e+K[3,399].compute(t),e+K[3,301].compute(t)]+[K[0,i].compute(t) for i in range(4,9)])/AU
want={r['asteroid'] for r in P}|set(BIG); E={}; digit=lambda ch: int(ch) if ch.isdigit() else ord(ch)-55; on=False
for l in gzip.open(sys.argv[1],'rt',encoding='latin1'):
    if l.startswith('-----'): on=True; continue
    n=l[166:194].strip() if on and len(l)>190 else ''
    if n in want: e=l[20:25]; E[n]=(Time(f'{digit(e[0])*100+int(e[1:3])}-{digit(e[3]):02d}-{digit(e[4]):02d}',scale='tt').jd,*[float(x) for x in (l[26:35],l[37:46],l[48:57],l[59:68],l[70:79],l[80:91],l[92:103],l[8:13],l[14:19])])
N=list(E); ne=len(N); B=[N.index(b) for b in BIG]; gb=np.array([BIG[N[b]] for b in B])*d2; ep={e[0] for e in E.values()}; assert len(ep)==1,'the orbits must share one epoch'; ep=ep.pop(); eps=rad(84381.448/3600); X=[]; V=[]
for n in N:
    M,w,O,i,e,nn,a=E[n][1:8]; M,w,O,i=rad([M,w,O,i]); an=(GS/rad(nn)**2)**(1/3); da=an*2/3*.5e-8/nn; lo,hi=max(a-.5e-7,an-da),min(a+.5e-7,an+da); a=(lo+hi)/2 if hi>lo else a; x=M   # printed a and n are both rounded: take the values allowed by both
    for _ in range(60): x-=(x-e*np.sin(x)-M)/(1-e*np.cos(x))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(x/2),np.sqrt(1-e)*np.cos(x/2)); r=a*(1-e*np.cos(x)); h=np.sqrt(GS*a*(1-e*e)); t=w+nu; p=r*np.array([np.cos(O)*np.cos(t)-np.sin(O)*np.sin(t)*np.cos(i),np.sin(O)*np.cos(t)+np.cos(O)*np.sin(t)*np.cos(i),np.sin(t)*np.sin(i)])
    v=p*h*e*np.sin(nu)/(r*a*(1-e*e))-h/r*np.array([np.cos(O)*np.sin(t)+np.sin(O)*np.cos(t)*np.cos(i),np.sin(O)*np.sin(t)-np.cos(O)*np.cos(t)*np.cos(i),-np.cos(t)*np.sin(i)]); R=np.array([[1,0,0],[0,np.cos(eps),-np.sin(eps)],[0,np.sin(eps),np.cos(eps)]]); X.append(R@p); V.append(R@v)
s,v=K[0,10].compute_and_differentiate(ep); X=np.array(X)+s/AU; V=np.array(V)+v/AU
def f(t,y):
    x=y[:3*ne].reshape(ne,3); v=y[3*ne:].reshape(ne,3); a=np.zeros_like(x)
    for g,b in zip(gm,bodies(ep+t)): d=b-x; r2=(d*d).sum(1); a+=g*d/(r2*np.sqrt(r2))[:,None]
    for g,j in zip(gb,B): d=x[j]-x; r2=(d*d).sum(1); r2[j]=np.inf; a+=g*d/(r2*np.sqrt(r2))[:,None]
    s,sv=K[0,10].compute_and_differentiate(ep+t); d=x-s/AU; w=v-sv/AU; r=np.sqrt((d*d).sum(1)); return np.concatenate([v.ravel(),(a+(GS/c**2/r**3)[:,None]*((4*GS/r-(w*w).sum(1))[:,None]*d+4*(d*w).sum(1)[:,None]*w)).ravel()])
T=Time([float(r['closest_mjd_utc']) for r in P],format='mjd',scale='utc'); jd=T.tdb.jd-ep; order=np.argsort(-jd); S=DOP853(f,0.,np.concatenate([X.ravel(),V.ravel()]),jd.min()-2,rtol=1e-12,atol=1e-13,max_step=8.); st={}; k=0
while k<len(P):
    S.step(); d=S.dense_output()
    while k<len(P) and S.t<=jd[order[k]]: i=order[k]; z=d(jd[i]); j=N.index(P[i]['asteroid']); st[i]=(z[3*j:3*j+3],z[3*ne+3*j:3*ne+3*j+3]); k+=1
APO=EarthLocation.from_geodetic(-105.820417*u.deg,32.780361*u.deg,2788*u.m); g=np.linspace(-1800,1800,1201); W=csv.writer(sys.stdout); W.writerow(['spectrum','asteroid','detected','miss_passes_csv','miss_second_code','later_by_seconds','V_second_code'])
for i,r in enumerate(P):
    t=T[i]+g*u.s; q=t.tdb.jd; o=(K[0,3].compute(q)+K[3,399].compute(q)).T/AU+APO.get_gcrs_posvel(t)[0].xyz.to_value(u.au).T; sun=K[0,10].compute(q).T/AU; x0,v0=st[i]; a=-GS*(x0-sun[600])/np.linalg.norm(x0-sun[600])**3; lt=np.zeros(len(q))
    for _ in range(4): d=(q-ep-jd[i]-lt)[:,None]; y=x0+v0*d+a*d*d/2; w=y-o; D=np.linalg.norm(w,axis=1); lt=D/c
    ra,de=np.degrees(np.arctan2(w[:,1],w[:,0])),np.degrees(np.arcsin(w[:,2]/D)); a0,d0=float(r['ra_deg']),float(r['dec_deg']); sep=3600*np.hypot(((ra-a0+180)%360-180)*np.cos(rad(d0)),de-d0); m=sep.argmin(); h=y[m]-sun[m]; rh=np.linalg.norm(h); al=np.arccos(np.clip(h@w[m]/rh/D[m],-1,1)); H_,G=E[r['asteroid']][8:]
    W.writerow([r['spectrum'],r['asteroid'],r['detected'],r['miss_arcsec'],'%.2f'%sep[m],'%.0f'%g[m],'%.2f'%(H_+5*np.log10(rh*D[m])-2.5*np.log10((1-G)*np.exp(-3.33*np.tan(al/2)**.63)+G*np.exp(-1.87*np.tan(al/2)**1.22)))])
