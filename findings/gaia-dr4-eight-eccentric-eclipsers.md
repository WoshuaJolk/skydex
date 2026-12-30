---
id: gaia-dr4-eight-eccentric-eclipsers
name: "TYC 1013-1398-1"
batch_count: 8
short_description: "Eight star pairs on very stretched orbits, seen to fade when Gaia said they would line up"
claim: "Eight stars with Gaia DR4 orbits of 104 to 1,403 d and eccentricities of 0.81 to 0.94 fade by 0.02 to 0.33 mag at the conjunctions those orbits predict: candidate eclipsing binaries, led by TYC 1013-1398-1 (564.49 d, e = 0.81). For seven we found no earlier report of an eclipse; for BD-21 1389 (CD-22 2855), J. West-Roberts listed one on Skydex on 2026-12-13, and we add two from TESS."
claim_type: new discovery
status: candidate
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - Elliptical orbits
  - Astrometric binary stars
  - Spectroscopic binary stars
moving: false
discoverer: "Mitch Coolican (@fib125), with AI agents (Claude)"
discovered_date: "2026-12-20"
viewer: data-plot
images:
  survey: dss2
  fov_arcsec: 120
coords:
  ra_deg: 272.840486
  dec_deg: 10.200185
identifiers:
  - "TYC 1013-1398-1"
  - "BD+10 3422"
  - "Gaia DR3 4482829066750958080"
  - "TIC 25289679"
  - "BD-21 1389"
  - "CD-22 2855"
  - "Gaia DR3 2937839307862749312"
  - "BD+60 1178"
  - "Gaia DR3 1039392397849756032"
  - "Gaia DR3 4452565799466687104"
  - "Gaia DR3 6797198754272830336"
  - "TYC 5317-2907-1"
  - "Gaia DR3 3179064221893634944"
  - "Gaia DR3 6198951866261723648"
  - "TYC 7310-988-1"
  - "TYC 4236-1985-1"
  - "Gaia DR3 2238190166135520000"
