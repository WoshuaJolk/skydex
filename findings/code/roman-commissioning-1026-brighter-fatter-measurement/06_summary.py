#!/usr/bin/env python3
"""Tables bundle + Skydex entry, numbers read from measured tables.
Wording branches on frozen detection rule (detection.csv) and frozen
pixel rule (pixel_summary.csv) only."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd

WORK = "work/muse_1026bf"
ID = "roman-commissioning-1026-brighter-fatter-measurement"
SKY = f"skydex/muse_1026bf/{ID}"
os.makedirs(SKY, exist_ok=True)
EXP = "r0102601001001001001_0001"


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
        pixc = pd.read_csv(f"{WORK}/pixel_counts.csv")
    except Exception:
        pixs = pd.DataFrame(); pixc = pd.DataFrame()
    summ = open(f"{WORK}/summary_numbers.txt").read()
    nprim = int(prim["n"].sum())
    ngroups = len(prim)
    ncells = len(perdet)
    nbf = int(det["BF_SIGNAL"].sum()) if "BF_SIGNAL" in det else 0
    r = prim.iloc[0]
    bval = float(r.b_lnfwhm); seval = float(r.se_lnfwhm)
    aval = float(amp["A_lnfwhm"].iloc[0]) if len(amp) else np.nan
    bf_pass = bool(det["BF_SIGNAL"].iloc[0]) if len(det) else False

    def get(c, s):
        d = ctl[(ctl["control"] == c) & (ctl["stat"] == s)]
        return float(d["value"].iloc[0]) if len(d) else np.nan

    catb = bval
    pix_ok = False
    pix_line = "- (no pixel rows)"
    pix_n = 0
    if len(pixs):
        pr = pixs.iloc[0]
        pix_n = int(pr.n_stars)
        pix_ok = bool(np.isfinite(pr.slope_lnR_per_mag) and np.isfinite(catb)
                      and np.sign(pr.slope_lnR_per_mag) == np.sign(catb)
                      and float(pr.spearman_lnR_lnfwhm) > 0.3)
        pix_line = (f"- 1026 (exp {pr.exp}): n={pix_n} slope_lnR_per_mag={fmt(pr.slope_lnR_per_mag)} "
                    f"Spearman(lnR, ln fwhm_cat)={float(pr.spearman_lnR_lnfwhm):.3f} "
                    f"catalogue pooled b={fmt(catb)} pixel_PASS={pix_ok}")
    pixc_txt = ""
    if len(pixc):
        segs = [f"det{int(x.det)} kept {int(x.n_kept)} of {int(x.n_catalogue)} catalogue-selected ({int(x.n_dq_excluded)} DQ-excluded)"
                for x in pixc.itertuples()]
        pixc_txt = "; ".join(segs)

    if pix_ok:
        pix_interp = ("The pixel moments agree with the catalogue slope at the frozen pixel rule on this subset, "
                      "so a flux-dependent size is present in the L2 images themselves for these stars, not only in "
                      "catalogue fit columns. This is a within-exposure cross-sectional agreement on one epoch; it is "
                      "not an epoch-to-epoch replication, which this program cannot provide.")
    elif pix_n >= 10:
        pix_interp = (f"The pixel subset retains {pix_n} stars under the frozen DQ rule, and the measured moment-size "
                      "slope / Spearman agreement does not meet the frozen pixel rule (see numbers above). The catalogue "
                      "flux dependence is therefore not confirmed as an in-image broadening of the same size on this subset: "
                      "it stands as a Level-4 catalogue size-column trend, and a physical brighter-fatter interpretation "
                      "is not claimed from it.")
    else:
        pix_interp = (f"The frozen DQ rule retains only {pix_n} pixel-subset stars (below the frozen n>=10 measurement "
                      "floor; per-detector counts above), so P1 is not measured rather than measured-and-failed. The "
                      "catalogue trend stands as a Level-4 catalogue size-column measurement only, and no physical "
                      "brighter-fatter attribution is claimed from it.")

    if bf_pass:
        gate_txt = "passes the frozen brighter-fatter gate adapted to one exposure (scramble, spatial demeaning, within-exposure random split halves)"
    else:
        gate_txt = "does not pass the full frozen brighter-fatter gate adapted to one exposure; the pooled slope and its scramble sensitivity are reported as a limits measurement"
    short_desc = "Flux-dependent catalogue PSF size (brighter-fatter test) in the single 1026 F146 exposure, per detector"
    claim = (f"Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars "
             f"(AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec) in program 1026, which has exactly one exposure "
             f"({EXP}, F146, 101.2 s, 18 detectors): {nprim} primary rows, one program-filter group, {ncells} detector cells. "
             f"The pooled detector-demeaned slope of ln fwhm against magnitude is {bval:+.3f} per mag (analytic SE {seval:.5f}; "
             f"brighter stars have larger catalogue fwhm if negative), the bright-minus-faint ln-size amplitude is {aval:+.3f}, "
             f"and the pooled slope {gate_txt}. Ellipticity, sharpness and aperture-ratio slopes are reported beside it as shape controls. "
             f"A frozen pixel-moment subset (same exposure, detectors 1/9/18) is measured in L2 images and {'passes' if pix_ok else 'does not pass'} "
             f"the frozen pixel agreement rule (see Measured). Because there is one exposure, epoch replication and any seeing-interaction "
             f"control are NOT_MEASURED by construction; the slope is a cross-sectional flux slope within detectors of that epoch. No source is claimed. "
             f"Distinct observable from the psfspatial series (spatial variation at fixed flux); here the observable is the flux dependence within a detector, with spatial variation controlled by demeaning. "
             f"This is the 1026 scope only; the deep-field brighter-fatter entry covers 1049/1062/1084.")

    measured = (f"- **1026 F146** (n={nprim}): pooled b(ln fwhm) = {fmt(bval)} +- {fmt(seval)} per mag; "
                f"per-detector median {fmt(r.detmed_b_lnfwhm)}, negative in {r.detnegfrac_b_lnfwhm:.2f} of detectors; "
                f"b(ln semimajor) = {fmt(r.b_lnsemi)}; b(sharpness) = {fmt(r.b_sharpness)}; "
                f"b(ellipticity) = {fmt(r.b_ellipticity)}; b(ln aper01/psf_flux) = {fmt(r.b_lnaper01ratio)}; "
                f"bright-minus-faint amplitude A = {aval:+.3f} in ln fwhm. Frozen BF-signal gate (single-exposure adaptation): "
                f"{'PASS' if bf_pass else 'fail'}.")
    sec_txt = "\n".join(f"- secondary 1026 F146: b(ln fwhm) = {fmt(x.b_lnfwhm)} (n={int(x.n)})" for x in sec.itertuples())
    controls_txt = (f"- 1026 F146: scramble SD {get('C1_scramble','scramble_sd_b_lnfwhm'):.5f}, |b| ratio {get('C1_real','ratio_absb_over_sd'):.1f}; "
                    f"C3 spatial b {fmt(get('C3_spatial_demean','b_lnfwhm'))}; random halves {fmt(get('C2_half0','b_lnfwhm'))}/{fmt(get('C2_half1','b_lnfwhm'))}; "
                    f"C4 bright {fmt(get('C4_mag17_19','b_lnfwhm'))}, faint {fmt(get('C4_mag19_21','b_lnfwhm'))}; "
                    f"C5 recovery lnfwhm {fmt(get('C5_planted','recovery_b_lnfwhm_minus_real'))} (planted -0.020), ellipticity {fmt(get('C5_planted','recovery_b_ellipticity_minus_real'))} (planted +0.010); "
                    f"C6 seeing NOT_MEASURED (n_exp=1)")

    entry = f"""---
