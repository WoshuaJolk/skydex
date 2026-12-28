"""Flies every asteroid brighter than H = 13 from 2027 to 2051 and lists each time one passes in front of a bright star."""
import numpy as np, ctypes as C, json, time, pandas as pd, stars
P=C.c_void_p; lib=C.CDLL('./libocc.dylib'); assert lib.init(b'.')==0
lib.occ.restype=C.c_long; lib.occ.argtypes=[C.c_int,P,P,C.c_double,C.c_double,C.c_int,P,C.c_double,C.c_double,C.c_int,P,C.c_long]; lib.sunpv.argtypes=[C.c_double,P]; lib.bodies.argtypes=[C.c_int,C.c_double,P]
OCC=np.dtype([('id','i4'),('star','i4'),('t','f8'),('b','f8'),('w','f8',3),('vw','f8',3),('dist','f8')])
AU=149597870.7; GMS=132712440041.279419*86400.**2; EPS=np.radians(84381.448/3600); ROT=np.array([[1,0,0],[0,np.cos(EPS),-np.sin(EPS)],[0,np.sin(EPS),np.cos(EPS)]])
def sun(t): o=np.zeros(6); lib.sunpv(t,o.ctypes.data); return o
def earth(t): o=np.zeros(6); lib.bodies(5,t,o.ctypes.data); return o
def asteroids():
    j=json.load(open('ast.json')); d=pd.DataFrame(j['data'],columns=j['fields'])
    for c in 'H diameter albedo epoch e a i om w ma'.split(): d[c]=pd.to_numeric(d[c])
    d=d[(d.e<.99)&d.a.notna()&d.ma.notna()&(d.epoch>2446200)].reset_index(drop=True); return d      # drops lost objects with no usable orbit
def state(d):
    e=d.e.values; a=d.a.values*AU; n=np.sqrt(GMS/a**3); M=np.radians(d.ma.values); M=(M+np.pi)%(2*np.pi)-np.pi; E=np.where(e<.8,M,np.pi*np.sign(M))
    for _ in range(60): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    x=a*(np.cos(E)-e); y=a*np.sqrt(1-e*e)*np.sin(E); r=a*(1-e*np.cos(E)); vx=-a*a*n/r*np.sin(E); vy=a*a*n/r*np.sqrt(1-e*e)*np.cos(E)
    om,w,i=[np.radians(d[k].values) for k in ('om','w','i')]; co,so,cw,sw,ci,si=np.cos(om),np.sin(om),np.cos(w),np.sin(w),np.cos(i),np.sin(i)
    PP=np.array([co*cw-so*sw*ci,so*cw+co*sw*ci,sw*si]); QQ=np.array([-co*sw-so*cw*ci,-so*sw+co*cw*ci,cw*si])
    X=np.vstack([ROT@(PP*x+QQ*y),ROT@(PP*vx+QQ*vy)]).T; S={t:sun(t) for t in set(d.epoch)}; return np.ascontiguousarray(X+np.array([S[t] for t in d.epoch]))
def run(s,t0,st,ts,t1,bmax=12000.,eps=1e-7,nth=8):
    s=np.ascontiguousarray(s); t0=np.ascontiguousarray(t0,'f8'); cap=400000; o=np.zeros(cap,OCC); k=lib.occ(len(s),s.ctypes.data,t0.ctypes.data,ts,t1,len(st),st.ctypes.data,bmax,eps,nth,o.ctypes.data,cap); assert k<=cap,k; return o[:k]
def size(a): return a.diameter if a.diameter==a.diameter else 1329/np.sqrt(a.albedo if a.albedo==a.albedo else .08)*10**(-a.H/5)
if __name__=='__main__':
    import ground
    sd=stars.load(); st=stars.arrays(sd); d=asteroids(); X=state(d); T=time.time(); o=run(X,d.epoch.values,st,2461406.5,2470172.5); print(len(d),'asteroids,',len(sd),'stars,',len(o),'passes within 12,000 km, %.0f s'%(time.time()-T)); print(sd.src.value_counts().to_dict())
    rows=[]
    for q in o:
        t=q['t']; e=earth(t)[:3]; k=st[q['star']]; s=k[:3]+k[3:6]*(t-stars.T91)-k[6]*e/AU; s/=np.linalg.norm(s); u=sun(t)[:3]-e; u/=np.linalg.norm(u); a=d.iloc[q['id']]; D=size(a); v=np.linalg.norm(q['vw'])/86400
        if q['b']>6378+D: continue
        jd,la,lo,al,sa=ground.path(q['t'],q['w'],q['vw'],s,u); g=(al>5)&(sa<-6)
        rows.append(dict(t=t,utc=ground.cal(t),hip=int(sd.hip[q['star']]),hp=sd.hp[q['star']],name=a.full_name.strip(),spk=a.spkid,D=round(D,1),D_known=a.diameter==a.diameter,b=q['b'],au=q['dist']/AU,sec=D/v,sun_angle=np.degrees(np.arccos(s@u)),cc=a.condition_code,night=g.mean()))
    R=pd.DataFrame(rows).sort_values('t').reset_index(drop=True); R.to_csv('all.csv',index=False); N=R[R.night>0]; print(len(R),'cross the Earth;',len(N),'on its night side;',(N.hp<3).sum(),'with a star brighter than 3;',(N.hp<1.7).sum(),'brighter than 1.7'); print(N[N.hp<2.1].drop(columns=['t','spk','b']).round(2).to_string())
