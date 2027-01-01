import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import warnings, subprocess, numpy as np, pandas as pd, requests
warnings.simplefilter("ignore")
UA={"User-Agent":"python-requests muse_kepgc"}
def tap(q):
    r=requests.get("https://simbad.harvard.edu/simbad/sim-tap/sync",params={"REQUEST":"doQuery","LANG":"ADQL","FORMAT":"csv","QUERY":q},headers=UA,timeout=120)
    return r.status_code, r.text.strip()
out=[]; rows=[]
# canary cones (must return the named cluster)
canaries=[("NGC6819",295.3275,40.1867),("NGC6791",290.600,37.772),("NGC6866",301.160,44.157),("NGC6811",294.280,46.388)]
canary_ok={}
for name,ra,dec in canaries:
    code,t=tap(f"SELECT TOP 10 main_id,ra,dec,otype FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},0.0833))=1")
    hit=(name.replace("NGC","NGC ") in t) or (name in t)
    canary_ok[name]=hit
    out.append(f"CANARY {name} http={code} hit={hit}\n{t}")
    print(f"CANARY {name} hit={hit}\n{t[:600]}",flush=True)
Cand=pd.read_csv("work/muse_kepgc/results/candidates_exact.csv")
for _,r in Cand.iterrows():
    code,t=tap(f"SELECT TOP 30 main_id,ra,dec,otype FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r.ra:.6f},{r.dec:.6f},0.05))=1")
    out.append(f"{r.cand_id} ra={r.ra:.5f} dec={r.dec:.5f} http={code} cone3arcmin\n{t}")
    # cluster-like otypes in cone: Cl*, GCl*, OpCl etc (substring)
    lines=t.splitlines()[1:] if t.splitlines() else []
    clus=[ln for ln in lines if any(k in ln for k in ["Cl","GCl","OpCl","GlCl","galcl"])]
    rows.append(dict(cand_id=r.cand_id,ra=r.ra,dec=r.dec,simbad_http=code,n_rows=len(lines),n_cluster_like=len(clus),cluster_like="; ".join(clus)[:300],pass_exact=bool(r.pass_exact)))
    print(r.cand_id,f"rows={len(lines)} cluster_like={len(clus)}",flush=True)
    if clus: print("  ",clus[:3],flush=True)
open("work/muse_kepgc/results/simbad_cones.txt","w").write("\n".join(out)+"\n")
R=pd.DataFrame(rows); R.to_csv("work/muse_kepgc/results/simbad_summary.csv",index=False)
print("canary_ok:",canary_ok); print(R.to_string(index=False))
# Skydex match.py per candidate (no rebuild)
srows=[]
for _,r in Cand.iterrows():
    try:
        p=subprocess.run([".venv/bin/python","code/skydex/match.py",str(round(float(r.ra),5)),str(round(float(r.dec),5)),"180"],capture_output=True,text=True,timeout=300)
        txt=(p.stdout+p.stderr).strip()
    except Exception as e:
        txt=f"FAILED {e!r}"
    srows.append(dict(cand_id=r.cand_id,ra=r.ra,dec=r.dec,skydex=txt[:2000]))
    print(r.cand_id,"skydex len",len(txt),flush=True)
pd.DataFrame(srows).to_csv("work/muse_kepgc/results/skydex_match.csv",index=False)
print("done")
