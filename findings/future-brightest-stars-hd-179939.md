---
id: future-brightest-stars-hd-179939
name: "HD 179939, a future brightest star of the night sky"
short_description: "A star too faint to see today should outshine Sirius in 3.2 million years: a new timeline of the brightest star"
claim: "Forecast. Following 164 stars and the Sun through the Milky Way with Gaia DR4 and Hipparcos data, HD 179939 (magnitude 7.23 today) should be the brightest star in the night sky from about 3.17 to 3.34 million years from now, peaking at magnitude -2.6 (68% range -2.7 to -2.5) at 3.6 light-years (3.4 to 3.8) in 3.24 million years. Sirius never gets brighter than about -1.65. 40 Serpentis, HD 163547 and HD 34790 should also hold the title in the next 5 million years. None of the four is a title-holder in the 1998 list, as reproduced on Wikipedia. Supernovae are not counted."
claim_type: prediction
status: candidate
kind: stellar-flyby
uat:
- Solar neighborhood
- Stellar kinematics
- Stellar motion
- Proper motions
- Apparent magnitude
moving: false
discoverer: "Vedant Badoni (@divenire05)"
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: null
  fov_arcsec: 600
  survey: auto
  figure: findings/assets/future-brightest-stars-hd-179939/timeline.webp
  figure_caption: "Typical brightness of whichever star is the brightest in the night sky at each time. Gaps are changes of title-holder."
coords:
  ra_deg: 288.541853
  dec_deg: 7.764094
  epoch_mjd: null
identifiers:
- HD 179939 (HIP 94512, Gaia DR4 4306481867124380672)
- 40 Serpentis (HD 142500, HIP 77910)
- HD 163547 (HIP 87777)
- HD 34790 (HIP 25001)
summary_rows:
- label: HD 179939 today
  value: "magnitude 7.2"
  dim: "337 light-years away, too faint for the eye"
- label: at its best
  value: "magnitude -2.6"
  dim: "about as bright as Jupiter; Sirius peaks at -1.65"
- label: when
  value: "in 3.24 million years"
  dim: "brightest star for about 160,000 years"
- label: closest distance
  value: "3.6 light-years"
  dim: "68% range 3.4 to 3.8"
- label: next after Sirius
  value: "Vega, in about 206,000 years"
viewer_data: {}
reproduce:
  command: python3 findings/code/future-brightest-stars-hd-179939/4_sky.py
  files:
  - path: findings/code/future-brightest-stars-hd-179939/README.md
    label: What each file is, and the choices that matter
  - path: findings/code/future-brightest-stars-hd-179939/brightest-stars.csv
    label: The full timeline, with a note on which titles depend on how stars age
  - path: findings/code/future-brightest-stars-hd-179939/4_sky.py
    label: The simulation, with the measured values changed by hand
  - path: findings/code/future-brightest-stars-hd-179939/final.py
    label: Repeats it 600 times with varied measurements
  - path: findings/code/future-brightest-stars-hd-179939/tests.py
    label: Repeats it with one assumption changed at a time
  - path: findings/code/future-brightest-stars-hd-179939/output.txt
    label: What the scripts print
  repo: null
  data_inputs: Gaia DR4, Hipparcos, public speed catalogues and the Ekström et al. 2012 star models, all public
credit:
  observed_by: ESA Gaia and ESA Hipparcos, and the authors of the speed catalogues listed in the README
  measured_by: Vedant Badoni with Claude (Anthropic)
  found_by: Vedant Badoni with Claude (Anthropic), which wrote and ran the search
data:
  survey: Gaia and Hipparcos
  release: Gaia DR4; Hipparcos new reduction
  usage_rules: Public archive data. This work uses data from the ESA mission Gaia, processed by the Gaia DPAC, and VizieR tables.
known_check:
  date: '2026-12-27'
  sources:
  - Tomkin (1998), Sky & Telescope, "Once and Future Celestial Kings", read only through Wikipedia's copy of the list
  - Wikipedia, "Historical brightest stars"
  - Shull et al. (2025), arXiv 2412.06919, on Epsilon Canis Majoris
  - arXiv, OpenAlex, GitHub and general web search
  - All entries of Skydex on 27 December 2026
  result: "Wikipedia lists HD 179939 as a possible past title-holder, 3.02 million years ago. Its measured speed shows it is approaching, so the pass is in the future. No full update of the 1998 list was found."
reported_to: not yet
---

## Plain-language summary

HD 179939 is too faint to see without binoculars. In 3.2 million years it should be the brightest star in the night sky, about as bright as Jupiter is now and brighter than Sirius ever gets.

## Introduction

Stars move, so the brightest star in our sky changes. The usual list of past and future title-holders was made in 1998 by Jocelyn Tomkin from Hipparcos data. [Wikipedia](https://en.wikipedia.org/wiki/Historical_brightest_stars) repeats it, marks it as outdated, and leaves a gap between 1.37 and 1.08 million years ago. We redid it with Gaia DR4.

## Methods

We took every star with a measured distance, motion and speed that could get bright enough, 164 in all. We moved them and the Sun through a model of the Milky Way, 5 million years back and ahead, 600 times, varying each measurement within its error. Big stars also change brightness as they age, following [standard star models](https://arxiv.org/abs/1110.5049).

## Results

| Star | Magnitude now | Brightest star (million years from now) | Peak magnitude | Closest (light-years) |
| :--- | :--- | :--- | :--- | :--- |
| Sirius | -1.4 | -0.10 to 0.21 | -1.7 | 7.8 |
| Vega | 0.0 | 0.21 to 0.74 | -0.8 | 16.9 |
| 40 Serpentis | 6.3 | 2.71 to 2.93 | -1.7 | 6.8 |
| HD 163547 | 5.6 | 2.93 to 3.17 | -1.9 | 14.2 |
| HD 179939 | 7.2 | 3.17 to 3.34 | -2.6 | 3.6 |
| HD 34790 | 5.7 | 4.69 to 5.00 | -1.8 | 10.2 |

The last four are not in the 1998 list. In the next 5 million years only Gliese 710 gets brighter than HD 179939, for about 16,000 years.

In the past, Zeta Sagittarii held the title from 1.28 to 0.91 million years ago and k Carinae just before it, which closes the gap. Tomkin had Zeta Sagittarii; Wikipedia later removed it.

## Discussion

The four new future stars kept their titles in every test: a second Galaxy model, no ageing, a wider star list and other random draws. HD 179939 has a clean Gaia fit and 50 speed measurements that agree with older ones.

Titles held by Canopus, Betelgeuse, Kochab, Achernar and Albireo depend on how those stars age and are much less certain; the table marks them. HD 102928, a double star of uncertain distance, could have held the title briefly about 4 to 5 million years ago. A supernova would outshine everything here.

## Corrections

None yet.
