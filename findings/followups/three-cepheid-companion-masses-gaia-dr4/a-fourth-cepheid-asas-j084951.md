---
parent: three-cepheid-companion-masses-gaia-dr4
id: a-fourth-cepheid-asas-j084951
title: "The Cepheid we left out, ASAS J084951-4627.2, has a companion of about 2.9 suns"
kind: follow-up
author: Tim Swanson (@collectrix), with AI assistance disclosed below
date: 2026-12-31
summary: "The entry left this Cepheid out because its period and distance fit poorly. Both misfits go away: the period agrees, and the distance needs only Gaia's published parallax correction. Tilt 101 deg (94 to 107 at 3 sigma), companion 2.9 suns for a Cepheid of 4.9."
reproduce:
  command: "python3 findings/followups/three-cepheid-companion-masses-gaia-dr4/code/a-fourth-cepheid-asas-j084951/check_j084951.py"
  files:
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/a-fourth-cepheid-asas-j084951/tilt_scan.csv
      label: "The numbers in the chart"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/a-fourth-cepheid-asas-j084951/check_j084951.py
      label: "Tilt scan, tests, mass and parallax (Python with numpy and scipy, 15 seconds)"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/a-fourth-cepheid-asas-j084951/orbit_tools.py
      label: "Orbit fits and brightness table used by the script (numpy and scipy)"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/a-fourth-cepheid-asas-j084951/gaia_visits.csv
      label: "Gaia DR4 position for each of 89 visits"
    - path: findings/followups/three-cepheid-companion-masses-gaia-dr4/code/a-fourth-cepheid-asas-j084951/make_inputs.py
      label: "How the visit and spectrum tables were made from the ESA downloads"
evidence:
  - label: "Tilt of the orbit"
    value: "101 deg (94 to 107 at 3 sigma)"
  - label: "Companion's mass"
    value: "2.9 suns (2.6 to 3.4 for a Cepheid of 4.0 to 5.9)"
  - label: "Date of closest approach"
    value: "JD 2457864 from positions, 2457855 +/- 7 from speeds"
  - label: "Size of the Cepheid's orbit"
    value: "1.97 +/- 0.02 au from speeds, 2.00 au from positions with the corrected parallax (2.73 as listed)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/three-cepheid-companion-masses-gaia-dr4/code/a-fourth-cepheid-asas-j084951/tilt_scan.csv", "x": "tilt_deg", "line": ["all_visits", "errors_doubled"]}
    mode: "scatter"
    x_label: "Tilt of the orbit (degrees)"
    y_label: "Rise in chi-square"
    series:
      - label: "All visits"
        style: line
        points:
          [[84, 55.56], [85, 49.24], [86, 43.26], [87, 37.63], [88, 32.36], [89, 27.47], [90, 22.97], [91, 18.86],
           [92, 15.15], [93, 11.85], [94, 8.95], [95, 6.46], [96, 4.39], [97, 2.72], [98, 1.45], [99, 0.58],
           [100, 0.1], [101, 0], [102, 0.27], [103, 0.91], [104, 1.89], [105, 3.21], [106, 4.85], [107, 6.8],
           [108, 9.04], [109, 11.55], [110, 14.32], [111, 17.33], [112, 20.56], [113, 24.01], [114, 27.64], [115, 31.45],
           [116, 35.42], [117, 39.53], [118, 43.77], [119, 48.12]]
      - label: "Errors doubled"
        style: line
        points:
          [[84, 13.89], [85, 12.31], [86, 10.82], [87, 9.41], [88, 8.09], [89, 6.87], [90, 5.74], [91, 4.72],
           [92, 3.79], [93, 2.96], [94, 2.24], [95, 1.62], [96, 1.1], [97, 0.68], [98, 0.36], [99, 0.14],
           [100, 0.02], [101, 0], [102, 0.07], [103, 0.23], [104, 0.47], [105, 0.8], [106, 1.21], [107, 1.7],
           [108, 2.26], [109, 2.89], [110, 3.58], [111, 4.34], [112, 5.15], [113, 6.01], [114, 6.92], [115, 7.87],
           [116, 8.86], [117, 9.89], [118, 10.95], [119, 12.04]]
---

The entry says that ASAS J084951-4627.2 was left out because its positions fit the published period and distance poorly. Both reasons turn out to be weak, and the star can be added to the three.

**Period.** The published speed orbit (VELOCE, arXiv:2405.19840) has 1578.3 +/- 3.4 days. The 89 Gaia DR4 visits alone prefer 1474, with an error of 72 days. Holding the published orbit within its errors raises chi-square only from 41.8 to 44.8, against 955.7 without an orbit.

**Date.** The date of closest approach was left free. The positions give JD 2457864, and the speeds give 2457855 +/- 7. This agreement was not built into the fit.

**Tilt and mass.** The tilt is 101 deg, 94 to 107 at 3 sigma. With all position errors doubled the range is 88 to 116. Odd and even visits both give 101, and the first and last 60 percent of the visits give 97 and 99. Twelve made-up data sets with a tilt of 101 deg gave 100.6 on average, with a scatter of 1.5. The companion has 2.9 suns for a Cepheid of 4.9 suns, 2.6 for 4.0 and 3.2 for 5.9. The orbit is close to edge-on, so these are only about 2 percent above the minimum masses from the speeds.

**Distance.** At this tilt the speeds give the Cepheid an orbit of 1.97 +/- 0.02 au. The positions give 2.73 au with the parallax as listed (0.165 mas), which is impossible, because the light cannot move farther than the Cepheid itself when the companion is the fainter star. With the correction that Gaia DR4 publishes for this star the parallax is 0.226 mas and the size is 2.00 au. The orbit therefore supports the correction. It requires a parallax of at least about 0.23 mas, with an error of 6 percent from the measured size.

**Limits.** The Cepheid's mass of 4.9 suns comes from the VELOCE paper. Gaia DR4 lists the star as a first-overtone pulsator, for which a different relation between period and mass applies, so the range of 4.0 to 5.9 should be kept in mind. The companion's own light was not detected. Gaia DR4 lists 3.3 to 8.5 suns for the companion with a Cepheid of 5.9.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
