---
id: clofine-survey-lost-asteroids
name: 'Clofine Survey: 112 lost risk-list asteroids'
batch_count: 112
short_description: 112 lost asteroids of NASA's impact-risk list found in old pictures, 59 of them from before their discovery
claim: Archival DECam exposures show 112 asteroids that were on NASA's Sentry list on December 24, 2026, 59 of them before their discovery (candidate identifications). With these places added, 69 possible impacts of 7 asteroids look ruled out in two orbit calculations, among them all 59 of 2021 VB and the only one of 2023 XM14. Only NASA and ESA can take an impact off their lists.
claim_type: precovery
status: candidate
kind: near-earth-asteroids
uat:
- Near-Earth objects
- Asteroids
- Astrometry
- Sky surveys
moving: true
discoverer: Jason Peyton (@ogiebo-survey), with Claude (Anthropic)
discovered_date: '2026-12-26'
viewer: solar-orbit
images:
  cutouts:
  - src: findings/assets/clofine-survey-lost-asteroids/fx13-1.webp
    label: 2023-03-31 08:23 UT · g · 15 s · 24″ (N up, E left)
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/clofine-survey-lost-asteroids/fx13-2.webp
    label: 2023-03-31 08:23 UT · r · 15 s · 24″ (N up, E left)
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/clofine-survey-lost-asteroids/fx13-3.webp
    label: 2023-03-31 08:24 UT · i · 15 s · 24″ (N up, E left)
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/clofine-survey-lost-asteroids/fx13-4.webp
    label: 2023-04-03 07:54 UT · g · 50 s · 24″ (N up, E left)
    crosshair:
    - 0.5
    - 0.5
  fov_arcsec: 24
  survey: auto
  scale_label: 24″ field
coords:
  ra_deg: 220.5594965
  dec_deg: 10.1644008
  epoch_mjd: 60034.349424
identifiers:
- 2023 FX13
- 2021 VB
- 2023 XM14
- 2021 XK3
- 2022 RJ2
- 2024 CZ3
- 2025 KJ
summary_rows:
- label: lead object
  value: 2023 FX13 · about 26 m · 5 pictures
  dim: orbit 9.7 times sharper · 4 of its 13 possible impacts look ruled out, 9 stay
- label: sample
  value: 196 searched · 112 found
  dim: 60 in two or more pictures, 37 by a streak, 15 by a dot that is gone on another night
- label: before discovery
  value: 59 of 112
  dim: median lead 51.9 hours
- label: possible impacts
  value: 69 of 1,797 look ruled out · 7 probably
  dim: on 7 and 4 asteroids, by our own two calculations
- label: reported first by others
  value: 5 of 112, by Craig Vander Galien
  dim: 2021 LL6, 2021 XC2, 2023 TQ3, 2023 XT20, 2024 GO (Zenodo 25270138, December 15 and 16, 2026)
- label: test at wrong places
  value: 0 of 184 asteroids gave a match in two pictures
  dim: it says less about a single dot or streak
- label: paper
  value: 'alphaXiv: The Clofine Survey I'
  dim: not peer reviewed · written by Claude, an AI model
viewer_data:
  el:
    a: 1.291413070190085
    e: 0.3938509435649971
    i: 10.15011614356813
    node: 20.3994631442084
    peri: 256.3584567289345
    M0: 315.8178967611214
    n: 0.67159323
    epoch: 2460032.5
  obs_jd: 2460034.849424
  orbits_file: findings/code/clofine-survey-lost-asteroids/catalog.csv
reproduce:
  command: null
  files:
  - path: findings/code/clofine-survey-lost-asteroids/catalog.csv
    label: 'The 112 asteroids: orbit (JPL), how found, verdicts'
  - path: findings/code/clofine-survey-lost-asteroids/places.csv
    label: Every measured place with its exposure, error and check on another night
  - path: findings/code/clofine-survey-lost-asteroids/dates.csv
    label: 1,052 possible impacts with their distance from our orbits and the verdict
  - path: findings/code/clofine-survey-lost-asteroids/orb.py
    label: Orbit integration and fit
  repo: https://github.com/ogienet/clofine-survey
  data_inputs: DECam calibrated exposures from the NOIRLab Astro Data Archive; JPL SBDB orbits and Sentry list; MPC observations
credit:
  observed_by: Dark Energy Camera on the 4 m Blanco telescope, NSF Cerro Tololo Inter-American Observatory (many programmes, exposures listed in places.csv)
  measured_by: Claude (Anthropic) for the Clofine Survey
  found_by: Clofine Survey; five first by Craig Vander Galien (@CraigVG)
data:
  survey: DECam public archive, 2019 to 2026
  release: NOIRLab Astro Data Archive, public on 2026-12-24
  usage_rules: Public archive data; NOIRLab and DECam acknowledgments are in the paper
known_check:
  date: '2026-12-26'
  sources:
  - MPC observations
  - JPL Sentry
  - SkyDex
  - Zenodo
  - arXiv
  result: All 112 are known, designated asteroids. The places were not among the MPC observations on that day. Five of the 112 had been sent to the MPC before us by Craig Vander Galien.
reported_to: not yet
---

## Plain-language summary
Some asteroids that might hit the Earth in a hundred years were seen for a few nights and then lost. We looked for 196 of them in old pictures and found 112, and with the longer record 69 of the possible impacts on NASA's list look ruled out by our own estimate.

## Introduction
NASA's Sentry list holds asteroids whose orbits are too poorly known to exclude a hit. An older picture that shows the asteroid can sharpen the orbit as much as a new sighting. ESA, Vaduvescu et al. (2020), ADAM (Kiker et al. 2023) and others have done this before; the method is not new.

## Methods
We laid 500 orbits per asteroid over the log of the Dark Energy Camera, read the 523 pictures that could show one, and searched along the line that each orbit allows. A find is the same orbit in two or more pictures, a streak of the right length and direction, or a dot that is missing on another night. Two calculations, one from JPL's orbit and one from our own fit to all published sightings, then gave the distance between the new orbit and each orbit that hits. The same search at wrong places gave no match in two pictures for any of 184 asteroids.

## Results
112 asteroids of 2.8 to 81 m appear in 264 pictures, 59 of them before their discovery. The orbits became sharper by a median factor of 1.25 and at most 9.7 (2023 FX13). For 69 possible impacts of 7 asteroids the orbit that hits now lies at least 5 of our errors away in the first calculation and at least 4 in the second. These are all 59 of 2021 VB, 4 of 2023 FX13, 2 of 2021 XK3 and one each of 2022 RJ2, 2023 XM14, 2024 CZ3 and 2025 KJ.

## Discussion
Every identification is a candidate, and 50 of the 112 rest on one picture. For the 45 weaker cases of 2021 VB the hitting orbit was not computed but placed at NASA's quoted distance; a wider range changes none of them. 2023 XM14, 68 m wide, rests on two faint dots of October 4, 2023, and needs a second, independent measurement. No professional astronomer has reviewed the work. A report of the places to the Minor Planet Center, and NASA's own calculation with them, would settle the matter. [Paper](https://www.alphaxiv.org/abs/2612.clofine-survey-i-lost-asteroids-impact-risk-list), [data and programs](https://github.com/ogienet/clofine-survey).
