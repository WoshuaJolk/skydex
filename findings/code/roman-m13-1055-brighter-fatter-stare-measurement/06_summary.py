#!/usr/bin/env python3
"""Tables bundle + Skydex entry + HANDOFF numbers, read from measured tables.
Wording branches on the frozen detection rule (detection.csv, per date) and
frozen pixel rule (pixel_summary.csv vs per-date catalogue slopes) only."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd

WORK = "work/muse_m13bf"
ID = "roman-m13-1055-brighter-fatter-stare-measurement"
SKY = f"skydex/muse_m13bf/{ID}"
os.makedirs(SKY, exist_ok=True)
DLABEL = {0: "date 0 (2026-10-02)", 1: "date 1 (2026-11-04/05)"}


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
    crowd = pd.read_csv(f"{WORK}/radial_isolation.csv")
    try:
        pixs = pd.read_csv(f"{WORK}/pixel_summary.csv")
    except Exception:
        pixs = pd.DataFrame()
    subs = pd.read_csv(f"{WORK}/exposures_1055_subset.csv")
    n_exp_sub = int(subs["exp"].nunique())
    summ = open(f"{WORK}/summary_numbers.txt").read()
    nprim = int(prim["n"].sum())
    ndates = len(prim)
    ncells = len(perdet)
    nbf = int(det["BF_SIGNAL"].sum()) if "BF_SIGNAL" in det else 0
    bvals = prim["b_lnfwhm"].to_numpy(dtype=float)
    brange = f"{bvals.min():+.3f} to {bvals.max():+.3f}" if len(bvals) else "n/a"
    avals = amp["A_lnfwhm"].to_numpy(dtype=float) if len(amp) else np.array([])
    arange = f"{avals.min():.3f} to {avals.max():.3f}" if len(avals) else "n/a"

    pix_lines, pixpass = [], {}
    if len(pixs):
        for r in pixs.itertuples():
            d = int(r.date)
            cat = prim[prim["date"] == d]
            catb = float(cat["b_lnfwhm"].iloc[0]) if len(cat) else np.nan
            ok = (np.isfinite(r.slope_lnR_per_mag) and np.isfinite(catb)
                  and np.sign(r.slope_lnR_per_mag) == np.sign(catb)
                  and float(r.spearman_lnR_lnfwhm) > 0.3)
            pixpass[d] = bool(ok)
            pix_lines.append(f"date {d} (exp {r.exp}, core detector {int(r.core_det)}): n={int(r.n_stars)} "
                             f"slope_lnR_per_mag={fmt(r.slope_lnR_per_mag)} "
                             f"Spearman(lnR, ln fwhm_cat)={float(r.spearman_lnR_lnfwhm):.3f} "
                             f"catalogue pooled b={fmt(catb)} pixel_PASS={ok}; "
                             f"inner (r<180 arcsec) n={int(r.n_r_lt180)} slope={fmt(r.slope_lnR_r_lt180)}, "
                             f"outer (r>=180 arcsec) n={int(r.n_r_ge180)} slope={fmt(r.slope_lnR_r_ge180)}")
    npixpass = sum(pixpass.values())
    pix_txt = "\n".join("- " + s for s in pix_lines) if pix_lines else "- (no pixel subset rows)"
    if len(pixpass) == 2 and npixpass == 2:
        pix_interp = ("The pixel moments agree in sign with the catalogue slopes at the frozen pixel rule on both dates, "
                      "so a flux-dependent size is present in the L2 images themselves on this subset, not only in catalogue fit columns.")
    elif len(pixpass) and npixpass == 0:
        pix_interp = ("The pixel moments do NOT agree with the catalogue slopes at the frozen pixel rule on either date: "
                      "the catalogue-level flux dependence is therefore a property of the Level-4 catalogue fit/size "
                      "columns on this subset, not a demonstrated in-image broadening of the same size. The catalogue "
                      "measurement stands as measured; a physical brighter-fatter interpretation is not claimed from it.")
    else:
        pix_interp = (f"The pixel moments agree at the frozen rule on {npixpass} of {len(pixpass)} dates; per-date numbers are "
                      "reported above and the interpretation is stated date by date, not pooled away.")

    measured = []
    for r in prim.itertuples():
        d = int(r.date)
        dd = det[det["date"] == d]
        a = amp[amp["date"] == d]
        a_val = float(a["A_lnfwhm"].iloc[0]) if len(a) else np.nan
        bf = bool(dd["BF_SIGNAL"].iloc[0]) if len(dd) else False
        comps = ""
        if len(dd):
            x = dd.iloc[0]
            comps = (f" gate components scramble={bool(x['pass_scramble'])} spatial={bool(x['pass_spatial'])} "
                     f"halves={bool(x['pass_halves'])} crowding={bool(x['pass_crowding'])}")
        measured.append(f"- **{DLABEL.get(d, 'date '+str(d))}** (n={int(r.n)}): pooled b(ln fwhm) = {fmt(r.b_lnfwhm)} +- {fmt(r.se_lnfwhm,5)} per mag; "
                        f"per-detector median {fmt(r.detmed_b_lnfwhm)}, negative in {r.detnegfrac_b_lnfwhm:.2f} of detectors; "
                        f"b(ln semimajor) = {fmt(r.b_lnsemi)}; b(sharpness) = {fmt(r.b_sharpness)}; "
                        f"b(ellipticity) = {fmt(r.b_ellipticity)}; b(ln aper01/psf_flux) = {fmt(r.b_lnaper01ratio)}; "
                        f"bright-minus-faint amplitude A = {a_val:+.3f} in ln fwhm. Frozen BF-signal gate: {'PASS' if bf else 'fail'}.{comps}")
    measured_txt = "\n".join(measured)
    sec_lines = [f"- secondary date {int(r.date)}: b(ln fwhm) = {fmt(r.b_lnfwhm)} (n={int(r.n)})" for r in sec.itertuples()]
    sec_txt = "\n".join(sec_lines) if sec_lines else "- (no secondary rows)"

    c_lines = []
    for d in sorted(prim["date"].unique()):
        def get(c, s, dd=int(d)):
            s2 = ctl[(ctl["control"] == c) & (ctl["stat"] == s) & (ctl["date"] == dd)]
            return float(s2["value"].iloc[0]) if len(s2) else np.nan
        c_lines.append(f"date {int(d)}: scramble SD {get('C1_scramble','scramble_sd_b_lnfwhm'):.5f}, |b| ratio {get('C1_real','ratio_absb_over_sd'):.1f}; "
                       f"C3 spatial b {fmt(get('C3_spatial_demean','b_lnfwhm'))}; halves {fmt(get('C2_half0','b_lnfwhm'))}/{fmt(get('C2_half1','b_lnfwhm'))}; "
                       f"C4 bright {fmt(get('C4_mag17_19','b_lnfwhm'))}, faint {fmt(get('C4_mag19_21','b_lnfwhm'))}; "
                       f"C5 recovery lnfwhm {fmt(get('C5_planted','recovery_b_lnfwhm_minus_real'))} (planted -0.020), ellipticity {fmt(get('C5_planted','recovery_b_ellipticity_minus_real'))} (planted +0.010); "
                       f"C6 seeing r {get('C6_seeing','pearson_r_b_vs_faintfwhm'):.2f} (n_exp {get('C6_seeing','n_exp'):.0f})")
    controls_txt = "\n".join("- " + s for s in c_lines)

    crowd_lines = []
    for r in crowd.itertuples():
        crowd_lines.append(f"- {r.split} date {int(r.date)}: n={int(r.n)} b(ln fwhm) = {fmt(r.b_lnfwhm)} +- {fmt(r.se_lnfwhm,5)}")
    crowd_txt = "\n".join(crowd_lines)

    comp_lines = []
    for d in sorted(perdet["date"].unique()):
        g = perdet[perdet["date"] == d]
        tot = int(g["n"].sum())
        top = g.loc[g["n"].idxmax()]
        comp_lines.append(f"date {int(d)}: largest primary detector is wfi{int(top['det']):02d} with {int(top['n'])} of {tot} rows "
                          f"({100.0*float(top['n'])/max(tot,1):.1f} percent); detectors with at least 100 primary rows: {int((g['n']>=100).sum())} of 18")
    comp_txt = "\n".join("- " + s for s in comp_lines)
    try:
        pixc = pd.read_csv(f"{WORK}/pixel_counts.csv")
        d1pix = pixc[pixc["date"] == 1]
        d1_zero = ", ".join(f"wfi{int(r.det):02d}" for r in d1pix.itertuples() if int(r.n_catalogue) == 0)
    except Exception:
        d1_zero = ""

    short_desc = "Flux-dependent catalogue PSF size (brighter-fatter test) in the M13 stare, per detector and date (1055 F146)"
    claim = (f"Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars "
             f"(AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec) in the Roman program 1055 M13 stare (F146, no dither, "
             f"frozen stride subset of {n_exp_sub} exposures on 2026-10-02 and 2026-11-04/05): {nprim} primary rows, "
             f"2 dates, {ncells} date-detector cells. The pooled exposure-demeaned slope of ln fwhm against magnitude is "
             f"{brange} per mag by date (brighter stars have larger catalogue fwhm where the slope is negative), the "
             f"bright-minus-faint ln-size amplitude is {arange}, and {nbf} of 2 dates pass the frozen brighter-fatter gate "
             f"(200x magnitude scramble, spatial-bin demeaning, exposure split halves, and crowding splits requiring a "
             f"negative slope for isolated stars and at cluster radius at least 180 arcsec; date 1 fails, and its primary sample is "
             f"core-detector dominated because the date-1 is_extended flag removes almost every non-core row). Crowded-core slopes are "
             f"reported separately by radius and neighbour isolation and are not claimed as brighter-fatter on their own. "
             f"A frozen pixel-moment subset (first selected stare exposure per date) is measured in L2 images: "
             f"{npixpass} of {len(pixpass)} dates pass the frozen pixel agreement rule (see Measured). No source is claimed. "
             f"Distinct from the deep-field brighter-fatter measurement (1049/1062/1084) in field and sample, and from the "
             f"psfspatial series, which measures spatial (position-dependent) variation at fixed flux.")

    entry = f"""---
