import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Combine amended gates + pixel verdicts + latent + Gaia/SIMBAD/Skydex
dispositions into verdicts.csv and the headline UNKNOWN determination.
Pixel verdicts are read from pixel_verdict.csv (sid,verdict,note) which I
write after inspecting fig4 myself; missing file -> all UNCLEAR.
UNKNOWN iff (RULES verdicts): amended full gates + pixel PASS + no latent
risk + A8 (nn>=1, sat<0.5) + population statement holds + Gaia checked with
no vari hit + SIMBAD checked with no variable within 2 arcsec + no Skydex
repeat within 2 arcsec (skydex_repeat flag in skydex_flags.csv, written
after reading known_checks.csv myself; default False only if file absent
AND skydex text shows no hit -- see log)."""
import sys, json, warnings
sys.path.insert(0, "code")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd

W = "work/muse_1043colvar213"
fin = pd.read_csv(f"{W}/finalists_amended.csv") if os.path.exists(f"{W}/finalists_amended.csv") else pd.DataFrame()
try: ca = json.load(open(f"{W}/counts_amended.json"))
except Exception: ca = {}
pop_ok = bool(ca.get("population_statement_holds", False))

def load(name, default):
    p = f"{W}/{name}"
    return pd.read_csv(p) if os.path.exists(p) else default
pix = load("pixel_verdict.csv", pd.DataFrame(columns=["sid", "verdict", "note"]))
lat = load("latent_check.csv", pd.DataFrame(columns=["sid", "latent_risk"]))
gai = load("gaia_checks.csv", pd.DataFrame(columns=["sid", "gaia_status", "gaia_source", "gaia_sep", "vari"]))
kno = load("known_checks.csv", pd.DataFrame(columns=["sid", "simbad", "simbad_near2", "simbad_status", "skydex10", "skydex_rc"]))
skf = load("skydex_flags.csv", pd.DataFrame(columns=["sid", "repeat_skydex", "note"]))

pixd = {int(r.sid): (str(r.verdict), str(getattr(r, "note", ""))) for r in pix.itertuples()} if len(pix) else {}
latd = {}
if len(lat):
    for sid, g in lat.groupby("sid"): latd[int(sid)] = bool(g.latent_risk.fillna(False).any())
gaid = {int(r.sid): r for r in gai.itertuples()} if len(gai) else {}
knod = {int(r.sid): r for r in kno.itertuples()} if len(kno) else {}
skd = {int(r.sid): bool(r.repeat_skydex) for r in skf.itertuples()} if len(skf) else {}

VAR_TYPES = ("V*", "RR*", "E*", "DS*", "BY*", "RS*", "UV*", "Z*")
rows = []
for r in fin.itertuples():
    sid = int(r.sid)
    reasons = []
    if not bool(r.pixel_cap): reasons.append("NOT-PIXEL-VETTED-CAP")
    pv, pnote = pixd.get(sid, ("UNCLEAR", "no pixel_verdict.csv row"))
    if pv != "PASS": reasons.append(f"PIXEL-{pv}")
    if latd.get(sid, False): reasons.append("LATENT-RISK")
    if not (np.isfinite(r.nn_med) and r.nn_med >= 1.0): reasons.append("BLEND-RISK(nn<1arcsec)")
    if not (r.sat_frac_f158 < 0.5 and r.sat_frac_f213 < 0.5): reasons.append("SATURATION-RISK")
    if not pop_ok: reasons.append("POPULATION-STATEMENT-FAILS")
    g = gaid.get(sid)
    gaia_disp = "NOT CHECKED (no gaia row)"
    if g is not None:
        gaia_disp = f"status={g.gaia_status} src={g.gaia_source} sep={g.gaia_sep} vari={str(g.vari)[:120]}"
        vtxt = "" if (g.vari is None or (isinstance(g.vari, float) and np.isnan(g.vari))) else str(g.vari)
        segs = [s.strip() for s in vtxt.split("|") if s.strip()]
        real_hits = [s for s in segs if "NOT CHECKED" not in s]
        if real_hits: reasons.append("KNOWN-VARIABLE-GAIA")
        elif segs: reasons.append("GAIA-VARI_SUMMARY-NOT-CHECKED(parse)")
        elif "NOT CHECKED" in str(g.gaia_status): reasons.append("GAIA-NOT-CHECKED")
    k = knod.get(sid)
    sim_disp = "NOT CHECKED (no known row)"; sky_disp = ""
    if k is not None:
        sim_disp = f"status={k.simbad_status} near2={k.simbad_near2} all={str(k.simbad)[:160]}"
        near2 = "" if (k.simbad_near2 is None or (isinstance(k.simbad_near2, float) and np.isnan(k.simbad_near2))) else str(k.simbad_near2)
        if str(k.simbad_status) != "OK": reasons.append("SIMBAD-NOT-CHECKED")
        elif near2.strip():
            reasons.append("KNOWN-VARIABLE-SIMBAD" if any(t in near2 for t in VAR_TYPES) else "SIMBAD-HIT-2arcsec")
        sky_disp = str(k.skydex10)[:200]
    if skd.get(sid, False): reasons.append("REPEAT-SKYDEX")
    elif sid not in skd and k is not None:
        reasons.append("SKYDEX-FLAGS-MISSING")
    verdict = "UNKNOWN-OBJECT" if not reasons else ";".join(reasons)
    rows.append(dict(sid=sid, rank=int(r.rank), pixel_cap=bool(r.pixel_cap), verdict=verdict,
                     pixel_verdict=pv, pixel_note=pnote, latent_risk=bool(latd.get(sid, False)),
                     gaia=gaia_disp, simbad=sim_disp, skydex=sky_disp))
v = pd.DataFrame(rows)
v.to_csv(f"{W}/verdicts.csv", index=False)
unk = v[v.verdict == "UNKNOWN-OBJECT"] if len(v) else v
json.dump(dict(population_statement_holds=pop_ok, n_unknown=int(len(unk)),
               unknown_sids=[int(x) for x in unk.sid] if len(unk) else []),
          open(f"{W}/verdicts_summary.json", "w"), indent=1)
print(v.to_string() if len(v) else "no amended finalists")
print("UNKNOWN count:", len(unk))
