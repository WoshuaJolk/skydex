---
id: tic-265143271-probable-eclipsing-binary-m-dwarf-search-null
name: "TIC 265143271: a candidate four-star system with a probable eclipsing pair"
short_description: "A possible four-star system, where two of the stars probably eclipse each other every 1.58 days"
claim: "TIC 265143271 is a candidate quadruple star, with probable eclipses every 1.57866 d, twice the period SPOC reported, and two other orbits in Gaia DR4 (8.879 d and 766.5 d). It turned up in a TESS search of 7,780 M dwarfs that found no planet candidate."
claim_type: measurement
kind: eclipsing-binary
topic: stars
uat: ["Eclipsing binary stars", "Multiple stars", "M dwarf stars", "Transit photometry"]
moving: false
discoverer: "Maxim Brochin (@brochin5671)"
discovered_date: "2026-12-25"
viewer: data-plot

images:
  cutout: null
  fov_arcsec: 120
  survey: dss2

coords:
  ra_deg: 297.561799
  dec_deg: -81.071305
  epoch_mjd: null

identifiers:
  - "TIC 265143271"
  - "Gaia DR3 6359847628999190144"
  - "Gaia DR4 6359847628999190144"

summary_rows:
  - label: period
    value: "1.57866 ± 0.00004 d"
    dim: "twice the period SPOC reported"
  - label: mid-eclipse
    value: "BTJD 3127.5479 ± 0.0002"
    dim: "deeper eclipse"
  - label: eclipses
    value: "at least 3.79 ± 0.05% and 3.02 ± 0.12% deep"
    dim: "lower limits, half an orbit apart"
  - label: other orbits
    value: "8.8790 ± 0.0003 d and 766.5 ± 6.9 d"
    dim: "Gaia DR4 · its position data give 779.9 ± 2.3 d for the wide one"
  - label: wide companion
    value: "2.26 ± 0.15 solar masses, 0.21 ± 0.03 of the primary's light"
    dim: "Gaia DR4 · too heavy for its light to be one normal star"
  - label: planet search
    value: "7,780 M dwarfs · no planet candidate"
  - label: recovery
    value: "76 of 143 known planets · 554 of 714 injected transits (SNR of 10 or more)"
    dim: "below my targets of 90% and 80%"

