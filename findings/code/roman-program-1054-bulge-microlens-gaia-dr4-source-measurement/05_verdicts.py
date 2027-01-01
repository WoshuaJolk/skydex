import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, pandas as pd
from matchlib import propagate, seps, select_primary
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
W=os.path.join(ROOT,"work/muse_bulgemicrolensdr4")
# ---------- planted pipeline test (frozen) ----------
def binary_flag(row, nss_set):
    reasons=[]
    try:
        if pd.notna(row.get("ruwe")) and float(row["ruwe"])>1.4: reasons.append("ruwe>1.4")
    except Exception: pass
    try:
        if pd.notna(row.get("ipd_frac_multi_peak")) and float(row["ipd_frac_multi_peak"])>=20: reasons.append("ipd_multi>=20")
    except Exception: pass
    sid=str(row.get("source_id",""))
    if sid in nss_set: reasons.append("nss_orbit")
    return reasons
# synthetic: event at (268.0,-29.0) epoch 2026.75; planted source pmra=10,pmdec=-5, ref 2017.5 -> raw pos offset back
ra0,dec0=268.0,-29.0; dt=2026.75-2017.5
pra=ra0-10*dt/(3600000*np.cos(np.deg2rad(dec0))); pdec=dec0-(-5)*dt/3600000
syn=pd.DataFrame([
 dict(source_id=123456789012341,ra=pra,dec=pdec,ref_epoch=2017.5,pmra=10.0,pmdec=-5.0,ruwe=2.5,ipd_frac_multi_peak=0.0,phot_g_mean_mag=18.0),
 dict(source_id=123456789012342,ra=ra0+1.5/3600,dec=dec0,ref_epoch=2017.5,pmra=0.0,pmdec=0.0,ruwe=1.0,ipd_frac_multi_peak=0.0,phot_g_mean_mag=19.0)])
syn=seps(propagate(syn),ra0,dec0)
prim,amb,nle=select_primary(syn)
planted_ok=bool(prim is not None and str(int(prim["source_id"]))=="123456789012341" and not amb)
planted_bin=binary_flag(prim,set()) if prim is not None else []
planted_log=dict(selected_planted=planted_ok,sep_prop_as=float(prim["sep_prop_as"]) if prim is not None else None,binary_reasons=planted_bin,pass_=bool(planted_ok and planted_bin==["ruwe>1.4"]))
json.dump(planted_log,open(os.path.join(W,"planted_test.json"),"w"),indent=1)
print("PLANTED",planted_log,flush=True)
if not planted_log["pass_"]:
    print("PLANTED TEST FAIL - abort verdicts"); sys.exit(4)
# ---------- load ----------
sample=pd.read_csv(os.path.join(W,"sample_groups.csv"))
prim=pd.read_csv(os.path.join(W,"primary_table.csv"),dtype={"source_id":str})
nss=json.load(open(os.path.join(W,"nss_byid.json"))) if os.path.exists(os.path.join(W,"nss_byid.json")) else {"nss_two_body_orbit":[],"nss_multiple_orbits":[]}
nss_set=set(nss.get("nss_two_body_orbit",[]))|set(nss.get("nss_multiple_orbits",[]))
df=sample.merge(prim,on=["group","rep_name","tier"],how="left",suffixes=("","_p"))
# ensemble G-F213 offset over PRIMARY rows (frozen definition)
m=df.has_primary==True
vals=(df.loc[m,"phot_g_mean_mag"]-df.loc[m,"ref_F213"]).dropna()
med=float(vals.median()) if len(vals) else np.nan
print("ensemble G-F213 median offset",med,"n=",len(vals),flush=True)
def fnum(x):
    try: return float(x)
    except Exception: return np.nan
