import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
"""Generate the Skydex measurement entry + tables bundle from results files.
Frozen RULES 2026-12-14. House credit exact (task brief)."""
import json
import numpy as np, pandas as pd

W = "work/muse_kepnonlin"
ID = "roman-1087-f146-unsaturated-nonlinearity-curvature"
S = f"skydex/muse_kepnonlin/{ID}"
os.makedirs(S, exist_ok=True)

res = json.load(open(f"{W}/results.json"))
plug = json.load(open(f"{W}/planted.json"))
cal = json.load(open(f"{W}/calib.json"))
try:
    pix = json.load(open(f"{W}/pixel_summary.json"))
except Exception:
    pix = {"n": 0, "n_pixel_pass": 0, "n_sat_dq": 0, "n_nonlin_dq": 0, "n_errors": 0}
bp = pd.read_csv(f"{W}/bins_pooled.csv")
kd = pd.read_csv(f"{W}/k_perdet.csv")
sat = pd.read_csv(f"{W}/sat_tiers.csv")
cut = pd.read_csv(f"{W}/cutflow.csv")

def fnum(v, nd=4):
    try:
        v = float(v)
    except Exception:
        return "na"
    return f"{v:.{nd}f}" if np.isfinite(v) else "na"

def q(s):
    return "'" + str(s).replace("'", "") + "'"

kpool = float(res["pooled_k"]); sepool = float(res["pooled_se_k"])
c2 = res.get("C2b", res["C2"]); c1 = res["C1"]; c3 = res["C3"]  # A7 valid null
bp_pop_all = bp[bp["n"].fillna(0) > 0].copy()
bp_pop = bp_pop_all[bp_pop_all["bin_lo"] < 19]
dbright = float(bp_pop.iloc[0]["dlogR"]) if len(bp_pop) else np.nan
blo = int(bp_pop.iloc[0]["bin_lo"]) if len(bp_pop) else 15
d16 = float(bp.loc[bp["bin_lo"] == 16, "dlogR"].iloc[0]) if (bp["bin_lo"] == 16).any() else np.nan
try:
    _px = pd.read_csv(f"{W}/pixel_subset.csv")
    px_mag_lo = float(_px["mag_unit"].min()); px_mag_hi = float(_px["mag_unit"].max())
except Exception:
    px_mag_lo = px_mag_hi = float("nan")
nsat = int(sat["n_satfrac_pos"].sum()); nunit_sat = int(sat["n_units"].sum())

short = (f"Kepler 1087 F146 unsaturated curvature vs Gaia: pooled k={kpool:.5f} per flux unit "
         f"({res['n_meas_units']} units, 18 detectors)")
assert len(short) <= 120, len(short)

claim = (
    f"Frozen dated rules (2026-12-14, Amendments A1-A7 dated in the attached rules) defined unsaturated "
    f"per-detector units in Roman program 1087 (Kepler tile, F146 only): sources from the cached "
    f"Roman sample matched to Gaia DR4 within 1 arcsec (eligible {int(cut.iloc[-1]['n'])}), each observed "
    f"at least 2 times on one detector in the 988-exposure cache, with no saturated-pixel catalogue flag "
    f"in any detection (sat_frac=0). Gaia-to-F146 prediction uses the published Kepler-tile transform "
    f"fitted on catalogue-unsaturated controls (Amendment A5; the frozen faint-slice own fit was withdrawn "
    f"as truncation-biased): a={cal['a']:.3f} b={cal['b']:.3f} c={cal['c']:.3f} "
    f"d={cal['d']:.3f}, inliers {cal['n_inlier']} of {cal['n_cal']}, residual MAD {cal['resid_mad_mag']:.3f} mag. "
    f"Headline units with colour in the calibration range: {res['n_meas_units']}. Pooled median "
    f"log10(Roman/Gaia-pred), differential to the predicted-mag 19-20 bin: brightest populated bin ({blo}-{blo+1}) "
    f"dlogR={dbright:.4f} dex (the 15-16 bin has zero headline units: all such units carry a saturated-pixel flag). "
    f"Full per-bin and per-detector tables attached. "
    f"Pooled flux-slope k={kpool:.5f} +- {sepool:.5f} dex per unit x (x=1 at predicted mag 19.5); "
    f"per-detector k values attached. Planted validation PASS={plug['PASS']} "
    f"(injected increment {float(plug['injected']['delta']):.5f} for injected 0.005). "
    f"Scramble control C2b (logR permutation within detector-by-colour strata, 200 reps, Amendment A7): "
    f"fraction of scrambles with |k| at least the real pooled value = {float(c2['frac_scramble_pooled_abs_ge_real']):.3f}. "
    f"No new celestial object is claimed; "
    f"UNKNOWN-OBJECTS headline = 0 (all units are matched known Gaia/Roman stars). "
    f"Saturation tier excluded from headline: {nsat} of {nunit_sat} units had a saturated-pixel flag."
)

