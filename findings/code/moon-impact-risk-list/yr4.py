from risk import *
import warnings; warnings.filterwarnings('ignore')
from astropy.time import Time; from astropy.coordinates import EarthLocation; import astropy.units as u; from astropy.utils import iers; iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='ignore'
j=json.load(open('yr4.json')); d=[x for x in j[0]['ADES_DF'] if x['obstime'][:4]!='2026' and x.get('ra')]; oc=json.load(open('obscodes.json'))
T=Time([x['obstime'].rstrip('Z') for x in d],scale='utc'); tdb=T.tdb.jd; ob=np.zeros((len(d),3)); ok=np.ones(len(d),bool)
for i,x in enumerate(d):
    if x.get('pos1'): g=np.array([float(x['pos%d'%k]) for k in (1,2,3)])
    else:
        c=oc.get(x['stn'],{}); 
        if not c.get('longitude') or not c.get('rhocosphi') or x['stn'] in ('247','270'): ok[i]=False; continue
        L=np.radians(float(c['longitude'])); a=6378.137; e=EarthLocation.from_geocentric(a*float(c['rhocosphi'])*np.cos(L)*u.km,a*float(c['rhocosphi'])*np.sin(L)*u.km,a*float(c['rhosinphi'])*u.km); g=e.get_gcrs_posvel(T[i])[0].xyz.to_value(u.km)
    ob[i]=body(5,tdb[i])[:3]+g
ra=np.radians([float(x['ra']) for x in d]); de=np.radians([float(x['dec']) for x in d]); f=lambda x,k,df: float(x[k]) if x.get(k) else df
sg=np.array([ (max(np.hypot(f(x,'rmsra',.3),f(x,'rmsdec',.3))/1.41,.02) if x['stn']=='274' else max(np.hypot(f(x,'rmsra',.5),f(x,'rmsdec',.5))/1.41,.25)) for x in d])
# several sightings from one station on one night share systematic errors: down-weight by sqrt(n)
key=[(x['stn'],x['obstime'][:10]) for x in d]; import collections; ct=collections.Counter(key); sg*=np.array([np.sqrt(max(1,ct[k]/3 if x['stn']!='274' else ct[k])) for k,x in zip(key,d)])
o0=load().get('2024 YR4'); o=Obj(o0); s0,_=o.states0([0.]) if hasattr(o,'states0') else par2state(o,o.x0[None]); print('orbit epoch',cal(o.t0),'sightings',ok.sum())
import rebound,assist,naif_de440
eph=assist.Ephem(naif_de440.de440); sim=rebound.Simulation(); ex=assist.Extras(sim,eph); E0=jd(2024,12,20); sim.t=o.t0-eph.jd_ref; p=s0[0]/AU; sim.add(x=p[0],y=p[1],z=p[2],vx=p[3],vy=p[4],vz=p[5]); sim.integrate(E0-eph.jd_ref); q=sim.particles[0]; x0=np.array([*q.xyz,*q.vxyz])*AU
def model(X):          # X (m,6) -> (m,nobs,2) angles, light-time corrected
    out=np.zeros((len(X),len(d),2))
    for i in np.where(ok)[0]:
        f=goto(X,E0,np.zeros(3),tdb[i]-.0005) if False else None
    return out
idx=np.where(ok)[0]; idx=idx[np.argsort(tdb[idx])]
def model(X):
    out=np.zeros((len(X),len(idx),2)); S=X.copy(); t=E0
    for n,i in enumerate(idx):
        if tdb[i]>t+1e-9: S=goto(S,t,np.zeros(3),tdb[i]); t=tdb[i]
        r=S[:,:3]-ob[i]; 
        for _ in range(3): lt=np.linalg.norm(r,axis=1)/(299792.458*86400); acc=-GMS*(S[:,:3]-sun(tdb[i])[:3])/np.linalg.norm(S[:,:3]-sun(tdb[i])[:3],axis=1)[:,None]**3; r=S[:,:3]-lt[:,None]*S[:,3:]+.5*acc*lt[:,None]**2-ob[i]
        out[:,n,0]=np.arctan2(r[:,1],r[:,0]); out[:,n,1]=np.arcsin(r[:,2]/np.linalg.norm(r,axis=1))
    return out
h=np.r_[[50.]*3,[5.]*3]; x=x0.copy(); good=np.ones(len(idx),bool); R=206264.806
for it in range(5):
    m=model(np.vstack([x]+[x+sgn*h[k]*np.eye(6)[k] for sgn in (1,-1) for k in range(6)])); dr=(ra[idx]-m[0,:,0]+np.pi)%(2*np.pi)-np.pi; res=np.c_[dr*np.cos(de[idx]),de[idx]-m[0,:,1]]*R; J=(m[1:7]-m[7:])/(2*h[:,None,None]); J[:,:,0]*=np.cos(de[idx]); J*=R
    chi=np.linalg.norm(res,axis=1)/sg[idx]; good=chi<(1e9 if it==0 else 4 if it<3 else 3); w=np.repeat(1/sg[idx][good],2); Aa=(J[:,good].transpose(1,2,0).reshape(-1,6))*w[:,None]; y=res[good].ravel()*w; sc=np.linalg.norm(Aa,axis=0); C=np.linalg.inv((Aa/sc).T@(Aa/sc))/np.outer(sc,sc); dx=C@(Aa.T@y); x=x+dx; print('fit',it,'used',good.sum(),'chi2/dof %.2f'%((y@y)/(len(y)-6)),'shift km %.1f'%np.linalg.norm(dx[:3]),flush=True)
np.savez('yr4_fit.npz',x=x,C=C,E0=E0,k=(y@y)/(len(y)-6))
rng=np.random.default_rng(5); L=np.linalg.cholesky(C); N=20000; r=run(x+rng.standard_normal((N,6))@L.T,E0,None,tstart=jd(2032,12,1),t1=jd(2033,1,10),nth=2,thr=2e6,cap=N*8)
m=r[r['body']==4]; e=r[r['body']==5]; q=(m['dmin']<RM).sum(); print('2024 YR4, 22 Dec 2032: Moon hits %d of %d = %.2f%% (NASA, June 2025: 4.3%%)'%(q,N,100*q/N)); print('Moon pass distance km: median %.0f, 16-84%% %.0f-%.0f'%(np.median(m['dmin']),*np.percentile(m['dmin'],[16,84]))); print('time',cal(np.median(m['t'])))
