---
id: two-t-dwarfs-galactic-plane-wise-spherex
name: "J1351-5503 and J2320+6557"
batch_count: 2
short_description: "Two cold brown dwarfs about 70 and 110 light-years away, hidden in the crowded Milky Way"
claim: "Two uncatalogued T dwarf candidates at low Galactic latitude, J1351-5503 (b = +6.8 deg) and J2320+6557 (b = +4.7 deg), both about T2-T3 from SPHEREx methane absorption, at photometric distances of about 22 and 33 pc. Each shows proper motion in WISE images from 2010 and 2024."
claim_type: new discovery
kind: brown-dwarf
uat:
  - T dwarfs
  - Brown dwarfs
  - Proper motions
moving: false
discoverer: "Andy Turner (@a91t) with Claude (Anthropic)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/two-t-dwarfs-galactic-plane-wise-spherex/J1351-2010-w2-clean.webp"
      label: "J1351-5503, WISE W2, 2010"
    - src: "findings/assets/two-t-dwarfs-galactic-plane-wise-spherex/J1351-2024-w2-clean.webp"
      label: "J1351-5503, WISE W2, 2024"
  fov_arcsec: 41
coords:
  ra_deg: 207.827
  dec_deg: -55.051
identifiers: ["J1351-5503", "J2320+6557"]
summary_rows:
  - {label: "J1351-5503", value: "RA 207.827, Dec -55.051, W2 14.30, W1-W2 1.17, T2-T3"}
  - {label: "J2320+6557", value: "RA 350.052, Dec +65.963, W2 15.19, W1-W2 1.46, T2-T3"}
credit:
  observed_by: "WISE/NEOWISE and SPHEREx (NASA/JPL-Caltech)"
  measured_by: "Andy Turner with Claude (Anthropic)"
  found_by: "Andy Turner with Claude (Anthropic)"
data:
  survey: "unTimely (unWISE time-domain catalogue); WISE and NEOWISE single exposures; SPHEREx quick release"
  release: "Public copies at IRSA / AWS Open Data"
  usage_rules: "Public data"
known_check:
  date: "2027-01-01"
  sources: ["SIMBAD (IDIA mirror)", "MOCAdb", "UltracoolSheet", "VizieR brown dwarf catalogues", "Kirkpatrick+2024 table 2", "Brooks+2024", "Karpov 2025", "Schneider+2026 (arXiv 2604.01323)", "Gagne+2026 (arXiv 2604.22012), all 16,917 rows", "Honaker+2026 (arXiv 2612.08216) object files", "RNAAS 9 252 and 10 291", "Skydex entries and pull requests"]
  result: "Neither object found. J1351-5503 has an unrelated star, TYC 8668-675-1, 18 arcsec away."
reported_to: "not yet"
reproduce:
  files:
    - path: findings/code/two-t-dwarfs-galactic-plane-wise-spherex/1_link_motions.py
      label: "Analysis script"
    - path: findings/code/two-t-dwarfs-galactic-plane-wise-spherex/2_select.py
      label: "Analysis script"
    - path: findings/code/two-t-dwarfs-galactic-plane-wise-spherex/3_spectrum.py
      label: "Analysis script"
    - path: findings/code/two-t-dwarfs-galactic-plane-wise-spherex/4_spherex_position.py
      label: "Analysis script"
    - path: findings/code/two-t-dwarfs-galactic-plane-wise-spherex/5_wise_2010_frames.py
      label: "Analysis script"
    - path: findings/code/two-t-dwarfs-galactic-plane-wise-spherex/6_neowise_2024_frames.py
      label: "Analysis script"
    - path: findings/code/two-t-dwarfs-galactic-plane-wise-spherex/7_get_frames.py
      label: "Analysis script"
    - path: findings/code/two-t-dwarfs-galactic-plane-wise-spherex/8_stack.py
      label: "Analysis script"
    - path: findings/code/two-t-dwarfs-galactic-plane-wise-spherex/9_shift_bootstrap.py
      label: "Analysis script"
    - path: findings/code/two-t-dwarfs-galactic-plane-wise-spherex/README.md
      label: "What each script does"
    - path: findings/code/two-t-dwarfs-galactic-plane-wise-spherex/candidates.csv
      label: "Measured values for both objects"
    - path: findings/code/two-t-dwarfs-galactic-plane-wise-spherex/neighbours.py
      label: "Analysis script"
    - path: findings/code/two-t-dwarfs-galactic-plane-wise-spherex/spectra.csv
      label: "Binned SPHEREx spectra"
    - path: findings/code/two-t-dwarfs-galactic-plane-wise-spherex/spherex_psf.py
      label: "Analysis script"
  data_inputs: "unTimely, WISE and NEOWISE single exposures, SPHEREx quick release images, IRSA public cloud buckets"
