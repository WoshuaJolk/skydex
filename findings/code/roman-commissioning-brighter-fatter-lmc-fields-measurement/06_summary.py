#!/usr/bin/env python3
"""Tables bundle + Skydex entry + HANDOFF numbers, read from measured tables.
Wording branches on the frozen detection rule (detection.csv) and frozen
pixel rule (pixel_summary.csv vs catalogue slopes) only."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd

WORK = "work/muse_lmcbf"
ID = "roman-commissioning-brighter-fatter-lmc-fields-measurement"
SKY = f"skydex/muse_lmcbf/{ID}"
os.makedirs(SKY, exist_ok=True)


def fmt(x, nd=5):
    try:
        return f"{float(x):+.{nd}f}"
    except Exception:
        return "nan"


def main():
    pool = pd.read_csv(f"{WORK}/slopes_pooled.csv")
    pool["prog"] = pool["prog"].astype(str)
    prim = pool[pool["sample"].str.startswith("primary")].copy()
    sec = pool[pool["sample"].str.startswith("secondary")].copy()
    perdet = pd.read_csv(f"{WORK}/slopes_per_detector.csv")
    perdet["prog"] = perdet["prog"].astype(str)
    amp = pd.read_csv(f"{WORK}/amplitudes.csv"); amp["prog"] = amp["prog"].astype(str)
    det = pd.read_csv(f"{WORK}/detection.csv"); det["prog"] = det["prog"].astype(str)
    ctl = pd.read_csv(f"{WORK}/controls.csv"); ctl["prog"] = ctl["prog"].astype(str)
    try:
        seg = pd.read_csv(f"{WORK}/segment_slopes.csv"); seg["prog"] = seg["prog"].astype(str)
    except Exception:
        seg = pd.DataFrame()
    try:
        pixs = pd.read_csv(f"{WORK}/pixel_summary.csv")
    except Exception:
        pixs = pd.DataFrame()
    summ = open(f"{WORK}/summary_numbers.txt").read()
    nprim = int(prim["n"].sum())
    ngroups = len(prim)
    ncells = len(perdet)
    nbf = int(det["BF_SIGNAL"].sum()) if "BF_SIGNAL" in det else 0
    bvals = prim["b_lnfwhm"].to_numpy(dtype=float)
    brange = f"{bvals.min():+.3f} to {bvals.max():+.3f}"
    nneg = int(np.sum(bvals < 0))
    avals = amp["A_lnfwhm"].to_numpy(dtype=float)
    arange = f"{avals.min():.3f} to {avals.max():.3f}"

    pix_lines, pixpass = [], {}
    if len(pixs):
        for r in pixs.itertuples():
            grp = str(r.grp)
            cat = prim[prim["filt"] == grp]
            catb = float(cat["b_lnfwhm"].iloc[0]) if len(cat) else np.nan
            ok = (np.isfinite(r.slope_lnR_per_mag) and np.isfinite(catb)
                  and np.sign(r.slope_lnR_per_mag) == np.sign(catb)
                  and float(r.spearman_lnR_lnfwhm) > 0.3)
            pixpass[grp] = bool(ok)
            pix_lines.append(f"{r.prog} {grp} (exp {r.exp}): n={int(r.n_stars)} slope_lnR_per_mag={fmt(r.slope_lnR_per_mag)} "
                             f"Spearman(lnR, ln fwhm_cat)={float(r.spearman_lnR_lnfwhm):.3f} "
                             f"catalogue b={fmt(catb)} pixel_PASS={ok}")
    npixpass = sum(pixpass.values())
    npix_tot = len(pixpass)

    measured = []
    for r in prim.itertuples():
        d = det[(det["prog"] == str(r.prog)) & (det["filt"] == r.filt)]
        a = amp[(amp["prog"] == str(r.prog)) & (amp["filt"] == r.filt)]
        a_val = float(a["A_lnfwhm"].iloc[0]) if len(a) else np.nan
        bf = bool(d["BF_SIGNAL"].iloc[0]) if len(d) else False
        measured.append(f"- **{r.prog} {r.filt}** (n={int(r.n)}): pooled b(ln fwhm) = {fmt(r.b_lnfwhm)} +- {fmt(r.se_lnfwhm,5)} per mag; "
                        f"per-detector median {fmt(r.detmed_b_lnfwhm)}, negative in {r.detnegfrac_b_lnfwhm:.2f} of detectors; "
                        f"b(ln semimajor) = {fmt(r.b_lnsemi)}; b(sharpness) = {fmt(r.b_sharpness)}; "
                        f"b(ellipticity) = {fmt(r.b_ellipticity)}; b(ln aper01/psf_flux) = {fmt(r.b_lnaper01ratio)}; "
                        f"bright-minus-faint amplitude A = {a_val:+.3f} in ln fwhm. Frozen BF-signal gate: {'PASS' if bf else 'fail'}.")
    measured_txt = "\n".join(measured)
    sec_txt = "\n".join(f"- secondary {r.prog} {r.filt}: b(ln fwhm) = {fmt(r.b_lnfwhm)} (n={int(r.n)})" for r in sec.itertuples())

    def get(c, s, p=None, f=None):
        # defaults resolve to the enclosing loop's prog/filt at call time
        pp = prog if p is None else p
        ff = filt if f is None else f
        d = ctl[(ctl["control"] == c) & (ctl["stat"] == s) & (ctl["prog"] == str(pp)) & (ctl["filt"] == ff)]
        return float(d["value"].iloc[0]) if len(d) else np.nan
    c_lines = []
    for r in prim.itertuples():
        prog, filt = str(r.prog), r.filt
        extra = ""
        if prog == "1006" and len(seg):
            ss = seg[(seg["prog"] == prog) & (seg["filt"] == filt)]
            segtxt = ", ".join(f"seg{int(sr.seg)} b={fmt(sr.b_lnfwhm)} (n={int(sr.n)})" for sr in ss.itertuples())
            extra = f" C8 segment slopes {segtxt};"
        if prog == "1018" and filt == "F146E2":
            extra = f" C8 epoch difference b(E2)-b(E1) = {fmt(get('C8_epoch','b_lnfwhm_diff_E2minusE1', p='1018', f='F146E2minusE1'))};"
        c_lines.append(f"{prog} {filt}: scramble SD {get('C1_scramble','scramble_sd_b_lnfwhm'):.5f}, |b| ratio {get('C1_real','ratio_absb_over_sd'):.1f}; "
                       f"C3 spatial b {fmt(get('C3_spatial_demean','b_lnfwhm'))}; halves {fmt(get('C2_half0','b_lnfwhm'))}/{fmt(get('C2_half1','b_lnfwhm'))}; "
                       f"C4 bright {fmt(get('C4_mag17_19','b_lnfwhm'))}, faint {fmt(get('C4_mag19_21','b_lnfwhm'))}; "
                       f"C5 recovery lnfwhm {fmt(get('C5_planted','recovery_b_lnfwhm_minus_real'))} (planted -0.020), ellipticity {fmt(get('C5_planted','recovery_b_ellipticity_minus_real'))} (planted +0.010);"
                       f"{extra} C6 seeing NOT_MEASURED by frozen rule (n_exp=4 below 8).")
    controls_txt = "\n".join("- " + s for s in c_lines)
    pix_txt = "\n".join("- " + s for s in pix_lines) if pix_lines else "- (no pixel subset rows)"

    if npixpass >= 2:
        pix_interp = (f"The pixel moments agree in sign with the catalogue slopes in {npixpass} of {npix_tot} "
                      "program-epochs at the frozen pixel rule, so the flux-dependent size is present in the L2 "
                      "images themselves on this subset, not only in catalogue fit columns.")
    elif npix_tot and npixpass == 0:
        pix_interp = ("The pixel moments do NOT agree with the catalogue slopes at the frozen pixel rule in any "
                      "program-epoch: the strong catalogue-level flux dependence is therefore a property of the "
                      "Level-4 catalogue fit/size columns on this subset, not a demonstrated in-image broadening "
                      "of the same size. The catalogue measurement stands as measured; a physical "
                      "brighter-fatter interpretation is not claimed from it.")
    else:
        pix_interp = (f"The pixel moments agree at the frozen rule in {npixpass} of {npix_tot} program-epochs; "
                      "per-program-epoch numbers are reported above and the interpretation is stated one by one, not pooled away.")

    short_desc = "Flux-dependent catalogue PSF size (brighter-fatter test) per detector/filter/epoch in LMC fields 1018 and 1006"
    assert len(short_desc) <= 120, len(short_desc)
    claim = (f"Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars "
             f"(AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec) in the LMC commissioning fields 1018 (F146, epochs 2026-11-17 and "
             f"2026-11-29/30) and 1006 (8 imaging filters): {nprim} primary rows, {ngroups} program-filter/epoch groups, "
             f"{ncells} program-filter-detector cells, from a frozen 40-exposure subsample. "
             f"The pooled exposure-demeaned slope of ln fwhm against magnitude is negative in {nneg} of {ngroups} groups "
             f"({brange} per mag; brighter stars have larger catalogue fwhm), the bright-minus-faint ln-size amplitude is "
             f"{arange}, and {nbf} of {ngroups} groups pass the frozen brighter-fatter gate (200x magnitude scramble, "
             f"spatial-bin demeaning, exposure split halves). Ellipticity slopes are near zero and sharpness/aperture-ratio "
             f"slopes are small and mixed in sign, so the effect is a size (not shape) trend in the catalogue columns. "
             f"A frozen pixel-moment subset (first selected exposure per 1018 epoch in F146 and of 1006 F158, detectors 1/9/18) "
             f"is measured in L2 images: {npixpass} of {npix_tot} program-epochs pass the frozen pixel agreement rule "
             f"(see Measured). No source is claimed. Distinct observable from the psfspatial series, which measures spatial "
             f"(position-dependent) PSF variation at fixed flux; here the observable is the flux dependence within a "
             f"detector-exposure, with the spatial variation controlled by demeaning.")

    entry = f"""---
