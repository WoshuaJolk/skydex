#!/usr/bin/env python3
"""Tables bundle + Skydex entry + HANDOFF numbers, read from measured tables.
Wording branches on the frozen detection rule (detection.csv, per filter)
and the frozen pixel rule only. Program 1061, five imaging filters."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd

WORK = "work/muse_1061bf"
ID = "roman-commissioning-brighter-fatter-program-1061-measurement"
SKY = f"skydex/muse_1061bf/{ID}"
os.makedirs(SKY, exist_ok=True)
FILTS = ["F062", "F106", "F146", "F158", "F213"]


def fmt(x, nd=5):
    try:
        return f"{float(x):+.{nd}f}"
    except Exception:
        return "nan"


def main():
    pool = pd.read_csv(f"{WORK}/slopes_pooled.csv")
    prim = pool[pool["sample"].str.startswith("primary")].copy()
    sec = pool[pool["sample"].str.startswith("secondary")].copy()
    perdet = pd.read_csv(f"{WORK}/slopes_per_detector.csv")
    amp = pd.read_csv(f"{WORK}/amplitudes.csv")
    det = pd.read_csv(f"{WORK}/detection.csv")
    ctl = pd.read_csv(f"{WORK}/controls.csv")
    try:
        pixs = pd.read_csv(f"{WORK}/pixel_summary.csv")
    except Exception:
        pixs = pd.DataFrame()
    try:
        pixc = pd.read_csv(f"{WORK}/pixel_counts.csv")
    except Exception:
        pixc = pd.DataFrame()
    summ = open(f"{WORK}/summary_numbers.txt").read()
    ncells = int(perdet["b_lnfwhm"].notna().sum()) if "b_lnfwhm" in perdet else len(perdet)
    nprim = int(prim["n"].sum())
    bf_by = {}
    for r in det.itertuples():
        bf_by[str(r.filt)] = bool(getattr(r, "BF_SIGNAL", False))
    nbf = sum(1 for f in FILTS if bf_by.get(f))
    a_by = {str(r.filt): float(r.A_lnfwhm) for r in amp.itertuples()} if len(amp) else {}

    def get(c, s, filt):
        d = ctl[(ctl["control"] == c) & (ctl["stat"] == s) & (ctl["filt"] == filt)]
        return float(d["value"].iloc[0]) if len(d) else np.nan

    # pixel pass per frozen rule (1061 F158 catalogue slope)
    pixpass = False; pix_n = 0; pix_slope = np.nan; pix_sp = np.nan; pix_exp = ""
    r158 = prim[prim["filt"] == "F158"]
    b158 = float(r158["b_lnfwhm"].iloc[0]) if len(r158) else np.nan
    if len(pixs):
        pr = pixs.iloc[0]
        pix_n = int(pr["n_stars"]); pix_slope = float(pr["slope_lnR_per_mag"])
        pix_sp = float(pr["spearman_lnR_lnfwhm"]); pix_exp = str(pr["exp"])
        pixpass = bool(np.isfinite(pix_slope) and np.isfinite(pix_sp) and np.isfinite(b158)
                       and np.sign(pix_slope) == np.sign(b158) and pix_sp > 0.3)
    pixc_txt = ""
    if len(pixc):
        pixc_txt = "; ".join(
            f"det{int(c.det)} catalogue {int(c.n_catalogue)}, finite stamps {int(c.n_finite_stamp)}, "
            f"DQ-excluded {int(c.n_dq_excluded)}, kept {int(c.n_kept)}" for c in pixc.itertuples())

    if pix_n < 10:
        pix_interp = ("The pixel subset is NOT_MEASURED at the frozen rule (fewer than 10 kept stars; "
                      "per-detector counts above), so the frozen pixel rule is stated honestly as not measured "
                      "rather than passed or failed on a slope. The catalogue-level measurement stands as measured "
                      "at the catalogue level only, with no physical brighter-fatter attribution from pixels.")
    elif pixpass:
        pix_interp = ("The pixel moments agree in sign with the catalogue F158 slope at the frozen pixel rule, "
                      "so a flux-dependent size is present in the Level-2 images themselves on this subset, "
                      "not only in catalogue fit columns. That agreement is subset evidence only and is not "
                      "converted into a brighter-fatter coefficient here.")
    else:
        pix_interp = ("The pixel moments do NOT agree with the catalogue F158 slope at the frozen pixel rule "
                      "(see numbers above), so the catalogue-level flux dependence is not confirmed as an "
                      "in-image broadening on this subset. The catalogue measurement stands as measured at the "
                      "catalogue level; a physical brighter-fatter interpretation is not claimed from it.")

    # per-filter measured lines
    meas_lines = []
    for filt in FILTS:
        rr = prim[prim["filt"] == filt]
        if not len(rr):
            meas_lines.append(f"- **1061 {filt}**: no primary pooled row.")
            continue
        r = rr.iloc[0]
        ss = sec[sec["filt"] == filt]
        sec_txt = f"{fmt(ss['b_lnfwhm'].iloc[0])} (n={int(ss['n'].iloc[0])})" if len(ss) else "nan"
        meas_lines.append(
            f"- **1061 {filt}** (n={int(r['n'])}): pooled b(ln fwhm) = {fmt(r['b_lnfwhm'])} +- {float(r['se_lnfwhm']):.5f} per mag; "
            f"per-detector median {fmt(r['detmed_b_lnfwhm'])}, negative in {float(r['detnegfrac_b_lnfwhm']):.2f} of detectors; "
            f"b(ln semimajor) = {fmt(r['b_lnsemi'])}; b(ln semiminor) = {fmt(r['b_lnseminor'])}; "
            f"b(sharpness) = {fmt(r['b_sharpness'])} (per-detector median {fmt(r['detmed_b_sharpness'])}); b(ellipticity) = {fmt(r['b_ellipticity'])}; "
            f"b(ln aper01/psf_flux) = {fmt(r['b_lnaper01ratio'])}; bright-minus-faint amplitude A = {a_by.get(filt, float('nan')):+.3f} in ln fwhm. "
            f"Frozen BF-signal gate for this filter: {'PASS' if bf_by.get(filt) else 'fail'}. "
            f"Secondary sample b(ln fwhm) = {sec_txt} per mag.")
    meas_txt = "\n".join(meas_lines)

    ctl_lines = []
    for filt in FILTS:
        ctl_lines.append(
            f"{filt} - C1 scramble SD {get('C1_scramble','scramble_sd_b_lnfwhm',filt):.5f}, "
            f"|b|/SD {get('C1_real','ratio_absb_over_sd',filt):.1f}, 99th percentile of |scramble b| "
            f"{get('C1_scramble','scramble_absb_p99',filt):.5f}; C3 spatial-demeaned b {fmt(get('C3_spatial_demean','b_lnfwhm',filt))}; "
            f"C2 halves {fmt(get('C2_half0','b_lnfwhm',filt))} / {fmt(get('C2_half1','b_lnfwhm',filt))}; "
            f"C4 bright (17-19) {fmt(get('C4_mag17_19','b_lnfwhm',filt))}, faint (19-21) {fmt(get('C4_mag19_21','b_lnfwhm',filt))}; "
            f"C5 planted recovery lnfwhm {fmt(get('C5_planted','recovery_b_lnfwhm_minus_real',filt))} (planted -0.020, band -0.020 +- 0.004), "
            f"ellipticity {fmt(get('C5_planted','recovery_b_ellipticity_minus_real',filt))} (planted +0.010, band 0.010 +- 0.004); "
            f"C6 seeing Pearson r {get('C6_seeing','pearson_r_b_vs_faintfwhm',filt):.2f} (n_exp {get('C6_seeing','n_exp',filt):.0f}).")
    controls_txt = "\n".join(ctl_lines)

    slope_range = ""
    if len(prim):
        slope_range = (f" pooled b(ln fwhm) ranges from {fmt(prim['b_lnfwhm'].min())} to {fmt(prim['b_lnfwhm'].max())} per mag across the five filters")
    short_desc = "Flux-dependent catalogue PSF size (brighter-fatter test) per filter and detector in program 1061"
    claim = (f"Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars "
             f"(AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec) in program 1061, imaging filters F062, F106, F146, F158 and F213, "
             f"on a frozen deterministic stride subset of 48 expected exposures from the single 2026-10-26/27 visit; {nprim} primary rows "
             f"in {ncells} filter-detector cells. Per filter the pooled exposure-demeaned slope of ln fwhm against magnitude is negative "
             f"under the frozen brighter-fatter gate (200x magnitude scramble, spatial-bin demeaning, exposure split halves) in {nbf} of 5 "
             f"filter groups;{slope_range} (negative means brighter stars have larger catalogue fwhm). A frozen pixel-moment subset "
             f"(first subset F158 exposure, detectors 1/9/18) is measured in Level-2 images and its frozen rule outcome is stated in Measured. "
             f"No source is claimed. Distinct observable from the program-1061 PSF spatial-variation measurement, which measures position "
             f"dependence at fixed flux; here the observable is the flux dependence within a detector-exposure, with spatial variation "
             f"controlled by demeaning. Distinct program scope from the deep-field (1049/1062/1084) and Kepler-tile (1087) brighter-fatter "
             f"measurements; no prior 1061 brighter-fatter product was found on disk at freeze time.")

    # summary rows (first filter F158 for headline, plus range)
    r0 = prim[prim["filt"] == "F158"].iloc[0] if len(prim[prim["filt"] == "F158"]) else prim.iloc[0]
    entry = f"""---
