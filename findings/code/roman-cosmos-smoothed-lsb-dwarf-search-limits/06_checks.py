import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
# Known-object checks (frozen RULES.md): SIMBAD/NED cones ONLY for finalists
# (class D after Amendment-6 + C1 + C5), each service first controlled on
# Abell 3128 600-arcsec cone (wave-6/smoothpfsc 07_checks.py precedent).
# Skydex via match.py on the existing index for all survivors.
# Dedupe (read-only): satclumps real-mode candidates within 60 arcsec exclude;
# voidgal nearest-centre/in-void recorded for context (not exclusion).
import io, time, subprocess, numpy as np, pandas as pd, requests
from scipy.spatial import cKDTree
UA = {"User-Agent": "sky-research-client/1.0 (public-data research; read-only)"}
SIM = "https://simbad.harvard.edu/simbad/sim-tap/sync"; NED = "https://ned.ipac.caltech.edu/tap/sync"
OUT = "work/muse_cosmodwarf"
log = []
def tap(url, q):
    try:
        r = requests.post(url, data=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q), headers=UA, timeout=180)
        if r.status_code != 200 or r.text.lstrip().startswith("<"):
            return None, f"HTTP {r.status_code}"
        t = r.text.strip(); return (pd.read_csv(io.StringIO(t)) if t else pd.DataFrame()), 200
    except Exception as e:
        return None, type(e).__name__ + ": " + str(e)[:120]
def sep_as(ra, dec, a, b):
    return float(np.hypot((a - ra) * np.cos(np.radians(dec)), b - dec) * 3600)
def unit(ra, dec):
    r = np.radians(np.asarray(ra, float)); d = np.radians(np.asarray(dec, float))
    return np.c_[np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)]
controls = {}
for name, url, q in [
    ("SIMBAD", SIM, "SELECT main_id, ra, dec, otype FROM basic WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', 52.7347, -52.4720, 0.1667)) = 1"),
    ("NED", NED, "SELECT prefname, ra, dec, prefphytype FROM NEDTAP.objdir WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', 52.7347, -52.4720, 0.1667)) = 1")]:
    d, st = tap(url, q); time.sleep(0.5)
    ok = d is not None and len(d) > 0
    controls[name] = ok
    log.append(f"{name} control Abell3128 600as cone 2026-12-13: {'OK ' + str(len(d)) + ' rows' if ok else 'FAILED status ' + str(st) + ' -> NOT CHECKED'}")
    print(log[-1], flush=True)
pix = pd.read_csv(f"{OUT}/results/pixel_classifications.csv", dtype={"prog": str})
cand = pix[(pix.class_op == "D") & (pix.C1_pass == True)].copy()
sf_path = f"{OUT}/results/second_filter.csv"
if os.path.exists(sf_path) and len(cand):
    sf = pd.read_csv(sf_path); cand = cand.merge(sf[["sid", "second_sn_max3as", "C5_pass"]], on="sid", how="left")
    cand["C5_pass"] = cand["C5_pass"].fillna(False)
else:
    cand["second_sn_max3as"] = np.nan; cand["C5_pass"] = False
final = cand[cand.C5_pass == True].copy() if len(cand) else cand
log.append(f"finalists (class D final + C1 + C5, pre-stamp-adjudication): {len(final)}; provisional D+C1 (after A6): {len(cand)}")
rows = []
for _, r in final.iterrows():
    rad = max(10.0, float(r.conn_r) if np.isfinite(r.conn_r) else 10.0)
    rec = dict(sid=r.sid, prog="1049", cell=r.cell, ra=float(r.ra), dec=float(r.dec), cone_arcsec=rad,
               nearest_catalogue_sep=float(r.nearest_sep) if "nearest_sep" in r else np.nan,
               coverage_absent=bool(not np.isfinite(r.nearest_sep)) if "nearest_sep" in r else True)
    for name, url, qfmt in [("simbad", SIM, "SELECT TOP 20 main_id, ra, dec, otype FROM basic WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', %.6f, %.6f, %.6f)) = 1"),
                            ("ned", NED, "SELECT TOP 20 prefname, ra, dec, prefphytype FROM NEDTAP.objdir WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', %.6f, %.6f, %.6f)) = 1")]:
        if not controls.get("SIMBAD" if name == "simbad" else "NED"):
            rec[name] = "NOT CHECKED (control failed 2026-12-13)"; rec[name + "_nearest_sep"] = np.nan; continue
        d, st = tap(url, qfmt % (float(r.ra), float(r.dec), rad / 3600)); time.sleep(0.5)
        if d is None:
            rec[name] = f"NOT CHECKED status {st}"; rec[name + "_nearest_sep"] = np.nan
        elif len(d) == 0:
            rec[name] = f"no rows within {rad:.0f}arcsec"; rec[name + "_nearest_sep"] = np.nan
        else:
            idcol = "main_id" if name == "simbad" else "prefname"; tycol = "otype" if name == "simbad" else "prefphytype"
            ss = [sep_as(float(r.ra), float(r.dec), float(a), float(b)) for a, b in zip(d.ra, d.dec)]; j = int(np.argmin(ss))
            rec[name] = f"nearest {d[idcol].iloc[j]} ({d[tycol].iloc[j]}) at {ss[j]:.1f}arcsec; n={len(d)}"
            rec[name + "_nearest_sep"] = float(ss[j])
    rows.append(rec); print(rec, flush=True)
