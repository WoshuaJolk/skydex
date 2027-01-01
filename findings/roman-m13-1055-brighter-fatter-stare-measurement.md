---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-m13-1055-brighter-fatter-stare-measurement
name: "Brighter-fatter test in the M13 stare (Roman program 1055, F146), per detector and date"
batch_count: 36
short_description: "Flux-dependent catalogue PSF size (brighter-fatter test) in the M13 stare, per detector and date (1055 F146)"
claim: "Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars (AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec) in the Roman program 1055 M13 stare (F146, no dither, frozen stride subset of 21 exposures on 2026-10-02 and 2026-11-04/05): 211944 primary rows, 2 dates, 36 date-detector cells. The pooled exposure-demeaned slope of ln fwhm against magnitude is -0.108 to -0.020 per mag by date (brighter stars have larger catalogue fwhm where the slope is negative), the bright-minus-faint ln-size amplitude is 0.070 to 0.413, and 1 of 2 dates pass the frozen brighter-fatter gate (200x magnitude scramble, spatial-bin demeaning, exposure split halves, and crowding splits requiring a negative slope for isolated stars and at cluster radius at least 180 arcsec; date 1 fails, and its primary sample is core-detector dominated because the date-1 is_extended flag removes almost every non-core row). Crowded-core slopes are reported separately by radius and neighbour isolation and are not claimed as brighter-fatter on their own. A frozen pixel-moment subset (first selected stare exposure per date) is measured in L2 images: 0 of 2 dates pass the frozen pixel agreement rule (see Measured). No source is claimed. Distinct from the deep-field brighter-fatter measurement (1049/1062/1084) in field and sample, and from the psfspatial series, which measures spatial (position-dependent) variation at fixed flux."
claim_type: measurement
status: candidate
kind: brighter-fatter-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-m13-1055-brighter-fatter-stare-measurement/fig_amplitudes.png
    label: "Relative catalogue PSF size vs magnitude per date. Median ln fwhm (and ln semimajor) relative to the enclosing detector-exposure median, in 1-mag bins. Brighter at left; a brighter-fatter trend puts the left points above the right."
  - src: findings/assets/roman-m13-1055-brighter-fatter-stare-measurement/fig_crowding.png
    label: "Crowding splits. Pooled ln-fwhm slope per date within cluster-radius bins and neighbour-isolation bins (detector-exposure demeaned). The crowded core is a diagnostic, not a claim."
  - src: findings/assets/roman-m13-1055-brighter-fatter-stare-measurement/fig_pixel.png
    label: "Pixel verification subset P1. L2 second-moment size vs catalogue magnitude and fwhm, and P1 stars by cluster radius."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-m13-1055-brighter-fatter-stare-measurement/fig_slopes.png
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
  command: "sh findings/code/roman-m13-1055-brighter-fatter-stare-measurement/run_all.sh"
  files:
  - path: findings/code/roman-m13-1055-brighter-fatter-stare-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, audit, 1055 slim build, measurement, pixels, figures, entry)"
  - path: findings/code/roman-m13-1055-brighter-fatter-stare-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-m13-1055-brighter-fatter-stare-measurement/01_audit.py
    label: "Counts-only audit (exposure index, slim inventory, subset sizes; no shape statistic)"
  - path: findings/code/roman-m13-1055-brighter-fatter-stare-measurement/02_build1055.py
    label: "Build the 1055 stare slim for the frozen stride-72 exposure subset from the public L4 catalogues"
  - path: findings/code/roman-m13-1055-brighter-fatter-stare-measurement/03_measure.py
    label: "Frozen flux-slope measurement per detector and date, amplitudes, controls C1-C8, detection rule"
  - path: findings/code/roman-m13-1055-brighter-fatter-stare-measurement/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule), L2 moment sizes vs catalogue magnitudes"
  - path: findings/code/roman-m13-1055-brighter-fatter-stare-measurement/05_figures.py
    label: "Amplitude, slope, crowding and pixel figures"
  - path: findings/code/roman-m13-1055-brighter-fatter-stare-measurement/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-m13-1055-brighter-fatter-stare-measurement/fig_amplitudes.png
    label: "Relative PSF size vs magnitude per date"
  - path: findings/assets/roman-m13-1055-brighter-fatter-stare-measurement/fig_slopes.png
    label: "Pooled and per-detector flux slopes with scramble, spatial, split-half and isolation controls"
  - path: findings/assets/roman-m13-1055-brighter-fatter-stare-measurement/fig_crowding.png
    label: "Radial and isolation crowding splits per date"
  - path: findings/assets/roman-m13-1055-brighter-fatter-stare-measurement/fig_pixel.png
    label: "Pixel moment sizes on the P1 subset, by date and cluster radius"
  - path: findings/assets/roman-m13-1055-brighter-fatter-stare-measurement/tables_bundle.txt
    label: "Summary numbers, pooled and per-detector slopes, amplitudes, crowding splits, controls, detection, pixel tables, subset list, frozen rules"
  data_inputs: "Public Level-4 catalogues for program 1055 (F146 stare exposures, frozen stride-72 subset) downloaded from the STScI public bucket and slimmed in-folder (mag 14-22 rows retained; primary sample AB 17-21); L2 cal files downloaded only for the frozen pixel subset and deleted after extraction. Frozen rules dated 2026-12-14 in the bundle; one dated amendment (date-1 is_extended sample-composition statement, no sample/estimator/threshold change)."
