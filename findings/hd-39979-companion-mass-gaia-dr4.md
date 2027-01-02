---
id: hd-39979-companion-mass-gaia-dr4
name: "The Unseen Companion of the Pulsating Star HD 39979 Has About 0.4 Solar Masses"
short_description: "Gaia positions show the 400-day orbit found from its pulsations, and give its tilt and the companion's mass"
claim: "The Gaia DR4 positions of HD 39979 (TIC 364323133) show the 399.6 d orbit found from TESS pulse timing (arXiv:2410.19729), which has no orbit in the Gaia DR4 tables. The tilt is 126.6 deg (121.9 to 132.1 at 3 sigma), so the companion has 0.36 to 0.39 solar masses for a star of 1.58 to 1.79 with the published pulse delay of 98 s, and 0.38 to 0.41 from the positions alone if it gives no light. The eccentricity from the positions is 0.54 (0.46 to 0.62 at 3 sigma), higher than the published 0.42 +/- 0.02. A follow-up by Avi Agola times the pulses to 2025 and reports 0.53 (0.47 to 0.61)."
claim_type: audit
kind: measurement
uat:
  - "Astrometric binary stars"
  - "Delta Scuti variable stars"
  - "Timing variation methods"
  - "Stellar masses"
moving: false
coords:
  ra_deg: 87.879276
  dec_deg: -63.531234
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-31"
identifiers:
  - "HD 39979"
  - "HIP 27674"
  - "TIC 364323133"
  - "WDS J05515-6332A"
  - "Gaia DR4 4756594371000244992"
  - "Dholakia et al. 2025 (arXiv:2410.19729)"
summary_rows:
  - label: "Tilt of the orbit"
    value: "126.6 deg (121.9 to 132.1)"
    dim: "3-sigma range; 88 Gaia visits"
  - label: "Companion mass"
    value: "0.38 or 0.41 solar masses"
    dim: "for a star of 1.58 or 1.79, from the positions alone, if the companion gives no light"
  - label: "Period"
    value: "398.6 d (396.6 to 400.6)"
    dim: "from the positions alone; pulse timing 399.6 +/- 0.8 d"
  - label: "Eccentricity"
    value: "0.54 (0.46 to 0.62)"
    dim: "from the positions alone; pulse timing 0.42 +/- 0.02"
reproduce:
  command: "python3 findings/code/hd-39979-companion-mass-gaia-dr4/check_hd39979.py"
  files:
    - path: findings/code/hd-39979-companion-mass-gaia-dr4/check_hd39979.py
      label: "Orbit fit, tilt, companion mass and tests (Python with numpy and scipy, a few seconds)"
    - path: findings/code/hd-39979-companion-mass-gaia-dr4/gaia_visits.csv
      label: "Gaia DR4 position for each of 88 visits"
    - path: findings/code/hd-39979-companion-mass-gaia-dr4/tilt_scan.csv
      label: "The numbers in the chart"
  data_inputs: "Gaia DR4 epoch astrometry (ESA archive); period, eccentricity and pulse delay from Table 2 of arXiv:2410.19729, entered in the script as constants."
credit:
  observed_by: "ESA Gaia; NASA TESS (pulse timing, by Dholakia et al.)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC."
known_check:
  date: "2026-12-31"
  sources:
    - "SIMBAD paper list for the star since 2014 (mirror simbad.idia.ac.za), 2026-12-31"
    - "Text and tables of arXiv:2410.19729, 2026-12-31"
    - "arXiv, Zenodo and the Skydex index by star name, 2026-12-31"
    - "Gaia DR4 orbit and mass tables, 2026-12-31"
  result: "The orbit was found from pulse timing in arXiv:2410.19729, which gives no tilt. The Gaia DR4 orbit and mass tables have no row for the star. No text found that gives the tilt of this orbit or a companion mass free of it."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-39979-companion-mass-gaia-dr4/tilt_scan.csv", "x": "tilt_deg", "line": ["chi_square_rise"]}
    mode: "scatter"
    x_label: "Tilt of the orbit (degrees)"
    y_label: "Rise in chi-square above the best fit"
    series:
      - label: "Rise in chi-square"
        style: line
        points:
          [[118.364, 29.85], [119.114, 24.16], [119.864, 19.16], [120.614, 14.83], [121.364, 11.12], [122.114, 8], [122.864, 5.44], [123.614, 3.41],
           [124.364, 1.88], [125.114, 0.82], [125.864, 0.2], [126.614, 0], [127.364, 0.19], [128.114, 0.76], [128.864, 1.67], [129.614, 2.91],
           [130.364, 4.45], [131.114, 6.28], [131.864, 8.38], [132.614, 10.73], [133.364, 13.3], [134.114, 16.09], [134.864, 19.07]]
