"""Compare all GO 7700 objects of our two pages with the Minor Planet Center files of 29-30 December 2026.
1. every orbit in MPCORB (two-body from its epoch, JWST position, light time) at each object's epochs; 2. every Webb (274) and Hubble (250) line of the Isolated Tracklet File near the field; 3. all other ITF lines near the field in July 2026."""
import gzip,re,json,csv,numpy as np,sys; sys.path.insert(0,"."); import orbit as o
D="mpc/"; R=o.Ref("ref"); GM=o.MTOT
P={}
for r in csv.DictReader(open("pos_t13.csv")): P.setdefault(r["id"],[]).append((float(r["mjd_utc"]),float(r["ra_deg"]),float(r["dec_deg"]),float(r["ab_mag_f150w2"])))
for x in json.load(open("t2/results.json"))["objects"]: P["T2-%d"%x["id"]]=list(zip(x["mjd"],x["ra"],x["dec"],x["mag"]))
P["mover 1"]=[(61234.10554,210.943401,-11.563787,27.77),(61236.35689,210.941768,-11.561374,27.79)]; P["mover 2"]=[(61236.35689,210.983750,-11.524929,28.16),(61237.93799,210.982955,-11.525550,28.04)]
c=lambda x:"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ".index(x)
import datetime as dt
E={}
def ep(s):
    if s not in E: E[s]=(dt.date({"I":1800,"J":1900,"K":2000}[s[0]]+int(s[1:3]),c(s[3]),c(s[4]))-dt.date(1858,11,17)).days
    return E[s]
A=[];N=[];go=False
for l in gzip.open(D+"MPCORB.DAT.gz","rt",encoding="latin1"):
    if l.startswith("-----"): go=True; continue
    if not go or len(l)<103: continue
    try: A.append((ep(l[20:25]),float(l[26:35]),float(l[37:46]),float(l[48:57]),float(l[59:68]),float(l[70:79]),float(l[92:103]),float(l[8:13] or "nan") if l[8:13].strip() else np.nan)); N.append(l[166:194].strip() or l[:7])
    except ValueError: pass
A=np.array(A); print("MPCORB orbits read",len(A),"epochs",np.unique(A[:,0],return_counts=True)[1].max()); eps=np.radians(23.43928)
def sky(t):
    ob=R.roman(np.array([t]))[0]; sun=0
    q=np.array(np.genfromtxt("ref/sun.csv",delimiter=",",names=True).tolist()); s=np.array([np.interp(t+2400000.5,q[:,0],q[:,k]) for k in (1,2,3)]); ob=ob-s; tau=np.zeros(len(A))
    for _ in range(3):
        n=np.sqrt(2.9591220828559e-4/A[:,6]**3); M=np.radians(A[:,1])+n*(t-A[:,0]-tau); M=np.mod(M+np.pi,2*np.pi)-np.pi; e=A[:,5]; G=M+e*np.sin(M)
        for _ in range(30): G-=(G-e*np.sin(G)-M)/(1-e*np.cos(G))
        x=A[:,6]*(np.cos(G)-e); y=A[:,6]*np.sqrt(1-e*e)*np.sin(G); w,O,i=np.radians(A[:,2]),np.radians(A[:,3]),np.radians(A[:,4]); cw,sw,cO,sO,ci,si=np.cos(w),np.sin(w),np.cos(O),np.sin(O),np.cos(i),np.sin(i)
        X=(cO*cw-sO*sw*ci)*x+(-cO*sw-sO*cw*ci)*y; Y=(sO*cw+cO*sw*ci)*x+(-sO*sw+cO*cw*ci)*y; Z=sw*si*x+cw*si*y; Yq=Y*np.cos(eps)-Z*np.sin(eps); Zq=Y*np.sin(eps)+Z*np.cos(eps); d=np.c_[X,Yq,Zq]-ob; r=np.linalg.norm(d,axis=1); tau=r/173.1446
    hel=np.sqrt(X*X+Y*Y+Z*Z); return np.degrees(np.arctan2(d[:,1],d[:,0]))%360,np.degrees(np.arcsin(d[:,2]/r)),r,A[:,7]+5*np.log10(np.maximum(hel*r,1e-9))
ts=sorted({round(p[0],5) for v in P.values() for p in v}); S={t:sky(t) for t in ts}
C=N.index("(134340) Pluto") if "(134340) Pluto" in N else None
print("control Pluto",None if C is None else [round(float(q[C]),4) for q in S[ts[0]]],"at",ts[0])
for n,v in P.items():
    d=[]
    for t,ra,de,m in v:
        a=S[round(t,5)]; d.append(np.hypot((a[0]-ra)*np.cos(np.radians(de)),a[1]-de)*60)
    d=np.max(d,0); a=S[round(v[0][0],5)]; far=a[2]>25; i=np.nanargmin(d); j=np.where(far)[0][np.nanargmin(d[far])]
    print(f"{n:8s} nearest of all: {N[i]} {d[i]:.1f}' at {a[2][i]:.1f} au V {a[3][i]:.1f} | nearest beyond 25 au: {N[j]} {d[j]:.0f}' at {a[2][j]:.1f} au V {a[3][j]:.1f}; beyond 25 au within 30': {(d[far]<30).sum()}")
f=(A[:,6]>30)&(A[:,7]>10.5); a=S[ts[0]]; print("faint distant orbits in MPCORB (a>30, H>10.5):",f.sum(),[(N[k],round(float(a[0][k]),2),round(float(a[1][k]),2),round(float(a[2][k]),1),float(A[k,7])) for k in np.where(f&(abs(a[0]-211)<4)&(abs(a[1]+11.6)<4))[0]][:20])
cnt={"274":0,"250":0}; near=[]; jul=[]
for l in gzip.open(D+"itf.txt.gz","rt",encoding="latin1"):
    s=l[77:80]
    try: ra=15*(int(l[32:34])+int(l[35:37])/60+float(l[38:44])/3600); de=(int(l[45:47])+int(l[48:50])/60+float(l[51:56] or 0)/3600)*(-1 if l[44]=="-" else 1)
    except ValueError: continue
    if s in cnt:
        cnt[s]+=1
        if abs(ra-210.5)<6 and abs(de+11.5)<6: near.append(l.rstrip())
    if l[15:22]=="2026 07" and abs(ra-210.97)<.5 and abs(de+11.57)<.5: jul.append(l.rstrip())
print("ITF lines from Webb (274)",cnt["274"],"Hubble (250)",cnt["250"],"near the field",len(near),near[:6]); print("ITF lines July 2026 within 0.5 deg:",len(jul)); print("\n".join(jul[:40]))
