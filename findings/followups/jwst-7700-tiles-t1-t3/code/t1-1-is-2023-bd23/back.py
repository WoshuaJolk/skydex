"""Where could each GO 7700 candidate be in the GO 1568 images (Jan-Feb 2023) and in July 2027? All bound orbits that fit the published positions.
Radial velocity (not measured) is scanned over the bound range; the other five parameters are fitted at each value and sampled from their covariance."""
import sys; sys.path.insert(0,".")
import re,csv,numpy as np,orbit as o
R=o.Ref("ref"); P={}
for r in csv.DictReader(open("pos_t13.csv")): P.setdefault(r["id"],[]).append((float(r["mjd_utc"]),float(r["ra_deg"]),float(r["dec_deg"]),float(r["ab_mag_f150w2"])))
cur=None
for l in open("t2.md",encoding="utf8"):
    c=[x.strip() for x in l.strip().strip("|").split("|")]
    if len(c)>=5 and re.fullmatch(r"6123\d\.\d+",c[2] if len(c)>2 else ""):
        if c[0]: cur=c[0] if c[0].startswith("mover") else "T2-"+c[0]
        ra,de=map(float,c[3].split(",")); P.setdefault(cur,[]).append((float(c[2]),ra,de,float(c[4].split()[0])))
PG={'mover 1':(1/44,.15/44),'mover 2':(1/45,.15/45)}  # two positions only: distance held to the page's value within 15 per cent
SIG=float(sys.argv[1]) if len(sys.argv)>1 else .02; rng=np.random.default_rng(1); T=[59968.8,59973.5,59979.4]; T27=[61600.0]
# 2023 mosaic outline
def corners():
    from subprocess import run
    return None
import json,os
FP=json.load(open("fp1568.json")) if os.path.exists("fp1568.json") else None
def inside(ra,de):
    from matplotlib.path import Path
    m=np.zeros(len(ra),bool)
    for q in FP: m|=Path(np.array(q)).contains_points(np.c_[ra,de])
    return m
out={}
for n,v in sorted(P.items()):
    if n.startswith("mover"): continue
    v=np.array(v); t=v[:,0]; B=o.basis(v[:,1].mean(),v[:,2].mean()); xy=o.tan(v[:,1],v[:,2],B); ob=R.roman(t); best=[]
    for frac in np.linspace(-.97,.97,41):
        p=np.array([xy[:,0].mean()/o.AS,xy[:,1].mean()/o.AS,1/45,0,0,0.]); p[3]=(xy[-1,0]-xy[0,0])/o.AS/(t[-1]-t[0])*0; 
        for it in range(25):
            g=p[2]; vesc=np.sqrt(2*o.MTOT*g); tr=np.hypot(p[3],p[4])/g; vr=frac*np.sqrt(max(vesc**2-tr**2,0)); p[5]=vr*g
            q=o.path(p,B,t,ob,R)[0]; J=o.jac(p,B,t,ob,R).reshape(-1,6)[:,:5]; r=(xy-q).ravel(); A=J/SIG; b=r/SIG
            W=np.zeros((3,5)); W[0,3]=W[1,4]=1/(vesc*g); W[2,2]=1/(PG[n][1] if n in PG else 1.); A2=np.r_[A,W]; b2=np.r_[b,-p[3:5]/(vesc*g),(PG.get(n,(1/45,1.))[0]-g)*W[2,2]]   # weak pull to bound speeds
            d=np.linalg.lstsq(A2,b2,rcond=None)[0]; p[:5]+=d; p[2]=np.clip(p[2],1/200,1/20)
        r=(xy-o.path(p,B,t,ob,R)[0])/SIG; C=np.linalg.inv(A2.T@A2); s=rng.multivariate_normal(p[:5],C,size=60); s=np.c_[s,np.full(60,p[5])]
        x,w=o.state(s,B); E=np.sum(w*w,1)/2-o.MTOT/np.linalg.norm(x,axis=1); best.append((float((r**2).sum()),s[(E<0)&(s[:,2]>0)]))
    c0=min(b[0] for b in best); S=np.concatenate([b[1] for b in best if b[0]<c0+4]); ra=[];de=[]
    T0=T+T27; obs=R.roman(np.array(T0)); xyp=o.path(S,B,T0,obs,R); a,d=o.sky(xyp,B)
    x,w=o.state(S,B); r=np.linalg.norm(x,axis=1); L=np.cross(x,w); en=np.sum(w*w,1)/2-o.MTOT/r; sma=-o.MTOT/2/en; e=np.sqrt(np.clip(1-np.sum(L*L,1)/o.MTOT/sma,0,1)); low=e<.3
    i1=[inside(a[:,k],d[:,k]) for k in range(3)] if FP else [low*0]*3
    sd=lambda z:np.subtract(*np.percentile(z,[84,16]))*60/2
    print(f"{n:8s} AB {v[:,3].mean():.2f} chi2 {c0:5.1f} dist {np.percentile(1/S[:,2],16):.1f}-{np.percentile(1/S[:,2],84):.1f} | 2023: RA {np.median(a[:,0]):.3f} Dec {np.median(d[:,0]):.3f} half-width {sd(a[:,0])*.98:.1f} x {sd(d[:,0]):.1f} arcmin; in 2023 images {100*i1[0].mean():.0f}% (e<0.3: {100*i1[0][low].mean() if low.any() else 0:.0f}%) | 2027: RA {np.median(a[:,3]):.3f} Dec {np.median(d[:,3]):.3f} +- {sd(a[:,3]):.1f}'",flush=True)
    out[n]=dict(ra=a[:,:3].tolist(),de=d[:,:3].tolist(),e=e.tolist(),ra27=a[:,3].tolist(),de27=d[:,3].tolist())
json.dump(out,open(f"back_{SIG}.json","w"))
