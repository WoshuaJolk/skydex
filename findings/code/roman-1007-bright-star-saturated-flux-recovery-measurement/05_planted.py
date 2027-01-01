import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Planted tests (RULES sec. Planted test), run before any real outlier is
tabled from 04_gates outputs:
 (a) magnitude-offset planting on fit-sample hosts per filter, identical
     gate (incl. per-pointing confirmation simulated by shifting every
     pointing residual by the same delta);
 (b) synthetic-stamp planting through the L2 aperture-growth code
     (growthlib.growth_curve): clean Gaussian must recover input flux
     within 2% at R30; saturated Gaussian (plateau + one-sided bleed
     column) must give F(R30)/Finput < 0.80 and F65/F12 > 1.15."""
import sys, json, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
sys.path.insert(0, "code/muse_1007brightflux")
from growthlib import growth_curve

W = "work/muse_1007brightflux"
S = pd.read_csv(f"{W}/star_filter.csv", dtype={"source_id": np.int64})
fitids = pd.read_csv(f"{W}/fit_ids.csv", dtype={"source_id": np.int64})
ctrl = json.load(open(f"{W}/controls_summary.json"))
PT = pd.read_csv(f"{W}/pointing_table_all.csv", dtype={"source_id": np.int64})

rows = []
for filt, ffit in ctrl["fits"].items():
    sig = ffit["sigma"]; thr = max(0.20, 5 * sig)
    hosts = S[(S.filt == filt) & (S.source_id.isin(set(fitids.loc[fitids.filt == filt, "source_id"]))) & np.isfinite(S.resid_psf) & np.isfinite(S.resid_aper02)].copy()
    pt = PT[PT.filt == filt]
    for delta in (0.0, 0.15, 0.30, 0.60):
        r_psf = hosts.resid_psf.values + delta
        r_ap = hosts.resid_aper02.values + delta
        # per-pointing confirmation under the same shift
        p = pt.copy(); p["r"] = p.resid_psf + delta
        conf = p.groupby("source_id").resid_psf.apply(lambda s: int(((s + delta) >= 0.15).sum())) if len(p) else pd.Series(dtype=int)
        # recompute directly:
        cc = p.groupby("source_id")["r"].apply(lambda s: int((s >= 0.15).sum()))
        nloss = hosts.source_id.map(cc).fillna(0).values
        is_loss = (r_psf >= thr) & (r_ap >= 0.15) & (nloss >= 2)
        rows.append(dict(test="mag_offset", filt=filt, delta=delta, n_hosts=int(len(hosts)),
                         frac_flux_loss=float(np.mean(is_loss)) if len(hosts) else np.nan))
    print(filt, "hosts", len(hosts), "thr", round(thr, 4), flush=True)
plant = pd.DataFrame(rows)
plant.to_csv(f"{W}/planted_magoffset.csv", index=False)

# (b) synthetic stamps
def synth(saturated, total=1.0e6, sigma=1.5, sat_level=None, size=181):
    yy, xx = np.mgrid[0:size, 0:size]; cx = cy = size // 2
    img = np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * sigma ** 2))
    img = img / img.sum() * total + 10.0
    if saturated:
        excess = np.clip(img - sat_level, 0, None)
        img = np.clip(img, None, sat_level)
        # bleed: redistribute clipped excess down the centre column (one-sided)
        col_excess = excess[:, cx].sum() + excess[:, cx - 1].sum() / 2 + excess[:, cx + 1].sum() / 2
        for j in range(1, 80):
            add = col_excess * 0.012 * np.exp(-j / 25.0)
            img[cy + j, cx] += add
            img[cy + j, cx - 1] += add / 2; img[cy + j, cx + 1] += add / 2
    return img, float(cx), float(cy)

RADII = [2, 4, 7.33, 12, 20, 30, 45, 65, 85]
res = {}
for name, sat, level in [("clean", False, None), ("saturated", True, 4000.0)]:
    img, cx, cy = synth(sat, sat_level=level)
    bkg, fluxes, valid = growth_curve(img, cx, cy, RADII, 70, 85)
    f30 = fluxes.get(30.0, np.nan); f65 = fluxes.get(65.0, np.nan); f12 = fluxes.get(12.0, np.nan)
    res[name] = dict(F30_over_input=float(f30 / 1.0e6), F65_F12=float(f65 / f12) if f12 else np.nan,
                     bkg=float(bkg), fluxes={str(k): float(v) for k, v in fluxes.items()})
    print(name, res[name], flush=True)
clean_ok = abs(res["clean"]["F30_over_input"] - 1.0) <= 0.02
sat_ok = res["saturated"]["F30_over_input"] < 0.80 and res["saturated"]["F65_F12"] > 1.15
verdict = dict(mag_offset=plant.to_dict("records"), synthetic=res,
               clean_recovery_within_2pct=bool(clean_ok), saturated_gate_fires=bool(sat_ok),
               SYNTHETIC_PASS=bool(clean_ok and sat_ok))
json.dump(verdict, open(f"{W}/planted_results.json", "w"), indent=1)
lines = ["### planted_magoffset.csv\n" + plant.to_csv(index=False),
         "### planted synthetic-stamp results\n" + json.dumps(res, indent=1),
         f"clean within 2%: {clean_ok}; saturated gate fires: {sat_ok}"]
open(f"{W}/planted_summary.txt", "w").write("\n".join(lines) + "\n")
print(plant.to_string())
print("SYNTHETIC_PASS", clean_ok and sat_ok)
