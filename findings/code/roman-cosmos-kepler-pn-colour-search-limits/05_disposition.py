import os
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_k]="1"
# Disposition (RULES sec.5/7): per deduped COSMOS passer — tier excess verdict,
# SIMBAD cone/box, Skydex, dedupe vs grism/prism/bulgepn/lmcpn; SIMBAD cones
# with canaries for pixel-pass finalists.
import io, subprocess, urllib.parse, datetime, collections
import requests, numpy as np, pandas as pd
from scipy.spatial import cKDTree
ROOT="the project root"; W=f"{ROOT}/work/muse_pndeep"
P=pd.read_parquet(f"{W}/passers_allcols.parquet")
PX=pd.read_csv(f"{W}/pixel_checks.csv") if os.path.exists(f"{W}/pixel_checks.csv") else pd.DataFrame()
CT=pd.read_csv(f"{W}/control_counts_cosmos.csv")
def cc(tier,k):
    r=CT[(CT.tier==tier)&(CT.control==k)]; return float(r.n.iloc[0]) if len(r) else np.nan
verdict={}
for t in ("EXT","PT"):
    real=cc(t,"real_rows"); m15=np.nanmean([cc(t,"shift_+0.15"),cc(t,"shift_-0.15")])
    mir=cc(t,"mirror_ge_+0.90")
    sig=(real-m15)/np.sqrt(m15) if m15>0 else 0.0; ratio=real/m15 if m15>0 else 0.0
    passes=bool(sig>=3 and ratio>=1.5 and real>mir)
    verdict[t]=dict(real=real,mean15=m15,mirror=mir,sig=sig,ratio=ratio,passes=passes)
    print(t,verdict[t],flush=True)
# pixel lookup by rounded position
pixmap={}
if len(PX):
    for _,r in PX.iterrows(): pixmap[(round(float(r.ra),6),round(float(r.dec),6))]=(bool(r.pixel_pass),bool(r.latent_pass))
print("pixmap keys",len(pixmap),"pixel rows",len(PX),flush=True)
# SIMBAD COSMOS box sample <2as + shifted +60as control count
sim=pd.read_csv(f"{W}/simbad_cosmos_box.csv")
def nearest(df_ra,df_dec,s_ra,s_dec):
    if not len(s_ra): return np.full(len(df_ra),np.inf),np.full(len(df_ra),-1)
    tree=cKDTree(np.c_[s_ra*np.cos(np.radians(s_dec)),s_dec]*3600)
    dd,jj=tree.query(np.c_[df_ra*np.cos(np.radians(df_dec)),df_dec]*3600,k=1)
    return dd,jj
rows=[]
if len(P):
    dd,jj=nearest(P.ra.values,P.dec.values,sim.ra.values,sim.dec.values) if len(sim) else (np.full(len(P),np.inf),np.full(len(P),-1))
    dds,_=nearest(P.ra.values,P.dec.values+60/3600,sim.ra.values,sim.dec.values) if len(sim) else (np.full(len(P),np.inf),None)
else:
    dd=np.array([]); dds=np.array([])
# dedupe sources
def loadxy(path):
    try:
        d=pd.read_csv(path); return d
    except Exception as e:
        print("dedupe load fail",path,e); return pd.DataFrame()
sources={
 "grism":loadxy(f"{ROOT}/work/muse_grism/final_passers_table.csv"),
 "prism":loadxy(f"{ROOT}/work/muse_prism/final_passers_table.csv"),
 "bulgepn":loadxy(f"{ROOT}/work/muse_bulgepn/disposition.csv"),
 "lmcpn":loadxy(f"{ROOT}/work/muse_lmcpn/disposition.csv")}
src_xy={}
for k,d in sources.items():
    if len(d) and "ra" in d and "dec" in d:
        src_xy[k]=(d.ra.values.astype(float),d.dec.values.astype(float),d)
    print(k,len(d),flush=True)
