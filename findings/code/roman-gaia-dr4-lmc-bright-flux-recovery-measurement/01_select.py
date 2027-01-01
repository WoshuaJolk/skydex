import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[k]="1"
import numpy as np, pandas as pd, re, json, time, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lmccommon import read_remote_parquet_columns
from scipy.spatial import cKDTree
ROOT="the project root"; W=ROOT+"/work/muse_gaiadr4lmcbright/"; os.makedirs(W+"gaia",exist_ok=True)
rng=np.random.default_rng(20261213)
DEC0=-69.48
def proj(ra,dec):
    return np.c_[(np.asarray(ra)-80.2826)*np.cos(np.radians(DEC0))*3600.0,(np.asarray(dec)-DEC0)*3600.0]
g=pd.read_csv(ROOT+"/work/muse_romanredorphan/gaia/gaia_DR4_LMC.csv",
    usecols=["source_id","ra","dec","pmra","pmdec","phot_g_mean_mag","phot_bp_mean_mag","phot_rp_mean_mag","ref_epoch","parallax"])
g=g[np.isfinite(g.phot_g_mean_mag)&np.isfinite(g.phot_bp_mean_mag)&np.isfinite(g.phot_rp_mean_mag)&np.isfinite(g.ra)&np.isfinite(g.dec)]
g=g[(g.ra>79.2)&(g.ra<81.3)&(g.dec>-70.3)&(g.dec<-68.8)].copy()
g["bp_rp"]=g.phot_bp_mean_mag-g.phot_rp_mean_mag
pool=g[g.phot_g_mean_mag<20.5].copy()
bright_pool=g[g.phot_g_mean_mag<13.0].copy()
pool.to_csv(W+"gaia/gaia_DR4_LMC_Glt20p5_bbox.csv",index=False)
bright_pool.to_csv(W+"gaia/gaia_DR4_LMC_bright_Glt13.csv",index=False)
print(f"gaia bbox G<20.5 pool={len(pool)} bright G<13={len(bright_pool)}",flush=True)
def propagate(df,mjd):
    ref=np.where(np.isfinite(df.ref_epoch.values),df.ref_epoch.values,2017.5)
    ref_mjd=57754.0+(ref-2017.0)*365.25
    dt=(mjd-ref_mjd)/365.25
    pmra=np.where(np.isfinite(df.pmra.values),df.pmra.values,0.0); pmdec=np.where(np.isfinite(df.pmdec.values),df.pmdec.values,0.0)
    ra=df.ra.values+pmra*dt/(3.6e6*np.cos(np.radians(df.dec.values)))
    dec=df.dec.values+pmdec*dt/3.6e6
    return ra,dec
exps=[]
e18=pd.read_csv(ROOT+"/data/index/exposures_1018.csv",dtype={"exp":str})
for pref,lab in [("r0101801003","A"),("r0101802001","B")]:
    r=e18[e18.exp.str.startswith(pref)].sort_values("mjd_mid").iloc[0]
    exps.append(dict(prog="1018",exp=str(r.exp),filt="f146",epoch=lab,mjd=float(r.mjd_mid),start=str(r.start)))
keys1006={}
for line in open(ROOT+"/data/index/keys.tsv"):
    if "public/1006/L4/" in line and "_cat.parquet" in line:
        m=re.search(r"r01006(\d{8})(\d{3})(\d{3})_\d{4}_wfi(\d\d)_(f\d+)_cat",line)
        if m and m.group(1)=="01001001" and m.group(3)=="047":
            k,_,sz=line.rstrip("\n").split("\t"); keys1006[(int(m.group(4)),m.group(5))]=(k,int(sz))
print("1006 L4 keys found",len(keys1006),"expected 144",flush=True)
filt_exp={}
for (det,filt),(k,sz) in sorted(keys1006.items()):
    if det==1:
        mm=re.search(r"roman/public/1006/L4/([^_]+_\d{4})_wfi01_",k)
        filt_exp[filt]=mm.group(1) if mm else "?"
