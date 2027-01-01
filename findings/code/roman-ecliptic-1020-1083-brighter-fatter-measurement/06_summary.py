#!/usr/bin/env python3
"""Tables bundle + Skydex entry + HANDOFF numbers for muse_eclipticbf, read
from measured tables. Wording branches on the frozen detection rule
(detection.csv) and frozen pixel rule (pixel_summary.csv vs the matching
(prog,tclass,F158) catalogue slopes) only."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd

WORK = "work/muse_eclipticbf"
ID = "roman-ecliptic-1020-1083-brighter-fatter-measurement"
SKY = f"skydex/muse_eclipticbf/{ID}"
GROUP = ["prog", "tclass", "filt"]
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
    tclasses = sorted(set(prim["tclass"].astype(str)))
    units_txt = ", ".join(sorted(set(f"{p} {t}" for p, t in zip(prim["prog"], prim["tclass"]))))

    pix_lines = []
    pixpass = {}
    if len(pixs):
        for r in pixs.itertuples():
            prog = str(r.prog); tclass = str(r.tclass)
            cat = prim[(prim["prog"].astype(str) == prog) & (prim["tclass"].astype(str) == tclass) & (prim["filt"] == "F158")]
            catb = float(cat["b_lnfwhm"].iloc[0]) if len(cat) else np.nan
            ok = (np.isfinite(r.slope_lnR_per_mag) and np.isfinite(catb)
                  and np.sign(r.slope_lnR_per_mag) == np.sign(catb)
                  and float(r.spearman_lnR_lnfwhm) > 0.3)
            pixpass[f"{prog} {tclass}"] = bool(ok)
            pix_lines.append(f"{prog} {tclass} (exp {r.exp}): n={int(r.n_stars)} slope_lnR_per_mag={fmt(r.slope_lnR_per_mag)} "
                             f"Spearman(lnR, ln fwhm_cat)={float(r.spearman_lnR_lnfwhm):.3f} "
                             f"catalogue F158 b={fmt(catb)} pixel_PASS={ok}")
    npixpass = sum(pixpass.values())

    measured = []
    for r in prim.itertuples():
        d = det[(det["prog"] == r.prog) & (det["tclass"] == r.tclass) & (det["filt"] == r.filt)]
        a = amp[(amp["prog"] == r.prog) & (amp["tclass"] == r.tclass) & (amp["filt"] == r.filt)]
        a_val = float(a["A_lnfwhm"].iloc[0]) if len(a) else np.nan
        bf = bool(d["BF_SIGNAL"].iloc[0]) if len(d) else False
        measured.append(f"- **{r.prog} {r.tclass} {r.filt}** (n={int(r.n)}): pooled b(ln fwhm) = {fmt(r.b_lnfwhm)} +- {fmt(r.se_lnfwhm,5)} per mag; "
                        f"per-detector median {fmt(r.detmed_b_lnfwhm)}, negative in {r.detnegfrac_b_lnfwhm:.2f} of detectors; "
                        f"b(ln semimajor) = {fmt(r.b_lnsemi)}; b(sharpness) = {fmt(r.b_sharpness)}; "
                        f"b(ellipticity) = {fmt(r.b_ellipticity)}; b(ln aper01/psf_flux) = {fmt(r.b_lnaper01ratio)}; "
                        f"bright-minus-faint amplitude A = {a_val:+.3f} in ln fwhm. Frozen BF-signal gate: {'PASS' if bf else 'fail'}.")
    measured_txt = "\n".join(measured)

    sec_lines = []
    for r in sec.itertuples():
        sec_lines.append(f"- secondary {r.prog} {r.tclass} {r.filt}: b(ln fwhm) = {fmt(r.b_lnfwhm)} (n={int(r.n)})")
    sec_txt = "\n".join(sec_lines)

    c_lines = []
    for (prog, tclass, filt), g in prim.groupby(GROUP):
        def get(c, s, p=prog, t=tclass, f=filt):
            d = ctl[(ctl["control"] == c) & (ctl["stat"] == s) & (ctl["prog"] == p) & (ctl["tclass"] == t) & (ctl["filt"] == f)]
            return float(d["value"].iloc[0]) if len(d) else np.nan
        c_lines.append(f"{prog} {tclass} {filt}: scramble SD {get('C1_scramble','scramble_sd_b_lnfwhm'):.5f}, |b| ratio {get('C1_real','ratio_absb_over_sd'):.1f}; "
                       f"C3 spatial b {fmt(get('C3_spatial_demean','b_lnfwhm'))}; halves {fmt(get('C2_half0','b_lnfwhm'))}/{fmt(get('C2_half1','b_lnfwhm'))}; "
                       f"C4 bright {fmt(get('C4_mag17_19','b_lnfwhm'))}, faint {fmt(get('C4_mag19_21','b_lnfwhm'))}; "
                       f"C5 recovery lnfwhm {fmt(get('C5_planted','recovery_b_lnfwhm_minus_real'))} (planted -0.020), ellipticity {fmt(get('C5_planted','recovery_b_ellipticity_minus_real'))} (planted +0.010); "
                       f"C6 seeing r {get('C6_seeing','pearson_r_b_vs_faintfwhm'):.2f} (n_exp {get('C6_seeing','n_exp'):.0f})")
    controls_txt = "\n".join("- " + s for s in c_lines)
    pix_txt = "\n".join("- " + s for s in pix_lines) if pix_lines else "- (no pixel subset rows)"

    if len(pixpass) and npixpass == len(pixpass):
        pix_interp = (f"The pixel moments agree in sign with the catalogue slopes in all {len(pixpass)} prog-class units "
                      "at the frozen pixel rule, so the flux-dependent size is present in the L2 images themselves on this subset, "
                      "not only in catalogue fit columns.")
    elif len(pixpass) and npixpass == 0:
        pix_interp = ("The pixel moments do NOT agree with the catalogue slopes at the frozen pixel rule in any prog-class unit: "
                      "the catalogue-level flux dependence is therefore a property of the Level-4 catalogue fit/size "
                      "columns on this subset, not a demonstrated in-image broadening of the same size. The catalogue "
                      "measurement stands as measured; a physical brighter-fatter interpretation is not claimed from it.")
    else:
        pix_interp = (f"The pixel moments agree at the frozen rule in {npixpass} of {len(pixpass)} prog-class units; "
                      "per-unit numbers are reported above and the interpretation is stated unit by unit, not pooled away.")

    short_desc = "Flux-dependent catalogue PSF size (brighter-fatter) per detector/filter/exposure-time class, ecliptic 1020/1083"
    if len(short_desc) > 120:
        short_desc = short_desc[:117].rsplit(" ", 1)[0]
    claim = (f"Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars "
             f"(AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec) in ecliptic commissioning programs 1020 and 1083, split by exposure-time "
             f"class ({units_txt}; classes are never pooled): {nprim} primary rows, {ngroups} program-class-filter groups, {ncells} "
             f"program-class-filter-detector cells. The pooled exposure-demeaned slope of ln fwhm against magnitude is "
             f"{'negative in every group' if bool((bvals<0).all()) else f'negative in {int((bvals<0).sum())} of {ngroups} groups'} "
             f"({brange} per mag; negative means brighter stars have larger catalogue fwhm), the bright-minus-faint ln-size amplitude is "
             f"{arange}, and {nbf} of {ngroups} groups pass the frozen brighter-fatter gate (200x magnitude scramble, "
             f"spatial-bin demeaning, exposure split halves). Ellipticity slopes are reported per group beside the size slopes. "
             f"A frozen pixel-moment subset (first selected F158 exposure per program-class unit, detectors 1/9/18) is measured in L2 images: "
             f"{npixpass} of {len(pixpass)} units pass the frozen pixel agreement rule (see Measured). No source is claimed. "
             f"Ecliptic companion to the deep-field brighter-fatter measurement (1049/1062/1084, disjoint programs); distinct observable from the "
             f"ecliptic psfspatial entry, which measures spatial (position-dependent) PSF variation at fixed flux.")

    entry = f"""---
