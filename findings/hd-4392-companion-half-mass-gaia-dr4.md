---
id: hd-4392-companion-half-mass-gaia-dr4
name: "A Lighter Companion for the Sun-like Star HD 4392"
short_description: "Gaia positions give the unseen star about 0.27 solar masses, not 0.55"
claim: "Gaia DR4 positions of the Sun-like star HD 4392 give an orbit tilted by 27.6 +/- 0.4 deg, and 28.2 +/- 0.1 when fitted together with the published speeds, in place of the 15.2 (+1.8/-1.4) deg published in 2023. For a star of 0.92 solar masses the unseen companion then has 0.27 solar masses, half of the published 0.55 +/- 0.08."
claim_type: audit
kind: literature-correction
uat:
  - "Astrometric binary stars"
  - "Spectroscopic binary stars"
  - "G dwarf stars"
  - "Stellar masses"
moving: false
coords:
  ra_deg: 11.424028
  dec_deg: -48.301451
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-30"
viewer: data-plot
identifiers:
  - "HD 4392"
  - "Gaia DR4 4975005999307397376"
  - "Barbato et al. 2023 (arXiv:2303.16717)"
summary_rows:
  - label: "Orbit's tilt"
    value: "27.6 +/- 0.4 deg"
    dim: "Gaia positions alone; 28.2 +/- 0.1 with the published speeds; Gaia DR4 lists 27.1 +/- 0.3"
  - label: "Tilt published before"
    value: "15.2 (+1.8/-1.4) deg"
    dim: "Barbato et al. 2023"
  - label: "Companion's mass"
    value: "0.27 solar masses"
    dim: "star of 0.92 solar masses; 0.26 to 0.29 for 0.83 to 1.03"
  - label: "Mass published before"
    value: "0.55 +/- 0.08 solar masses"
    dim: "Barbato et al. 2023"
  - label: "Orbital period"
    value: "548.6 d"
    dim: "our fit; 548.8 from speeds"
viewer_data:
  plot:
    mode: scatter
    x_label: "Mass of the star (solar masses)"
    y_label: "Mass of the companion (solar masses)"
    series:
      - label: "Gaia DR4 tilt"
        color: "#2563eb"
        style: line
        points: [[0.7, 0.231], [0.737, 0.239], [0.775, 0.246], [0.812, 0.253], [0.85, 0.26], [0.888, 0.267], [0.925, 0.274], [0.962, 0.28], [1, 0.287], [1.038, 0.293], [1.075, 0.3], [1.112, 0.306], [1.15, 0.312], [1.188, 0.319], [1.225, 0.325], [1.263, 0.331], [1.3, 0.337]]
      - label: "tilt of 15.2 deg"
        color: "#9ca3af"
        style: line
        points: [[0.7, 0.478], [0.737, 0.492], [0.775, 0.505], [0.812, 0.518], [0.85, 0.532], [0.888, 0.545], [0.925, 0.557], [0.962, 0.569], [1, 0.582], [1.038, 0.594], [1.075, 0.606], [1.112, 0.617], [1.15, 0.629], [1.188, 0.641], [1.225, 0.652], [1.263, 0.663], [1.3, 0.674]]
      - label: "published 2023"
        color: "#a855f7"
        points: [[0.92, 0.55]]
reproduce:
  command: "python3 findings/code/hd-4392-companion-half-mass-gaia-dr4/check_hd4392.py"
  files:
    - path: findings/code/hd-4392-companion-half-mass-gaia-dr4/check_hd4392.py
      label: "Orbit, fixed-tilt fits and companion's mass (Python with numpy, under a minute)"
    - path: findings/code/hd-4392-companion-half-mass-gaia-dr4/gaia_visits.csv
      label: "Gaia DR4 position for each of 115 visits"
    - path: findings/code/hd-4392-companion-half-mass-gaia-dr4/joint_fit.py
      label: "Gaia positions and published speeds fitted together (Python with numpy, under a minute)"
  data_inputs: "Gaia DR4 epoch astrometry (ESA archive). The published speeds, period and tilt are entered in the script as constants."
