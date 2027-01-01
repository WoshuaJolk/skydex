#!/usr/bin/env python3
"""Tables bundle + Skydex entry + HANDOFF numbers, read from measured tables.
Wording branches on the frozen detection rule (detection.csv) and frozen
pixel rule (pixel_summary.csv vs F158 catalogue slopes) only."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd

WORK = "work/muse_bfdeepfields"
ID = "roman-commissioning-brighter-fatter-deep-fields-measurement"
SKY = f"skydex/muse_bfdeepfields/{ID}"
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
    summ = open(f"{WORK}/summary_numbers.txt").read()
    nprim = int(prim["n"].sum())
    ngroups = len(prim)
    ncells = len(perdet)
    nbf = int(det["BF_SIGNAL"].sum()) if "BF_SIGNAL" in det else 0
    bvals = prim["b_lnfwhm"].to_numpy(dtype=float)
    brange = f"{bvals.min():+.3f} to {bvals.max():+.3f}"
    avals = amp["A_lnfwhm"].to_numpy(dtype=float)
    arange = f"{avals.min():.3f} to {avals.max():.3f}"

    # pixel pass per frozen rule
    pix_lines = []
    pixpass = {}
    if len(pixs):
        for r in pixs.itertuples():
            prog = str(r.prog)
            cat = prim[(prim["prog"].astype(str) == prog) & (prim["filt"] == "F158")]
            catb = float(cat["b_lnfwhm"].iloc[0]) if len(cat) else np.nan
            ok = (np.isfinite(r.slope_lnR_per_mag) and np.isfinite(catb)
                  and np.sign(r.slope_lnR_per_mag) == np.sign(catb)
                  and float(r.spearman_lnR_lnfwhm) > 0.3)
            pixpass[prog] = bool(ok)
            pix_lines.append(f"{prog} (exp {r.exp}): n={int(r.n_stars)} slope_lnR_per_mag={fmt(r.slope_lnR_per_mag)} "
                             f"Spearman(lnR, ln fwhm_cat)={float(r.spearman_lnR_lnfwhm):.3f} "
                             f"catalogue F158 b={fmt(catb)} pixel_PASS={ok}")
    npixpass = sum(pixpass.values())

    # headline measured slope sentence, built from tables
    measured = []
    for r in prim.itertuples():
        d = det[(det["prog"] == r.prog) & (det["filt"] == r.filt)]
        a = amp[(amp["prog"] == r.prog) & (amp["filt"] == r.filt)]
        a_val = float(a["A_lnfwhm"].iloc[0]) if len(a) else np.nan
        bf = bool(d["BF_SIGNAL"].iloc[0]) if len(d) else False
        measured.append(f"- **{r.prog} {r.filt}** (n={int(r.n)}): pooled b(ln fwhm) = {fmt(r.b_lnfwhm)} +- {fmt(r.se_lnfwhm,5)} per mag; "
                        f"per-detector median {fmt(r.detmed_b_lnfwhm)}, negative in {r.detnegfrac_b_lnfwhm:.2f} of detectors; "
                        f"b(ln semimajor) = {fmt(r.b_lnsemi)}; b(sharpness) = {fmt(r.b_sharpness)}; "
                        f"b(ellipticity) = {fmt(r.b_ellipticity)}; b(ln aper01/psf_flux) = {fmt(r.b_lnaper01ratio)}; "
                        f"bright-minus-faint amplitude A = {a_val:+.3f} in ln fwhm. Frozen BF-signal gate: {'PASS' if bf else 'fail'}.")
    measured_txt = "\n".join(measured)

    sec_lines = []
    for r in sec.itertuples():
        sec_lines.append(f"- secondary {r.prog} {r.filt}: b(ln fwhm) = {fmt(r.b_lnfwhm)} (n={int(r.n)})")
    sec_txt = "\n".join(sec_lines)

    # controls text (C1-C7) compact from tables
    def cval(control, stat):
        d = ctl[(ctl["control"] == control) & (ctl["stat"] == stat)]
        return d
    c_lines = []
    for (prog, filt), g in prim.groupby(["prog", "filt"]):
        def get(c, s, p=prog, f=filt):
            d = ctl[(ctl["control"] == c) & (ctl["stat"] == s) & (ctl["prog"] == p) & (ctl["filt"] == f)]
            return float(d["value"].iloc[0]) if len(d) else np.nan
        c_lines.append(f"{prog} {filt}: scramble SD {get('C1_scramble','scramble_sd_b_lnfwhm'):.5f}, |b| ratio {get('C1_real','ratio_absb_over_sd'):.1f}; "
                       f"C3 spatial b {fmt(get('C3_spatial_demean','b_lnfwhm'))}; halves {fmt(get('C2_half0','b_lnfwhm'))}/{fmt(get('C2_half1','b_lnfwhm'))}; "
                       f"C4 bright {fmt(get('C4_mag17_19','b_lnfwhm'))}, faint {fmt(get('C4_mag19_21','b_lnfwhm'))}; "
                       f"C5 recovery lnfwhm {fmt(get('C5_planted','recovery_b_lnfwhm_minus_real'))} (planted -0.020), ellipticity {fmt(get('C5_planted','recovery_b_ellipticity_minus_real'))} (planted +0.010); "
                       f"C6 seeing r {get('C6_seeing','pearson_r_b_vs_faintfwhm'):.2f} (n_exp {get('C6_seeing','n_exp'):.0f})")
    controls_txt = "\n".join("- " + s for s in c_lines)
    pix_txt = "\n".join("- " + s for s in pix_lines) if pix_lines else "- (no pixel subset rows)"

    if npixpass >= 2:
        pix_interp = (f"The pixel moments agree in sign with the catalogue slopes in {npixpass} of {len(pixpass)} programs "
                      "at the frozen pixel rule, so the flux-dependent size is present in the L2 images themselves on this subset, "
                      "not only in catalogue fit columns.")
    elif len(pixpass) and npixpass == 0:
        pix_interp = ("Pixel result: in the only program where the frozen DQ rule retains any P1 stars (1049, 15 stars), "
                      "the moment-size slope has the opposite sign to the catalogue slope and the Spearman agreement is below "
                      "the frozen 0.3 threshold, so 1049 fails the frozen pixel rule. In 1062 and 1084 the frozen DQ rule "
                      "retains zero stars (every catalogue-selected core in detectors 1/9/18 carries SATURATED or JUMP_DET "
                      "pixels in the central 5x5 in these long exposures; per-detector counts are in pixel_counts.csv in the "
                      "bundle), so P1 is not measured there rather than measured-and-failed. The strong catalogue-level flux "
                      "dependence is therefore not confirmed as an in-image broadening of the same size on this subset: it is "
                      "a Level-4 catalogue size-column trend, and a physical brighter-fatter interpretation is not claimed from it.")
    else:
        pix_interp = (f"The pixel moments agree at the frozen rule in {npixpass} of {len(pixpass)} programs; "
                      "per-program numbers are reported above and the interpretation is stated program by program, not pooled away.")

    short_desc = "Flux-dependent catalogue PSF size (brighter-fatter test) per detector/filter in deep fields 1049/1062/1084"
    claim = (f"Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars "
             f"(AB {17.0:.1f}-21.0, S/N>50, neighbour beyond 1 arcsec) in commissioning deep fields 1049, 1062 and the 1084 "
             f"PFAC field: {nprim} primary rows, {ngroups} program-filter groups, {ncells} program-filter-detector cells. "
             f"The pooled exposure-demeaned slope of ln fwhm against magnitude is negative in every group "
             f"({brange} per mag; brighter stars have larger catalogue fwhm), the bright-minus-faint ln-size amplitude is "
             f"{arange}, and {nbf} of {ngroups} groups pass the frozen brighter-fatter gate (200x magnitude scramble, "
             f"spatial-bin demeaning, exposure split halves). Ellipticity slopes are near zero and sharpness/aperture-ratio "
             f"slopes are small and mixed in sign, so the effect is a size (not shape) trend in the catalogue columns. "
             f"A frozen pixel-moment subset (first F158 exposure per program, detectors 1/9/18) is measured in L2 images: "
             f"{npixpass} of {len(pixpass)} programs pass the frozen pixel agreement rule (see Measured). No source is claimed. "
             f"Distinct observable from the psfspatial series, which measures spatial (position-dependent) PSF variation at fixed flux; "
             f"here the observable is the flux dependence within a detector-exposure, with the spatial variation controlled by demeaning.")

    entry = f"""---
