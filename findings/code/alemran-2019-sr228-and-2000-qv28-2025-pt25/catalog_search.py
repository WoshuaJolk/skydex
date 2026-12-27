"""All pairs of asteroids closer than 10 m/s in orbit space. Usage: pairs.py MPCORB.DAT.gz outdir"""
import gzip,sys,json,re,time,numpy as np
from scipy.spatial import cKDTree
t0=time.time(); src,out=sys.argv[1:3]; rows=[];num=[]
with gzip.open(src,'rt',errors='replace') as f:
    for l in f:
        if l.startswith('-----'): break
    for l in f:
        if len(l)<194: continue
        try: num.append((float(l[26:35]),float(l[37:46]),float(l[48:57]),float(l[59:68]),float(l[70:79]),float(l[92:103]),float(l[8:13]) if l[8:13].strip() else 99,int(l[123:126]),int(l[105]) if l[105].isdigit() else 9)); rows.append((l[166:194].strip(),l[20:25],l[127:136].strip(),l[117:122].strip(),l[194:202]))
        except ValueError: continue
X=np.array(num); M,w,O,i,e,a,H,nopp,U=X.T; ep=np.array([r[1] for r in rows]); u,c=np.unique(ep,return_counts=True); best=u[c.argmax()]
ok=(ep==best)&(a>1.6)&(a<5.5)&(e<.6)&(((nopp>=3)&(U<=5))|((nopp==2)&(U<=3))); idx=np.where(ok)[0]
r=np.radians; av=2.62; va=29784/np.sqrt(av); k=.01        # one speed scale, close to the trial's
P=np.c_[np.sqrt(1.25)*np.log(a)*va,np.sqrt(2)*e*va,np.sqrt(2)*np.sin(r(i))*va,k*np.cos(r(O))*va,k*np.sin(r(O))*va,k*np.cos(r(O+w))*va,k*np.sin(r(O+w))*va][idx]
print('catalog',len(X),'epoch',best,'orbits used',len(idx),'%.0fs'%(time.time()-t0))
T=cKDTree(P); q=T.query_pairs(10.,output_type='ndarray'); d=np.linalg.norm(P[q[:,0]]-P[q[:,1]],axis=1); s=d.argsort(); q,d=q[s],d[s]
rng=np.random.default_rng(1); ctl=[]
for _ in range(2):
    A,B=rng.uniform(0,2*np.pi,(2,len(idx))); Q=P.copy(); Q[:,3:]=k*va*np.c_[np.cos(A),np.sin(A),np.cos(B),np.sin(B)]; z=cKDTree(Q).query_pairs(10.,output_type='ndarray'); ctl.append(np.linalg.norm(Q[z[:,0]]-Q[z[:,1]],axis=1))
for th in (1,2,3,4,6,8,10): print(f'closer than {th} m/s: real {int((d<th).sum())}, scrambled {np.mean([(c<th).sum() for c in ctl]):.1f}')
def ob(j):
    j=idx[j]; g=re.match(r'(?:\((\d+)\) ?)?(.*)',rows[j][0]); return dict(name=rows[j][0],num=g[1],desig=g[2],M=M[j],w=w[j],O=O[j],i=i[j],e=e[j],a=a[j],H=H[j],nopp=int(nopp[j]),U=int(U[j]),arc=rows[j][2],nobs=rows[j][3],last=rows[j][4])
L=[dict(d=float(x),A=ob(p),B=ob(b)) for x,(p,b) in zip(d,q)]; json.dump(L,open(out+'/pairs.json','w')); print('pairs',len(L),'objects',len({z for p in q for z in p}),'%.0fs'%(time.time()-t0))
