---
id: roman-lmc-052138-694423-recurrent-dips
name: Roman WFI13-048223, a candidate variable star
short_description: Six dips in a crowded star field line up about 9 hours 51 minutes apart
claim: Six sampled minima near Roman WFI13-048223 fit a 9.8506-hour spacing and a 1.67% apparent loss of light. This candidate signal has an uncertain host and orbital interpretation.
claim_type: candidate
kind: variable-star
uat:
  - Variable stars
  - Light curves
  - Time series analysis
  - Large Magellanic Cloud
moving: false
discoverer: "@Hickorychips"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: findings/assets/roman-lmc-052138-694423-recurrent-dips/cutout.webp
  cutout_label: "Roman WFI13 F146 · 2026-11-30 · detector +x right, +y up"
  fov_arcsec: 10.45
  crosshair: true
coords:
  ra_deg: 80.409551403
  dec_deg: -69.739812329
  epoch_mjd: 61373.97453178819
identifiers:
  - Roman WFI13 label 48223 (first 2026 Nov 29 exposure)
  - Roman WFI13 label 29242 (first 2026 Nov 17 exposure)
summary_rows:
  - label: Dip spacing
    value: 9.8506 h
  - label: Apparent loss
    value: 1.67%
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-lmc-052138-694423-recurrent-dips/chart.csv", "x": "hours", "y": ["observed"], "line": ["fitted"], "err": "error"}
    mode: "scatter"
    x_label: "Hours from predicted minimum"
    y_label: "Brightness change (%)"
    series:
      - label: "Brightness change (%)"
        style: points
        points:
          [[-4.863, -0.519, 0.329], [-4.722, 0.036, 0.313], [-4.576, -0.231, 0.294], [-4.429, -0.038, 0.277], [-4.273, -0.033, 0.297], [-4.124, -0.17, 0.303], [-3.971, 0.001, 0.271], [-3.821, 0.172, 0.266],
           [-3.671, -0.088, 0.299], [-3.522, 0.152, 0.288], [-3.374, -0.182, 0.278], [-3.224, 0.433, 0.291], [-3.069, 0.054, 0.348], [-2.922, -0.434, 0.32], [-2.777, -0.089, 0.327], [-2.625, -0.075, 0.38],
           [-2.472, -0.051, 0.324], [-2.327, 0.198, 0.343], [-2.178, 0.008, 0.33], [-2.016, 0.393, 0.352], [-1.875, 0.049, 0.377], [-1.726, -0.165, 0.325], [-1.567, 0.292, 0.35], [-1.424, -0.485, 0.361],
           [-1.278, -0.159, 0.334], [-1.123, 0.025, 0.347], [-0.974, -0.2, 0.365], [-0.825, 0.302, 0.35], [-0.679, -0.144, 0.404], [-0.531, -0.915, 0.301], [-0.368, -1.295, 0.289], [-0.222, -1.548, 0.298],
           [-0.07, -1.87, 0.283], [0.078, -1.42, 0.26], [0.227, -1.709, 0.255], [0.377, -1.185, 0.253], [0.526, -0.941, 0.266], [0.685, -0.337, 0.234], [0.826, 0.441, 0.25], [0.966, -0.25, 0.259],
           [1.131, -0.121, 0.28], [1.271, -0.273, 0.298], [1.425, -0.21, 0.277], [1.573, 0.426, 0.276], [1.721, -0.102, 0.281], [1.874, 0.071, 0.462], [2.019, 0.055, 0.29], [2.186, 0.138, 0.287],
           [2.318, 0.279, 0.291], [2.475, -0.018, 0.278], [2.627, -0.014, 0.287], [2.773, 0.06, 0.293], [2.923, -0.086, 0.258], [3.081, -0.101, 0.274], [3.228, -0.326, 0.256], [3.379, -0.539, 0.272],
           [3.53, 0.431, 0.329], [3.666, -0.036, 0.301], [3.815, 0.043, 0.303], [3.983, 0.475, 0.333], [4.125, -0.797, 0.314], [4.275, 0.227, 0.277], [4.425, 0.396, 0.28], [4.578, 0.28, 0.267],
           [4.728, 0.3, 0.292], [4.853, -0.167, 0.305]]
      - label: "Fitted dip"
        style: line
        points:
          [[-4.863, 0], [-0.974, 0], [-0.825, -0.004], [-0.679, -0.284], [-0.368, -1.291], [-0.222, -1.651], [-0.07, -1.671], [0.078, -1.671],
           [0.227, -1.647], [0.377, -1.262], [0.685, -0.266], [0.826, -0.001], [0.966, 0], [4.853, 0]]
