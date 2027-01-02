---
id: tic-237201620-heavy-third-body-is-starlight
name: "The 2.7-Sun Third Body in TIC 237201620 Shines, but Not as One Star"
short_description: "Its mass suggested a possible black hole. Gaia DR4 shows it gives at least half of the light"
claim: "The eclipsing pair TIC 237201620 circles a third body every 4.7 years, and the eclipse times imply at least 2.7 suns for it if the pair has 1.9. Gaia DR4 shows the system's light moving on an orbit six times smaller than the pair's (0.42 to 0.44 against 2.76 au). The third body must then give 48 to 72 percent of the light and is not a black hole. It is also at least three times fainter than one ordinary star of its mass. A follow-up by Avi Agola finds two unequal stars (mass ratio 0.65) circling every 14.67 d and favors the higher share; we find the same period in Gaia's speeds."
claim_type: audit
kind: multiple-star-system
uat:
  - "Eclipsing binary stars"
  - "Trinary stars"
  - "Astrometric binary stars"
  - "Stellar masses"
moving: false
coords:
  ra_deg: 293.02707848
  dec_deg: 73.02397035
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-31"
identifiers:
  - "TIC 237201620"
  - "TYC 4452-1045-1"
  - "Gaia DR4 2264792849966737152"
summary_rows:
  - label: "Mass of the third body"
    value: "2.7 suns (2.4 to 2.9)"
    dim: "for a pair of 1.88 suns (1.5 to 2.2)"
  - label: "Its share of the light"
    value: "about 50% or about 70%"
    dim: "absolute G 2.4 to 3.0; the follow-up's spectra favor the higher share"
  - label: "Motion of the pair"
    value: "2.76 au"
    dim: "from eclipses up to 22 minutes early or late"
  - label: "Motion of the light"
    value: "0.42 to 0.44 au"
    dim: "64 Gaia visits, tilt 93 deg (83 to 102)"
