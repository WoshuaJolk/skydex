import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Vetting for prelim outliers: Skydex match (<2as) + SIMBAD TAP cone with must-return canary.
Failures recorded NOT CHECKED with reason (method rules)."""
import json, subprocess, sys, time, numpy as np, pandas as pd, requests

W = "work/muse_kepbrightflux"
outl = pd.read_csv(f"{W}/outliers_prelim.csv") if os.path.exists(f"{W}/outliers_prelim.csv") else pd.DataFrame()
verd = pd.read_csv(f"{W}/repeat_verdicts.csv") if os.path.exists(f"{W}/repeat_verdicts.csv") else pd.DataFrame()

# Skydex index version
ver = "unknown"
try:
    ver = open("work/skydex_index/VERSION.txt").read().strip().splitlines()[0]
except Exception:
    pass

def skydex_hits(ra, dec, rad=2.0):
    try:
        r = subprocess.run([sys.executable, "code/skydex/match.py", str(ra), str(dec), str(rad)],
                           capture_output=True, text=True, timeout=120)
        txt = (r.stdout or "") + (r.stderr or "")
        lines = [ln for ln in txt.splitlines() if ln.strip() and not ln.startswith("skydex commit")]
        return ("MATCH" if len(lines) > 1 else "none"), " | ".join(lines[:3])[:300]
    except Exception as e:
        return "NOT CHECKED", f"{type(e).__name__}: {e}"

def simbad_cone(ra, dec, rad_arcsec=10):
    q = ("SELECT TOP 5 main_id, ra, dec FROM basic "
         f"WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, {rad_arcsec/3600.0})) = 1")
    url = "https://simbad.cds.unistra.fr/simbad/sim-tap/sync"
    r = requests.get(url, params=dict(query=q, format="csv"), timeout=90,
                     headers={"User-Agent": "sky-kepbrightflux/1.0 public-data research"})
    r.raise_for_status()
    lines = [ln for ln in r.text.splitlines() if ln.strip()]
    return lines

# canary: Sirius field must return >=1 row (header + >=1)
canary = "NOT CHECKED"
try:
    lines = simbad_cone(101.287, -16.716, 36)
    canary = "PASS" if len(lines) >= 2 else f"FAIL rows={lines[:2]}"
except Exception as e:
    canary = f"NOT CHECKED {type(e).__name__}: {e}"
print("SIMBAD canary:", canary, flush=True)

rows = []
if len(outl):
    vmap = verd.set_index("source_id")["verdict"].to_dict() if len(verd) and "verdict" in verd else {}
    for _, r in outl.iterrows():
        ra, dec = float(r["ra_prop"]), float(r["dec_prop"])
        sk, sk_txt = skydex_hits(ra, dec, 2.0)
        sb, sb_txt = "NOT CHECKED", "canary failed/not run"
        if canary == "PASS":
            try:
                lines = simbad_cone(ra, dec, 10)
                sb = "MATCH" if len(lines) >= 2 else "none"
                sb_txt = " | ".join(lines[1:4])[:300] if len(lines) > 1 else ""
            except Exception as e:
                sb, sb_txt = "NOT CHECKED", f"{type(e).__name__}: {e}"
        rows.append(dict(source_id=int(r["source_id"]), ra=ra, dec=dec,
                         repeat_verdict=vmap.get(int(r["source_id"]), ""),
                         skydex=sk, skydex_txt=sk_txt, simbad=sb, simbad_txt=sb_txt))
        print(rows[-1], flush=True)
        time.sleep(1)
vet = pd.DataFrame(rows)
vet.to_csv(f"{W}/vet_outliers.csv", index=False)
meta = dict(skydex_version=ver, simbad_canary=canary, n_outliers=int(len(outl)))
json.dump(meta, open(f"{W}/vet_meta.json", "w"), indent=1)
print(meta, flush=True)