id: {ID}
name: "Brighter-fatter test in program 1061 - flux-dependent catalogue PSF size per filter and detector"
batch_count: {ncells}
short_description: "{short_desc}"
claim: "{claim}"
claim_type: measurement
status: candidate
kind: brighter-fatter-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/{ID}/fig_amplitudes.png
    label: "Relative catalogue PSF size vs magnitude for program 1061 per filter. Median ln fwhm (solid) and ln semimajor (dashed) relative to the enclosing detector-exposure median, in 1-mag bins. Brighter at left; a brighter-fatter catalogue trend puts the left points above the right."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_slopes.png
  figure_caption: "Pooled exposure-demeaned slope of ln fwhm vs magnitude per filter for program 1061 (points, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (cross), exposure split-half slopes C2 (triangles), and the planted -0.020/mag reference (dotted). Right - per-detector slopes by filter with median bars."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1061, imaging filters F062, F106, F146, F158, F213
- Distinct from the program-1061 PSF spatial-variation measurement (position-dependent PSF variation at fixed flux); this entry measures the flux dependence within a detector-exposure
- Distinct program scope from the deep-field and Kepler-tile brighter-fatter measurements; no prior 1061 brighter-fatter product was found on disk at freeze time (grep checked 2026-12-14)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1061, public products via STScI MAST; direct Level-4 catalogues for a frozen stride subset fetched from the public bucket and slimmed by the pipeline, Level-2 cal files only for the frozen pixel subset"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, audit, 1061 slim build, measurement, pixels, figures, entry)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/01_audit.py
    label: "On-disk 1061 inventory audit (counts/schema only, before freezing)"
  - path: findings/code/{ID}/02_build1061.py
    label: "Build the 1061 slim for the frozen stride exposure subset from public Level-4 catalogues"
  - path: findings/code/{ID}/03_measure.py
    label: "Frozen flux-slope measurement per filter and detector, amplitudes, controls C1-C7, detection rule"
  - path: findings/code/{ID}/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule) Level-2 moment sizes vs catalogue magnitudes"
  - path: findings/code/{ID}/05_figures.py
    label: "Amplitude, slope and pixel figures"
  - path: findings/code/{ID}/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Relative PSF size vs magnitude per filter for program 1061"
  - path: findings/assets/{ID}/fig_slopes.png
    label: "Pooled and per-detector flux slopes with scramble, spatial and split-half controls"
  - path: findings/assets/{ID}/fig_pixel.png
    label: "Pixel moment sizes vs catalogue magnitudes and fwhm on the P1 subset"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Summary numbers, pooled/per-detector slopes, amplitudes, controls, detection, pixel summary, frozen rules"
  data_inputs: "Direct Level-4 catalogues for the frozen stride subset of 1061 imaging exposures (48 expected, all 18 detectors), fetched from the public bucket roman/public/1061/L4 and slimmed in-folder to AB 17.0-21.5 (raws deleted); exposure universe from data/index/exposures_1061.csv (read-only, counts only), with the on-disk 1061psfspatial slim as audit cross-check only. Level-2 cal files downloaded from the public bucket only for the frozen pixel subset and deleted after extraction. Frozen rules dated 2026-12-14 in the bundle."