id: {ID}
name: "Brighter-fatter test in the M13 stare (Roman program 1055, F146), per detector and date"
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
    label: "Relative catalogue PSF size vs magnitude per date. Median ln fwhm (and ln semimajor) relative to the enclosing detector-exposure median, in 1-mag bins. Brighter at left; a brighter-fatter trend puts the left points above the right."
  - src: findings/assets/{ID}/fig_crowding.png
    label: "Crowding splits. Pooled ln-fwhm slope per date within cluster-radius bins and neighbour-isolation bins (detector-exposure demeaned). The crowded core is a diagnostic, not a claim."
  - src: findings/assets/{ID}/fig_pixel.png
    label: "Pixel verification subset P1. L2 second-moment size vs catalogue magnitude and fwhm, and P1 stars by cluster radius."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_slopes.png
  figure_caption: "Pooled exposure-demeaned slope of ln fwhm vs magnitude per date (points, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (crosses), exposure split-half slopes C2 (triangles), isolated-star slopes C8 (squares), and the planted -0.020/mag reference (dotted). Right, per-detector slopes by date."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1055 (M13 stare, F146, dither NONE), dates 2026-10-02 and 2026-11-04/05
- Distinct from the muse_bfdeepfields measurement (deep fields 1049, 1062, 1084) in field and sample; from the muse_*psfspatial series in observable (flux dependence here, position dependence there)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1055 (M13 stare), public products via STScI MAST; slim Level-4 catalogues built in-folder from the public L4 exposures for the frozen stride subset"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, audit, 1055 slim build, measurement, pixels, figures, entry)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/01_audit.py
    label: "Counts-only audit (exposure index, slim inventory, subset sizes; no shape statistic)"
  - path: findings/code/{ID}/02_build1055.py
    label: "Build the 1055 stare slim for the frozen stride-72 exposure subset from the public L4 catalogues"
  - path: findings/code/{ID}/03_measure.py
    label: "Frozen flux-slope measurement per detector and date, amplitudes, controls C1-C8, detection rule"
  - path: findings/code/{ID}/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule), L2 moment sizes vs catalogue magnitudes"
  - path: findings/code/{ID}/05_figures.py
    label: "Amplitude, slope, crowding and pixel figures"
  - path: findings/code/{ID}/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Relative PSF size vs magnitude per date"
  - path: findings/assets/{ID}/fig_slopes.png
    label: "Pooled and per-detector flux slopes with scramble, spatial, split-half and isolation controls"
  - path: findings/assets/{ID}/fig_crowding.png
    label: "Radial and isolation crowding splits per date"
  - path: findings/assets/{ID}/fig_pixel.png
    label: "Pixel moment sizes on the P1 subset, by date and cluster radius"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Summary numbers, pooled and per-detector slopes, amplitudes, crowding splits, controls, detection, pixel tables, subset list, frozen rules"
  data_inputs: "Public Level-4 catalogues for program 1055 (F146 stare exposures, frozen stride-72 subset) downloaded from the STScI public bucket and slimmed in-folder (mag 14-22 rows retained; primary sample AB 17-21); L2 cal files downloaded only for the frozen pixel subset and deleted after extraction. Frozen rules dated 2026-12-14 in the bundle; one dated amendment (date-1 is_extended sample-composition statement, no sample/estimator/threshold change)."