rows=[]
for _,r in df.iterrows():
    sid=str(r.get("source_id","")) if pd.notna(r.get("source_id","")) else ""
    if sid.endswith(".0"):
        try: sid=str(int(float(sid)))
        except Exception: pass
    binr=binary_flag(r,nss_set) if r.get("has_primary")==True else []
    pm_tot=np.hypot(fnum(r.get("pmra")),fnum(r.get("pmdec"))) if r.get("has_primary")==True else np.nan
    plx=fnum(r.get("parallax")); plxe=fnum(r.get("parallax_error"))
    fg=bool(pd.notna(plx) and plx>0.5 and plxe>0 and plx/plxe>5)
    gf = fnum(r.get("phot_g_mean_mag"))-fnum(r.get("ref_F213")) if r.get("has_primary")==True else np.nan
    goff=bool(pd.notna(gf) and pd.notna(med) and abs(gf-med)>1.0)
    tbp=bool(pd.notna(pm_tot) and pm_tot>30)
    outl=[]
    if fg: outl.append("foreground_parallax")
    if tbp: outl.append("high_pm")
    if goff: outl.append("G_F213_offset")
    # roman lens inconsistent (Tier A, E3E5)
    pred=fnum(r.get("pred_F213_E3E5")); obs=fnum(r.get("obs_F213_E3E5")); sig=fnum(r.get("sig213"))
    lens_inc=bool(r.tier=="A" and pd.notna(pred) and pred>=0.10 and pd.notna(obs) and pd.notna(sig) and sig>0 and abs(obs-pred)>0.15 and abs(obs-pred)>5*sig)
    crowded=bool(pd.notna(fnum(r.get("nn_d"))) and fnum(r.get("nn_d"))<0.5)
    anyflag=bool(binr or outl or lens_inc)
    # verdict hierarchy
    if bool(r.get("alert19_exclude")): verdict="ALERT19-EXCLUDE"
    elif not bool(r.get("in_master")): verdict="NO-ROMAN-SOURCE"
    elif bool(r.get("ambiguous")): verdict="AMBIGUOUS-DR4"
    elif not bool(r.get("has_primary")): verdict="NO-DR4-COUNTERPART"
    elif crowded and anyflag: verdict="ANOMALY_CANDIDATE_CROWDED"
    elif anyflag: verdict="ANOMALY_CANDIDATE"
    else: verdict="CONSISTENT_SINGLE"
    rows.append(dict(group=int(r.group),rep_name=r.rep_name,names=r.names,tier=r.tier,ra=float(r.ra),dec=float(r.dec),
        pred_dm_max=fnum(r.pred_dm_max),Ibase=fnum(r.Ibase),tE=fnum(r.tE),u0=fnum(r.u0),
        in_master=bool(r.in_master),sep_roman=fnum(r.sep_roman),ref_F213=fnum(r.ref_F213),nn_d=fnum(r.nn_d),
        obs_F213_E3E5=obs,pred_F213_E3E5=pred,sig213=sig,obs_minus_pred=(obs-pred if pd.notna(obs) and pd.notna(pred) else np.nan),
        obs_F184_E3E5=fnum(r.obs_F184_E3E5),obs_F062_E3E5=fnum(r.obs_F062_E3E5),pix_F213_E3E5=fnum(r.pix_F213_E3E5),
        recovered=bool(r.recovered),n213=str(r.n213) if pd.notna(r.get("n213","")) else "",
        source_id=sid,sep_prop_as=fnum(r.get("sep_prop_as")),sep_raw_as=fnum(r.get("sep_raw_as")),
        ambiguous=bool(r.get("ambiguous")),n_cand_cone5as=int(r.get("n_cand_cone5as")) if pd.notna(r.get("n_cand_cone5as")) else 0,
        G=fnum(r.get("phot_g_mean_mag")),BP_RP=(fnum(r.get("phot_bp_mean_mag"))-fnum(r.get("phot_rp_mean_mag")) if pd.notna(r.get("phot_bp_mean_mag")) and pd.notna(r.get("phot_rp_mean_mag")) else np.nan),
        parallax=plx,parallax_error=plxe,pmra=fnum(r.get("pmra")),pmdec=fnum(r.get("pmdec")),pmra_error=fnum(r.get("pmra_error")),pmdec_error=fnum(r.get("pmdec_error")),
        pm_tot=pm_tot,ruwe=fnum(r.get("ruwe")),astrometric_excess_noise=fnum(r.get("astrometric_excess_noise")),
        ipd_frac_multi_peak=fnum(r.get("ipd_frac_multi_peak")),ipd_frac_odd_win=fnum(r.get("ipd_frac_odd_win")),
        nss_orbit=bool(sid in nss_set),
        binary_reasons=";".join(binr),outlier_reasons=";".join(outl),lens_inconsistent=lens_inc,crowded=crowded,
        verdict=verdict))
out=pd.DataFrame(rows)
out.to_csv(os.path.join(W,"verdicts_all.csv"),index=False)
summ=dict(planted=planted_log,ensemble_GminusF213_median=med,ensemble_n=int(len(vals)),
 tiers={})
for tier in ("A","B"):
    sub=out[out.tier==tier]
    summ["tiers"][tier]=dict(n=len(sub),verdict_counts={k:int(v) for k,v in sub.verdict.value_counts().items()},
        n_binary=int((sub.binary_reasons!="").sum()) if len(sub) else 0,
        n_outlier=int((sub.outlier_reasons!="").sum()) if len(sub) else 0,
        n_lens_inconsistent=int(sub.lens_inconsistent.sum()) if len(sub) else 0,
        n_has_primary=int((sub.source_id!="").sum()) if len(sub) else 0,
        n_in_master=int(sub.in_master.sum()) if len(sub) else 0)
json.dump(summ,open(os.path.join(W,"verdict_summary.json"),"w"),indent=1,default=str)
print(json.dumps(summ,indent=1))
print(out[out.tier=="A"][["group","rep_name","verdict","source_id","G","ref_F213","ruwe","binary_reasons","outlier_reasons","lens_inconsistent","crowded","obs_F213_E3E5","pred_F213_E3E5"]].to_string())
