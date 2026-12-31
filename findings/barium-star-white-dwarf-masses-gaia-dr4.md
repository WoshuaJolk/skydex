---
id: barium-star-white-dwarf-masses-gaia-dr4
name: "Lighter White Dwarfs Beside Three Barium Stars"
short_description: "Gaia positions correct the tilts of three orbits and lower the masses of the white dwarfs"
claim: "Gaia DR4 positions of the barium stars HD 91208, HD 49641 and HD 200063 give orbits tilted by 110.0 +/- 0.7, 33.4 +/- 1.7 and 83.8 +/- 0.6 deg. The tilts published in 2023 are 133.6 +/- 2.3, 159.5 +/- 1.6 and 115 +/- 5. With the published masses of the giants, the white dwarfs then have 0.61, 0.58 and 0.77 solar masses, in place of 0.83, 1.2 and 0.95. For HD 200063 the change in mass is within the published error."
claim_type: audit
kind: literature-correction
uat:
  - "Barium stars"
  - "White dwarf stars"
  - "Astrometric binary stars"
  - "Stellar masses"
moving: false
coords:
  ra_deg: 157.887897
  dec_deg: -17.076534
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-30"
viewer: data-plot
identifiers:
  - "HD 91208"
  - "HIP 51533"
  - "Gaia DR4 3747916456811158784"
  - "HD 49641"
  - "HIP 32713"
  - "Gaia DR4 3127391779597616000"
  - "HD 200063"
  - "HIP 103722"
  - "Gaia DR4 1729598276586129792"
  - "Escorza and De Rosa 2023 (arXiv:2301.04232)"
summary_rows:
  - label: "HD 91208"
    value: "0.61 solar masses"
    dim: "published 0.83 +/- 0.14; tilt 110.0 deg, published 133.6"
  - label: "HD 49641"
    value: "0.58 solar masses"
    dim: "published 1.2 +/- 0.4; tilt 33.4 deg, published 159.5"
  - label: "HD 200063"
    value: "0.77 solar masses"
    dim: "published 0.95 +/- 0.26; tilt 83.8 deg, published 115"
  - label: "Masses assumed for the giants"
    value: "2.3, 2.7 and 2.0 solar masses"
    dim: "as in the 2023 paper; the last two are uncertain by more than 1"
viewer_data:
  plot:
    mode: scatter
    x_label: "Mass of the white dwarf published in 2023 (solar masses)"
    y_label: "Mass from the Gaia DR4 tilt (solar masses)"
    series:
      - label: "equal"
        color: "#9ca3af"
        style: line
        points: [[0.5, 0.5], [1.3, 1.3]]
      - label: "HD 91208"
        color: "#2563eb"
        points: [[0.83, 0.607]]
      - label: "HD 49641"
        color: "#ea580c"
        points: [[1.2, 0.578]]
      - label: "HD 200063"
        color: "#16a34a"
        points: [[0.95, 0.768]]
reproduce:
  command: "python3 findings/code/barium-star-white-dwarf-masses-gaia-dr4/check_barium.py"
  files:
    - path: findings/code/barium-star-white-dwarf-masses-gaia-dr4/check_barium.py
      label: "Orbits, fixed-tilt fits and partners' masses (Python with numpy, about a minute)"
    - path: findings/code/barium-star-white-dwarf-masses-gaia-dr4/hd_91208_visits.csv
      label: "Gaia DR4 positions of HD 91208, 110 visits"
    - path: findings/code/barium-star-white-dwarf-masses-gaia-dr4/hd_49641_visits.csv
      label: "Gaia DR4 positions of HD 49641, 96 visits"
    - path: findings/code/barium-star-white-dwarf-masses-gaia-dr4/hd_200063_visits.csv
      label: "Gaia DR4 positions of HD 200063, 57 visits"
    - path: findings/code/barium-star-white-dwarf-masses-gaia-dr4/joint_fit.py
      label: "Gaia positions and published speeds fitted together (Python with numpy, under a minute)"
  data_inputs: "Gaia DR4 epoch astrometry (ESA archive). Mass functions from Jorissen et al. 2019 and the tilts and masses published in 2023 are entered in the script as constants."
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
  result: "No earlier report found that applies Gaia DR4 orbits to these three partners. Gaia DR4 itself tabulates the orbits, and its table of masses gives the partners of HD 91208 and HD 49641 0.55 and 0.61 solar masses. The names are absent from the text of Chen et al. 2026 (arXiv:2612.42178) and Dimoff et al. 2024 (arXiv:2409.16761). A 2026 catalogue by Escorza et al. (J/A+A/712/A111) could not be opened."
