"""Joint fit of Roman and 2024 DECam maps from the best path; freeze; forecast; list unused public images."""
import sys,json,re,collections,urllib.request; from runB import *; from refine import like; from astropy.time import Time
i=sys.argv[1]; r0=int(sys.argv[2]); o,F,M,T,buf,meta,s,ng=prep(i); sc0,Q,tgt,_=pickle.load(open(f'topB_{i}.pkl','rb'))[r0]; tgt=tgt.reshape(-1,2); td=utc2tdb(T); ob=obs_ctio(T); p0=o.fit4(*Q)[0]; W=1/np.r_[o.err,o.err]; y=o.obsxy.T.ravel(); st=np.array([.01,.01,.01,.01,1e-7,1e-6]); fr=lambda p:o.proj(o.sky(p,o.t,o.ob)[0]).T.ravel(); fd=lambda p:o.proj(o.sky(p,td,ob)[0]).ravel()
for _ in range(3):
    A=np.stack([np.r_[(fr(p0+st*np.eye(6)[k])-fr(p0))*W,(fd(p0+st*np.eye(6)[k])-fd(p0))/.2/np.sqrt(len(T))*3] for k in range(6)],1); b=np.r_[(y-fr(p0))*W,(tgt.ravel()-fd(p0))/.2/np.sqrt(len(T))*3]; q,*_=np.linalg.lstsq(A,b,rcond=None); p0=p0+q*st
rng=np.random.default_rng(1)
for rep in range(2):
    R0,D0=fr(p0),fd(p0); JR=np.stack([fr(p0+st*np.eye(6)[k])-R0 for k in range(6)],1); JD=np.stack([fd(p0+st*np.eye(6)[k])-D0 for k in range(6)],1)
    def L(q): u,w=like(D0+JD@q,buf,meta,s,PX); r=(y-R0-JR@q)*W; return .5*max(u,0)**2/max(w,1e-9)-.5*r@r,u/max(w,1e-9)**.5,r@r
    H=(JR*W[:,None]).T@(JR*W[:,None])+JD.T@JD/len(T)*70/.45**2; C=np.linalg.cholesky(np.linalg.inv(H)); x=np.zeros(6); l=L(x); best=(l,x); ch=[]
    for k in range(24000):
        xn=x+C@rng.standard_normal(6)*.8; ln=L(xn)
        if np.log(rng.random())<ln[0]-l[0]: x,l=xn,ln
        if l[0]>best[0][0]: best=(l,x)
        if k>4000 and k%20==0: ch.append(x)
    P=p0+np.array(ch)*st; p0=p0+best[1]*st
e=np.array([o.elems(p) for p in P[::4]]); E=o.elems(p0); print(i,'uncapped score',round(best[0][1],2),'Roman chi2',round(best[0][2],1),'/',2*len(o.t)-6,'a e i r',np.round(E,3),'+-',e.std(0).round(3),'q',round(E[0]*(1-E[1]),2)); pickle.dump((p0,P),open(f'orbitB_{i}_{r0}.pkl','wb'))
for d in ('2019-10-01','2021-10-01','2022-10-01','2023-10-01','2025-10-01','2026-09-24'):
    t=np.array([Time(d).mjd+.2]); q=np.array([o.proj(o.sky(p,utc2tdb(t),obs_ctio(t))[0])[0] for p in P[::8]]); w=o.sky(p0,utc2tdb(t),obs_ctio(t))[0][0]; print('  ',d,'ra dec',round(np.degrees(np.arctan2(w[1],w[0]))%360,4),round(np.degrees(np.arcsin(w[2])),4),'1sig"',np.sqrt(np.linalg.eigvalsh(np.cov(q.T))).round(2))
def sky(m): w=o.sky(p0,utc2tdb(m),obs_ctio(m))[0]; return np.degrees(np.arctan2(w[:,1],w[:,0]))%360,np.degrees(np.arcsin(w[:,2]))
have={round(float(x['mjd']),4) for x in csv.DictReader(open('chipsB.csv')) if x['obj']==i}; out=[]
from concurrent.futures import ThreadPoolExecutor as TP
def qy(a):
    lo,hi=a; m=np.arange(Time(lo).mjd,Time(hi).mjd+1.); r,d=sky(m); b={"outfields":["md5sum","dateobs_center","caldat","ifilter","exposure","proposal","archive_filename","release_date","depth","hdu:hdu_idx","hdu:ra_min","hdu:ra_max","hdu:dec_min","hdu:dec_max"],"search":[["instrument","decam"],["proc_type","instcal"],["prod_type","image"],["hdu:ra_center",r.min()-.18,r.max()+.18],["hdu:dec_center",d.min()-.1,d.max()+.1],["caldat",lo,hi]]}
    for t in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request('https://astroarchive.noirlab.edu/api/adv_search/find/?rectype=hdu&limit=50000',json.dumps(b).encode(),{'Content-Type':'application/json'}),timeout=90))[1:]
        except Exception as x: err=x; time.sleep(3)
    print('QUERY FAILED',a,err); return []
S=[(f'{y}-{a}',f'{y+(b<a)}-{b}') for y in(2021,2022,2023,2024,2025,2026) for a,b in(('06-01','08-31'),('09-01','10-31'),('11-01','02-28')) if not(y==2026 and a=='11-01')]
with TP(3) as ex: D=sum(ex.map(qy,S),[])
v={}
for x in D: n=int((re.search(r'_v(\d+)',x['archive_filename']) or [0,-1])[1]); v[x['dateobs_center']]=max(v.get(x['dateobs_center'],(-9,'')),(n,x['md5sum']))
prop=0
for x in D:
    if v[x['dateobs_center']][1]!=x['md5sum']: continue
    m=Time(x['dateobs_center'].rstrip('Z'),scale='utc').mjd; bnd=x['ifilter'].split()[0]
    if round(m,4) in have or bnd not in('g','r','i','z','VR'): continue
    r,d=sky(np.array([m])); r,d=r[0],d[0]
    if not(float(x['hdu:ra_min'])+.003<r<float(x['hdu:ra_max'])-.003 and float(x['hdu:dec_min'])+.003<d<float(x['hdu:dec_max'])-.003): continue
    if x['release_date'][:10]>'2026-12-28': prop+=1; continue
    h=70/3600; out.append(dict(obj=i,mjd=m,band=bnd,exp=float(x['exposure']),depth=x['depth'],md5=x['md5sum'],hdu=x['hdu:hdu_idx'],frac=2,ra_lo=r-h,ra_hi=r+h,de_lo=d-h,de_hi=d+h,caldat=x['caldat'],prop=x['proposal']))
print('unused public images',len(out),collections.Counter((x['caldat'][:7],x['band'],x['depth']and round(float(x['depth']),1)) for x in out),'proprietary',prop)
if out: w=csv.DictWriter(open(f'holdB_{i}.csv','w',newline=''),out[0].keys()); w.writeheader(); w.writerows(out)