viewer_data:
  export_pill: "TIC 265143271 · P = 1.57866 ± 0.00004 d · depths are lower limits"
  plot:
    mode: phase
    x_label: "Place in the orbit (P = 1.57866 ± 0.00004 d, 0 = deeper eclipse)"
    y_label: "Brightness (% of normal), depths are lower limits"
    legend_pos: bottom-right
    series:
    - label: "TIC 265143271, TESS sectors 66 and 67, binned"
      color: "#2a78d6"
      style: points
      points:
      - [-0.24246, 100.005, 0.015]
      - [-0.22755, 99.998, 0.015]
      - [-0.21241, 100.006, 0.015]
      - [-0.19767, 99.997, 0.015]
      - [-0.18234, 99.994, 0.015]
      - [-0.16747, 100.005, 0.015]
      - [-0.15251, 100.006, 0.016]
      - [-0.13759, 100.016, 0.014]
      - [-0.12288, 100.016, 0.014]
      - [-0.10822, 100.039, 0.014]
      - [-0.09248, 100.084, 0.014]
      - [-0.07749, 100.056, 0.015]
      - [-0.06475, 100.097, 0.019]
      - [-0.05739, 100.045, 0.025]
      - [-0.05259, 100.071, 0.028]
      - [-0.04731, 100.048, 0.025]
      - [-0.04238, 100.047, 0.025]
      - [-0.03785, 99.824, 0.033]
      - [-0.03239, 99.457, 0.037]
      - [-0.02765, 98.763, 0.039]
      - [-0.02234, 98.002, 0.033]
      - [-0.01744, 97.349, 0.031]
      - [-0.01291, 96.651, 0.038]
      - [-0.00740, 96.159, 0.033]
      - [-0.00270, 95.856, 0.026]
      - [0.00264, 95.919, 0.022]
      - [0.00749, 96.147, 0.034]
      - [0.01272, 96.626, 0.035]
      - [0.01768, 97.305, 0.036]
      - [0.02224, 97.980, 0.038]
      - [0.02763, 98.752, 0.030]
      - [0.03243, 99.333, 0.033]
      - [0.03774, 99.833, 0.033]
      - [0.04263, 100.017, 0.032]
      - [0.04717, 99.982, 0.025]
      - [0.05260, 99.978, 0.023]
      - [0.05737, 100.000, 0.032]
      - [0.06756, 99.992, 0.014]
      - [0.08239, 100.003, 0.016]
      - [0.09768, 100.006, 0.015]
      - [0.11254, 99.990, 0.015]
      - [0.12750, 100.006, 0.015]
      - [0.14241, 100.053, 0.014]
      - [0.15775, 100.052, 0.014]
      - [0.17251, 100.028, 0.015]
      - [0.18759, 100.030, 0.015]
      - [0.20256, 100.022, 0.015]
      - [0.21729, 100.028, 0.017]
      - [0.23253, 100.014, 0.016]
      - [0.24750, 100.060, 0.016]
      - [0.26259, 100.043, 0.013]
      - [0.27740, 100.019, 0.014]
      - [0.29265, 99.981, 0.014]
      - [0.30748, 99.970, 0.015]
      - [0.32249, 99.962, 0.015]
      - [0.33743, 99.984, 0.016]
      - [0.35275, 99.949, 0.016]
      - [0.36753, 99.920, 0.016]
      - [0.38252, 99.939, 0.015]
      - [0.39758, 99.938, 0.015]
      - [0.41230, 99.949, 0.015]
      - [0.42989, 99.948, 0.013]
      - [0.44264, 99.914, 0.029]
      - [0.44738, 99.954, 0.025]
      - [0.45273, 99.952, 0.027]
      - [0.45760, 99.909, 0.024]
      - [0.46215, 99.832, 0.032]
      - [0.46761, 99.417, 0.026]
      - [0.47232, 98.992, 0.033]
      - [0.47768, 98.368, 0.037]
      - [0.48253, 97.860, 0.029]
      - [0.48765, 97.260, 0.029]
      - [0.49264, 96.961, 0.038]
      - [0.49729, 96.684, 0.031]
      - [0.50269, 96.682, 0.033]
      - [0.50749, 96.891, 0.024]
      - [0.51274, 97.386, 0.029]
      - [0.51766, 97.802, 0.037]
      - [0.52225, 98.414, 0.037]
      - [0.52761, 98.900, 0.036]
      - [0.53242, 99.490, 0.036]
      - [0.53776, 99.831, 0.025]
      - [0.54261, 99.991, 0.027]
      - [0.54719, 99.961, 0.028]
      - [0.55256, 99.990, 0.022]
      - [0.55738, 100.003, 0.020]
      - [0.56748, 99.971, 0.015]
      - [0.58238, 99.962, 0.016]
      - [0.59763, 99.979, 0.014]
      - [0.61252, 99.955, 0.015]
      - [0.62748, 99.962, 0.015]
      - [0.64243, 99.959, 0.013]
      - [0.65778, 99.947, 0.015]
      - [0.67255, 99.960, 0.013]
      - [0.68750, 100.002, 0.017]
      - [0.70256, 99.974, 0.014]
      - [0.71790, 99.999, 0.015]
      - [0.73258, 100.020, 0.014]
      - [0.74502, 100.024, 0.018]

reproduce:
  command: null
  files: []
  repo: "https://github.com/Brochin5671/tess-transit-search-2026/tree/724331cc53a372ff57463d7f869845c7c0ac2112/v2"
  data_inputs: "TESS-SPOC full-frame light curves and pixels (MAST), QLP light curves, Gaia DR3 and DR4 (epoch velocities, binary orbits), TIC, ExoFOP, VSX, ASAS-SN"

