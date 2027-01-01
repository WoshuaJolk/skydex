import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import io, json, sys, time, subprocess, warnings, datetime
warnings.filterwarnings("ignore")
sys.path.insert(0,"code/muse_1061brightflux")
import numpy as np, pandas as pd, requests
from growthlib import robust_sigma
W="work/muse_1061brightflux"; RES=f"{W}/results"; t0=time.time()
R=pd.read_csv(f"{RES}/l2_with_ratios.csv",dtype={"source_id":str})
g=pd.read_csv(f"{RES}/gaia_with_pred.csv",dtype={"source_id":str})
gmap={str(r.source_id):r for _,r in g.iterrows()}
# per-star gates 1-5 (star-level aggregation over rep measurements)
stars=[]
for sid,sub in R[(R["sample"]=="B")&(R.tag=="rep")].groupby("source_id"):
    grow=gmap.get(str(sid))
    gates={}
    gates["g1_saturated_colour"]=bool((sub.saturated.any()) and (~sub.colextrap).all() and np.isfinite(grow.bp_rp))
    gates["g2_margin_valid"]=bool((~sub.AP_LIM).all())
    gates["g3_isolated"]=bool(grow.isolated) if grow is not None else False
    # neighbour G<15 within 9.5" : use nn1 (nearest Gaia neighbour)
    gates["g3b_no_bright_neighbour"]=bool(grow.nn1_sep>=9.5 or grow.nn1_G>=15) if grow is not None else False
    # law outlier in >=1 filter
    outl=(sub.dm_resid.abs()>=0.35)&(sub.dm_resid.abs()>=4*sub.law_sigma)&np.isfinite(sub.dm_resid)
    gates["g4_law_outlier"]=bool(outl.any())
    # same-sign >=0.20 in >=2 filters OR F158 repeat agreement
    sgn=[np.sign(x) for x in sub.dm_resid.values if np.isfinite(x) and abs(x)>=0.20]
    from collections import Counter
    cnt=Counter(sgn)
    gates["g5_multifilter"]=bool(cnt and max(cnt.values())>=2)
    # F158 repeat agreement (alternative path recorded)
    rep158=R[(R.source_id==sid)&(R.filt=="F158")&(R.tag=="rep158")]
    rep1=R[(R.source_id==sid)&(R.filt=="F158")&(R.tag=="rep")]
    rep_agree=False
    if len(rep158) and len(rep1) and np.isfinite(rep158.iloc[0].dm) and np.isfinite(rep1.iloc[0].dm):
        rep_agree=bool(abs(rep158.iloc[0].dm-rep1.iloc[0].dm)<=0.20)
    if not gates["g5_multifilter"] and rep_agree and len(outl[outl].index):
        gates["g5_multifilter"]=True; gates["g5_via_rep158"]=True
    rec=dict(source_id=str(sid),G=float(grow.phot_g_mean_mag),bp_rp=float(grow.bp_rp),ra_p=float(grow.ra_p),dec_p=float(grow.dec_p),
             nn1_sep=float(grow.nn1_sep),nn1_G=float(grow.nn1_G),isolated=bool(grow.isolated),
             phot_variable_flag=str(grow.phot_variable_flag),ruwe=float(grow.ruwe) if np.isfinite(grow.ruwe) else np.nan,
             n_filt=int(len(sub)),dm_resid_json=json.dumps({str(a):float(b) for a,b in zip(sub.filt,sub.dm_resid)}),
             max_abs_dm_resid=float(np.nanmax(np.abs(sub.dm_resid))) if sub.dm_resid.notna().any() else np.nan,**gates)
    rec["n_gates_pass"]=int(sum([gates[k] for k in ("g1_saturated_colour","g2_margin_valid","g3_isolated","g3b_no_bright_neighbour","g4_law_outlier","g5_multifilter")]))
    stars.append(rec)