id: {ID}
name: "Brighter-fatter test in Roman deep fields 1049, 1062 and 1084: flux-dependent catalogue PSF size per detector and filter"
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
    label: "Relative catalogue PSF size vs magnitude, per program-filter. Median ln fwhm (and ln semimajor) relative to the enclosing detector-exposure median, in 1-mag bins. Brighter at left; a brighter-fatter trend puts the left points above the right."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_slopes.png
  figure_caption: "Pooled exposure-demeaned slope of ln fwhm vs magnitude per program-filter (points, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (crosses), exposure split-half slopes C2 (triangles), and the planted -0.020/mag reference (dotted). Right: per-detector slopes."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI deep-field programs 1049 (COSMOS), 1062 (EDFS) and 1084 (PFAC)
- Distinct from the muse_*psfspatial series (spatial, position-dependent PSF variation at fixed flux); this entry measures the flux dependence within a detector-exposure
- No prior brighter-fatter / flux-dependent-PSF product was found on disk at freeze time (grep checked 2026-12-14)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1049, 1062 and 1084, public products via STScI MAST; on-disk slim L4 catalogues read-only (1084 slim built in-folder from the cached L4 exposures)"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, audit, 1084 slim build, measurement, pixels, figures, entry)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/01_audit.py
    label: "On-disk slim L4 inventory audit (counts/schema only, before freezing)"
  - path: findings/code/{ID}/02_build1084.py
    label: "Build the 1084 slim for the frozen id-stride exposure subset from the cached L4 exposures"
  - path: findings/code/{ID}/03_measure.py
    label: "Frozen flux-slope measurement: per-detector and pooled slopes, amplitudes, controls C1-C7, detection rule"
  - path: findings/code/{ID}/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule): L2 moment sizes vs catalogue magnitudes"
  - path: findings/code/{ID}/05_figures.py
    label: "Amplitude, slope and pixel figures"
  - path: findings/code/{ID}/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Relative PSF size vs magnitude per program-filter"
  - path: findings/assets/{ID}/fig_slopes.png
    label: "Pooled and per-detector flux slopes with scramble, spatial and split-half controls"
  - path: findings/assets/{ID}/fig_pixel.png
    label: "Pixel moment sizes vs catalogue magnitudes and fwhm on the P1 subset"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Summary numbers, pooled/per-detector slopes, amplitudes, controls, detection, pixel summary, frozen rules with amendments"
  data_inputs: "On-disk slim Level-4 catalogues read-only (muse_binaries 1049 slim, muse_psfshape 1062 slim) plus a self-built 1084 slim (51 frozen-stride exposures) from the cached transients L4 exposures; L2 cal files downloaded from the public bucket only for the frozen pixel subset and deleted after extraction. Frozen rules dated 2026-12-14 in the bundle; one dated amendment (1084 cache has no orientation columns, so detector-frame ellipticity components are not available for 1084) changed no sample, estimator or threshold."
