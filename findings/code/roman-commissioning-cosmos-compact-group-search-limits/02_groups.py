import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd, json
from scipy.spatial import cKDTree
from collections import defaultdict

P=pd.read_parquet("work/muse_cosmcompact/parent_joined.parquet")
P=P[np.isfinite(P.C1.values)&np.isfinite(P.ext_frac_1as.values)&(P.ext_frac_1as.values>=0.5)&(P.f158_nn_theta.values<=1.0)].reset_index(drop=True)
print("extended parent finite",len(P),flush=True)
dec0=float(np.median(P.dec.values)); cosd=np.cos(np.radians(dec0)); ra0=float(np.median(P.ra.values))
Xall=(P.ra.values-ra0)*cosd*3600; Yall=(P.dec.values-dec0)*3600
def exact_theta(gi,gj,ra,dec):
    return 3600*np.hypot((ra[gi]-ra[gj])*np.cos(np.radians(dec[gj])),dec[gi]-dec[gj])
class Union:
    def __init__(self,n): self.p=list(range(n))
    def find(self,x):
        p=self.p
        while p[x]!=x: p[x]=p[p[x]]; x=p[x]
        return x
    def union(self,a,b):
        ra_,rb_=self.find(a),self.find(b)
        if ra_!=rb_: self.p[ra_]=rb_
def comps_from_edges(n,ea,eb):
    u=Union(n)
    for a,b in zip(ea,eb): u.union(int(a),int(b))
    comp=defaultdict(list)
    for i in range(n): comp[u.find(i)].append(i)
    return [v for v in comp.values() if len(v)>=2]

def make_counter(idx_global, mode="colour"):
    # returns count function closing over tier arrays
    ra=P.ra.values[idx_global]; dec=P.dec.values[idx_global]; mag=P.m158.values[idx_global]
    c1=P.C1.values[idx_global]; XY=np.c_[Xall[idx_global],Yall[idx_global]]
    ra_range=float(ra.max()-ra.min()); dec_range=float(dec.max()-dec.min()); dec_med=float(np.median(dec))
    A_fp=ra_range*np.cos(np.radians(dec_med))*dec_range*(3600**2); sigma_field=len(ra)/A_fp
    tree=cKDTree(XY); pp=np.array(sorted(tree.query_pairs(45.0))) if len(XY) else np.zeros((0,2),int)
    th=exact_theta(idx_global[pp[:,0]],idx_global[pp[:,1]],P.ra.values,P.dec.values) if len(pp) else np.zeros(0)
    keep=th<40; pairs=pp[keep]; thetas=th[keep]
    print(f"tier N={len(ra)} A_fp={A_fp:.4g} sigma_field={sigma_field:.4g} pairs<40={len(pairs)}",flush=True)
    def stats(mem, XYa, maga, c1a, idxa, tree_all):
        mem=np.array(mem); xy=XYa[mem]; cen=xy.mean(axis=0)
        raa=P.ra.values[idxa]; deca=P.dec.values[idxa]
        dra=(raa[mem][:,None]-raa[mem][None,:])*np.cos(np.radians(deca[mem][None,:])); ddec=deca[mem][:,None]-deca[mem][None,:]
        d=3600*np.hypot(dra,ddec); iu=np.triu_indices(len(mem),1); paird=d[iu]
        Dmax=float(paird.max()); Dmin=float(paird.min()); RG=float(np.sqrt(((xy-cen)**2).sum(axis=1)).max())
        mm=maga[mem]; cc=c1a[mem]
        mtot=-2.5*np.log10(np.sum(10**(-0.4*mm))); muG=float(mtot+2.5*np.log10(max(np.pi*RG*RG,1e-9))) if RG>0 else np.nan
        sigma=(len(mem)/(np.pi*RG*RG)) if RG>0 else np.inf
        bright=float(mm.min()); neigh=tree_all.query_ball_point(cen,3*RG) if RG>0 else []
        memset=set(mem.tolist()); iso=True
        for j in neigh:
            if j in memset: continue
            if maga[j] <= bright+3.0: iso=False; break
        gr=P.iloc[idxa[mem]]
        return dict(n=len(mem), member_ra=";".join(f"{v:.6f}" for v in raa[mem]), member_dec=";".join(f"{v:.6f}" for v in deca[mem]),
            member_mag=";".join(f"{v:.3f}" for v in mm), member_C1=";".join(f"{v:.3f}" for v in cc),
            member_cell=";".join(str(v) for v in gr.f158_nn_cell.values),
            member_x=";".join(f"{v:.2f}" for v in gr.f158_x.values), member_y=";".join(f"{v:.2f}" for v in gr.f158_y.values),
            member_n158=";".join(str(int(v)) for v in gr.n158.values),
            Dmax=Dmax,Dmin=Dmin,RG=RG,ra_cen=float(np.mean(raa[mem])),dec_cen=float(np.mean(deca[mem])),
            mag_min=bright,mag_max=float(mm.max()),mag_range=float(mm.max()-mm.min()),m_tot=float(mtot),mu_G=muG,
            sigma_ratio=float(sigma/sigma_field),C1mean=float(cc.mean()),C1range=float(cc.max()-cc.min()),isolated=bool(iso))
    def count(pairs_a, thetas_a, XYa, maga, c1a, idxa, want_rows=False):
        tree_all=cKDTree(XYa)
        if mode=="colour":
            em=(thetas_a>=1.5)&(thetas_a<=20)&(np.abs(c1a[pairs_a[:,0]]-c1a[pairs_a[:,1]])<=0.50)
        else:
            em=(thetas_a>=1.5)&(thetas_a<=20)
        comps=comps_from_edges(len(XYa),pairs_a[em,0],pairs_a[em,1])
        rows=[]; nprim=0; niso=0
        for mem in comps:
            if len(mem)<4: continue
            st=stats(mem,XYa,maga,c1a,idxa,tree_all)
            isprim=bool(st["n"]<=9 and st["Dmax"]<=40 and st["Dmin"]>=1.5 and st["mag_range"]<=3.0 and st["sigma_ratio"]>=20 and (mode=="angular" or st["C1range"]<=0.50))
            # note: colour mode edge gate already restricts connected pairs, but a component can chain colours >0.5; frozen diagnostic reports colour-range>0.5 cut.
            st["primary"]=isprim
            if isprim: nprim+=1; niso+=int(st["isolated"])
            if want_rows: rows.append(st)
        return nprim, rows, niso
    return dict(ra=ra,dec=dec,mag=mag,c1=c1,XY=XY,pairs=pairs,thetas=thetas,sigma_field=sigma_field,A_fp=A_fp,count=count,idx_global=idx_global,mode=mode)

