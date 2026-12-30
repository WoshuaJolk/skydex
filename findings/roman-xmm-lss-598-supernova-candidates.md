---
id: roman-xmm-lss-598-supernova-candidates
name: "J021925.47-054828.39 and 597 more supernova candidates in Roman's wide-area survey"
batch_count: 598
short_description: "598 new points of light in 11 square degrees of Roman images, most of them probably exploding stars"
claim: "Roman's wide-area survey images of the XMM-LSS field (programme 1400, 23 and 24 December 2026) contain 598 supernova candidates between F087 magnitude 21.4 and 26.7 that are absent from Subaru images of 2014 to 2018; 548 had no Transient Name Server name on 25 December 2026. Corrected for missed objects there are 57 +- 3 (statistical) +- 5 (systematic) per square degree brighter than magnitude 25, against a forecast of 54 (range 44 to 66)."
claim_type: new discovery
kind: supernova candidates
uat:
  - Supernovae
  - Time domain astronomy
  - Surveys
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-25"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/roman-xmm-lss-598-supernova-candidates/before.webp"
      label: "Before: Subaru, 2014 to 2018 (r, i, z)"
    - src: "findings/assets/roman-xmm-lss-598-supernova-candidates/now.webp"
      label: "Now: Roman, 23 and 24 December 2026 (F087, F146)"
  crosshair: false
  fov_arcsec: 32.4
  scale_label: "36 of the 598; each square is 5.4 arcsec wide, new star at its centre, north up, east left"
coords:
  ra_deg: 34.856106
  dec_deg: -5.807887
  epoch_mjd: 61398.0
identifiers:
  - "AT 2026aqce"
  - "Roman programme 1400"
  - "XMM-LSS"
summary_rows:
  - label: candidates
    value: "598"
    dim: "plus 76 doubtful"
  - label: no official name yet
    value: "528"
    dim: "Transient Name Server, 29 Dec 2026"
  - label: area
    value: "11.1 deg²"
  - label: per deg², F087 < 25
    value: "57 ± 3 ± 5"
    dim: "forecast 54, range 44 to 66"
  - label: changed within four days
    value: "20 rising, 18 fading"
    dim: "of 432 measured again on 27 December"
  - label: absent in Hubble or Webb images
    value: "21 of 22"
    dim: "with a clear answer"