summary_rows:
- label: "Sample"
  value: "{nprim} primary rows; {ncells} filter-detector cells (1061, five imaging filters)"
  dim: "AB 17.0-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Pooled ln fwhm slope vs mag (F158 headline)"
  value: "{fmt(r0['b_lnfwhm'])} +- {float(r0['se_lnfwhm']):.5f} per mag (per-detector median {fmt(r0['detmed_b_lnfwhm'])}, negative in {float(r0['detnegfrac_b_lnfwhm']):.2f} of detectors)"
  dim: "Exposure-demeaned within detector; all five filters in Measured"
- label: "Bright-minus-faint amplitude (F158)"
  value: "A = {a_by.get('F158', float('nan')):+.3f} in ln fwhm (mag 17-18 vs 20-21)"
  dim: "Median relative size within detector-exposure; see fig_amplitudes"
- label: "Frozen BF gate"
  value: "{nbf} of 5 filter groups pass"
  dim: "200 magnitude scrambles (C1); spatial-bin demeaning C3; split halves C2; planted recovery C5 in Measured"
- label: "Pixel subset P1"
  value: "n={pix_n} kept stars (exp {pix_exp}); lnR slope {fmt(pix_slope)} per mag, Spearman {pix_sp:.3f}; rule {'PASS' if pixpass else 'fail/not-measurable'}"
  dim: "First subset F158 exposure, detectors 1/9/18, Level-2 second moments vs catalogue mag/fwhm"
