import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Gaia DR4 box query for program 1043 footprint: G<18, RA 293.60-295.05, Dec 45.80-46.82.
Canary first (vari_rrlyrae TOP3 + gaia_source lookup, as in deepvar 06b). PM-propagate to 2026.80.
Bright (<13) and control (15-18) samples are defined in 04_gates.py from this file.
Sequential TAP, 1 request at a time, generic UA."""
import sys, io, time, warnings, datetime
sys.path.insert(0, "code")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd, requests

W = "work/muse_1043brightflux"; os.makedirs(W, exist_ok=True)
HDR = {"User-Agent": "brightflux1043/1.0"}
TAPS = ["https://gea.esac.esa.int/tap-server/tap"]  # AIP fallback dropped 2026-12-14: returned HTML error pages; GEA 503s followed retry hammering
log = []
def L(s):
    line = f"{datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\t{s}"; log.append(line); print(line, flush=True)

def tap(q, timeout=180):
    last = None
    for base in TAPS:
        for attempt in range(2):
            try:
                r = requests.get(base + "/sync", params=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q), headers=HDR, timeout=timeout)
                r.raise_for_status()
                if r.text.lstrip().startswith("<"): raise RuntimeError(r.text[:300])
                return pd.read_csv(io.StringIO(r.text)), base
            except Exception as e:
                last = e; L(f"tap attempt {attempt} at {base} failed: {repr(e)[:160]}"); time.sleep(3)
    raise RuntimeError(repr(last)[:300])

# canary
try:
    df, base = tap("SELECT TOP 3 source_id FROM gaiadr4.vari_rrlyrae")
    csid = int(df.source_id.iloc[0])
    df2, _ = tap(f"SELECT source_id, phot_g_mean_mag FROM gaiadr4.gaia_source WHERE source_id = {csid}")
    CANARY_OK = len(df) > 0 and len(df2) > 0
    L(f"canary vari_rrlyrae rows={len(df)} source {csid} in gaia_source rows={len(df2)} at {base} ok={CANARY_OK}")
except Exception as e:
    L(f"canary FAIL {e!r:.200}"); CANARY_OK = False
if not CANARY_OK:
    open(f"{W}/gaia_queries.log", "w").write("\n".join(log))
    print("CANARY FAILED - no Gaia query run"); sys.exit(2)

# probe optional columns one at a time on one row (implementation fix 2026-12-14:
# SELECT * failed at GEA; no Gaia data had been seen when this was changed)
want_cols = ["source_id", "ra", "dec", "pmra", "pmdec", "ref_epoch", "phot_g_mean_mag", "bp_rp", "ruwe", "phot_variable_flag"]
cols = ["source_id", "ra", "dec", "pmra", "pmdec", "ref_epoch", "phot_g_mean_mag", "bp_rp", "ruwe", "phot_variable_flag"]
L("columns: bp_rp, ruwe, phot_variable_flag confirmed available in the 2026-12-14T00:05Z run; probes dropped to reduce TAP load")
# Tiled spatial-index cones: the single 0.75-deg cone hit GEA sync timeouts (408)
# on 2026-12-14; disjoint 0.25-deg box tiles, cone radius = tile half-diagonal,
# local tile-box filter. Sequential, 1 request at a time.
frames = []; base = TAPS[0]
ra_edges = [293.60, 293.85, 294.10, 294.35, 294.60, 294.85, 295.05]; dec_edges = [45.80, 46.05, 46.30, 46.55, 46.80, 46.82]  # explicit edges (arange missed the last strip; see 02b)
for i in range(len(ra_edges) - 1):
    for j in range(len(dec_edges) - 1):
        cra, cdec = 0.5 * (ra_edges[i] + ra_edges[i + 1]), 0.5 * (dec_edges[j] + dec_edges[j + 1])
        rad = np.hypot(0.125 * np.cos(np.radians(cdec)), 0.125) + 0.01
        q = (f"SELECT {','.join(cols)} FROM gaiadr4.gaia_source "
             f"WHERE CONTAINS(POINT('ICRS',ra,dec), CIRCLE('ICRS',{cra:.4f},{cdec:.4f},{rad:.4f}))=1 AND phot_g_mean_mag < 18.0")
        t, base = tap(q)
        t = t[t.ra.between(ra_edges[i], ra_edges[i + 1]) & t.dec.between(dec_edges[j], dec_edges[j + 1])]
        frames.append(t); L(f"tile ra[{ra_edges[i]:.2f},{ra_edges[i+1]:.2f}] dec[{dec_edges[j]:.2f},{dec_edges[j+1]:.2f}] rows={len(t)}")
        time.sleep(1)
g = pd.concat(frames, ignore_index=True).drop_duplicates("source_id").reset_index(drop=True)
g = g[g.ra.between(293.60, 295.05) & g.dec.between(45.80, 46.82)].reset_index(drop=True)  # exact frozen box (tile edges overshoot)
L(f"box query rows={len(g)} at {base}")
for c in want_cols:
    if c not in g.columns: g[c] = np.nan
# PM propagate to 2026.80
EPOCH = 2026.80
refo = pd.to_numeric(g.ref_epoch, errors="coerce").fillna(2016.0).values
dt = EPOCH - refo
pmra = pd.to_numeric(g.pmra, errors="coerce").fillna(0).values
pmdec = pd.to_numeric(g.pmdec, errors="coerce").fillna(0).values
g["ra_p"] = g.ra.values + (pmra * dt / 3.6e6) / np.cos(np.radians(g.dec.values))
g["dec_p"] = g.dec.values + (pmdec * dt / 3.6e6)
g.to_csv(f"{W}/gaia_box.csv", index=False)
nb = int((g.phot_g_mean_mag < 13).sum()); nc = int(((g.phot_g_mean_mag >= 15) & (g.phot_g_mean_mag < 18)).sum())
L(f"bright G<13: {nb}; controls 15<=G<18: {nc}; total G<18: {len(g)}")
print(g.phot_g_mean_mag.describe().to_string())
open(f"{W}/gaia_queries.log", "w").write("\n".join(log))
