---
id: lost-icy-28
name: "28 faint icy worlds, picked up again in Rubin's alerts"
batch_count: 28
short_description: "28 faint icy worlds had poorly known paths. Unnamed Rubin alerts from 2026 pin them down."
claim: "Unnamed public Rubin alerts from 2026 likely belong to 28 distant icy bodies that Rubin found in 2025, on three or four nights each, and tighten their orbits (candidate joins). DECam images from August 2024 show 2025 NQ190 where its new orbit puts it."
claim_type: recovery
kind: trans-Neptunian object recoveries
uat:
  - Trans-Neptunian objects
  - Kuiper belt objects
moving: true
discoverer: "Harvey Yorke (@yorkeccak), with help from Valyu and AI agents"
discovered_date: "2026-12-28"
viewer: solar-orbit
images:
  cutouts:
    - src: "findings/assets/lost-icy-28/nq190-2024-08-13.webp"
      label: "2025 NQ190, 13 August 2024, DECam r, two frames"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/lost-icy-28/nq190-2024-08-22.webp"
      label: "2025 NQ190, 22 August 2024, bright sky, only weakly seen (4.9 sigma)"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/lost-icy-28/nq190-2024-08-25.webp"
      label: "2025 NQ190, 25 August 2024, DECam r, two frames"
      crosshair: [0.5, 0.5]
  crosshair: false
  fov_arcsec: 24.5
  figure: "findings/assets/lost-icy-28/figure.webp"
  figure_caption: "Grey: orbits allowed by the 2025 positions. Blue: with the 2026 alerts. Right: 2025 NQ190 in August 2024."
coords:
  ra_deg: 326.971507
  dec_deg: -20.426595
  epoch_mjd: 60535.067156
identifiers: ["2025 NQ190", "2025 OF343", "2025 NP191", "2025 OU342", "2025 NB551", "2025 OV343", "2025 ON697", "2025 NZ561", "2025 ML399", "2025 OS737", "2025 OL343", "2025 OJ737", "2025 NB552", "2025 OC737", "2025 MA402", "2025 OA737", "2025 OC345", "2025 NE561", "2025 OR737", "2025 MH397", "2025 NG551", "2025 OE344", "2025 NH549", "2025 NN497", "2025 OE736", "2025 NY546", "2025 NU547", "2025 NT546"]
summary_rows:
  - label: Bodies
    value: "28 of 225 tried"
    dim: "An empty search means nothing. Most Rubin visits send no alert."
  - label: Expected false joins
    value: "under 0.05"
    dim: "Among the 28 together, from alerts placed at random spots"
  - label: 2025 NQ190
    value: "47.8 au on average"
    dim: "Closest 41.8 au. Seen on three nights in 2024 (27 sigma together)."
  - label: Most distant
    value: "2025 OF343, 115 au"
    dim: "113.9 to 116.3 au. Rests on Rubin's alerts alone."
viewer_data:
  orbits_file: "findings/code/lost-icy-28/catalog.csv"
  obs_jd: 2460535.567
  el:
    a: 47.8490
    e: 0.126994
    i: 16.39710
    node: 345.23332
    peri: 340.09924
    M0: 357.97542
    n: 0.0029797920
    epoch: 2460878.5
reproduce:
  command: "python3 findings/code/lost-icy-28/refit.py"
  files:
    - path: findings/code/lost-icy-28/refit.py
      label: "Refits all 28 orbits offline and prints the table"
    - path: findings/code/lost-icy-28/catalog.csv
      label: "Orbits before and after, with every test result"
    - path: findings/code/lost-icy-28/positions.csv
      label: "Rubin's 2025 positions and the 90 alerts used, with the errors used in the fit"
  data_inputs: "Positions from the Minor Planet Center (station X05). Alerts from the public ALeRCE copy, to 26 December 2026."
credit:
  observed_by: "NSF-DOE Vera C. Rubin Observatory discovered all 28 bodies and made every detection used in the orbits. The 2024 images are from DECam on the Blanco telescope at Cerro Tololo, program 2024A-755342 (PI Shen)."
  measured_by: "Rubin Observatory (alert and 2025 positions). Joins, orbits and the 2024 image test: Harvey Yorke, with AI agents."
  found_by: "The bodies: Rubin Observatory. The joins: Harvey Yorke. The approach follows G. Cerati, E. Alfaro, A. Sibilev, A. Le Calloch, D. Jimenez Alba and nnnvs, who traced many other Rubin bodies first."