summary_rows:
- label: "Sample"
  value: "{nprim} primary rows; 2 dates; {ncells} date-detector cells"
  dim: "AB 17.0-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts; {n_exp_sub} stride-selected stare exposures of 1448"
- label: "Pooled ln fwhm slope vs mag"
  value: "{brange} per mag by date (negative = brighter larger catalogue fwhm)"
  dim: "Exposure-demeaned within detector; per-detector medians reported per date"
- label: "Bright-minus-faint amplitude"
  value: "{arange} in ln fwhm (mag 17-18 vs 20-21)"
  dim: "Median relative size within detector-exposure; see fig_amplitudes"
- label: "Frozen BF gate"
  value: "{nbf} of 2 dates pass (scramble + spatial + halves + crowding)"
  dim: "200 scrambles C1; spatial C3; halves C2; isolated and r>=180 arcsec slopes C8"
- label: "Pixel subset P1"
  value: "{npixpass} of {len(pixpass)} dates pass the frozen pixel agreement rule"
  dim: "First selected stare exposure per date, core plus detectors 1/9/18, L2 second moments"
- label: "Shape controls"
  value: "ellipticity slopes near zero in the pooled table; sharpness and aperture-ratio slopes reported per date"
  dim: "Size trend assessed against shape columns, per date in Measured"