viewer_data:
  plot:
    mode: scatter
    x_label: "F087 brightness (AB magnitude, fainter to the right)"
    y_label: "Colour F087 - F146 (blue is down, red is up)"
    series:
      - label: "36 in the picture"
        points: [[21.765, -0.74], [22.233, -0.52], [22.308, -0.89], [22.452, -0.98], [22.46, -0.28], [22.554, -0.81], [22.609, -0.74], [22.645, -1.01], [22.738, -0.55], [22.76, -1.01], [22.868, -0.49], [23.016, -0.78], [23.116, -0.02], [23.172, -0.44], [23.216, -0.68], [23.274, -1.01], [23.327, -0.3], [23.34, -0.59], [23.39, -0.33], [23.466, -0.54], [23.481, -0.22], [23.577, -0.23], [23.654, -0.09], [23.657, -0.68], [23.718, -0.59], [23.733, -0.55], [23.76, -0.54], [23.761, -0.1], [23.9, -0.26], [24.058, -0.35], [24.105, -0.04], [24.203, -0.39], [24.221, 0.11], [24.233, -0.1], [24.34, -0.17], [24.357, -0.36]]
      - label: "other candidates, officially named"
        points: [[21.396, -0.77], [21.902, -1.17], [21.925, -0.81], [22.38, -1.23], [22.461, -1.03], [22.507, -0.31], [22.514, -1.08], [22.523, -0.14], [22.732, -0.99], [22.785, -1.01], [22.877, -0.88], [22.915, -0.35], [22.931, -0.52], [22.954, -0.28], [23.05, -0.45], [23.111, 0.2], [23.137, -0.22], [23.16, 0.04], [23.161, -0.8], [23.28, -0.45], [23.281, -0.55], [23.316, -0.79], [23.363, -0.66], [23.365, 0.23], [23.369, -0.86], [23.428, -0.08], [23.446, -0.4], [23.606, -0.19], [23.636, -0.41], [23.767, -0.22], [23.796, -0.52], [23.972, -0.35], [23.984, -0.65], [23.997, -0.1], [24.013, 0.21], [24.031, -0.38], [24.184, -0.21], [24.186, -0.04], [24.23, -0.3], [24.305, -0.18], [24.319, -0.15], [24.336, -0.68], [24.458, 0.29], [24.56, -0.11], [24.576, 0.03], [24.714, -0.37], [24.721, -0.38], [24.832, -0.31], [24.862, -0.6], [24.87, -0.14], [25.171, -0.33], [25.347, -0.16]]
      - label: "other candidates, no name yet"
        points: [[22.352, -0.51], [22.387, -0.36], [22.56, -0.36], [22.573, -0.69], [22.65, -0.46], [22.781, -0.79], [22.811, -0.05], [22.868, -0.91], [22.998, 0.44], [23.054, 0.05], [23.061, -0.42], [23.124, -0.64], [23.125, -0.16], [23.134, -0.59], [23.19, -0.3], [23.232, -0.44], [23.278, 0.14], [23.336, -0.99], [23.362, -0.7], [23.41, -0.36], [23.444, -0.69], [23.459, -0.65], [23.486, -0.34], [23.522, -0.06], [23.522, -0.6], [23.525, -0.23], [23.533, 0.31], [23.558, -0.12], [23.569, -0.52], [23.571, 0.34], [23.583, 0.53], [23.59, -0.25], [23.622, -0.29], [23.622, 0.02], [23.648, -0.37], [23.649, -0.52], [23.686, -0.53], [23.71, -0.44], [23.738, -0.72], [23.744, 0.05], [23.75, -0.21], [23.754, -0.13], [23.771, -0.04], [23.788, 0.11], [23.795, -0.46], [23.802, -0.64], [23.804, -0.38], [23.81, -0.1], [23.813, -0.56], [23.815, -0.13], [23.82, -0.39], [23.822, -0.41], [23.849, -0.08], [23.86, 0.46], [23.861, -0.24], [23.867, -0.47], [23.868, -0.51], [23.883, -0.24], [23.887, -0.53], [23.889, -0.58], [23.89, -0.28], [23.907, -0.2], [23.923, -0.45], [23.928, -0.48], [23.928, -0.46], [23.929, -0.2], [23.936, 0.27], [23.971, 0.35], [23.977, -0.53], [24.012, 0.19], [24.014, -0.4], [24.028, -0.57], [24.037, -0.3], [24.037, -0.51], [24.046, -0.54], [24.058, -0.63], [24.063, -0.38], [24.068, -0.47], [24.073, -0.03], [24.085, -0.04], [24.091, -0.34], [24.097, -0.6], [24.101, -0.53], [24.103, -0.49], [24.104, -0.13], [24.107, -0.32], [24.123, -0.36], [24.145, 0.32], [24.151, -0.44], [24.174, -0.25], [24.175, -0.1], [24.178, -0.48], [24.18, -0.07], [24.181, -0.35], [24.191, -0.17], [24.224, 0.31], [24.235, -0.27], [24.241, 0.04], [24.256, -0.33], [24.261, -0.22], [24.266, -0.27], [24.268, -0.19], [24.28, -0.09], [24.287, -0.54], [24.297, -0.1], [24.306, -0.34], [24.307, -0.11], [24.315, -0.29], [24.318, -0.05], [24.32, -0.27], [24.32, -0.24], [24.323, -0.4], [24.326, -0.43], [24.338, 0.02], [24.338, -0.26], [24.362, -0.2], [24.365, -0.09], [24.367, 0.24], [24.383, -0.33], [24.384, 0.21], [24.386, -0.24], [24.39, -0.37], [24.415, -0.12], [24.419, -0.37], [24.425, -0.52], [24.427, -0.33], [24.428, 0.15], [24.43, -0.5], [24.441, -0.34], [24.45, -0.15], [24.451, -0.06], [24.476, -0.28], [24.481, -0.51], [24.481, 0.33], [24.486, -0.48], [24.487, -0.27], [24.495, -0.08], [24.495, -0.21], [24.497, 0.02], [24.497, 0.04], [24.505, -0.21], [24.526, -0.55], [24.546, 0.17], [24.551, -0.01], [24.557, -0.62], [24.561, -0.35], [24.567, 0.52], [24.57, -0.24], [24.581, -0.01], [24.582, 0.37], [24.586, -0.08], [24.587, -0.41], [24.59, -0.37], [24.597, 0.46], [24.6, -0.13], [24.603, -0.15], [24.605, 0.06], [24.605, -0.12], [24.607, 0.13], [24.613, -0.34], [24.625, 0.24], [24.631, -0.06], [24.635, -0.3], [24.636, -0.6], [24.638, -0.26], [24.638, -0.33], [24.639, -0.49], [24.644, -0.45], [24.648, -0.59], [24.651, -0.61], [24.653, -0.19], [24.668, -0.17], [24.669, 0.15], [24.673, -0.39], [24.674, -0.44], [24.679, -0.37], [24.681, -0.66], [24.684, -0.35], [24.687, -0.07], [24.689, -0.27], [24.692, 0.46], [24.701, -0.47], [24.702, 0.43], [24.704, 0.01], [24.708, -0.08], [24.711, 0.31], [24.722, -0.43], [24.723, -0.45], [24.726, -0.25], [24.726, -0.61], [24.729, -0.62], [24.739, -0.47], [24.74, 0.3], [24.741, 0.46], [24.746, -0.52], [24.747, -0.66], [24.747, 0.02], [24.748, -0.48], [24.748, -0.45], [24.76, 0.18], [24.766, -0.18], [24.775, -0.08], [24.777, -0.36], [24.78, -0.56], [24.782, -0.21], [24.783, -0.18], [24.789, 0.26], [24.794, -0.24], [24.805, -0.05], [24.809, -0.0], [24.819, 0.02], [24.821, 0.26], [24.822, -0.98], [24.84, -0.36], [24.841, -0.01], [24.843, 0.26], [24.848, -0.01], [24.858, 0.1], [24.859, -0.18], [24.859, -1.07], [24.859, -0.0], [24.865, 0.42], [24.871, -0.47], [24.874, -0.23], [24.879, 0.18], [24.884, -0.15], [24.886, 0.02], [24.888, -0.23], [24.889, 0.28], [24.891, -0.65], [24.892, -0.71], [24.897, -0.17], [24.897, -0.54], [24.9, -0.02], [24.901, 0.4], [24.907, -0.18], [24.912, -0.05], [24.914, -0.34], [24.918, -0.5], [24.918, -0.22], [24.926, -0.09], [24.942, 0.01], [24.944, 0.1], [24.952, -0.19], [24.959, 0.15], [24.961, -0.29], [24.962, -0.08], [24.974, -0.2], [24.975, 0.31], [24.976, 0.41], [24.976, -0.35], [24.978, -0.42], [24.981, 0.3], [24.99, -0.12], [24.999, -0.08], [24.999, -0.48], [25.003, 0.37], [25.003, 0.11], [25.005, 0.34], [25.006, -0.13], [25.018, -0.06], [25.022, -0.43], [25.027, 0.03], [25.037, 0.13], [25.044, 0.03], [25.046, -0.43], [25.049, -0.08], [25.053, 0.06], [25.059, -0.6], [25.059, -0.02], [25.06, -0.06], [25.062, 0.28], [25.063, -0.06], [25.066, -0.65], [25.072, 0.25], [25.073, 0.13], [25.073, -0.34], [25.075, -0.03], [25.077, -0.48], [25.078, -0.56], [25.08, 0.24], [25.085, -0.45], [25.092, -0.83], [25.102, 0.1], [25.108, -0.01], [25.108, -0.68], [25.108, -0.38], [25.108, 0.04], [25.11, -0.64], [25.116, -0.65], [25.124, 0.22], [25.128, 0.42], [25.128, 0.22], [25.129, -0.12], [25.129, -0.83], [25.133, -0.55], [25.134, 0.3], [25.135, -0.25], [25.136, 0.12], [25.138, -0.16], [25.139, -0.17], [25.14, 0.2], [25.14, -0.24], [25.146, -0.88], [25.155, -0.41], [25.16, -0.47], [25.162, 0.31], [25.163, -0.14], [25.163, -0.59], [25.164, -0.18], [25.167, -0.63], [25.168, -0.69], [25.169, 0.05], [25.172, -0.49], [25.174, -0.17], [25.177, -0.91], [25.178, 0.27], [25.179, 0.04], [25.179, -0.95], [25.18, 0.42], [25.182, -0.55], [25.183, -0.72], [25.186, -0.47], [25.186, 0.36], [25.19, 0.11], [25.193, -0.16], [25.193, -0.2], [25.193, 0.38], [25.203, -0.2], [25.212, -0.67], [25.213, 0.39], [25.217, -0.41], [25.231, -0.19], [25.234, -0.26], [25.24, -0.15], [25.244, 0.42], [25.249, -0.04], [25.252, -0.3], [25.257, -0.46], [25.259, -0.66], [25.274, -0.56], [25.275, -0.34], [25.28, 0.33], [25.281, -0.06], [25.288, 0.26], [25.293, -0.41], [25.296, -0.05], [25.297, 0.28], [25.297, -0.46], [25.301, 0.3], [25.305, -0.38], [25.312, 0.01], [25.315, -0.26], [25.321, -0.41], [25.335, 0.23], [25.337, -0.6], [25.338, -0.07], [25.339, 0.03], [25.34, -0.16], [25.346, 0.58], [25.35, -0.56], [25.351, -0.21], [25.358, -0.52], [25.361, -0.42], [25.363, -0.44], [25.369, -0.18], [25.372, 0.02], [25.373, 0.01], [25.374, -0.41], [25.376, 0.35], [25.38, 0.24], [25.383, -0.74], [25.385, 0.43], [25.385, 0.2], [25.387, 0.02], [25.388, -0.16], [25.394, 0.16], [25.399, -0.52], [25.4, -0.26], [25.411, 0.32], [25.417, -0.5], [25.421, -0.44], [25.421, 0.22], [25.424, 0.09], [25.425, -0.26], [25.425, -0.4], [25.434, -0.05], [25.436, 0.38], [25.441, -0.65], [25.441, 0.16], [25.443, -0.38], [25.447, -0.37], [25.448, 0.57], [25.45, 0.01], [25.457, 0.5], [25.459, -0.62], [25.459, 0.18], [25.477, -0.38], [25.48, 0.37], [25.482, -0.04], [25.483, 0.02], [25.485, 0.03], [25.487, 0.02], [25.49, -0.16], [25.492, 0.13], [25.492, -0.02], [25.495, 0.05], [25.497, -0.3], [25.5, 0.23], [25.51, -0.04], [25.513, -0.75], [25.519, -0.26], [25.521, -0.27], [25.526, 0.46], [25.528, -0.48], [25.539, -0.66], [25.54, -0.53], [25.547, 0.16], [25.548, -0.68], [25.552, 0.08], [25.554, -0.11], [25.56, -0.32], [25.579, -0.27], [25.604, -0.28], [25.607, -0.2], [25.607, 0.17], [25.61, 0.1], [25.614, -0.61], [25.615, 0.34], [25.621, 0.17], [25.621, -0.15], [25.621, -0.34], [25.629, -0.7], [25.63, -0.58], [25.636, -0.25], [25.641, -0.58], [25.647, -0.1], [25.647, 0.26], [25.656, 0.21], [25.67, 0.28], [25.67, -0.44], [25.671, -0.52], [25.674, 0.06], [25.674, 0.33], [25.675, -0.59], [25.676, -0.38], [25.681, 0.21], [25.683, 0.21], [25.689, -0.47], [25.689, -0.41], [25.695, -0.3], [25.696, -0.54], [25.699, 0.05], [25.7, 0.29], [25.701, -0.36], [25.702, -0.55], [25.702, 0.15], [25.715, -0.46], [25.726, -0.23], [25.727, 0.03], [25.73, -0.28], [25.734, -0.36], [25.735, 0.42], [25.742, -0.68], [25.743, -0.47], [25.747, 0.13], [25.75, -0.34], [25.753, 0.3], [25.767, 0.26], [25.77, 0.32], [25.776, -0.64], [25.78, -0.26], [25.788, -0.6], [25.79, -0.02], [25.791, -0.02], [25.796, 0.1], [25.814, -0.28], [25.82, 0.45], [25.829, 0.16], [25.841, 0.31], [25.843, -0.25], [25.849, 0.45], [25.867, -0.07], [25.915, 0.15], [25.925, -0.31], [25.932, -0.14], [25.934, -0.59], [25.936, -0.05], [25.951, 0.17], [25.957, -0.48], [25.965, -0.45], [25.984, -0.22], [25.992, -0.02], [25.993, -0.6], [26.01, -0.11], [26.034, 0.27], [26.039, 0.15], [26.067, 0.12], [26.074, 0.08], [26.081, -0.08], [26.092, 0.28], [26.121, -0.43], [26.137, -0.68], [26.16, -0.82], [26.179, 0.12], [26.181, -0.36], [26.196, 0.27], [26.387, -0.46], [26.703, 0.33]]