summary_rows:
- label: "Sample"
  value: "211944 primary rows; 2 dates; 36 date-detector cells"
  dim: "AB 17.0-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts; 21 stride-selected stare exposures of 1448"
- label: "Pooled ln fwhm slope vs mag"
  value: "-0.108 to -0.020 per mag by date (negative = brighter larger catalogue fwhm)"
  dim: "Exposure-demeaned within detector; per-detector medians reported per date"
- label: "Bright-minus-faint amplitude"
  value: "0.070 to 0.413 in ln fwhm (mag 17-18 vs 20-21)"
  dim: "Median relative size within detector-exposure; see fig_amplitudes"
- label: "Frozen BF gate"
  value: "1 of 2 dates pass (scramble + spatial + halves + crowding)"
  dim: "200 scrambles C1; spatial C3; halves C2; isolated and r>=180 arcsec slopes C8"
- label: "Pixel subset P1"
  value: "0 of 2 dates pass the frozen pixel agreement rule"
  dim: "First selected stare exposure per date, core plus detectors 1/9/18, L2 second moments"
- label: "Shape controls"
  value: "ellipticity slopes near zero in the pooled table; sharpness and aperture-ratio slopes reported per date"
  dim: "Size trend assessed against shape columns, per date in Measured"
---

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
2026-10-02, 728 on 2026-11-04/05); a frozen stride subset of 21
exposures (every 72nd by exposure id within each date) was slimmed from
the public L4 catalogues. The primary sample is AB 17.0-21.0, S/N>50,
neighbour beyond 1 arcsec, not extended, 20 px from a detector edge, no
flag cuts: 211944 primary rows in 36 date-detector cells. The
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

- **date 0 (2026-10-02)** (n=191180): pooled b(ln fwhm) = -0.10822 +- +0.00036 per mag; per-detector median -0.15346, negative in 1.00 of detectors; b(ln semimajor) = -0.10809; b(sharpness) = +0.00447; b(ellipticity) = +0.00032; b(ln aper01/psf_flux) = +0.00879; bright-minus-faint amplitude A = +0.413 in ln fwhm. Frozen BF-signal gate: PASS. gate components scramble=True spatial=True halves=True crowding=True
- **date 1 (2026-11-04/05)** (n=20764): pooled b(ln fwhm) = -0.01998 +- +0.00227 per mag; per-detector median -0.01569, negative in 0.39 of detectors; b(ln semimajor) = -0.02150; b(sharpness) = +0.00175; b(ellipticity) = -0.00307; b(ln aper01/psf_flux) = +0.03640; bright-minus-faint amplitude A = +0.070 in ln fwhm. Frozen BF-signal gate: fail. gate components scramble=True spatial=False halves=True crowding=True

Sample composition warning (counts from slopes_per_detector.csv; a dated
amendment in the bundle adds this statement after the sample counts were
examined, with no sample, estimator or threshold change). On date 1 the
Level-4 is_extended flag is set for almost every row outside the core
detector (97 to 100 percent in the first selected date-1 exposure,
verified in both this slim and the on-disk binaries slim), so the frozen
not-extended primary cut leaves date 1 dominated by the single core
detector and with almost no isolated stars:

- date 0: largest primary detector is wfi02 with 62709 of 191180 rows (32.8 percent); detectors with at least 100 primary rows: 18 of 18
- date 1: largest primary detector is wfi14 with 20304 of 20764 rows (97.8 percent); detectors with at least 100 primary rows: 2 of 18

The date-1 pooled slope is therefore essentially a core-detector,
crowded-field slope, its isolated subset has only tens of rows, and its
spatial-demeaned slope differs from its pooled slope by more than the
frozen factor-2 band; the frozen gate correctly fails date 1. No
date-1 brighter-fatter claim is made. The date-0 sample does not show
this collapse. The same flag collapse explains the date-1 pixel subset:
detectors wfi01, wfi09, wfi18 contributed zero catalogue stars passing the frozen
pixel star cuts, leaving only the core detector with 3 kept stars.

Secondary sensitivity sample (S/N>20, AB 17.0-21.5, pooled slopes only; reported beside the primary, never substituted):

- secondary date 0: b(ln fwhm) = -0.10268 (n=243723)
- secondary date 1: b(ln fwhm) = -0.00818 (n=29230)

Controls per date (all values from controls.csv in the bundle):