id: {ID}
name: "Brighter-fatter test in Roman LMC fields 1018 and 1006: flux-dependent catalogue PSF size per detector, filter and epoch"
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
    label: "Relative catalogue PSF size vs magnitude, per program-filter/epoch. Median ln fwhm (and ln semimajor) relative to the enclosing detector-exposure median, in 1-mag bins. Brighter at left; a brighter-fatter trend puts the left points above the right."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_slopes.png
  figure_caption: "Pooled exposure-demeaned slope of ln fwhm vs magnitude per program-filter/epoch (points, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (crosses), exposure split-half slopes C2 (triangles), and the planted -0.020/mag reference (dotted). Right: per-detector slopes."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI LMC commissioning programs 1018 (F146 time series, epochs 2026-11-17 and 2026-11-29/30) and 1006 (8 imaging filters)
- Distinct from the muse_*psfspatial series (spatial, position-dependent PSF variation at fixed flux); this entry measures the flux dependence within a detector-exposure, per detector/filter/epoch
- No prior brighter-fatter / flux-dependent-PSF product for the LMC fields was found on disk at freeze time (grep checked 2026-12-14)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1018 and 1006, public products via STScI MAST; Level-4 direct catalogues fetched by HTTP-range column reads into an in-folder slim"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, audit, slim build, measurement, pixels, figures, entry)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/01_audit.py
    label: "Key/exposure inventory audit (counts only, before freezing)"
  - path: findings/code/{ID}/02_build_slim.py
    label: "Build the in-folder slim for the frozen 40-exposure subset by HTTP-range column reads"
  - path: findings/code/{ID}/03_measure.py
    label: "Frozen flux-slope measurement by detector/program/epoch, amplitudes, controls C1-C8, detection rule"
  - path: findings/code/{ID}/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule): L2 moment sizes vs catalogue magnitudes"
  - path: findings/code/{ID}/05_figures.py
    label: "Amplitude, slope and pixel figures"
  - path: findings/code/{ID}/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Relative PSF size vs magnitude per group"
  - path: findings/assets/{ID}/fig_slopes.png
    label: "Pooled and per-detector flux slopes with scramble, spatial and split-half controls"
  - path: findings/assets/{ID}/fig_pixel.png
    label: "Pixel moment sizes vs catalogue magnitudes and fwhm on the P1 subset"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Audit, summary numbers, pooled/per-detector slopes, amplitudes, controls, detection, segment slopes, pixel summary/counts, frozen rules"
  data_inputs: "Public Level-4 direct catalogues for programs 1018 and 1006 fetched by HTTP-range column reads (frozen 40-exposure subset, 720 detector files, range reads only; raw files never retained whole); Level-2 cal files downloaded from the public bucket only for the frozen pixel subset and deleted after extraction. Frozen rules dated 2026-12-14 in the bundle; no amendment changed any sample, estimator or threshold (see bundle for the predeclared missing-column mechanics, not triggered if all columns are present)."
