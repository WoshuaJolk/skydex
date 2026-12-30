---
id: wolf-1130-gaia-dr4-white-dwarf-mass-independent-check
name: "Wolf 1130: an independent fit of the Gaia DR4 photocentre orbit also gives an ordinary-mass white dwarf"
short_description: "Own fit of Gaia DR4 epoch astrometry: Wolf 1130's white dwarf is about 0.5-0.7 Msun, not 1.24 as claimed in 2018"
claim: "Luo (doi:10.5281/zenodo.25782020, v1.1) reported that the photocentre orbit of the 0.4967-day red dwarf + white dwarf pair Wolf 1130 AB (Gl 781) in Gaia DR4 epoch astrometry gives a white dwarf of 0.59 Msun (95%: 0.53-0.66), not the 1.24 Msun of Mace et al. 2018 (arXiv:1802.04803). An independent fit of the same data, with the period and phase taken from Gaia DR4's own SB1 orbit, one point per passage and a bootstrap, reproduces the orbit: semi-major axis 0.487 mas (0.470-0.508) against 0.481, axis ratio 0.667 (0.62-0.72) against 0.685. The sky motion is in phase with the velocity orbit as a real orbit requires (its two parts 89.5 deg apart, the in-phase part larger), and adding it lowers chi2 from 2975 to 58 for 77 passages. For a red dwarf of 0.29 Msun the white dwarf is 0.62 (0.58-0.66) Msun from the orbit size and 0.54 (0.49-0.61) from its shape. The shape route is independent of Gaia's scale and of light from the white dwarf. A 1.24 Msun orbit (0.691 mas, ratio 0.873) gives chi2 1012. The IGRINS rotation route of the original note was not checked."
claim_type: link
uat:
  - White dwarf stars
  - Astrometric binary stars
  - Spectroscopic binary stars
kind: "independent check of a reported white dwarf mass (Gaia DR4 photocentre orbit)"
moving: false
discoverer: "Dimitrios Kapsoulis (@jimkaps), with Claude (Anthropic); Gaia DR4 mass claim by Fanjing Luo"
discovered_date: "2026-12-30"
viewer: data-plot
viewer_data:
  plot:
    mode: scatter
    x_label: "Orbit model, along scan (mas)"
    y_label: "Gaia DR4 position minus star motion (mas), one point per passage"
    series:
      - label: "Against the orbit fitted here (0.487 mas, ratio 0.667)"
        points: [[-0.485, -0.459], [-0.19, -0.173], [0.222, 0.187], [-0.1, -0.037], [0.425, 0.412], [-0.382, -0.334], [0.428, 0.496], [0.458, 0.39], [0.382, 0.38], [0.225, 0.197], [0.201, 0.15], [0.468, 0.451], [-0.237, -0.343], [-0.016, -0.076], [0.342, 0.347], [0.473, 0.483], [-0.178, -0.172], [-0.111, -0.11], [-0.346, -0.349], [0.303, 0.29], [-0.032, -0.072], [0.209, 0.176], [-0.448, -0.49], [-0.401, -0.419], [0.26, 0.267], [0.349, 0.333], [0.486, 0.54], [-0.47, -0.55], [0.359, 0.366], [-0.049, -0.043], [0.016, 0.021], [-0.338, -0.365], [0.242, 0.208], [0.191, 0.164], [-0.264, -0.255], [-0.226, -0.186], [-0.42, -0.498], [0.02, 0.02], [0.294, 0.212], [-0.387, -0.406], [-0.02, -0.08], [-0.266, -0.23], [-0.361, -0.389], [0.125, 0.064], [-0.211, -0.207], [-0.247, -0.212], [0.19, 0.207], [-0.051, -0.002], [-0.307, -0.354], [-0.256, -0.294], [0.297, 0.217], [-0.423, -0.439], [0.069, 0.014], [0.483, 0.443], [0.379, 0.368], [-0.141, -0.136], [0.063, 0.049], [-0.032, -0.065], [-0.394, -0.46], [-0.038, -0.092], [0.162, 0.154], [0.313, 0.33], [-0.325, -0.326], [-0.314, -0.382], [0.348, 0.381], [0.469, 0.428], [-0.298, -0.246], [0.387, 0.371], [0.148, 0.113], [-0.322, -0.25], [0.127, 0.145], [0.34, 0.369], [-0.3, -0.342], [0.072, 0.116], [-0.311, -0.26], [0.432, 0.414], [0.305, 0.326]]
      - label: "Same data against the best orbit allowed for a 1.24 Msun white dwarf"
        points: [[-0.691, -0.459], [-0.188, -0.173], [0.402, 0.187], [-0.273, -0.037], [0.651, 0.412], [-0.583, -0.334], [0.654, 0.496], [0.673, 0.39], [0.633, 0.38], [0.338, 0.197], [0.437, 0.15], [0.676, 0.451], [-0.418, -0.343], [-0.017, -0.076], [0.589, 0.347], [0.655, 0.483], [-0.329, -0.172], [-0.086, -0.11], [-0.473, -0.349], [0.36, 0.29], [-0.071, -0.072], [0.303, 0.176], [-0.671, -0.49], [-0.603, -0.419], [0.397, 0.267], [0.615, 0.333], [0.691, 0.54], [-0.68, -0.55], [0.542, 0.366], [-0.132, -0.043], [0.079, 0.021], [-0.568, -0.365], [0.368, 0.208], [0.271, 0.164], [-0.301, -0.255], [-0.327, -0.186], [-0.655, -0.498], [-0.0, 0.02], [0.478, 0.212], [-0.6, -0.406], [0.083, -0.08], [-0.446, -0.23], [-0.621, -0.389], [0.288, 0.064], [-0.299, -0.207], [-0.502, -0.212], [0.218, 0.207], [-0.055, -0.002], [-0.499, -0.354], [-0.517, -0.294], [0.485, 0.217], [-0.644, -0.439], [0.124, 0.014], [0.69, 0.443], [0.523, 0.368], [-0.292, -0.136], [0.122, 0.049], [-0.159, -0.065], [-0.575, -0.46], [0.027, -0.092], [0.373, 0.154], [0.532, 0.33], [-0.57, -0.326], [-0.574, -0.382], [0.598, 0.381], [0.674, 0.428], [-0.44, -0.246], [0.638, 0.371], [0.106, 0.113], [-0.463, -0.25], [0.178, 0.145], [0.423, 0.369], [-0.577, -0.342], [0.158, 0.116], [-0.426, -0.26], [0.648, 0.414], [0.554, 0.326]]
      - label: "Perfect agreement"
        points: [[-0.75, -0.75], [0.75, 0.75]]
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 301.249455
  dec_deg: 54.429838
  epoch_mjd: 57936.375
