"""00b Gaia pull v2 (Amendment A1.1, before any flux): clustered cones over
subfields, G<19, retrying the cones that failed in 00_audit. Flux-blind.
Incremental per-cluster CSVs in work/.../gaia_parts/ (resumable)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, io, json, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pandas as pd
from common import gaia_tap

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
W = os.path.join(ROOT, "work", "muse_eclipticbrightflux")
PARTS = os.path.join(W, "gaia_parts"); os.makedirs(PARTS, exist_ok=True)
sf = pd.read_csv(os.path.join(W, "subfields.csv"), dtype={"prog": str})

# chain-cluster subfield centres within 0.8 deg, per program
clusters = []
for prog, d in sf.groupby("prog"):
    cents = []
    for r in d.itertuples():
        hit = None
        for i, c in enumerate(cents):
            sep = np.hypot((r.ra_c - c["ra"]) * np.cos(np.radians(r.dec_c)), r.dec_c - c["dec"])
            if sep < 0.8:
                hit = i; break
        if hit is None:
            cents.append(dict(prog=str(prog), ra=float(r.ra_c), dec=float(r.dec_c), members=[(float(r.ra_c), float(r.dec_c))]))
        else:
            cents[hit]["members"].append((float(r.ra_c), float(r.dec_c)))
    for c in cents:
        ras = np.array([m[0] for m in c["members"]]); decs = np.array([m[1] for m in c["members"]])
        c["ra"] = float(np.mean(ras)); c["dec"] = float(np.mean(decs))
        c["radius"] = float(np.max(np.hypot((ras - c["ra"]) * np.cos(np.radians(c["dec"])), decs - c["dec"]))) + 0.55
        clusters.append(c)
print(f"{len(clusters)} clusters", flush=True)
for i, c in enumerate(clusters):
    print(i, c["prog"], f"centre {c['ra']:.3f},{c['dec']:.3f} r={c['radius']:.2f} nmem={len(c['members'])}", flush=True)

log = [f"# 00b Gaia pull v2 {datetime.date.today().isoformat()} clusters={len(clusters)}"]
frames = []
for i, c in enumerate(clusters):
    part = os.path.join(PARTS, f"cluster_{i:02d}.csv")
    if os.path.exists(part):
        df = pd.read_csv(part, dtype={"prog": str})
        print(f"cluster {i}: cached {len(df)} rows", flush=True)
        if len(df): frames.append(df)
        continue
    q = (f"SELECT source_id, ra, dec, ref_epoch, pmra, pmdec, parallax, bp_rp, "
         f"phot_g_mean_mag, phot_bp_mean_mag, phot_rp_mean_mag, phot_variable_flag, ruwe "
         f"FROM gaiadr4.gaia_source "
         f"WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {c['ra']:.6f}, {c['dec']:.6f}, {c['radius']:.6f})) "
         f"AND phot_g_mean_mag < 19.0")
    log.append(f"# cluster {i} prog={c['prog']} centre=({c['ra']:.6f},{c['dec']:.6f}) r={c['radius']:.4f}\n{q}")
    try:
        t = gaia_tap(q, timeout=300, tries=4, maxrec=200000)
        df = pd.read_csv(io.StringIO(t)) if t.strip() else pd.DataFrame()
        df.to_csv(part, index=False)
        log.append(f"# cluster {i} -> {len(df)} rows")
        print(f"cluster {i}: {len(df)} rows", flush=True)
        if len(df): frames.append(df)
    except Exception as e:  # noqa
        log.append(f"# cluster {i} FAILED {e}")
        print(f"cluster {i} FAILED {e}", flush=True)
open(os.path.join(W, "gaia_query_log2.txt"), "w").write("\n".join(log) + "\n")
if frames:
    g = pd.concat(frames, ignore_index=True).drop_duplicates(subset=["source_id"]).reset_index(drop=True)
else:
    g = pd.DataFrame()
g.to_csv(os.path.join(W, "gaia_all.csv"), index=False)
print("gaia_all unique sources", len(g), "G<13:", int((g.phot_g_mean_mag < 13).sum()) if len(g) else 0, flush=True)
# coverage check: every subfield centre must lie inside some pulled cone (by construction of members)
json.dump(dict(clusters=[{k: v for k, v in c.items() if k != "members"} for c in clusters],
               n_sources=int(len(g))), open(os.path.join(W, "gaia_clusters.json"), "w"), indent=1, default=str)
print("DONE 00b")