id: {ID}
name: "Brighter-fatter test in Roman program 1026: flux-dependent catalogue PSF size in the single F146 exposure"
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
    label: "Relative catalogue PSF size vs magnitude for 1026 F146. Median ln fwhm (and ln semimajor) relative to the enclosing detector median, in 1-mag bins. Brighter at left; a brighter-fatter trend puts the left points above the right."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_slopes.png
  figure_caption: "Pooled detector-demeaned slope of ln fwhm vs magnitude for 1026 F146 (point, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (cross), within-exposure random split-half slopes C2 (triangles; not an exposure split, there is one exposure), and the planted -0.020/mag reference (dotted). Right: per-detector slopes."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI commissioning program 1026 (CAR-174 dark attenuation; exactly one exposure {EXP}, F146, 101.2 s)
- Distinct from the muse_*psfspatial series (spatial, position-dependent PSF variation at fixed flux); this entry measures the flux dependence within a detector of the single epoch
- Distinct from the deep-field brighter-fatter entry (1049/1062/1084); this entry is the 1026 scope only
- No prior 1026 brighter-fatter / flux-dependent-PSF product was found at freeze time (folders absent; other-program bf entries listed in the bundle RULES)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1026, public products via STScI MAST; per-detector Level-4 catalogues fetched from the public bucket and slimmed in-folder for this task"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, audit, fetch and slim, measurement, pixels, figures, entry)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/01_audit.py
    label: "Bucket inventory audit for 1026 (counts only, before freezing): exposure ids and detector files per filter"
  - path: findings/code/{ID}/02_fetch.py
    label: "Fetch and slim the 18 per-detector F146 catalogues of the single exposure"
  - path: findings/code/{ID}/03_measure.py
    label: "Frozen flux-slope measurement: per-detector and pooled slopes, amplitudes, controls C1-C7 (C6 NOT_MEASURED), detection rule"
  - path: findings/code/{ID}/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule): L2 moment sizes vs catalogue magnitudes"
  - path: findings/code/{ID}/05_figures.py
    label: "Amplitude, slope and pixel figures"
  - path: findings/code/{ID}/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Relative PSF size vs magnitude, 1026 F146"
  - path: findings/assets/{ID}/fig_slopes.png
    label: "Pooled and per-detector flux slopes with scramble, spatial and random-half controls"
  - path: findings/assets/{ID}/fig_pixel.png
    label: "Pixel moment sizes vs catalogue magnitudes and fwhm on the P1 subset"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Summary numbers, pooled/per-detector slopes, amplitudes, controls, detection, pixel summary and counts, frozen rules"
  data_inputs: "Public-bucket Level-4 per-detector catalogues for program 1026 (18 files, the single F146 exposure), slimmed in-folder to AB 17.0-21.5; Level-2 cal files downloaded from the public bucket only for the frozen pixel subset and deleted after extraction. Frozen rules dated 2026-12-14 in the bundle."