reported_to: "not yet"
---

## Plain-language summary
Barium stars are giants that took in material from a partner, which has since become a white dwarf. The mass of the partner depends on how the orbit is tilted towards us. Gaia's positions now show the tilt directly. For three of these stars it differs from the value published in 2023, and the white dwarfs are lighter than thought. One of them had been listed as one of the two heaviest in the sample, a value its authors marked as uncertain.

## Introduction
Escorza and De Rosa (2023, A&A 671, A97) combined speeds of 60 barium and related stars with the motions of the stars from Hipparcos and Gaia. Gaia had not yet released its individual positions. HD 49641 and HD 31487 stood out with white dwarfs of 1.2 and 1.59 solar masses. The authors advised caution for HD 49641 because its speeds were few and old. HD 31487 is treated in a separate entry (hd-31487-white-dwarf-mass-gaia-dr4).

## Methods
We fitted a position, a motion, a parallax and an orbit to the Gaia DR4 visits of each star, without using Gaia's own solutions. A small extra error (0.046, 0.013 and 0.013 mas) was added to bring chi-square to the number of degrees of freedom. We repeated each fit with the tilt held at the published value and at its mirror image. The errors come from 100 copies of the data with fresh noise.

For the masses we used the mass functions of Jorissen et al. (2019, A&A 626, A127), 0.022, 0.003 and 0.058 solar masses, and the masses of the giants from the 2023 paper. As a second method we used the size of each orbit on the sky and the parallax.

We also fitted the positions together with the speed orbits, letting their periods, shapes, timing and sizes move only within their errors. The periods, shapes and timing are those of the 2023 paper, and the sizes come from the mass functions of 2019.

## Results
| Star | Our tilt (deg) | Gaia DR4 tilt | Published tilt | Chi-square rise, published tilt | Its mirror image |
|---|---|---|---|---|---|
| HD 91208 | 110.0 +/- 0.7 | 109.6 +/- 0.5 | 133.6 +/- 2.3 | 750 | 6,480 |
| HD 49641 | 33.4 +/- 1.7 | 33.0 +/- 1.7 | 159.5 +/- 1.6 | 8,750 | 43 |
| HD 200063 | 83.8 +/- 0.6 | 83.9 +/- 0.9 | 115 +/- 5 | 1,900 | 520 |

| Star | Giant | White dwarf, from tilt | From size | Published |
|---|---|---|---|---|
| HD 91208 | 2.3 +/- 0.2 | 0.61 | 0.58 | 0.83 +/- 0.14 |
| HD 49641 | 2.7 +/- 1.2 | 0.58 | 0.54 | 1.2 +/- 0.4 |
| HD 200063 | 2.0 +/- 1.3 | 0.77 | 0.77 | 0.95 +/- 0.26 |

The size gives a further test. For HD 91208 the speeds call for an orbit of 3.32 mas at our tilt and 4.30 at the published one, and Gaia measures 3.16 +/- 0.12. For HD 49641 the values are 1.59, 2.50 and 1.43. For HD 200063 they are 2.46, 2.70 and 2.44, and the size alone does not decide.

Gaia alone gives periods of 1,733, 1,691 and 1,704 days, 2 to 6 percent shorter than the published 1,770, 1,793 and 1,743. Its visits cover little more than one orbit. Fitted together with the speeds, the tilts move by less than one degree:

| Star | Tilt, positions and speeds | White dwarf | Rise, published tilt | Rise, its mirror image |
|---|---|---|---|---|
| HD 91208 | 109.1 +/- 0.3 | 0.60 | 3,650 | 12,200 |
| HD 49641 | 34.1 +/- 1.2 | 0.54 | 10,300 | 94 |
| HD 200063 | 83.8 +/- 0.6 | 0.77 | 2,850 | 1,230 |

## Discussion
The masses of the giants are now the main uncertainty. Across the published range, the white dwarf of HD 49641 has 0.40 to 0.73 solar masses and that of HD 200063 has 0.51 to 0.98. The published masses of these two stars also carry wide errors, so the change is clearer in the tilts than in the masses.

For HD 49641 the measured orbit is 10 percent smaller than the speeds require, and the combined fit is the least comfortable of the three: chi-square rises by 16 for five added values. The mass function is printed to one digit only, which allows a difference of 6 percent. The other stars of the 2023 paper stand outside this entry.

Gaia DR4's own table of masses gives white dwarfs of 0.55 solar masses for HD 91208, beside a giant of 1.96, and 0.61 for HD 49641, beside a giant of 3.04. For HD 200063 it gives only a range, 0.70 to 4.18.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
