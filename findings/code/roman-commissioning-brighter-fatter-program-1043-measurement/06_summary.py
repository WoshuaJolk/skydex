#!/usr/bin/env python3
"""Tables bundle + Skydex entry + HANDOFF numbers, read from measured tables.
Wording branches on the frozen detection rule (detection.csv) and frozen
pixel rule only."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import shutil
import numpy as np
import pandas as pd

WORK = "work/muse_1043bf"
ID = "roman-commissioning-brighter-fatter-program-1043-measurement"
SKY = f"skydex/muse_1043bf/{ID}"
os.makedirs(SKY, exist_ok=True)


def fmt(x, nd=5):
    try:
        return f"{float(x):+.{nd}f}"
    except Exception:
        return "nan"


def main():
    pool = pd.read_csv(f"{WORK}/slopes_pooled.csv")
    prim = pool[pool["sample"].str.startswith("primary_Sn50")].copy()
    primf = pool[pool["sample"] == "primary_filt_all_epochs"].copy()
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
    ncells = int(np.isfinite(perdet["b_lnfwhm"].to_numpy(dtype=float)).sum())
    nprim = int(prim["n"].sum())
    ngroups = len(det)
    npass = int(det["BF_SIGNAL"].sum()) if "BF_SIGNAL" in det else 0

    def get(ep, filt, c, s):
        d = ctl[(ctl["epoch"] == ep) & (ctl["filt"] == filt) & (ctl["control"] == c) & (ctl["stat"] == s)]
        return float(d["value"].iloc[0]) if len(d) else np.nan

    def prow(ep, filt):
        d = prim[(prim["epoch"] == ep) & (prim["filt"] == filt)]
        return d.iloc[0] if len(d) else None

    def arow(ep, filt):
        d = amp[(amp["epoch"] == ep) & (amp["filt"] == filt)]
        return d.iloc[0] if len(d) else None

    def drow(ep, filt):
        d = det[(det["epoch"] == ep) & (det["filt"] == filt)]
        return d.iloc[0] if len(d) else None

    def srow(ep, filt):
        d = sec[(sec["epoch"] == ep) & (sec["filt"] == filt)]
        return d.iloc[0] if len(d) else None

    # pixel pass per frozen rule, per group
    pix_by_group = {}
    if len(pixs):
        for pr in pixs.itertuples():
            ep, filt = str(pr.epoch), str(pr.filt)
            r = prow(ep, filt)
            bcat = float(r["b_lnfwhm"]) if r is not None else np.nan
            ok = bool(np.isfinite(pr.slope_lnR_per_mag) and np.isfinite(pr.spearman_lnR_lnfwhm)
                      and np.sign(float(pr.slope_lnR_per_mag)) == np.sign(bcat)
                      and float(pr.spearman_lnR_lnfwhm) > 0.3 and int(pr.n_stars) >= 10)
            pix_by_group[(ep, filt)] = (ok, int(pr.n_stars), float(pr.slope_lnR_per_mag),
                                        float(pr.spearman_lnR_lnfwhm), str(pr.exp))
    npixpass = sum(1 for v in pix_by_group.values() if v[0])

    def pixc_txt_group(ep, filt):
        if not len(pixc):
            return "(no pixel counts)"
        c = pixc[(pixc["epoch"] == ep) & (pixc["filt"] == filt)]
        return "; ".join(
            f"det{int(x.det)} catalogue {int(x.n_catalogue)}, finite stamps {int(x.n_finite_stamp)}, "
            f"DQ-excluded {int(x.n_dq_excluded)}, kept {int(x.n_kept)}" for x in c.itertuples())

    group_lines = []
    for d in det.itertuples():
        ep, filt = str(d.epoch), str(d.filt)
        r = prow(ep, filt); a = arow(ep, filt); s2 = srow(ep, filt)
        pk = pix_by_group.get((ep, filt), (False, 0, np.nan, np.nan, ""))
        bf = bool(d.BF_SIGNAL)
        group_lines.append(
            f"- **{ep} {filt}** (n={int(r['n']) if r is not None else 0}): pooled b(ln fwhm) = "
            f"{fmt(r['b_lnfwhm']) if r is not None else 'nan'} +- {float(r['se_lnfwhm']):.5f} per mag; "
            f"per-detector median {fmt(r['detmed_b_lnfwhm']) if r is not None else 'nan'}, "
            f"negative in {float(r['detnegfrac_b_lnfwhm']):.2f} of detectors; "
            f"b(ln semimajor) = {fmt(r['b_lnsemi']) if r is not None else 'nan'}; "
            f"b(ln semiminor) = {fmt(r['b_lnseminor']) if r is not None else 'nan'}; "
            f"b(sharpness) = {fmt(r['b_sharpness']) if r is not None else 'nan'}; "
            f"b(ellipticity) = {fmt(r['b_ellipticity']) if r is not None else 'nan'}; "
            f"b(ln aper01/psf_flux) = {fmt(r['b_lnaper01ratio']) if r is not None else 'nan'}; "
            f"bright-minus-faint amplitude A = {float(a['A_lnfwhm']):+.3f} in ln fwhm"
            f"{f' (A_lnsemi {float(a['A_lnsemi']):+.3f})' if a is not None else ''}; "
            f"frozen BF-signal gate {'PASS' if bf else 'fail'} "
            f"(scramble SD {float(d.scramble_sd):.5f}, p99 {float(d.scramble_p99):.5f}, "
            f"C3 spatial {fmt(d.b_spatial)}, C2 halves {fmt(d.b_half0)} / {fmt(d.b_half1)}); "
            f"C4 bright (17-19) {fmt(get(ep, filt, 'C4_mag17_19', 'b_lnfwhm'))}, "
            f"faint (19-21) {fmt(get(ep, filt, 'C4_mag19_21', 'b_lnfwhm'))}; "
            f"C5 planted recovery lnfwhm {fmt(get(ep, filt, 'C5_planted', 'recovery_b_lnfwhm_minus_real'))} "
            f"(planted -0.020, band -0.020 +- 0.004), ellipticity "
            f"{fmt(get(ep, filt, 'C5_planted', 'recovery_b_ellipticity_minus_real'))} "
            f"(planted +0.010, band 0.010 +- 0.004); "
            f"C6 seeing Pearson r {get(ep, filt, 'C6_seeing', 'pearson_r_b_vs_faintfwhm'):.2f} "
            f"(n_exp {get(ep, filt, 'C6_seeing', 'n_exp'):.0f}); "
            f"secondary sample b(ln fwhm) = {fmt(s2['b_lnfwhm']) if s2 is not None else 'nan'} per mag; "
            f"pixel P1 n={pk[1]} kept (exp {pk[4]}), slope lnR {fmt(pk[2])} per mag, "
            f"Spearman {pk[3]:.3f}, frozen pixel rule {'PASS' if pk[0] else 'fail or not measurable'}; "
            f"counts {pixc_txt_group(ep, filt)}.")
    measured_txt = "\n\n".join(group_lines)

    filt_lines = []
    for fr in sorted(primf.itertuples()):
        filt_lines.append(f"{fr.filt} across all epochs (reported only beside the epoch splits above): "
                          f"b(ln fwhm) = {fmt(fr.b_lnfwhm)} +- {float(fr.se_lnfwhm):.5f} per mag (n={int(fr.n)}).")
    filt_txt = " ".join(filt_lines) if filt_lines else "(no filt-level pooled rows)"

    if npixpass == ngroups and ngroups > 0:
        pix_interp = ("The pixel moments agree in sign with the catalogue slope at the frozen pixel "
                      "rule in every group, so a flux-dependent size is present in the L2 images "
                      "themselves on this subset, not only in catalogue fit columns.")
    elif npixpass > 0:
        pix_interp = ("The pixel moments agree with the catalogue slope at the frozen pixel rule in "
                      f"{npixpass} of {ngroups} groups and do not agree (or are not measurable) in the "
                      "others; the in-image statement is therefore group-limited and is stated per "
                      "group above. The catalogue-level measurement stands as measured at the "
                      "catalogue level.")
    else:
        pix_interp = ("The pixel moments do NOT agree with the catalogue slopes at the frozen pixel "
                      "rule in any group (fail or not measurable, per-group counts above), so the "
                      "catalogue-level flux dependence is a property of the Level-4 catalogue "
                      "fit/size columns on this subset, not a demonstrated in-image broadening of "
                      "the same size. The catalogue measurement stands as measured; a physical "
                      "brighter-fatter interpretation is not claimed from it.")

    short_desc = "Flux-dependent catalogue PSF size (brighter-fatter test) per epoch and filter in program 1043"
    bmin = float(prim["b_lnfwhm"].min()) if len(prim) else np.nan
    bmax = float(prim["b_lnfwhm"].max()) if len(prim) else np.nan
    claim = (f"Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars "
             f"(AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec) in program 1043, filters F062 and F158, in the three sibling epoch "
             f"blocks E1/E2/E3, on a frozen stride-3 subset of exposures: {nprim} primary rows in {ncells} epoch-filter-detector "
             f"cells and {ngroups} epoch-filter groups. The pooled exposure-demeaned slopes of ln fwhm against magnitude range from "
             f"{bmin:+.3f} to {bmax:+.3f} per mag across the groups (negative means brighter stars have larger catalogue fwhm), and "
             f"{npass} of {ngroups} groups pass the frozen brighter-fatter gate (200x magnitude scramble, spatial-bin demeaning, "
             f"exposure split halves). A frozen pixel-moment subset (first subset exposure per group, detectors 1/9/18) is measured "
             f"in L2 images and passes the frozen pixel rule in {npixpass} of {ngroups} groups (see Measured). No source is claimed. "
             f"Distinct observable from the program-1043 PSF spatial-variation measurement, which measures position dependence at "
             f"fixed flux; here the observable is the flux dependence within a detector-exposure, with spatial variation controlled "
             f"by demeaning. Distinct program scope from the deep-field and Kepler-tile brighter-fatter measurements (1049/1062/1084 "
             f"and 1087).")

    entry = f"""---
