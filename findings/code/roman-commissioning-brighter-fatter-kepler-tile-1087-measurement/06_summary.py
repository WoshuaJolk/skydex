#!/usr/bin/env python3
"""Tables bundle + Skydex entry + HANDOFF numbers, read from measured tables.
Wording branches on the frozen detection rule (detection.csv) and frozen
pixel rule only."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd

WORK = "work/muse_kepbf"
ID = "roman-commissioning-brighter-fatter-kepler-tile-1087-measurement"
SKY = f"skydex/muse_kepbf/{ID}"
os.makedirs(SKY, exist_ok=True)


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
    r = prim.iloc[0]
    ncells = len(perdet)
    nprim = int(r["n"])
    bf = bool(det["BF_SIGNAL"].iloc[0]) if "BF_SIGNAL" in det else False
    a_val = float(amp["A_lnfwhm"].iloc[0]) if len(amp) else np.nan
    a_semi = float(amp["A_lnsemi"].iloc[0]) if len(amp) else np.nan

    def get(c, s):
        d = ctl[(ctl["control"] == c) & (ctl["stat"] == s)]
        return float(d["value"].iloc[0]) if len(d) else np.nan

    # pixel pass per frozen rule (single program, F146 catalogue slope)
    pixpass = False; pix_n = 0; pix_slope = np.nan; pix_sp = np.nan; pix_exp = ""
    if len(pixs):
        pr = pixs.iloc[0]
        pix_n = int(pr["n_stars"]); pix_slope = float(pr["slope_lnR_per_mag"])
        pix_sp = float(pr["spearman_lnR_lnfwhm"]); pix_exp = str(pr["exp"])
        pixpass = bool(np.isfinite(pix_slope) and np.isfinite(pix_sp)
                       and np.sign(pix_slope) == np.sign(float(r["b_lnfwhm"]))
                       and pix_sp > 0.3)
    pixc_txt = ""
    if len(pixc):
        pixc_txt = "; ".join(
            f"det{int(c.det)} catalogue {int(c.n_catalogue)}, finite stamps {int(c.n_finite_stamp)}, "
            f"DQ-excluded {int(c.n_dq_excluded)}, kept {int(c.n_kept)}" for c in pixc.itertuples())

    if pix_n < 10:
        pix_interp = ("The pixel subset is NOT_MEASURED at the frozen rule (fewer than 10 kept stars; "
                      "per-detector counts above), so the in-image statement is not made from this subset. "
                      "The catalogue-level measurement stands as measured at the catalogue level.")
    elif pixpass:
        pix_interp = ("The pixel moments agree in sign with the catalogue slope at the frozen pixel rule, "
                      "so a flux-dependent size is present in the L2 images themselves on this subset, "
                      "not only in catalogue fit columns.")
    else:
        pix_interp = ("The pixel moments do NOT agree with the catalogue slope at the frozen pixel rule: "
                      "the catalogue-level flux dependence is therefore a property of the Level-4 catalogue "
                      "fit/size columns on this subset, not a demonstrated in-image broadening of the same "
                      "size. The catalogue measurement stands as measured; a physical brighter-fatter "
                      "interpretation is not claimed from it.")

    bf_word = ("passes" if bf else "does not pass")
    pix_word = ("passes" if pixpass else "does not pass (or is not measurable)")
    short_desc = "Flux-dependent catalogue PSF size (brighter-fatter test) per detector in Kepler tile 1087 F146"
    claim = (f"Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars "
             f"(AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec) in Kepler-tile program 1087, F146 only, on a frozen stride-20 subset "
             f"of exposures: {nprim} primary rows in {ncells} detector cells. The pooled exposure-demeaned slope of ln fwhm against "
             f"magnitude is {fmt(r['b_lnfwhm'])} +- {r['se_lnfwhm']:.5f} per mag (negative means brighter stars have larger catalogue "
             f"fwhm), the bright-minus-faint ln-size amplitude A is {a_val:+.3f}, and the single (1087,F146) group {bf_word} the frozen "
             f"brighter-fatter gate (200x magnitude scramble, spatial-bin demeaning, exposure split halves). Ellipticity slope is "
             f"{fmt(r['b_ellipticity'])} per mag; sharpness and aperture-ratio slopes are {fmt(r['b_sharpness'])} and "
             f"{fmt(r['b_lnaper01ratio'])}. A frozen pixel-moment subset (first subset F146 exposure, detectors 1/9/18) is measured in "
             f"L2 images: pixel rule {pix_word} (see Measured). No source is claimed. Distinct observable from the Kepler-tile PSF "
             f"spatial-variation measurement, which measures position dependence at fixed flux; here the observable is the flux "
             f"dependence within a detector-exposure, with spatial variation controlled by demeaning. Distinct program scope from the "
             f"deep-field brighter-fatter measurement (1049/1062/1084).")

    sec_txt = f"b(ln fwhm) = {fmt(sec['b_lnfwhm'].iloc[0])} per mag (n={int(sec['n'].iloc[0])})" if len(sec) else "(none)"

    controls_txt = (f"C1 scramble SD {get('C1_scramble','scramble_sd_b_lnfwhm'):.5f}, |b|/SD {get('C1_real','ratio_absb_over_sd'):.1f}, "
                    f"99th percentile of |scramble b| {get('C1_scramble','scramble_absb_p99'):.5f}; "
                    f"C3 spatial-demeaned b {fmt(get('C3_spatial_demean','b_lnfwhm'))}; "
                    f"C2 halves {fmt(get('C2_half0','b_lnfwhm'))} / {fmt(get('C2_half1','b_lnfwhm'))}; "
                    f"C4 bright (17-19) {fmt(get('C4_mag17_19','b_lnfwhm'))}, faint (19-21) {fmt(get('C4_mag19_21','b_lnfwhm'))}; "
                    f"C5 planted recovery lnfwhm {fmt(get('C5_planted','recovery_b_lnfwhm_minus_real'))} (planted -0.020, band -0.020 +- 0.004), "
                    f"ellipticity {fmt(get('C5_planted','recovery_b_ellipticity_minus_real'))} (planted +0.010, band 0.010 +- 0.004); "
                    f"C6 seeing Pearson r {get('C6_seeing','pearson_r_b_vs_faintfwhm'):.2f} (n_exp {get('C6_seeing','n_exp'):.0f}); "
                    f"C7 aperture-ratio slope is the lnaper01ratio pooled slope reported in Measured.")

    entry = f"""---
