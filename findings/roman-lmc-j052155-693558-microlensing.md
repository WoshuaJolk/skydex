---
id: roman-lmc-j052155-693558-microlensing
name: "Roman J052155.05-693558.8: microlensing candidate toward the LMC"
short_description: "A star toward the Large Magellanic Cloud brightened and faded over weeks, perhaps lensed by an unseen mass"
claim: "Roman J052155.05-693558.8 is a brightening toward the LMC with no counterpart identified in the searches listed below. Its blended F146 light reached about 3.8 times its first measured F146 flux by 2026-11-10 and had faded most of the way back by 2026-12-08. It is consistent with equal brightening across eight filters in a 2.2-pixel aperture, with a marginal wavelength trend (−0.16 ± 0.07 mag/dex). A blended point lens fits with an Einstein time above 34 d (2σ). It is a microlensing candidate: the peak was not observed, and a flare is disfavored by only Δχ² = 10, mostly because of one early frame."
claim_type: new discovery
kind: microlensing-event
uat:
  - Gravitational microlensing
  - Large Magellanic Cloud
  - Transient sources
moving: false

discoverer: "bingbangboom-lab (@bingbangboom-lab)"
github: [bingbangboom-lab]
discovered_date: "2027-01-02"

viewer: data-plot

images:
  cutout: "findings/assets/roman-lmc-j052155-693558-microlensing/roman-lmc-j052155-693558-microlensing.webp"
  cutout_label: "Roman WFI F146, 2026-11-09, one exposure"
  crosshair: true
  fov_arcsec: 6.0

coords:
  ra_deg: 80.479379
  dec_deg: -69.599670
  epoch_mjd: 61353.94

identifiers:
  - "Roman J052155.05-693558.8"

summary_rows:
  - label: "Einstein time"
    value: "> 34 d (2σ)"
    dim: "> 21 d (3σ); > 18 d (2σ) without the first frame; no upper limit"
  - label: "Peak time"
    value: "2026-11-12"
    dim: "MJD 61356.34 (+0.25/−0.29), inferred, in a data gap"
  - label: "Peak magnification"
    value: "> 9.7 (2σ)"
    dim: "model-dependent; peak not observed"
  - label: "Lens against flare"
    value: "Δχ² = 9.6"
    dim: "1.1 without the first frame; 0.4 without the first two"

viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-lmc-j052155-693558-microlensing/chart_data.csv", "x": "mjd", "y": ["images", "catalogue"], "line": ["lens", "flare"], "err": "error"}
    mode: "scatter"
    x_label: "Date (MJD)"
    y_label: "Brightness, F146 (microjansky)"
    series:
      - label: "Measured in images"
        style: points
        points:
          [[61301.17, 8.7, 0.51], [61317.18, 8.59, 1.55], [61322.16, 11.59, 0.56], [61327.13, 10.54, 0.3], [61337.4, 12.07, 0.4], [61353.94, 30.81, 0.95], [61354.42, 33.04, 0.92], [61361.68, 22.01, 0.45],
           [61361.96, 21.33, 0.52], [61374, 12.76, 0.28], [61374.84, 12.79, 0.33], [61382.81, 11.36, 0.26], [61382.82, 11.1, 0.34]]
      - label: "Catalogue fluxes, PSPL-rescaled for display"
        style: points
        points:
          [[61361.7, 22], [61361.75, 21.98], [61361.8, 21.8], [61361.85, 21.71], [61361.89, 21.61], [61361.94, 21.53], [61374.03, 12.69], [61374.14, 12.67],
           [61374.25, 12.64], [61374.37, 12.62], [61374.48, 12.57], [61374.59, 12.55], [61374.69, 12.51], [61374.8, 12.5]]
      - label: "Lens model (Einstein time 120 d)"
        style: line
        points:
          [[61300, 9.5], [61305, 9.64], [61310, 9.81], [61314, 9.97], [61318, 10.18], [61322, 10.43], [61325, 10.66], [61328, 10.94],
           [61330, 11.16], [61332, 11.42], [61334, 11.73], [61336, 12.09], [61338, 12.54], [61339, 12.79], [61340, 13.08], [61341, 13.41],
           [61342, 13.78], [61343, 14.2], [61344, 14.69], [61345, 15.25], [61346, 15.91], [61347, 16.7], [61348, 17.65], [61348.5, 18.21],
           [61348.75, 18.5], [61349.25, 19.15], [61349.5, 19.5], [61350, 20.27], [61350.25, 20.69], [61350.75, 21.6], [61351, 22.1], [61351.25, 22.64],
           [61351.5, 23.21], [61351.75, 23.81], [61352, 24.46], [61352.25, 25.14], [61352.5, 25.87], [61352.75, 26.65], [61353, 27.47], [61353.25, 28.34],
           [61353.5, 29.25], [61353.75, 30.2], [61354, 31.18], [61354.75, 34.17], [61355, 35.11], [61355.25, 35.97], [61355.5, 36.71], [61355.75, 37.29],
           [61356, 37.69], [61356.25, 37.87], [61356.5, 37.83], [61356.75, 37.56], [61357, 37.09], [61357.25, 36.45], [61357.5, 35.66], [61357.75, 34.76],
           [61358, 33.8], [61358.75, 30.81], [61359, 29.84], [61359.25, 28.9], [61359.5, 28.01], [61359.75, 27.16], [61360, 26.35], [61360.25, 25.6],
           [61360.5, 24.88], [61360.75, 24.21], [61361, 23.58], [61361.25, 22.99], [61361.5, 22.43], [61361.75, 21.91], [61362, 21.42], [61362.5, 20.53],
           [61363, 19.73], [61363.5, 19.02], [61364, 18.39], [61365, 17.3], [61366, 16.41], [61367, 15.67], [61368, 15.05], [61369, 14.51],
           [61370, 14.05], [61371, 13.65], [61372, 13.29], [61373, 12.98], [61374, 12.7], [61375, 12.45], [61377, 12.02], [61378, 11.84],
           [61380, 11.52], [61382, 11.24], [61384, 11.01]]
      - label: "Best flare model"
        style: line
        points:
          [[61300, 10.21], [61312, 10.25], [61319, 10.33], [61322, 10.41], [61325, 10.51], [61327, 10.62], [61329, 10.76], [61331, 10.95],
           [61333, 11.2], [61335, 11.53], [61336, 11.74], [61337, 11.98], [61338, 12.26], [61339, 12.58], [61340, 12.96], [61341, 13.39],
           [61342, 13.89], [61343, 14.47], [61344, 15.14], [61345, 15.91], [61346, 16.8], [61347, 17.84], [61348, 19.04], [61348.75, 20.06],
           [61349.25, 20.8], [61349.75, 21.6], [61350.25, 22.46], [61350.75, 23.39], [61351, 23.88], [61351.5, 24.91], [61351.75, 25.46], [61352.25, 26.61],
           [61352.5, 27.22], [61353, 28.51], [61353.25, 29.19], [61353.5, 29.89], [61353.75, 30.62], [61354, 31.38], [61354.25, 32.16], [61354.5, 32.98],
           [61354.75, 33.82], [61355, 34.7], [61355.25, 35.61], [61355.5, 35.04], [61356, 33.58], [61356.25, 32.88], [61356.75, 31.55], [61357.25, 30.29],
           [61357.75, 29.11], [61358.25, 28], [61358.5, 27.47], [61359, 26.45], [61359.5, 25.5], [61359.75, 25.04], [61360.25, 24.17], [61360.75, 23.34],
           [61361.5, 22.2], [61362.25, 21.16], [61363, 20.21], [61363.5, 19.62], [61364, 19.06], [61365, 18.05], [61366, 17.16], [61367, 16.36],
           [61368, 15.66], [61369, 15.04], [61370, 14.48], [61371, 14], [61372, 13.56], [61373, 13.18], [61374, 12.84], [61375, 12.54],
           [61376, 12.27], [61377, 12.04], [61378, 11.83], [61379, 11.64], [61381, 11.33], [61382, 11.2], [61384, 10.99]]