id: {ID}
name: "Brighter-fatter test in Roman ecliptic programs 1020 and 1083: flux-dependent catalogue PSF size per detector, filter and exposure-time class"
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
    label: "Relative catalogue PSF size vs magnitude, per program-class-filter. Median ln fwhm (and ln semimajor) relative to the enclosing detector-exposure median, in 1-mag bins. Brighter at left; a brighter-fatter trend puts the left points above the right. Exposure-time classes are never pooled."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_slopes.png
  figure_caption: "Pooled exposure-demeaned slope of ln fwhm vs magnitude per program-class-filter (points, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (crosses), exposure split-half slopes C2 (triangles), and the planted -0.020/mag reference (dotted). Right: per-detector slopes coloured by program-class. Classes are never pooled."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI ecliptic programs 1020 (120.17 s strip pairs and 306.76 s field visits) and 1083 (294.11 s; strip triples plus stares)
- Ecliptic companion to the deep-field brighter-fatter measurement in programs 1049, 1062 and 1084 (disjoint programs); none of those covers 1020/1083
- Distinct from the ecliptic psfspatial measurement (spatial, position-dependent PSF variation at fixed flux in 1020/1083); this entry measures the flux dependence within a detector-exposure, per exposure-time class
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1020 and 1083 (ecliptic), public products via STScI MAST; slim Level-4 catalogues built by this pipeline from the public bucket by HTTP range reads"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, audit, slim build, measurement, pixels, figures, entry)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/01_audit.py
    label: "Public bucket L4 inventory and per-exposure header (exptime) audit, counts/schema only"
  - path: findings/code/{ID}/02_build_slim.py
    label: "Frozen per-class exposure selection (up to 10 evenly spaced per program-class-filter); HTTP-range slim build"
  - path: findings/code/{ID}/03_measure.py
    label: "Frozen flux-slope measurement: per-detector and pooled slopes per exposure-time class, amplitudes, controls C1-C7, detection rule"
  - path: findings/code/{ID}/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule): L2 moment sizes vs catalogue magnitudes, per program-class unit"
  - path: findings/code/{ID}/05_figures.py
    label: "Amplitude, slope and pixel figures"
  - path: findings/code/{ID}/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Relative PSF size vs magnitude per program-class-filter"
  - path: findings/assets/{ID}/fig_slopes.png
    label: "Pooled and per-detector flux slopes with scramble, spatial and split-half controls, per exposure-time class"
  - path: findings/assets/{ID}/fig_pixel.png
    label: "Pixel moment sizes vs catalogue magnitudes and fwhm on the P1 subset"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Summary numbers, pooled/per-detector slopes, amplitudes, controls, detection, pixel summary, frozen rules with amendments"
  data_inputs: "Public Level-4 catalogues of Roman programs 1020 and 1083 via anonymous range reads of the frozen shape columns only (slim built in-folder; up to 10 evenly spaced exposures per program-class-filter group, all 18 detectors); L2 cal files downloaded from the public bucket only for the frozen pixel subset and deleted after extraction. Frozen rules dated 2026-12-14 in the bundle; exposure-time classes (1020 at 120.17 s and 306.76 s, 1083 at 294.11 s) are carried in every grouping and never pooled."
