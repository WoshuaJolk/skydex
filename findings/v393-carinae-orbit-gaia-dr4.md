---
id: v393-carinae-orbit-gaia-dr4
name: "The Long, Stretched Orbit of the Pulsating Star V393 Carinae"
short_description: "Gaia positions and TESS pulse times agree on a 1289-day eccentric orbit and a partner of about 0.45 solar masses"
claim: "Gaia DR4 lists an orbit of 1288.7 +/- 2.1 d with eccentricity 0.535 +/- 0.011 for the pulsating star V393 Carinae, not the circular orbits of 1071.5 or 724.7 d fitted to its TESS pulse times in arXiv:2209.01220. The pulse times support it: with 20 later ones from 2023 to 2025 they give 1299 +/- 3 d and eccentricity 0.52 without any Gaia input. Positions and pulse times both give an unseen partner of 0.44 to 0.45 solar masses, in agreement with the Gaia DR4 mass table (0.45)."
claim_type: audit
kind: literature-correction
uat:
  - "Astrometric binary stars"
  - "Delta Scuti variable stars"
  - "Timing variation methods"
  - "Orbit determination"
moving: false
coords:
  ra_deg: 119.761028
  dec_deg: -61.583450
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-28"
viewer: data-plot
identifiers:
  - "V393 Car"
  - "HD 66260"
  - "TIC 364399376"
  - "Gaia DR4 5289885273142588928"
  - "Vaulato, Nascimbeni and Piotto 2022 (arXiv:2209.01220)"
  - "Research note, doi:10.5281/zenodo.25848238"
summary_rows:
  - label: "Orbital period"
    value: "1288.7 +/- 2.1 d"
    dim: "Gaia DR4 orbit; our own fit gives 1288.3 +/- 2.1"
  - label: "Periods published before"
    value: "1071.5 or 724.7 d"
    dim: "circular orbits, arXiv:2209.01220"
  - label: "Eccentricity"
    value: "0.535 +/- 0.011"
    dim: "Gaia DR4 orbit"
  - label: "Partner's mass"
    value: "0.44 to 0.45 solar masses"
    dim: "pulsating star of 1.97 solar masses; Gaia DR4 lists 0.45 (0.42 to 0.48)"
  - label: "Distance"
    value: "182.9 +/- 0.4 pc"
    dim: "Gaia DR4 parallax"
