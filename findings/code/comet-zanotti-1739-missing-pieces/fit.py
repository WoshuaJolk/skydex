from zan import *
from astropy.time import Time; from astropy.coordinates import EarthLocation; import astropy.units as u; from astropy.utils import iers; iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='ignore'
import collections
T1739=2356384.42; R_=206264.806
def getobs(f):
    d=json.load(open(f)); oc=json.load(open('obscodes.json')); seen=set(); D=[]
    for x in d:
        k=(x['stn'],x['obstime'],x['ra']); c=oc.get(x['stn'],{})
        if k in seen or not x.get('ra') or not c.get('longitude') or not c.get('rhocosphi'): continue
        seen.add(k); D.append(x)
    T=Time([x['obstime'].rstrip('Z') for x in D],scale='utc'); tdb=T.tdb.jd; ob=np.zeros((len(D),3))
    for i,x in enumerate(D):
        c=oc[x['stn']]; L=np.radians(float(c['longitude'])); a=6378.137; e=EarthLocation.from_geocentric(a*float(c['rhocosphi'])*np.cos(L)*u.km,a*float(c['rhocosphi'])*np.sin(L)*u.km,a*float(c['rhosinphi'])*u.km); ob[i]=body(5,tdb[i])[:3]+e.get_gcrs_posvel(T[i])[0].xyz.to_value(u.km)
    ra=np.radians([float(x['ra']) for x in D]); de=np.radians([float(x['dec']) for x in D]); s=np.array([max(1.,float(x.get('rmsra') or 1.)) for x in D]); ct=collections.Counter((x['stn'],x['obstime'][:10]) for x in D); s*=np.array([np.sqrt(max(1,ct[(x['stn'],x['obstime'][:10])]/2)) for x in D]); o=np.argsort(tdb); return tdb[o],ob[o],ra[o],de[o],s[o],[D[i] for i in o]
def model(X,A,E0,tdb,ob):
    out=np.zeros((len(X),len(tdb),2)); S=X.copy(); t=E0
    for n in range(len(tdb)):
        if tdb[n]>t+1e-9: S=goto(S,t,A,tdb[n]); t=tdb[n]
        r=S[:,:3]-ob[n]
        for _ in range(3): lt=np.linalg.norm(r,axis=1)/(299792.458*86400); y=S[:,:3]-sun(t)[:3]; acc=-GMS*y/np.linalg.norm(y,axis=1)[:,None]**3; r=S[:,:3]-lt[:,None]*S[:,3:]+.5*acc*lt[:,None]**2-ob[n]
        out[:,n,0]=np.arctan2(r[:,1],r[:,0]); out[:,n,1]=np.arcsin(r[:,2]/np.linalg.norm(r,axis=1))
    return out
def tprev(s,E0,T=T1739):   # perihelion passage nearest to T, gravity only
    b0=back(s,E0,T+400); y=b0-sun(T+400); r=np.linalg.norm(y[:3]); v2=y[3:]@y[3:]; ia=2/r-v2/GMS; h=np.cross(y[:3],y[3:]); ev=np.cross(y[3:],h)/GMS-y[:3]/r; e=np.linalg.norm(ev)
    if ia<=0: return np.nan
    a=1/ia; P=2*np.pi*np.sqrt(a**3/GMS); E=np.arccos(np.clip((1-r/a)/e,-1,1)); E=E if y[:3]@y[3:]>0 else 2*np.pi-E; t=T+400-(E-e*np.sin(E))*np.sqrt(a**3/GMS); return t if abs(t-T)<abs(t+P-T) else t+P
