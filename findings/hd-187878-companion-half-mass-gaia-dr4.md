---
id: hd-187878-companion-half-mass-gaia-dr4
name: "A Lighter Companion for the Giant Star HD 187878"
short_description: "Gaia positions give the unseen star about 0.29 solar masses, not 0.51"
claim: "Gaia DR4 positions of the giant HD 187878 give an orbit tilted by 161.6 +/- 1.8 deg, and 163.8 when fitted together with the published speeds, in place of the published 9.8 (+0.4/-0.6) deg. The star turns in the opposite sense on the sky. For a giant of 2.79 solar masses the unseen companion has 0.29 solar masses, in place of the published 0.51."
claim_type: audit
kind: literature-correction
uat:
  - "Astrometric binary stars"
  - "Spectroscopic binary stars"
  - "Red giant stars"
  - "Stellar masses"
moving: false
coords:
  ra_deg: 297.6065
  dec_deg: 43.661307
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-30"
viewer: data-plot
identifiers:
  - "HD 187878"
  - "Gaia DR4 2078837533609923840"
  - "Karjalainen et al. 2022 (arXiv:2209.11096)"
summary_rows:
  - label: "Orbit's tilt"
    value: "161.6 +/- 1.8 deg"
    dim: "Gaia positions alone; 163.8 with the published speeds; Gaia DR4 lists 162.0 +/- 1.8 (above 90 means clockwise on the sky)"
  - label: "Tilt published before"
    value: "9.8 (+0.4/-0.6) deg"
    dim: "Karjalainen et al. 2022"
  - label: "Companion's mass"
    value: "0.29 solar masses"
    dim: "positions and speeds together, giant of 2.79; 0.28 to 0.30 for 2.6 to 2.9"
  - label: "Mass published before"
    value: "0.51 (+0.04/-0.02) solar masses"
    dim: "Karjalainen et al. 2022"
  - label: "Orbital period"
    value: "1456.7 d"
    dim: "our fit; 1452.3 +/- 0.3 from speeds"
viewer_data:
  plot:
    mode: scatter
    x_label: "Mass of the giant (solar masses)"
    y_label: "Mass of the companion (solar masses)"
    series:
      - label: "Gaia DR4 tilt"
        color: "#2563eb"
        style: line
        points: [[2, 0.208], [2.1, 0.215], [2.2, 0.222], [2.3, 0.228], [2.4, 0.234], [2.5, 0.241], [2.6, 0.247], [2.7, 0.253], [2.8, 0.259], [2.9, 0.265], [3, 0.271], [3.1, 0.277], [3.2, 0.282], [3.3, 0.288], [3.4, 0.294], [3.5, 0.299], [3.6, 0.305]]
      - label: "tilt of 9.8 deg"
        color: "#9ca3af"
        style: line
        points: [[2, 0.41], [2.1, 0.422], [2.2, 0.435], [2.3, 0.447], [2.4, 0.459], [2.5, 0.471], [2.6, 0.483], [2.7, 0.494], [2.8, 0.506], [2.9, 0.517], [3, 0.528], [3.1, 0.539], [3.2, 0.55], [3.3, 0.561], [3.4, 0.572], [3.5, 0.582], [3.6, 0.593]]
      - label: "published 2022"
        color: "#a855f7"
        points: [[2.789, 0.51]]
reproduce:
  command: "python3 findings/code/hd-187878-companion-half-mass-gaia-dr4/check_hd187878.py"
  files:
    - path: findings/code/hd-187878-companion-half-mass-gaia-dr4/check_hd187878.py
      label: "Orbit, fixed-tilt fits and companion's mass (Python with numpy, under a minute)"
    - path: findings/code/hd-187878-companion-half-mass-gaia-dr4/gaia_visits.csv
      label: "Gaia DR4 position for each of 93 visits"
    - path: findings/code/hd-187878-companion-half-mass-gaia-dr4/joint_fit.py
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
  result: "No earlier report found that revises this companion's mass. Gaia DR4 itself tabulates an orbit with the same tilt, and its table of masses gives the companion 0.23 solar masses beside a giant of 2.31. Gaia DR3 listed only an orbit from speeds."
reported_to: "not yet"
---

## Plain-language summary
HD 187878 is a giant star with a companion too faint to see. A 2022 paper found that we look at the orbit almost face-on and gave the companion half the mass of the Sun. Gaia has now followed the giant around its orbit. The orbit is tilted more than the paper found and is run in the opposite direction. The companion has about 0.3 times the Sun's mass. A red dwarf is the simplest reading, but its light is not seen.

## Introduction
Karjalainen et al. (2022, A&A 668, arXiv:2209.11096) followed the speed of this giant for 12 years. The speeds give the companion at least 0.075 solar masses, and the true mass depends on the tilt of the orbit. They took the tilt from the difference between the star's short-term and long-term motions in Gaia EDR3 and Hipparcos. They found 9.8 degrees and used the Hipparcos motion to choose the direction of travel. Gaia's individual positions had not been released.

## Methods
We fitted a position, a motion, a parallax and an orbit to 93 Gaia DR4 visits spread over 1,864 days, longer than one orbit. We did not use Gaia's own solution. We repeated the fit with the tilt held at 9.8 degrees and at 170.2 degrees, its mirror image. The error comes from 100 copies of the data with fresh noise.

The mass follows in two ways. One uses the published speeds with our tilt. The other uses the size of the orbit on the sky and the parallax, and needs no speeds.

We then fitted the positions together with the published speed orbit, letting its period, shape, timing and size move only within their errors.

## Results
Our orbit has a period of 1456.7 days, an eccentricity of 0.33, a size of 1.709 +/- 0.012 mas and a tilt of 161.6 +/- 1.8 degrees. Chi-square is 62 for 81 degrees of freedom. With the tilt held at 9.8 degrees it rises by 38,000, and at 170.2 degrees by 16.

With the published speeds included, the tilt is 163.8 degrees with a formal error of 0.1. Chi-square rises by 4.5 for five added values, so the speeds and the positions agree. A tilt of 170.2 degrees now raises it by 14,700 and 9.8 degrees by 136,000. The companion has 0.29 solar masses.

The reason is the size of the orbit. The published speeds call for 2.8 mas at 9.8 or 170.2 degrees and for 1.50 mas at our tilt. Gaia measures 1.71. The speeds and the size agree at a tilt of about 164 degrees, which is 1.3 errors from our fit.

For a giant of 2.79 solar masses, the value used in 2022 (the same paper also gives 2.6 from spectra), the companion has 0.26 (0.24 to 0.29) solar masses from the Gaia-only tilt and 0.30 from the size. Using the parallax as listed or with Gaia's suggested correction changes the second value by 0.003.

## Discussion
A companion that gave part of the light would make the measured orbit smaller, so the size sets a lower limit in that case. A dwarf of 0.3 solar masses beside a giant gives no light that matters here. We have not repeated the 2022 calculation. Its method compares two average motions, and this orbit lasts about as long as the time over which Gaia EDR3 averaged. We do not know whether that is the reason for the difference.

Gaia DR4's own table of masses gives the companion 0.23 (0.18 to 0.28) solar masses beside a lighter giant of 2.31.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
