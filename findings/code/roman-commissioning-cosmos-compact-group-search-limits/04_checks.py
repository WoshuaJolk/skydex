import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd, requests, csv, io, urllib.parse, time, subprocess, json
def sep_as(ra1,dec1,ra2,dec2):
    return 3600*np.hypot((np.asarray(ra1)-np.asarray(ra2))*np.cos(np.radians(np.asarray(dec2))), np.asarray(dec1)-np.asarray(dec2))
V=pd.read_csv("work/muse_cosmcompact/pixel_verdicts.csv")
S=pd.read_csv("work/muse_cosmcompact/system_verdicts.csv")
# cluster-fragment dedupe (frozen)
C700=pd.read_csv("work/muse_clusters/results/candidates3_1049.csv")
CR=pd.read_csv("work/muse_clusterrich/results/cluster_list.csv"); CR=CR[CR.prog==1049]
flags={}
for r in S.itertuples():
    d1=sep_as(r.ra_cen,r.dec_cen,C700.ra.values,C700.dec.values); j1=int(np.argmin(d1))
    d2=sep_as(r.ra_cen,r.dec_cen,CR.ra.values,CR.dec.values); j2=int(np.argmin(d2))
    f=[]
    if d1[j1]<90: f.append(f"OVERLAP-PR700@{d1[j1]:.1f}as")
    if d2[j2]<90: f.append(f"OVERLAP-CLUSTERRICH@{d2[j2]:.1f}as ({CR.name.values[j2]})")
    flags[int(r.sysidx)]=dict(pr700_nearest_as=float(d1[j1]),clusterrich_nearest_as=float(d2[j2]),clusterrich_name=str(CR.name.values[j2]),overlap=";".join(f) if f else "none<90as")
    print(int(r.sysidx),flags[int(r.sysidx)],flush=True)
# unique members
U=V.drop_duplicates(["ra","dec"]).copy(); U["mid_uid"]=range(len(U))
U.rename(columns={"mid":"id_mid"})[["ra","dec"]].assign(id=U.mid_uid.values).to_csv("work/muse_cosmcompact/skydex_input.csv",index=False)
r=subprocess.run([".venv/bin/python","code/skydex/match.py","--csv","work/muse_cosmcompact/skydex_input.csv","--ra-col","ra","--dec-col","dec","--id-col","id","--radius","10","--out","work/muse_cosmcompact/skydex_matches.csv"],capture_output=True,text=True)
print("skydex rc",r.returncode); print(r.stdout[-2000:]); print(r.stderr[-500:])
sky=""
try: sky=open("work/muse_cosmcompact/skydex_matches.csv").read()
except Exception as e: sky=f"FAIL {e}"
H={"User-Agent":"astro-catalog-client/1.0"}
def tap(q):
    url="https://simbad.harvard.edu/simbad/sim-tap/sync?"+urllib.parse.urlencode({"request":"doQuery","lang":"ADQL","query":q,"format":"csv"})
    rr=requests.get(url,headers=H,timeout=120)
    if rr.status_code!=200: return f"HTTP {rr.status_code}"
    txt=rr.text.strip(); return list(csv.DictReader(io.StringIO(txt))) if txt else []
try: ctrl=tap("SELECT main_id, ra, dec, otype FROM basic WHERE main_id='NGC 6543'")
except Exception as e: ctrl=f"FAIL {e}"
print("SIMBAD CONTROL",ctrl,flush=True)
srows=[]
for r in U.itertuples():
    q=f"SELECT TOP 5 main_id, ra, dec, otype FROM basic WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r.ra},{r.dec},{10/3600}))"
    try: res=tap(q)
    except Exception as e: res=f"FAIL {e}"
    srows.append(dict(mid_uid=int(r.mid_uid),simbad_10as=str(res))); print(int(r.mid_uid),res,flush=True); time.sleep(0.3)
cenrows=[]
for r in S.itertuples():
    q=f"SELECT TOP 5 main_id, ra, dec, otype FROM basic WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r.ra_cen},{r.dec_cen},{60/3600}))"
    try: res=tap(q)
    except Exception as e: res=f"FAIL {e}"
    cenrows.append(dict(sysidx=int(r.sysidx),centroid_simbad_60as=str(res))); print("cen",int(r.sysidx),res,flush=True); time.sleep(0.3)
def group_suspect(t): return any(k in str(t) for k in ["ClG","CGG","[SPD2011]","[SDSSCGB","NSC J","GClG"])
smap={x["mid_uid"]:x["simbad_10as"] for x in srows}
# pixel_verdicts rows keyed by ra/dec to uid
uidmap={(round(float(r.ra),6),round(float(r.dec),6)):int(r.mid_uid) for r in U.itertuples()}
V["simbad_10as"]=[smap.get(uidmap.get((round(float(r.ra),6),round(float(r.dec),6)),-1),"not checked") for r in V.itertuples()]
V["group_suspect_member"]=[group_suspect(x) for x in V.simbad_10as]
gs=V.groupby("sysidx")["group_suspect_member"].max()
cenmap={x["sysidx"]:group_suspect(x["centroid_simbad_60as"]) for x in cenrows}
cmap={x["sysidx"]:x["centroid_simbad_60as"] for x in cenrows}
V["group_known_group_suspect"]=[bool(gs.get(si,False) or cenmap.get(int(si),False)) for si in V.sysidx]
V["centroid_simbad_60as"]=[cmap.get(int(si),"") for si in V.sysidx]
V["cluster_overlap"]=[flags.get(int(si),{}).get("overlap","") for si in V.sysidx]
V.to_csv("work/muse_cosmcompact/pixel_verdicts_checked.csv",index=False)
S2=S.copy()
S2["known_group_suspect"]=[bool(gs.get(int(si),False) or cenmap.get(int(si),False)) for si in S2.sysidx]
S2["centroid_simbad_60as"]=[cmap.get(int(si),"") for si in S2.sysidx]
for k in ["pr700_nearest_as","clusterrich_nearest_as","clusterrich_name","overlap"]:
    S2[f"cluster_{k}"]=[flags.get(int(si),{}).get(k,"") for si in S2.sysidx]
S2.to_csv("work/muse_cosmcompact/system_verdicts_checked.csv",index=False)
with open("work/muse_cosmcompact/simbad_log.txt","w") as f:
    f.write(f"control NGC6543 2026-12-13: {ctrl}\nskydex_matches.csv---\n{sky}\n")
    for x in srows: f.write(f"{x['mid_uid']}: {x['simbad_10as']}\n")
    f.write("\ncentroids 60as:\n")
    for x in cenrows: f.write(f"{x['sysidx']}: {x['centroid_simbad_60as']}\n")
    f.write(f"\ncluster overlaps: {flags}\n")
print("done",len(V),len(U))
