---
id: short-cycles-in-three-red-stars
name: Three nearby red stars with 69 to 91 minute brightness cycles
short_description: Gaia and ZTF recover three short cycles. TESS also sees the 68.85 minute signal in three observing sectors.
claim: The strongest Gaia G and ZTF r peaks agree at 68.855, 71.438 and 90.893 minutes in three red stars. All three periods predict held-out Gaia observations better
  than a constant. A fourth field has competing periods.
claim_type: recovery
batch_count: 3
kind: Short photometric cycles in red stars
uat:
- Periodic variable stars
- Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-30'
coords:
  ra_deg: 155.31152194
  dec_deg: 7.88491268
identifiers:
- Gaia DR4 3875492717966409600
- Gaia DR4 1163214273473008128
- Gaia DR4 3382080690249349504
summary_rows:
- label: J1021+0753
  value: 68.8546 min in Gaia, ZTF r and TESS
- label: J1518+0648
  value: 71.4378 min in Gaia and ZTF r and i
- label: J0655+2611
  value: 90.8934 min in Gaia and ZTF r
viewer: data-plot
images:
  figure: findings/assets/short-cycles-in-three-red-stars/fold.webp
  figure_caption: Gaia G above and ZTF r below. Lines connect bin medians. The chart and viewer omit one very uncertain J1021 visit from display only. Phase origins
    are independent. Coordinates refer to J1021.
reproduce:
  command: python3 findings/code/short-cycles-in-three-red-stars/verify.py
  files:
  - path: findings/code/short-cycles-in-three-red-stars/J1021_phase.csv
    label: The numbers in the chart
  - path: findings/code/short-cycles-in-three-red-stars/catalog.csv
    label: Target IDs, positions, fold periods and Gaia metadata
  - path: findings/code/short-cycles-in-three-red-stars/J0655_G.csv
    label: J0655 Gaia G relative flux
  - path: findings/code/short-cycles-in-three-red-stars/J0655_ztfg.csv
    label: J0655 ZTF g relative magnitudes
  - path: findings/code/short-cycles-in-three-red-stars/J0655_ztfr.csv
    label: J0655 ZTF r relative magnitudes
  - path: findings/code/short-cycles-in-three-red-stars/J1021_G.csv
    label: J1021 Gaia G relative flux
  - path: findings/code/short-cycles-in-three-red-stars/J1021_S1751.csv
    label: J1021 TESS S1751 aperture residuals
  - path: findings/code/short-cycles-in-three-red-stars/J1021_S45.csv
    label: J1021 TESS S45 aperture residuals
  - path: findings/code/short-cycles-in-three-red-stars/J1021_S46.csv
    label: J1021 TESS S46 aperture residuals
  - path: findings/code/short-cycles-in-three-red-stars/J1021_S72.csv
    label: J1021 TESS S72 aperture residuals
  - path: findings/code/short-cycles-in-three-red-stars/J1021_ztfg.csv
    label: J1021 ZTF g relative magnitudes
  - path: findings/code/short-cycles-in-three-red-stars/J1021_ztfr.csv
    label: J1021 ZTF r relative magnitudes
  - path: findings/code/short-cycles-in-three-red-stars/J1322_G.csv
    label: J1322 Gaia G relative flux
  - path: findings/code/short-cycles-in-three-red-stars/J1322_ztfg.csv
    label: J1322 ZTF g relative magnitudes
  - path: findings/code/short-cycles-in-three-red-stars/J1322_ztfr.csv
    label: J1322 ZTF r relative magnitudes
  - path: findings/code/short-cycles-in-three-red-stars/J1518_G.csv
    label: J1518 Gaia G relative flux
  - path: findings/code/short-cycles-in-three-red-stars/J1518_ztfg.csv
    label: J1518 ZTF g relative magnitudes
  - path: findings/code/short-cycles-in-three-red-stars/J1518_ztfi.csv
    label: J1518 ZTF i relative magnitudes
  - path: findings/code/short-cycles-in-three-red-stars/J1518_ztfr.csv
    label: J1518 ZTF r relative magnitudes
  - path: findings/code/short-cycles-in-three-red-stars/README.md
    label: Selection, units, archive queries and tests
  - path: findings/code/short-cycles-in-three-red-stars/verify.py
    label: Repeat the period searches and prediction tests
  data_inputs: Gaia DR4 epoch photometry and ZTF light curves from IRSA, with TESS cutouts from MAST.
credit:
  observed_by: ESA Gaia / DPAC, ZTF via NASA/IPAC IRSA and NASA TESS via MAST
  measured_by: Xinghang Yu with OpenAI Codex for analysis and writing
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia, ZTF and TESS
  release: Gaia DR4, IRSA ZTF light curves and MAST TESScut
  usage_rules: Derived measurements from public archives with survey attribution.