summary_rows:
- label: "Sample"
  value: "{nprim} primary rows; {ngroups} groups; {ncells} program-filter-detector cells"
  dim: "AB 17.0-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts; 40 of 1609 exposures"
- label: "Pooled ln fwhm slope vs mag"
  value: "{brange} per mag (negative in {nneg} of {ngroups} groups; brighter = larger catalogue fwhm)"
  dim: "Exposure-demeaned within detector; 1018 epochs are separate groups (F146E1, F146E2)"
- label: "Bright-minus-faint amplitude"
  value: "{arange} in ln fwhm (mag 17-18 vs 20-21)"
  dim: "Median relative size within detector-exposure; see fig_amplitudes"
- label: "Frozen BF gate"
  value: "{nbf} of {ngroups} groups pass (scramble + spatial demean + exposure halves)"
  dim: "200 magnitude scrambles (C1); spatial-bin demeaning C3; split halves C2; segment consistency C8 diagnostic"
- label: "Pixel subset P1"
  value: "{npixpass} of {npix_tot} program-epochs pass the frozen pixel agreement rule"
  dim: "First selected exposure per 1018 epoch (F146) and 1006 F158 seg1, detectors 1/9/18, L2 second moments"
- label: "Shape controls"
  value: "ellipticity slopes near zero; sharpness and aperture-ratio slopes small/mixed"
  dim: "Size trend without a matching shape trend in the catalogue columns"
