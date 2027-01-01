"""Bound orbits through the published 2005 position -> separations at the 2007 epochs."""
import numpy as np
G=6.6743e-20; AU=1.495978707e8; AS=206264.806
T05=2453706.9719+.5; D05=44.94126                                # JD, mid first F606W exposure; au
EP=np.array([2454395.443,2454401.237,2454405.433,2454409.629,2454415.223,2454451.92])  # JD, visit means
D07=np.array([45.45311,45.35427,45.28374,45.21451,45.12489,44.66999])
LT=(D07-D05)*AU/299792.458/86400
def unit(lon,lat):
    a,b=np.radians(lon),np.radians(lat); return np.array([np.cos(b)*np.cos(a),np.cos(b)*np.sin(a),np.sin(b)])
def sky(ra,dec):
    r,d=np.radians(ra),np.radians(dec)
    return np.array([[-np.sin(r),np.cos(r),0],[-np.sin(d)*np.cos(r),-np.sin(d)*np.sin(r),np.cos(d)],unit(ra,dec)])  # E,N,away
S05=sky(111.27454,13.30048); RA=[113.7013,113.69581,113.68397,113.66559,113.63107,113.15966]; DE=[12.68611,12.66442,12.65013,12.63709,12.62178,12.58511]
S07=[sky(a,b) for a,b in zip(RA,DE)]
def kep(M,e):
    E=M+e*np.sin(M)
    for _ in range(12): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def sample(n,rng,emax=.6,pole=None,amax=1e5,mass=(1.2e20,3.0e20)):
    """a,e,P,offsets[6,n,2] arcsec E,N. Prior: log-uniform a, uniform e and phase, isotropic poles (or 10-deg cone round `pole`)."""
    e=rng.uniform(0,emax,n); M0=rng.uniform(0,2*np.pi,n); w=rng.uniform(0,2*np.pi,n); m=rng.uniform(*mass,n)
    pa=np.radians(rng.normal(321,2,n)); sep=rng.normal(.22,.01,n)
    h=rng.normal(size=(n,3)) if pole is None else np.array(pole)+rng.normal(0,np.radians(10),(n,3))
    h/=np.linalg.norm(h,axis=1)[:,None]
    u=np.cross(h,rng.normal(size=(n,3))); u/=np.linalg.norm(u,axis=1)[:,None]; v=np.cross(h,u)
    c,s=np.cos(w)[:,None],np.sin(w)[:,None]; p=u*c+v*s; q=-u*s+v*c
    E=kep(M0,e); r=p*(np.cos(E)-e)[:,None]+q*(np.sqrt(1-e*e)*np.sin(E))[:,None]; rp=np.hypot(r[:,0],r[:,1]); th=np.arctan2(r[:,0],r[:,1]); keep=np.ones(n)
    if pole is None:                                              # isotropic: turn the orbit round the line of sight to the published PA
        c,s=np.cos(pa-th),np.sin(pa-th); rot=lambda z:np.stack([z[:,0]*c+z[:,1]*s,-z[:,0]*s+z[:,1]*c,z[:,2]],1); p,q=rot(p),rot(q)
    else: keep=np.exp(-.5*(((th-np.radians(321)+np.pi)%(2*np.pi)-np.pi)/np.radians(2))**2)
    a=sep/AS*D05*AU/rp; P=2*np.pi*np.sqrt(a**3/(G*m))/86400
    ok=(a<amax)&(a*(1-e)>1500)&(rng.uniform(size=n)<keep); a,e,P,p,q,M0=(z[ok] for z in(a,e,P,p,q,M0)); off=[]
    for k in range(6):
        Ek=kep((M0+2*np.pi*(EP[k]-LT[k]-T05)/P)%(2*np.pi),e); r=(p*(np.cos(Ek)-e)[:,None]+q*(np.sqrt(1-e*e)*np.sin(Ek))[:,None])*a[:,None]
        off.append((r@(S07[k]@S05.T).T)[:,:2]/(D07[k]*AU)*AS)
    return a,e,P,np.array(off)
def orbits(n,rng):
    """[5,~n,2] float32 offsets at the five WFPC2 visits, drawn in pieces to save memory"""
    return np.concatenate([sample(50000,rng)[3][:5].astype(np.float32) for _ in range(n//50000)],1)
if __name__=="__main__":
    rng=np.random.default_rng(1); b=np.radians(50); t=np.radians(78)
    poles={"all planes":None,"equator, pole toward us":[np.sin(t)*np.cos(b),np.cos(t)*np.cos(b),-np.sin(b)],"equator, pole away":[np.sin(t)*np.cos(b),np.cos(t)*np.cos(b),np.sin(b)]}
    print("viewing direction change from 2005, deg",[round(float(np.degrees(np.arccos(S05[2]@s[2]))),2) for s in S07])
    # Li, Mohammad & Salunkhe inject.csv, single visit, median score (weaker filter) minus the no-signal floor ~0.7 [E]
    X=[.10,.16,.22,.28,.34,.42,.5]; Y=[0,.2,1.2,2.4,2.9,3.8,3.8]
    for nm,pl in poles.items():
        for em in(.6,.1):
            a,e,P,o=sample(400000 if pl is None else 4000000,rng,em,pl); s=np.hypot(o[...,0],o[...,1]); f=lambda x:[float(v) for v in np.round(np.percentile(x,[5,50,95]),2)]
            print("\n%s, e<%.1f n=%d"%(nm,em,len(a)),"a km",f(a),"P d",f(P)," sep 5/50/95 per epoch:",[f(x) for x in s])
            for lim in(.1,.15,.2):
                c=(s[:5]>lim).sum(0); print('  <%.2f" in %.3f of visits; number of visits outside 0..5:'%(lim,(s[:5]<lim).mean()),[round(float((c==k).mean()),3) for k in range(6)],">=3: %.3f"%(c>=3).mean())
            z=np.interp(s[:5],X,Y,left=0); tot=np.sqrt(2)*np.sqrt((z**2).sum(0)); one=z.max(0)+rng.normal(0,1,len(a))
            tn=tot+rng.normal(0,1,len(a)); print("  their subtraction: single visit >4: %.2f ; five-visit sum > 5: %.2f, > 6: %.2f, >7: %.2f"%((one>4).mean(),*[(tn>h).mean() for h in(5,6,7)]))