summary_rows:
  - label: Lead star, period
    value: "564.49 ± 0.02 d"
    dim: mid-eclipse BJD_TDB 2458843.566 ± 0.066
  - label: Lead star, eccentricity
    value: "0.81 (0.804 to 0.822)"
    dim: 10 to 90 percent range; only just above 0.80
  - label: Lead star, eclipses seen
    value: "4 in ASAS-SN, 3 of them in ATLAS"
    dim: 2018, 2021, 2024 and 2026; about 2.8 d long
  - label: Whole sample
    value: "8 stars, 104 to 1,403 d, e 0.81 to 0.94"
    dim: "BD-21 1389: eclipse listed first by J. West-Roberts"
  - label: Next eclipses (UTC)
    value: "2027-01-19 08:27 ± 3 h, TYC 5317-2907-1"
    dim: lead star 2027-09-17 12:22 ± 2.5 h
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-eight-eccentric-eclipsers/lead_star_folded.csv", "x": "days", "y": ["fading"], "err": "error", "by": "survey"}
    mode: "scatter"
    x_label: "Days from mid-eclipse"
    y_label: "Fading (magnitudes)"
    invert_y: true
    highlight_x: [-1.39, 1.39]
    series:
      - label: "ASAS-SN g"
        style: points
        points:
          [[-19.61, 0.0034, 0.0118], [-19.33, 0.0033, 0.0038], [-18.49, 0.0036, 0.0027], [-17.19, -0.0156, 0.0094], [-16.34, 0.0135, 0.0024], [-14.34, 0.0149, 0.0025], [-13.36, 0.0061, 0.003], [-11.51, -0.0037, 0.0036],
           [-9.54, -0.0717, 0.0073], [-8.57, 0.0013, 0.0176], [-8.55, -0.0355, 0.0127], [-7.39, 0.0046, 0.0091], [-6.55, -0.0385, 0.0025], [-5.63, -0.0073, 0.0168], [-5.54, -0.0375, 0.0034], [-4.63, -0.0112, 0.0128],
           [-4.51, -0.0003, 0.0045], [-3.64, 0.0072, 0.0249], [-3.06, -0.0025, 0.005], [-2.64, -0.0205, 0.0048], [-1.64, -0.0088, 0.0107], [-0.58, 0.1331, 0.0054], [0.43, 0.0734, 0.0089], [0.53, 0.1013, 0.0025],
           [0.7, 0.0885, 0.0028], [1.7, 0.0134, 0.0041], [1.71, -0.0037, 0.0076], [2.41, 0.0203, 0.0102], [2.7, 0.0664, 0.0085], [2.79, 0.0039, 0.0118], [3.1, 0.0222, 0.0041], [3.72, 0.0415, 0.0237],
           [3.8, 0.0051, 0.0188], [4.78, 0.0134, 0.012], [5.35, 0.0233, 0.0077], [7.35, 0.0313, 0.0043], [7.78, 0.01, 0.0021], [8.7, -0.0036, 0.002], [9.34, -0.0233, 0.0027], [9.61, -0.0113, 0.002],
           [9.63, -0.01, 0.0067], [10.35, -0.0314, 0.0141], [10.55, -0.005, 0.002], [11.5, -0.0151, 0.0045], [11.7, -0.0012, 0.0028], [12.45, -0.0139, 0.0129], [12.75, -0.0351, 0.0189], [13.75, -0.0093, 0.0033],
           [14.45, 0.002, 0.0023], [14.8, 0.0556, 0.0404], [15.62, 0.0178, 0.0025], [16.57, -0.017, 0.0042], [16.66, 0.0414, 0.0028], [17.67, 0.0117, 0.0025], [18.31, -0.0004, 0.0093], [18.57, 0.0064, 0.0026],
           [19.6, 0.0008, 0.0024]]
      - label: "ASAS-SN V"
        style: points
        points:
          [[-19.14, -0.0054, 0.0103], [-19.12, 0.0018, 0.0029], [-18.04, 0.0089, 0.0029], [-17.11, 0.0058, 0.0023], [-17.09, -0.0017, 0.0048], [-13.14, -0.0013, 0.0046], [-12.08, -0.0077, 0.002], [-12.03, 0.0246, 0.0129],
           [-11.12, -0.0089, 0.002], [-9.21, 0.0207, 0.0142], [-8.18, 0.0116, 0.0018], [-7.04, 0.0011, 0.002], [-3.26, 0.0067, 0.0038], [-1.2, 0.0247, 0.0054], [0.85, 0.0804, 0.0058], [2.79, 0.0015, 0.0028],
           [4.85, -0.0054, 0.0032], [6.92, -0.0082, 0.0016], [7.96, -0.0067, 0.002], [11.88, -0.006, 0.0032], [12.83, -0.0035, 0.0026], [15.81, 0.0041, 0.0056], [17.81, 0.0068, 0.002], [19.84, 0.0041, 0.0029]]
      - label: "ATLAS cyan"
        style: points
        points:
          [[-19, -0.0242, 0.0124], [-5.1, -0.0072, 0.0124], [-4.11, -0.0082, 0.0124], [-1.21, 0.0383, 0.0135], [0.97, 0.0607, 0.0124], [7.97, -0.0219, 0.0174]]
      - label: "ATLAS orange"
        style: points
        points:
          [[-14.16, -0.0104, 0.0173], [-14.05, 0.004, 0.0104], [-13, 0.0021, 0.0104], [-11.15, -0.0043, 0.0104], [-10.03, -0.0366, 0.1165], [-9.03, 0.0071, 0.0124], [-7.16, 0.0067, 0.0154], [-6.01, 0.0017, 0.0104],
           [-5.02, 0, 0.0104], [-3.09, -0.0114, 0.0131], [-1.02, 0.0616, 0.0173], [0.8, 0.0445, 0.0104], [1.08, 0.0326, 0.0067], [1.98, 0.0044, 0.0104], [4.07, -0.0095, 0.007], [4.75, -0.0069, 0.0104],
           [5.86, -0.0219, 0.0104], [5.97, 0.0088, 0.0104], [6.96, 0.016, 0.0104], [8.86, -0.0058, 0.0156], [9.89, -0.0056, 0.0113], [10.93, -0.0067, 0.0104], [13.92, 0.0019, 0.0104], [14.93, 0.0069, 0.0104]]