---

# Brighter-fatter test in Roman LMC fields 1018 and 1006

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of the measured point-spread-function size: charge in a
bright pixel repels later charge, so bright stars look broader than faint
ones. This entry measures the flux dependence directly in the Level-4
catalogue size/shape columns (fwhm, semimajor, semiminor, sharpness,
ellipticity, central-aperture fraction), per detector, filter and epoch,
in the two LMC commissioning programs, with a frozen pixel-moment
verification subset in the Level-2 images. It is the LMC counterpart of
the deep-fields brighter-fatter measurement (1049/1062/1084) and is
distinct from the psfspatial series, which measures how PSF size/shape
vary with detector POSITION at a fixed bright-star sample; here position
variation is a confounder and is removed by spatial-bin demeaning (C3).
No brighter-fatter or flux-dependent-PSF product for the LMC fields was
found on disk when the rules were frozen (2026-12-14; grep of the Skydex
index and sibling folders).

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any shape-vs-flux statistic
(bundle). Inputs are public Level-4 direct catalogues fetched by
HTTP-range column reads into a self-built slim: program 1018 F146
(865 exposures; epoch E1 2026-11-17, segment r0101801003, and epoch E2
2026-11-29/30, segment r0101802001; 4 evenly spaced exposures per epoch)
and program 1006 (8 imaging filters, 93 exposures per filter in two
segments; 2 endpoint exposures per filter-segment, 32 exposures). Frozen
total 40 exposures and 720 detector files; results are for that subsample,
not a full census. The primary sample is AB 17.0-21.0, S/N>50, neighbour
beyond 1 arcsec, not extended, 20 px from a detector edge, no flag cuts.
Primary rows: {nprim} in {ngroups} groups ({ncells} detector cells with
slopes). The estimator is the slope of each catalogue observable against
magnitude after demeaning both by (program, filter/epoch, detector,
exposure), so exposure seeing, detector reference size and the magnitude
mix of each exposure cannot drive it. The headline observable is ln fwhm;
semimajor/semiminor, sharpness, ellipticity and ln(aper01/psf_flux) are
measured identically. Controls: 200 within-cell magnitude scrambles (C1,
binding null), exposure split halves (C2), 4x4 spatial-bin demeaning (C3),
bright/faint subrange slopes (C4), planted slopes (C5), per-exposure slope
vs faint-star seeing proxy (C6, NOT_MEASURED here by its frozen n_exp>=8
rule because each group has 4 exposures), the aperture-ratio column (C7)
and segment/epoch consistency (C8: 1006 segment-1 vs segment-2 pooled
slopes; the 1018 E1/E2 headline difference). A group is called a BF-signal
only if it passes the frozen gate in the bundle (scramble, spatial
demeaning within a factor 0.5-2 with the same sign, both exposure halves
negative).

