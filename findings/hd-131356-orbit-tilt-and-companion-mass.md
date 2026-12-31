---
id: hd-131356-orbit-tilt-and-companion-mass
name: "EN TrA's Companion Weighs About 2.5 Suns, Nearly Twice Its Known Minimum"
short_description: "Gaia DR4 tilts the orbit of this dying star at 135 deg; its published speeds then give the companion's mass"
claim: "The post-AGB star HD 131356 (EN TrA) has a companion with a published minimum mass of 1.33 suns. With the published speed orbit held within its errors, the Gaia DR4 positions on 110 visits give a tilt of 135 deg (132 to 139 at 3 sigma). The companion then has 2.5 suns (2.2 to 2.9) for a post-AGB star of 0.6 suns, and 2.4 to 2.7 suns for 0.5 to 0.8. Gaia DR4's mass table takes 5.4 suns for the star, which does not apply to a star that has lost its envelope."
claim_type: audit
kind: measurement
uat:
  - "Post-asymptotic giant branch stars"
  - "Astrometric binary stars"
  - "Spectroscopic binary stars"
  - "Stellar masses"
moving: false
coords:
  ra_deg: 224.252797
  dec_deg: -68.83969
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-31"
identifiers:
  - "HD 131356"
  - "EN TrA"
  - "TIC 259921603"
  - "Gaia DR4 5800150374599578496"
  - "Oomen et al. 2018 (arXiv:1810.01842)"
summary_rows:
  - label: "Tilt of the orbit"
    value: "135 deg (132 to 139 at 3 sigma)"
    dim: "128 to 145 with all position errors doubled"
  - label: "Companion's mass"
    value: "2.5 suns (2.2 to 2.9)"
    dim: "for a star of 0.6 suns; published minimum 1.33"
  - label: "Orbital period"
    value: "1488 d"
    dim: "Gaia's positions alone give 1491 +/- 15"
  - label: "Fit quality"
    value: "chi-square 67 for 110 visits"
    dim: "6683 without an orbit"
reproduce:
  command: "python3 findings/code/hd-131356-orbit-tilt-and-companion-mass/check_hd131356.py"
  files:
    - path: findings/code/hd-131356-orbit-tilt-and-companion-mass/tilt_scan.csv
      label: "The numbers in the chart"
    - path: findings/code/hd-131356-orbit-tilt-and-companion-mass/check_hd131356.py
      label: "Tilt scan, tests and masses (Python with numpy and scipy, 15 seconds)"
    - path: findings/code/hd-131356-orbit-tilt-and-companion-mass/orbit_tools.py
      label: "Orbit fits and brightness table used by the script (numpy and scipy)"
    - path: findings/code/hd-131356-orbit-tilt-and-companion-mass/gaia_visits.csv
      label: "Gaia DR4 position for each of 110 visits"
    - path: findings/code/hd-131356-orbit-tilt-and-companion-mass/make_inputs.py
      label: "How the visit and spectrum tables were made from the ESA downloads"
  data_inputs: "Gaia DR4 epoch astrometry, orbit and mass tables (ESA archive); radial-velocity orbit from arXiv:1810.01842, entered in the script as constants."
credit:
  observed_by: "ESA Gaia; the HERMES and CORALIE velocities behind arXiv:1810.01842"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC."
