import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import json, sys, time
sys.path.insert(0,"code/muse_1061brightflux")
import numpy as np, pandas as pd
from growthlib import robust_sigma
from scipy.spatial import cKDTree
W="work/muse_1061brightflux"; RES=f"{W}/results"; t0=time.time()
g=pd.read_csv(f"{RES}/gaia_matched.csv",dtype={"source_id":str})
C=pd.read_parquet(f"{RES}/catalogue_compact.parquet")
E=pd.read_csv(f"{RES}/exposures_with_pointings.csv")
poly_raw=json.load(open(f"{RES}/poly_f213.json"))
poly={}
for k,v in poly_raw.items():
    pt,det=k.split("_"); poly[(int(pt),int(det))]=v
def poly_xy(pt,det,ra,dec):
    p=poly.get((pt,det))
    if p is None: return np.nan,np.nan
    u=(ra-p["ra0"])*np.cos(np.radians(p["dec0"])); v=dec-p["dec0"]
    A=np.array([1,u,v,u*u,u*v,v*v])
    return float(A@np.array(p["cx"])),float(A@np.array(p["cy"]))
def unit(ra,dec):
    ra=np.radians(np.asarray(ra,float)); dec=np.radians(np.asarray(dec,float))
    return np.c_[np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)]
# per-filter catalogue match (downloaded cats only) for colour law
Cf=C[np.isfinite(C.ra_psf.values)&np.isfinite(C.dec_psf.values)].reset_index(drop=True)
catf={}
for filt in ("F062","F106","F146","F158","F213"):
    sub=Cf[Cf.filt==filt].reset_index(drop=True)
    if len(sub)==0: continue
    tree=cKDTree(unit(sub.ra_psf.values,sub.dec_psf.values))
    dang,ii=tree.query(unit(g.ra_p.values,g.dec_p.values),k=1)
    sep=np.degrees(2*np.arcsin(np.minimum(dang/2,1)))*3600
    catf[filt]=dict(sep=sep,idx=ii,sub=sub)
    print(filt,"cat rows",len(sub),"Gaia matched<=1.5as",int((sep<=1.5).sum()),flush=True)
# control flag per filter (frozen sec.1 + psf_flux>0 finite err)
def is_control_base(r):
    if not (15.5<=r.phot_g_mean_mag<19.0): return False
    if not (0.0<=r.bp_rp<=2.5): return False
    if not bool(r.isolated): return False
    if np.isfinite(r.ruwe) and r.ruwe>=1.4: return False
    if str(r.phot_variable_flag)=="VARIABLE": return False
    return True
g["control_base"]=g.apply(is_control_base,axis=1)
fits={}
for filt,cf in catf.items():
    sub=cf["sub"]; ii=cf["idx"]; sep=cf["sep"]
    psf=sub.psf_flux.values[ii].astype(float); err=sub.psf_flux_err.values[ii].astype(float)
    iflag=sub.image_flags.values[ii].astype(float); wflag=sub.warning_flags.values[ii].astype(float)
    x=sub.x_psf.values[ii].astype(float); y=sub.y_psf.values[ii].astype(float)
    ok=(g.control_base.values)&(sep<=1.5)&(psf>0)&np.isfinite(psf)&np.isfinite(err)&(err>0)&(psf/err>10)&(((iflag.astype(np.int64))&2)>0)&(wflag==0)&(x>60)&(x<4028)&(y>60)&(y<4028)
    # mag_cat - G vs bp_rp quadratic, two 3sigma clip iterations (frozen)
    yv=(31.4-2.5*np.log10(psf[ok]))-g.phot_g_mean_mag.values[ok]
    c=g.bp_rp.values[ok]
    keep=np.ones(len(yv),bool); coef=None
    for it in range(3):
        A=np.c_[np.ones(keep.sum()),c[keep],c[keep]**2]
        coef,*_=np.linalg.lstsq(A,yv[keep],rcond=None)
        resid=yv-(coef[0]+coef[1]*c+coef[2]*c*c)
        sig=robust_sigma(resid[keep])
        if it<2: keep=np.abs(resid)<3*sig
    resid=yv-(coef[0]+coef[1]*c+coef[2]*c*c)
    fits[filt]=dict(a=float(coef[0]),b=float(coef[1]),c=float(coef[2]),n_pre=int(ok.sum()),n_kept=int(keep.sum()),
                    rms_kept=float(np.sqrt(np.mean(resid[keep]**2))),robust_sigma=float(robust_sigma(resid[keep])),
                    colour_min=float(np.min(c[keep])),colour_max=float(np.max(c[keep])))
    print(filt,fits[filt],flush=True)
    # store per-star cat match for this filter in g for later use
    g[f"catsep_{filt}"]=sep; g[f"catflux_{filt}"]=psf
