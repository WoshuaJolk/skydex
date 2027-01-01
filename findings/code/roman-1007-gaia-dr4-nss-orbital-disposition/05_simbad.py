import os, sys, io, time, datetime, subprocess
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
"""SIMBAD cones (30as query, 2as identity) for cap finalists + Skydex 10as cones.
Canary first (sibling pattern, 52.725,-52.39 600as must return rows);
failure = NOT CHECKED per row, never a pass. Generic UA, 1 request at a time."""
sys.path.insert(0, "code/muse_1007nss")
from common import W, sep_as, gate
import numpy as np, pandas as pd, requests

HDR = {"User-Agent": "nss1007/1.0"}
Q = chr(39)
loglines = []
def lm(m):
    s = f"[{datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}] {m}"
    print(s, flush=True); loglines.append(s); open(f"{W}/simbad_queries.log","w").write("\n".join(loglines)+"\n")

def tap_post(adql, url, tries=3):
    for a in range(tries):
        gate("simbad")
        try:
            r = requests.post(url, data={"REQUEST":"doQuery","LANG":"ADQL","FORMAT":"csv","QUERY":adql}, headers=HDR, timeout=120)
            if r.status_code != 200 or r.text.lstrip().startswith("<"):
                lm(f"att{a+1} fail http {r.status_code} {r.text[:120]!r}"); time.sleep(4); continue
            return pd.read_csv(io.StringIO(r.text)) if r.text.strip() else pd.DataFrame()
        except Exception as e:
            lm(f"att{a+1} FAIL {e!r:.160}"); time.sleep(4)
    return None

def cone(ra, dec, rad_as, url):
    adql = ("SELECT TOP 10 main_id, otype, ra, dec FROM basic WHERE "
            f"CONTAINS(POINT({Q}ICRS{Q}, ra, dec), CIRCLE({Q}ICRS{Q}, {ra:.6f}, {dec:.6f}, {rad_as/3600:.6f})) = 1")
    return tap_post(adql, url)

SIMS = ["https://simbad.harvard.edu/simbad/sim-tap/sync", "https://simbad.cfa.harvard.edu/simbad/sim-tap/sync"]
sim_url = None
for u in SIMS:
    d = cone(52.725, -52.39, 600.0, u)
    if d is not None and len(d) > 0:
        sim_url = u; break
lm(f"SIMBAD CANARY pass={sim_url is not None} url={sim_url}")

fin = pd.read_csv(f"{W}/simbad_finalists.csv", low_memory=False)
cap = fin[fin.simbad_check == "IN_CAP"].copy()
rows = []
for _, r in cap.iterrows():
    sid = int(r.source_id); ra = float(r.ra_p); dec = float(r.dec_p)
    if sim_url:
        sdf = cone(ra, dec, 30.0, sim_url)
        if sdf is None:
            sv = "NOT_CHECKED (SIMBAD query failed)"; sn = np.nan; smin = np.nan; sidtxt = ""
        else:
            sn = len(sdf)
            if sn:
                sdf = sdf.assign(sep=[float(sep_as(ra, dec, x, y)) for x, y in zip(sdf.ra, sdf.dec)]).sort_values("sep")
                smin = float(sdf.sep.iloc[0])
                sidtxt = "; ".join(f"{m}({o},{s:.1f}as)" for m, o, s in zip(sdf.main_id, sdf.otype, sdf.sep))
                sv = "KNOWN-SIMBAD-CONE<2as: " + sidtxt if smin < 2 else "neighbour>=2as: " + sidtxt
            else:
                sv = "pass (no SIMBAD<30as)"; smin = np.inf; sidtxt = ""
    else:
        sv = "NOT_CHECKED (SIMBAD canary failed)"; sn = np.nan; smin = np.nan; sidtxt = ""
    # Skydex cone 10as
    sky = ""
    try:
        cp = subprocess.run([sys.executable, "code/skydex/match.py", f"{ra:.6f}", f"{dec:.6f}", "10"],
                            capture_output=True, text=True, timeout=120)
        sky = (cp.stdout or "").strip().replace("\n", " | ")[:300]
        if cp.returncode != 0: sky = f"match.py exit {cp.returncode}: {(cp.stderr or '')[:160]}"
    except Exception as e:
        sky = f"match.py failed {e!r:.160}"
    sky_verd = "no-hit" if " 0 match(es)" in sky else ("REPEAT-SKYDEX" if "match(es)" in sky and " 0 match(es)" not in sky else sky)
    rows.append(dict(source_id=sid, finalist_rank=int(r.finalist_rank), ra_p=ra, dec_p=dec,
                     simbad_n=sn, simbad_minsep=smin, simbad_verdict=sv, simbad_ids=sidtxt,
                     skydex_out=sky, skydex_verdict=sky_verd))
    lm(f"sid{sid} SIMBAD[{smin}] {sv} | Skydex: {sky[:160]}")
    time.sleep(0.4)

out = pd.DataFrame(rows)
out.to_csv(f"{W}/simbad_results.csv", index=False)
lm(f"DONE n={len(out)} simbad_url={sim_url}")
print("done", len(out))