reproduce:
  command: null
  files:
    - path: findings/code/roman-xmm-lss-598-supernova-candidates/candidates.csv
      label: "All 598 candidates and 76 doubtful ones: positions, magnitudes, colours, 19-hour changes, change by 27 December, hosts, names"
    - path: findings/code/roman-xmm-lss-598-supernova-candidates/counts.csv
      label: "Number per square degree against the forecast"
  repo: null
  data_inputs: "Roman programme 1400 level 2 images from MAST (F087 and F146, passes 061 and 062); Subaru HSC public data release 2 image tiles from CDS"
credit:
  observed_by: "Nancy Grace Roman Space Telescope (NASA/STScI), programme 1400; Subaru Hyper Suprime-Cam survey (before images)"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: "Roman High Latitude Wide Area Survey, deep tier; Subaru HSC-SSP"
  release: "Roman level 2 images on MAST, 24 December 2026; HSC PDR2"
  usage_rules: "Public data. Roman images have no exclusive-use period."
known_check:
  date: "2026-12-29"
  sources:
    - Transient Name Server
    - Rubin public alerts (ALeRCE, Fink)
    - Skydex
    - arXiv
    - Milliquas
    - Gaia DR3
  result: "Compared with all Transient Name Server objects in the field discovered since January 2024: on 25 December 2026, 50 of the 598 already had a name, nearly all from Rubin, and 18 of those were classified (14 type Ia, 4 type II). Another 40 without a name had public Rubin alerts. By 29 December 70 have a name: 13 from our own report and 7 more reported by others. All are marked in the table. As far as we could find, no supernova search of Roman's wide-area survey had been published."
