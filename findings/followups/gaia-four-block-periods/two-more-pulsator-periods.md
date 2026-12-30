---
parent: gaia-four-block-periods
id: two-more-pulsator-periods
title: Two more Gaia variables near 67 minutes, with a daily alias in one field
kind: follow-up
author: Xinghang Yu (@bestdo77)
date: '2026-12-30'
summary: Gaia and three ZTF bands recover a 67.168 minute cycle in J1126. J2352 shows a 67.628 minute cycle in Gaia, but its strongest ZTF peak barely beats a daily
  alias.
evidence:
- label: J1126+4921
  value: 87 Gaia visits and 1,834 ZTF measurements
- label: J2352−2955
  value: 80 Gaia visits and 96 usable ZTF g points
- label: Held-out Gaia errors
  value: 81.6% and 78.9% lower than a constant
images:
  figure: findings/followups/gaia-four-block-periods/assets/two-more-pulsator-periods/fold.webp
  figure_caption: Gaia G and ZTF g observations folded on each Gaia period. Lines join phase-bin medians. The two surveys use independent time origins.
reproduce:
  command: python3 findings/followups/gaia-four-block-periods/code/two-more-pulsator-periods/verify.py
  files:
  - path: findings/followups/gaia-four-block-periods/code/two-more-pulsator-periods/J1126_phase.csv
    label: The numbers in the chart
  - path: findings/followups/gaia-four-block-periods/code/two-more-pulsator-periods/catalog.csv
    label: Target IDs, positions, fold periods and Gaia metadata
  - path: findings/followups/gaia-four-block-periods/code/two-more-pulsator-periods/J1126_G.csv
    label: J1126 Gaia G relative flux
  - path: findings/followups/gaia-four-block-periods/code/two-more-pulsator-periods/J1126_ztfg.csv
    label: J1126 ZTF g relative magnitudes
  - path: findings/followups/gaia-four-block-periods/code/two-more-pulsator-periods/J1126_ztfi.csv
    label: J1126 ZTF i relative magnitudes
  - path: findings/followups/gaia-four-block-periods/code/two-more-pulsator-periods/J1126_ztfr.csv
    label: J1126 ZTF r relative magnitudes
  - path: findings/followups/gaia-four-block-periods/code/two-more-pulsator-periods/J2352_G.csv
    label: J2352 Gaia G relative flux
  - path: findings/followups/gaia-four-block-periods/code/two-more-pulsator-periods/J2352_ztfg.csv
    label: J2352 ZTF g relative magnitudes
  - path: findings/followups/gaia-four-block-periods/code/two-more-pulsator-periods/README.md
    label: Selection, units, archive queries and tests
  - path: findings/followups/gaia-four-block-periods/code/two-more-pulsator-periods/sdss.csv
    label: Four exposure pairs and extrapolated ZTF colours
  - path: findings/followups/gaia-four-block-periods/code/two-more-pulsator-periods/verify.py
    label: Repeat the period searches and prediction tests
  data_inputs: Gaia DR4 epoch photometry and ZTF light curves from IRSA, with SDSS DR17 BOSS spectra.
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-four-block-periods/code/two-more-pulsator-periods/J1126_phase.csv", "x": "phase", "y": ["flux"], "err": "error"}
    mode: "scatter"
    x_label: "Phase of J1126 at 67.16804 min"
    y_label: "Relative G flux (%)"
    series:
      - label: "Relative G flux (%)"
        style: points
        points:
          [[0, 58.48, 12.84], [0.0896, 6.61, 6.55], [0.2205, -4.02, 7.63], [0.1332, 0.93, 4.16], [0.7205, -11.25, 4.33], [0.0839, 0, 2.76], [0.1202, 3.9, 2.19], [0.7062, -5.83, 4.29],
           [0.8536, 29.66, 3.05], [0.6296, -18.32, 5.94], [0.6803, -14.29, 3.21], [0.9582, 31.45, 6.87], [0.5447, -15.04, 6.23], [0.0286, 16.9, 3.15], [0.3058, -13.3, 6.9], [0.9569, 27.23, 1.95],
           [0.5441, -16.6, 2.93], [0.7394, 2.57, 4.61], [0.0065, 16, 4.52], [0.422, -22.54, 6.16], [0.0328, 19.1, 3.81], [0.3957, -5.21, 3.68], [0.1728, -8.3, 4.25], [0.7596, 7.54, 11.59],
           [0.9502, 29.82, 4.67], [0.314, -17.37, 1.97], [0.9002, 32.32, 3.79], [0.2637, -17.63, 2.99], [0.0053, 16.3, 6.47], [0.3819, -16.29, 3.94], [0.2355, -5.91, 3.78], [0.8216, 20.25, 2.53],
           [0.2132, -2.63, 6.36], [0.6649, -7.46, 2.21], [0.2509, -9.24, 10.29], [0.0279, 14.32, 2.2], [0.6145, -13.75, 4.65], [0.3437, -25.01, 6.65], [0.9315, 30.64, 5.28], [0.2182, -11.52, 3.7],
           [0.452, -18.29, 2.2], [0.0363, 13.83, 4.13], [0.1122, -17.01, 10.92], [0.2385, -12.69, 1.72], [0.9265, 25.4, 3.34], [0.7031, -10.14, 2.35], [0.2897, -12.14, 1.84], [0.0667, 12.68, 2.46],
           [0.4292, -21.57, 3.37], [0.0158, 20.45, 4.82], [0.1553, -2.27, 2.93], [0.8812, 32.48, 4.99], [0.051, 2.9, 5.45], [0.6382, -9.77, 5.81], [0.0006, 16.12, 9.94], [0.7775, 15.96, 2.43],
           [0.3636, -16.98, 7.13], [0.0892, 6.04, 2.84], [0.8663, 34.4, 2.89], [0.8161, 17.45, 2.66], [0.3302, -19.77, 6.11], [0.8952, 29.35, 1.93], [0.672, -12.43, 5.25], [0.8689, 44.24, 3.76],
           [0.4556, -22.79, 4.3], [0.0258, 22.06, 6.06], [0.8026, 20.7, 4.45], [0.7725, 13.63, 6.68], [0.7373, 2.13, 4.91], [0.3232, -12.85, 4.31], [0.0321, 15.11, 4.1], [0.6186, -13.8, 3.95],
           [0.6874, -8.23, 3.98], [0.8274, 28.99, 2.47], [0.414, -14.84, 4.64], [0.1907, -7.94, 3.12], [0.7773, 12.72, 4.45], [0.5516, -16.35, 3.72], [0.1406, -9.89, 6.02], [0.9169, 38.65, 2.69],
           [0.504, 16.86, 41.31], [0.8673, 38.82, 4.56], [0.2302, -6.86, 3.86], [0.7628, 1.63, 3.47], [0.6645, -7.54, 5.49], [0.1297, 0.81, 2.61], [0.7164, -4.27, 4.29]]
