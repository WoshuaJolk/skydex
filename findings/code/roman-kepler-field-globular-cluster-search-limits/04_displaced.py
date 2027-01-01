import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import warnings, json, numpy as np, pandas as pd
warnings.simplefilter("ignore")
from scipy.signal import fftconvolve
from scipy.spatial import cKDTree
ARC=3600.0; RA0,DEC0=290.7,44.5; CELL=30.0
tile=json.load(open("work/muse_kepgc/sample/tile.json"))
cov=np.load("work/pm/kepler1087/coverage_1arcmin.npy")
gx0a=tile["gx0"]*3600.0; gy0a=tile["gy0"]*3600.0; margin=1800.0
X0=gx0a-margin; Y0=gy0a-margin; X1=gx0a+cov.shape[1]*60.0+margin; Y1=gy0a+cov.shape[0]*60.0+margin
NX=int(np.ceil((X1-X0)/CELL)); NY=int(np.ceil((Y1-Y0)/CELL))
cx=X0+(np.arange(NX)+0.5)*CELL; cy=Y0+(np.arange(NY)+0.5)*CELL
ri=np.floor((cx-gx0a+30.0)/60.0).astype(int); rj=np.floor((cy-gy0a+30.0)/60.0).astype(int)
cov01=np.zeros((NY,NX),np.float32); vi=(ri>=0)&(ri<cov.shape[1]); vj=(rj>=0)&(rj<cov.shape[0])
cov01[np.ix_(np.where(vj)[0],np.where(vi)[0])]=(cov>0).astype(np.float32)[np.ix_(rj[vj],ri[vi])]
def disk(r,ann=None):
    R=int(np.ceil(r/CELL)); yy,xx=np.mgrid[-R:R+1,-R:R+1]; d=np.hypot(xx*CELL,yy*CELL)
    return ((d<=r) if ann is None else ((d>ann)&(d<=r))).astype(np.float32)
def hist(x,y):
    ix=np.floor((x-X0)/CELL).astype(int); iy=np.floor((y-Y0)/CELL).astype(int)
    ok=(ix>=0)&(ix<NX)&(iy>=0)&(iy<NY); H=np.zeros((NY,NX),np.float32); np.add.at(H,(iy[ok],ix[ok]),1.0); return H
S=pd.read_parquet("work/muse_kepgc/sample/point.parquet")
H=hist(S.x.values,S.y.values); HC=hist(S.x.values[S.inbox.values],S.y.values[S.inbox.values])
kin=disk(180.0); kann=disk(720.0,ann=360.0)
nin=fftconvolve(H,kin,mode="same"); nann=fftconvolve(H,kann,mode="same")
nin_c=fftconvolve(HC,kin,mode="same"); nann_c=fftconvolve(HC,kann,mode="same")
ain=fftconvolve(cov01,kin,mode="same")*CELL*CELL; aank=fftconvolve(cov01,kann,mode="same")*CELL*CELL
sc=ain/np.maximum(aank,1e-9)
exc=nin-nann*sc; sig=exc/np.sqrt(np.maximum(nin+sc**2*nann,1e-9))
exc_c=nin_c-nann_c*sc; sig_c=exc_c/np.sqrt(np.maximum(nin_c+(sc**2)*nann_c,1e-9))
covin=ain/(np.pi*180**2); covann=aank/(np.pi*(720**2-360**2))
def passmask():
    return (covin>=0.8)&(covann>=0.5)&(sig>=6)&(exc>=30)&(sig_c>=4)&(exc_c>=10)&(nin_c>=20)
P=passmask(); kept=(covin>=0.8)&(covann>=0.5)
print(f"primary pass cells={int(P.sum())} kept centres={int(kept.sum())}",flush=True)
# (a') displaced grids: subgrids offset by 11 arcmin (22 cells) in x/y from a coarse 2-arcmin centre lattice
# primary lattice: cells with (i%4==0,j%4==0); displaced lattices shifted by 22 cells in each axis (4 combos)
def lattice_count(dx,dy,label):
    sub=np.zeros_like(P); ii=np.arange(22,NX-22,4); jj=np.arange(22,NY-22,4)
    # centres at lattice+offset, evaluated on the same maps
    sel=P[np.ix_(jj+dy,ii+dx)]&kept[np.ix_(jj+dy,ii+dx)]
    print(f"{label}: lattice centres={sel.size} pass={int(sel.sum())} frac={float(sel.mean()):.2e}",flush=True)
    return int(sel.sum()), int(sel.size)