credit:
  observed_by: "NASA TESS; ESA Gaia"
  measured_by: "Maxim Brochin with Claude (Anthropic)"
  found_by: "Maxim Brochin (dips first detected by SPOC at half the period, and the star listed among about 900,000 unvetted targets by Kostov et al. 2025)"

data:
  survey: "TESS; Gaia"
  release: "TESS-SPOC sectors 56 to 86 and hold-out sectors; Gaia DR3 and DR4"
  usage_rules: "Public"

known_check:
  date: "2026-12-26"
  sources:
    - "Skydex"
    - "TESS EB catalogue"
    - "VSX"
    - "ASAS-SN"
    - "Gaia DR3"
    - "Gaia DR4"
    - "Kostov et al. 2025"
    - "Birko et al. 2019"
    - "Tsantaki et al. 2022"
    - "Hwang et al. 2022"
    - "Nagarajan et al. 2024"
    - "Bashi et al. 2024"
    - "Green et al. 2023"
    - "Oddo et al. 2026"
    - "ADS"
    - "OpenAlex"
    - "Zenodo"
    - "VizieR (CfA mirror, 30 arcsec)"
  result: "None of these lists gives an eclipse period for this star. Kostov et al. (2025) hold it in their table 2, about 900,000 unvetted targets with eclipse-like features. Birko et al. (2019), Tsantaki et al. (2022), Hwang et al. (2022), Nagarajan et al. (2024), Bashi et al. (2024), Gaia DR3 (791.1 d) and Gaia DR4 list it as a binary, without the eclipses. Green et al. (2023) tested it for ellipsoidal variation and gave it a score of 0. ADS, OpenAlex and Zenodo had no match, and found the control L 98-59. Pawar et al. (2027), cited by the TESS EB catalogue, was not found. VizieR shows no eclipse period for it, and found the control NSVS 5109733. SIMBAD was unavailable on 2026-12-26."

reported_to: "not yet"
---

## Plain-language summary
I searched 7,780 red dwarfs for planets in public TESS data and found no candidate. One signal came from a brighter star nearby, which is probably two stars passing in front of each other every 1.58 days and may be part of a four-star system.

## Introduction
Several catalogues list TIC 265143271 as a binary, and Kostov et al. (2025) include it among about 900,000 unvetted stars with eclipse-like features. SPOC detected its dips at 0.789 d. I did not find the true eclipse period in any of the lists I checked.

## Methods
I searched TESS-SPOC full-frame light curves with rules fixed beforehand, revised once after a first test recovered too few known planets. I then measured TIC 265143271 from the 3 × 3 TESS pixels centred on it.

## Results
Every second dip is shallower, so the period is twice SPOC's. No other Gaia star within 40 arcsec is bright enough to cause the dips. The depths are lower limits, since other stars share the pixels, and the fit has a flat bottom, so the deepest points in the graph reach 4.1% and 3.3%.

Neither of the two Gaia DR4 orbits, 8.879 d and 766.5 d, matches the eclipses. Gaia gives the companion on the wide orbit 2.3 solar masses but only a fifth of the primary's light. Gaia flags this mass with two quality warnings. One normal star that heavy would be far brighter, so a close pair fits better. If the eclipsing pair is that companion, the system has four stars.

The planet search recovered 76 of 143 known planets and 554 of 714 injected transits with an SNR of 10 or more. My targets were 90% and 80%, so these stars may still have planets.

## Discussion
The eclipses are not yet tied to the wide companion, and an eclipse timing test was inconclusive. I could not find Pawar et al. (2027), which the TESS EB catalogue cites and which may already give this period. Radial velocities that show the 1.58 d pair moving on the 766.5 d orbit would settle it. The full null result is in the linked repository.

## Corrections
- 2026-12-27: set the topic to stars, changed the sky image, and added Gaia's second value for the wide orbit.