def grid_index(st):
    nb=0 if st["n"]==4 else (1 if st["n"]==5 else 2)
    db=0 if st["Dmax"]<20 else 1
    ib=1 if st["isolated"] else 0
    zb=0 if st["C1mean"]<0.8 else (1 if st["C1mean"]<1.4 else 2)
    return ((nb*2+db)*2+ib)*3+zb

results={}
tierdata={}
for tier,mlim in [("E21",21.0),("E22",22.0)]:
    idx=np.where(P.m158.values<=mlim)[0]
    T=make_counter(idx,mode="colour")
    nprim,rows,niso= T["count"](T["pairs"],T["thetas"],T["XY"],T["mag"],T["c1"],idx,want_rows=True)
    df=pd.DataFrame(rows)
    cf={}
    if len(df):
        cf=dict(comps_ge4=int(len(df)),N_ge10=int((df.n>=10).sum()),Dmax_gt40=int((df.Dmax>40).sum()),Dmin_lt15=int((df.Dmin<1.5).sum()),
                mag_gt3=int((df.mag_range>3).sum()),sigma_lt20=int((df.sigma_ratio<20).sum()),colour_gt05=int((df.C1range>0.5).sum()),
                primary=int(df.primary.sum()),primary_iso=int((df.primary&df.isolated).sum()))
        df.to_csv(f"work/muse_cosmcompact/components_ge4_{tier}.csv",index=False)
        prim=df[df.primary].copy().sort_values(["Dmax","C1range","ra_cen"],kind="mergesort").reset_index(drop=True)
        prim.to_csv(f"work/muse_cosmcompact/groups_{tier}.csv",index=False)
        prim.to_parquet(f"work/muse_cosmcompact/groups_{tier}.parquet",index=False)
        gc=np.zeros(36,int)
        for st in prim.to_dict("records"): gc[grid_index(st)]+=1
    else:
        cf=dict(comps_ge4=0,N_ge10=0,Dmax_gt40=0,Dmin_lt15=0,mag_gt3=0,sigma_lt20=0,colour_gt05=0,primary=0,primary_iso=0)
        pd.DataFrame().to_csv(f"work/muse_cosmcompact/groups_{tier}.csv",index=False); gc=np.zeros(36,int)
    grows=[]
    for nb in range(3):
        for db in range(2):
            for ib in range(2):
                for zb in range(3):
                    cell=((nb*2+db)*2+ib)*3+zb
                    grows.append(dict(tier=tier,Nbin=["4","5","6-9"][nb],Dmaxbin=["<20","20-40"][db],isolated=bool(ib),C1bin=["<0.8","0.8-1.4",">=1.4"][zb],count=int(gc[cell])))
    pd.DataFrame(grows).to_csv(f"work/muse_cosmcompact/grid_real_{tier}.csv",index=False)
    results[tier]=dict(Ntier=int(len(idx)),A_fp_as2=float(T["A_fp"]),sigma_field=float(T["sigma_field"]),spatial_pairs_lt40=int(len(T["pairs"])),**cf)
    tierdata[tier]=dict(T=T,idx=idx,grid_real=gc)
    print(tier,results[tier],flush=True)

