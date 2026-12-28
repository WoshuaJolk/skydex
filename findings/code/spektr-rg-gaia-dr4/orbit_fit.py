"""Spektr-RG: orbit from the ground positions between its large manoeuvres of 2019-08-06 and 2019-10-21, and where that puts it for Gaia at the moment of detection 118823292512027457.
Forces: Sun, planets and Moon (JPL DE440s) and constant sunlight pressure; second pair of fits: small free velocity changes once a week.
Three files must be fetched first into this folder (they are not ours to pass on):
  19040a2.txt    the Project Pluto page for 2019-040A with the ground positions in MPC 80-column format (github.com/Bill-Gray/tles, also at projectpluto.com)
  ObsCodes.html  the Minor Planet Center's list of observatory places (minorplanetcenter.net/iau/lists/ObsCodes.html)
  de440s.bsp     JPL's planet file (naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/)
Run: uv run --with numpy,scipy,jplephem,pyerfa python orbit_fit.py      (about 15 minutes; not part of the offline check)"""
import json,numpy as np,erfa
from jplephem.spk import SPK
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
AU=149597870.7; CD=299792.458*86400; AS=206264.80624709636
GM=np.array([132712440041.279,22031.868551,324858.592,398600.435507,4902.800118,42828.375816,126712764.1,37940584.8418,5794556.4,6836527.1])*86400.**2
K=SPK.open('de440s.bsp'); g=np.arange(2458698.,2458785.05,.05); emb=K[0,3].compute(g)
S=CubicSpline(g,np.stack([p.T for p in [K[0,10].compute(g),K[0,1].compute(g)+K[1,199].compute(g),K[0,2].compute(g)+K[2,299].compute(g),emb+K[3,399].compute(g),emb+K[3,301].compute(g)]+[K[0,k].compute(g) for k in (4,5,6,7,8)]],1)); earth=lambda t:(K[0,3].compute(t)+K[3,399].compute(t)).T
def path(x,pushes=(),t0=2458700.,t1=2458780.,ep=2458742.):   # x: km, km/day, sunlight pressure in 1e-8 m/s2; pushes: (time, mm/s vector)
    s=x[6]*1e-11*86400.**2*AU**2
    def f(t,y): d=S(t)-y[:3]; r=np.sqrt((d*d).sum(1)); return np.r_[y[3:],((GM/r**3)[:,None]*d).sum(0)-s*d[0]/r[0]**3]
    seg=[]
    for sg,end in ((1,t1),(-1,t0)):
        y=np.array(x[:6],float); t=ep
        for tk,v in sorted([k for k in pushes if (k[0]-ep)*sg>0],key=lambda k:k[0]*sg)+[(end,None)]:
            q=solve_ivp(f,(t,tk),y,method='DOP853',rtol=1e-12,atol=1e-6,dense_output=True); seg.append((min(t,tk),max(t,tk),q.sol)); y=q.y[:,-1].copy(); t=tk
            if v is not None: y[3:]+=sg*np.asarray(v)*.0864
    def pos(tt):
        o=np.empty((len(tt),3))
        for a,b,s in seg: m=(tt>=a)&(tt<=b); o[m]=s(tt[m])[:3].T if m.any() else o[m]
        return o
    return pos
# ground positions
OC={}
for l in open('ObsCodes.html'):
    try: OC[l[:3]]=(float(l[4:13]),float(l[13:21]),float(l[21:30]))
    except ValueError: pass
O=set()
for l in open('19040a2.txt'):
    l=l.rstrip('\n')
    if len(l)<80 or l[77:80] not in OC or not l[15:19].isdigit(): continue
    y=erfa.cal2jd(int(l[15:19]),int(l[20:22]),1); t=y[0]+y[1]+float(l[23:32])-1
    if 2458702.3<t<2458778.: O.add((t,15*(int(l[32:34])+int(l[35:37])/60+float(l[38:44])/3600),(-1 if l[44]=='-' else 1)*(int(l[45:47])+int(l[48:50])/60+float(l[51:56])/3600),l[77:80]))
