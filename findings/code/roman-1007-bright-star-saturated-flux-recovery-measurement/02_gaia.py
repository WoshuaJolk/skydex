import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Gaia DR4 box query for the program-1007 footprint: G<18,
RA 293.55-295.30, Dec 45.80-46.90. Canary first (vari_rrlyrae TOP3 +
gaia_source lookup, sibling pattern). PM-propagate to 2026.87.
Sequential TAP, 1 request at a time, generic UA. Exit 2 if canary fails
(Gaia NOT CHECKED recorded in the log; no sample is invented)."""
import sys, io, time, warnings, datetime
warnings.simplefilter("ignore")
import numpy as np, pandas as pd, requests

W = "work/muse_1007brightflux"; os.makedirs(W, exist_ok=True)
HDR = {"User-Agent": "brightflux1007/1.0"}
TAPS = ["https://gea.esac.esa.int/tap-server/tap", "https://gaia.aip.de/tap"]
log = []
def L(s):
    line = f"{datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\t{s}"; log.append(line); print(line, flush=True)
    open(f"{W}/gaia_queries.log", "w").write("\n".join(log) + "\n")

def tap(q, timeout=240):
    # ESA TAP is intermittently 503 under load (2026-12-13); retry with backoff.
    # The AIP fallback returned an HTML landing page for GET /sync in tests and
    # is kept only as a last resort after ESA retries.
    last = None
    plan = [(TAPS[0], 8), (TAPS[1], 1)]
    for base, nattempt in plan:
        for att in range(nattempt):
            try:
                r = requests.get(base + "/sync", params=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q), headers=HDR, timeout=timeout)
                if r.status_code != 200 or r.text.lstrip().startswith("<"):
                    raise RuntimeError(f"http {r.status_code} {r.text[:120]!r}")
                return pd.read_csv(io.StringIO(r.text)), base
            except Exception as e:
                last = e; L(f"tap try {base} att{att} fail {e!r:.160}")
                time.sleep(min(5 + 5 * att, 30))
    raise RuntimeError(repr(last)[:300])

CANARY_OK = False
try:
    df, base = tap("SELECT TOP 3 source_id FROM gaiadr4.vari_rrlyrae")
    csid = int(df.source_id.iloc[0])
    df2, _ = tap(f"SELECT source_id, phot_g_mean_mag FROM gaiadr4.gaia_source WHERE source_id = {csid}")
    CANARY_OK = len(df) > 0 and len(df2) > 0
    L(f"canary vari_rrlyrae rows={len(df)} source {csid} in gaia_source rows={len(df2)} at {base} ok={CANARY_OK}")
except Exception as e:
    L(f"canary FAIL {e!r:.200}")
if not CANARY_OK:
    L("CANARY FAILED - no science query run; Gaia NOT CHECKED")
    sys.exit(2)

probe, _ = tap(f"SELECT TOP 1 * FROM gaiadr4.gaia_source WHERE source_id = {csid}")
have = set(probe.columns)
want = ["source_id", "ra", "dec", "pmra", "pmdec", "ref_epoch", "phot_g_mean_mag",
        "phot_bp_mean_mag", "phot_rp_mean_mag", "bp_rp", "ruwe", "phot_variable_flag"]
cols = [c for c in want if c in have]
L(f"columns available: {cols}")
q = (f"SELECT {','.join(cols)} FROM gaiadr4.gaia_source "
     f"WHERE ra BETWEEN 293.55 AND 295.30 AND dec BETWEEN 45.80 AND 46.90 AND phot_g_mean_mag < 18.0")
g, base = tap(q, timeout=600)
L(f"box query rows={len(g)} at {base}")
for c in want:
    if c not in g.columns: g[c] = np.nan
if not np.isfinite(g.bp_rp).any():
    g["bp_rp"] = pd.to_numeric(g.phot_bp_mean_mag, errors="coerce") - pd.to_numeric(g.phot_rp_mean_mag, errors="coerce")
EPOCH = 2026.87
refo = pd.to_numeric(g.ref_epoch, errors="coerce").fillna(2017.5).values
dt = EPOCH - refo
pmra = pd.to_numeric(g.pmra, errors="coerce").fillna(0).values
pmdec = pd.to_numeric(g.pmdec, errors="coerce").fillna(0).values
g["ra_p"] = g.ra.values + (pmra * dt / 3.6e6) / np.cos(np.radians(g.dec.values))
g["dec_p"] = g.dec.values + (pmdec * dt / 3.6e6)
g.to_csv(f"{W}/gaia_box.csv", index=False)
nb = int((g.phot_g_mean_mag < 13).sum()); nc = int(((g.phot_g_mean_mag >= 15) & (g.phot_g_mean_mag < 18)).sum())
L(f"bright G<13: {nb}; controls 15<=G<18: {nc}; total G<18: {len(g)}")
print(g.phot_g_mean_mag.describe().to_string())
# vari_summary canary-gated flag lookup for bright sample only (by source_id chunk)
try:
    ids = g.loc[g.phot_g_mean_mag < 18, "source_id"].astype(np.int64).tolist()
    vari_ids = set()
    for i in range(0, len(ids), 5000):
        chunk = ids[i:i+5000]
        vv, _ = tap("SELECT source_id FROM gaiadr4.vari_summary WHERE source_id IN (" + ",".join(str(x) for x in chunk) + ")", timeout=300)
        vari_ids.update(vv.source_id.astype(np.int64).tolist())
    g["in_vari_summary"] = g.source_id.astype(np.int64).isin(vari_ids)
    g.to_csv(f"{W}/gaia_box.csv", index=False)
    L(f"vari_summary lookup: {len(vari_ids)} of {len(ids)} G<18 stars present")
except Exception as e:
    L(f"vari_summary lookup FAIL {e!r:.200} (NOT CHECKED)")
print("done")