reported_to: "Transient Name Server, 29 December 2026: 13 candidates that rose or faded, now AT 2026assn to AT 2026assz. The others have not been reported by us."
---

## Plain-language summary
Roman began its wide-area survey this month, and we compared its first pictures of one 11-square-degree field with Subaru pictures taken 8 to 12 years earlier. We found 598 new points of light, most of them beside or inside galaxies, and most are probably supernovae: stars seen in the weeks to months after they exploded.

## Introduction
Roman's dedicated supernova survey starts in January 2027. The wide-area survey photographs the same sky only a few times, so its supernovae have to be found against older images from another telescope, and this field shows how many are waiting there.

## Methods
We subtracted Subaru i and z images, matched to the same sharpness, from Roman F087 images (two visits 19 hours apart; 33 of the main candidates were in reach of only one), and kept star-like sources whose light was not there before, measured again in F146. More than 25,000 planted stars gave the share we miss. Sources that are very red, that moved, or whose old light was already a point were removed, as they are mostly cool stars and active galaxies. We then looked for old light at every position in the raw Subaru images, compared 32 candidates with older Hubble or Webb images, and inspected every picture by eye; this removed 21 and, with Rubin's light curves, moved 76 to a "doubtful" list.

## Results
| F087 brighter than | candidates (main + doubtful) | per deg², corrected | forecast |
|---|---|---|---|
| 23 | 34 + 6 | 5.0 ± 0.8 | 4.5 |
| 24 | 132 + 13 | 18.8 ± 1.6 | 18.0 |
| 25 | 342 + 27 | 56.9 ± 3.3 | 54.4 |
| 25.5 | 497 + 48 | 96.9 ± 4.8 | 83.9 |