for filt in ["f062","f087","f106","f129","f146","f158","f184","f213"]:
    exps.append(dict(prog="1006",exp=filt_exp.get(filt,"?"),filt=filt,epoch="-",mjd=np.nan,start=""))
pd.DataFrame(exps).to_csv(W+"exposures_plan.csv",index=False)
print(pd.DataFrame(exps).to_string(),flush=True)
COLS=["ra","dec","x_psf","y_psf","psf_flux","psf_flux_err","kron_flux","aper02_flux","aper04_flux","image_flags","psf_flags","sharpness","is_extended"]
def iso_to_mjd(s):
    try:
        dt=datetime.datetime.fromisoformat(str(s).replace("Z",""))
        return dt.timestamp()/86400.0+40587.0
    except Exception: return np.nan
# 1018 L4 sizes lookup once
size1018={}
for line in open(ROOT+"/data/index/keys.tsv"):
    if "public/1018/L4/" in line and "_cat.parquet" in line:
        p=line.rstrip("\n").split("\t"); size1018[p[0]]=int(p[2])
targets=[]; calib=[]; expo_rows=[]
for ei,ex in enumerate(exps):
    prog,exp,filt,epoch=ex["prog"],ex["exp"],ex["filt"],ex["epoch"]
    mjd=ex["mjd"]
    cats=[]
    for det in range(1,19):
        if prog=="1018":
            key=f"roman/public/1018/L4/{exp}_wfi{det:02d}_f146_cat.parquet"
            sz=size1018.get(key)
            l2key=f"roman/public/1018/L2/{exp}_wfi{det:02d}_f146_cal.asdf"
            if sz is None: print("no size",key,flush=True); continue
        else:
            if (det,filt) not in keys1006: print("missing 1006 key",det,filt,flush=True); continue
            key,sz=keys1006[(det,filt)]
            l2key=key.replace("/L4/","/L2/").replace("_cat.parquet","_cal.asdf")
        try:
            c,meta,nb=read_remote_parquet_columns(key,sz,COLS)
        except Exception as e:
            print("CATFAIL",prog,exp,filt,det,repr(e)[:140],flush=True); continue
        if det==1 and prog=="1006" and not np.isfinite(mjd):
            st=meta.get("roman.meta.exposure.start_time","")
            mjd=iso_to_mjd(st); ex["mjd"]=mjd; ex["start"]=st
            print("1006",filt,"exp",exp,"start",st,"mjd",mjd,flush=True)
        df=pd.DataFrame({k:c[k] for k in COLS}); df["det"]=det; df["l2key"]=l2key; df["catkey"]=key
        cats.append(df)
    if not cats: continue
    expo_rows.append({**ex,"ndet":len(cats)})
    CAT=pd.concat(cats,ignore_index=True)
    ok=np.isfinite(CAT.ra.values)&np.isfinite(CAT.dec.values)&np.isfinite(CAT.x_psf.values)&np.isfinite(CAT.y_psf.values)
    CAT=CAT[ok].reset_index(drop=True)
    tree=cKDTree(proj(CAT.ra.values,CAT.dec.values))
    for kind,poolx in [("bright",bright_pool),("control",pool[pool.phot_g_mean_mag>=13.0])]:
        ra_p,dec_p=propagate(poolx,float(mjd))
        d,j=tree.query(proj(ra_p,dec_p),k=2,distance_upper_bound=1.5)
        for i in range(len(poolx)):
            if not np.isfinite(d[i,0]): continue
            multi=bool(np.isfinite(d[i,1]) and d[i,1]<1.5)
            r=CAT.iloc[int(j[i,0])]
            sat=bool(int(r.image_flags)&2) if np.isfinite(r.image_flags) else False
            row=dict(prog=prog,exp=exp,filt=filt,epoch=epoch,det=int(r.det),mjd=float(mjd),
                source_id=int(poolx.source_id.values[i]),G=float(poolx.phot_g_mean_mag.values[i]),
                bp_rp=float(poolx.bp_rp.values[i]),bp=float(poolx.phot_bp_mean_mag.values[i]),rp=float(poolx.phot_rp_mean_mag.values[i]),
                gaia_ra=float(poolx.ra.values[i]),gaia_dec=float(poolx.dec.values[i]),parallax=float(poolx.parallax.values[i]),
                sep_arcsec=float(d[i,0]),sep2_arcsec=float(d[i,1]) if np.isfinite(d[i,1]) else np.nan,multi_match=multi,
                x=float(r.x_psf),y=float(r.y_psf),ra=float(r.ra),dec=float(r.dec),
                psf_flux=float(r.psf_flux),psf_err=float(r.psf_flux_err),kron_flux=float(r.kron_flux),
                aper02=float(r.aper02_flux),aper04=float(r.aper04_flux),image_flags=int(r.image_flags),psf_flags=int(r.psf_flags),
                sharpness=float(r.sharpness),is_extended=bool(r.is_extended),sat_flag=sat,kind=kind,l2key=r.l2key,catkey=r.catkey)
            if kind=="bright":
                if 270<=row["x"]<=3818 and 270<=row["y"]<=3818: targets.append(row)
            else:
                if (not sat) and row["psf_flux"]>0 and np.isfinite(row["psf_err"]) and row["psf_err"]>0 and row["psf_flux"]/row["psf_err"]>20 and (not row["is_extended"]) and 270<=row["x"]<=3818 and 270<=row["y"]<=3818 and (not multi):
                    calib.append(row)
    print(f"[{ei+1}/{len(exps)}] {prog} {exp} {filt} {epoch} catrows={len(CAT)} bright_targ={len(targets)} calib={len(calib)} mjd={mjd}",flush=True)