id: {ID}
name: "Brighter-fatter test in the Kepler tile (program 1087, F146): flux-dependent catalogue PSF size per detector"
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
    label: "Relative catalogue PSF size vs magnitude for 1087 F146. Median ln fwhm (and ln semimajor) relative to the enclosing detector-exposure median, in 1-mag bins. Brighter at left; a brighter-fatter trend puts the left points above the right."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_slopes.png
  figure_caption: "Pooled exposure-demeaned slope of ln fwhm vs magnitude for (1087,F146) (point, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (cross), exposure split-half slopes C2 (triangles), and the planted -0.020/mag reference (dotted). Right: per-detector slopes."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1087 (Kepler mega tile), F146 only
- Distinct from the Kepler-tile PSF spatial-variation measurement (position-dependent PSF variation at fixed flux); this entry measures the flux dependence within a detector-exposure
- Distinct program scope from the deep-field brighter-fatter measurement (1049, 1062, 1084); no prior 1087 brighter-fatter product was found on disk at freeze time (grep checked 2026-12-14)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1087 (Kepler tile), F146, public products via STScI MAST; direct Level-4 catalogues for a frozen stride subset fetched from the public bucket and slimmed by the pipeline, Level-2 cal files only for the frozen pixel subset"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, audit, 1087 slim build, measurement, pixels, figures, entry)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/01_audit.py
    label: "On-disk 1087 inventory audit (counts/schema only, before freezing)"
  - path: findings/code/{ID}/02_build1087.py
    label: "Build the 1087 slim for the frozen stride-20 exposure subset from public Level-4 catalogues"
  - path: findings/code/{ID}/03_measure.py
    label: "Frozen flux-slope measurement: per-detector and pooled slopes, amplitudes, controls C1-C7, detection rule"
  - path: findings/code/{ID}/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule): Level-2 moment sizes vs catalogue magnitudes"
  - path: findings/code/{ID}/05_figures.py
    label: "Amplitude, slope and pixel figures"
  - path: findings/code/{ID}/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Relative PSF size vs magnitude for 1087 F146"
  - path: findings/assets/{ID}/fig_slopes.png
    label: "Pooled and per-detector flux slopes with scramble, spatial and split-half controls"
  - path: findings/assets/{ID}/fig_pixel.png
    label: "Pixel moment sizes vs catalogue magnitudes and fwhm on the P1 subset"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Summary numbers, pooled/per-detector slopes, amplitudes, controls, detection, pixel summary, frozen rules"
  data_inputs: "Direct Level-4 catalogues for the frozen stride-20 subset of 1087 F146 exposures (50 exposures expected, all 18 detectors), fetched from the public bucket roman/public/1087/L4 and slimmed in-folder to AB 17.0-21.5 (raws deleted); exposure universe from the on-disk pm slim file list (read-only, counts only). Level-2 cal files downloaded from the public bucket only for the frozen pixel subset and deleted after extraction. Frozen rules dated 2026-12-14 in the bundle."