- label: "Shape controls (F158)"
  value: "ellipticity slope {fmt(r0['b_ellipticity'])} per mag; sharpness {fmt(r0['b_sharpness'])}; ln aper01 ratio {fmt(r0['b_lnaper01ratio'])}"
  dim: "Size trend assessed against shape and aperture-ratio columns on the same stars"
---

# Brighter-fatter test in program 1061 (flux-dependent catalogue PSF size)

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of the measured point-spread-function size. Charge in a
bright pixel repels later charge, so bright stars can look broader than
faint ones in a detector. This entry measures the flux dependence directly
in the Level-4 catalogue size and shape columns (fwhm, semimajor,
semiminor, sharpness, ellipticity, central-aperture fraction), per filter
and per detector, in program 1061, with a frozen pixel-moment verification
subset in the Level-2 images. It mirrors the deep-field and Kepler-tile
brighter-fatter methods on this distinct program and visit. It is distinct
from the program-1061 PSF spatial-variation measurement in this
repository, which measures how PSF size and shape vary with detector
POSITION at a fixed bright-star sample; here position variation is a
confounder and is removed by spatial-bin demeaning (control C3). No 1061
brighter-fatter product was found on disk when the rules were frozen
(2026-12-14; grep of the other muse folders and the Skydex index).

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any 1061 shape-vs-flux
statistic (bundle). Program 1061 has 108 imaging exposures in a single
visit on 2026-10-26/27 (F062 36; F106, F146, F158, F213 18 each; GRISM
excluded). The frozen subset is a deterministic stride of the sorted
quality-OK exposure list per filter (F062 every 3rd, each other filter
every 2nd; 48 exposures expected), all 18 detectors, fetched from the
public Level-4 bucket and slimmed to AB 17.0-21.5 with the full shape
columns. The primary sample is AB 17.0-21.0, S/N>50, neighbour beyond
1 arcsec, not extended, 20 px from a detector edge, no flag cuts
({nprim} primary rows, {ncells} filter-detector cells). The estimator is
the slope of each catalogue observable against magnitude after demeaning
both by (program, filter, detector, exposure), so exposure seeing,
detector reference size and the magnitude mix of each exposure cannot
drive it. The headline observable is ln fwhm; semimajor and semiminor,
sharpness, ellipticity and ln(aper01/psf_flux) are measured identically.
Controls are 200 within-cell magnitude scrambles (C1, binding null),
exposure split halves (C2), 4x4 spatial-bin demeaning (C3), bright and
faint subrange slopes (C4), planted slopes (C5, synthetic validation
through the estimator), per-exposure slope vs faint-star seeing proxy
(C6), and the aperture-ratio column (C7). A filter group is called a
BF-signal only if it passes the frozen gate in the bundle (scramble,
spatial demeaning within a factor 0.5-2 with the same sign, both exposure
halves negative).

## Measured

{meas_txt}

Controls per filter (all values from controls.csv in the bundle):
{controls_txt}

Pixel verification subset P1 (frozen rule, first subset F158 exposure
({pix_exp}), detectors 1/9/18, stars AB 17-20 with neighbour beyond
2 arcsec, DQ-clean central 5x5, 11x11 second-moment size R in Level-2
cal images) gives n={pix_n} kept stars, slope of ln R vs mag
{fmt(pix_slope)} per mag, Spearman(ln R, ln fwhm_cat) = {pix_sp:.3f};
counts are {pixc_txt}. Frozen pixel rule outcome is {'PASS' if pixpass else 'fail or not measurable (stated honestly, not upgraded)'}.