viewer_data:
  plot:
    made_from: {"file": "findings/code/two-t-dwarfs-galactic-plane-wise-spherex/spectra.csv", "x": "wavelength_um", "y": ["flux_uJy"], "err": "error_uJy", "by": "star"}
    mode: "scatter"
    x_label: "Wavelength (microns)"
    y_label: "Brightness (microjanskys)"
    highlight_x: [3.1, 3.6]
    series:
      - label: "J1351-5503"
        style: points
        points:
          [[0.909, 113.1, 48.8], [0.941, 137.7, 57.9], [0.978, 202, 93.8], [1.009, 190.2, 64.7], [1.041, 357.7, 84.7], [1.074, 421.2, 104.4], [1.107, 319.8, 62.6], [1.146, 220.6, 98.2],
           [1.178, 314, 71.2], [1.22, 554.6, 80.1], [1.295, 783.1, 110.5], [1.341, 266.3, 52.4], [1.388, 181.8, 55.1], [1.428, 147.9, 87.1], [1.474, 319.7, 90.5], [1.527, 492.5, 80.5],
           [1.571, 802.1, 98.1], [1.628, 531.2, 62.7], [1.68, 400.8, 65.7], [1.739, 431.4, 72.5], [1.794, 230.7, 84.8], [1.847, 202.4, 50], [1.907, 238.9, 54.2], [1.978, 235.9, 36.5],
           [2.032, 368.5, 44.9], [2.106, 528.1, 72.3], [2.169, 371.5, 67], [2.233, 185.6, 58], [2.303, 96.6, 45], [2.375, 144.9, 48.7], [2.468, 213.3, 42.5], [2.553, 242.3, 120.9],
           [2.633, 160.7, 39.1], [2.717, 144.8, 50.6], [2.791, 137.6, 63.9], [2.894, 184.8, 35], [3.006, 278.6, 39.1], [3.084, 221.7, 36.9], [3.183, 115.2, 30.8], [3.285, 105.3, 36.8],
           [3.389, 156.3, 36.7], [3.496, 115, 39.9], [3.607, 143.2, 39], [3.739, 408.3, 45.6], [3.853, 474.6, 33.9], [3.974, 581.9, 38.1], [4.112, 622.2, 32.8], [4.242, 387.3, 38.5],
           [4.384, 296.3, 37.3], [4.524, 197.6, 36.3], [4.677, 254.3, 34.5], [4.814, 175.6, 42.2]]
      - label: "J2320+6557"
        style: points
        points:
          [[0.915, 43, 23.1], [0.945, 13.9, 43], [0.976, 41.4, 26.8], [1.008, 85.3, 28.4], [1.041, 145.3, 31.3], [1.073, 128, 38], [1.108, 103.8, 26.1], [1.142, 14.7, 29.6],
           [1.183, 64.8, 24.8], [1.222, 240.6, 36.9], [1.252, 292.1, 36.4], [1.301, 174.9, 31.7], [1.343, 105.5, 49.8], [1.383, 12.7, 39.4], [1.435, 126.4, 38.8], [1.477, 48.8, 37.2],
           [1.522, 187.8, 39], [1.574, 222.4, 30.3], [1.628, 102.8, 30.5], [1.671, 126.4, 33.7], [1.728, 101.8, 39.9], [1.789, 112.6, 38.2], [1.853, 57, 24.8], [1.915, 84.4, 31.6],
           [1.974, 125.2, 34.5], [2.033, 156.2, 31.3], [2.098, 187.3, 35.8], [2.171, 115.3, 35.5], [2.251, 59.9, 34.6], [2.321, 114.7, 38.2], [2.382, 83.6, 40.3], [2.457, 48.5, 33.7],
           [2.549, 59.1, 31.2], [2.631, 53.2, 38], [2.701, 45.8, 22.9], [2.782, 65.6, 23.8], [2.886, 104.5, 37.5], [2.99, 70.3, 24.8], [3.088, 67, 33.3], [3.174, 60.6, 43.2],
           [3.278, 32.2, 34.9], [3.387, 32.9, 33.9], [3.508, 50.5, 28.4], [3.619, 85.8, 32.8], [3.736, 89.5, 28.1], [3.857, 205.3, 21.7], [3.981, 265.3, 29.5], [4.11, 371.6, 51.9],
           [4.25, 154.1, 27.5], [4.392, 258.8, 31.5], [4.531, 130, 39.9], [4.67, 74.2, 44.2], [4.818, 18.6, 46.8]]
---

## Plain-language summary
Two brown dwarfs, which form like stars but are too small to keep a star's nuclear fire going, have turned up about 70 and 110 light-years away, in the crowded band of the Milky Way where such faint things are easy to miss. NASA's SPHEREx telescope shows methane in both, and WISE pictures taken 14 years apart show both moving.

## Introduction
Faint sources near the Galactic plane blend with brighter stars, and at least two recent brown dwarf searches left that strip of sky out (arXiv 2611.37777 and 2607.26332). This search looked there on purpose.

## Methods
Candidates were red sources (W1-W2 > 1.1) with significant motion in the unTimely catalogue, 2010 to 2020, and spectra were extracted from SPHEREx images while fitting neighbouring stars at the same time. As a separate test, single WISE exposures from 2010 and 2024 were stacked and the positions compared, with other stars in each field as a control. The same search also picked out 13 brown dwarfs that were already known, which were removed.

## Results
Both spectra peak near 1.27, 1.58, 2.1 and 4.1 microns with deep absorption between, which gives types of about T2-T3 by eye.

| | J1351-5503 | J2320+6557 |
|---|---|---|
| Motion, unTimely (arcsec/yr, E, N) | +0.146, -0.136 | +0.180, +0.028 |
| Shift 2010 to 2024 (arcsec, E, N) | +2.9 ± 0.4, -1.7 ± 0.3 | +2.6 ± 1.1, +0.1 ± 0.6 |
| Flux at 3.1-3.5 over 3.95-4.2 microns | 0.20 ± 0.03 | 0.17 ± 0.06 |
| Distance from brightness | about 22 pc | about 33 pc |

Control stars in the same two fields shifted by about 0.1 arcsec.

## Discussion
Both remain candidates: the types are by eye, the distances assume normal brightness for the type, and both sit beside brighter stars. In SPHEREx, J1351-5503 is displaced by 2.9 arcsec against 1.9 predicted, probably because of its neighbour. A third object was left out because its position shift is unexplained. What would settle it is a near-infrared spectrum of each from a ground-based telescope.

Claude (Anthropic) wrote the analysis code, ran the search and checks, and drafted this entry, which Andy Turner reviewed.