known_check:
  date: '2026-12-30'
  sources:
  - Gaia DR4 classifier frequencies and short-timescale and eclipsing-binary tables
  - VSX, Chen et al. 2020 tables 2 and 3, ATLAS and ASAS-SN via VizieR
  - Skydex identifier and position searches and selected Zenodo tables
  result: Gaia flags variability and supplies other frequencies. I found no prior matching period for these targets in the records checked. Coverage of aliases and
    recent supplemental tables is incomplete. I claim no priority.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/short-cycles-in-three-red-stars/J1021_phase.csv", "x": "phase", "y": ["flux"], "err": "error"}
    mode: "scatter"
    x_label: "Phase of J1021 at 68.85462 min"
    y_label: "Relative G flux (%)"
    series:
      - label: "Relative G flux (%)"
        style: points
        points:
          [[0, -6.002, 1.273], [0.5479, 1.232, 2.426], [0.545, -0.04, 0.876], [0.7623, -8.121, 1.336], [0.3099, 8.684, 1.998], [0.6213, -3.63, 1.549], [0.5662, -2.394, 1.268], [0.1141, 3.358, 2.033],
           [0.4355, 6.102, 1.323], [0.1199, -0.654, 1.691], [0.1552, 1.107, 1.689], [0.7033, -8.733, 1.646], [0.3377, 6.654, 2.361], [0.8853, -4.766, 1.067], [0.4884, 4.482, 1.326], [0.0363, -3.59, 1.484],
           [0.6057, -7.262, 2.189], [0.5613, -0.721, 1.754], [0.1092, 4.635, 1.713], [0.4678, 3.399, 1.073], [0.4946, 3.189, 1.196], [0.0429, 2.377, 2.137], [0.6934, -7.835, 0.992], [0.241, 6.692, 2.009],
           [0.6849, -4.638, 1.277], [0.3693, 7.2, 1.267], [0.9176, -2.253, 2.203], [0.6015, -2.025, 5.641], [0.0914, 0.04, 1.084], [0.3236, 6.404, 1.11], [0.8715, -7.821, 2.172], [0.1078, -4.395, 4.482],
           [0.7242, -6.433, 1.301], [0.957, -3.978, 1.315], [0.5045, 6.627, 3.028], [0.1888, 3.601, 1.272], [0.4211, 5.803, 0.816], [0.9689, -3.262, 0.995], [0.9858, -2.466, 1.575], [0.6701, -7.537, 1.578],
           [0.1339, 3.684, 1.472], [0.6824, -7.884, 1.995], [0.3668, 4.696, 2.919], [0.5249, 2.991, 2.113], [0.2088, 7.76, 2.11], [0.7564, -8.622, 0.697], [0.7224, -9.265, 1.271], [0.4068, 7.511, 2.49],
           [0.9934, -5.951, 1.539], [0.4511, 5.749, 1.299], [0.1361, 2.76, 1.753], [0.3152, 3.37, 3.371], [0.6652, -4.374, 1.511], [0.1441, 1.822, 1.572], [0.6921, -4.577, 1.324], [0.3206, 6.586, 1.837],
           [0.8682, -7.825, 1.317], [0.2848, 9.205, 1.594], [0.8324, -8.347, 1.708], [0.2976, 5.796, 1.932], [0.9824, -7.159, 1.659], [0.2021, 5.068, 1.789], [0.75, -6.508, 3.478]]
---

## Plain-language summary

Three faint red stars brighten and fade in less than two hours. I searched Gaia and ZTF independently and found the same three cycles. J1518 has the clearest ground-based check. Both halves of its red and near-infrared observations recover the same period.

## Introduction

Their Gaia BP minus RP colours range from 2.73 to 3.22 mag. Inverting the measured parallaxes gives approximate distances of 137 to 256 pc and absolute G magnitudes of 11.85 to 12.28 without extinction correction. These properties are consistent with cool dwarfs. A single brightness cycle could trace rotation or part of a binary orbit.

## Methods

I revisited 149 candidates from a Gaia search for cycles between one and six hours. I fitted the G fluxes with error weights and checked the strongest peak in each half of the data. Six objects passed both half searches and the full search. This report covers the red subset, including a comparison field. I split observing days into four successive blocks and used three blocks at a time to find the frequency and predict the remaining block.

I searched each available ZTF band independently. The table gives the peak periods in minutes and the reduction in held-out Gaia squared error. All four blocks improved in each case.

## Results

| Star | Gaia DR4 source | G visits | Gaia peak | ZTF r peak | Error reduction |
| --- | --- | ---: | ---: | ---: | ---: |
| J1021+0753 | 3875492717966409600 | 64 | 68.85463 | 68.85456 | 81.8% |
| J1518+0648 | 1163214273473008128 | 65 | 71.43782 | 71.43785 | 84.5% |
| J0655+2611 | 3382080690249349504 | 79 | 90.89342 | 90.89342 | 91.5% |

**J1021.** One visit has a flux error about 69% of the measured flux. I kept it in the fit. TESS sectors 45, 46 and 72 independently favour 68.851, 68.866 and 68.868 minutes. The short 1751 sequence favours 317.4 minutes. A star 15.4 arcsec away contributes to the aperture. Neither half of the 320 ZTF r measurements independently ranks this period first.

**J1518.** Both r (1,425 points) and i (300 points) recover the period in each half. Their fitted peak-to-peak amplitudes are 0.112 and 0.124 mag. The Gaia scan-angle diagnostic was unavailable.

**J0655.** The full r series and its first half recover the period. The second half favours 51.72 minutes. None of the three g series independently ranks the reported period first.

**Comparison only.** J1322−2119 (Gaia DR4 6196344370137398656) gives 61.46906 minutes in Gaia and 64.21789 minutes in ZTF r. The frequencies differ by 1.00276 cycles per day. At that separation the ZTF sampling window has power 0.93. Gaia gives power 0.923 at the shorter period and 0.046 at the longer one. I favour 61.47 minutes and leave this star outside the count of three.

## Discussion

The Gaia classifier feature periods differ from these measurements. Gaia labels J1021 as ECL and J0655 as SOLARLIKE. The classifications alone cannot identify the mechanism. For each main target, none of 2,000 random shifts of whole ZTF r observing days matched the power at the preset Gaia frequency. The same happens for the comparison star, illustrating why this test alone cannot resolve a daily alias. The false-positive rate across the original search remains unmeasured.

Continuous multicolour observations over several cycles could test for alternating minima. Spectra at different phases could test for orbital motion.
