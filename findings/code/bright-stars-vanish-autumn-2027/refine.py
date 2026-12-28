"""Rechecks chosen events with NASA JPL Horizons and gives the odds for each city. Writes events.jsonl."""
import json, sys, time, urllib.parse, urllib.request, numpy as np, pandas as pd, stars, ground
from scipy.optimize import minimize_scalar
from scipy.stats import norm
from scan import earth, sun, AU
def ask(q):
    b={"format":"json","OBJ_DATA":"'NO'","MAKE_EPHEM":"'YES'","CSV_FORMAT":"'YES'"}
    t=json.load(urllib.request.urlopen("https://ssd.jpl.nasa.gov/api/horizons.api?"+urllib.parse.urlencode({**b,**q}),timeout=60))['result']
    if '$$SOE' not in t: raise RuntimeError(t[-400:])
    return [[p.strip() for p in l.split(',')] for l in t.split('$$SOE')[1].split('$$EOE')[0].strip().split('\n')]
def bend(p,e,sn):
    """unit direction seen from the Earth after the Sun bends the light. p: object, km from the Sun's centre along with e; None distance = star"""
    u=p-e; u/=np.linalg.norm(u); q=(p-sn)/np.linalg.norm(p-sn); E=e-sn; r=np.linalg.norm(E); E=E/r; g=2*1.32712440041e11/(299792.458**2*r)
    v=u+g/(1+q@E)*((u@q)*E-(E@u)*q); return v/np.linalg.norm(v)
def refine(cmd,star,t,half=0.03):
    k=stars.arrays(star.to_frame().T)[0]
    for _ in range(2):
        r=ask({"COMMAND":f"'{cmd}'","EPHEM_TYPE":"'VECTORS'","CENTER":"'500@399'","START_TIME":f"'JD{t-half:.7f}'","STOP_TIME":f"'JD{t+half:.7f}'","STEP_SIZE":"'30'","REF_PLANE":"'FRAME'","REF_SYSTEM":"'ICRF'","OUT_UNITS":"'KM-S'","VEC_TABLE":"'2'","VEC_CORR":"'LT'","TIME_TYPE":"'TDB'"})
        T=np.array([float(x[0]) for x in r]); X=np.array([[float(v) for v in x[2:5]] for x in r]); W=[]
        for ti,xi in zip(T,X):
            e=earth(ti)[:3]; sn=sun(ti)[:3]; s=k[:3]+k[3:6]*(ti-stars.T91)-k[6]*e/AU; s/=np.linalg.norm(s); S=bend(e+s*1e16,e,sn); D=np.linalg.norm(xi); d=bend(e+xi,e,sn)*D; W.append(d-(d@S)*S)
        W=np.array(W); c=np.array([np.polyfit(T-t,W[:,i],4) for i in range(3)]); f=lambda x:np.linalg.norm([np.polyval(ci,x) for ci in c])
        m=minimize_scalar(f,bounds=(-half,half),method='bounded',options=dict(xatol=1e-9)).x; t0,t=t,t+m
        if abs(m)<half*.3: break
    w=np.array([np.polyval(ci,m) for ci in c]); vw=np.array([np.polyval(np.polyder(ci),m) for ci in c]); e=earth(t)[:3]; s=k[:3]+k[3:6]*(t-stars.T91)-k[6]*e/AU; s/=np.linalg.norm(s); sn=sun(t)[:3]-e; sn/=np.linalg.norm(sn)
    q=ask({"COMMAND":f"'{cmd}'","EPHEM_TYPE":"'OBSERVER'","CENTER":"'500@399'","START_TIME":f"'JD{t-.01:.6f}'","STOP_TIME":f"'JD{t+.01:.6f}'","STEP_SIZE":"'1'","QUANTITIES":"'36,37'","ANG_FORMAT":"'DEG'","EXTRA_PREC":"'YES'"})[0]
    v=[float(x) for x in q[1:] if x and x.replace('.','').replace('-','').replace('E','').replace('+','').isdigit()]; smaa,smia,th=v[2]*1e3/3,v[3]*1e3/3,np.radians(v[4])     # 1-sigma ellipse, mas; angle from east toward north
    R=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]); Ca=R@np.diag([smaa**2,smia**2])@R.T; Cs=stars.cov(star,t); D=np.linalg.norm(X[15]); km=D*stars.MAS
    ea=np.array([-s[1],s[0],0]); ea/=np.linalg.norm(ea); ed=np.cross(s,ea); n=vw/np.linalg.norm(vw); cr=np.cross(s,n); pr=lambda C,a:np.sqrt(np.array([a@ea,a@ed])@C@np.array([a@ea,a@ed]))*km
    return dict(t=t,w=w.tolist(),vw=vw.tolist(),s=s.tolist(),u=sn.tolist(),au=D/AU,km_per_mas=km,sig_star=pr(Cs,cr),sig_ast=pr(Ca,cr),sig=pr(Cs+Ca,cr),sig_along=pr(Cs+Ca,n),pos3=v[:2],star=star['src'])
def cities(ev,D,C,maxoff=None):
    """odds that each city sees the star vanish: distance from the shadow's centre line (in the plane of the sky) against its error"""
    s,vw,w=[np.array(ev[k]) for k in ('s','vw','w')]; n=vw/np.linalg.norm(vw); cr=np.cross(s,n); sp=np.linalg.norm(vw); p=ground.site(C.latitude.values,C.longitude.values); t=np.full(len(C),ev['t']); u=np.array(ev['u'])
    for _ in range(4): M=ground.c2t(t); g=np.einsum('nji,nj->ni',M,p); t=ev['t']+((g-w)@n)/sp
    up=g/np.linalg.norm(g,axis=1)[:,None]; x=(g-w)@cr; a=np.degrees(np.arcsin(up@s)); b=np.degrees(np.arcsin(up@u)); odds=norm.cdf((x+D/2)/ev['sig'])-norm.cdf((x-D/2)/ev['sig'])
    return pd.DataFrame(dict(city=C.name.values,cc=C.countrycode.values,pop=C.population.values,utc=[ground.cal(z,'%H:%M:%S') for z in t],off_km=np.round(x,1),odds=np.round(odds,3),alt=np.round(a),sun=np.round(b)))[(a>3)&(b<-4)]
if __name__=='__main__':
    R=pd.read_csv('all.csv'); sd=stars.load().set_index('hip',drop=False); hp,sec,hi=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3]; E=R[(R.night>0)&(((R.hp<hp))|((R.sec>sec)&(R.hp<float(hi))))]; print(len(E),'events'); f=open('events.jsonl','w'); T=time.time()
    for r in E.itertuples():
        cmd=f'DES={r.spk};'; ev=refine(cmd,sd.loc[r.hip],r.t); ev.update(name=r.name,hip=r.hip,hp=r.hp,D=r.D,D_known=bool(r.D_known),b_mine=r.b); f.write(json.dumps(ev)+'\n'); f.flush(); print(ground.cal(ev['t'],'%Y-%m-%d %H:%M:%S'),r.hip,round(r.hp,2),r.name,'D %.0f'%r.D,'| miss vs mine %.0f km'%(np.linalg.norm(ev['w'])-r.b),'| cross-track error: star %.0f asteroid %.0f total %.0f km (%s)'%(ev['sig_star'],ev['sig_ast'],ev['sig'],ev['star']),flush=True); time.sleep(.3)
    print('%.0f s'%(time.time()-T))