identifiers: ["Wolf 1130", "Gl 781", "V1513 Cyg", "Gaia DR4 2185710338703934976", "Gaia DR3 2185710338703934976", "doi:10.5281/zenodo.25782020", "doi:10.5281/zenodo.25796212"]
summary_rows:
  - label: "Velocity orbit (Gaia DR4 SB1)"
    value: "P 0.49670420 d, K 122.43 +/- 0.67 km/s, e 0.011; mass function 0.0944 Msun"
  - label: "Photocentre orbit, this fit"
    value: "a 0.487 mas (0.470-0.508), axis ratio 0.667 (0.62-0.72); original note 0.481 and 0.685"
  - label: "Orbit test"
    value: "in-phase and quarter-phase parts 89.5 deg apart; chi2 2975 without orbit, 58 with, 77 passages"
  - label: "White dwarf mass (red dwarf 0.29 Msun)"
    value: "0.62 (0.58-0.66) from size, 0.54 (0.49-0.61) from shape; red dwarf 0.25-0.35 gives 0.46-0.72"
  - label: "1.24 Msun (Mace et al. 2018)"
    value: "needs 0.691 mas and ratio 0.873; chi2 1012; would need Gaia's scale near 0.70"
reproduce:
  command: "cd findings/code/wolf-1130-gaia-dr4-white-dwarf-mass-independent-check && python3 w1130fit.py <gaia_dr4_epoch_astrometry.csv> <out> && python3 fig1130.py <gaia_dr4_epoch_astrometry.csv> <out> <figdir>"
  files:
    - path: findings/code/wolf-1130-gaia-dr4-white-dwarf-mass-independent-check/README.txt
      label: "Where to get the Gaia data, and how to run"
    - path: findings/code/wolf-1130-gaia-dr4-white-dwarf-mass-independent-check/w1130fit.py
      label: "Passage means, free-ellipse and physical orbit fits, 1.24 Msun test, bootstrap"
    - path: findings/code/wolf-1130-gaia-dr4-white-dwarf-mass-independent-check/fig1130.py
      label: "Figure"
    - path: findings/code/wolf-1130-gaia-dr4-white-dwarf-mass-independent-check/w1130fit.json
      label: "All fitted numbers"
    - path: findings/code/wolf-1130-gaia-dr4-white-dwarf-mass-independent-check/mass_table.txt
      label: "Masses for other red-dwarf masses and Gaia scales"
  repo: "https://doi.org/10.5281/zenodo.25796212"
  data_inputs: "Gaia DR4 epoch astrometry of source 2185710338703934976 (ESA archive, RETRIEVAL_TYPE=EPOCH_ASTROMETRY, about 0.2 MB); Gaia DR4 nss_two_body_orbit SB1 solution for the same source"
credit:
  observed_by: "ESA Gaia"
  measured_by: "Claude (Anthropic) for Dimitrios Kapsoulis"
  found_by: "Fanjing Luo measured the Gaia DR4 orbit and mass (doi:10.5281/zenodo.25782020); this entry is the independent check"
---

## Evidence
- Gaia DR4 epoch astrometry: per transit the sky-mapper entry is dropped, CCD outliers are clipped at 4 robust sigma, and the CCD positions are averaged along scan, leaving 77 passages (677 CCD positions). The original note fits all CCD positions with noise terms instead.
- Orbit phase from Gaia DR4's own SB1 solution, not the 2018 velocities. The two agree, and the derived phase matches the original note to 0.0002 d. Gaia DR4 publishes no astrometric orbit for this star.
- A physical circular orbit (a, i and node free) and a free ellipse give the same chi2 (58.2 and 58.1) and the same size and shape. The ranges come from 300 bootstrap resamplings of the passages.

## Caveats
- Same Gaia file as the original note, so this checks the analysis, not the data.
- If Gaia showed orbits this small at 0.86 of their true size, as the original note's control pairs suggest, the size route gives about 0.82 Msun. The shape route is unaffected.
- The red-dwarf mass of 0.29 Msun comes from its brightness. The orbit is held circular.
- The original note's second route, the red dwarf's rotation in IGRINS spectra, was not checked.