---

## Plain-language summary
HD 39979 is a bright pulsating star. In 2025 a study of its pulsations showed that it circles something unseen every 400 days, but not how the orbit is tilted, so only a lowest mass for the companion was known. The positions measured by Gaia show the same orbit on the sky. They give the tilt, and with it a companion of about 0.4 solar masses. It gives no light that we can measure. It could be a small red star or a light white dwarf.

## Introduction
Dholakia and co-workers (2025, arXiv:2410.19729) timed the pulsations of delta Scuti stars with TESS. As a star moves around its orbit, its pulsations arrive early and late. For HD 39979 they found a period of 399.6 +/- 0.8 d, an eccentricity of 0.42 +/- 0.02 and a delay of 98 +/- 1 s. The delay gives the size of the orbit multiplied by the sine of its tilt. Gaia DR4 publishes the position of the star at each visit, but lists no orbit for it.

## Methods
We averaged the positions within each of 88 visits over 1883 d. We fitted a position, a straight motion, a parallax and one orbit, using nothing from the pulse timing. An extra error of 0.042 mas per visit brings chi-square to the number of degrees of freedom. We then stepped the tilt with everything else free. The ranges quoted are where chi-square rises by less than 9.

The companion mass follows from the tilt, the published period and delay, and the mass of the star. We used two values for that mass, 1.58 (Sikora et al. 2019) and 1.79 solar masses (TESS Input Catalog).

## Results
Without an orbit chi-square is 8148. With one it is 75.9 for 76 degrees of freedom. The period, 398.6 d, agrees with the pulse timing. The tilt is 126.6 deg, where values above 90 mean clockwise motion on the sky.

The companion has 0.36 solar masses (0.34 to 0.39) for a star of 1.58, and 0.39 (0.36 to 0.42) for one of 1.79. An edge-on orbit would have given 0.28 and 0.30.

These masses take the published delay and its error of 1 s, which is too small: our own timing with Gaia's orbit shape gives 96 to 100 s with an error of 6 to 7 s. The positions alone need no delay. If the companion gives no light, the orbit of 1.93 mas, the parallax of 7.49 mas and the period of 398.6 d give 0.38 solar masses (0.36 to 0.40 at 3 sigma) for a star of 1.58 and 0.41 (0.39 to 0.43) for one of 1.79.

The size of the orbit offers a test, because the fit did not use the delay. The light centre moves by 1.93 mas. The delay, our tilt and the parallax of 7.49 mas predict 1.83 mas for the star itself. The two differ by 5 percent. A bright companion would make the light centre move less than the star, and we see no sign of that.

The eccentricities disagree. Holding the published period and eccentricity raises chi-square by 39. With an eccentricity of 0.48, three published errors above the published value, it rises by 5.9. The tilt is 126.4 deg with the published values, so the disagreement hardly changes the mass.

## Discussion
The mass depends on that of the star. For 2.19 solar masses the companion would have 0.44.

A second star lies 1.2 arcsec away, at Gaia magnitude 10.5 against 7.9 for HD 39979. It can disturb the positions, and more than usual of the Gaia measurements of HD 39979 show two peaks. The star fails two of the quality cuts Gaia used for its orbit table, which may be why it has no orbit there. Adding terms that follow the scan direction, or a steady change of the motion, left the tilt between 126.1 and 126.7 deg and the eccentricity between 0.53 and 0.55. Those terms cannot remove every effect of a neighbour. Avi Agola's [follow-up](https://skydex.org/hd-39979-companion-mass-gaia-dr4#followup-pulse-timing-to-2025-settles-the-eccentricity) times the pulses with TESS data to 2025 and fits them jointly with the positions. It reports an eccentricity of 0.550 +/- 0.016, a delay of 106 +/- 3 s and 0.39 or 0.42 solar masses, and says the companion gives at most 1.7 percent of the light. Our own simpler timing is too weak to test the eccentricity (0.41 +/- 0.13).

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude and Muse) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: The published delay error is too small, so the companion's mass is now given from the positions alone, 0.38 or 0.41 solar masses (was: 0.36 or 0.39). Added the joint fit of [Avi Agola's follow-up](https://skydex.org/hd-39979-companion-mass-gaia-dr4#followup-pulse-timing-to-2025-settles-the-eccentricity), 0.39 or 0.42. Changed: claim, one summary row, results and discussion.