reproduce:
  command: python3 findings/code/roman-lmc-052138-694423-recurrent-dips/check.py
  files:
    - path: findings/code/roman-lmc-052138-694423-recurrent-dips/README.md
      label: Methods, public inputs, limits and credits
    - path: findings/code/roman-lmc-052138-694423-recurrent-dips/check.py
      label: Refit timing, uncertainties and controls
    - path: findings/code/roman-lmc-052138-694423-recurrent-dips/light.csv
      label: Exposure times, product IDs, matched fluxes and cuts
    - path: findings/code/roman-lmc-052138-694423-recurrent-dips/guide.csv
      label: Guide stars, pointing and flat fields
    - path: findings/code/roman-lmc-052138-694423-recurrent-dips/images.csv
      label: Paired F146 photometry and profile measurements
    - path: findings/code/roman-lmc-052138-694423-recurrent-dips/field.csv
      label: Positions for the image apertures
    - path: findings/code/roman-lmc-052138-694423-recurrent-dips/stars.csv
      label: Reference stars for the catalog measurements
    - path: findings/code/roman-lmc-052138-694423-recurrent-dips/remeasure.py
      label: Optional original catalog and image checks
    - path: findings/code/roman-lmc-052138-694423-recurrent-dips/chart.csv
      label: Measured bins and fitted brightness
  data_inputs: "Bundled tables, Python 3.11+, NumPy and SciPy. Original public Roman WFI L4 and L2 filenames for PIDs 1006 and 1018 are in light.csv and images.csv. See README.md for archive locations and optional re-extraction."
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope WFI commissioning teams, MAST at STScI
  measured_by: "@Hickorychips"
  found_by: "@Hickorychips"
data:
  survey: Roman WFI commissioning toward the Large Magellanic Cloud
  release: Public November 2026 data from programs 1006 and 1018
  usage_rules: "Public MAST mission data. See https://archive.stsci.edu/publishing/data-use and https://roman-docs.stsci.edu/roman-acknowledgements-and-citation-guidelines"
known_check:
  date: "2026-12-30"
  sources:
    - SCOPE Roman visual classifications, revision c9f41496
    - Cao et al. Roman LMC tables, revision f4fa37c0
    - Skydex top-level findings, revision 1459ee38
    - Cached Gaia DR4 variable flags, OGLE, VSX, EROS-2 and MACHO lists
  result: >-
    The closest entry in the checked variable lists was the separate SCOPE candidate Roman-J052138.53-694422.3 at 1.60 arcsec.
    The closest flagged Gaia DR4 variable was 3.05 arcsec away, the nearest Cao entry was RLMCV 13-014057 at 9.44 arcsec,
    and the nearest VSX entry was 16.28 arcsec away. A positional check of 2,769 top-level Skydex coordinates and a label search
    of 3,549 entries found no matching report. Earlier photometry can include this crowded field. The identification here concerns
    the repeated central fading. The checks can miss aliases, material in supplements, unpublished work and later updates.
reported_to: "not yet"
---

## Plain-language summary

In November 2026, Roman recorded a pattern of dimming at a faint point of light toward the Large Magellanic Cloud. The observations sampled six predicted dips about 9 hours 51 minutes apart, one near the edge of a visit.

## Introduction

On December 29, 2026 UTC, @Hickorychips independently identified this sequence in public Roman observations and subsequently traced the fading to the central light. [SCOPE](https://github.com/scope-ml/roman/blob/c9f41496ab9ffd3c723a700ddf5c0b1fbfa64eee/eyelabels/m_eye_labels.csv#L8778) had flagged a possible eclipsing binary 1.60″ northeast, while the nearest entry in the checked [Cao et al. tables](https://skydex.org/roman-lmc-short-period-variable-candidates) lies 9.44″ away.

## Methods

I compared the source to nearby stars separately by visit and filter in the [November 9–10 multiband observations](https://roman-docs.stsci.edu/roman-news-hub/roman-commissioning-datasets/photometric-and-astrometric-performance-datasets) and the [November 17 and 29–30 F146 series](https://roman-docs.stsci.edu/roman-news-hub/roman-commissioning-datasets/high-cadence-time-series-datasets). I fitted a repeating trapezoidal dip and smooth variations to 1,333 measurements, then repeated the fit 384 times with residuals resampled in time blocks. I also remeasured 24 pairs of late F146 images selected from the catalog timings before inspecting their pixels.

## Results

The target aperture was fainter in 23 of 24 pairs, with a mean loss of 1.74 ± 0.27% and a larger loss than all 100 eligible comparison stars. Fitting two light profiles gave 1.86 ± 0.31% for the central source and 0.28 ± 0.54% for a second source about 0.26″ away.

| Fitted quantity | Estimate | Middle 68% of refits |
|---|---:|---:|
| Reference minimum (BMJD TDB) | 61374.4094 | 61374.4083–61374.4105 |
| Spacing between dips | 9.8506 h | 9.8488–9.8519 h |
| Full duration | 92 min | 85–100 min |
| Apparent light loss | 1.67% | 1.52–1.89% |

## Discussion

The November 17 event lies at a visit edge and is weak on its own. These intervals assume the selected timing model and omit search selection, alternative cycle counts, blending and [commissioning systematics](https://roman-docs.stsci.edu/roman-news-hub/known-issues/known-issues-for-wfi-exposure-level-data-products). New observations that resolve the close pair across alternating minima and their surrounding baselines could identify the fading source and test whether two similar eclipses occur in an orbit near 19.70 hours.