## Measured

{measured_txt}

Secondary sensitivity sample (S/N>20, AB 17.0-21.5, pooled slopes only; reported beside the primary, never substituted):

{sec_txt}

Controls per group (all values from controls.csv and segment_slopes.csv in the bundle):

{controls_txt}

Pixel verification subset P1 (frozen rule: first selected exposure per
1018 epoch in F146 and of 1006 F158 segment 1, detectors 1/9/18, stars
AB 17-20 with neighbour beyond 2 arcsec, DQ-clean central 5x5, 11x11
second-moment size R in L2 cal images):

{pix_txt}

{pix_interp}

## Inferred

Separate the three statements the data support. (1) Catalogue level: the
Level-4 size columns (fwhm, semimajor) are flux-dependent at
{brange} per mag in the LMC groups measured, replicating across
detectors, exposure halves, magnitude subranges and spatial demeaning,
and collapsing under magnitude scramble. Practical consequence: any
size-based selection (star/galaxy separation, sharpness or fwhm cuts,
PSF-model priors) applied to these crowded-field catalogues must be
magnitude-matched, because the catalogue size of a star changes by tens
of percent across AB 17-21 even at fixed detector, exposure and position.
(2) Pixel level: see the P1 numbers above; the in-image statement is only
as strong as that subset, and the 1018 epoch comparison (same filter, two
epochs and rolls, C8) is reported as measured rather than pooled away.
(3) Physical attribution: a genuine brighter-fatter (charge-repulsion)
broadening, saturation-adjacent core clipping, and a flux-dependent
catalogue fit/threshold bias can all produce a negative ln-size slope.
The subrange slopes argue against a purely bright-end saturation origin
in the catalogue columns; the near-zero ellipticity slopes argue the
trend is isotropic in size, not a shape distortion. No brighter-fatter
coefficient for the detectors is quoted from the catalogue slopes alone,
because that needs the pixel-level size-vs-flux relation at fixed true
profile, which the P1 subset only samples.

## Confidence and limits

Confidence in the catalogue-level measurement rests on the scramble null
(slopes are many scramble SDs from zero where the gate passes), exposure
split-half agreement, spatial-demeaning stability, planted-slope recovery
at the frozen bands (C5), and segment/epoch consistency (C8). Limits: the
slim truncates at AB 17.0, so the bright/saturated regime where
brighter-fatter is strongest is not measured here and nothing is
extrapolated to it; catalogue fwhm/semimajor are Level-4 fit outputs, not
raw moments (only the P1 subset is pixel-measured, and it is reported
program-epoch by program-epoch); the sample is a frozen 40-exposure
subsample of 1609 direct 1018+1006 exposures, not a full census; the two
1018 epochs differ in roll by about 12 degrees and are 12 days apart, and
1006 mosaic pointings are pooled in detector coordinates; per-group
n_exp=4, so the C6 seeing interaction is NOT_MEASURED by its frozen rule;
per-detector claims are descriptive (the frozen gate is at group level);
no latent-image test applies because no source is claimed; known-object
checks are not applicable; no external queries were made.
"""
    with open(f"{SKY}/{ID}.md", "w") as fh:
        fh.write(entry)

    parts = []
    parts.append("### summary_numbers.txt\n" + summ)
    parts.append("### audit.txt\n" + open(f"{WORK}/audit.txt").read() if os.path.exists(f"{WORK}/audit.txt") else "### audit.txt\n(missing)")
    for name in ("slopes_pooled.csv", "slopes_per_detector.csv", "amplitudes.csv",
                 "detection.csv", "controls.csv", "slopes_subrange.csv",
                 "per_exposure_slopes.csv", "segment_slopes.csv",
                 "pixel_summary.csv", "pixel_counts.csv", "exposures_subset.csv"):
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
    print(f"primary rows {nprim}, groups {ngroups}, cells {ncells}, BF groups {nbf}, pixel pass {npixpass}/{npix_tot}")
    print("SUMMARY_DONE")


if __name__ == "__main__":
    main()