reproduce:
  command: "python3 findings/code/tic-237201620-heavy-third-body-is-starlight/check_tic237201620.py"
  files:
    - path: findings/code/tic-237201620-heavy-third-body-is-starlight/clock.csv
      label: "The numbers in the chart"
    - path: findings/code/tic-237201620-heavy-third-body-is-starlight/check_tic237201620.py
      label: "Eclipse clock, Gaia orbit, masses and light (Python with numpy and scipy, 5 seconds)"
    - path: findings/code/tic-237201620-heavy-third-body-is-starlight/orbit_tools.py
      label: "Orbit fits and brightness table used by the script (numpy and scipy)"
    - path: findings/code/tic-237201620-heavy-third-body-is-starlight/eclipse_times.csv
      label: "78 eclipse times, one for each half of a TESS sector"
    - path: findings/code/tic-237201620-heavy-third-body-is-starlight/eclipse_times.py
      label: "How the times were measured from the TESS light curves"
    - path: findings/code/tic-237201620-heavy-third-body-is-starlight/gaia_visits.csv
      label: "Gaia DR4 position for each of 64 visits"
    - path: findings/code/tic-237201620-heavy-third-body-is-starlight/spectra.csv
      label: "35 Gaia DR4 spectra with their dates"
    - path: findings/code/tic-237201620-heavy-third-body-is-starlight/make_inputs.py
      label: "How the visit and spectrum tables were made from the ESA downloads"
  data_inputs: "Gaia DR4 epoch astrometry and epoch RVS spectra (ESA archive); TESS full-frame light curves, QLP (MAST); eclipse-time orbit and pair mass from arXiv:2604.04004, entered in the script as constants. Star brightness by mass from E. Mamajek's table (2022.04.16)."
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
    - "SIMBAD (mirror simbad.idia.ac.za), 3 papers listed, 2026-12-31"
    - "Text of arXiv:2604.04004, 2026-12-31"
    - "Gaia DR4 orbit and mass tables, 2026-12-31"
    - "Skydex repository and Zenodo by TIC, TYC, ZTF and Gaia number, 2026-12-31"
    - "Web search by TIC number, 2026-12-31"
    - "Tables of Roberts (Zenodo 10.5281/zenodo.25668010) and Boubee (10.5281/zenodo.25597508), 2026-12-31"
  result: "The third body is known from eclipse times (arXiv:2604.04004), which lists a minimum mass of 2.69 suns and calls this group of orbits less certain but likely. Gaia DR4 lists an orbit of 1544 +/- 81 d and leaves the companion's mass open between 0.23 and 2.35 suns. Two December 2026 lists of triple stars tested the eclipse times against that Gaia orbit: Roberts keeps the system as a possible triple that fails the paper's common rules, and Boubee's fit fails the selection. Neither gives a mass or a share of the light for the third body. No text found that says what the third body is."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/tic-237201620-heavy-third-body-is-starlight/clock.csv", "x": "year", "y": ["measured_min"], "line": ["orbit_min"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Eclipses late (minutes)"
    series:
      - label: "Eclipse times"
        style: points
        points:
          [[2019.564, 21], [2019.602, 20.04], [2019.639, 19.22], [2019.673, 18.43], [2019.714, 18.48], [2019.745, 17.67], [2019.784, 16.8], [2019.821, 16.04],
           [2019.856, 15.22], [2019.89, 14.48], [2019.927, 13.53], [2019.963, 12.84], [2019.999, 11.85], [2020.037, 10.85], [2020.078, 9.7], [2020.117, 8.79],
           [2020.158, 7.63], [2020.195, 6.6], [2020.235, 5.62], [2020.275, 4.55], [2020.309, 3.53], [2020.346, 2.56], [2020.384, 1.55], [2020.422, 0.34],
           [2020.458, -0.7], [2020.493, -1.66], [2021.502, -16.62], [2021.541, -16.25], [2021.58, -15.66], [2021.619, -14.98], [2022.019, -3.78], [2022.059, -2.31],
           [2022.1, -0.93], [2022.14, 0.46], [2022.18, 1.86], [2022.219, 3.11], [2022.258, 4.42], [2022.295, 5.81], [2022.332, 7.21], [2022.365, 8.15],
           [2022.397, 9.21], [2022.431, 10.11], [2022.538, 13.44], [2022.576, 14.5], [2022.613, 15.43], [2022.652, 16.44], [2022.69, 17.36], [2022.73, 18.32],
           [2022.762, 19.23], [2022.808, 20.14], [2022.847, 21], [2022.887, 21.71], [2022.925, 22.45], [2022.963, 22.97], [2022.998, 23.48], [2023.039, 24.23],
           [2023.958, 25.07], [2023.998, 24.53], [2024.025, 24.08], [2024.063, 23.61], [2024.1, 23.09], [2024.138, 22.6], [2024.249, 20.73], [2024.301, 19.89],
           [2024.413, 17.72], [2024.451, 16.96], [2024.554, 14.66], [2024.591, 13.8], [2024.645, 12.55], [2024.699, 11.28], [2024.733, 10.2], [2024.766, 9.51],
           [2024.805, 8.64], [2024.84, 7.57], [2024.938, 5.05]]
      - label: "Orbit of 1,709 days"
        style: line
        points:
          [[2019.564, 20.94], [2019.619, 19.96], [2019.674, 18.93], [2019.783, 16.7], [2019.838, 15.51], [2019.893, 14.27], [2020.002, 11.66], [2020.112, 8.88],
           [2020.221, 5.99], [2020.331, 3], [2020.604, -4.58], [2020.659, -6.06], [2020.714, -7.5], [2020.769, -8.89], [2020.823, -10.23], [2020.878, -11.51],
           [2020.933, -12.7], [2020.988, -13.79], [2021.043, -14.78], [2021.097, -15.63], [2021.152, -16.35], [2021.207, -16.91], [2021.262, -17.3], [2021.316, -17.5],
           [2021.371, -17.51], [2021.426, -17.32], [2021.481, -16.92], [2021.535, -16.31], [2021.59, -15.5], [2021.645, -14.49], [2021.7, -13.3], [2021.754, -11.94],
           [2021.809, -10.44], [2021.864, -8.81], [2021.919, -7.09], [2022.028, -3.42], [2022.138, 0.39], [2022.192, 2.29], [2022.302, 6.04], [2022.411, 9.6],
           [2022.466, 11.29], [2022.521, 12.92], [2022.576, 14.47], [2022.63, 15.94], [2022.685, 17.32], [2022.74, 18.62], [2022.795, 19.83], [2022.849, 20.95],
           [2022.904, 21.99], [2022.959, 22.93], [2023.014, 23.78], [2023.069, 24.54], [2023.123, 25.21], [2023.178, 25.79], [2023.233, 26.28], [2023.288, 26.69],
           [2023.342, 27.01], [2023.397, 27.24], [2023.452, 27.39], [2023.507, 27.45], [2023.561, 27.43], [2023.616, 27.33], [2023.671, 27.16], [2023.726, 26.9],
           [2023.78, 26.57], [2023.835, 26.16], [2023.89, 25.68], [2023.945, 25.13], [2023.999, 24.5], [2024.054, 23.81], [2024.109, 23.06], [2024.164, 22.23],
           [2024.218, 21.35], [2024.273, 20.4], [2024.328, 19.39], [2024.383, 18.33], [2024.492, 16.05], [2024.547, 14.83], [2024.602, 13.56], [2024.711, 10.9],
           [2024.821, 8.09], [2024.985, 3.66]]