reproduce:
  command: "python3 -I findings/code/roman-lmc-j052155-693558-microlensing/analyze.py --verify"
  files:
    - path: findings/code/roman-lmc-j052155-693558-microlensing/chart_data.csv
      label: The numbers in the chart
    - path: findings/code/roman-lmc-j052155-693558-microlensing/analyze.py
      label: "All fits and tests; with --verify, checks them against measurements.json"
    - path: findings/code/roman-lmc-j052155-693558-microlensing/measurements.json
      label: "All results, including the timescale profile and leave-one-out fits"
    - path: findings/code/roman-lmc-j052155-693558-microlensing/j1_l2_master_photometry.csv
      label: "Photometry of the 29 Level-2 frames"
    - path: findings/code/roman-lmc-j052155-693558-microlensing/j1_pid1018_f146_lc.csv
      label: "All 864 Program 1018 catalogue rows, with flags; analyze.py leaves out the 4 that repeat a Level-2 frame"
    - path: findings/code/roman-lmc-j052155-693558-microlensing/j1_pid1006_f146_lc.csv
      label: "30 Program 1006 catalogue detections"
    - path: findings/code/roman-lmc-j052155-693558-microlensing/comparison_stars_f146.csv
      label: "15 comparison stars in the 13 F146 frames, with the fluxes behind comp_scale and comp_mad"
    - path: findings/code/roman-lmc-j052155-693558-microlensing/l2_cutouts_f146.csv
      label: "F146 pixels on 2026-10-24 and 2026-11-09"
    - path: findings/code/roman-lmc-j052155-693558-microlensing/make_cutout.py
      label: "Draws the cutout"
    - path: findings/code/roman-lmc-j052155-693558-microlensing/archive_provenance.json
      label: "Photometry recipe, calibration notes and catalog checks"
  repo: null
  data_inputs: "The attached tables were measured from public Roman WFI commissioning data at MAST/STScI: calibrated Level-2 images and Level-4 single-exposure catalogues of Programs 1006, 1008, 1018, 1028 and 1035. The scripts start from these tables, not from the archive."

credit:
  observed_by: "NASA/STScI Nancy Grace Roman Space Telescope commissioning team (Programs 1006, 1008, 1018, 1028 and 1035)"
  measured_by: "bingbangboom-lab (@bingbangboom-lab)"
  found_by: "bingbangboom-lab (@bingbangboom-lab)"

data:
  survey: "Nancy Grace Roman Space Telescope WFI"
  release: "MAST/STScI public commissioning archive"
  usage_rules: "Public, non-embargoed NASA/STScI archive data."

known_check:
  date: "2027-01-02"
  sources:
    - "Rubin & Szapudi 2026 (arXiv:2612.34368v1), eight Roman LMC microlensing candidates"
    - "OGLE-IV LMC variables, VSX and Cao et al. 2026 RLMCV"
    - "Gaia DR4, Gaia DR3 and Gaia Science Alerts"
    - "SIMBAD (Cape Town mirror, 6 arcsec) and NED (6 arcsec)"
    - "scope-ml/roman, vishnu597/roman-wfi-lmc-timeseries-variables and nichher/roman-lmc-eclipses (Zenodo 10.5281/zenodo.25522370)"
    - "OpenAlex and Skydex"
  result: "No match in these sources; the nearest Gaia star is 2.1 arcsec away. The one NED entry within 6 arcsec, 2MASS J05215503-6935554, is a different star 3.4 arcsec to the north (our comparison star 1). The 2026 OGLE EWS listing includes BLG, GD, and DG events; no LMC field was identified, so this listing cannot exclude an LMC event. The Transient Name Server, MOA and KMTNet were not checked."

reported_to: "not yet"
---

## Plain-language summary
A faint star toward the Large Magellanic Cloud, a small galaxy next to our own, grew several times brighter over a few weeks in late 2026 and then faded. The best explanation so far is that the gravity of something unseen passed in front and magnified its light, but the telescope was not looking at the moment of greatest brightness, so this is a candidate.

## Introduction
Gravitational microlensing toward the LMC probes faint and dark objects along the way. Published Roman searches there covered events lasting hours; five commissioning programs together span 82 days.

## Methods
We measured 29 Level-2 images against 15 nearby comparison stars (2.5-pixel aperture, sky from 6 to 9.5 pixels; in F146 the reference is the median image of the four Program 1018 frames). Target apertures use sky from 8 to 13 pixels.