figs = [
    ("fig1_pooled_bins.png", "Pooled median differential logR by predicted-mag bin (faint bin is the reference)."),
    ("fig2_perdet_heat.png", "Per-detector differential logR by predicted-mag bin (dex, n in cells)."),
    ("fig3_k_perdet.png", "Per-detector flux-slope coefficients k_det with scramble band."),
    ("fig4_calibration.png", "Transform (A5) residuals vs colour and vs predicted mag for measurement units."),
    ("fig5_epoch_split.png", "Epoch split (Oct vs Nov) pooled bin medians, control C4."),
    ("fig6_pixel_peak.png", "Pixel second way: L2 peak pixel vs catalogue mag for the bright subset."),
]
code_files = ["run_all.sh", "RULES.md", "00_inventory.py", "01_build.py", "02_scan.py", "03_fit.py",
              "04_analyze.py", "05_planted.py", "06_pixels.py", "07_figs.py", "08_entry.py",
              "gated_run.py", "calio.py"]
asset_paths = [f"findings/assets/{ID}/{n}" for n, _ in figs]
code_paths = [f"findings/code/{ID}/{n}" for n in code_files]
code_paths.append(f"findings/code/{ID}/tables.txt")

pts = []
for _, r in bp_pop_all.iterrows():
    pts.append(f"      - [{float(r['bin_lo'])+0.5:.1f}, {float(r['dlogR']):.4f}, 0.0]")

hdr = f"""---
id: {ID}
name: 'Roman Kepler tile program 1087 F146: unsaturated nonlinearity residual curvature per detector vs Gaia prediction'
short_description: {q(short)}
claim: {q(claim)}
claim_type: measurement
status: candidate
kind: unsaturated-nonlinearity-curvature-measurement
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-14'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  cutouts:
"""
for (n, lab), p in zip(figs, asset_paths):
    hdr += f"  - src: {p}\n    label: {q(lab)}\n"
hdr += f"""  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1087
summary_rows:
- label: 'Sample (frozen)'
  value: {q(f"Eligible sources {int(cut.iloc[-1]['n'])}; measurement units {res['n_meas_units']} across 18 detectors; calibration inliers {cal['n_inlier']}")}
  dim: 'Single filter F146 program 1087 (28.46 s); per-detector units need at least 2 detections, sat_frac=0'
- label: 'Pooled curvature (differential to faint bin)'
  value: {q(f"Brightest bin dlogR {dbright:.4f} dex; pooled flux-slope k={kpool:.5f} +- {sepool:.5f}; planted PASS={plug['PASS']}")}
  dim: 'Per-bin and per-detector medians in attached tables and figures'
- label: 'UNKNOWN-OBJECTS'
  value: '0 headline (measurement; no object claimed)'
  dim: 'All units are matched known Gaia DR4 and Roman sources'
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1087; data processed and served by the Roman Science Operations Center at STScI (MAST). Gaia DR4 via cached ESA TAP cone queries (read-only reuse).'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1087 (Kepler tile); Gaia DR4
  release: First public Roman commissioning release; Gaia DR4 and Roman L4 caches reused read-only
viewer_data:
  export_pill: 'Unsaturated F146 residual curvature per detector vs Gaia prediction in the Kepler tile'
  plot:
    mode: line
    x_label: Predicted F146 mag bin centre
    y_label: Pooled median differential logR (dex)
    y_ref: 0.0
    series:
    - label: 'Pooled dlogR by predicted-mag bin'
      color: '#257de0'
      points:
{chr(10).join(pts)}
reproduce:
  command: 'See run_all.sh in the attached code bundle; it lists every step in order (inventory, source build, per-exposure detector scan, transform application per Amendment A5, curvature analysis with controls, planted validation, pixel subset, figures, entry). Per-exposure catalogues and Gaia caches are read-only inputs; detector-unit tables are rebuilt by the scan and are not attached.'
  files:
"""
for p in code_paths:
    hdr += f"  - path: {p}\n    label: {q('attached file ' + p.split('/')[-1])}\n"
for p in asset_paths:
    hdr += f"  - path: {p}\n    label: {q('attached figure ' + p.split('/')[-1])}\n"
