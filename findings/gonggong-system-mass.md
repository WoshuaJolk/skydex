---
id: gonggong-system-mass
name: "(225088) Gonggong and Xiangliu may be 20% more massive than estimated in 2019"
short_description: "Gonggong and Xiangliu may be 20% more massive than previously estimated"
claim: "Gonggong is a trans-Neptunian object in Neptune’s 10:3 resonance (barycentric a = 67.07 au, e = 0.503, i = 30.8°). Nine Hubble visits from 2009 to 2019 give a candidate system mass of (2.11 ± 0.05) × 10²¹ kg from Xiangliu’s orbit. The uncertainty is formal. Separate filter fits give 1.92 and 2.15 × 10²¹ kg."
claim_type: measurement
status: candidate
kind: trans-neptunian-object
uat:
  - "Trans-Neptunian objects"
  - "Resonant Kuiper belt objects"
  - "Binary small Solar System bodies"
  - "Orbit determination"
moving: true
discoverer: "Ba Cong Vu (@souhhcong)"
affiliation: "Independent researcher"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: findings/assets/gonggong-system-mass/orbit-2019-08-12.webp
  cutout_label: "Xiangliu on 2019-08-12, Gonggong's light removed. Red: our orbit. Blue: 2019 orbit. Circles: predicted places"
  cutouts:
    - src: findings/assets/gonggong-system-mass/orbit-2019-08-12.webp
      label: "Day 22 of the 25-day orbit · 2019-08-12 · red: our orbit, blue: 2019 orbit"
      crosshair: false
    - src: findings/assets/gonggong-system-mass/orbit-2017-10-03.webp
      label: "Day 0 of the 25-day orbit · 2017-10-03 · red: our orbit, blue: 2019 orbit"
      crosshair: false
    - src: findings/assets/gonggong-system-mass/orbit-2019-07-24.webp
      label: "Day 3 of the 25-day orbit · 2019-07-24 · red: our orbit, blue: 2019 orbit"
      crosshair: false
    - src: findings/assets/gonggong-system-mass/orbit-2017-10-11.webp
      label: "Day 8 of the 25-day orbit · 2017-10-11 · red: our orbit, blue: 2019 orbit"
      crosshair: false
    - src: findings/assets/gonggong-system-mass/orbit-2019-07-30.webp
      label: "Day 9 of the 25-day orbit · 2019-07-30 · red: our orbit, blue: 2019 orbit"
      crosshair: false
    - src: findings/assets/gonggong-system-mass/orbit-2017-12-05.webp
      label: "Day 12 of the 25-day orbit · 2017-12-05 · red: our orbit, blue: 2019 orbit"
      crosshair: false
    - src: findings/assets/gonggong-system-mass/orbit-2017-10-18.webp
      label: "Day 15 of the 25-day orbit · 2017-10-18 · red: our orbit, blue: 2019 orbit"
      crosshair: false
  crosshair: false
  fov_arcsec: 1.8
  scale_label: "Hubble F350LP, 1.8 arcsec field, north up, east left"
coords:
  ra_deg: 336.54915
  dec_deg: -11.85307
  epoch_mjd: 58694.73
identifiers:
  - "(225088) Gonggong"
  - "2007 OR10"
  - "(225088) Gonggong I Xiangliu"
summary_rows:
  - label: "Class"
    value: "10:3 resonant"
    dim: "all 11 test orbits stay in this Neptune resonance for 10 Myr"
  - label: "Orbit"
    value: "a 67.066 ± 0.002 au · e 0.503 · i 30.80°"
    dim: "Gonggong around the Sun · barycentric, JPL solution 25, June 2026"
  - label: "Perihelion and aphelion"
    value: "q 33.30 au · Q 100.83 au"
    dim: "88.3 au from the Sun in July 2019"
  - label: "Orbital period"
    value: "549 years"
    dim: "Xiangliu circles Gonggong in 25.221 days"
  - label: "Observation arc"
    value: "Xiangliu: November 2009 to August 2019"
    dim: "nine Hubble visits; two of the positions are by Kiss et al. (2019)"
  - label: "Brightness and size"
    value: "V ≈ 21.3 in July 2019 · H_V = 1.82 (MPC)"
    dim: "Gonggong 1,230 ± 50 km, Xiangliu under 100 km across (Kiss et al. 2019)"
  - label: "System mass"
    value: "(2.11 ± 0.05) × 10²¹ kg"
    dim: "formal error only · assumed systematic uncertainty 0.10 × 10²¹ kg · Kiss et al. (2019) (1.75 ± 0.07) × 10²¹ kg"
reproduce:
  command: python3 findings/code/gonggong-system-mass/check.py
  files:
    - path: findings/code/gonggong-system-mass/misses.csv
      label: Residuals by visit
    - path: findings/code/gonggong-system-mass/plot.csv
      label: Chart values and marker positions
    - path: findings/code/gonggong-system-mass/check.py
      label: "Fits both orbit directions and reproduces the mass and chart"
    - path: findings/code/gonggong-system-mass/positions.csv
      label: "Positions of Xiangliu, by visit and filter"
    - path: findings/code/gonggong-system-mass/notes.md
      label: "Method, checks and limits"
  repo: null
  data_inputs: "104 public Hubble WFC3 exposures (MAST, programmes 15207 and 15500); geometry from JPL Horizons"
credit:
  observed_by: "Hubble Space Telescope, WFC3, programmes 15207 and 15500 (PI A. Parker)"
  measured_by: "Ba Cong Vu, with AI assistance. The positions of 2009 and 2010 are by Kiss et al. (2019)."
  found_by: "Ba Cong Vu, with AI assistance. Xiangliu was discovered by Kiss et al. (2017), who also published the first orbit and mass (2019)."