json.dump(fits,open(f"{RES}/colour_law_fits.json","w"),indent=1)
# predicted mag/flux per star per filter
for filt,f in fits.items():
    c0=g.bp_rp.values
    magp=g.phot_g_mean_mag.values+f["a"]+f["b"]*c0+f["c"]*c0**2
    g[f"magpred_{filt}"]=magp
    g[f"fluxpred_{filt}"]=10**((31.4-magp)/2.5)
    g[f"colextrap_{filt}"]=~((c0>=f["colour_min"])&(c0<=f["colour_max"]))
g.to_csv(f"{RES}/gaia_with_pred.csv",index=False)
# representative exposure selection (frozen sec.3)
E["start_dt"]=pd.to_datetime(E.start)
def representative(ra,dec,filt,margin_req):
    cand=E[E.filt==filt].sort_values("start_dt")
    best=None
    for _,e in cand.iterrows():
        pt=int(e.pointing)
        for det in range(1,19):
            x,y=poly_xy(pt,det,ra,dec)
            if not (np.isfinite(x) and np.isfinite(y)): continue
            marg=min(x,y,4087-x,4087-y)
            if marg>=margin_req:
                return dict(exp=str(e.exp),det=det,x=float(x),y=float(y),margin=float(marg),pointing=pt,start=str(e.start),how="first_meets_margin")
            if not (0<=x<=4087 and 0<=y<=4087): continue
            if best is None or marg>best["margin"]:
                best=dict(exp=str(e.exp),det=det,x=float(x),y=float(y),margin=float(marg),pointing=pt,start=str(e.start),how="max_margin_fallback")
    if best is not None and best["margin"]<10: return None
    return best
def repeat158(ra,dec,first_exp):
    cand=E[E.filt=="F158"].sort_values("start_dt")
    seen=False
    for _,e in cand.iterrows():
        if str(e.exp)==first_exp: seen=True; continue
        if not seen: continue
        pt=int(e.pointing)
        for det in range(1,19):
            x,y=poly_xy(pt,det,ra,dec)
            if np.isfinite(x) and min(x,y,4087-x,4087-y)>=95:
                return dict(exp=str(e.exp),det=det,x=float(x),y=float(y),margin=float(min(x,y,4087-x,4087-y)),pointing=pt)
    return None
# samples to measure (counts recorded; M cap handled by amendment if needed - here select all, cap applied in step 07 if amendment exists)
sel=[]
B=g[(g.phot_g_mean_mag<13)&(g.in_footprint==True)]
M=g[(g.phot_g_mean_mag>=13)&(g.phot_g_mean_mag<14.5)&(g.in_footprint==True)]
print("B footprint",len(B),"M footprint",len(M),flush=True)
import os as _os
capM=None
if not _os.path.exists(f"{RES}/m_subsample.csv"):
    _rng=np.random.default_rng(1061)
    _ids=np.sort(M.source_id.astype(str).values); _rng.shuffle(_ids)
    pd.DataFrame({"source_id":_ids[:40]}).to_csv(f"{RES}/m_subsample.csv",index=False)
    print("wrote m_subsample 40 of",len(M),flush=True)
if _os.path.exists(f"{RES}/m_subsample.csv"):
    ms=pd.read_csv(f"{RES}/m_subsample.csv",dtype={"source_id":str})
    M=M[M.source_id.isin(ms.source_id)]
    print("M after subsample file",len(M),flush=True)
for samp,df,margin in (("B",B,95),("M",M,45)):
    for _,r in df.iterrows():
        for filt in ("F062","F106","F146","F158","F213"):
            if filt not in fits: continue
            rep=representative(float(r.ra_p),float(r.dec_p),filt,margin)
            if rep is None: continue
            row=dict(source_id=str(r.source_id),sample=samp,filt=filt,G=float(r.phot_g_mean_mag),bp_rp=float(r.bp_rp),
                     ra_p=float(r.ra_p),dec_p=float(r.dec_p),isolated=bool(r.isolated),nn1_sep=float(r.nn1_sep),
                     poly_exp=rep["exp"],poly_det=rep["det"],poly_x=rep["x"],poly_y=rep["y"],poly_margin=rep["margin"],
                     sel_how=rep["how"],magpred=float(r[f"magpred_{filt}"]),fluxpred=float(r[f"fluxpred_{filt}"]),
                     colextrap=bool(r[f"colextrap_{filt}"]))
            if samp=="B" and filt=="F158":
                rp=repeat158(float(r.ra_p),float(r.dec_p),rep["exp"])
                if rp: row.update(rep158_exp=rp["exp"],rep158_det=rp["det"],rep158_x=rp["x"],rep158_y=rp["y"],rep158_margin=rp["margin"])
            sel.append(row)
    print(samp,"selected so far",len(sel),"t",round(time.time()-t0,1),flush=True)