About half lie within one galaxy radius, against 2 to 4% for shifted positions. Of 76 objects in this field whose Rubin light curves look like supernovae, the search found 59 (78%). Of 22 candidates with a clear answer from older Hubble or Webb images, 21 were absent and the other one was removed; 10 more were probably absent or undecided. The next Roman pass (F129, 24 and 25 December) already covers 116 main candidates bright enough to show there, and 115 are seen again. Seven brighter than magnitude 24.5 rose by more than 7% in both filters within 19 hours, where measurement errors would give 0.4. The 43 likely host galaxies with a secure measured redshift reach 1.45.

**Update, 28 December: third visit.** Roman photographed most of the field again in F146 on 27 December, and 432 of the 598 have a good new measurement. Compared with 23 and 24 December, 20 are clearly rising and 18 clearly fading (by more than 10% and 4 sigma). None of 752 ordinary stars changed that much, and none of the candidates did between the first two visits. The largest rise is a factor of 1.9; the fastest fade is J021759.24-050749.94, down 33%. The table lists the change for each source.

**Update, 29 December: official names.** We reported 13 of the 38 rising or fading candidates to the Transient Name Server, where they are now AT 2026assn to AT 2026assz. Seven more have been named from other reports since 25 December, among them J021925.47-054828.39, which this page is named after, now AT 2026aqce. That leaves 528 without an official name.