data:
  survey: "Hubble Space Telescope"
  release: "Public MAST archive, calibrated _flc files"
  usage_rules: "Public data. Based on observations made with the NASA/ESA Hubble Space Telescope, obtained from the MAST archive at the Space Telescope Science Institute."
known_check:
  date: "2027-01-01"
  sources:
    - "SkyDex findings, by name"
    - "arXiv and Wikipedia, by name"
    - "Web search"
    - "Kiss et al. (2026), EPSC2026-1136, doi:10.5194/epsc2026-1136"
  result: "Kiss et al. (2026) report a revised orbit using additional Hubble measurements. Their abstract gives neither the observing dates nor a revised mass. We found no public numerical result to compare and make no priority claim."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/gonggong-system-mass/plot.csv", "x": "display_x", "y": ["offset_mas"], "err": "measurement_error_mas", "by": "orbit"}
    mode: "scatter"
    x_label: "Hubble visit (paired points share the same measurement error)"
    y_label: "Offset from predicted position (mas)"
    series:
      - label: "Kiss et al. (2019)"
        style: points
        points:
          [[0.86, 5.8, 3.2], [1.86, 0.9, 4.7], [2.86, 10.4, 6.6], [3.86, 25.5, 5.7], [4.86, 21.8, 7.2], [5.86, 12.5, 6.9], [6.86, 9.7, 7.6], [7.86, 23.1, 5.5],
           [8.86, 63.1, 7]]
      - label: "This work"
        style: points
        points:
          [[1.14, 0.5, 3.2], [2.14, 4.3, 4.7], [3.14, 3.4, 6.6], [4.14, 4.2, 5.7], [5.14, 5, 7.2], [6.14, 4.5, 6.9], [7.14, 10.3, 7.6], [8.14, 3.7, 5.5],
           [9.14, 4.8, 7]]
---

## Plain-language summary
Xiangliu circles Gonggong every 25 days. Our measurements put the moon on an orbit about 7% wider than the 2019 estimate. To travel that wider orbit in the same time, the pair would need about 20% more mass. The size of the increase remains uncertain.

## Introduction
[Kiss et al. (2019)](https://arxiv.org/abs/1903.05439) fitted six Hubble positions from 2009, 2010 and 2017. Averaging the two possible orbital directions, they estimated a system mass of (1.75 ± 0.07) × 10²¹ kg.

[Kiss et al. (2026)](https://scixplorer.org/abs/2026epsc.conf.1136K/abstract) report an updated orbit using additional Hubble observations. Their abstract gives neither a revised mass nor the dates of those observations. We cannot tell whether they used the same 2019 visits.

## Methods
We measured Xiangliu in 104 Hubble exposures across four nights in 2017 and three in 2019. We subtracted Gonggong’s light using images from other visits. At each visit, we inserted 40 artificial moons to estimate positional errors of 5–9 milliarcseconds (mas). We fitted a Keplerian orbit to our seven positions and the two published positions from 2009 and 2010.

## Results
Each pair of points shares one measurement. Both bars show its positional uncertainty and exclude orbit prediction uncertainty. At visit 7 the offsets are 9.7 mas for Kiss et al. and 10.3 mas for our fit.

The root mean square residuals are 2.9 mas east and 4.2 mas north. The largest normalized residual is 1.7, on 24 July 2019. On 12 August 2019, the measured position falls 63 mas from the 2019 prediction and 5 mas from our fit.

| Prograde orbit | Kiss et al. (2019) | This work |
|---|---:|---:|
| Period (days) | 25.2207 ± 0.0004 | 25.2212 ± 0.0004 |
| Semimajor axis (km) | 24,021 ± 202 | 25,665 ± 209 |
| Eccentricity | 0.291 ± 0.007 | 0.245 ± 0.005 |
| System mass (10²¹ kg) | 1.73 ± 0.04 | 2.11 ± 0.05 |
| χ² on all nine positions | 142 | 6.2 |

Our retrograde fit gives the same mass (χ² = 9.1). Omitting each of our seven visits in turn gives masses from 2.08 to 2.14 × 10²¹ kg.

## Discussion
The largest concern is the difference between filters. Keeping the two earliest positions in both fits, we obtain (2.15 ± 0.06) × 10²¹ kg with F350LP and (1.92 ± 0.09) × 10²¹ kg with F606W and F814W. We also measure Xiangliu to be 0.25–0.75 magnitudes fainter than reported in the same filters in 2017. Tests with artificial moons of similar brightness show that our fit misses up to 0.33 magnitudes of light. Correcting for that loss leaves differences of 0.19–0.42 magnitudes, each at most about 1.5 times the combined errors.

The formal errors omit possible systematic shifts. We allow an additional 0.10 × 10²¹ kg by judgment. The two studies share observations, so we cannot treat the two estimates as independent when assessing the significance of the difference. The proposed revision awaits independent confirmation.

We invite an independent audit of the Hubble astrometry, particularly the difference between the filter-specific mass estimates.

## Corrections
- 2027-01-01: Added the light lost in our fit to the brightness comparison. The notes had put this loss at 0.25 magnitudes at most, from artificial moons brighter than Xiangliu. At its real brightness the loss reaches 0.33 magnitudes. The largest difference is now rounded to 0.75, not 0.74. Positions, orbit and mass are unchanged.
- 2027-01-01: Added a picture with both orbits and brought the earlier one to the same scale.
- 2027-01-01: Extended it to all seven nights, in the order of the orbit and not of the dates. The colours now match the chart. The picture of 30 July 2019 without orbits was removed.