known_check:
  date: "2026-12-31"
  sources:
    - "SIMBAD paper list for HD 131356 (mirror simbad.idia.ac.za), 77 papers, 2026-12-31"
    - "Text of arXiv:1810.01842, 2026-12-31"
    - "Gaia DR4 orbit, speed-orbit and mass tables, 2026-12-31"
    - "Skydex repository and Zenodo by HD number, name and Gaia number, and web search, 2026-12-31"
  result: "The speed orbit is published, with a minimum companion mass of 1.33 suns. The tilt is public: Gaia DR4 lists 136.2 +/- 1.5 deg from the positions and 132.0 +/- 1.2 from positions and speeds together. Its mass table gives the companion 4.5 to 7.5 suns for a star of 5.4. No text found that gives a companion mass for a post-AGB star of realistic mass."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-131356-orbit-tilt-and-companion-mass/tilt_scan.csv", "x": "tilt_deg", "line": ["all_visits", "errors_doubled"]}
    mode: "scatter"
    x_label: "Tilt of the orbit (degrees)"
    y_label: "Rise in chi-square"
    series:
      - label: "All visits"
        style: line
        points:
          [[110, 714.6], [111, 639.3], [112, 569.6], [113, 505.3], [114, 446.2], [115, 392.1], [116, 342.7], [117, 297.8],
           [118, 257.1], [119, 220.3], [120, 187.4], [121, 157.9], [122, 131.8], [123, 108.6], [124, 88.3], [125, 70.7],
           [126, 55.4], [127, 42.4], [128, 31.5], [129, 22.5], [130, 15.2], [131, 9.5], [132, 5.2], [133, 2.3],
           [134, 0.6], [135, 0], [136, 0.4], [137, 1.6], [138, 3.7], [139, 6.4], [141, 13.7], [143, 23],
           [145, 33.7], [148, 51.5], [156, 101.9], [160, 125.2]]
      - label: "Errors doubled"
        style: line
        points:
          [[110, 186.6], [111, 167.5], [112, 149.7], [113, 133.3], [114, 118.1], [115, 104.1], [116, 91.2], [117, 79.5],
           [118, 68.9], [119, 59.2], [120, 50.5], [121, 42.7], [122, 35.8], [123, 29.6], [124, 24.1], [125, 19.4],
           [126, 15.3], [127, 11.8], [128, 8.8], [129, 6.3], [130, 4.3], [131, 2.7], [132, 1.5], [133, 0.7],
           [134, 0.2], [135, 0], [136, 0.1], [137, 0.4], [138, 0.9], [139, 1.6], [141, 3.5], [143, 6],
           [145, 8.8], [148, 13.6], [156, 27.1], [160, 33.3]]
---

## Plain-language summary
EN TrA is a star near the end of its life. It has thrown off most of its mass and will soon be a white dwarf. A companion circles it every four years. The star's speed gives only a lower limit for the companion's mass, because it does not show how the orbit is tilted. Gaia DR4 shows the tilt. The companion weighs about two and a half suns, nearly twice the lower limit, and about four times as much as the dying star.

## Introduction
Oomen and co-workers (arXiv:1810.01842) measured the orbits of 33 post-AGB stars from their speeds. For HD 131356 they found a period of 1488.0 +/- 8.7 days, an eccentricity of 0.32 +/- 0.04 and a minimum companion mass of 1.33 suns for a star of 0.6 suns. Companions of such stars decide how matter was exchanged between the two, and few have a measured mass.

Gaia DR4 lists an orbit for the star, and a mass table that takes the star as an ordinary one of 5.4 suns. A post-AGB star is the bright core of a star that has lost its envelope and has about 0.5 to 0.8 suns, so the masses in that table do not apply here.

## Methods
We averaged the Gaia DR4 positions within each of 110 visits. We then tried tilts from 110 to 160 deg. At each tilt the period, eccentricity and direction of the orbit were free within the errors of the published speed orbit, and the date, the size and the star's position, motion and parallax were free.

## Results
Chi-square is lowest at a tilt of 135 deg, 67 for 110 visits, and rises by 9 at 132 and 139 deg. The orbit from the positions alone agrees with the speeds in period (1491 +/- 15 days), eccentricity (0.30 +/- 0.03) and date. Closest approach falls on JD 2458284 +/- 18, and the speeds, carried forward over six orbits, predict 2458326 +/- 61.

Odd and even visits give 137 and 134 deg, and the first and last 60 percent of the visits give 132 and 139. Doubling all errors widens the range to 128 to 145. Twelve made-up data sets with a tilt of 135 deg gave 134.7 on average, with a scatter of 1.1.

For a star of 0.6 suns the companion has 2.47 suns. The range of tilts allows 2.2 to 2.9, and the error of the speeds alone 2.25 to 2.7. A star of 0.5 suns gives 2.35 and one of 0.8 gives 2.7.

## Discussion
The positions also test the size. The speeds give the star an orbit of 2.98 +/- 0.13 au at this tilt. The positions give 3.04 au with the parallax as listed and 2.59 with the published correction to it. If the companion gave light, the measured orbit would be smaller than the star's. The two values therefore allow a share between nothing and about 10 percent. An ordinary star of 2.5 suns would give one or two percent next to this very bright star, so nothing here suggests a dark companion.

The star is a supergiant that pulsates and has gas and dust around it. Changes on its surface can shift its light, and Gaia's errors do not include that. The agreement of odd and even visits and of the two parts of the data suggests that the effect is small here. The tilt does not depend on the parallax. The companion's mass depends on the assumed mass of the star, for which we give the range above.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
