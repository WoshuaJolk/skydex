---
id: 2016-ys-gaia-precovery
name: 'Asteroid 2016 YS in Gaia data ten days before its discovery'
short_description: Gaia recorded the small near-Earth asteroid 2016 YS three times, 10 days before anyone knew it existed
claim: 'Three onboard detections that Gaia DR4 lists as an unmatched moving object (group -4163249197, 9 December 2016) are the near-Earth asteroid 2016 YS. An orbit from ground positions alone, all taken 10 to 19 days later, puts it within 0.9 arcsec of all three. Adding them cuts the error of the orbit''s size (its semi-major axis) about 30-fold.'
claim_type: precovery
kind: near-Earth asteroid
uat:
- Near-Earth objects
- Apollo group
- Astrometry
moving: true
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-28'
viewer: solar-orbit
images:
  cutout: null
  survey: auto
coords:
  ra_deg: 22.836548
  dec_deg: 28.729963
  epoch_mjd: 57731.18328
identifiers:
- 2016 YS
- Gaia DR4 onboard_sso_af_detection, unmatched group -4163249197
summary_rows:
- label: Gaia detections
  value: 3 in 6.0 hours, 9 December 2016
  dim: G 20.7, 20.5 and 20.3
- label: Before the first ground position
  value: 10.0 days
  dim: ground arc 9.1 days, with Gaia 19.1
- label: Distance from Gaia
  value: 9.30 to 9.12 million km
  dim: 0.06 au
- label: Offset from the predicted place
  value: at most 0.9 arcsec along, 0.13 arcsec across
  dim: predicted errors 4 to 9 and 0.10 to 0.22 arcsec
- label: Semi-major axis on 23 December 2016
  value: 2.47599 ± 0.00004 au
  dim: ground only ± 0.0006 to 0.0013
viewer_data:
  el:
    a: 2.475995
    e: 0.604622
    i: 2.94505
    node: 274.674853
    peri: 192.243978
    M0: 356.968668
    n: 0.25297601
    epoch: 2457745.5
  obs_jd:
  - 2457731.68328
  - 2457731.75736
  - 2457731.93350
  - 2457741.72396
  - 2457750.80463
reproduce:
  command: 'cd findings/code/2016-ys-gaia-precovery/ && uv run --with numpy,scipy python fit.py'
  files:
  - path: findings/code/2016-ys-gaia-precovery/README.md
    label: What each file is
  - path: findings/code/2016-ys-gaia-precovery/fit.py
    label: Orbit from the ground positions, prediction for Gaia, joint orbit (offline)
  - path: findings/code/2016-ys-gaia-precovery/positions.csv
    label: 123 ground positions and 3 Gaia positions, with the place of the observer
  - path: findings/code/2016-ys-gaia-precovery/bodies.csv
    label: Positions of the Sun, planets and Moon, from JPL DE440s
  - path: findings/code/2016-ys-gaia-precovery/numbers.json
    label: Quoted numbers
  - path: findings/code/2016-ys-gaia-precovery/forecast.py
    label: Close approach of 2040 (needs JPL's planet file)
  repo: null
  data_inputs: Gaia DR4 table onboard_sso_af_detection; observations of 2016 YS from the Minor Planet Center
credit:
  observed_by: ESA Gaia (DPAC); 19 ground stations reporting to the Minor Planet Center; discovery by the Mt. Lemmon Survey (G96)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents. Known asteroids were found among Gaia's unmatched detections before us by GoodBadBitcoin (@GoodBadBitcoin), Raymond Flanagan and ClaireBookworm.
data:
  survey: Gaia DR4; Minor Planet Center
  release: Gaia DR4 onboard detections of Solar System objects; MPC observations and orbit of 2016 YS as served on 2026-12-28
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). Observations: IAU Minor Planet Center and the contributing stations. Planet positions: JPL DE440s (Park et al. 2021).'
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main branch and pull requests, searched for the asteroid, the group number and the Gaia table
  - Raymond Flanagan's list of forty known asteroids (Zenodo 25143870, 13 December 2026), ClaireBookworm/sci-publications (GitHub), and local copies of 22 public Gaia DR4 repositories
  - Hrishikesh Waikar's note on near-Earth asteroids in Gaia's onboard log (Zenodo 25179740, 14 December 2026), which does not list its objects
  - ADS full text, arXiv, Zenodo, GitHub code search
  - Minor Planet Center observation list of 2016 YS (no Gaia position in it)
  result: 'No report of 2016 YS in Gaia data found. The Skydex entry gaia-dr4-unmatched-sso-identified covers groups with four or more detections. This group has three.'
reported_to: not yet
---

## Plain-language summary
On 9 December 2016 Gaia recorded a faint moving point three times in six hours. It was the small asteroid 2016 YS, which the Mt. Lemmon Survey discovered ten days later. Nobody had matched the two before, as far as we could find.

## Introduction
Gaia DR4 lists 2,549 groups of onboard detections that matched no known asteroid. GoodBadBitcoin (Skydex entry gaia-dr4-unmatched-sso-identified) and Raymond Flanagan (Zenodo 25143870) have already found dozens of known asteroids among them. ClaireBookworm (GitHub, sci-publications record 0267e540, 3 December 2026) did the same for a related Gaia list and found that most of its groups are probably faint fixed stars, falsely linked. Hrishikesh Waikar (Zenodo 25179740, 14 December 2026) reports candidate detections of 214 near-Earth and related asteroids in Gaia's full onboard log. The note does not list them, but it covers near-Earth asteroids brighter than absolute magnitude 22, and 2016 YS is fainter (25.1). We add one identification. It improves an orbit that rests on nine days of data.

## Methods
We fitted an orbit to 117 of the 123 ground positions (19 to 28 December 2016) with the pull of the Sun, planets and Moon. The other six lie more than 1.5 arcsec from the fit. This fit did not use Gaia. We then compared its prediction with Gaia's three positions, for three choices of weights.

## Results
| Quantity | Value |
|---|---|
| Gaia minus prediction, total | 0.5 to 0.9 arcsec |
| In the poorly predicted direction (east-west) | up to 0.9 arcsec, expected error 4 to 9 |
| In the well predicted direction | 0.01 to 0.13 arcsec, expected error 0.10 to 0.22 |
| Semi-major axis, ground only | 2.476 ± 0.0006 to 0.0013 au |
| Semi-major axis, with Gaia | 2.47599 ± 0.00002 to 0.00004 au |

These values hold for 23 December 2016. The asteroid passed the Earth at 0.010 au that day, which changed its orbit; the Minor Planet Center now gives 2.452 au.

The asteroid was 9.3 to 9.1 million km from Gaia and crossed 382 arcsec of sky in six hours. With Gaia, its next close approach to the Earth, in late January 2040, is at 0.032 to 0.034 au. From the ground positions alone it was 0.017 to 0.069 au (both one-sigma ranges).

## Ruled out
| Idea | Why not |
|---|---|
| An unrelated object nearby | All three positions agree, so the motion agrees too. |
| Already reported | The Minor Planet Center's list has no Gaia position, and starts on 19 December 2016. |

## Discussion
These are Gaia's approximate onboard positions, not its precise measurements. We assumed an error of 0.1 arcsec per axis. In another field, 95% of 3,415 such positions of similarly faint stars lie within 0.16 arcsec of the catalogue. We ignored sunlight forces on the asteroid. The positions have not been sent to the Minor Planet Center.