res={}
res["primary_lattice"]=lattice_count(0,0,"primary lattice (i%4,j%4)")
for lab,dx,dy in [("disp +11x",22,0),("disp -11x",-22,0),("disp +11y",0,22),("disp -11y",0,-22),("disp +11+11",22,22),("disp -11-11",-22,-22)]:
    res[lab]=lattice_count(dx,dy,lab)
# random kept centres (seed frozen): distribution of sig/sig_c
rng=np.random.default_rng(20261213)
kj,ki=np.where(kept); pick=rng.integers(0,len(ki),20000)
rs=sig[kj[pick],ki[pick]]; rsc=sig_c[kj[pick],ki[pick]]
print(f"random centres: sigma percentiles {np.nanpercentile(rs,[50,99,99.9,100]).round(2)} frac>=6 {float((rs>=6).mean()):.5f}; sigma_col frac>=4 {float((rsc>=4).mean()):.5f}",flush=True)
# per-candidate displaced exact centres (8 directions x 11 and 22 arcmin): histogram-map values at displaced cells
Cand=pd.read_csv("work/muse_kepgc/results/candidates_exact.csv")
rows=[]
for _,r in Cand.iterrows():
    ix=int(round((r.x-X0)/CELL-0.5)); iy=int(round((r.y-Y0)/CELL-0.5))
    for dname,dx,dy in [("11E",22,0),("11W",-22,0),("11N",0,22),("11S",0,-22),("22E",44,0),("22W",-44,0),("22N",0,44),("22S",0,-44)]:
        j,i=iy+dy,ix+dx
        if 0<=j<NY and 0<=i<NX:
            rows.append(dict(cand_id=r.cand_id,dir=dname,sigma=float(sig[j,i]),excess=float(exc[j,i]),sigma_col=float(sig_c[j,i]),
                             covfrac_in=float(covin[j,i]),covfrac_ann=float(covann[j,i])))
Disp=pd.DataFrame(rows); Disp.to_csv("work/muse_kepgc/results/displaced_centres.csv",index=False)
okd=(Disp.sigma>=6)&(Disp.excess>=30)&(Disp.sigma_col>=4)&(Disp.covfrac_in>=0.8)
print(f"per-candidate displaced centres: n={len(Disp)} pass-all={int(okd.sum())} max sigma={Disp.sigma.max():.2f} sigma percentiles {np.nanpercentile(Disp.sigma,[50,90,99]).round(2)}",flush=True)
# (c) colour scramble at candidate centres: resample each member's gi from its 1-deg block pool
tree=cKDTree(np.c_[S.x.values,S.y.values])
bx=np.floor(S.x.values/3600.0).astype(int); by=np.floor(S.y.values/3600.0).astype(int)
blocks={}
for k in range(len(S)):
    key=(bx[k],by[k]); blocks.setdefault(key,[]).append(S.inbox.values[k])
for k in blocks: blocks[k]=np.array(blocks[k],bool)
rng2=np.random.default_rng(20261213); srows=[]
for _,r in Cand.iterrows():
    idx=np.array(tree.query_ball_point([r.x,r.y],180.0),int)
    keys=[(bx[i],by[i]) for i in idx]; pool=[blocks[k] for k in keys]
    scr_exc=[]
    for it in range(50):
        drawn=np.array([pool[m][rng2.integers(0,len(pool[m]))] for m in range(len(idx))])
        nin_c=int(drawn.sum()); exc_c=nin_c-r.nann_col*r.scale; scr_exc.append(exc_c)
    scr_exc=np.array(scr_exc)
    srows.append(dict(cand_id=r.cand_id,real_excess_col=float(r.excess_col),scramble_mean=float(scr_exc.mean()),scramble_sd=float(scr_exc.std(ddof=1)),scramble_max=float(scr_exc.max()),n_members=len(idx)))
    print(srows[-1],flush=True)
pd.DataFrame(srows).to_csv("work/muse_kepgc/results/colour_scramble.csv",index=False)
out=dict(primary_pass_cells=int(P.sum()),lattice={k:list(v) for k,v in res.items()},
         random_frac_sigma_ge6=float((rs>=6).mean()),random_frac_sigmcol_ge4=float((rsc>=4).mean()),
         displaced_pass=int(okd.sum()),displaced_n=len(Disp),displaced_max_sigma=float(Disp.sigma.max()))
json.dump(out,open("work/muse_kepgc/results/controls_summary.json","w"),indent=1)
print(json.dumps(out,indent=1)); print("done")