id: {ID}
name: "Brighter-fatter test in program 1043: flux-dependent catalogue PSF size per epoch and filter"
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
    label: "Relative catalogue PSF size vs magnitude for program 1043. Median ln fwhm relative to the enclosing detector-exposure median, in 1-mag bins, per epoch and filter. Brighter at left; a brighter-fatter trend puts the left points above the right."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_slopes.png
  figure_caption: "Pooled exposure-demeaned slope of ln fwhm vs magnitude per (epoch,filter) group (points, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (crosses), exposure split-half slopes C2 (triangles), and the planted -0.020/mag reference (dotted). Right: per-detector slopes."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1043, filters F062 and F158, epochs E1 E2 E3
- Distinct from the program-1043 PSF spatial-variation measurement (position-dependent PSF variation at fixed flux); this entry measures the flux dependence within a detector-exposure
- Distinct program scope from the deep-field and Kepler-tile brighter-fatter measurements (1049/1062/1084 and 1087); no prior 1043 brighter-fatter product was found on disk at freeze time (grep checked 2026-12-14)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1043, F062 and F158, public products via STScI MAST; direct Level-4 catalogues for a frozen stride subset fetched from the public bucket and slimmed by the pipeline, Level-2 cal files only for the frozen pixel subset"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, audit, 1043 slim build, measurement, pixels, figures, entry)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/01_audit.py
    label: "On-disk 1043 inventory audit (counts/schema only, before freezing)"
  - path: findings/code/{ID}/02_build1043.py
    label: "Build the 1043 slim for the frozen stride-3 exposure subset from public Level-4 catalogues"
  - path: findings/code/{ID}/03_measure.py
    label: "Frozen flux-slope measurement per epoch and filter: per-detector and pooled slopes, amplitudes, controls C1-C7, detection rule"
  - path: findings/code/{ID}/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule): Level-2 moment sizes vs catalogue magnitudes per group"
  - path: findings/code/{ID}/05_figures.py
    label: "Amplitude, slope and pixel figures"
  - path: findings/code/{ID}/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Relative PSF size vs magnitude per epoch and filter"
  - path: findings/assets/{ID}/fig_slopes.png
    label: "Pooled and per-detector flux slopes with scramble, spatial and split-half controls"
  - path: findings/assets/{ID}/fig_pixel.png
    label: "Pixel moment sizes vs catalogue magnitudes on the P1 subset per group"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Summary numbers, pooled/per-detector slopes, amplitudes, controls, detection, pixel summary, frozen rules"
  data_inputs: "Direct Level-4 catalogues for the frozen stride-3 subset of 1043 F062/F158 exposures (expected about 66 exposures, all 18 detectors), fetched from the public bucket roman/public/1043/L4 and slimmed in-folder to AB 17.0-21.5 (raws deleted); exposure universe from the sibling deepvar exposure list (read-only, counts only). Level-2 cal files downloaded from the public bucket only for the frozen pixel subset and deleted after extraction. Frozen rules dated 2026-12-14 in the bundle."
