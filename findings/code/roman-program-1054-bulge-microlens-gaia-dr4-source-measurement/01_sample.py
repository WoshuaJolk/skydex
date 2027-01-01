import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd, json
ROOT=os.path.abspath(os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)),".."),".."))
W=os.path.join(ROOT,"work/muse_bulgemicrolensdr4"); os.makedirs(W,exist_ok=True)
b2=pd.read_csv(os.path.join(ROOT,"work/bulge2/known_events.csv"))
b=pd.read_csv(os.path.join(ROOT,"work/bulge/known_alerts.csv"))
rec=pd.read_csv(os.path.join(ROOT,"work/bulge2/known_recovery.csv"))
pix=pd.read_csv(os.path.join(ROOT,"work/bulge2/known_pixel.csv"))
print("bulge2 rows",len(b2),"groups",b2.group.nunique(),"bulge rows",len(b),"bulge names in b2",len(set(b.name)&set(b2.name)))
assert set(b.name).issubset(set(b2.name))
rows=[]
for gid,g in b2.groupby("group"):
    g=g.sort_values("pred_dm_max",ascending=False)
    rep=g.iloc[0]
    names=";".join(sorted(g.name.astype(str)))
    # roman row choice: rep name row in rec, else in_master row of group, else first
    rg=rec[rec.group==gid]
    roman_name=""
    rrow=None
    cand=rg[rg.name==rep["name"]]
    if len(cand): rrow=cand.iloc[0]; roman_name=str(rep["name"])
    elif len(rg):
        im=rg[rg.in_master==True]
        rrow=(im.iloc[0] if len(im) else rg.iloc[0]); roman_name=str(rrow["name"])
    def gv(col):
        return rrow[col] if (rrow is not None and col in rg.columns) else np.nan
    # pixel cross-check by rep/group name
    prow=None
    pc=pix[pix.name.isin(set(g.name))]
    if len(pc): prow=pc.iloc[0]
    # Gaia19axw exclusion check (268.36420,-28.31992)
    dra=(float(rep.ra)-268.36420)*np.cos(np.deg2rad(float(rep.dec)))*3600
    ddec=(float(rep.dec)+28.31992)*3600
    sep19=float(np.hypot(dra,ddec))
    rows.append(dict(group=int(gid),names=names,rep_name=str(rep["name"]),n_names=len(g),
        ra=float(rep.ra),dec=float(rep.dec),t0=float(rep.t0),tE=float(rep.tE),u0=float(rep.u0),Ibase=float(rep.Ibase),
        pred_dm_max=float(rep.pred_dm_max),tier="A" if float(rep.pred_dm_max)>=0.10 else "B",
        sep19axw_as=sep19,alert19_exclude=bool(sep19<2.0),
        roman_row_name=roman_name,in_master=bool(gv("in_master")) if rrow is not None else False,
        sep_roman=float(gv("sep")) if rrow is not None else np.nan,
        ref_F213=float(gv("ref_F213")) if rrow is not None else np.nan,
        nn_d=float(gv("nn_d")) if rrow is not None else np.nan,
        in_sample=gv("in_sample"), recovered=bool(gv("recovered")) if rrow is not None else False,
        obs_F213_E3E5=float(gv("obs_F213_E3E5")) if rrow is not None else np.nan,
        obs_F184_E3E5=float(gv("obs_F184_E3E5")) if rrow is not None else np.nan,
        obs_F062_E3E5=float(gv("obs_F062_E3E5")) if rrow is not None else np.nan,
        sig213=float(gv("sig213")) if rrow is not None else np.nan,
        obs_F213_E2E3=float(gv("obs_F213_E2E3")) if rrow is not None else np.nan,
        obs_F213_E2E5=float(gv("obs_F213_E2E5")) if rrow is not None else np.nan,
        obs_F146_E1E2=float(gv("obs_F146_E1E2")) if rrow is not None else np.nan,
        pred_F213_E3E5=float(gv("pred_F213_E3E5")) if rrow is not None else (float(rep["pred_dm_F213_E3E5"]) if "pred_dm_F213_E3E5" in b2.columns else np.nan),
        n213=str(gv("n213")) if rrow is not None else "",
        pix_F213_E3E5=float(prow["pix_F213_E3E5"]) if prow is not None else np.nan,
        pix_pred_F213_E3E5=float(prow["pred_F213_E3E5"]) if prow is not None else np.nan))
df=pd.DataFrame(rows).sort_values(["tier","pred_dm_max"],ascending=[True,False])
df.to_csv(os.path.join(W,"sample_groups.csv"),index=False)
summ=dict(n_groups=len(df),tierA=int((df.tier=="A").sum()),tierB=int((df.tier=="B").sum()),
          alert19_exclude=int(df.alert19_exclude.sum()),in_master=int(df.in_master.sum()),
          tierA_in_master=int(((df.tier=="A")&df.in_master).sum()))
json.dump(summ,open(os.path.join(W,"sample_summary.json"),"w"),indent=1)
print(summ)
print(df[df.tier=="A"][["group","rep_name","pred_dm_max","in_master","sep_roman","ref_F213","nn_d","obs_F213_E3E5","pred_F213_E3E5","sig213","alert19_exclude"]].to_string())