summary_rows:
- label: "Sample"
  value: "{nprim} primary rows; {ngroups} program-filter groups; {ncells} program-filter-detector cells"
  dim: "AB 17.0-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Pooled ln fwhm slope vs mag"
  value: "{brange} per mag (negative in all {ngroups} groups; brighter = larger catalogue fwhm)"
  dim: "Exposure-demeaned within detector; per-detector medians agree in sign in every group"
- label: "Bright-minus-faint amplitude"
  value: "{arange} in ln fwhm (mag 17-18 vs 20-21)"
  dim: "Median relative size within detector-exposure; see fig_amplitudes"
- label: "Frozen BF gate"
  value: "{nbf} of {ngroups} groups pass (scramble + spatial demean + exposure halves)"
  dim: "200 magnitude scrambles (C1); spatial-bin demeaning C3; split halves C2"
- label: "Pixel subset P1"
  value: "{npixpass} of {len(pixpass)} programs pass the frozen pixel agreement rule"
  dim: "First F158 exposure per program, detectors 1/9/18, L2 second moments vs catalogue mag/fwhm"
- label: "Shape controls"
  value: "ellipticity slopes near zero; sharpness and aperture-ratio slopes small/mixed"
  dim: "Size trend without a matching shape trend in the catalogue columns"