summary_rows:
- label: "Sample"
  value: "{nprim} primary rows; 1 program-filter group (1026 F146); {ncells} detector cells"
  dim: "AB 17.0-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts; one 101.2 s exposure"
- label: "Pooled ln fwhm slope vs mag"
  value: "{bval:+.3f} per mag (negative = brighter stars have larger catalogue fwhm)"
  dim: "Detector-demeaned within the single exposure; per-detector median {float(r.detmed_b_lnfwhm):+.3f}"
- label: "Bright-minus-faint amplitude"
  value: "{aval:+.3f} in ln fwhm (mag 17-18 vs 20-21)"
  dim: "Median relative size within detector; see fig_amplitudes"
- label: "Frozen BF gate (single-exposure adaptation)"
  value: "{'PASS' if bf_pass else 'fail'} (scramble + spatial demean + random halves)"
  dim: "200 magnitude scrambles within detector (C1); spatial-bin demeaning C3; within-exposure random halves C2; no epoch/seeing control exists"
- label: "Pixel subset P1"
  value: "{'PASS' if pix_ok else 'does not pass'} the frozen pixel agreement rule (n={pix_n} kept)"
  dim: "Single F146 exposure, detectors 1/9/18, L2 second moments vs catalogue mag/fwhm"
- label: "Shape controls"
  value: "ellipticity slope {fmt(r.b_ellipticity)}; sharpness and aperture-ratio slopes in Measured"
  dim: "Size trend assessed beside shape/aperture columns; see Measured"
---

# Brighter-fatter test in Roman program 1026 (single F146 exposure)

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of the measured point-spread-function size: charge in a
bright pixel repels later charge, so bright stars look broader than faint
ones. This entry measures the flux dependence in the Level-4 catalogue
size/shape columns (fwhm, semimajor, semiminor, sharpness, ellipticity,
central-aperture fraction) per detector in program 1026, with a frozen
pixel-moment verification subset in the Level-2 images. Program 1026 has
exactly one exposure in the public products ({EXP}, F146, 101.2 s,
2026-10-23, 18 detectors; audit in the bundle, agreeing with the sibling
1026 audits). That single epoch is the central limit of this entry and is
stated in the claim: the flux slope below is a cross-sectional slope
across stars of different brightness within each detector of that one
epoch. It cannot be an epoch-to-epoch effect, and no seeing control is
possible because there is one exposure (control C6 is NOT_MEASURED,
n_exp=1). The estimator is otherwise the deep-field brighter-fatter
method: detector-demeaned slopes, magnitude scramble within detector, and
spatial-bin demeaning to remove the known position-dependent PSF variation
(the psfspatial observable, a confounder here). The split-half control is
a within-exposure random row split, weaker than the deep-field exposure
split, and is labelled as such everywhere it appears.

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any shape-vs-flux statistic
(bundle), after a counts-only bucket audit confirming one F146 exposure
id with 18 detector catalogues. The 18 per-detector Level-4 catalogues
were fetched from the public bucket and slimmed in-folder (AB 17.0-21.5);
the primary sample is AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec, not
extended, 20 px from a detector edge, no flag cuts. Primary rows:
{nprim} ({ncells} detector cells with slopes). The estimator is the slope
of each catalogue observable against magnitude after demeaning both by
detector (the single exposure makes detector the cell), so detector
reference size and the magnitude mix of each detector cannot drive it.
The headline observable is ln fwhm; semimajor/semiminor, sharpness,
ellipticity and ln(aper01/psf_flux) are measured identically. Controls:
200 within-detector magnitude scrambles (C1, binding null), within-exposure
random split halves (C2, seed frozen; not an exposure split), 4x4
spatial-bin demeaning within detector (C3), bright/faint subrange slopes
(C4), planted slopes (C5), the aperture-ratio column (C7), and C6 seeing
interaction NOT_MEASURED (one exposure). A group is called a BF-signal
only if it passes the frozen gate in the bundle (scramble, spatial
demeaning within a factor 0.5-2 with the same sign, both random halves
negative).

