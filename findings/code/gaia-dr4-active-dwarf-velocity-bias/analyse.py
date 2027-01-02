"""v4 analysis. Everything is measured against velocity-shuffled skies made from the same stars."""
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys,glob,csv,json; sys.path.insert(0,'code'); import numpy as np, trace as T, search as S, clusters as C
from concurrent.futures import ProcessPoolExecutor as Pool
from scipy.spatial import cKDTree
from scipy.stats import nchypergeom_fisher,norm
fl=lambda s: float(s) if s not in('','null') else np.nan
def base(r,a): return (a>=.05 or a<.03) and fl(r['parallax'])>1 and fl(r['parallax_error'])<.1 and fl(r['ruwe'])<1.4 and 3000<=fl(r['teff'])<=5600 and fl(r['logg'])>3.5 and fl(r['radial_velocity_error'])<=3 and fl(r['rv_nb_transits'])>=8 and r['rv_assumed_sb2'].lower() not in('true','t','1') and fl(r['ipd_frac_multi_peak'])<=2 and fl(r['parallax'])-np.nan_to_num(fl(r['tentative_parallax_bias']))>1
def load(path):
    A,B={},{}
    for p in sorted(glob.glob(path+'/strip_*.csv')):
        for r in csv.DictReader(open(p)):
            a=fl(r['activityindex'])
            if base(r,a): (A if a>=.05 else B)[r['source_id']]=r
    return list(A.values()),list(B.values())
def phase(R):
    g=lambda k:np.array([fl(r[k]) for r in R]); return T.to_gal(g('ra'),g('dec'),g('parallax')-np.nan_to_num(g('tentative_parallax_bias')),g('pmra'),g('pmdec'),g('radial_velocity'))
def grouped(p,ref,rad=.025,dv=4.,nmin=2):
    """True if >= nmin ACTIVE stars (other than itself) lie within 25 pc and 4 km/s: co-moving group members"""
    t=cKDTree(ref[0]); o=np.zeros(len(p[0]),bool)
    for i,J in enumerate(t.query_ball_point(p[0],rad)):
        w=np.sqrt(((ref[1][J]-p[1][i])**2).sum(1))/T.K; d=np.abs(ref[0][J]-p[0][i]).sum(1); o[i]=((w<dv)&(d>0)).sum()>=nmin
    return o
def shuffler(p,k=100):
    k=min(k,len(p[0])//4)
    j=cKDTree(p[0]).query(p[0],k+1)[1][:,1:]; return lambda rng:(p[0],p[1][j[np.arange(len(j)),rng.integers(0,k,len(j))]])
DTP=[('s',int),('c',int),('d',float),('t',float),('v',float),('now',float)]
def job(a):
    off,xs,vs,ca,sg,sc=a; P=S.encounters(xs,vs,*ca,sg,sc); P['s']+=off; return P
def par(pool,p,ca,sg,sc=1.,n=4000): return [pool.submit(job,(i,p[0][i:i+n],p[1][i:i+n],ca,sg,sc)) for i in range(0,len(p[0]),n)]
got=lambda F:np.concatenate([f.result() for f in F] or [np.zeros(0,DTP)])
def cells(x,size=.15): return np.unique(np.floor(x/size).astype(int),axis=0,return_inverse=True)[1].ravel()
BINS=dict(primary_ge20=(20,1e9,0),sec_10_20=(10,20,0),sec_ge30=(30,1e9,0),sec_ge20_age20=(20,1e9,1),descr_3_10=(3,10,0))
def hits(P,b,yg): lo,hi,y=b; return S.best(P[yg[P['c']]] if y else P,lo,hi)
def did(obs,shuf,cell,rng,nb=1000):
    """obs[k][sg]: star indices; shuf[k][sg]: mean count. OR against shuffled OR: exact noncentral p, and a spatial-block-bootstrap p."""
    n=[[len(obs[k][s]) for s in(-1,1)] for k in(0,1)]; m=[[shuf[k][s] for s in(-1,1)] for k in(0,1)]
    o0=m[0][0]*m[1][1]/max(m[0][1]*m[1][0],1e-9); (a,b),(c,d)=n
    pex=float(nchypergeom_fisher(a+b+c+d,a+c,a+b,o0).sf(a-1)) if min(a+b,c+d)>0 else 1.
    L=lambda q:np.log((q[0][0]+.5)*(q[1][1]+.5)/((q[0][1]+.5)*(q[1][0]+.5)))-np.log(o0); W=[]
    H=[[np.bincount(cell[k][obs[k][s]],minlength=cell[k].max()+1) for s in(-1,1)] for k in(0,1)]
    for _ in range(nb): w=[rng.poisson(1,len(H[k][0])) for k in(0,1)]; W.append(L([[(H[k][i]*w[k]).sum() for i in(0,1)] for k in(0,1)]))
    se=float(np.std(W)); l=float(L(n)); return dict(obs=n,shuffled=m,log_or=l,se_block=se,p_exact=pex,p_block=float(norm.sf(l/se)) if se>0 else 1.)
def run(pool,ps,cl,nsh,rng,scale=1.,bins=BINS,keep=False):
    ca=S.cluster_arrays(cl); yg=np.array([c['age']<=20 for c in cl]); sh=[shuffler(p) for p in ps]
    O=[{s:par(pool,p,ca,s,scale) for s in(-1,1)} for p in ps]; O=[{s:got(F) for s,F in o.items()} for o in O]; Q=[{-1:[],1:[]} for _ in ps]
    for k in range(len(ps)):
        for b in range(0,nsh[k],5):
            F=[(s,par(pool,q,ca,s,scale)) for _ in range(min(5,nsh[k]-b)) for q in[sh[k](rng)] for s in(-1,1)]
            for s,f in F: Q[k][s].append(got(f))
    cell=[cells(p[0]) for p in ps]
    R={nm:did([{s:hits(O[k][s],b,yg)['s'] for s in(-1,1)} for k in(0,1)],[{s:float(np.mean([len(hits(q,b,yg)) for q in Q[k][s]])) for s in(-1,1)} for k in(0,1)],cell,rng) for nm,b in bins.items()}
    return (R,O,Q) if keep else R
def score(b,sh,ns,ncl):
    """expected chance encounters per sky at this cluster, at least this close and this fast (smoothed)"""
    rate=(np.bincount(sh['c'],minlength=ncl)+1)/ns; v=np.sort(sh['v']); return rate[b['c']]*(b['d']/S.DHIT)**2*(len(v)-np.searchsorted(v,b['v'])+1)/(len(v)+1)
def qvals(O,Q,ncl):
    """empirical FDR: chance encounters per sky scoring as well / observed scoring as well"""
    B=S.best(O,20); X=[S.best(q,20) for q in Q]; ns=len(X); h=ns//2; s1=np.concatenate(X[:h]); s2=np.concatenate(X[h:]) # score built on one half, calibrated on the other
    so=score(B,s1,h,ncl); sn=np.sort(score(s2,s1,h,ncl)); o=np.argsort(so); q=(np.searchsorted(sn,so[o],side='right')+1)/(ns-h)/np.arange(1,len(o)+1); q=np.minimum.accumulate(q[::-1])[::-1]; z=np.empty(len(o)); z[o]=np.minimum(q,1); return B,so,z