viewer_data:
  plot:
    made_from: {"file": "findings/code/v393-carinae-orbit-gaia-dr4/v393_car_chart.csv", "x": "year", "y": ["published_s", "new_s"], "line": ["gaia_orbit_s", "circle_1071_5_d_s"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Pulse delay (s), straight line removed"
    series:
      - label: "Published pulse times"
        style: points
        points:
          [[2018.582, 234.3], [2018.62, 234.7], [2018.811, 219], [2018.852, 207.4], [2019.034, 182.7], [2019.07, 173.5], [2019.105, 170.1], [2019.147, 165.7],
           [2019.25, 140.7], [2019.288, 132.2], [2019.329, 124.1], [2019.365, 112.7], [2020.524, 33.9], [2020.558, 45.1], [2020.593, 56.4], [2020.629, 69.6],
           [2020.823, 113.1], [2020.861, 121], [2021.054, 153.9], [2021.09, 157.4], [2021.126, 164.9], [2021.166, 170.9], [2021.198, 177.5], [2021.233, 182.3],
           [2021.269, 187.7], [2021.306, 192.6], [2021.342, 195.2], [2021.38, 197]]
      - label: "New pulse times, 2023 to 2025"
        style: points
        points:
          [[2023.065, 74.5], [2023.1, 63.5], [2023.136, 52.9], [2023.171, 39.1], [2023.197, 33.6], [2023.233, 20.4], [2023.271, 7.6], [2023.308, -2.9],
           [2023.587, -72.9], [2023.625, -71.7], [2025.061, 227.4], [2025.098, 229.7], [2025.125, 233.6], [2025.165, 235.8], [2025.212, 240.1], [2025.251, 241.7],
           [2025.582, 243.9], [2025.618, 239], [2025.653, 242.1], [2025.69, 242.7]]
      - label: "Gaia's orbit, scaled to the 2018 to 2021 times"
        style: line
        points:
          [[2018.549, 226.5], [2018.671, 220.9], [2018.792, 212.2], [2018.914, 200.1], [2019.035, 184.5], [2019.157, 165.2], [2019.278, 142], [2019.4, 114.4],
           [2019.522, 82.4], [2019.643, 45.8], [2019.765, 5.5], [2019.886, -35.1], [2020.008, -64.8], [2020.129, -67.4], [2020.251, -44.5], [2020.373, -11],
           [2020.494, 24.2], [2020.616, 57.9], [2020.737, 88.8], [2020.859, 116.6], [2020.981, 141.2], [2021.102, 162.7], [2021.224, 181.1], [2021.345, 196.4],
           [2021.467, 208.8], [2021.588, 218.2], [2021.71, 224.7], [2021.832, 228.3], [2021.953, 228.9], [2022.075, 226.5], [2022.196, 221.1], [2022.318, 212.4],
           [2022.439, 200.4], [2022.561, 184.9], [2022.683, 165.7], [2022.804, 142.5], [2022.926, 115], [2023.047, 83.1], [2023.169, 46.6], [2023.291, 6.3],
           [2023.412, -34.3], [2023.534, -64.4], [2023.655, -67.6], [2023.777, -45.1], [2023.898, -11.7], [2024.02, 23.5], [2024.142, 57.2], [2024.263, 88.2],
           [2024.385, 116.1], [2024.506, 140.7], [2024.628, 162.3], [2024.749, 180.7], [2024.871, 196.1], [2024.993, 208.6], [2025.114, 218.1], [2025.236, 224.6],
           [2025.357, 228.3], [2025.479, 228.9], [2025.601, 226.6], [2025.722, 221.2]]
      - label: "Circular orbit of 1071.5 d, fitted to the same times"
        style: line
        points:
          [[2018.549, 231.3], [2018.671, 230], [2018.792, 221.5], [2018.914, 206.3], [2019.035, 185.4], [2019.157, 160.2], [2019.278, 132.1], [2019.4, 103],
           [2019.522, 74.9], [2019.643, 49.5], [2019.765, 28.4], [2019.886, 13.1], [2020.008, 4.3], [2020.129, 2.8], [2020.251, 8.4], [2020.373, 20.7],
           [2020.494, 38.8], [2020.616, 61.4], [2020.737, 86.9], [2020.859, 113.5], [2020.981, 139.4], [2021.102, 162.6], [2021.224, 181.6], [2021.345, 194.9],
           [2021.467, 201.7], [2021.588, 201.3], [2021.71, 193.7], [2021.832, 179.4], [2021.953, 159.2], [2022.075, 134.4], [2022.196, 106.6], [2022.318, 77.5],
           [2022.439, 49.2], [2022.561, 23.3], [2022.683, 1.6], [2022.804, -14.6], [2022.926, -24.2], [2023.047, -26.7], [2023.169, -22], [2023.291, -10.5],
           [2023.412, 6.9], [2023.534, 29.1], [2023.655, 54.3], [2023.777, 80.9], [2023.898, 106.9], [2024.02, 130.6], [2024.142, 150.2], [2024.263, 164.3],
           [2024.385, 172], [2024.506, 172.5], [2024.628, 165.9], [2024.749, 152.4], [2024.871, 132.8], [2024.993, 108.5], [2025.114, 81], [2025.357, 23.5],
           [2025.479, -2.8], [2025.601, -25.1], [2025.722, -42.1]]
reproduce:
  command: "python3 findings/code/v393-carinae-orbit-gaia-dr4/check_v393_car.py"
  files:
    - path: findings/code/v393-carinae-orbit-gaia-dr4/v393_car_chart.csv
      label: The numbers in the chart
    - path: findings/code/v393-carinae-orbit-gaia-dr4/check_v393_car.py
      label: "Orbit, pulse times and partner's mass (Python with numpy, under two minutes)"
    - path: findings/code/v393-carinae-orbit-gaia-dr4/v393_car_transits.csv
      label: "Gaia DR4 position for each of 72 passes"
    - path: findings/code/v393-carinae-orbit-gaia-dr4/v393_car_pulse_times.csv
      label: "48 pulse times: 28 published, 20 measured from TESS"
  data_inputs: "Gaia DR4 epoch astrometry and orbit table (ESA archive); pulse times from Table A.2 of arXiv:2209.01220; TESS 120 s light curves, sectors 61 to 64, 68, 88 to 90, 95 and 96 (MAST). The chart file holds the same pulse times with the straight line removed. The Gaia DR4 orbit is entered in the script as constants."
credit:
  observed_by: "ESA Gaia; NASA TESS"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC. Public TESS data, NASA/MAST."
known_check:
  date: "2026-12-31"
  sources:
    - "arXiv, Zenodo and Skydex findings on GitHub, 2026-12-31; Crossref, 2026-12-28"
    - "SIMBAD paper list for the star, 2026-12-31"
    - "Gaia DR4 mass table (nss_masses), 2026-12-31"
  result: "No earlier report found that links the Gaia DR4 orbit to the pulse times. Gaia DR4 itself tabulates the orbit and a partner of 0.45 solar masses (0.42 to 0.48) for a star of 1.97. The partner was discovered in arXiv:2209.01220; a note in that paper says that D. Hey found a solution similar to the 1071.5 d orbit."
reported_to: "Zenodo doi:10.5281/zenodo.25833604 (2026-12-31), version 2 in doi:10.5281/zenodo.25848238 (2026-12-31); no journal submission yet"
---

## Plain-language summary
V393 Carinae is a star that pulsates about seven times a day. Its pulses arrive early or late as it circles an unseen partner. A 2022 paper found the partner this way but had to choose between two circular orbits. Gaia's new positions show a longer, strongly stretched orbit of 3.5 years. It explains the old pulse times and predicts the later ones. The partner has a little under half the mass of the Sun.

## Introduction
Vaulato, Nascimbeni and Piotto (arXiv:2209.01220) measured 28 pulse times of V393 Carinae in TESS data from 2018 to 2021. They assumed a circular orbit to keep the model simple and found two solutions, 1071.5 or 724.7 days, with a minimum mass for the partner of 0.17 or 0.10 solar masses. They noted that the orbit was not yet firmly constrained and that later TESS data could help to measure its shape. Those data now exist, and Gaia DR4 adds the motion of the star on the sky.

## Methods
We fitted an orbit to 72 Gaia DR4 positions without using Gaia's own solution, then repeated the fit with the period held at each published value. For the pulse times we kept the shape and timing of Gaia's orbit and fitted only a straight line and the size of the delay. We did this for the 28 published times alone, carried the result forward, and compared it with 20 pulse times that we measured from TESS data taken in 2023 to 2025. On four published points from 2021, our measurements agree with the paper to 0.14 seconds. The attached script takes the 20 new pulse times as inputs; measuring them needs the TESS light curves and is not part of it.

We also fitted an orbit to all 48 pulse times alone, with no input from Gaia.

To test for chance agreement, we replaced Gaia's orbit with 1,000 random ones.

## Results
Our fit to the positions gives 1288.3 +/- 2.1 days and an eccentricity of 0.538 +/- 0.009, in agreement with Gaia DR4. Its chi-square is 41 for 60 degrees of freedom. With the period held at 1071.5 or 724.7 days it rises above 20,000, even if the orbit may take any shape.

For a dark partner, Gaia's orbit predicts a delay of 152.7 +/- 3.8 seconds. The published times give 150.1 +/- 3.0 with a straight trend. With a curved one they give 123.9 +/- 5.0, but they cover too little of the orbit to separate the curve from the orbit. All 48 times give 158.2 +/- 1.4 with a straight trend and 155.0 +/- 1.6 with a curved one. Carried forward, the fit to the published times misses the new ones by 12 seconds on average, while the circular orbits of 1071.5 and 724.7 days miss them by about 160 and 1,700. Fitted without Gaia, all 48 pulse times give 1299 +/- 3 days and an eccentricity of 0.52. That is 0.8 percent longer than Gaia's period, about three times the combined error, but the error on the pulse side is probably too small. Held at 1071.5 or 724.7 days, the pulse times scatter by 40 and 85 seconds instead of 4.

None of the 1,000 random orbits fitted the published times as well as Gaia's with a delay within 10 percent of the predicted one.

We also made 300 sets of false pulse times from Gaia's orbit with the dates of the published ones. Circular fits to them gave periods near 1048 days with a straight trend and 744 days with a curved one, close to the two published values. Three years of data covered less than one full orbit.

Gaia DR4 lists 1.97 solar masses (1.91 to 2.03) for the pulsating star. With that value the partner has 0.44 solar masses from the positions and 0.45 from the pulse times with Gaia's tilt. Gaia's own table gives 0.45.

## Discussion
The type of partner remains open. A red dwarf and a white dwarf both fit the mass. If the partner is the fainter star, the two measurements together allow it at most 1.5 percent of the light (95 percent limit). The same two measurements would also fit a partner that gives about 37 percent of the light, because the centre of light would then trace an orbit of the same size on the other side. The phase of the orbit cannot rule this out, since the positions alone do not show which of the two sides is which. We set it aside because a red dwarf or a normal white dwarf of 0.44 solar masses is far too faint. The mass of the pulsating star is the main uncertainty: from 1.6 to 2.2 solar masses it moves the partner from 0.38 to 0.49.

The pulse times scatter by about 5 seconds around the orbit, far more than their formal errors of 0.2 seconds. The later times also drift by up to 21 seconds from the forward fit, which a very small change in the assumed pulsation period would explain. If the pulsation period is allowed to change slowly, the pulse times alone scatter by only 2 seconds around their own orbit. Ultraviolet observations could show whether the partner is a white dwarf.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