summary_rows:
- label: "Sample"
  value: "{nprim} primary rows; {ngroups} program-class-filter groups; {ncells} program-class-filter-detector cells"
  dim: "AB 17.0-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts; classes {units_txt}"
- label: "Pooled ln fwhm slope vs mag"
  value: "{brange} per mag (negative in {int((bvals<0).sum())} of {ngroups} groups; brighter = larger catalogue fwhm)"
  dim: "Exposure-demeaned within detector, per exposure-time class; never pooled across classes"
- label: "Bright-minus-faint amplitude"
  value: "{arange} in ln fwhm (mag 17-18 vs 20-21)"
  dim: "Median relative size within detector-exposure; see fig_amplitudes"
- label: "Frozen BF gate"
  value: "{nbf} of {ngroups} groups pass (scramble + spatial demean + exposure halves)"
  dim: "200 magnitude scrambles (C1); spatial-bin demeaning C3; split halves C2"
- label: "Pixel subset P1"
  value: "{npixpass} of {len(pixpass)} program-class units pass the frozen pixel agreement rule"
  dim: "First selected F158 exposure per unit, detectors 1/9/18, L2 second moments vs catalogue mag/fwhm"
- label: "Shape controls"
  value: "ellipticity slopes reported per group beside size slopes; sharpness and aperture-ratio slopes per group"
  dim: "Size trend assessed against shape controls in the catalogue columns"
---