def fit(f,s0,E0,free=(True,False,False),tie=True,verb=True,it=9):
    tdb,ob,ra,de,sg,D=getobs(f); nA=[k for k in range(3) if free[k]]; x=np.r_[s0,np.zeros(len(nA))]; h=np.r_[[300.]*3,[30.]*3,[3e-8]*len(nA)]; good=np.ones(len(tdb),bool)
    def split(X): A=np.zeros((len(X),3)); A[:,nA]=X[:,6:]; return X[:,:6],A
    for n in range(it):
        m=len(x); Z=np.vstack([x]+[x+q*h[k]*np.eye(m)[k] for q in (1,-1) for k in range(m)]); M=model(*split(Z),E0,tdb,ob); dr=(ra-M[0,:,0]+np.pi)%(2*np.pi)-np.pi; res=np.c_[dr*np.cos(de),de-M[0,:,1]]*R_; J=(M[1:m+1]-M[m+1:])/(2*h[:,None,None]); J[:,:,0]*=np.cos(de); J=J*R_
        chi=np.linalg.norm(res,axis=1)/sg; good=chi<(1e9 if n<2 else 6 if n<4 else 3.5); w=np.repeat(1/sg[good],2); Aa=J[:,good].transpose(1,2,0).reshape(-1,m)*w[:,None]; y=res[good].ravel()*w; c2=y@y; nd=len(y)-m
        if tie:
            hh=np.r_[[3000.]*3,[30.]*3]; tp=tprev(x[:6],E0)
            if np.isnan(tp): raise ValueError('unbound start')
            g=np.zeros(m); 
            for k in range(6): g[k]=(tprev(x[:6]+hh[k]*np.eye(6)[k],E0)-tprev(x[:6]-hh[k]*np.eye(6)[k],E0))/(2*hh[k])
            Aa=np.vstack([Aa,g/.5]); y=np.r_[y,(T1739-tp)/.5]
        sc=np.linalg.norm(Aa,axis=0); C_=np.linalg.inv((Aa/sc).T@(Aa/sc))/np.outer(sc,sc); dx=C_@(Aa.T@y); x=x+dx
    rms=np.sqrt((res[good]**2).mean()); 
    if verb: print('  used %d/%d  rms %.2f"  chi2/dof %.2f'%(good.sum(),len(good),rms,c2/nd),'A(au/d2)',x[6:]/AU,'+-',np.sqrt(np.diag(C_))[6:]/AU*np.sqrt(max(1,c2/nd)),'prev peri %s'%('%.2f'%(tprev(x[:6],E0)-T1739) if tie else '-'))
    return dict(x=x,C=C_,E0=E0,chi2=c2,nd=nd,res=res,good=good,D=D,t=tdb)
def show(s,E0,lab):
    e,q,w,om,i=osc(s,E0); print('  %s: e %.5f q %.5f w %.3f Om %.3f i %.3f'%(lab,e,q,w,om,i))
if __name__=='__main__':
    for o,f,lead in ((W,'obs_W1.json',120),(X,'obs_X2.json',120)):
        t0,x0=nominal(o); s=h2s(x0[0],t0); E0=np.floor(float(o['elements']['tp'])-lead)+.5; sE=back(s,t0,E0); print(o['full'],'E0',cal(E0))
        r=fit(f,sE,E0,(False,)*3,tie=False); show(r['x'][:6],E0,'free, gravity only')
        # start of tied fits: bound orbit, same path
        y=sE-sun(E0); rr=np.linalg.norm(y[:3]); v=np.linalg.norm(y[3:]); a=43.6*AU; v1=np.sqrt(GMS*(2/rr-1/a)); s1=sE.copy(); s1[3:]=y[3:]*v1/v+sun(E0)[3:]
        for fr,l in (((False,)*3,'tied to 1739, gravity only'),((True,False,False),'tied, push A1'),((True,True,False),'tied, A1+A2'),((True,True,True),'tied, A1+A2+A3')):
            try: r=fit(f,s1,E0,fr); show(r['x'][:6],E0,l); np.savez('fit_%s_%d.npz'%(f[4:6],sum(fr)),x=r['x'],C=r['C'],E0=E0,chi2=r['chi2'],nd=r['nd'])
            except Exception as ex: print('  ',l,'failed',repr(ex)[:100])