- date 0: scramble SD 0.00043, |b| ratio 253.5; C3 spatial b -0.12862; halves -0.10770/-0.10875; C4 bright -0.11836, faint -0.09501; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r 0.31 (n_exp 10)
- date 1: scramble SD 0.00233, |b| ratio 8.6; C3 spatial b -0.09167; halves -0.01672/-0.02364; C4 bright -0.06114, faint +0.00942; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.07 (n_exp 11)

Crowding splits C8 (primary sample, detector-exposure demeaned; counts are primary rows in each bin):

- r_core60 date 0: n=1692 b(ln fwhm) = +0.11168 +- +0.00350
- r_core60 date 1: n=31 b(ln fwhm) = +0.12604 +- +0.02494
- r_inner60_180 date 0: n=37158 b(ln fwhm) = -0.05172 +- +0.00117
- r_inner60_180 date 1: n=13122 b(ln fwhm) = -0.01630 +- +0.00291
- r_mid180_540 date 0: n=105079 b(ln fwhm) = -0.11586 +- +0.00044
- r_mid180_540 date 1: n=7382 b(ln fwhm) = -0.03008 +- +0.00374
- r_outer540p date 0: n=47251 b(ln fwhm) = -0.15551 +- +0.00037
- r_outer540p date 1: n=229 b(ln fwhm) = -0.04861 +- +0.01605
- r_ge180 date 0: n=152330 b(ln fwhm) = -0.12998 +- +0.00032
- r_ge180 date 1: n=7611 b(ln fwhm) = -0.03057 +- +0.00366
- nn_1_2 date 0: n=140235 b(ln fwhm) = -0.08640 +- +0.00047
- nn_1_2 date 1: n=20266 b(ln fwhm) = -0.02192 +- +0.00231
- nn_2_3 date 0: n=31899 b(ln fwhm) = -0.15171 +- +0.00050
- nn_2_3 date 1: n=409 b(ln fwhm) = +0.08454 +- +0.01494
- nn_3_5 date 0: n=16931 b(ln fwhm) = -0.16121 +- +0.00057
- nn_3_5 date 1: n=69 b(ln fwhm) = -0.08176 +- +0.02335
- nn_gt5 date 0: n=2115 b(ln fwhm) = -0.15880 +- +0.00137
- nn_gt5 date 1: n=20 b(ln fwhm) = -0.11581 +- +0.00852
- isolated_nn_gt3 date 0: n=19046 b(ln fwhm) = -0.16094 +- +0.00053
- isolated_nn_gt3 date 1: n=89 b(ln fwhm) = -0.09012 +- +0.01797
- isolated_and_rge180 date 0: n=19046 b(ln fwhm) = -0.16094 +- +0.00053
- isolated_and_rge180 date 1: n=88 b(ln fwhm) = -0.10334 +- +0.01710
- core_and_nnle2 date 0: n=38725 b(ln fwhm) = -0.03399 +- +0.00114
- core_and_nnle2 date 1: n=12970 b(ln fwhm) = -0.01750 +- +0.00291

Pixel verification subset P1 (frozen rule: first selected stare exposure
per date, detectors 1/9/18 plus the core-count detector, stars AB 17-20
with neighbour beyond 2 arcsec, DQ-clean central 5x5, 11x11 second-moment
size R in L2 cal images; inner/outer pixel slopes split at 180 arcsec):

- date 0 (exp r0105501001001004001_0001, core detector 2): n=264 slope_lnR_per_mag=-0.00308 Spearman(lnR, ln fwhm_cat)=0.037 catalogue pooled b=-0.10822 pixel_PASS=False; inner (r<180 arcsec) n=15 slope=+0.03003, outer (r>=180 arcsec) n=249 slope=+0.00235
- date 1 (exp r0105502001001008001_0001, core detector 14): n=3 slope_lnR_per_mag=+nan Spearman(lnR, ln fwhm_cat)=nan catalogue pooled b=-0.01998 pixel_PASS=False; inner (r<180 arcsec) n=0 slope=+nan, outer (r>=180 arcsec) n=0 slope=+nan

The pixel moments do NOT agree with the catalogue slopes at the frozen pixel rule on either date: the catalogue-level flux dependence is therefore a property of the Level-4 catalogue fit/size columns on this subset, not a demonstrated in-image broadening of the same size. The catalogue measurement stands as measured; a physical brighter-fatter interpretation is not claimed from it.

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
(21 of 1448 stare exposures) is measured, stated plainly here;
primary claims cover AB 17-21 only (the slim retains AB 14-22 rows for
counts, but the bright/saturated regime is not claimed); catalogue fwhm/
semimajor are Level-4 fit outputs, not raw moments (only the P1 subset
is pixel-measured); crowded-core slopes (radius under 60 arcsec, or
neighbour within 2 arcsec) are crowding diagnostics subject to blending,
not brighter-fatter claims; per-detector claims are descriptive (the
frozen gate is per date); no latent-image test applies because no source
is claimed; known-object checks are not applicable; no external queries
were made.