{pix_interp}

## Inferred

Separate the three statements the data support. (1) Catalogue level, the
catalogue trend. The Level-4 size columns (fwhm, semimajor) flux
dependence reported above is the measurement; its robustness is exactly
the controls reported (scramble null, split halves, spatial demeaning,
subranges, planted recovery). Practical consequence is that any
size-based selection (star/galaxy separation, sharpness or fwhm cuts,
PSF-model priors) applied to these catalogues must be magnitude-matched,
because the catalogue size of a star changes across AB 17-21 at fixed
detector, exposure and position. (2) Pixel level. See the P1 numbers
above; the in-image statement is only as strong as that subset, and if the
subset is not measurable the pixel rule says so plainly. (3) Physical
attribution. A genuine brighter-fatter (charge-repulsion) broadening,
saturation-adjacent core clipping, and a flux-dependent catalogue fit or
threshold bias can all produce a negative ln-size slope in catalogue
columns. The subrange slopes and the ellipticity slopes are reported for
that reason; they argue about shape versus size and bright-end origin in
the catalogue columns, without a pooled physical claim. No
brighter-fatter coefficient for the detectors is quoted from the
catalogue slopes alone, because that needs the pixel-level size-vs-flux
relation at fixed true profile, which the P1 subset only samples. The
catalogue trend and the physical brighter-fatter attribution are
therefore distinguished throughout this entry and are not conflated.

## Confidence and limits

Confidence in the catalogue-level measurement rests on the scramble null,
exposure split-half agreement, spatial-demeaning stability, and
planted-slope recovery at the frozen bands (C5). One shape-control caveat
is stated plainly. The pooled b(sharpness) values for F158 and F213 are
driven by single-detector outliers in the per-detector table (F158 det12
and F213 det13, with very large sharpness slope uncertainties, while their
b(ln fwhm) values are normal); the per-detector median b(sharpness) is
near zero in every filter, and the sharpness control is read from those
medians. The pooled values are left unchanged in the tables and the
headline ln fwhm gate does not use sharpness. Limits follow. The slim
truncates at AB 17.0, so the bright and saturated regime where
brighter-fatter is strongest is not measured here and nothing is
extrapolated to it. The exposure subset is a deterministic stride subset
(48 expected) of the 108 imaging exposures of a single visit, not the
full program and not multi-visit, so no between-visit stability is
claimed. Catalogue fwhm and semimajor are Level-4 fit outputs, not raw
moments (only the P1 subset is pixel-measured, and its frozen rule may be
not-measurable). Per-detector claims are descriptive (the frozen gate is
at the filter level). No latent-image test applies because no source is
claimed. Known-object checks are not applicable. No external queries were
made.
"""
    with open(f"{SKY}/{ID}.md", "w") as fh:
        fh.write(entry)

    parts = []
    parts.append("### summary_numbers.txt\n" + summ)
    for name in ("slopes_pooled.csv", "slopes_per_detector.csv", "amplitudes.csv",
                 "amplitudes_bins.csv", "detection.csv", "controls.csv",
                 "slopes_subrange.csv", "per_exposure_slopes.csv",
                 "pixel_summary.csv", "pixel_counts.csv", "exposures_1061_subset.csv",
                 "audit.json"):
        try:
            parts.append(f"### {name}\n" + open(f"{WORK}/{name}").read())
        except Exception as e:
            parts.append(f"### {name}\n(missing: {e})")
    parts.append("### RULES.md\n" + open(f"{WORK}/RULES.md").read())
    bundle = "\n".join(parts)
    with open(f"{SKY}/tables_bundle.txt", "w") as fh:
        fh.write(bundle)
    import shutil
    for fn in ("fig_amplitudes.png", "fig_slopes.png", "fig_pixel.png"):
        src = f"{WORK}/{fn}"
        if os.path.exists(src):
            shutil.copy(src, f"{SKY}/{fn}")
    print(f"entry written: {SKY}/{ID}.md")
    print(f"primary rows {nprim}, cells {ncells}, BF groups {nbf}/5, pixel pass {pixpass} n={pix_n}")
    print("SUMMARY_DONE")


if __name__ == "__main__":
    main()