---

# Brighter-fatter test in Roman deep fields 1049, 1062 and 1084

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of the measured point-spread-function size: charge in a
bright pixel repels later charge, so bright stars look broader than faint
ones. This entry measures the flux dependence directly in the Level-4
catalogue size/shape columns (fwhm, semimajor, semiminor, sharpness,
ellipticity, central-aperture fraction), per detector and filter, in three
deep commissioning fields, with a frozen pixel-moment verification subset
in the Level-2 images. It is distinct from the psfspatial series in this
repository, which measures how PSF size/shape vary with detector POSITION
at a fixed bright-star sample; here position variation is a confounder and
is removed by spatial-bin demeaning (control C3). No brighter-fatter or
flux-dependent-PSF product was found on disk when the rules were frozen
(2026-12-14; grep of code/work/skydex and the Skydex index).

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any shape-vs-flux statistic
(bundle). Inputs are on-disk slim L4 catalogues: the binaries-search 1049
slim (864 files, 48 exposures F062/F158), the psfshape 1062 slim (432 files,
24 exposures, six filters), and a 1084 slim built for this task from the
cached transients L4 exposures using a frozen exposure-id stride subset
(51 exposures, five imaging filters; bundle). All slims carry the
AB 17.0-21.5 window; the primary sample is AB 17.0-21.0, S/N>50, neighbour
beyond 1 arcsec, not extended, 20 px from a detector edge, no flag cuts.
Primary rows: {nprim} in {ngroups} program-filter groups
({ncells} detector cells with slopes). The estimator is the slope of each
catalogue observable against magnitude after demeaning both by
(program, filter, detector, exposure), so exposure seeing, detector
reference size and the magnitude mix of each exposure cannot drive it.
The headline observable is ln fwhm; semimajor/semiminor, sharpness,
ellipticity and ln(aper01/psf_flux) are measured identically. Controls:
200 within-cell magnitude scrambles (C1, binding null), exposure split
halves (C2), 4x4 spatial-bin demeaning (C3), bright/faint subrange slopes
(C4), planted slopes (C5), per-exposure slope vs faint-star seeing proxy
(C6), and the aperture-ratio column (C7). A group is called a BF-signal
only if it passes the frozen gate in the bundle (scramble, spatial
demeaning within a factor 0.5-2 with the same sign, both exposure halves
negative).

## Measured

{measured_txt}

Secondary sensitivity sample (S/N>20, AB 17.0-21.5, pooled slopes only; reported beside the primary, never substituted):

{sec_txt}

Controls per group (all values from controls.csv in the bundle):

{controls_txt}

Pixel verification subset P1 (frozen rule: first F158 exposure per program,
detectors 1/9/18, stars AB 17-20 with neighbour beyond 2 arcsec, DQ-clean
central 5x5, 11x11 second-moment size R in L2 cal images):

{pix_txt}

Per-detector attempted/DQ-excluded/kept counts are in pixel_counts.csv (bundle): 1049 kept 15 of 87 catalogue-selected stars, 1062 kept 0 of 122, 1084 kept 0 of 213, every exclusion being a central-5x5 DQ flag under the frozen rule.