# C1r randomised-colour x200 (both tiers; grid for E21)
for tier in ["E21","E22"]:
    d=tierdata[tier]; T=d["T"]; rng=np.random.RandomState(20261212); arr=[]; isoarr=[]; gridmat=np.zeros((200,36),int)
    for k in range(200):
        cp=rng.permutation(T["c1"])
        nprim,rows,niso=T["count"](T["pairs"],T["thetas"],T["XY"],T["mag"],cp,d["idx"],want_rows=(tier=="E21"))
        arr.append(nprim); isoarr.append(niso)
        if tier=="E21":
            for st in rows:
                if st["primary"]: gridmat[k,grid_index(st)]+=1
        if (k+1)%50==0: print(tier,"C1r",k+1,flush=True)
    arr=np.array(arr)
    results[tier].update(C1r_mean=float(arr.mean()),C1r_sd=float(arr.std(ddof=1)),C1r_max=int(arr.max()),C1r_p95=float(np.percentile(arr,95)),
                         C1r_iso_mean=float(np.mean(isoarr)),C1r_iso_sd=float(np.std(np.array(isoarr),ddof=1)) if len(isoarr)>1 else 0.0)
    if tier=="E21": np.savez("work/muse_cosmcompact/C1r_E21.npz",primary=arr,isolated=np.array(isoarr),grid=gridmat)
    print(tier,"C1r",arr.mean(),arr.std(ddof=1),arr.max(),flush=True)

# C2 displaced x20
for tier in ["E21","E22"]:
    d=tierdata[tier]; T=d["T"]; XY=T["XY"]; rng=np.random.RandomState(20261214); prims=[]; isos=[]
    for k in range(20):
        ang=rng.uniform(0,2*np.pi,len(XY)); XY2=XY+300*np.c_[np.cos(ang),np.sin(ang)]
        tree=cKDTree(XY2); pp=np.array(sorted(tree.query_pairs(40.0))) if len(XY) else np.zeros((0,2),int)
        tt=np.sqrt(((XY2[pp[:,0]]-XY2[pp[:,1]])**2).sum(axis=1)) if len(pp) else np.zeros(0)
        nprim,_,niso=T["count"](pp,tt,XY2,T["mag"],T["c1"],d["idx"],want_rows=False)
        prims.append(nprim); isos.append(niso)
    prims=np.array(prims)
    results[tier].update(C2_mean=float(prims.mean()),C2_sd=float(prims.std(ddof=1)),C2_max=int(prims.max()),C2_values=prims.tolist(),C2_iso_mean=float(np.mean(isos)))
    print(tier,"C2",prims.tolist(),flush=True)

# C3 colour scatter sigma 0.10 x200 (E21 headline; E22 counts too)
for tier in ["E21","E22"]:
    d=tierdata[tier]; T=d["T"]; rng=np.random.RandomState(20261213); arr=[]; isoarr=[]
    lo,hi=float(T["c1"].min()),float(T["c1"].max())
    for k in range(200):
        cp=np.clip(T["c1"]+rng.normal(0,0.10,len(T["c1"])),lo,hi)
        nprim,_,niso=T["count"](T["pairs"],T["thetas"],T["XY"],T["mag"],cp,d["idx"],want_rows=False)
        arr.append(nprim); isoarr.append(niso)
        if (k+1)%50==0: print(tier,"C3",k+1,flush=True)
    arr=np.array(arr)
    results[tier].update(C3_mean=float(arr.mean()),C3_sd=float(arr.std(ddof=1)),C3_iso_mean=float(np.mean(isoarr)))
    print(tier,"C3",arr.mean(),arr.std(ddof=1),flush=True)

# Diagnostic angular-only extended E21 + mag shuffle x200
idx=tierdata["E21"]["idx"]; TA=make_counter(idx,mode="angular")
nprim,rows,niso=TA["count"](TA["pairs"],TA["thetas"],TA["XY"],TA["mag"],TA["c1"],idx,want_rows=True)
df=pd.DataFrame(rows)
if len(df):
    prim=df[df.primary].copy().sort_values(["Dmax","ra_cen"]).reset_index(drop=True)
    prim.to_csv("work/muse_cosmcompact/angular_groups_E21.csv",index=False)
    dcf=dict(comps_ge4=int(len(df)),primary=int(df.primary.sum()),primary_iso=int((df.primary&df.isolated).sum()))
else:
    dcf=dict(comps_ge4=0,primary=0,primary_iso=0)
rng=np.random.RandomState(20261212); arr=[]
for k in range(200):
    mp=rng.permutation(TA["mag"])
    n2,_,_=TA["count"](TA["pairs"],TA["thetas"],TA["XY"],mp,TA["c1"],idx,want_rows=False)
    arr.append(n2)
arr=np.array(arr)
results["DIAG_angular_E21"]=dict(Ntier=int(len(idx)),**dcf,magshuffle_mean=float(arr.mean()),magshuffle_sd=float(arr.std(ddof=1)),magshuffle_max=int(arr.max()))
print("DIAG",results["DIAG_angular_E21"],flush=True)

json.dump(results,open("work/muse_cosmcompact/group_summary.json","w"),indent=1)
print(json.dumps(results,indent=1))
