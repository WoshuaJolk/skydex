"""Orbit fits from raw sightings: Sun, planets, Moon, Pluto and 16 large asteroids (DE440 / ASSIST), relativity, light time and telescope position.
state = barycentric equatorial x,y,z,vx,vy,vz (AU, AU/day) at T0."""
import json,os,re,sys,numpy as np,rebound,assist
HERE=os.path.dirname(os.path.abspath(__file__)); EPH=os.environ.get('EPH',HERE); T0=2461200.5-2451545.0; C=173.144632674; R2A=206264.80624709636
eph=assist.Ephem(EPH+'/de440.bsp',EPH+'/sb441-n16.bsp'); OC=json.load(open(HERE+'/sites.json')); GMS=0.00029591220828411956; EPS=np.radians(84381.448/3600)
LEAP=[(2441317.5,10),(2441499.5,11),(2441683.5,12),(2442048.5,13),(2442413.5,14),(2442778.5,15),(2443144.5,16),(2443509.5,17),(2443874.5,18),(2444239.5,19),(2444786.5,20),(2445151.5,21),(2445516.5,22),(2446247.5,23),(2447161.5,24),(2447892.5,25),(2448257.5,26),(2448804.5,27),(2449169.5,28),(2449534.5,29),(2450083.5,30),(2450630.5,31),(2451179.5,32),(2453736.5,33),(2454832.5,34),(2456109.5,35),(2457204.5,36),(2457754.5,37)]
def jd(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3; n=int(d); return n+(153*mm+2)//5+365*yy+yy//4-yy//100+yy//400-32045-.5, d-n
def dt_tdb(j):   # TDB-UTC in days
    if j<2441317.5: y=2000+(j-2451545)/365.25; return (45.5+(y-1970)*1.0)/86400 if y>1960 else 32./86400
    return ([l for t,l in LEAP if t<=j][-1]+32.184)/86400
def site(code,j):   # geocentric place of the telescope, AU, mean equator of date turned back to J2000
    o=OC.get(code); 
    if not o or o.get('longitude') in (None,''): return np.zeros(3)
    L=np.radians(float(o['longitude'])); rc,rs=float(o['rhocosphi']),float(o['rhosinphi']); T=(j-2451545)/36525
    g=np.radians((280.46061837+360.98564736629*(j-2451545)+.000387933*T*T)%360)+L; v=np.array([rc*np.cos(g),rc*np.sin(g),rs])*6378.137/149597870.7
    z,t,s=[np.radians(x/3600) for x in ((2306.2181*T+.30188*T*T),(2004.3109*T-.42665*T*T),(2306.2181*T+1.09468*T*T))]   # zeta, theta, z
    Rz=lambda a:np.array([[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]]); Ry=lambda a:np.array([[np.cos(a),0,-np.sin(a)],[0,1,0],[np.sin(a),0,np.cos(a)]])
    return (Rz(-s)@Ry(t)@Rz(-z)).T@v
SIG={'F51':.15,'F52':.15,'X05':.1,'W84':.15,'309':.12,'T09':.15,'T14':.25,'568':.2,'O18':.25,'G96':.45,'703':.8,'I41':.5,'T05':.8,'T08':.8,'M22':.8,'W68':.8,'695':.5,'691':.5,'645':.2,'E12':.8,'D29':.8,'C51':.8,'N94':.4,'W94':.4,'V00':.3,'267':.3,'H15':.4,'J75':.5,'C57':2.,'704':1.2,'699':.9,'644':.6,'608':.8,'950':.5,'G37':.3,'W14':.3,'W93':.4,'W15':.4}
def read(d):
    """rows: dict(t (TDB days from J2000), utc jd, ra, de (deg), code, mag, band, note, line, sat)"""
    f=HERE+'/obs/'+d.replace(' ','_').replace('/','_')+'.txt'; out=[]; L=open(f).read().split('\n'); k=0
    while k<len(L):
        l=L[k].ljust(80); k+=1
        if len(l.strip())<60 or l[14] in 'RrsvxXVW': continue
        try: j0,fr=jd(int(l[15:19]),int(l[20:22]),float(l[23:32])); h,m,s=l[32:34],l[35:37],l[38:44]; ra=15*(int(h)+(float(m) if m.strip() else 0)/60+(float(s) if s.strip() else 0)/3600); D,Mi,Se=l[45:47],l[48:50],l[51:56]; de=(int(D)+(float(Mi) if Mi.strip() else 0)/60+(float(Se) if Se.strip() else 0)/3600)*(-1 if l[44]=='-' else 1)
        except ValueError: continue
        sat=None
        if l[14]=='S':
            if k<len(L) and L[k][14:15]=='s':
                q=L[k]; k+=1; sc=(1/149597870.7 if q[32]=='1' else 1.); g=lambda s:float(s[0]+s[1:].strip()) if s.strip() else 0.; 
                try: sat=np.array([g(q[34:45]),g(q[46:57]),g(q[58:69])])*sc
                except ValueError: continue
            else: continue
        j=j0+fr; code=l[77:80]; mg=l[65:70].strip(); old=j<2449000
        out.append(dict(utc=j,t=(j0-2451545.0)+fr+dt_tdb(j),ra=ra,de=de,code=code,mag=float(mg) if re.fullmatch(r'\d+\.?\d*',mg) else None,band=l[70],note=l[13:15],line=l.rstrip(),sig=(1.5 if old else SIG.get(code,.7)),geo=(sat if sat is not None else site(code,j))))
    out.sort(key=lambda o:o['t']); 
    from collections import Counter
    c=Counter((o['code'],round(o['utc']-.2)) for o in out)
    for o in out: n=c[(o['code'],round(o['utc']-.2))]; o['w']=o['sig']*np.sqrt(max(1,n/4)); o['night']=(o['code'],round(o['utc']-.2))
    return out
def el2state(a,e,i,O,w,M):   # heliocentric ecliptic elements (deg) at T0 -> barycentric equatorial
    r=np.radians; E=r(M)
    for _ in range(50): E-=(E-e*np.sin(E)-r(M))/(1-e*np.cos(E))
    x,y=a*(np.cos(E)-e),a*np.sqrt(1-e*e)*np.sin(E); n=np.sqrt(GMS/a**3); vx,vy=-a*n*np.sin(E)/(1-e*np.cos(E)),a*n*np.sqrt(1-e*e)*np.cos(E)/(1-e*np.cos(E))
    cO,sO,ci,si,cw,sw=np.cos(r(O)),np.sin(r(O)),np.cos(r(i)),np.sin(r(i)),np.cos(r(w)),np.sin(r(w)); Pq=np.array([[cO*cw-sO*sw*ci,-cO*sw-sO*cw*ci],[sO*cw+cO*sw*ci,-sO*sw+cO*cw*ci],[sw*si,cw*si]]); ec=np.array([[1,0,0],[0,np.cos(EPS),-np.sin(EPS)],[0,np.sin(EPS),np.cos(EPS)]])
    s=eph.get_particle('sun',T0); return np.r_[ec@Pq@[x,y]+[s.x,s.y,s.z],ec@Pq@[vx,vy]+[s.vx,s.vy,s.vz]]
def state2el(X,t=T0):
    X=np.atleast_2d(X); s=eph.get_particle('sun',t); ec=np.array([[1,0,0],[0,np.cos(EPS),np.sin(EPS)],[0,-np.sin(EPS),np.cos(EPS)]]); p=(X[:,:3]-[s.x,s.y,s.z])@ec.T; v=(X[:,3:]-[s.vx,s.vy,s.vz])@ec.T
    R=np.linalg.norm(p,axis=1); a=1/(2/R-(v**2).sum(1)/GMS); h=np.cross(p,v); ev=np.cross(v,h)/GMS-p/R[:,None]; e=np.linalg.norm(ev,axis=1); i=np.arccos(h[:,2]/np.linalg.norm(h,axis=1)); O=np.arctan2(h[:,0],-h[:,1]); n=np.c_[np.cos(O),np.sin(O),0*O]; w=np.arctan2((np.cross(n,ev)*h).sum(1)/np.linalg.norm(h,axis=1),(n*ev).sum(1)); E=np.arctan2((p*v).sum(1)/np.sqrt(GMS*a),1-R/a); d=np.degrees
    return np.c_[a,e,d(i),d(O)%360,d(w)%360,d(E-e*np.sin(E))%360]
_ec={}
def earth(t):
    if t not in _ec: p=eph.get_particle('earth',t); _ec[t]=np.array([p.x,p.y,p.z])
    return _ec[t]
def sky(X,obs):
    """RA, Dec (deg) of each start state at each sighting time; shape (n states, n obs)"""
    X=np.atleast_2d(X); n=len(X); ts=np.array([o['t'] for o in obs]); g=np.array([earth(o['t'])+o['geo'] for o in obs]); P=np.zeros((n,len(ts),3)); V=P.copy()
    for sgn in (-1,1):
        k=np.where(ts<=T0)[0][::-1] if sgn<0 else np.where(ts>T0)[0]
        if not len(k): continue
        s=rebound.Simulation(); ax=assist.Extras(s,eph); s.t=T0; s.ri_ias15.min_dt=.5; s.ri_ias15.adaptive_mode=2
        for x in X: s.add(m=0,x=x[0],y=x[1],z=x[2],vx=x[3],vy=x[4],vz=x[5])
        for j in k:
            tt=ts[j]-np.linalg.norm(X[0,:3]*0+(P[0,j] if P[0,j].any() else 0)-g[j])/C*0-.012
            ax.integrate_or_interpolate(tt)
            for q in range(n): p=s.particles[q]; P[q,j]=(p.x,p.y,p.z); V[q,j]=(p.vx,p.vy,p.vz)
    sun=np.array([[(lambda p:(p.x,p.y,p.z))(eph.get_particle('sun',t))][0] for t in ts]); base=P.copy(); tau=np.full((n,len(ts)),.012)
    for _ in range(4):
        dt=.012-tau; rr=base-sun; acc=-GMS*rr/np.linalg.norm(rr,axis=2)[:,:,None]**3; Q=base+V*dt[:,:,None]+.5*acc*dt[:,:,None]**2; tau=np.linalg.norm(Q-g,axis=2)/C
    u=Q-g; d=np.linalg.norm(u,axis=2); return np.degrees(np.arctan2(u[...,1],u[...,0]))%360,np.degrees(np.arcsin(u[...,2]/d)),d
def resid(ra,de,obs):
    a=np.array([o['ra'] for o in obs]); d=np.array([o['de'] for o in obs]); return np.stack([((a-ra+180)%360-180)*np.cos(np.radians(d))*3600,(d-de)*3600],-1)   # seen minus predicted, arcsec
STEP=np.array([1e-6]*3+[1e-8]*3)
def fit(x0,obs,it=8,rej=4.,verbose=False,keep=None,first_cut=None):
    x=np.array(x0,float); w=np.array([o['w'] for o in obs]); use=np.ones(len(obs),bool) if keep is None else keep.copy()
    if first_cut: ra,de,_=sky(x,obs); use=np.linalg.norm(resid(ra[0],de[0],obs),axis=1)<first_cut
    for k in range(it):
        ra,de,_=sky(np.vstack([x]+[x+np.eye(6)[j]*STEP[j] for j in range(6)]),obs); r=resid(ra[0],de[0],obs); J=np.stack([-(resid(ra[j+1],de[j+1],obs)-r)/STEP[j] for j in range(6)],-1)
        A=(J[use]/w[use][:,None,None]).reshape(-1,6); b=(r[use]/w[use][:,None]).ravel(); sc=np.linalg.norm(A,axis=0); N=(A/sc).T@(A/sc); cov=np.linalg.inv(N)/np.outer(sc,sc); dx=np.linalg.lstsq(A/sc,b,rcond=None)[0]/sc; x=x+dx; chi=np.linalg.norm(r,axis=1)/w
        if k>=2 and rej: use=(chi<rej) if keep is None else keep&(chi<rej)
        conv=np.sqrt(abs(dx@(N*np.outer(sc,sc))@dx))
        if verbose: print('   it',k,'rms %.3f"'%np.sqrt((r[use]**2).sum(1).mean()),'step %.3f sigma'%conv,'used',use.sum(),'/',len(obs))
        if conv<.02 and k>=4: break
    ra,de,_=sky(x,obs); r=resid(ra[0],de[0],obs); chi2=((r[use]/w[use][:,None])**2).sum(); nu=max(1,2*use.sum()-6); return dict(x=x,cov=cov*max(1,chi2/nu),r=r,use=use,rms=np.sqrt((r[use]**2).sum(1).mean()),rchi=chi2/nu)