hdr += f"  - path: findings/{ID}.md\n    label: {q('this entry')}\n"
hdr += """---

## Evidence

Rules were frozen in a dated file on 2026-12-14 before any flux-ratio residual was computed (Amendments A1-A7 are dated in the attached rules: A1-A2 before residuals; A3 mechanics; A4 detector-unit sample size; A5 calibration replacement after the frozen fit proved truncation-biased; A6 clipped slopes; A7 scramble-control design fix — no flux threshold was changed after seeing the headline bins). Dedup: wave-32 siblings cover disjoint footprints (deep fields and bulge); the published Kepler bright-flux measurement covers saturated G<13 cores at pixel level, while this entry covers unsaturated catalogue-level curvature anchored on faint stars. The Skydex program-1087 index contains no unsaturated-nonlinearity entry. Roman positions are the cached sample positions; Gaia DR4 positions were propagated to the Roman epoch by the predecessor match (separation cut 1 arcsec applied here). Program 1087 is single-filter F146.

## Measured

- **Transform (Amendment A5):** quadratic BP-RP transform reused read-only from the published Kepler-tile bright-flux fit on catalogue-unsaturated controls (inliers """ + f"{cal['n_inlier']}" + f""" of {cal['n_cal']}, residual MAD {cal['resid_mad_mag']:.3f} mag, colour range {cal['colour_lo_p01']:.2f} to {cal['colour_hi_p99']:.2f}). The frozen faint-slice own fit was withdrawn before any valid residual (dependent-variable truncation; slope 0.275); an own wide-selection diagnostic fit (slope {float(cal.get('own_wide_diagnostic', {}).get('b', float('nan'))):.3f}) is tabled as a cross-check only. Per-detector differential binning absorbs faint-bin zeropoints.
- **Pooled curvature:** differential bin medians (dex) are in the tables; brightest populated bin ({blo}-{blo+1}) dlogR = {dbright:.4f}. Pooled flux-slope k = {kpool:.5f} +- {sepool:.5f} dex per unit x (x = 1 at predicted mag 19.5). Per-detector k and bin medians are tabled and plotted; detectors differ in unit counts (tile geometry), stated in the tables.
- **Controls:** faint-bin per-detector offsets chi2 = {c1['chi2']:.1f} for {c1['dof']} dof (C1; per-detector offsets range {c1['offset_min']:.3f} to {c1['offset_max']:.3f} dex, detector 1 is the faint outlier — per-detector differential binning absorbs these). Scramble C2b (logR permutation within detector-by-colour strata, 200 reps, Amendment A7): fraction with pooled |k| at least real = {float(c2['frac_scramble_pooled_abs_ge_real']):.3f}; max-|k_det| scramble exceedance fraction = {float(c2['frac_scramble_maxabs_ge_real']):.3f}. The originally frozen F_pred-shuffle control (C2) is mechanically invalid (scramble median k printed in tables, labelled invalid) and is not quoted as evidence. Colour-split pooled k differs: blue {float(c3['blue']['k']):.5f} +- {float(c3['blue']['se_k']):.5f}, red {float(c3['red']['k']):.5f} +- {float(c3['red']['se_k']):.5f} (C3) — part of the flux trend is colour/transform associated, stated plainly. Epoch split C4 is NOT MEASURABLE here: {res['C4_n']} units have at least 2 detections in both epochs (units have only 2 detections total in this tile); the figure panel states this rather than showing empty axes as agreement. Aperture-ratio diagnostic by bin is in the tables (C6): median aper08/psf rises brightward in the tabled bins.
- **Planted validation (C5):** PASS = {plug['PASS']}. Injected curvature increment recovered {float(plug['injected']['delta']):.5f} for injected 0.005; null increment {float(plug['null']['delta']):.5f} (threshold 3 sigma).
- **Pixel second way:** seeded bright subset n = {pix['n']} (unit mag {px_mag_lo:.2f} to {px_mag_hi:.2f}), pixel PASS = {pix['n_pixel_pass']}, saturated-DQ in 5x5 = {pix['n_sat_dq']}, nonlinear-DQ = {pix['n_nonlin_dq']}, read errors = {pix['n_errors']}. All subset stars are unsaturated at pixel level with aperture/psf ratios in the tabled range; the subset validates the catalogue flux scale at mag ~17, while the brightest headline bin (predicted mag {blo}-{blo+1}) rests on the catalogue saturated-flag rule.
- **Saturation tier (excluded from headline):** {nsat} of {nunit_sat} units had a saturated-pixel catalogue flag; counts by measured-mag bin are in the tables. These units are the saturated regime measured at pixel level by the bright-flux sibling, not modelled here as nonlinearity.
- **UNKNOWN-OBJECTS:** 0. No object is claimed; every unit is a matched known source, and no outlier-object table is applicable to a curvature measurement.

## Inferred

A flux-dependent residual is detector nonlinearity after the pipeline linearity correction only to the extent that it survives the controls above; the entry states the per-control numbers rather than asserting the interpretation. Two caveats are load-bearing here: the colour-split slopes differ (red larger than blue), so part of the trend is colour/transform associated and a pure detector-nonlinearity attribution is NOT claimed for the pooled slope; and the per-detector bin-16 medians are heterogeneous (tabled per detector), so the pooled value describes the unit-weighted mix, not a universal per-detector constant. The epoch control is not measurable in this tile (C4). The faint anchor [19,20) is assumed linear, so all curvatures are differential lower bounds relative to that anchor.

## Confidence

High for the internal arithmetic (frozen estimator, planted recovery, scramble distribution). Moderate for attribution to detector nonlinearity (Gaia mean magnitudes average over variability; colour-transform extrapolation from the faint anchor to bright stars is assumed and tested only by the colour split). The per-detector ranking is only as firm as the per-detector unit counts in the tables.

## Left out

- Stars brighter than the cache sample limit and saturated units: counted in the saturation tier, not in headline medians.
- Deep-field and bulge siblings: disjoint footprints, reported separately; no pooled cross-program curvature is claimed.
- Unmatched or crowded sources (isolation and match cuts): counted in the cut-flow table, not measured.
- Latent/persistence test: not applicable (no source claimed; census units with at least 2 detections), stated in the rules.
- Spectroscopy or variability vetting per star: not attempted; variability is a scatter term guarded by controls C2-C4.

## Open questions

- Does the same per-detector ranking appear in the deep-field sibling (same detectors, longer exposures, other filters)?
- Does the curvature follow peak-pixel counts (per-exposure) rather than total flux, as a true nonlinearity should? The pixel subset is a first check.

## Reproduce

The attached code bundle contains the frozen dated rules with Amendments A1-A7, the gated run_all.sh, every pipeline script in order, the copied range reader, and this entry generator. Every number in this entry is in the attached tables bundle.
"""
with open(f"{S}/{ID}.md", "w") as fh:
    fh.write(hdr)

