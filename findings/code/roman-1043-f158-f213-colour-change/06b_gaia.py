import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Gaia DR4 dispositions for capped finalists (adapted from sibling
muse_1043deepvar/06b_gaia.py). TAP gea.esac.esa.int (fallback gaia.aip.de/tap).
Canaries on gaiadr4.vari_rrlyrae + vari_summary must succeed first, else
NOT CHECKED. Per finalist: gaiadr4.gaia_source cone 5 arcsec, PM-propagated
to 2026.87, nearest <=2 arcsec matched; vari_* presence by source_id.
Sequential, 1 request at a time."""
import sys, io, time, warnings, datetime
sys.path.insert(0, "code")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd, requests

W = "work/muse_1043colvar213"
import os as _os; _os.makedirs(f"{W}/cones", exist_ok=True)
HDR = {"User-Agent": "colvar213/1.0"}
TAPS = ["https://gea.esac.esa.int/tap-server/tap", "https://gaia.aip.de/tap"]
log = []
def L(s):
    line = f"{datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\t{s}"; log.append(line); print(line, flush=True)

def tap(q, timeout=120):
    last = None
    for base in TAPS:
        try:
            r = requests.get(base + "/sync", params=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q), headers=HDR, timeout=timeout)
            r.raise_for_status()
            return pd.read_csv(io.StringIO(r.text)), base
        except Exception as e:
            last = e; time.sleep(2)
    raise RuntimeError(repr(last)[:300])

def sep_arcsec(ra1, dec1, ra2, dec2):
    r1, d1, r2, d2 = map(np.radians, (ra1, dec1, ra2, dec2))
    a = np.sin((d2-d1)/2)**2 + np.cos(d1)*np.cos(d2)*np.sin((r2-r1)/2)**2
    return np.degrees(2*np.arcsin(np.sqrt(np.clip(a, 0, 1))))*3600

try:
    df, base = tap("SELECT TOP 3 source_id FROM gaiadr4.vari_rrlyrae")
    L(f"canary vari_rrlyrae TOP3 rows={len(df)} at {base}")
    csid = int(df.source_id.iloc[0])
    df2, _ = tap(f"SELECT source_id, phot_g_mean_mag FROM gaiadr4.gaia_source WHERE source_id = {csid}")
    df3, _ = tap(f"SELECT TOP 1 source_id FROM gaiadr4.vari_summary WHERE source_id = {csid}")
    L(f"canary source {csid}: gaia_source rows={len(df2)} vari_summary rows={len(df3)}")
    CANARY_OK = len(df) > 0 and len(df2) > 0 and len(df3) > 0
except Exception as e:
    L(f"Gaia canary FAIL {e!r:.200}"); CANARY_OK = False

fin = pd.read_csv(f"{W}/finalists_amended.csv"); cap = fin[fin.pixel_cap].copy()
EPOCH = 2026.87
VARI_TABLES = ["vari_summary", "vari_rrlyrae", "vari_cepheid", "vari_eclipsing_binary",
               "vari_long_period_variable", "vari_short_timescale", "vari_unsupervised",
               "vari_flaring_star", "vari_rotation_modulation", "vari_agn", "vari_yso",
               "vari_planetary_transit", "vari_microlensing", "vari_pms_oscillator", "vari_compact_companion"]
rows = []
for r in cap.itertuples():
    ra, dec = float(r.ra), float(r.dec); rec = dict(sid=int(r.sid), rank=int(r.rank))
    if not CANARY_OK:
        rec.update(gaia_status="NOT CHECKED (canary failed)", gaia_source="", gaia_sep="", vari="")
        rows.append(rec); continue
    try:
        q = (f"SELECT source_id, ra, dec, pmra, pmdec, phot_g_mean_mag, ref_epoch FROM gaiadr4.gaia_source "
             f"WHERE DISTANCE({ra:.7f}, {dec:.7f}, ra, dec) < 5./3600.")
        df, base = tap(q)
    except Exception as e:
        rec.update(gaia_status=f"NOT CHECKED ({e!r:.140})", gaia_source="", gaia_sep="", vari=""); rows.append(rec); L(f"sid {int(r.sid)} gaia FAIL {e!r:.160}"); continue
    df.to_csv(f"{W}/cones/gaia_sid{int(r.sid)}.csv", index=False)
    if len(df) == 0:
        rec.update(gaia_status="no DR4 source within 5arcsec (catalogue position)", gaia_source="", gaia_sep="", vari="")
        rows.append(rec); L(f"sid {int(r.sid)} no DR4 source within 5arcsec"); time.sleep(1); continue
    refo = pd.to_numeric(df.ref_epoch, errors="coerce").fillna(2017.5).values if "ref_epoch" in df else np.full(len(df), 2017.5)
    dt = EPOCH - refo
    pra = df.ra.values + (pd.to_numeric(df.pmra, errors="coerce").fillna(0).values * dt / 3.6e6) / np.cos(np.radians(df.dec.values))
    pde = df.dec.values + (pd.to_numeric(df.pmdec, errors="coerce").fillna(0).values * dt / 3.6e6)
    s = sep_arcsec(ra, dec, pra, pde); j = int(np.argmin(s))
    rec.update(gaia_status="ok", gaia_source=str(int(df.source_id.iloc[j])), gaia_sep=f"{s[j]:.2f}")
    hits = []
    if s[j] <= 2.0:
        sid4 = int(df.source_id.iloc[j])
        for tb in VARI_TABLES:
            try:
                vf, _ = tap(f"SELECT TOP 5 * FROM gaiadr4.{tb} WHERE source_id = {sid4}", timeout=90)
                if len(vf):
                    cols = {c: str(vf.iloc[0][c])[:60] for c in vf.columns if c != "source_id"}
                    hits.append(f"{tb}: " + ",".join(f"{k}={v}" for k, v in list(cols.items())[:6]))
                time.sleep(0.5)
            except Exception as e:
                hits.append(f"{tb}: NOT CHECKED ({e!r:.80})")
    rec["vari"] = " | ".join(hits)
    rows.append(rec); L(f"sid {int(r.sid)} DR4 src={rec['gaia_source']} sep={rec['gaia_sep']} vari={rec['vari'][:400]}")
    time.sleep(1)
out = pd.DataFrame(rows); out.to_csv(f"{W}/gaia_checks.csv", index=False)
open(f"{W}/gaia_queries.log", "w").write("\n".join(log))
print(out.to_string() if len(out) else "no capped finalists")
