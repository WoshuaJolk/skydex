import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Known-object checks per capped finalist: SIMBAD (Harvard then CDS TAP,
M31 canary first) and Skydex index cones via code/skydex/match.py.
Failures recorded as NOT CHECKED. Sequential, <=1 concurrent per host."""
import sys, io, time, warnings, subprocess, datetime
sys.path.insert(0, "code")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd, requests

W = "work/muse_1043colvar213"
os.makedirs(f"{W}/cones", exist_ok=True)
HDR = {"User-Agent": "colvar213/1.0"}
fin = pd.read_csv(f"{W}/finalists_amended.csv"); cap = fin[fin.pixel_cap].copy()
log = []
def L(s):
    line = f"{datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\t{s}"
    log.append(line); print(line, flush=True)

def sep_arcsec(ra1, dec1, ra2, dec2):
    r1, d1, r2, d2 = map(np.radians, (ra1, dec1, ra2, dec2))
    a = np.sin((d2-d1)/2)**2 + np.cos(d1)*np.cos(d2)*np.sin((r2-r1)/2)**2
    return np.degrees(2*np.arcsin(np.sqrt(np.clip(a, 0, 1))))*3600

SIMBAD_TAPS = ["https://simbad.cfa.harvard.edu/simbad/sim-tap/sync", "https://simbad.cds.unistra.fr/simbad/sim-tap/sync"]
def tap(url, q, timeout=90):
    r = requests.post(url, data=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q), headers=HDR, timeout=timeout)
    r.raise_for_status()
    if r.text.lstrip().startswith("<"): raise RuntimeError(r.text[:200])
    return pd.read_csv(io.StringIO(r.text))

def simbad_cone(ra, dec, rad=30.0):
    q = (f"SELECT main_id, otype, ra, dec FROM basic WHERE CONTAINS(POINT('ICRS', ra, dec), "
         f"CIRCLE('ICRS', {ra:.7f}, {dec:.7f}, {rad/3600:.7f})) = 1")
    last = "NOT CHECKED"
    for url in SIMBAD_TAPS:
        for a in range(2):
            try: return tap(url, q), url
            except Exception as e: last = f"NOT CHECKED ({e!r:.120} at {url})"
            time.sleep(2)
    return None, last

try:
    cdf, curl = simbad_cone(10.68, 41.27, 600.0)
    L(f"SIMBAD canary M31: {'OK '+curl if cdf is not None and len(cdf) else 'FAIL'} rows={0 if cdf is None else len(cdf)}")
except Exception as e:
    L(f"SIMBAD canary FAIL {e!r}")

rows = []
for r in cap.itertuples():
    ra, dec = float(r.ra), float(r.dec)
    sdf, surl = simbad_cone(ra, dec, 30.0)
    if sdf is not None and len(sdf):
        s = sep_arcsec(ra, dec, sdf.ra.values, sdf.dec.values)
        hits = [f"{m} [{o}] {x:.2f}arcsec" for m, o, x in zip(sdf.main_id, sdf.otype, s) if x <= 30]
        sim = "; ".join(hits) if hits else "none within 30arcsec"
        near2 = [h for h, x in zip(hits, s) if x <= 2.0]
    elif sdf is not None:
        sim = "none within 30arcsec"; near2 = []
    else:
        sim = str(surl); near2 = []
    if sdf is not None: sdf.to_csv(f"{W}/cones/simbad_sid{int(r.sid)}.csv", index=False)
    rows.append(dict(sid=int(r.sid), rank=int(r.rank), ra=ra, dec=dec, simbad=sim,
                     simbad_near2="; ".join(near2), simbad_status=("OK" if sdf is not None else "NOT CHECKED")))
    L(f"sid {int(r.sid)} SIMBAD: {sim[:300]}")
    time.sleep(1)

try:
    ver = open("work/skydex_index/VERSION.txt").read().strip()[:200]
except Exception: ver = "unreadable"
L(f"Skydex index version: {ver}")
sk = []
for r in cap.itertuples():
    out = subprocess.run([sys.executable, "code/skydex/match.py", str(float(r.ra)), str(float(r.dec)), "10"],
                         capture_output=True, text=True, timeout=120)
    txt = (out.stdout + out.stderr).strip().replace("\n", " | ")
    sk.append(dict(sid=int(r.sid), skydex10=txt[:800], skydex_rc=int(out.returncode)))
    L(f"sid {int(r.sid)} skydex rc={out.returncode}: {txt[:300]}")

res = pd.DataFrame(rows).merge(pd.DataFrame(sk), on="sid", how="left")
res.to_csv(f"{W}/known_checks.csv", index=False)
open(f"{W}/known_queries.log", "w").write("\n".join(log))
print("done")