---
"""
    body = f"""
# Brighter-fatter test in the M13 stare (program 1055, F146)

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of the measured point-spread-function size: charge in a
bright pixel repels later charge, so bright stars look broader than faint
ones. This entry measures that flux dependence in the Level-4 catalogue
size/shape columns (fwhm, semimajor, semiminor, sharpness, ellipticity,
central-aperture fraction) in the Roman M13 stare (program 1055, F146,
no dither), per detector and per date (2026-10-02 and 2026-11-04/05),
with a frozen pixel-moment verification subset in the Level-2 images.
It extends the deep-field brighter-fatter measurement (programs
1049/1062/1084) to a new field and sample; the crowded M13 core is the
main confounder here, so slopes are split by cluster radius and by
neighbour isolation and the frozen gate requires the trend outside the
crowded core (see below). It is distinct from the psfspatial series,
which measures how PSF size/shape vary with detector POSITION at fixed
flux; here position variation is controlled by spatial-bin demeaning.

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any shape-vs-flux statistic
(bundle). The stare is F146 with no dither (1448 exposures: 720 on
2026-10-02, 728 on 2026-11-04/05); a frozen stride subset of {n_exp_sub}
exposures (every 72nd by exposure id within each date) was slimmed from
the public L4 catalogues. The primary sample is AB 17.0-21.0, S/N>50,
neighbour beyond 1 arcsec, not extended, 20 px from a detector edge, no
flag cuts: {nprim} primary rows in {ncells} date-detector cells. The
estimator is the slope of each observable against magnitude after
demeaning both by (date, detector, exposure), so seeing, detector
reference size and the magnitude mix of each exposure cannot drive it.
Controls: 200 within-cell magnitude scrambles (C1, binding null),
exposure split halves (C2), 4x4 spatial-bin demeaning (C3), bright/faint
subrange slopes (C4), planted slopes (C5, recovery bands -0.020 +- 0.004
in ln fwhm and +0.010 +- 0.004 in ellipticity), per-exposure slope vs
faint-star seeing proxy (C6), the aperture-ratio column (C7), and
crowding splits by cluster radius and neighbour isolation (C8). A date
is called a BF-signal only if it passes every frozen component: scramble,
spatial demeaning within a factor 0.5-2 with the same sign, both exposure
halves negative, and negative slopes for isolated stars (neighbour beyond
3 arcsec) and for stars at cluster radius at least 180 arcsec. The
cluster centre used is RA 250.4218, Dec +36.4599. Per-detector slopes are
descriptive.

## Measured

{measured_txt}

Sample composition warning (counts from slopes_per_detector.csv; a dated
amendment in the bundle adds this statement after the sample counts were
examined, with no sample, estimator or threshold change). On date 1 the
Level-4 is_extended flag is set for almost every row outside the core
detector (97 to 100 percent in the first selected date-1 exposure,
verified in both this slim and the on-disk binaries slim), so the frozen
not-extended primary cut leaves date 1 dominated by the single core
detector and with almost no isolated stars:

{comp_txt}

