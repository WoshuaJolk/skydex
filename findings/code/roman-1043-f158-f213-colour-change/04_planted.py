import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Planted colour-step test (RULES.md, frozen; Amendment 1 amended gates):
300 quiet parent hosts (deterministic stride over sid-sorted A1-nonpassers,
seed 213), F213 fluxes in the host's second-half epochs multiplied to step
the colour by +/-Delta, Delta in {0.10,0.20,0.40} mag, 6 cells x 50 hosts.
Epochs/colours/errors recomputed from planted fluxes; identical amended
gate function (A1-A5+A9 primary, +A6+A7 secondary)."""
import sys, json, warnings
sys.path.insert(0, "code"); sys.path.insert(0, "code/muse_1043colvar213")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
from colvarlib import compute_epochs, epoch_colours, evaluate_gates, split_half_colours, source_repeat_floor, mag_of

W = "work/muse_1043colvar213"
parent = pd.read_csv(f"{W}/parent.csv", index_col=0)
am = pd.read_csv(f"{W}/amended_stats.csv")
floors = json.load(open(f"{W}/floors.json"))
sysb = json.load(open(f"{W}/sysfloor.json"))["bins"]
det = pd.read_parquet(f"{W}/clusters.parquet")
detp = det[det.sid.isin(parent.index)]
det_by_sid = {sid: g for sid, g in detp.groupby("sid")}

def sys_lookup(mag, kind="sigma_C"):
    for b in sysb:
        if b["lo"] <= mag < b["hi"]: return float(b[kind])
    c = np.array([0.5 * (b["lo"] + b["hi"]) for b in sysb]); v = np.array([b[kind] for b in sysb])
    return float(v[int(np.argmin(np.abs(c - mag)))])

quiet = np.sort(am[(am.A1.fillna(False) == False)].sid.values)
n = len(quiet); step = max(1, n // 300); off = 213 % step
hosts = quiet[off::step][:300]
print("quiet", n, "step", step, "off", off, "hosts", len(hosts), flush=True)
CELLS = [(0.10, 1), (0.10, -1), (0.20, 1), (0.20, -1), (0.40, 1), (0.40, -1)]
rows = []
for i, sid in enumerate(hosts):
    delta, sign = CELLS[i % 6]
    sub0 = det_by_sid.get(int(sid))
    if sub0 is None or len(sub0) == 0: continue
    # host median mags (unplanted) for tier + floors
    medmag0 = {f: float(mag_of([sub0[sub0.filt == f].psf_flux.median()])[0]) for f in ("f158", "f213")}
    dates_sorted = np.sort(sub0.date.unique())
    med_date = dates_sorted[len(dates_sorted) // 2]
    sub = sub0.copy()
    # colour step: C = m158 - m213; to step C by sign*delta in 2nd half, shift m213 by -sign*delta
    dm213 = -sign * delta
    fac = 10 ** (-0.4 * dm213)
    m = (sub.filt == "f213") & (sub.date >= med_date)
    sub.loc[m, "psf_flux"] = sub.loc[m, "psf_flux"] * fac
    sub.loc[m, "psf_flux_err"] = sub.loc[m, "psf_flux_err"] * fac
    sub.loc[m, "aper02_flux"] = sub.loc[m, "aper02_flux"] * fac
    sub.loc[m, "aper02_flux_err"] = sub.loc[m, "aper02_flux_err"] * fac
    medmag = {f: float(mag_of([sub[sub.filt == f].psf_flux.median()])[0]) for f in ("f158", "f213")}
    ep = compute_epochs(sub)
    ec = epoch_colours(ep, floors, medmag)
    if len(ec) < 5: continue
    ec = ec.sort_values("date").reset_index(drop=True)
    meanmag = 0.5 * (medmag["f158"] + medmag["f213"])
    sC2 = np.sqrt(ec.sigma_C.values ** 2 + sys_lookup(meanmag, "sigma_C") ** 2)
    sCa2 = np.sqrt(ec.sigma_Ca.values ** 2 + sys_lookup(meanmag, "sigma_Ca") ** 2)
    ssrc = source_repeat_floor(sub)
    Co, Ce = split_half_colours(sub, list(ec.date.values))
    ev = evaluate_gates(ec.C.values, sC2, ec.Ca.values, sCa2, sigma_csrc=ssrc, C_odd=Co, C_even=Ce)
    C = ec.C.values
    keep = np.array([j for j in range(len(C)) if j not in (int(np.argmax(C)), int(np.argmin(C)))])
    D2 = float(C[keep].max() - C[keep].min())
    jmax = keep[int(np.argmax(C[keep]))]; jmin = keep[int(np.argmin(C[keep]))]
    sigD2 = float(np.hypot(sC2[jmax], sC2[jmin]))
    A9 = bool(D2 >= 0.15 and D2 >= 5 * sigD2)
    tier = "bright(<20)" if meanmag < 20 else ("mid(20-22)" if meanmag < 22 else "faint(>=22)")
    rows.append(dict(sid=int(sid), cell=i % 6, delta=delta, sign=sign, meanmag=meanmag, tier=tier,
                     n_epochs=len(ec), D=ev.get("D", np.nan), D2=D2,
                     A1=ev.get("A1", False), A2=ev.get("A2", False), A3=ev.get("A3", False),
                     A4=ev.get("A4", False), A5=ev.get("A5", False), A6=ev.get("A6", False),
                     A7=ev.get("A7", False), A9=A9))
    rows[-1]["pass_primary"] = bool(rows[-1]["A1"] and rows[-1]["A2"] and rows[-1]["A3"] and rows[-1]["A4"] and rows[-1]["A5"] and A9)
    rows[-1]["pass_secondary"] = bool(rows[-1]["pass_primary"] and rows[-1]["A6"] and rows[-1]["A7"])

res = pd.DataFrame(rows)
res.to_csv(f"{W}/planted_results.csv", index=False)
lines = [f"Planted colour-step test: {len(res)} injections on quiet hosts (seed 213 stride), cells |Delta| x sign.",
         "Primary recovery = amended A1-A5+A9. Secondary = +A6+A7."]
for (d, s), g in res.groupby(["delta", "sign"]):
    lines.append(f"Delta={d:.2f} sign={s:+d}: n={len(g)} primary={g.pass_primary.mean():.2f} secondary={g.pass_secondary.mean():.2f} median D={g.D.median():.3f}")
for t, g in res.groupby("tier"):
    lines.append(f"tier {t}: n={len(g)} primary={g.pass_primary.mean():.2f} secondary={g.pass_secondary.mean():.2f}")
lines.append(f"overall primary={res.pass_primary.mean():.3f} secondary={res.pass_secondary.mean():.3f}")
txt = "\n".join(lines)
open(f"{W}/planted_summary.txt", "w").write(txt + "\n")
print(txt, flush=True)