## Measured

{measured}

Secondary sensitivity sample (S/N>20, AB 17.0-21.5, pooled slope only; reported beside the primary, never substituted):

{sec_txt}

Controls (all values from controls.csv in the bundle):

{controls_txt}

Pixel verification subset P1 (frozen rule: the single F146 exposure,
detectors 1/9/18, stars AB 17-20 with neighbour beyond 2 arcsec, DQ-clean
central 5x5, 11x11 second-moment size R in L2 cal images):

{pix_line}

Per-detector pixel counts (catalogue-selected / DQ-excluded / kept):
{pixc_txt}.

{pix_interp}

## Inferred

Separate the statements. (1) Catalogue level, cross-sectional: within
detectors of this one epoch, the Level-4 size columns may be
flux-dependent at the pooled slope above (bright-minus-faint amplitude
{aval:+.3f} in ln fwhm), collapsing under magnitude scramble and stable
under spatial demeaning and the within-exposure halves, if those controls
pass as measured. Practical consequence if so: size-based selections
applied to this catalogue must be magnitude-matched within detector.
(2) Pixel level: see the P1 numbers above; the in-image statement is only
as strong as that subset of three detectors in the same single exposure.
(3) Physical attribution: a genuine brighter-fatter broadening,
saturation-adjacent core clipping, and a flux-dependent catalogue
fit/threshold bias can all produce a negative ln-size slope; the
subrange slopes and near-zero/small shape slopes (bundle) bear on which,
but with one exposure there is no replication across epochs, pointings or
seeing, and no brighter-fatter coefficient is quoted from the catalogue
slope alone. What this entry does not do, by construction: it does not
measure temporal stability, drift, or any seeing dependence, and it does
not transfer the deep-field (1049/1062/1084) result to 1026 or vice versa.

## Confidence and limits

Confidence in the catalogue-level cross-sectional measurement rests on
the scramble null, spatial-demeaning stability, random-half agreement and
planted-slope recovery at the frozen bands (C5), all within the single
epoch. Limits: ONE exposure (101.2 s, F146) — no epoch replication, no
seeing control (C6 NOT_MEASURED), split halves are within-exposure random
rows only; the slim window truncates at AB 17.0, so the bright/saturated
regime is not measured and nothing is extrapolated to it; catalogue fwhm/
semimajor are Level-4 fit outputs, not raw moments (only P1 is
pixel-measured, on detectors 1/9/18 of the same exposure); per-detector
claims are descriptive (the frozen gate is at the single group level);
no latent-image test applies because no source is claimed; known-object
checks are not applicable; no external queries were made.
"""
    with open(f"{SKY}/{ID}.md", "w") as fh:
        fh.write(entry)

    parts = ["### summary_numbers.txt\n" + summ]
    for name in ("slopes_pooled.csv", "slopes_per_detector.csv", "amplitudes.csv",
                 "detection.csv", "controls.csv", "slopes_subrange.csv",
                 "pixel_summary.csv", "pixel_counts.csv", "audit.json", "inventory.json"):
        try:
            parts.append(f"### {name}\n" + open(f"{WORK}/{name}").read())
        except Exception as e:
            parts.append(f"### {name}\n(missing: {e})")
    parts.append("### RULES.md\n" + open(f"{WORK}/RULES.md").read())
    with open(f"{SKY}/tables_bundle.txt", "w") as fh:
        fh.write("\n".join(parts))
    import shutil
    for fn in ("fig_amplitudes.png", "fig_slopes.png", "fig_pixel.png"):
        src = f"{WORK}/{fn}"
        if os.path.exists(src):
            shutil.copy(src, f"{SKY}/{fn}")
    print(f"entry written: {SKY}/{ID}.md")
    print(f"primary rows {nprim}, cells {ncells}, BF_SIGNAL={bf_pass}, pixel pass={pix_ok} n={pix_n}")
    print("SUMMARY_DONE")


if __name__ == "__main__":
    main()