---

## Plain-language summary
Two stars in this system circle and eclipse each other every eleven hours. The eclipses run up to 22 minutes early or late over 4.7 years, because the pair circles something heavy. That something weighs about 2.7 suns, and from the eclipses alone it could have been a black hole. Gaia shows that the light of the whole system hardly moves while the pair swings widely. This happens only if the heavy body shines as well, on the other side of the orbit. It is still too faint to be one star of that mass, so it is probably two.

## Introduction
Borkovits and co-workers (arXiv:2604.04004) measured the eclipse times and found an orbit of 1729 days in which the pair moves by 593 solar radii. For a pair of 1.88 suns, which they estimate from its period, the third body has at least 2.69 suns. They place the system in their second group, "less certain but likely".

## Methods
We measured the eclipse times again from 40 TESS sectors, one time for each half sector, and fitted an orbit. Three of the 78 times lie 160 to 200 seconds from the orbit fitted to the others, and we set them aside: both halves of sector 80 and one half of sector 85. We did not find the cause. We then held the clock's orbit fixed and fitted the Gaia DR4 positions on 64 visits, with the tilt, the direction and the size of the light's motion free. The TESS data cover 2019 to 2024 and the Gaia positions 2014 to 2020, so Gaia also tests whether the orbit repeats. Comparing the two sizes gives the third body's share of the light. Its mass comes from the clock.

## Results
Our clock gives 1709 +/- 4 days, an eccentricity of 0.25 and a pair orbit of 2.72 au. The published values are 1729 +/- 3 days, 0.246 and 2.76 au. The orbit lowers the scatter of the 75 times from 581 to 7 seconds. With the three odd times put back, the fit gives 1688 +/- 17 days and 2.71 au, with a scatter of 36 seconds.

With the published clock orbit held fixed, chi-square for the Gaia positions falls from 547 without an orbit to 88 for 64 visits. The tilt is 93 deg (83 to 102 at 3 sigma), and the light moves on 0.335 +/- 0.016 mas, or 0.42 to 0.44 au. Odd and even visits give 0.346 and 0.316 mas. Our own clock orbit gives 0.340 mas.

A dark third body would let the light follow the pair on its full 2.76 au. The light moves six times less, so the third body gives either 48 to 53 percent of the light or 65 to 72 percent. The first case has the light on the pair's side of the orbit, the second on the third body's side. Its absolute G magnitude is 2.4 to 3.0. An ordinary star of 2.2 suns already has 1.0, and a heavier one is brighter still. Two stars of 1.35 suns each together have 2.5.

The 35 Gaia spectra show clear lines that do not swing with the eclipse period. The close pair's own lines would swing by more than 100 km/s, so the lines belong to the third body, or to one of the stars in it, which favors the larger share. Motion with the third body also fits better than motion with the pair, but shuffled dates do as well in 8 percent of cases. Gaia's 34 valid speeds run from -80 to +15 km/s and swing with a period of 14.68 d, which the first version of this entry missed.

## Discussion
The result needs only the pair's orbit and the small motion of the light. It holds for a pair of 1.5 to 2.2 suns, for which the third body has 2.4 to 2.9. A star of about 1.6 suns with a dark companion of about 1.1 suns would also give enough light. Avi Agola's [follow-up](https://skydex.org/tic-237201620-heavy-third-body-is-starlight#followup-two-unequal-stars-with-a-14-7-day-orbit) finds instead two shining stars circling every 14.67 d, the fainter with 0.65 of the mass of the brighter, and reports a much worse fit if it is dark. It also finds that the third body gives 76 percent (71 to 81) of the lines. We checked the period with Gaia's speeds; we have not repeated the work on the spectra.

The TESS data cover little more than one turn of the orbit. The error of 4 days covers only the scatter of the times. If the pair's own period is allowed to change steadily, the fit gives 1649 +/- 16 days and lowers the third body's mass from 2.7 to 2.6 suns. The Gaia positions are older and agree with the published date of closest approach to within about 50 days, so the orbit does repeat. The Gaia fit is worse than its errors suggest, by a factor of 1.25, and we raised the error of the size to match only in the comparison in au. Odd and even visits differ in tilt by 18 deg. The mass changes by less than 3 percent over that range.

High-resolution spectra could show the lines of the two stars and measure their masses directly.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: The third body is two unequal stars with a 14.67 d orbit, found by [Avi Agola's follow-up](https://skydex.org/tic-237201620-heavy-third-body-is-starlight#followup-two-unequal-stars-with-a-14-7-day-orbit) (was: two stars of about 1.35 suns, or a white dwarf not excluded). Changed: claim, one summary row, results and discussion. The third body's mass and the Gaia orbit stay.