reproduce:
  command: "python3 findings/code/gaia-dr4-eight-eccentric-eclipsers/verify.py"
  files:
    - path: findings/code/gaia-dr4-eight-eccentric-eclipsers/lead_star_folded.csv
      label: The numbers in the chart
    - path: findings/code/gaia-dr4-eight-eccentric-eclipsers/verify.py
      label: Recomputes depths, chance rates, periods, velocity-only eccentricities and next eclipses (needs numpy)
    - path: findings/code/gaia-dr4-eight-eccentric-eclipsers/verify_output.txt
      label: What the script prints
    - path: findings/code/gaia-dr4-eight-eccentric-eclipsers/catalog.csv
      label: The eight stars, with orbits, eccentricities, next eclipses and earlier listings
    - path: findings/code/gaia-dr4-eight-eccentric-eclipsers/asassn_visits.csv
      label: Every ASAS-SN visit of the six stars, as fading from a local baseline
    - path: findings/code/gaia-dr4-eight-eccentric-eclipsers/atlas_visits.csv
      label: ATLAS measurements of three stars in and out of eclipse
    - path: findings/code/gaia-dr4-eight-eccentric-eclipsers/tess_eclipses.csv
      label: TESS light curves around the eclipses of two stars
    - path: findings/code/gaia-dr4-eight-eccentric-eclipsers/superwasp_neowise.csv
      label: SuperWASP and NEOWISE measurements around the eclipses of the same two stars
    - path: findings/code/gaia-dr4-eight-eccentric-eclipsers/gaia_velocities.csv
      label: Gaia DR4 per-transit velocities of all eight, as published
    - path: findings/code/gaia-dr4-eight-eccentric-eclipsers/bd21_two_star_velocities.csv
      label: Velocities of both stars of BD-21 1389 from the disentangled Gaia spectra
    - path: findings/code/gaia-dr4-eight-eccentric-eclipsers/controls.csv
      label: Control tests and their counts
  data_inputs: "ASAS-SN Sky Patrol V3 light curves; ATLAS reduced images (public archive); TESS full-frame images (MAST TESScut); SuperWASP DR1; NEOWISE single exposures; Gaia DR4 nss_two_body_orbit, epoch astrometry, per-transit velocities and spectra (ESA archive)"
credit:
  observed_by: "ESA Gaia, ASAS-SN, ATLAS, NASA TESS, SuperWASP, NEOWISE"
  measured_by: "Mitch Coolican, with AI agents (Claude)"
  found_by: "Mitch Coolican (@fib125), with AI agents (Claude); first eclipse of BD-21 1389 (CD-22 2855) reported by Jacob West-Roberts (@jwestrob)"
data:
  survey: "Gaia DR4, ASAS-SN, ATLAS, TESS"
  release: "Gaia DR4 (2026-12-02); ASAS-SN Sky Patrol V3; ATLAS images 2017 to 2026; TESS sectors to 110"
  usage_rules: "Public archive data, credit required: ESA Gaia/DPAC (Gaia data are CC BY-NC 3.0 IGO), ASAS-SN (Shappee et al. 2014; Kochanek et al. 2017), ATLAS (Tonry et al. 2018), NASA/MIT TESS and MAST, SuperWASP (Butters et al. 2010), NEOWISE (Mainzer et al. 2014)."
known_check:
  date: "2026-12-30"
  sources:
    - "Skydex: every entry, follow-up and attached text or table, by name, catalogue number and position (repository at 2026-12-30 21:34 UTC)"
    - "Gaia DR3 and DR4 variability, classifier, eclipsing-binary and two-body-orbit tables"
    - "AAVSO VSX (live); SIMBAD; about 25 variable-star and eclipsing-binary catalogues, by position, period and epoch; VizieR tables filed under eclipsing or spectroscopic binaries, variable stars or exoplanets"
    - "Villanova live TESS eclipsing-binary catalogue, ExoFOP, SPOC TCEs, Planet Hunters TESS Talk, ALeRCE, TNS"
    - "Zenodo: names, and the files of about 250 recent deposits on Gaia DR4 and eclipses; arXiv; GitHub code search"
    - "OpenAlex on 2026-12-30 (partly for Gaia DR3 6797198754272830336 and 6198951866261723648) or, for BD-21 1389 and TYC 4236-1985-1, on 2026-12-09"
  result: "No earlier report of an eclipse was found for seven of the stars. BD-21 1389 (CD-22 2855): J. West-Roberts lists one eclipse at the Gaia conjunction under 'Left out' in gaia-dr4-six-eccentric-heartbeat-binaries (2026-12-13); IJspeert et al. 2024 list it as an eclipsing binary at 0.92 to 2.47 d, with the 2020 eclipse as epoch; Vrancken et al. 2026 give 24.084 d, flagged incomplete; VSX 4449096 gives another type. All eight orbits are Gaia DR4's own. SIMBAD and Gaia DR3 list BD+60 1178 and TYC 5317-2907-1 as spectroscopic binaries (DR3: 1,565.3 and 332.7 d), and Jing et al. 2025 give Gaia DR3 4452565799466687104 as a binary candidate from its LAMOST spectrum. Five of the stars are in B. Jordan's Skydex audit of dark companions (2026-12-22), TYC 1013-1398-1 also in Zenodo 25082077 and BD+60 1178 in Zenodo 25677049, none with an eclipse. NOT CHECKED: ADS full text for the six ASAS-SN stars (the other two were searched on 2026-12-09, no papers); VizieR tables outside those keywords for the same six (the mirrors were down or timed out); part of OpenAlex."