O=sorted(O); n=len(O); J=json.load(open('geometry.json')); TT=np.r_[[o[0]+69.184/86400 for o in O],J['crossing_mjd_tdb']+2400000.5]
def site(c,utc): M=erfa.c2t06a(2400000.5,utc+69.184/86400-2400000.5,2400000.5,utc-.16/86400-2400000.5,0,0); a=np.radians(c[0]); return M.T@np.array([c[1]*np.cos(a),c[1]*np.sin(a),c[2]])*6378.137
OB=np.vstack([earth(TT[:n])+[site(OC[o[3]],o[0]) for o in O],[J['gaia_position']]]); RA=np.radians(np.r_[[o[1] for o in O],J['detection']['ra_deg']]); DE=np.radians(np.r_[[o[2] for o in O],J['detection']['dec_deg']])
E=np.stack([-np.sin(RA),np.cos(RA),0*RA],-1); N=np.stack([-np.sin(DE)*np.cos(RA),-np.sin(DE)*np.sin(RA),np.cos(DE)],-1); L=np.stack([np.cos(DE)*np.cos(RA),np.cos(DE)*np.sin(RA),np.sin(DE)],-1)
night=np.array([f'{o[3]}{int(o[0]-.1)}' for o in O]); sigma=.5*np.sqrt(np.maximum(np.array([(night==k).sum() for k in night]),4)/4.); print(n,'ground positions on',len(set(night)),'nights')
def residuals(x,kt=()):
    P=path(x,[(k,x[7+3*i:10+3*i]) for i,k in enumerate(kt)]); d=P(TT)-OB
    for _ in range(2): d=P(TT-np.linalg.norm(d,axis=1)/CD)-OB
    r=np.linalg.norm(d,axis=1); u=d/r[:,None]; return -np.c_[(u*E).sum(1),(u*N).sum(1)]*AS,r
def fit(x0,pushes,gaia):
    kt=np.arange(2458706.,2458777.,7.) if pushes else []; M=7+3*len(kt); x=np.r_[x0[:7],np.zeros(M-7)]; h=np.r_[[5.]*3,[.5]*3,.2,np.full(M-7,1.)]; use=np.ones(n,bool)
    for it in range(25):
        r,_=residuals(x,kt); Jm=np.stack([(residuals(x+h*(np.arange(M)==j),kt)[0]-r).ravel()/h[j] for j in range(M)],1); w=np.repeat(np.r_[np.where(use,1/sigma,0),10. if gaia else 0],2)
        A=np.vstack([Jm*w[:,None],np.eye(M)[7:]/3.])*h; dx=-np.linalg.lstsq(A,np.r_[r.ravel()*w,x[7:]/3.],rcond=1e-13)[0]*h; x=x+dx; r,dist=residuals(x,kt)
        if it>3:
            new=np.hypot(*r[:n].T)<1.6
            if abs(dx/h).max()<.01 and (new==use).all(): break
            use=new
    C=Jm[-2:]@(np.linalg.inv(A.T@A)*np.outer(h,h))@Jm[-2:].T; s,V=np.linalg.eigh(C); d=r[-1]
    print(f"{'weekly pushes (prior 3 mm/s)' if pushes else 'smooth orbit'}, {'with' if gaia else 'without'} Gaia: {use.sum()} of {n} ground positions, rms {np.sqrt((r[:n][use]**2).mean()):.2f} arcsec; {dist[-1]/1e6:.3f} million km from Gaia; Gaia minus orbit {d[0]:+.2f} E {d[1]:+.2f} N = {np.hypot(*d):.2f} arcsec, {np.hypot(*d)/AS*dist[-1]:.0f} km (error of the prediction {s[1]**.5:.2f} by {s[0]**.5:.2f})"+(f"; pushes {np.sqrt((x[7:]**2).mean()):.1f} mm/s rms per axis" if pushes else ''),flush=True); return x
# start: a guessed distance on two nights 11 days apart
i,j=[int(np.argmin(abs(TT[:n]-t))) for t in (2458744.7,2458733.45)]; v=S(TT[i],1)[3]+1.1e6*(L[i]-L[j])/(TT[i]-TT[j]); q=solve_ivp(lambda t,y:np.r_[y[3:],((GM/np.linalg.norm(S(t)-y[:3],axis=1)**3)[:,None]*(S(t)-y[:3])).sum(0)],(TT[i],2458742.),np.r_[OB[i]+1.1e6*L[i],v],rtol=1e-11,atol=1e-5).y[:,-1]
for w in (20.,99.): q=least_squares(lambda y:(residuals(np.r_[y,6.7])[0][:n]*(abs(TT[:n]-2458742.)<w)[:,None]).ravel(),q,x_scale=np.r_[[1e4]*3,[1e3]*3],max_nfev=60).x
x=fit(np.r_[q,6.7],False,False)
for p,g_ in ((False,True),(True,False),(True,True)): fit(x,p,g_)