summary_rows:
- label: "Sample"
  value: "{nprim} primary rows; {ncells} detector cells (1087 F146)"
  dim: "AB 17.0-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Pooled ln fwhm slope vs mag"
  value: "{fmt(r['b_lnfwhm'])} +- {r['se_lnfwhm']:.5f} per mag (per-detector median {fmt(r['detmed_b_lnfwhm'])}, negative in {r['detnegfrac_b_lnfwhm']:.2f} of detectors)"
  dim: "Exposure-demeaned within detector; b(ln semimajor) {fmt(r['b_lnsemi'])} per mag"
- label: "Bright-minus-faint amplitude"
  value: "A = {a_val:+.3f} in ln fwhm (mag 17-18 vs 20-21); A_lnsemi = {a_semi:+.3f}"
  dim: "Median relative size within detector-exposure; see fig_amplitudes"
- label: "Frozen BF gate"
  value: "{'PASS' if bf else 'fail'} for the single (1087,F146) group"
  dim: "200 magnitude scrambles (C1); spatial-bin demeaning C3; split halves C2; planted recovery C5 in Measured"
- label: "Pixel subset P1"
  value: "n={pix_n} kept stars (exp {pix_exp}); lnR slope {fmt(pix_slope)} per mag, Spearman {pix_sp:.3f}; rule {'PASS' if pixpass else 'fail/not-measurable'}"
  dim: "First subset F146 exposure, detectors 1/9/18, Level-2 second moments vs catalogue mag/fwhm"
- label: "Shape controls"
  value: "ellipticity slope {fmt(r['b_ellipticity'])} per mag; sharpness {fmt(r['b_sharpness'])}; ln aper01 ratio {fmt(r['b_lnaper01ratio'])}"
  dim: "Size trend assessed against shape and aperture-ratio columns on the same stars"
---

# Brighter-fatter test in the Kepler tile (program 1087, F146)

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of the measured point-spread-function size: charge in a
bright pixel repels later charge, so bright stars look broader than faint
ones. This entry measures the flux dependence directly in the Level-4
catalogue size/shape columns (fwhm, semimajor, semiminor, sharpness,
ellipticity, central-aperture fraction), per detector, in Kepler-tile
program 1087 (F146 only), with a frozen pixel-moment verification subset
in the Level-2 images. It mirrors the deep-field brighter-fatter method
(programs 1049/1062/1084) on this distinct program. It is distinct from
the Kepler-tile PSF spatial-variation measurement in this repository,
which measures how PSF size/shape vary with detector POSITION at a fixed
bright-star sample; here position variation is a confounder and is
removed by spatial-bin demeaning (control C3). No 1087 brighter-fatter
product was found on disk when the rules were frozen (2026-12-14; grep
of code/work/skydex and the Skydex index).

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any 1087 shape-vs-flux
statistic (bundle). Program 1087 is F146-only. The exposure universe is
the 988-exposure pm slim file list; the frozen subset is every 20th
exposure in sorted order (50 expected), all 18 detectors, fetched from
the public Level-4 bucket and slimmed to AB 17.0-21.5 with the full
shape columns. The primary sample is AB 17.0-21.0, S/N>50, neighbour
beyond 1 arcsec, not extended, 20 px from a detector edge, no flag cuts
({nprim} primary rows, {ncells} detector cells). The estimator is the
slope of each catalogue observable against magnitude after demeaning
both by (program, filter, detector, exposure), so exposure seeing,
detector reference size and the magnitude mix of each exposure cannot
drive it. The headline observable is ln fwhm; semimajor/semiminor,
sharpness, ellipticity and ln(aper01/psf_flux) are measured identically.
Controls: 200 within-cell magnitude scrambles (C1, binding null),
exposure split halves (C2), 4x4 spatial-bin demeaning (C3), bright/faint
subrange slopes (C4), planted slopes (C5, synthetic validation through
the estimator), per-exposure slope vs faint-star seeing proxy (C6), and
the aperture-ratio column (C7). The single group is called a BF-signal
only if it passes the frozen gate in the bundle (scramble,
spatial demeaning within a factor 0.5-2 with the same sign, both
exposure halves negative).

## Measured

