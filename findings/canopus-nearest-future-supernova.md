---
id: canopus-nearest-future-supernova
name: "Canopus, the likeliest next supernova near Earth"
short_description: "Canopus, the night sky's second-brightest star, is the likeliest nearest supernova of the next 10 million years"
claim: "Forecast. Following 2,406 massive or luminous stars and the Sun forward through the Milky Way, Canopus has a 49% chance of being the nearest core-collapse supernova to the Sun in the next 10 million years, and Spica 25%. If Canopus explodes, it should do so in about 1.1 million years (68% range 0.4 to 1.5) at about 113 parsecs (102 to 129). Its mass, about 9.5 Suns, is close to the minimum for exploding, so it may become a white dwarf instead. Explosions of white dwarfs, merged stars and stars not yet born are not counted."
claim_type: prediction
status: candidate
kind: supernova-progenitor-candidate
uat:
- Core-collapse supernovae
- Massive stars
- Solar neighborhood
- Stellar kinematics
- Late stellar evolution
moving: false
discoverer: "Vedant Badoni (@divenire05)"
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: null
  fov_arcsec: 600
  survey: auto
  figure: findings/assets/canopus-nearest-future-supernova/paths.webp
  figure_caption: "Distance of each star from the Sun until it explodes (star symbol). Crosses are 68% ranges."
coords:
  ra_deg: 95.987958
  dec_deg: -52.695661
  epoch_mjd: null
identifiers:
- Canopus (Alpha Carinae, HR 2326, HD 45348, HIP 30438)
- Spica (Alpha Virginis, HIP 65474)
summary_rows:
- label: chance of being the nearest
  value: "49%"
  dim: "next 10 million years; Spica 25%, no other star above 7%"
- label: when
  value: "in about 1.1 million years"
  dim: "68% range 0.4 to 1.5 million"
- label: distance then
  value: "370 light-years"
  dim: "68% range 333 to 420; 309 today"
- label: chance it explodes at all
  value: "84%"
  dim: "about 9.5 Suns, close to the minimum for exploding"
- label: chance of any listed star exploding within 163 light-years
  value: "about 0.1%"
  dim: "in 10 million years"
viewer_data: {}
reproduce:
  command: python3 findings/code/canopus-nearest-future-supernova/simulate.py
  files:
  - path: findings/code/canopus-nearest-future-supernova/README.md
    label: What each file is, and the choices that matter
  - path: findings/code/canopus-nearest-future-supernova/forecast.csv
    label: When and where each of 427 stars should explode
  - path: findings/code/canopus-nearest-future-supernova/simulate.py
    label: The simulation, with the measured values used for the leading stars
  - path: findings/code/canopus-nearest-future-supernova/output.txt
    label: What simulate.py, the stress tests and the count of quiet spots print
  - path: findings/code/canopus-nearest-future-supernova/galaxy.py
    label: Path of a star and the Sun through the Milky Way
  - path: findings/code/canopus-nearest-future-supernova/3_stress_tests.py
    label: Repeats it with one assumption changed at a time
  - path: findings/code/canopus-nearest-future-supernova/run.sh
    label: Runs everything from the public archives
  repo: null
  data_inputs: Hipparcos, Gaia DR4, public speed catalogues and the Ekström et al. 2012 star models, all public
credit:
  observed_by: ESA Hipparcos and ESA Gaia, and the authors of the published masses and speeds listed in the README
  measured_by: Vedant Badoni with Claude (Anthropic)
  found_by: Vedant Badoni with Claude (Anthropic), which wrote and ran the search
data:
  survey: Hipparcos and Gaia
  release: Hipparcos new reduction; Gaia DR4
  usage_rules: Public archive data. This work uses data from the ESA mission Gaia, processed by the Gaia DPAC, and VizieR tables.
known_check:
  date: '2026-12-27'
  sources:
  - Quintana (2026), arXiv 2607.07068, census of hot stars that will explode
  - Waisberg and Katz (2026), arXiv 2603.17011, on Nunki as the closest candidate today
  - Beech (2011), on Betelgeuse and IK Pegasi
  - arXiv, OpenAlex, GitHub and general web search
  - All entries of Skydex on 27 December 2026
  result: "Lists of the closest candidates today exist, and the future of single stars has been worked out. No forecast following all the nearby candidates to the place where they explode was found."
reported_to: not yet
---

## Plain-language summary

Canopus, the second-brightest star in the night sky, is the star most likely to give Earth its nearest supernova of the next 10 million years. It should go off about 370 light-years away, too far to be lethal but bright enough to be seen in daylight.

## Introduction

Earlier work asked which star that will explode is closest today. In 2026, [Nunki](https://arxiv.org/abs/2603.17011) was named, 225 light-years away, and a [census of hot stars](https://arxiv.org/abs/2607.07068) listed six candidates within 125 parsecs. But stars drift hundreds of light-years while they wait. We asked which will be closest when it explodes. The census left out cooler stars, and Canopus is one.

## Methods

We took 2,406 massive or luminous stars from Hipparcos and Gaia DR4. Temperature and brightness, compared with [standard star models](https://arxiv.org/abs/1110.5049), gave each star's mass and remaining life. We then moved the stars and the Sun through a model of the Milky Way 2,000 times, varying every measurement within its error. Stars explode above about [8.5 Suns](https://arxiv.org/abs/0809.0403), give or take one.

## Results

| Star | Light-years now | Explodes in (million years) | Light-years then | Chance it is nearest |
| :--- | :--- | :--- | :--- | :--- |
| Canopus | 309 | 1.1 (0.4 to 1.5) | 370 (333 to 420) | 49% |
| Spica | 250 | 5.6 (4.4 to 7.5) | 429 (360 to 525) | 25% |
| Beta-1 Scorpii | 404 | 7.5 (5.2 to 10.9) | 511 (419 to 651) | 7% |
| Antares | 554 | 0.4 (0.1 to 0.7) | 551 (476 to 663) | 1% |
| Betelgeuse | 652 | 0.4 (0.05 to 0.7) | 679 (587 to 803) | under 1% |

Ranges are 68%. The usual lethal distance is [about 65 light-years](https://arxiv.org/abs/2301.05757), or [160 for rare X-ray-bright explosions](https://arxiv.org/abs/2210.11622). We find a 0.1% chance of a listed star exploding within 163 light-years in 10 million years. Weaker effects have been proposed out to [about 326](https://arxiv.org/abs/1605.04926), where the chance is 16%. The Sun sits in a quiet spot: only 5% of places within 1,300 light-years should see fewer explosions that close.

## Discussion

Canopus is the weak point. [Published masses](https://arxiv.org/abs/2109.07153) run from 9.3 to 9.8 Suns, give or take 1.4 to 1.8, near the limit for exploding, and it could end as a white dwarf instead. If stars below 10.5 Suns don't explode, Spica takes over. Canopus stayed first in all our other tests, including a second Galaxy model and other star models.

White dwarf explosions, mergers and stars not yet born are not counted, and neither is mass passed between close pairs such as Spica. A better distance and mass for Canopus would test this forecast best.

## Corrections

None yet.
