import pickle,numpy as np,json,tess_stars2px as t
rows=[r for r in pickle.load(open('mpcorb.pkl','rb')) if r[1]<=14.0]
num=np.array([r[0] for r in rows]);H=np.array([r[1] for r in rows]);G=np.array([r[2] for r in rows])
M0,w,O,inc,e,n,a=[np.radians(np.array([r[k] for r in rows])) if k<8 else np.array([r[k] for r in rows]) for k in (4,5,6,7,8,9,10)]
n=np.degrees(n) if False else np.array([r[9] for r in rows]) # deg/day
JD0=2461200.5  # 2026-06-09.0 TT (K2669)
eps=np.radians(23.43928)
def kep(M,e):
    E=M.copy()
    for _ in range(30): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def helio(JD,M0,w,O,inc,e,n,a):
    M=M0+np.radians(n*(JD-JD0)); E=kep(np.mod(M,2*np.pi),e)
    x=a*(np.cos(E)-e); y=a*np.sqrt(1-e*e)*np.sin(E)
    cw,sw,cO,sO,ci,si=np.cos(w),np.sin(w),np.cos(O),np.sin(O),np.cos(inc),np.sin(inc)
    X=(cw*cO-sw*sO*ci)*x+(-sw*cO-cw*sO*ci)*y
    Y=(cw*sO+sw*cO*ci)*x+(-sw*sO+cw*cO*ci)*y
    Z=(sw*si)*x+(cw*si)*y
    return X,Y,Z
# Earth (J2000 ecliptic) mean elements
def earth(JD):
    d=JD-2451545.0
    L=np.radians(100.46457+0.98560911*d); wp=np.radians(102.93768); e=0.0167086
    M=L-wp; E=kep(np.array([np.mod(M,2*np.pi)]),np.array([e]))[0]
    x=np.cos(E)-e; y=np.sqrt(1-e*e)*np.sin(E)
    return x*np.cos(wp)-y*np.sin(wp), x*np.sin(wp)+y*np.cos(wp), 0.0
sp=t.TESS_Spacecraft_Pointing_Data()
out={}
for j,(s,mid) in enumerate(zip(sp.sectors,sp.midtimes)):
    s=int(s)
    if s>107: break
    cr=np.radians(sp.camRa[:,j]);cd=np.radians(sp.camDec[:,j])
    hits={}
    for dd in np.arange(-12,12.01,1.0):
        JD=mid+dd
        X,Y,Z=helio(JD,M0,w,O,inc,e,n,a); ex,ey,ez=earth(JD)
        gx,gy,gz=X-ex,Y-ey,Z-ez
        # ecliptic->equatorial
        qy=gy*np.cos(eps)-gz*np.sin(eps); qz=gy*np.sin(eps)+gz*np.cos(eps)
        D=np.sqrt(gx*gx+qy*qy+qz*qz); r=np.sqrt(X*X+Y*Y+Z*Z)
        ra=np.arctan2(qy,gx)%(2*np.pi); de=np.arcsin(qz/D)
        cosph=(r*r+D*D-1.0)/(2*r*D); ph=np.arccos(np.clip(cosph,-1,1))
        t2=np.tan(ph/2); P=(1-G)*np.exp(-3.33*t2**0.63)+G*np.exp(-1.87*t2**1.22)
        V=H+5*np.log10(r*D)-2.5*np.log10(P)
        c=np.sin(de)[:,None]*np.sin(cd)+np.cos(de)[:,None]*np.cos(cd)*np.cos(ra[:,None]-cr)
        k=np.where((c>np.cos(np.radians(17))).any(1)&(V<16.5))[0]
        if len(k)==0: continue
        res=t.tess_stars2px_function_entry(k,np.degrees(ra[k]),np.degrees(de[k]),trySector=s)
        oid,cam,col,row=res[0],res[4],res[6],res[7]
        ok=(col>60)&(col<2080)&(row>15)&(row<2035)
        for o in np.unique(oid[ok]):
            hits.setdefault(int(num[o]),[]).append(round(float(V[o]),2))
    out[s]={k:[len(v),round(min(v),2),round(float(np.median(v)),2)] for k,v in hits.items()}
    print(s,len(out[s]),sum(v[0]>=5 for v in out[s].values()),flush=True)
json.dump(out,open('cover_all.json','w'))