exps2=pd.DataFrame(expo_rows); exps2.to_csv(W+"exposures_selected.csv",index=False)
CAL=pd.DataFrame(calib)
if len(CAL): CAL.to_parquet(W+"calibration_pool.parquet",index=False)
T=pd.DataFrame(targets)
ctrl_rows=[]
if len(CAL):
    CAL2=CAL.copy(); CAL2["shuf"]=rng.random(len(CAL2))
    CAL2["ab_psf"]=31.4-2.5*np.log10(np.where(CAL2.psf_flux.values>0,CAL2.psf_flux.values,np.nan))
    for key,gp in CAL2.groupby(["prog","exp","filt","epoch","det"]):
        s=gp[gp.ab_psf<19.0]
        if len(s)<3: s=gp[gp.ab_psf<19.5]
        if len(s)<3: s=gp[gp.ab_psf<20.0]
        if len(s)<3: s=gp
        s=s.sort_values("shuf").head(3)
        for r in s.itertuples(): ctrl_rows.append(r._asdict())
    Cdf=pd.DataFrame(ctrl_rows)
    if len(Cdf):
        cols=[c for c in T.columns if c in Cdf.columns]
        T=pd.concat([T,Cdf[cols]],ignore_index=True)
if len(T):
    T=T.sort_values(["prog","exp","filt","epoch","det","kind","G","source_id"]).reset_index(drop=True)
    T.insert(0,"target_id",np.arange(len(T)))
T.to_csv(W+"targets.csv",index=False)
lines=[f"exposures: {len(exps2)}",exps2.to_string() if len(exps2) else "",
 f"bright pool G<13 bbox: {len(bright_pool)}  control pool 13<=G<20.5 bbox: {len(pool[pool.phot_g_mean_mag>=13])}",
 f"targets stamp (bright+controls): {len(T)}"]
if len(T):
    lines.append(T.groupby(["prog","filt","epoch","kind"]).size().to_string())
    lines.append(f"bright unique sources: {T[T.kind=='bright'].source_id.nunique()} multi_match bright rows: {int(T[T.kind=='bright'].multi_match.sum())}")
    lines.append(f"control stamp rows: {int((T.kind=='control').sum())} calibration pool rows: {len(CAL)}")
open(W+"select_summary.txt","w").write("\n".join(lines)+"\n")
print("\n".join(lines),flush=True)
print("DONE01")