summary_rows:
- label: "Sample"
  value: "{nprim} primary rows; {ncells} epoch-filter-detector cells; {ngroups} epoch-filter groups"
  dim: "AB 17.0-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Pooled ln fwhm slopes vs mag"
  value: "range {bmin:+.3f} to {bmax:+.3f} per mag across {ngroups} groups (negative = brighter broader)"
  dim: "Exposure-demeaned within detector; per-group values in Measured"
- label: "Frozen BF gate"
  value: "{npass} of {ngroups} groups PASS"
  dim: "200 magnitude scrambles (C1); spatial-bin demeaning C3; split halves C2; planted recovery C5 in Measured"
- label: "Pixel subset P1"
  value: "frozen pixel rule PASS in {npixpass} of {ngroups} groups (see Measured for n per group)"
  dim: "First subset exposure per group, detectors 1/9/18, Level-2 second moments vs catalogue mag/fwhm"
- label: "Shape controls"
  value: "per-group ellipticity, sharpness and aperture-ratio slopes in Measured"
  dim: "Size trend assessed against shape and aperture-ratio columns on the same stars"
---

# Brighter-fatter test in program 1043 (F062 and F158, epochs E1-E3)

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of the measured point-spread-function size: charge in a
bright pixel repels later charge, so bright stars look broader than faint
ones. This entry measures the flux dependence directly in the Level-4
catalogue size/shape columns (fwhm, semimajor, semiminor, sharpness,
ellipticity, central-aperture fraction), per epoch and filter, in program
1043 (F062 and F158), with a frozen pixel-moment verification subset in
the Level-2 images. It mirrors the deep-field and Kepler-tile
brighter-fatter methods on this distinct program. It is distinct from
the program-1043 PSF spatial-variation measurement in this repository,
which measures how PSF size/shape vary with detector POSITION at a fixed
bright-star sample; here position variation is a confounder and is
removed by spatial-bin demeaning (control C3). No 1043 brighter-fatter
product was found on disk when the rules were frozen (2026-12-14; grep
of code/work/skydex and the Skydex index).

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any 1043 shape-vs-flux
statistic (bundle). The exposure universe is the sibling 191-exposure
F062/F158 list; epoch blocks are the sibling definitions E1
2026-09-20 to 2026-10-08, E2 2026-10-14 to 2026-11-06 and E3
2026-11-11 to 2026-12-06. The frozen subset is every 3rd exposure in
sorted order within each (epoch, filter) (about 66 exposures expected),
all 18 detectors, fetched from the public Level-4 bucket and slimmed to
AB 17.0-21.5 with the full shape columns. The primary sample is AB
17.0-21.0, S/N>50, neighbour beyond 1 arcsec, not extended, 20 px from a
detector edge, no flag cuts ({nprim} primary rows, {ncells} cells,
{ngroups} groups). The estimator is the slope of each catalogue
observable against magnitude after demeaning both by (program, filter,
detector, exposure), so exposure seeing, detector reference size and
the magnitude mix of each exposure cannot drive it. The headline
observable is ln fwhm; semimajor/semiminor, sharpness, ellipticity and
ln(aper01/psf_flux) are measured identically. Controls: 200 within-cell
magnitude scrambles (C1, binding null), exposure split halves (C2),
4x4 spatial-bin demeaning (C3), bright/faint subrange slopes (C4),
planted slopes (C5, synthetic validation through the estimator),
per-exposure slope vs faint-star seeing proxy (C6), and the
aperture-ratio column (C7). A group is called a BF-signal only if it
passes the frozen gate in the bundle (scramble, spatial demeaning
within a factor 0.5-2 with the same sign, both exposure halves
negative). Filter-level pooled slopes across epochs are reported only
beside their epoch splits: {filt_txt}