S=pd.DataFrame(stars)
S.to_csv(f"{RES}/gate_star_table.csv",index=False)
print(S[["source_id","G","n_gates_pass","g4_law_outlier"]].to_string(index=False) if len(S) else "(no B stars)",flush=True)
# candidates for disposition: pass gates1-5 (g3 counts as one item? use all six booleans) OR near-miss fail exactly one of the six
keys6=("g1_saturated_colour","g2_margin_valid","g3_isolated","g3b_no_bright_neighbour","g4_law_outlier","g5_multifilter")
cand=S[(S.n_gates_pass>=5)].copy()
print("candidates (pass>=5 of 6) n=",len(cand),flush=True)
# Gaia vari_summary by source_id (canary-gated, POST)
HDR={"User-Agent":"brightflux1061/1.0"}
def tap(q,timeout=180):
    last=None
    for base in ("https://gea.esac.esa.int/tap-server/tap","https://gaia.aip.de/tap"):
        try:
            r=requests.post(base+"/sync",data=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",MAXREC="1000000",QUERY=q),headers=HDR,timeout=timeout)
            if r.status_code!=200 or r.text.lstrip().startswith("<"): raise RuntimeError(r.text[:200])
            return pd.read_csv(io.StringIO(r.text),dtype={"source_id":str}),base
        except Exception as e: last=e; time.sleep(3)
    raise RuntimeError(repr(last)[:300])
log=[]
def L(s):
    line=f"{datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\t{s}"; log.append(line); print(line,flush=True)
CANARY="NOT CHECKED"
try:
    can,base=tap("SELECT TOP 3 source_id FROM gaiadr4.vari_rrlyrae")
    csid=str(can.source_id.iloc[0])
    df2,_=tap(f"SELECT TOP 1 source_id FROM gaiadr4.vari_summary WHERE source_id={csid}")
    CANARY=f"OK vari_rrlyrae_top={csid} in_vari_summary={len(df2)>0}"
    L("canary "+CANARY)
except Exception as e:
    L(f"canary FAIL {e!r:.200}")
disp=[]
for _,r in cand.iterrows():
    sid=str(r.source_id); rec=dict(source_id=sid,gaia_vari_summary="NOT_CHECKED",simbad="NOT_CHECKED",skydex="NOT_CHECKED")
    if CANARY.startswith("OK"):
        try:
            df,_=tap(f"SELECT * FROM gaiadr4.vari_summary WHERE source_id={sid}")
            rec["gaia_vari_summary"]=("VARI_SUMMARY_ROW:"+",".join([f"{c}={df.iloc[0][c]}" for c in df.columns if c!="source_id"][:12])) if len(df) else "NO_VARI_SUMMARY_ROW"
        except Exception as e: rec["gaia_vari_summary"]=f"NOT_CHECKED ({e!r:.80})"
        time.sleep(1)
    disp.append(rec); L(f"{sid} gaia {rec['gaia_vari_summary'][:160]}")
D=pd.DataFrame(disp)
# Skydex via match.py subprocess on candidate csv
if len(cand):
    cand[["source_id","ra_p","dec_p"]].rename(columns={"ra_p":"ra","dec_p":"dec"}).to_csv(f"{RES}/cand_for_skydex.csv",index=False)
    out=subprocess.run([".venv/bin/python","code/skydex/build_index.py"],capture_output=True,text=True,timeout=600)
    L("build_index rc="+str(out.returncode)+" "+out.stdout[-300:].replace("\n"," ")+" "+out.stderr[-200:].replace("\n"," "))
    out2=subprocess.run([".venv/bin/python","code/skydex/match.py","--csv",f"{RES}/cand_for_skydex.csv","--ra-col","ra","--dec-col","dec","--id-col","source_id","--radius","5","--out",f"{RES}/skydex_matches_5as.csv"],capture_output=True,text=True,timeout=300)
    L("match rc="+str(out2.returncode)+" "+out2.stdout[-500:].replace("\n"," "))
# SIMBAD Harvard TAP canary + cone 5"
SIMCAN="NOT CHECKED"
try:
    q0="SELECT TOP 5 main_id,otype,ra,dec FROM basic WHERE ra=101.287 AND dec=-16.717"
    # use cone-ish via DISTANCE? Harvard TAP sync endpoint pattern from sibling code: simbad.harvard.edu/simbad/sim-tap/sync
    r=requests.get("https://simbad.harvard.edu/simbad/sim-tap/sync",params=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",QUERY="SELECT TOP 5 main_id,otype FROM basic WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',101.287,-16.717,0.1))"),headers=HDR,timeout=120)
    SIMCAN=f"rc={r.status_code} rows~{len(r.text.splitlines())-1 if r.status_code==200 else '?'} head={r.text[:120]!r}"
    L("simbad canary "+SIMCAN)
except Exception as e:
    L(f"simbad canary FAIL {e!r:.160}")
for rec in disp:
    sid=rec["source_id"]; r=cand[cand.source_id==sid]
    if not len(r): continue
    r=r.iloc[0]
    try:
        if "rc=200" in SIMCAN:
            qq=f"SELECT TOP 5 main_id,otype,ra,dec FROM basic WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{float(r.ra_p)},{float(r.dec_p)},{5/3600}))"
            rr=requests.get("https://simbad.harvard.edu/simbad/sim-tap/sync",params=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",QUERY=qq),headers=HDR,timeout=120)
            rr.raise_for_status()
            df=pd.read_csv(io.StringIO(rr.text))
            rec["simbad"]=(";".join([f"{a.main_id}({a.otype})" for a in df.itertuples()])) if len(df) else "NO_MATCH_5AS"
        else:
            rec["simbad"]="NOT_CHECKED (canary failed: "+SIMCAN[:80]+")"
    except Exception as e:
        rec["simbad"]=f"NOT_CHECKED ({e!r:.100})"
    L(f"{sid} simbad {rec['simbad'][:160]}")
    time.sleep(1)
D=pd.DataFrame(disp)
# skydex merge
try:
    sm=pd.read_csv(f"{RES}/skydex_matches_5as.csv",dtype={"query":str})
    m=dict(zip(sm.query.astype(str),sm.finding_id.astype(str)))
    D["skydex"]=[("MATCH "+m[s]) if s in m else "NO_MATCH_5AS" for s in D.source_id.astype(str)]
except Exception:
    D["skydex"]="NOT_CHECKED (no match file)"
M=cand.merge(D,on="source_id",how="left")
# UNKNOWN = all 6 gates pass + no vari summary row + phot_var != VARIABLE + no skydex match
def is_unknown(r):
    if r.n_gates_pass<6: return False
    if str(r.gaia_vari_summary).startswith("VARI_SUMMARY_ROW"): return False
    if str(r.phot_variable_flag)=="VARIABLE": return False
    if str(r.skydex).startswith("MATCH"): return False
    if str(r.gaia_vari_summary).startswith("NOT_CHECKED"): return False
    return True
M["UNKNOWN"]=M.apply(is_unknown,axis=1)
M.to_csv(f"{RES}/dispositions.csv",index=False)
unk=M[M.UNKNOWN]
unk.to_csv(f"{RES}/unknown_table.csv",index=False)
near=M[(~M.UNKNOWN)]
near.to_csv(f"{RES}/near_misses.csv",index=False)
open(f"{RES}/disposition_queries.log","w").write("\n".join(log)+f"\ncanary={CANARY}\nsimbad_canary={SIMCAN}\n")
json.dump(dict(n_cand=int(len(M)),n_unknown=int(len(unk)),canary=CANARY,simbad_canary=SIMCAN,elapsed_s=float(time.time()-t0)),
          open(f"{RES}/disposition_counts.json","w"),indent=1)
print(f"candidates={len(M)} UNKNOWN={len(unk)}",flush=True)
print("09 DONE",round(time.time()-t0,1),flush=True)