The date-1 pooled slope is therefore essentially a core-detector,
crowded-field slope, its isolated subset has only tens of rows, and its
spatial-demeaned slope differs from its pooled slope by more than the
frozen factor-2 band; the frozen gate correctly fails date 1. No
date-1 brighter-fatter claim is made. The date-0 sample does not show
this collapse. The same flag collapse explains the date-1 pixel subset:
detectors {d1_zero} contributed zero catalogue stars passing the frozen
pixel star cuts, leaving only the core detector with 3 kept stars.

Secondary sensitivity sample (S/N>20, AB 17.0-21.5, pooled slopes only; reported beside the primary, never substituted):

{sec_txt}

Controls per date (all values from controls.csv in the bundle):

{controls_txt}

Crowding splits C8 (primary sample, detector-exposure demeaned; counts are primary rows in each bin):

{crowd_txt}

Pixel verification subset P1 (frozen rule: first selected stare exposure
per date, detectors 1/9/18 plus the core-count detector, stars AB 17-20
with neighbour beyond 2 arcsec, DQ-clean central 5x5, 11x11 second-moment
size R in L2 cal images; inner/outer pixel slopes split at 180 arcsec):

{pix_txt}

{pix_interp}

## Inferred

Separate the three statements the data support. (1) Catalogue level: the
Level-4 size columns (fwhm, semimajor) flux dependence per date is in the
Measured list, with its scramble, spatial, split-half and crowding
components. Practical consequence: any size-based selection applied to
these catalogues must be magnitude-matched, and in a crowded cluster
field it must also be crowding-matched, because the catalogue size of a
star changes with both magnitude and neighbour environment. (2) Pixel
level: see the P1 numbers above; the in-image statement is only as strong
as that subset, and its inner/outer split states how much of it survives
outside the crowded core. (3) Physical attribution: a genuine
brighter-fatter (charge-repulsion) broadening, saturation-adjacent core
clipping, blending in the crowded core, and a flux-dependent catalogue
fit/threshold bias can all produce a negative ln-size slope. The frozen
gate therefore withholds a BF-signal label from any date whose trend is
confined to the core or to non-isolated stars. No brighter-fatter
coefficient for the detectors is quoted from the catalogue slopes alone,
because that needs the pixel-level size-vs-flux relation at fixed true
profile, which the P1 subset only samples.

## Confidence and limits

Confidence rests on the scramble null, exposure split-half agreement,
spatial-demeaning stability, planted-slope recovery at the frozen bands
(C5), and the crowding splits (C8). Limits: only the frozen stride subset
({n_exp_sub} of 1448 stare exposures) is measured, stated plainly here;
primary claims cover AB 17-21 only (the slim retains AB 14-22 rows for
counts, but the bright/saturated regime is not claimed); catalogue fwhm/
semimajor are Level-4 fit outputs, not raw moments (only the P1 subset
is pixel-measured); crowded-core slopes (radius under 60 arcsec, or
neighbour within 2 arcsec) are crowding diagnostics subject to blending,
not brighter-fatter claims; per-detector claims are descriptive (the
frozen gate is per date); no latent-image test applies because no source
is claimed; known-object checks are not applicable; no external queries
were made.
"""
    with open(f"{SKY}/{ID}.md", "w") as fh:
        fh.write(entry + body)

    parts = []
    parts.append("### summary_numbers.txt\n" + summ)
    for name in ("slopes_pooled.csv", "slopes_per_detector.csv", "amplitudes.csv", "amplitudes_bins.csv",
                 "detection.csv", "controls.csv", "slopes_subrange.csv", "radial_isolation.csv",
                 "per_exposure_slopes.csv", "pixel_summary.csv", "pixel_counts.csv", "exposures_1055_subset.csv"):
        try:
            parts.append(f"### {name}\n" + open(f"{WORK}/{name}").read())
        except Exception as e:
            parts.append(f"### {name}\n(missing: {e})")
    parts.append("### RULES.md\n" + open(f"{WORK}/RULES.md").read())
    parts.append("### audit.json\n" + open(f"{WORK}/audit.json").read())
    with open(f"{SKY}/tables_bundle.txt", "w") as fh:
        fh.write("\n".join(parts))
    import shutil
    for fn in ("fig_amplitudes.png", "fig_slopes.png", "fig_crowding.png", "fig_pixel.png"):
        src = f"{WORK}/{fn}"
        if os.path.exists(src):
            shutil.copy(src, f"{SKY}/{fn}")
    print(f"entry written: {SKY}/{ID}.md")
    print(f"primary rows {nprim}, dates {ndates}, cells {ncells}, BF dates {nbf}, pixel pass {npixpass}/{len(pixpass)}")
    print("SUMMARY_DONE")


if __name__ == "__main__":
    main()
