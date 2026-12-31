---
id: slow-mover-near-saturn-september-2021
name: Unlisted slow mover near Saturn, probably a Centaur, seen on two nights in September 2021
short_description: A faint object 10 to 15 times as far out as Earth, seen on two nights only and still without an orbit
claim: Added-up images from the Blanco 4-metre telescope show an object of about magnitude 25.2 on the nights of 5th and
  9th September 2021, with signal-to-noise 12.5 and 15.2. Its motion puts it about 10 to 15 au from the Sun, so it is probably
  a Centaur. Two nights are not enough for an orbit. It matches no known object in the lists I checked.
claim_type: archival candidate
status: candidate
kind: Centaur candidate
uat:
- Centaur group
- Small Solar System bodies
- Astrometry
moving: true
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-30'
viewer: sky-cutout
images:
  cutouts:
  - src: findings/assets/slow-mover-near-saturn-september-2021/2021-09-05-following.webp
    label: Night of 5th Sep 2021 · 52 exposures, following it
  - src: findings/assets/slow-mover-near-saturn-september-2021/2021-09-05-still.webp
    label: Same exposures, not following it
  - src: findings/assets/slow-mover-near-saturn-september-2021/2021-09-09-following.webp
    label: Night of 9th Sep 2021 · 40 exposures, following it
  - src: findings/assets/slow-mover-near-saturn-september-2021/2021-09-09-still.webp
    label: Same exposures, not following it
  crosshair: false
  fov_arcsec: 20
  survey: auto
  blink_surveys: []
  scale_label: 20 arcsec across · N up, E left · ring marks its place
coords:
  ra_deg: 308.993888
  dec_deg: -17.996319
  epoch_mjd: 59463.04217
summary_rows:
- label: seen
  value: 2 nights, 4 days apart
  dim: nights of 5th and 9th September 2021, six positions
- label: distance from the Sun
  value: about 10 to 15 au
  dim: from the motion and the Earth’s turning; no orbit yet
- label: brightness
  value: about magnitude 25.2 (VR)
  dim: roughly 4 to 10 km across if it is dark
- label: signal-to-noise
  value: 12.5 and 15.2
  dim: seen in each third of both nights
reproduce:
  command: python3 findings/code/slow-mover-near-saturn-september-2021/orbit_range.py findings/code/slow-mover-near-saturn-september-2021/positions.csv
  files:
  - path: findings/code/slow-mover-near-saturn-september-2021/orbit_range.py
    label: Tests which distances from the Sun fit the positions
  - path: findings/code/slow-mover-near-saturn-september-2021/positions.csv
    label: The six positions, with errors and magnitudes
  data_inputs: Blanco DECam VR images of the DECam Ecliptic Exploration Project (DEEP), proposal 2019A-0337, from the NOIRLab
    Astro Data Archive; Gaia DR3
credit:
  observed_by: The DECam Ecliptic Exploration Project (DEEP), NOIRLab proposal 2019A-0337
  measured_by: Paul Friend, with analysis by Claude (Anthropic)
  found_by: Paul Friend, with analysis by Claude (Anthropic), in a stacked search of public images for moons of Saturn
data:
  survey: Blanco DECam (DEEP)
  release: public images from the NOIRLab Astro Data Archive
  usage_rules: Public archive data. Credit the DEEP team, Cerro Tololo Inter-American Observatory and NOIRLab.
known_check:
  date: '2026-12-31'
  sources:
  - Minor Planet Center MPChecker, to magnitude 27 (30th December 2026)
  - IMCCE SkyBoT, 6 arcmin round both places (31st December 2026)
  - MPC Isolated Tracklet File, near the path (file of 26th December 2026)
  - Skydex repository (31st December 2026)
  - Minor Planet Mailing List archive, recent posts about Centaurs and DECam (31st December 2026)
  result: No match. The nearest known objects in SkyBoT are 249 and 187 arcsec away on the two nights, both main-belt asteroids.
reported_to: not yet
---

## Plain-language summary

This is a faint, slow-moving object that turned up beside Saturn while I was looking for moons. It moves too fast past Saturn to be one. Its motion suggests it's 10 to 15 times as far from the Sun as the Earth is, which would make it a Centaur, an icy body between Jupiter and Neptune.

I've only got it on two nights, so it has no orbit and could easily be lost. I'm posting the positions so that anyone with other pictures can look for it.

## Methods

The pictures are from the Dark Energy Camera on the Blanco 4-metre telescope in Chile, taken by the DEEP team. I calibrated them against Gaia DR3, removed the stars, added the exposures together along possible paths, and paired moving dots between the two nights. I then split each night into three and measured the object in each part.

## Results

| Mid-time (UTC) | RA (deg) | Dec (deg) | Error (arcsec) | Magnitude (VR) |
|---|---|---|---|---|
| 6th September 2021, 00:13 | 308.995464 | -17.996146 | 0.050 | 25.5 |
| 6th September 2021, 01:00 | 308.993888 | -17.996319 | 0.050 | 25.9 |
| 6th September 2021, 01:42 | 308.992458 | -17.996492 | 0.050 | 25.2 |
| 10th September 2021, 00:18 | 308.813467 | -18.015431 | 0.050 | 25.6 |
| 10th September 2021, 00:51 | 308.812424 | -18.015547 | 0.050 | 25.8 |
| 10th September 2021, 01:23 | 308.811446 | -18.015621 | 0.050 | 25.9 |

- **It's real:** it shows in every third of both nights when the exposures follow it, and disappears when they don't.
- **It's one object:** the speed within each night agrees with the motion between them, and 60 scrambled tries gave no comparable pair.
- **Distance:** the best fit is about 12 au from the Sun. The size and shape of the orbit are open.

## Where I've looked for more

I checked public listings from Blanco, CFHT, Gemini, ESO and Subaru's Hyper Suprime-Cam for April to December 2021, and tested deep Blanco, CFHT and Subaru pointings from 2017 to 2023. None is a good bet:

- Three Blanco exposures late on 6th September 2021 are too shallow to show it.
- CFHT's long run beside Saturn on 9th July 2021 misses it by about 0.1 degrees.
- DEEP's 2019 pictures of this area miss it by several degrees.

I haven't seen private data, or anything from Magellan or Keck. If you have pictures near these places from mid-2021, a third night would help a great deal.

## Discussion

The DEEP team may already know about this object, and I can't see every report the Minor Planet Center holds. If somebody had it first, that comes first and I'll correct this page. I haven't submitted any positions to the Center.

## Acknowledgements

Thank you to the DEEP team, Cerro Tololo and NOIRLab for taking these pictures and making them public. This page uses IMCCE's SkyBoT service.