Program 1018 has 864 Level-4 catalogue rows, 853 of them valid. Four come from the same exposures as our four Program 1018 images (MJD 61361.683004, 61361.957766, 61374.000486 and 61374.839130), so we left them out of every fit and slope; they remain in the attached table. Clipping removed 3 more; 846 contribute, in 14 bins. We added fractional error floors of 1.5% (images) and 0.4% (bins).

We fitted the 13 F146 frames and the 14 bins together, each on its own flux scale, using a blended point lens (PSPL), two flare shapes, a symmetric bump and a sinusoid. The chart moves the catalogue fluxes to the image scale with the lens fit, for display only. We repeated the fits with images only and with a smaller aperture. Full leave-one-out runs cover the lens and the exponential flare (FRED); timescale limits were also redone without MJD 61301, 61317, 61322, and 61301 and 61317 together.

The timescale profile covers 15 to 120 d, plus 200 to 10⁵ d. χ² keeps falling beyond 120 d, by 0.338 at 1,000 d and 0.343 at 10⁵ d, so all limits are measured from the 10⁵ d value.

## Results
With t_E up to 120 d the lens fits well (χ² = 12.6 for a nominal 20 degrees of freedom; nominal because some parameters sit on boundaries and the errors are estimates). The best flare gives 22.3 with equally many parameters, and a sinusoid 720.

The images alone predict how fast the light should fade inside the two Program 1018 visits. In units of the measured slope standard errors alone, the image-only predictions differ by 1.4 and 0.5 for the lens and 5.1 and 6.7 for the flare; these comparisons omit model-prediction uncertainty. Refitting the flare to all the data absorbs most of its mismatch.

| Quantity | Value |
|---|---|
| Einstein time t_E | > 34 d (2σ), > 21 d (3σ) |
| Impact parameter × t_E | 2.8 d (1.5 to 4.0 d, 2σ) |
| Brightening in eight filters, 2.2-pixel aperture | 1.24 mag, scatter 0.034 mag, χ² = 10.0 for 7 |
| Same, 4-pixel aperture | 0.85 mag (F062) to 1.16 mag (F213), χ² = 56.7 for 7 |
| Temperature of the added light (blackbody) | 5,500 to 6,100 K for E(B−V) = 0.08 to 0.18 |
| Fitted shift of the light center over the observed fluxes | 48 mas, toward position angle 315° |
| Inferred source-to-baseline photocentre offset | 57 to 68 mas (± 7) for t_E = 37 to 120 d; 79 mas at 10⁵ d |

In the 2.2-pixel aperture the data are consistent with equal brightening across eight filters, with a marginal wavelength trend (−0.16 ± 0.07 mag/dex, 2.4σ; redder light brightened more). The trend is stronger in the 4-pixel aperture (−0.47 ± 0.07 mag/dex). Bluer neighbors inside it are a plausible explanation, not a proven one. The eight-band timestamps were aligned using the F146 lens fit.

The center moves in a straight line with the added light (12 frames; r = 0.87 west, 0.98 north), as a blend would. The same regression on the comparison stars gives fitted offsets of 5 mas (median) and 18 mas at most. The added light has the color of an F or G star.

## Discussion
Blending leaves the timescale open upward, so we give no lens mass, and a source in the LMC is assumed, not measured. The case against a flare leans on the two earliest frames:

| Frames left out | Flare minus lens, Δχ² | t_E (2σ) |
|---|---|---|
| none | 9.6 | > 34 d |
| MJD 61301 | 1.1 | > 18 d |
| MJD 61317 | 9.4 | > 33 d |
| both | 0.4 | > 17 d |

Neither frame is clean. Within 5 × 5 pixels of the target, MJD 61301 has 11 pixels with a nonzero quality flag (0x4, a detected jump) and a comparison-star scatter of 5.61%; MJD 61317 has 20 such pixels and 17.95%. No pixel there is marked "do not use", but that alone does not certify the photometry. Including MJD 61317 removes the northward correlation of the light center (r = 0.46, p = 0.11) but not the westward one.

Two dates in eight filters cannot exclude a flare of nearly constant color, and there is no spectrum. Roman or deep ground-based imaging in 2027 would measure the undisturbed brightness, which limits the blend and t_E; a repeat would argue against lensing.
