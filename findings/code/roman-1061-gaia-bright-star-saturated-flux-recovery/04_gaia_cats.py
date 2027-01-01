import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import io, json, re, sys, time, warnings, datetime
warnings.filterwarnings("ignore")
sys.path.insert(0,"code")
import numpy as np, pandas as pd, requests
from s3util import get
from scipy.spatial import cKDTree
W="work/muse_1061brightflux"; RES=f"{W}/results"; TMP=f"{W}/tmpcat"
os.makedirs(RES,exist_ok=True); os.makedirs(TMP,exist_ok=True)
t0=time.time()
HDR={"User-Agent":"brightflux1061/1.0"}
def tap(q,timeout=300):
    last=None
    for base in ("https://gea.esac.esa.int/tap-server/tap","https://gaia.aip.de/tap"):
        try:
            r=requests.post(base+"/sync",data=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",MAXREC="1000000",QUERY=q),headers=HDR,timeout=timeout)
            if r.status_code!=200 or r.text.lstrip().startswith("<"): raise RuntimeError(r.text[:200])
            return pd.read_csv(io.StringIO(r.text),dtype={"source_id":str}),base
        except Exception as e:
            last=e; time.sleep(3)
    raise RuntimeError(repr(last)[:300])
log=[]
def L(s):
    line=f"{datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\t{s}"; log.append(line); print(line,flush=True)
# canary: Sirius cone via GET sync (POST returned empty once; GET worked)
CANARY="NOT CHECKED"
try:
    _r=requests.get("https://gea.esac.esa.int/tap-server/tap/sync",params=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",QUERY="SELECT TOP 5 source_id,ra,dec,phot_g_mean_mag FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',101.287,-16.717,0.1))"),headers=HDR,timeout=180)
    _r.raise_for_status(); can=pd.read_csv(io.StringIO(_r.text)); base="https://gea.esac.esa.int/tap-server/tap (GET)"
    CANARY=f"OK rows={len(can)} at {base} G={can.phot_g_mean_mag.tolist() if len(can) else []}"
    L("canary Sirius: "+CANARY)
except Exception as e:
    L(f"canary FAIL {e!r:.200}")
# Gaia cone G<20 r=1.3
cols="source_id,ra,dec,ref_epoch,pmra,pmdec,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,phot_variable_flag,ruwe"
q=f"SELECT {cols} FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',52.679173445502094,-52.53055612472424,1.3)) AND phot_g_mean_mag < 20"
if os.path.exists(f"{W}/cache/gaia_cone_Glt20.csv"):
    g=pd.read_csv(f"{W}/cache/gaia_cone_Glt20.csv",dtype={"source_id":str}); L(f"cone cache reused rows={len(g)} (query: {q})")
else:
    try:
        g,base=tap(q); L(f"cone G<20 rows={len(g)} at {base}")
    except Exception as e:
        L(f"cone FAIL {e!r:.200}"); json.dump({"canary":CANARY,"status":"FAIL"},open(f"{RES}/gaia_status.json","w"),indent=1); raise SystemExit(2)
    g.to_csv(f"{W}/cache/gaia_cone_Glt20.csv",index=False)
for c in ("ra","dec","ref_epoch","pmra","pmdec","phot_g_mean_mag","phot_bp_mean_mag","phot_rp_mean_mag","ruwe"):
    g[c]=pd.to_numeric(g[c],errors="coerce")
EPOCH=2026.82
dt=np.where(np.isfinite(g.ref_epoch.values)&np.isfinite(g.pmra.values),EPOCH-g.ref_epoch.values,0.0)
g["ra_p"]=g.ra.values+np.where(np.isfinite(g.pmra.values),g.pmra.values,0.0)*dt/3.6e6/np.maximum(np.cos(np.radians(g.dec.values)),0.2)
g["dec_p"]=g.dec.values+np.where(np.isfinite(g.pmdec.values),g.pmdec.values,0.0)*dt/3.6e6
g["bp_rp"]=g.phot_bp_mean_mag.values-g.phot_rp_mean_mag.values
# exposures / pointings
E=pd.read_csv(f"{RES}/exposures_wcs01.csv")
E["pkey"]=list(zip(E.target_ra.round(3),E.target_dec.round(3)))  # 10 groups: one pointing split by rounding (pair members), harmless
# canonical pointing index by sorted unique rounded targets
pts=sorted(E.pkey.unique()); pidx={p:i for i,p in enumerate(pts)}
E["pointing"]=E.pkey.map(pidx)
E.to_csv(f"{RES}/exposures_with_pointings.csv",index=False)
L(f"pointings={len(pts)} {pts}")
# fit exps: F213 first member per pointing; validation exps: pointings 0 and 4 (by index) other filters first member + F213 second member
def first_exp(filt,pt):
    s=E[(E.filt==filt)&(E.pointing==pt)].sort_values("start")
    return s.iloc[0].exp if len(s) else None
def nth_exp(filt,pt,n):
    s=E[(E.filt==filt)&(E.pointing==pt)].sort_values("start")
    return s.iloc[n].exp if len(s)>n else None
fit_exps={pt:first_exp("F213",pt) for pt in range(len(pts))}
val_exps={}
for pt in (0,4):
    for filt in ("F062","F106","F146","F158"):
        val_exps[f"{filt}_p{pt}"]=first_exp(filt,pt)
    val_exps[f"F213b_p{pt}"]=nth_exp("F213",pt,1)
L(f"fit_exps={fit_exps}"); L(f"val_exps={val_exps}")
# download cats
cols_cat=["ra_psf","dec_psf","x_psf","y_psf","psf_flux","psf_flux_err","aper08_flux","aper16_flux","sharpness","image_flags","warning_flags","psf_flags","is_extended","nn_distance"]
def dl_cat(exp,filt,det,tag):
    key=f"roman/public/1061/L4/{exp}_wfi{det:02d}_{filt.lower()}_cat.parquet"
    dest=os.path.join(TMP,os.path.basename(key))
    get(key,dest)
    T=pd.read_parquet(dest,columns=cols_cat); os.remove(dest)
    T["exp"]=exp; T["filt"]=filt; T["det"]=det; T["tag"]=tag
    return T
rows=[]; nfail=0
if os.path.exists(f"{RES}/catalogue_compact.parquet"):
    Call=pd.read_parquet(f"{RES}/catalogue_compact.parquet")
    Cfit=Call[Call.tag.str.startswith("fit_")].copy(); Cval=Call[Call.tag.str.startswith("val_")].copy()
    L(f"catalogue cache reused fit={len(Cfit)} val={len(Cval)}")
    # skip download block below by jumping: set flag
    _reuse=True
else:
    _reuse=False
if not _reuse:
    for pt,exp in fit_exps.items():
        for det in range(1,19):
            try: rows.append(dl_cat(exp,"F213",det,f"fit_p{pt}"))
            except Exception as e: nfail+=1; L(f"fit cat FAIL p{pt} det{det} {exp} {e!r:.120}")
        L(f"fit cats pointing {pt} done t={time.time()-t0:.1f}")
    Cfit=pd.concat(rows,ignore_index=True)
    exp2pt={v:k for k,v in fit_exps.items()}
    Cfit["pointing"]=Cfit.exp.map(exp2pt)
    rowsv=[]
    for lab,exp in val_exps.items():
        filt=lab.split("_")[0].replace("F213b","F213")
        pt=int(lab.split("_p")[1])
        for det in range(1,19):
            try:
                T=dl_cat(exp,filt,det,f"val_{lab}"); T["pointing"]=pt; rowsv.append(T)
            except Exception as e: nfail+=1; L(f"val cat FAIL {lab} det{det} {e!r:.120}")
        L(f"val cats {lab} done t={time.time()-t0:.1f}")
    Cval=pd.concat(rowsv,ignore_index=True)
    Call=pd.concat([Cfit,Cval],ignore_index=True)
    Call.to_parquet(f"{RES}/catalogue_compact.parquet",index=False)
    L(f"cat rows fit={len(Cfit)} val={len(Cval)} fails={nfail}")
# poly per pointing x det from Cfit
poly={}
for (pt,det),sub in Cfit.groupby(["pointing","det"]):
    ra0=float(np.nanmedian(sub.ra_psf.values)); dec0=float(np.nanmedian(sub.dec_psf.values))
    u=(sub.ra_psf.values-ra0)*np.cos(np.radians(dec0)); v=sub.dec_psf.values-dec0
    A=np.c_[np.ones(len(sub)),u,v,u*u,u*v,v*v]
    sel=np.isfinite(sub.x_psf.values)&np.isfinite(sub.y_psf.values)&np.isfinite(sub.ra_psf.values)&np.isfinite(sub.dec_psf.values)&np.isfinite(A).all(axis=1)
    cx,*_=np.linalg.lstsq(A[sel],sub.x_psf.values.astype(float)[sel],rcond=None)
    cy,*_=np.linalg.lstsq(A[sel],sub.y_psf.values.astype(float)[sel],rcond=None)
    poly[(int(pt),int(det))]=dict(ra0=ra0,dec0=dec0,cx=cx.tolist(),cy=cy.tolist(),
        med_abs_resid_px=float(np.median(np.abs(sub.x_psf.values[sel]-A[sel]@cx))))
json.dump({f"{k[0]}_{k[1]}":v for k,v in poly.items()},open(f"{RES}/poly_f213.json","w"),indent=1)
def poly_xy(pt,det,ra,dec):
    p=poly.get((pt,det))
    if p is None: return np.nan,np.nan
    u=(ra-p["ra0"])*np.cos(np.radians(p["dec0"])); v=dec-p["dec0"]
    A=np.array([1,u,v,u*u,u*v,v*v])
    return float(A@np.array(p["cx"])),float(A@np.array(p["cy"]))
# validation: predict cat rows in val exps
valres={}
for (filt,exp),sub in Cval.groupby(["filt","exp"]):
    errs=[]
    for (pt,det),s in sub.groupby(["pointing","det"]):
        xs=np.array([poly_xy(int(pt),int(det),r,d)[0] for r,d in zip(s.ra_psf.values,s.dec_psf.values)])
        ys=np.array([poly_xy(int(pt),int(det),r,d)[1] for r,d in zip(s.ra_psf.values,s.dec_psf.values)])
        e=np.hypot(xs-s.x_psf.values.astype(float),ys-s.y_psf.values.astype(float))
        errs.extend(e[np.isfinite(e)].tolist())
    errs=np.array(errs)
    valres[filt+"_"+exp]=dict(n=int(len(errs)),median_px=float(np.median(errs)),p90_px=float(np.percentile(errs,90)),frac_gt10=float((errs>10).mean()))
    L(f"poly val {filt} {exp} n={len(errs)} med={np.median(errs):.3f}px p90={np.percentile(errs,90):.3f}px")
# per-filter aggregated validation gate (frozen: median<3, p90<10)
valgate={}
for filt in ("F062","F106","F146","F158","F213"):
    ks=[k for k in valres if k.startswith(filt+"_")]
    meds=[valres[k]["median_px"] for k in ks]; p90s=[valres[k]["p90_px"] for k in ks]
    valgate[filt]=dict(median_px=max(meds) if meds else None,p90_px=max(p90s) if p90s else None,
                       PASS=bool(meds and max(meds)<3 and max(p90s)<10))
L(f"poly validation gate {valgate}")
# --- Gaia <-> catalogue matching (from all downloaded cats) ---
C=Call
def unit(ra,dec):
    ra=np.radians(np.asarray(ra,float)); dec=np.radians(np.asarray(dec,float))
    return np.c_[np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)]
# restrict cat to finite ra_psf
Cf=C[np.isfinite(C.ra_psf.values)&np.isfinite(C.dec_psf.values)].reset_index(drop=True)
ctree=cKDTree(unit(Cf.ra_psf.values,Cf.dec_psf.values))
dang,cidx=ctree.query(unit(g.ra_p.values,g.dec_p.values),k=1)
g["cat_sep_arcsec"]=np.degrees(2*np.arcsin(np.minimum(dang/2,1)))*3600
g["cat_idx"]=cidx
for col in ("det","x_psf","y_psf","psf_flux","psf_flux_err","aper08_flux","aper16_flux","sharpness","image_flags","warning_flags","pointing","exp","filt"):
    g[f"cat_{col}"]=Cf[col].values[cidx]
# displaced control +60" Dec
dang_d,_=ctree.query(unit(g.ra_p.values,g.dec_p.values+60/3600),k=1)
gsep_d=np.degrees(2*np.arcsin(np.minimum(dang_d/2,1)))*3600
disp_bright=int(((g.phot_g_mean_mag.values<13)&(gsep_d<=2.0)).sum()); disp_all=int((gsep_d<=2.0).sum())
# Gaia-Gaia isolation
gtree=cKDTree(unit(g.ra_p.values,g.dec_p.values))
dd,ii=gtree.query(unit(g.ra_p.values,g.dec_p.values),k=3)
g["nn1_sep"]=np.degrees(2*np.arcsin(np.minimum(dd[:,1]/2,1)))*3600
g["nn1_G"]=g.phot_g_mean_mag.values[ii[:,1]]
pairs=gtree.query_pairs(2*np.sin(np.radians(8/3600)/2))
viol=np.zeros(len(g),bool)
for a,b in pairs:
    if g.phot_g_mean_mag.values[b]<g.phot_g_mean_mag.values[a]+3.0: viol[a]=True
    if g.phot_g_mean_mag.values[a]<g.phot_g_mean_mag.values[b]+3.0: viol[b]=True
g["iso_viol_8as"]=viol
g["isolated"]=(g.nn1_sep.values>=2.5)&(~viol)
# poly footprint: any pointing/det puts inside [60,4028]
in_fp=np.zeros(len(g),bool)
for pt in range(len(pts)):
    for det in range(1,19):
        p=poly.get((pt,det))
        if p is None: continue
        u=(g.ra_p.values-p["ra0"])*np.cos(np.radians(p["dec0"])); v=g.dec_p.values-p["dec0"]
        A=np.c_[np.ones(len(g)),u,v,u*u,u*v,v*v]
        x=A@np.array(p["cx"]); y=A@np.array(p["cy"])
        in_fp |= (x>=60)&(x<=4028)&(y>=60)&(y<=4028)
g["in_footprint"]=in_fp | (g.cat_sep_arcsec.values<=2.0)
G=g.phot_g_mean_mag.values
g["sample"]=""
g.loc[G<13,"sample"]="B"
g.loc[(G>=13)&(G<14.5),"sample"]="M"
# provisional controls from any downloaded cat match (per-filter cat fluxes stored separately in step 05)
_if=pd.to_numeric(g.cat_image_flags,errors="coerce").values.astype(float)
satbit=np.where(np.isfinite(_if),((_if.astype(np.int64))&2)>0,True)
ctrl=((G>=15.5)&(G<19.0)&(g.bp_rp.values>=0)&(g.bp_rp.values<=2.5)&(g.cat_sep_arcsec.values<=1.5)&(~satbit)
      &(pd.to_numeric(g.cat_warning_flags,errors="coerce").values==0)
      & g.isolated.values & (g.cat_x_psf.values>60)&(g.cat_x_psf.values<4028)&(g.cat_y_psf.values>60)&(g.cat_y_psf.values<4028))
if "ruwe" in g: ctrl &= ~(np.isfinite(g.ruwe.values)&(g.ruwe.values>=1.4))
if "phot_variable_flag" in g: ctrl &= ~(g.phot_variable_flag.astype(str).values=="VARIABLE")
g.loc[ctrl&(g["sample"]==""),"sample"]="Cprov"
g.to_csv(f"{RES}/gaia_matched.csv",index=False)
open(f"{W}/cache/gaia_queries.log","w").write("\n".join(log)+"\n"+q+"\n")
info=dict(canary=CANARY,gaia_status="OK" if CANARY.startswith("OK") else "CANARY_FAILED",
          n_gaia_cone=int(len(g)),n_cat_rows=int(len(Call)),n_cat_fails=int(nfail),
          poly_validation=valgate,poly_validation_detail=valres,
          n_B_cone=int((G<13).sum()),n_B_footprint=int(((G<13)&g.in_footprint.values).sum()),
          n_B_matched2as=int(((G<13)&(g.cat_sep_arcsec.values<=2)).sum()),
          n_M_cone=int(((G>=13)&(G<14.5)).sum()),n_M_footprint=int(((G>=13)&(G<14.5))&g.in_footprint.values).sum() if False else int((((G>=13)&(G<14.5))&g.in_footprint.values).sum()),
          n_Cprov=int((g["sample"]=="Cprov").sum()),
          displaced60_bright=int(disp_bright),displaced60_all=int(disp_all),
          bright_no_colour=int(((G<13)&~np.isfinite(g.bp_rp.values)).sum()),
          elapsed_s=float(time.time()-t0))
json.dump(info,open(f"{RES}/gaia_counts.json","w"),indent=1)
print(json.dumps(info,indent=1)[:3000],flush=True)
print("04 DONE",round(time.time()-t0,1),flush=True)