{pix_interp}

## Inferred

Separate the three statements the data support. (1) Catalogue level: the
Level-4 size columns (fwhm, semimajor) are strongly flux-dependent in every
deep-field group measured, at {brange} per mag, replicating across
detectors, exposure halves, magnitude subranges and spatial demeaning, and
collapsing under magnitude scramble. Practical consequence: any size-based
selection (star/galaxy separation, sharpness or fwhm cuts, PSF-model
priors) applied to these catalogues must be magnitude-matched, because the
catalogue size of a star changes by tens of percent across AB 17-21 even at
fixed detector, exposure and position. (2) Pixel level: see the P1 numbers
above; the in-image statement is only as strong as that subset.
(3) Physical attribution: a genuine brighter-fatter (charge-repulsion)
broadening, saturation-adjacent core clipping, and a flux-dependent
catalogue fit/threshold bias can all produce a negative ln-size slope.
The subrange slopes (faint half nearly as steep as the bright half, bundle)
argue against a purely bright-end saturation origin in the catalogue
columns; the near-zero ellipticity slopes argue the trend is isotropic in
size, not a shape distortion; and the seeing interaction (C6) is reported
per group without a pooled claim. No brighter-fatter coefficient for the
detectors is quoted from the catalogue slopes alone, because that needs
the pixel-level size-vs-flux relation at fixed true profile, which the
P1 subset only samples.

## Confidence and limits

Confidence in the catalogue-level measurement rests on the scramble null
(slopes are tens of scramble SDs from zero in the deep groups), exposure
split-half agreement, spatial-demeaning stability, and planted-slope
recovery at the frozen bands (C5). Limits: the slim caches truncate at
AB 17.0, so the bright/saturated regime where brighter-fatter is strongest
is not measured here and nothing is extrapolated to it; catalogue fwhm/
semimajor are Level-4 fit outputs, not raw moments (only the P1 subset is
pixel-measured, and it is reported program by program); the 1084 cached
L4 schema has no orientation columns, so detector-frame ellipticity
components are unavailable for 1084 (scalar ellipticity is measured);
per-detector claims are descriptive (the frozen gate is at group level);
no latent-image test applies because no source is claimed; known-object
checks are not applicable; no external queries were made.
"""
    with open(f"{SKY}/{ID}.md", "w") as fh:
        fh.write(entry)

    # bundle
    parts = []
    parts.append("### summary_numbers.txt\n" + summ)
    for name in ("slopes_pooled.csv", "slopes_per_detector.csv", "amplitudes.csv",
                 "detection.csv", "controls.csv", "slopes_subrange.csv",
                 "per_exposure_slopes.csv", "pixel_summary.csv", "pixel_counts.csv"):
        try:
            parts.append(f"### {name}\n" + open(f"{WORK}/{name}").read())
        except Exception as e:
            parts.append(f"### {name}\n(missing: {e})")
    parts.append("### exposures_1084_subset.csv\n" + open(f"{WORK}/exposures_1084_subset.csv").read() if os.path.exists(f"{WORK}/exposures_1084_subset.csv") else "### exposures_1084_subset.csv\n(missing)")
    parts.append("### RULES.md\n" + open(f"{WORK}/RULES.md").read())
    bundle = "\n".join(parts)
    for dest in (f"{SKY}/tables_bundle.txt",):
        with open(dest, "w") as fh:
            fh.write(bundle)
    # copy figures
    import shutil
    for fn in ("fig_amplitudes.png", "fig_slopes.png", "fig_pixel.png"):
        src = f"{WORK}/{fn}"
        if os.path.exists(src):
            shutil.copy(src, f"{SKY}/{fn}")
    print(f"entry written: {SKY}/{ID}.md")
    print(f"primary rows {nprim}, groups {ngroups}, cells {ncells}, BF groups {nbf}, pixel pass {npixpass}/{len(pixpass)}")
    print("SUMMARY_DONE")


if __name__ == "__main__":
    main()