# Brighter-fatter test in Roman ecliptic programs 1020 and 1083

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of the measured point-spread-function size: charge in a
bright pixel repels later charge, so bright stars look broader than faint
ones. This entry measures the flux dependence directly in the Level-4
catalogue size/shape columns (fwhm, semimajor, semiminor, sharpness,
ellipticity, central-aperture fraction), per detector, filter and
EXPOSURE-TIME CLASS, in the ecliptic commissioning programs 1020 and 1083,
with a frozen pixel-moment verification subset in the Level-2 images.
Program 1020 was taken at two exposure times (120.17 s strip pairs and
306.76 s field visits) and program 1083 at one (294.11 s); the classes are
carried in every grouping below and are never pooled, because depth,
saturation distance and catalogue fit behaviour all change with exposure
time. The entry is the ecliptic companion to the deep-field brighter-fatter
measurement (1049/1062/1084, disjoint programs) and is distinct from the
ecliptic spatial-variation entry, which measures how PSF size/shape vary
with detector POSITION at fixed flux; here position variation is a
confounder removed by spatial-bin demeaning (control C3). No
brighter-fatter product for 1020/1083 was found on disk when the rules were
frozen (2026-12-14; Skydex index and sibling-folder greps in the bundle).

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any 1020/1083 shape-vs-flux
statistic (bundle). Inputs are slim L4 catalogues built by this pipeline
from the public bucket by HTTP range reads: per (program, exposure-time
class, filter), up to 10 evenly spaced exposures (sorted by start time),
all 18 detectors, rows with AB 17.0-21.5 (the slim window; the primary
sample below is narrower). Exposure times come from the wfi01 parquet
header metadata in the audit (01_audit.py; header values only, no source
rows read). The primary sample is AB 17.0-21.0, S/N>50, neighbour beyond
1 arcsec, not extended, 20 px from a detector edge, no flag cuts.
Primary rows: {nprim} in {ngroups} program-class-filter groups
({ncells} detector cells with slopes; units: {units_txt}). The estimator
is the slope of each catalogue observable against magnitude after demeaning
both by (program, class, filter, detector, exposure), so exposure seeing,
detector reference size and the magnitude mix of each exposure cannot drive
it. The headline observable is ln fwhm; semimajor/semiminor, sharpness,
ellipticity and ln(aper01/psf_flux) are measured identically. Controls:
200 within-cell magnitude scrambles (C1, binding null), exposure split
halves (C2), 4x4 spatial-bin demeaning (C3), bright/faint subrange slopes
(C4), planted slopes (C5), per-exposure slope vs faint-star seeing proxy
(C6), and the aperture-ratio column (C7). A group is called a BF-signal
only if it passes the frozen gate in the bundle (scramble, spatial
demeaning within a factor 0.5-2 with the same sign, both exposure halves
negative). No slope in this entry pools different exposure-time classes.

## Measured

{measured_txt}

Secondary sensitivity sample (S/N>20, AB 17.0-21.5, pooled per-class-group slopes only; reported beside the primary, never substituted):

{sec_txt}

Controls per group (all values from controls.csv in the bundle):

{controls_txt}

Pixel verification subset P1 (frozen rule: first selected F158 exposure per
program-class unit, detectors 1/9/18, stars AB 17-20 with neighbour beyond
2 arcsec, DQ-clean central 5x5, 11x11 second-moment size R in L2 cal images):

{pix_txt}

{pix_interp}

## Inferred

Separate the statements the data support. (1) Catalogue level: the Level-4
size columns (fwhm, semimajor) flux dependence per program-class-filter
group is in the table above, assessed group by group against the scramble
null, exposure halves, magnitude subranges and spatial demeaning. Practical
consequence: any size-based selection (star/galaxy separation, sharpness or
fwhm cuts, PSF-model priors) applied to these catalogues must be
magnitude-matched (and exposure-time-class-matched), because catalogue size
changes across AB 17-21 at fixed detector, exposure and position.
(2) Pixel level: see the P1 numbers above, unit by unit; the in-image
statement is only as strong as that subset. (3) Physical attribution: a
genuine brighter-fatter (charge-repulsion) broadening, saturation-adjacent
core clipping, and a flux-dependent catalogue fit/threshold bias can all
produce a negative ln-size slope. The subrange slopes, ellipticity slopes
and seeing interaction (C4/C6, bundle) are reported per group without a
pooled claim, and no brighter-fatter coefficient for the detectors is
quoted from the catalogue slopes alone.

## Confidence and limits

Confidence in the catalogue-level measurement rests on the scramble null
(C1), exposure split-half agreement (C2), spatial-demeaning stability (C3),
and planted-slope recovery at the frozen bands (C5). Limits: the slim
window truncates at AB 17.0, so the bright/saturated regime where
brighter-fatter is strongest is not measured here and nothing is
extrapolated to it; catalogue fwhm/semimajor are Level-4 fit outputs, not
raw moments (only the P1 subset is pixel-measured, unit by unit);
exposure-time classes are never pooled, so no single ecliptic slope exists
in this entry and program 1083 (one class) supports no within-program class
comparison; per-detector claims are descriptive (the frozen gate is at
group level); no latent-image test applies because no source is claimed;
known-object checks are not applicable; no external queries were made.
"""
    with open(f"{SKY}/{ID}.md", "w") as fh:
        fh.write(entry)

    parts = []
    parts.append("### summary_numbers.txt\n" + summ)
    for name in ("slopes_pooled.csv", "slopes_per_detector.csv", "amplitudes.csv",
                 "amplitudes_bins.csv", "detection.csv", "controls.csv", "slopes_subrange.csv",
                 "per_exposure_slopes.csv", "pixel_summary.csv", "pixel_counts.csv",
                 "pixel_subset.csv", "selected_exposures.csv"):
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
    print(f"primary rows {nprim}, groups {ngroups}, cells {ncells}, BF groups {nbf}, pixel pass {npixpass}/{len(pixpass)}")
    print("SUMMARY_DONE")


if __name__ == "__main__":
    main()