reported_to: "not yet"
---

## Plain-language summary

Most wide pairs of stars never line up with Earth, but Gaia's newest orbits say which ones should, and when. Old sky-survey records of those dates show eight pairs on very stretched orbits, lasting three and a half months to almost four years, whose light does fade.

## Introduction

Eclipses give stars' sizes and masses directly, and orbits with an eccentricity (e) above 0.80 test how tides act on stars that meet only briefly. By our count about 33 such pairs (31 to 38) are known to eclipse, these eight included.

## Methods

Gaia DR4 orbits gave the dates, ASAS-SN (six stars) and TESS (two) the brightness, and ATLAS images a check of three. Tried on unrelated ASAS-SN light curves about 200,000 times each, the six orbits never did as well (at most 0.01 false hits per star expected in our 1,470 tests), and a second AI agent, judging disguised cases blind, accepted 0 of 7 wrong orbits and 0 of 10 light curves without an eclipse. We raised the search's pass mark once, after a control run gave too many false hits and some real hits had been seen.

## Results

All eight fade at the predicted conjunctions; the chart and the image show the lead star, TYC 1013-1398-1, the brightest star in its field. For the six ASAS-SN stars Gaia's velocities follow the orbit that its positions alone give. The ranges of e (10 to 90 percent) use Gaia's data and the eclipse times, or for TYC 4236-1985-1 the shapes of its two eclipses in TESS.

| Star | Period (d) | e | Fading (mag) | Eclipses seen |
|---|---|---|---|---|
| TYC 1013-1398-1 | 564.49 | 0.81 (0.804–0.822) | 0.02–0.13 | 4, ASAS-SN; 3 also ATLAS |
| BD-21 1389 | 112.3458 | 0.87 (0.862–0.879) | 0.18 | 3, TESS; 2 NEOWISE |
| BD+60 1178 | 1,403.3 | 0.94 (0.933–0.952) | 0.10 | 2, ASAS-SN |
| Gaia DR3 4452565799466687104 | 494.79 | 0.87 (0.853–0.890) | 0.18–0.30 | 2, ASAS-SN and ATLAS |
| Gaia DR3 6797198754272830336 | 910.1 | 0.86 (0.853–0.872) | 0.04–0.12 | 2, ASAS-SN and ATLAS |
| TYC 5317-2907-1 | 276.78 | 0.87 (0.848–0.891) | 0.22–0.33 | 2, ASAS-SN |
| Gaia DR3 6198951866261723648 | 345.3 | 0.84 (0.836–0.844) | 0.04–0.08 | 7, ASAS-SN |
| TYC 4236-1985-1 | 103.8486 | 0.82 (0.807–0.827) | 0.15 | 4, TESS; 1 SuperWASP |

## Discussion

The lead star's e is barely above 0.80, and for it, Gaia DR3 4452565799466687104 and TYC 5317-2907-1, velocities and eclipse times alone do not exclude 0.80: Gaia's positions, from the same spacecraft, decide. BD+60 1178 and TYC 5317-2907-1 rest on two single visits in one survey, ATLAS mostly saw the same eclipses as ASAS-SN, and the lead star also read faint, unexplained, 2.7 days after mid-eclipse in 2024. Left out: Gaia DR3 403176585894568960, which eclipses at e of 0.72 to 0.78, and fourteen other hits whose e or eclipses are not settled. The decisive test is dense photometry of the next eclipses with another telescope: TYC 5317-2907-1 on 19 January 2027 (08:27 UTC, ± 3 h), Gaia DR3 4452565799466687104 on 12 March, the lead star on 17 September.