pd.DataFrame(rows).to_csv(f"{OUT}/results/known_checks.csv", index=False)
# satclumps / voidgal dedupe (read-only positions)
def nearest_sep_tree(df_ra, df_dec, ra, dec):
    if len(df_ra) == 0:
        return np.nan
    t = cKDTree(unit(df_ra, df_dec))
    d, j = t.query(unit([ra], [dec])[0])
    return float(2 * np.degrees(np.arcsin(min(1.0, d / 2))) * 3600)
sat = pd.read_csv("work/muse_satclumps/results/candidates_1049.csv")
sat_real = sat[sat["mode"] == "real"].copy() if "mode" in sat.columns else sat
void = pd.read_csv("work/muse_voidgal/centres_1049.csv")
void_full = void[void.void_full == True].copy() if void.void_full.dtype == bool else void[void.void_full.astype(str).str.lower() == "true"].copy()
ded = []
for _, r in final.iterrows():
    ssep = nearest_sep_tree(sat_real.ra.values, sat_real.dec.values, float(r.ra), float(r.dec))
    vsep = nearest_sep_tree(void_full.ra.values, void_full.dec.values, float(r.ra), float(r.dec)) if len(void_full) else np.nan
    ded.append(dict(sid=r.sid, ra=float(r.ra), dec=float(r.dec), satclump_nearest_sep=round(ssep, 1) if np.isfinite(ssep) else np.nan,
                    satclump_duplicate_60as=bool(np.isfinite(ssep) and ssep <= 60),
                    voidgal_nearest_voidcentre_sep=round(vsep, 1) if np.isfinite(vsep) else np.nan,
                    in_void_aperture_240as=bool(np.isfinite(vsep) and vsep <= 240)))
pd.DataFrame(ded).to_csv(f"{OUT}/results/dedupe_finalists.csv", index=False)
log.append(f"satclumps real-mode candidates used for dedupe: {len(sat_real)}; void_full centres: {len(void_full)}")
# survivor-level dedupe counts (60 arcsec)
surv = pd.read_csv(f"{OUT}/results/survivors.csv", dtype={"prog": str}) if os.path.exists(f"{OUT}/results/survivors.csv") else pd.DataFrame()
if len(surv) and len(sat_real):
    t = cKDTree(unit(sat_real.ra.values, sat_real.dec.values))
    dd, _ = t.query(unit(surv.ra.values, surv.dec.values))
    seps = 2 * np.degrees(np.arcsin(np.minimum(1.0, dd / 2))) * 3600
    log.append(f"survivors within 60arcsec of a satclump real candidate: {int((seps <= 60).sum())} of {len(surv)}")
# Skydex index match on all survivors (existing index, no rebuild)
surv_csv = f"{OUT}/results/survivors.csv"
if os.path.exists(surv_csv) and os.path.getsize(surv_csv) > 10:
    res = subprocess.run([".venv/bin/python", "code/skydex/match.py", "--csv", surv_csv,
                          "--ra-col", "ra", "--dec-col", "dec", "--id-col", "sid", "--radius", "60",
                          "--out", f"{OUT}/results/skydex_matches60.csv"],
                         capture_output=True, text=True)
    open(f"{OUT}/results/skydex_match_log.txt", "w").write(res.stdout + res.stderr)
    log.append("Skydex match.py (existing index, radius 60as) on survivors>=6: see skydex_match_log.txt / skydex_matches60.csv")
else:
    log.append("Skydex match.py on survivors: no survivors file / empty -> NOT CHECKED")
open(f"{OUT}/results/known_log.txt", "w").write("\n".join(log))
print("\n".join(log)); print("finalists pre-stamp", len(final))
final.to_csv(f"{OUT}/results/final_candidates_prestamp.csv", index=False)