## Measured

{measured_txt}

Secondary sensitivity sample (S/N>20, AB 17.0-21.5, pooled slopes only;
reported beside the primary per group above, never substituted).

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
planted-slope recovery at the frozen bands (C5). Limits: the slim
truncates at AB 17.0, so the bright/saturated regime where
brighter-fatter is strongest is not measured here and nothing is
extrapolated to it; the exposure subset is a deterministic stride-3
subset of the sibling 191-exposure F062/F158 universe, not the full
program; the other 1043 filters (F087, F106, F129, F146, F184, F213;
88 exposures each in the bucket index) are not measured here;
catalogue fwhm/semimajor are Level-4 fit outputs, not raw moments
(only the P1 subset is pixel-measured); per-detector claims are
descriptive (the frozen gate is at the epoch-filter group level); no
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
                 "pixel_summary.csv", "pixel_counts.csv", "exposures_1043_subset.csv",
                 "build_log.csv", "audit.json"):
        try:
            parts.append(f"### {name}\n" + open(f"{WORK}/{name}").read())
        except Exception as e:
            parts.append(f"### {name}\n(missing: {e})")
    parts.append("### RULES.md\n" + open(f"{WORK}/RULES.md").read())
    bundle = "\n".join(parts)
    with open(f"{SKY}/tables_bundle.txt", "w") as fh:
        fh.write(bundle)
    for fn in ("fig_amplitudes.png", "fig_slopes.png", "fig_pixel.png"):
        src = f"{WORK}/{fn}"
        if os.path.exists(src):
            shutil.copy(src, f"{SKY}/{fn}")
    print(f"entry written: {SKY}/{ID}.md")
    print(f"primary rows {nprim}, cells {ncells}, groups {ngroups}, BF pass {npass} of {ngroups}, pixel pass {npixpass}")
    print("SUMMARY_DONE")


if __name__ == "__main__":
    main()