S=pd.DataFrame(sel); S.to_csv(f"{RES}/selection.csv",index=False)
# control L2 subsample: deterministic seed 1061, <=4 per det per filter, cap 160 - selection via any-filter poly? use cat-matched det from gaia_matched (any filter)
rng=np.random.default_rng(1061)
Cctrl=g[g.control_base.values].copy()
print("control_base total",len(Cctrl),flush=True)
# control representatives: use F213 cats det (cat_det in gaia_matched is nearest downloaded cat, mostly F213)
rows=[]
for filt in ("F062","F106","F146","F158","F213"):
    if filt not in catf: continue
    sub=catf[filt]["sub"]; ii=catf[filt]["idx"]; sep=catf[filt]["sep"]
    ok=(g.control_base.values)&(sep<=1.5)
    cand=g[ok].copy(); cand["det"]=sub.det.values[ii[ok]]; cand["x"]=sub.x_psf.values[ii[ok]]; cand["y"]=sub.y_psf.values[ii[ok]]
    cand=cand[(cand.x>60)&(cand.x<4028)&(cand.y>60)&(cand.y<4028)]
    for det,grp in cand.groupby("det"):
        ids=grp.index.values.copy(); rng.shuffle(ids)
        for j in ids[:4]:
            r=g.loc[j]
            rows.append(dict(source_id=str(r.source_id),sample="C",filt=filt,G=float(r.phot_g_mean_mag),bp_rp=float(r.bp_rp),
                             ra_p=float(r.ra_p),dec_p=float(r.dec_p),isolated=bool(r.isolated),nn1_sep=float(r.nn1_sep),
                             poly_exp=None,poly_det=int(det),poly_x=float(grp.loc[j,"x"] if "x" in grp else np.nan),poly_y=np.nan,
                             sel_how="cat_xy",magpred=float(r[f"magpred_{filt}"]),fluxpred=float(r[f"fluxpred_{filt}"]),
                             colextrap=bool(r[f"colextrap_{filt}"]),cat_x=float(sub.x_psf.values[ii[j]]),cat_y=float(sub.y_psf.values[ii[j]]),
                             cat_exp=str(sub.exp.values[ii[j]])))
    # fix poly_x from cat_x
    print("control filt",filt,"candidates",len(cand),flush=True)
CS=pd.DataFrame(rows)
if len(CS)>160:
    _rng2=np.random.default_rng(1061); _parts=[]
    for _f,_grp in CS.groupby("filt"):
        _idx=_grp.index.values.copy(); _rng2.shuffle(_idx); _parts.append(CS.loc[_idx[:32]])
    CS=pd.concat(_parts).reset_index(drop=True)
if len(CS):
    CS["poly_x"]=CS["cat_x"]; CS["poly_y"]=CS["cat_y"]; CS["poly_exp"]=CS["cat_exp"]
    CS["poly_margin"]=np.minimum.reduce([CS.poly_x.values,CS.poly_y.values,4087-CS.poly_x.values,4087-CS.poly_y.values])
CS.to_csv(f"{RES}/selection_controls.csv",index=False)
info=dict(colour_fits=fits,n_B=len(B),n_M=len(M),n_sel_BM=int(len(S)),sel_by_sample_filt=S.groupby(["sample","filt"]).size().to_dict() if len(S) else {},
          n_sel_C=int(len(CS)),elapsed_s=float(time.time()-t0))
# groupby dict keys to str
info["sel_by_sample_filt"]={str(k):int(v) for k,v in info["sel_by_sample_filt"].items()}
json.dump(info,open(f"{RES}/law_select_counts.json","w"),indent=1)
print(json.dumps(info,indent=1)[:2500],flush=True)
print("06 DONE",round(time.time()-t0,1),flush=True)