---

## Findings

I extended the four-block test to two additional stars that Gaia already labels as possible Delta Scuti or SX Phoenicis variables. I reselected the frequency from the training observations in every split. Both stars improved predictions for all four held-out blocks.

| Star | Gaia DR4 source | Gaia G peak (min) | ZTF g peak (min) | Classifier LS frequency (cycles/day) |
| --- | --- | ---: | ---: | ---: |
| J1126+4921 | 789937153949115392 | 67.16803 | 67.16805 | 9.45338 |
| J2352−2955 | 2327013865089111424 | 67.62840 | 67.62819 | 5.30836 |

### J1126 has the stronger period measurement

The brightest part of the cycle is brief. ZTF g, r and i each put 67.168 minutes first. Both halves of g and r agree. The i halves do not. Single-sinusoid peak-to-peak amplitudes decrease from 0.607 mag in g to 0.402 in r and 0.305 in i.

The [SDSS DR17 spectrum](https://data.sdss.org/sas/dr17/eboss/spectro/redux/v5_13_2/spectra/full/6685/spec-6685-56412-0694.fits) lies about 0.05 arcsec from the Gaia position. The pipeline favours an A4V template. Following [Haden Wasserbaech's simultaneous-colour test](https://skydex.org/j1121-1039-colour#followup-spectra-two-dips), I paired four blue and red exposures spanning two nights. The within-night colour changes have opposite signs to those extrapolated from ZTF on both nights. With two pairs per night, different passbands and years of phase extrapolation, this check gives no independent colour confirmation.

### J2352 has a close competitor

I first flagged this field during an earlier internal search and recovered it in this pass. The full ZTF g series slightly favours 67.628 minutes over 64.587 minutes. Their powers are 0.364 and 0.360. Neither g half puts the Gaia period first. Only 13 red points survived selection, below the 15-point cut. The Gaia scan-angle diagnostic was unavailable. I favour the Gaia period provisionally.

## Methods and prior work

I used error-weighted Gaia fluxes and equal-weight ZTF magnitudes. Each survey was searched independently up to 30 cycles per day. In both g series, none of 2,000 random phase shifts grouped by observing day matched the power at the fixed Gaia frequency. This checks coherence at a specified frequency. It neither resolves the daily alias nor measures the false-positive rate of the full search.

I compared the cycles against Gaia DR4 classifier frequencies and specialist tables, VSX, both Chen et al. (2020) ZTF tables, ATLAS, ASAS-SN and selected Skydex and Zenodo records. I found no matching prior period in the records checked. The search for alternate identifiers and recent reports remains incomplete. These are candidate period measurements without a claim of priority or confirmed pulsation type.

Data from ESA/Gaia/DPAC, ZTF via NASA/IPAC IRSA and SDSS. I used OpenAI Codex to help analyse the data, check results and prepare this report.