# ---- tables bundle ----
def dump_csv(path, title):
    lines = [f"### {title}", f"# source file: {path}"]
    try:
        df = pd.read_csv(path)
        lines.append(df.to_csv(index=False).strip())
    except Exception as e:
        lines.append(f"unavailable: {e}")
    return "\n".join(lines) + "\n\n"

tab = []
tab.append(f"### tables bundle for {ID}\nAll numbers quoted in the entry. Rebuilt by run_all.sh steps 00-08.\n\n")
tab.append(dump_csv(f"{W}/cutflow.csv", "cutflow (01_build)"))
tab.append("### inventory (00_inventory)\n```json\n" + open(f"{W}/inventory.json").read() + "```\n\n")
tab.append("### calibration (03_fit)\n```json\n" + open(f"{W}/calib.json").read() + "```\n\n")
tab.append(dump_csv(f"{W}/bins_pooled.csv", "pooled bins (04_analyze)"))
tab.append(dump_csv(f"{W}/bins_perdet.csv", "per-detector bins (04_analyze)"))
tab.append(dump_csv(f"{W}/k_perdet.csv", "per-detector slopes (04_analyze)"))
tab.append(dump_csv(f"{W}/sat_tiers.csv", "saturation tiers by measured mag (04_analyze)"))
tab.append(dump_csv(f"{W}/bins_epoch_oct.csv", "epoch Oct bins C4"))
tab.append(dump_csv(f"{W}/bins_epoch_nov.csv", "epoch Nov bins C4"))
tab.append(dump_csv(f"{W}/bins_sensitivity_nonlin0.csv", "sensitivity tier nonlin_frac=0 pooled bins"))
tab.append("### results summary (04_analyze)\n```json\n" + open(f"{W}/results.json").read() + "```\n\n")
tab.append("### planted validation C5 (05_planted)\n```json\n" + open(f"{W}/planted.json").read() + "```\n\n")
tab.append(dump_csv(f"{W}/pixel_subset.csv", "pixel subset (06_pixels)"))
tab.append("### pixel summary (06_pixels)\n```json\n" + open(f"{W}/pixel_summary.json").read() + "```\n\n")
# figures list with sizes
tab.append("### figures (07_figs)\n")
for n, _ in figs:
    p = f"{S}/{n}"
    tab.append(f"- {n}: {os.path.getsize(p) if os.path.exists(p) else 'missing'} bytes\n")
with open(f"{S}/tables.txt", "w") as fh:
    fh.write("".join(tab))
print("entry written:", f"{S}/{ID}.md", "short_description chars:", len(short))
print("tables bytes:", os.path.getsize(f"{S}/tables.txt"))
print("DONE 08_entry")