- **1087 F146** (n={nprim}): pooled b(ln fwhm) = {fmt(r['b_lnfwhm'])} +- {r['se_lnfwhm']:.5f} per mag; per-detector median {fmt(r['detmed_b_lnfwhm'])}, negative in {r['detnegfrac_b_lnfwhm']:.2f} of detectors; b(ln semimajor) = {fmt(r['b_lnsemi'])}; b(ln semiminor) = {fmt(r['b_lnseminor'])}; b(sharpness) = {fmt(r['b_sharpness'])}; b(ellipticity) = {fmt(r['b_ellipticity'])}; b(ln aper01/psf_flux) = {fmt(r['b_lnaper01ratio'])}; bright-minus-faint amplitude A = {a_val:+.3f} in ln fwhm. Frozen BF-signal gate: {'PASS' if bf else 'fail'}.

Secondary sensitivity sample (S/N>20, AB 17.0-21.5, pooled slope only; reported beside the primary, never substituted): {sec_txt}.

Controls (all values from controls.csv in the bundle): {controls_txt}.

Pixel verification subset P1 (frozen rule: first subset F146 exposure
({pix_exp}), detectors 1/9/18, stars AB 17-20 with neighbour beyond
2 arcsec, DQ-clean central 5x5, 11x11 second-moment size R in Level-2
cal images): n={pix_n} kept stars, slope of ln R vs mag
{fmt(pix_slope)} per mag, Spearman(ln R, ln fwhm_cat) = {pix_sp:.3f};
counts: {pixc_txt}. Frozen pixel rule: {'PASS' if pixpass else 'fail or not measurable'}.

{pix_interp}

## Inferred

Separate the three statements the data support. (1) Catalogue level: the
Level-4 size columns (fwhm, semimajor) flux dependence reported above is
the measurement; its robustness is exactly the controls reported
(scramble null, split halves, spatial demeaning, subranges, planted
recovery). Practical consequence: any size-based selection (star/galaxy
separation, sharpness or fwhm cuts, PSF-model priors) applied to these
catalogues must be magnitude-matched, because the catalogue size of a
star changes across AB 17-21 at fixed detector, exposure and position.
(2) Pixel level: see the P1 numbers above; the in-image statement is
only as strong as that subset. (3) Physical attribution: a genuine
brighter-fatter (charge-repulsion) broadening, saturation-adjacent core
clipping, and a flux-dependent catalogue fit/threshold bias can all
produce a negative ln-size slope. The subrange slopes and the
ellipticity slopes are reported for the same reason as in the
deep-field entry: they argue about shape versus size and bright-end
origin in the catalogue columns, without a pooled physical claim. No
brighter-fatter coefficient for the detectors is quoted from the
catalogue slopes alone, because that needs the pixel-level
size-vs-flux relation at fixed true profile, which the P1 subset only
samples.

## Confidence and limits

Confidence in the catalogue-level measurement rests on the scramble null,
exposure split-half agreement, spatial-demeaning stability, and
planted-slope recovery at the frozen bands (C5). Three of the 50 subset
exposures are defocus-like in the catalogue (is_extended fraction above
0.98, versus about 0.26 in a typical exposure, with larger median fwhm;
count diagnostic in the bundle), so they contribute essentially no
primary rows and 49 of the 50 exposures appear in the primary sample;
the frozen sample was not changed for this. Limits: the slim
truncates at AB 17.0, so the bright/saturated regime where
brighter-fatter is strongest is not measured here and nothing is
extrapolated to it; the exposure subset is a deterministic stride-20
subset (50 exposures expected) of the 988-exposure tile, not the full
tile; catalogue fwhm/semimajor are Level-4 fit outputs, not raw moments
(only the P1 subset is pixel-measured); per-detector claims are
descriptive (the frozen gate is at the single-group level); no
latent-image test applies because no source is claimed; known-object
checks are not applicable; no external queries were made.
"""
    with open(f"{SKY}/{ID}.md", "w") as fh:
        fh.write(entry)

    parts = []
    parts.append("### summary_numbers.txt\n" + summ)
    for name in ("slopes_pooled.csv", "slopes_per_detector.csv", "amplitudes.csv",
                 "amplitudes_bins.csv", "detection.csv", "controls.csv",
                 "slopes_subrange.csv", "per_exposure_slopes.csv",
                 "pixel_summary.csv", "pixel_counts.csv", "exposures_1087_subset.csv",
                 "diag_exposures.txt", "diag_dq.txt"):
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
    print(f"primary rows {nprim}, cells {ncells}, BF {bf}, pixel pass {pixpass} n={pix_n}")
    print("SUMMARY_DONE")


if __name__ == "__main__":
    main()