credit:
  observed_by: "ESA Gaia"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC."
known_check:
  date: "2026-12-31"
  sources:
    - "Zenodo by star name and Skydex findings by star name and Gaia number (commit 9c956ee79), 2026-12-31"
    - "arXiv (abstract search) and Zenodo by star name, 2026-12-30"
    - "Local copy of Skydex findings, text and data tables, by name and Gaia number, 2026-12-31 02:41 UTC; titles of later commits to 03:49 UTC"
    - "SIMBAD (mirror simbad.idia.ac.za), papers listed for each star since 2015, 2026-12-31"
  result: "No earlier report found that revises this companion's mass. The orbit itself is not new. Gaia DR3 (2022) already listed one from a targeted search, with a tilt of 27.9 deg, and Gaia DR4 lists it again, with a companion of 0.29 solar masses beside a star of 0.94 in its table of masses. The 2023 paper cites DR3 orbits for four other stars and does not mention the one for HD 4392."
reported_to: "not yet"
---

## Plain-language summary
HD 4392 is a star much like the Sun with a companion too faint to see. A 2023 paper gave the companion 0.55 times the mass of the Sun. Gaia has followed the star through more than three full orbits. The orbit is less face-on than the paper found, and the companion has only half of that mass. Gaia had already listed this orbit in 2022, but the 2023 paper did not use it.

## Introduction
Barbato et al. (2023, A&A 674, A114, arXiv:2303.16717) measured the speeds of many southern stars over decades. For HD 4392 the speeds give the companion at least 0.11 solar masses. To find the tilt they combined the speeds with the difference between the star's average motions in Hipparcos and Gaia, and obtained 15.2 degrees. The authors noted that this method is more efficient for long periods. Gaia DR3 had listed an orbit for this star, with a tilt that works out at 27.9 degrees.

## Methods
We fitted a position, a motion, a parallax and an orbit to 115 Gaia DR4 visits spread over 1,869 days. We did not use Gaia's own solution. An extra error of 0.031 mas was added to bring chi-square to the number of degrees of freedom. We repeated the fit with the tilt held at 15.2 degrees and at 164.8 degrees, its mirror image. We also fitted the positions together with the published speed orbit, letting its period, shape and size move only within their errors. The errors come from 100 copies of the data with fresh noise.

The mass follows in two ways. One uses the published speeds with our tilt. The other uses the size of the orbit on the sky and the parallax, and needs no speeds.

## Results
Our orbit has a period of 548.6 days, an eccentricity of 0.61, a size of 7.390 +/- 0.021 mas and a tilt of 27.6 +/- 0.4 degrees. With the tilt held at 15.2 degrees chi-square rises by 620, and at 164.8 degrees by 289,000.

The published speeds call for an orbit of 7.60 mas at our tilt and 13.4 mas at 15.2 degrees. Gaia measures 7.39.

For a star of 0.92 solar masses, the value used in 2023, the companion has 0.273 +/- 0.004 solar masses from the speeds and 0.264 from the size. The uncertainty of the star's own mass moves these values between 0.25 and 0.29.

With the published speeds included, the tilt is 28.2 +/- 0.1 degrees and the companion has 0.266 solar masses. Chi-square rises by 4.1 for four added values. A tilt of 15.2 degrees raises it by 73,000.

## Discussion
The two separate masses differ by 3 percent, and the combined fit settles between them. A dwarf of 0.27 solar masses gives well under 1 percent of the light. That could still shrink the measured orbit by a percent or two, which is too little to change the result. Gaia DR4's own table of masses gives the companion 0.29 (0.27 to 0.30) solar masses beside a star of 0.94. This result concerns one star and does not test the other tilts in the 2023 paper.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