data:
  survey: "Rubin public alerts through the ALeRCE broker, Minor Planet Center, DECam through the NOIRLab Astro Data Archive"
  release: "Alerts of 24 October 2025 to 26 December 2026"
  usage_rules: "Public data only. The alerts are Rubin's to report."
known_check:
  date: "2026-12-28"
  sources: ["Minor Planet Center", "Skydex pull requests since 1 December 2026", "GitHub", "Cerati (arXiv:2611.38833)", "Lists by Alfaro and Sibilev (rubin.community 13100)", "Jimenez Alba (rubin-fink-146-tno-recoveries)"]
  result: "None of the 28 joins was on these lists. A. Le Calloch's list from a search of the whole sky is private and may hold some or many of them. We do not claim to be first."
reported_to: "not yet"
---

## Plain-language summary

In 2025 the Rubin Observatory in Chile found many small icy worlds in the far Solar System, most of them beyond Neptune. It watched some for two months or less, too short to know their paths. Rubin seems to have caught 28 of them again in 2026 without putting a name to them. Joining those sightings shows where they are going.

## Introduction

Rubin publishes an alert whenever something on the sky changes. An alert stays unnamed when no known orbit points to it. Others have already traced many Rubin bodies this way, so we set out to look at bodies missing from their public lists.

## Methods

For 225 bodies we worked out every place the 2025 positions allow, then looked there for unnamed alerts of the right brightness that fit one orbit. The list and rules were fixed first. Where we could, we kept one night back and predicted it. The same search found 20 of 20 bodies already traced by Cerati. On 54,000 shifted patches of sky it found nothing.

## Results

The 90 alerts fit 28 bodies, on three or four nights each. For 12 of them the 2025 positions set no upper limit on the average distance. The kept night showed the body for 21 of the 28. We then checked every orbit with separate code, dropping each night in turn, and all 28 held. Eight other matches turned out to be known already and are left out.

**2025 NQ190** had an outside test. DECam images from August 2024 show it on three nights, about 0.1″ from the prediction. The 2025 positions alone left an error of about 90″.