for i,r in enumerate(P.itertuples()):
    key=(round(float(r.ra),6),round(float(r.dec),6))
    pp,lp=pixmap.get(key,(None,None))
    rec=dict(ra=float(r.ra),dec=float(r.dec),tier=str(r.tier),m158=float(r.m158),c=float(r.c),
             sig=float(r.sig),nn_as=float(r.nn158),sharp158=float(r.sharp158),ext158=bool(r.ext158),
             simbad_sep=float(dd[i]) if len(dd) else np.nan,
             simbad_id=(str(sim.main_id.values[jj[i]]) if len(sim) and jj[i]>=0 and dd[i]<2 else ""),
             simbad_otype=(str(sim.otype.values[jj[i]]) if len(sim) and jj[i]>=0 and dd[i]<2 else ""),
             pixel_checked=pp is not None,pixel_pass=pp,latent_pass=lp,
             tier_passes_rule=bool(verdict[str(r.tier)]["passes"]) if str(r.tier) in verdict else False)
    # dedupe <2as / <10as
    for k,(sra,sdec,sd) in src_xy.items():
        d2,j2=nearest(np.array([r.ra]),np.array([r.dec]),sra,sdec)
        rec[f"dedupe_{k}_sep"]=float(d2[0]); rec[f"dedupe_{k}_lt2"]=bool(d2[0]<2); rec[f"dedupe_{k}_lt10"]=bool(d2[0]<10)
    if rec["simbad_otype"] in ("PN","HII","Be*","Em*","WR") and rec["simbad_sep"]<2:
        rec["disposition"]=f"known {rec['simbad_otype']} {rec['simbad_id']}"
    elif pp is False:
        rec["disposition"]="artefact (pixel fail)"
    elif pp is True and rec["tier_passes_rule"]:
        rec["disposition"]="CANDIDATE (pixel-pass, tier passes; spectroscopy needed)"
    elif pp is True:
        rec["disposition"]="unmatched pixel-pass (not promoted)"
    else:
        rec["disposition"]="unmatched catalogue-only (pixel not checked, cap 48)"
    rows.append(rec)
D=pd.DataFrame(rows); D.to_csv(f"{W}/disposition.csv",index=False)
print(collections.Counter(D.disposition) if len(D) else "no passers",flush=True)
ctrl_n=int((dds<2).sum()) if len(dds) else 0
print(f"SIMBAD<2as real in passers vs +60as shifted control: see tables (shift hits={ctrl_n})",flush=True)
# Skydex on pixel-checked subset (10as)
SEL=pd.read_csv(f"{W}/pixel_selection.csv") if os.path.exists(f"{W}/pixel_selection.csv") else pd.DataFrame()
if len(SEL):
    sx=SEL[["ra","dec"]].copy(); sx["oid"]=[f"pndeep_{i}" for i in range(len(sx))]
    sx.to_csv(f"{W}/skydex_input.csv",index=False)
    out=subprocess.run([".venv/bin/python","code/skydex/match.py","--csv",f"{W}/skydex_input.csv",
                        "--ra-col","ra","--dec-col","dec","--id-col","oid","--radius","10"],
                       capture_output=True,text=True,cwd=ROOT)
    open(f"{W}/skydex_matches.txt","w").write(out.stdout+"\n"+out.stderr)
    print("skydex rc",out.returncode,"lines",len(out.stdout.splitlines()),flush=True)
# SIMBAD cones for pixel-pass finalists + canaries (Harvard TAP)
H={"User-Agent":"astro-catalog-client/1.0"}; EP="https://simbad.harvard.edu/simbad/sim-tap/sync"
def tap(q):
    url=EP+"?"+urllib.parse.urlencode({"request":"doQuery","lang":"ADQL","query":q,"format":"csv"})
    r=requests.get(url,headers=H,timeout=180)
    if r.status_code!=200: print("cone status",r.status_code,flush=True); return pd.DataFrame()
    t=r.text.strip(); return pd.read_csv(io.StringIO(t)) if len(t.splitlines())>=2 else pd.DataFrame()
print("cone queries",datetime.datetime.now(datetime.timezone.utc).isoformat(),flush=True)
targets=[]
if len(D):
    fin=D[D.disposition.str.startswith("CANDIDATE")|D.disposition.str.startswith("unmatched pixel-pass")]
    for _,r in fin.iterrows(): targets.append((f"finalist {r.ra:.5f} {r.dec:+.5f}",float(r.ra),float(r.dec)))
targets.append(("CANARY NGC6543",269.639183,66.632986))
targets.append(("CANARY PN A66 61",289.792511,46.247771))
cone_rows=[]
for name,ra,dec in targets:
    q=(f"SELECT TOP 1000 main_id, ra, dec, otype FROM basic WHERE "
       f"ra BETWEEN {ra-15/3600:.6f} AND {ra+15/3600:.6f} AND dec BETWEEN {dec-15/3600:.6f} AND {dec+15/3600:.6f}")
    res=tap(q)
    if len(res):
        sep=np.hypot((res.ra.values-ra)*np.cos(np.radians(dec)),res.dec.values-dec)*3600
        for j in np.argsort(sep):
            if sep[j]<10: cone_rows.append(dict(target=name,main_id=str(res.main_id.values[j]),otype=str(res.otype.values[j]),sep_as=float(sep[j])))
    print(name,"->",len(res),"rows in 60as box",flush=True)
pd.DataFrame(cone_rows).to_csv(f"{W}/simbad_cones_finalists.csv",index=False)
print("cones done",len(cone_rows),flush=True)
print("DONE05",flush=True)