## Discussion
The third visit shows fewer changes than our forecast: 38 against about 78, or 67 against about 119 at the 3-sigma level. The shortfall is largest for sources fainter than 24.8 within 0.8 arcsec of a galaxy's centre, where 7 of 123 changed at 3 sigma against 28 expected; farther out or with no galaxy it is 48 of 250 against 70. Nine of those faint inner sources have usable older Hubble or Webb images; six were clearly absent and three probably, so most should be new. But galaxy light under them may hide changes, the forecast may hold too many young supernovae, and some may not be supernovae. A steady source is therefore neither confirmed nor ruled out.

These are candidates: only 18 have a spectrum on record. The forecast was fixed beforehand, but two patches with a faulty Subaru image and the red and variable sources were taken out after a first count came out 1.7 times too high, so the agreement is not a blind test. Without the 1.6-fold correction to the published rate of core-collapse supernovae, the forecast below magnitude 25 would be 46. The cuts lose real ones too, among them the known superluminous supernova SN 2026amnh, and supernovae close to bright galaxy centres are underrepresented; some of the 14 at a galaxy's exact centre may be black holes. Magnitudes are tied to Dark Energy Survey stars, 0.15 mag brighter in F087 than the Roman pipeline's scale. Roman has already begun another pass over the field in a third filter; later passes will show which sources have changed, and spectra of the brightest would settle them.