| Body | Average distance before, au | Average distance now, au | Closest, au | Nights | Night kept back | Chance of a false match |
|---|---|---|---|---:|---|---|
| 2025 NQ190 | 47.3 to 65.3 | **47.8** (47.8 to 47.9) | 41.8 | 3 | no alert | under 1 in a million |
| 2025 OF343 | 76.7 to no limit | **115.1** (113.9 to 116.3) | 39.7 | 3 | no alert | under 1 in a million |
| 2025 NP191 | 75.2 to 112.7 | **95.6** (95.1 to 96.0) | 35.1 | 4 | seen, 0.1″ off | under 1 in a million |
| 2025 OU342 | 75.8 to 146.0 | **94.4** (94.3 to 94.6) | 24.7 | 3 | seen, under 0.1″ off | 1 in 70,000 |
| 2025 NB551 | 55.8 to no limit | **64.4** (64.1 to 64.7) | 35.3 | 3 | seen, 1.9″ off | 1 in 60,000 |
| 2025 OV343 | 54.9 to 71.9 | **59.1** (59.0 to 59.2) | 36.5 | 3 | seen, 3.5″ off | under 1 in a million |
| 2025 ON697 | 45.8 to 137.8 | **55.4** (55.2 to 55.5) | 31.2 | 3 | seen, 1.9″ off | 1 in 200,000 |
| 2025 NZ561 | 48.1 to 61.6 | **48.3** (48.2 to 48.4) | 38.1 | 3 | seen, 0.2″ off | 1 in 500,000 |
| 2025 ML399 | 46.3 to 56.1 | **47.2** (47.0 to 47.3) | 36.8 | 3 | no alert | under 1 in a million |
| 2025 OS737 | 47.1 to no limit | **46.3** (46.3 to 46.3) | 41.0 | 4 | seen, 0.1″ off | under 1 in a million |
| 2025 OL343 | 45.1 to no limit | **46.0** (46.0 to 46.0) | 41.5 | 4 | seen, 0.2″ off | under 1 in a million |
| 2025 OJ737 | 42.5 to 98.8 | **45.6** (45.6 to 45.6) | 42.2 | 4 | seen, 0.6″ off | under 1 in a million |
| 2025 NB552 | 43.6 to no limit | **44.2** (44.2 to 44.3) | 37.9 | 4 | seen, 0.1″ off | under 1 in a million |
| 2025 OC737 | 42.6 to 66.3 | **43.9** (43.9 to 43.9) | 41.0 | 3 | seen, 3.8″ off | 1 in 400,000 |
| 2025 MA402 | 43.6 to 51.5 | **43.8** (43.8 to 43.9) | 42.0 | 3 | no alert | under 1 in a million |
| 2025 OA737 | 43.6 to no limit | **43.8** (43.8 to 43.8) | 40.9 | 3 | seen, 0.1″ off | 1 in 30,000 |
| 2025 OC345 | 43.6 to no limit | **43.7** (43.7 to 43.8) | 39.7 | 3 | no alert | under 1 in a million |
| 2025 NE561 | 42.6 to 51.4 | **43.7** (43.6 to 43.7) | 38.5 | 3 | seen, 0.3″ off | 1 in 600,000 |
| 2025 OR737 | 44.6 to no limit | **43.5** (43.5 to 43.6) | 37.0 | 4 | seen, 0.9″ off | under 1 in a million |
| 2025 MH397 | 44.5 to no limit | **43.3** (43.3 to 43.4) | 42.7 | 3 | no alert | under 1 in a million |
| 2025 NG551 | 42.7 to no limit | **43.1** (43.1 to 43.1) | 42.1 | 3 | seen, 1.1″ off | 1 in 10,000 |
| 2025 OE344 | 40.9 to no limit | **41.3** (41.2 to 41.3) | 36.0 | 3 | seen, 0.3″ off | 1 in 40,000 |
| 2025 NH549 | 38.8 to no limit | **39.5** (39.4 to 39.5) | 37.0 | 3 | seen, 0.2″ off | 1 in 9,000 |
| 2025 NN497 | 32.3 to 57.0 | **39.3** (39.1 to 39.5) | 29.6 | 3 | seen, 0.1″ off | 1 in 4,000 |
| 2025 OE736 | 36.9 to 47.3 | **37.9** (37.9 to 37.9) | 37.4 | 3 | seen, 8.9″ off | 1 in 30,000 |
| 2025 NY546 | 35.6 to 47.5 | **36.5** (36.5 to 36.5) | 31.1 | 3 | no alert | under 1 in a million |
| 2025 NU547 | 36.0 to 40.6 | **36.4** (36.3 to 36.5) | 30.5 | 3 | seen, 0.1″ off | 1 in 400,000 |
| 2025 NT546 | 29.8 to 99.1 | **30.1** (30.1 to 30.2) | 28.9 | 3 | seen, 0.1″ off | 1 in 100,000 |

*Ranges are 95%. "No limit" means the 2025 positions allowed any size. "Chance" is for one body and the alerts found in the search. It is worked out from how crowded the alerts are and is on the hopeful side. Our separate check gives a looser figure, under 0.05 false joins among all 28. "No alert" does not count against a body. Where the kept night missed by more than 1″, the prediction itself was uncertain by 3 to 7″.*

![Orbit ranges before and after, and 2025 NQ190 in August 2024](findings/assets/lost-icy-28/figure.webp)

## Discussion

These are likely joins, not confirmed orbits, and the Minor Planet Center has not accepted them. Rubin made every detection behind the orbits, and the alerts are Rubin's to report. We planned the outside image test for eight bodies. Seven failed our checks with artificial objects or empty sky, so only 2025 NQ190 was tested.

Another 37 bodies match alerts on just two nights. We expect 0.1 to 0.3 false matches among them, so we do not list them. The same kind of search also supports orbits for 2025 NH561 and 2025 NX560, which we are handling separately.

New Rubin observations in 2027 will settle most of these joins.
