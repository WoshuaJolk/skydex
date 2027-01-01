---
id: lost-icy-28
name: "28 faint icy worlds, picked up again in Rubin's alerts, plus ten more"
batch_count: 38
short_description: "28 faint icy worlds, picked up again in Rubin's alerts. Ten more rest on fewer alerts and older pictures."
claim: "Unnamed public Rubin alerts from 2026 likely belong to 28 distant icy bodies that Rubin found in 2025, on three or four nights each, and tighten their orbits (candidate joins). DECam images from 2021 to 2025 show ten of the 28 where the new orbits put them. Ten more bodies likely match alerts on two nights each, and two separate analyses see them in older DECam images at the places foretold."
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
  figure_caption: "Grey: orbits allowed by the 2025 positions. Blue: with the 2026 alerts. Right: ten more bodies, and all 20 in older pictures."
coords:
  ra_deg: 326.971507
  dec_deg: -20.426595
  epoch_mjd: 60535.067156
identifiers: ["2025 NQ190", "2025 OF343", "2025 NP191", "2025 OU342", "2025 NB551", "2025 OV343", "2025 ON697", "2025 NZ561", "2025 ML399", "2025 OS737", "2025 OL343", "2025 OJ737", "2025 NB552", "2025 OC737", "2025 MA402", "2025 OA737", "2025 OC345", "2025 NE561", "2025 OR737", "2025 MH397", "2025 NG551", "2025 OE344", "2025 NH549", "2025 NN497", "2025 OE736", "2025 NY546", "2025 NU547", "2025 NT546", "2025 OQ697", "2025 NF190", "2025 NH559", "2025 OB742", "2025 NN189", "2025 OF344", "2025 NL551", "2025 NE191", "2025 OS736", "2025 NS558"]
summary_rows:
  - label: Bodies
    value: "28 of 225 tried"
    dim: "An empty search means nothing. Most Rubin visits send no alert."
  - label: Expected false joins
    value: "under 0.05"
    dim: "Among the 28 together, from alerts placed at random spots"
  - label: Seen in older pictures
    value: "10 of 28"
    dim: "DECam, 2021 to 2025. Six gave no verdict and twelve were not tried."
  - label: Ten more bodies
    value: "two alert nights each"
    dim: "All ten seen in older pictures by two separate analyses. Listed apart."
  - label: Most distant
    value: "2025 OF343, 115 au"
    dim: "113.9 to 116.3 au. Its picture test gave no verdict."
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
      label: "Refits the 28 and the ten offline, then 19 with their picture positions, and prints the tables"
    - path: findings/code/lost-icy-28/table.md
      label: "The full tables of the 28 and the ten, easy to read"
    - path: findings/code/lost-icy-28/catalog.csv
      label: "Orbits before and after, with every test result"
    - path: findings/code/lost-icy-28/positions.csv
      label: "Rubin's 2025 positions and the 110 alerts used, with the errors used in the fit"
    - path: findings/code/lost-icy-28/pictures.csv
      label: "The 78 positions measured in older DECam pictures"
  data_inputs: "Positions from the Minor Planet Center (station X05). Alerts from the public ALeRCE copy, to 26 December 2026."
credit:
  observed_by: "NSF-DOE Vera C. Rubin Observatory discovered all 38 bodies and made every detection used in the orbits. The older images are from DECam on the Blanco telescope at Cerro Tololo, programs 2024B-893855 (Brout), 2023A-237157 (Clocchiatti, Luhman, Shen), 2019A-0308 (DellAntonio), 2019A-0305 (Drlica-Wagner), 2023B-809270, 2025A-587063 (Kleyna), 2024B-763968 (Narayan, Rest, Nugent, Brout), 2014B-0404 (Schlegel), 2024A-755342 (Shen), 2021B-0332 (Sheppard), 2019A-0337 (Trilling). Leaders as named in the image headers."
  measured_by: "Rubin Observatory (alert and 2025 positions). Joins, orbits and the positions in older images: Harvey Yorke, with AI agents."
  found_by: "The bodies: Rubin Observatory. The joins: Harvey Yorke. The approach follows G. Cerati, E. Alfaro, A. Sibilev, A. Le Calloch, D. Jimenez Alba and nnnvs, who traced many other Rubin bodies first."
data:
  survey: "Rubin public alerts through the ALeRCE broker, Minor Planet Center, DECam through the NOIRLab Astro Data Archive"
  release: "Alerts of 24 October 2025 to 26 December 2026"
  usage_rules: "Public data only. The alerts are Rubin's to report."
known_check:
  date: "2027-01-01"
  sources: ["Minor Planet Center", "Skydex pull requests since 1 December 2026", "GitHub", "Cerati (arXiv:2611.38833)", "Lists by Alfaro and Sibilev (rubin.community 13100)", "Jimenez Alba (rubin-fink-146-tno-recoveries)"]
  result: "None of the 28 joins was on these lists on 28 December, and none of the ten on 29 December. On 1 January 2027 the Minor Planet Center still held only Rubin's 2025 positions for all 38. A. Le Calloch's list from a search of the whole sky is private and may hold some or many of them. We do not claim to be first."
reported_to: "not yet"
---

## Plain-language summary

In 2025 the Rubin Observatory found many small icy worlds in the far Solar System, but watched some too briefly to know their paths. Rubin seems to have caught 28 of them again in 2026 without naming them, and ten also turn up in older pictures from another telescope. Ten more were caught on only two nights, but older pictures show them too.

## Introduction

Rubin sends an alert whenever something on the sky changes. An alert stays unnamed when no known orbit points to it. Others have traced many Rubin bodies this way, so we looked for ones missing from their public lists.

## Methods

For 225 bodies we searched every place the 2025 positions allow for unnamed alerts that fit one orbit. The same search found 20 of 20 bodies already traced by Cerati, and nothing on 54,000 shifted patches of sky. We then predicted where the 28 should be in older DECam pictures. Our first picture test failed its own checks for seven of eight bodies. We built a second and fixed its rules before looking.

## Results

The 90 alerts fit 28 bodies ([full tables](https://github.com/macrogrants/skydex/blob/main/findings/code/lost-icy-28/table.md)). Nine bodies passed the second test's checks, and all nine were seen. With 2025 NQ190 from the first test, that makes ten.

Average distance in au, 95% ranges:

| 2025 | With alerts | Plus pictures | Years | Signal |
|---|---|---|---|---:|
| NQ190 | 47.84 to 47.86 | not refitted | 2024 | 27σ |
| NP191 | 95.11 to 96.01 | 95.85 to 95.92 | 2021-2024 | 18σ |
| OU342 | 94.25 to 94.55 | 94.33 to 94.39 | 2024 | 18σ |
| OS737 | 46.26 to 46.33 | 46.31 to 46.32 | 2021-2024 | 9σ |
| OL343 | 45.96 to 46.01 | 45.96 to 45.99 | 2024-2025 | 7σ |
| OJ737 | 45.55 to 45.58 | 45.56 to 45.58 | 2021-2024 | 9σ |
| OC737 | 43.91 to 43.94 | 43.91 to 43.91 | 2021-2024 | 15σ |
| OC345 | 43.72 to 43.77 | 43.74 to 43.75 | 2021-2025 | 12σ |
| OR737 | 43.48 to 43.62 | 43.53 to 43.55 | 2023-2024 | 9σ |
| MH397 | 43.26 to 43.38 | 43.27 to 43.30 | 2024 | 20σ |

![Orbits and older pictures](findings/assets/lost-icy-28/figure.webp)

A second AI agent measured the nine again, blind and with its own code. It picked all nine real tracks, passed none of 36 decoys, and found no fixed source or known asteroid under a frame that counted. 2025 NQ190 rests on the first test alone, so it has no new orbit.

### Ten more bodies

The search also matched 37 bodies to alerts on only two nights. That alone is thin, so we looked for them in older DECam pictures, with the same rules. Twelve passed the checks, and all were seen. A second AI agent tested the twelve blind and agrees on ten. These ten are seen in older pictures at the places foretold, by two separate analyses. Both analyses expect about 0.05 false among twelve.

| 2025 | With alerts | Plus pictures | Years | Signal |
|---|---|---|---|---:|
| OQ697 | 59.61 to 65.36 | 61.94 to 62.22 | 2023-2024 | 12σ |
| NF190 | 53.36 to 54.10 | 53.69 to 53.72 | 2023 | 8σ |
| NH559 | 46.68 to 47.30 | 47.28 to 47.36 | 2024 | 10σ |
| OB742 | 45.30 to 46.51 | 45.73 to 45.75 | 2024 | 14σ |
| NN189 | 45.08 to 45.52 | 45.22 to 45.24 | 2024 | 20σ |
| OF344 | 44.66 to 45.34 | 44.71 to 44.73 | 2024 | 10σ |
| NL551 | 43.25 to 43.86 | 43.40 to 43.45 | 2024 | 16σ |
| NE191 | 42.93 to 43.03 | 42.96 to 42.97 | 2023 | 10σ |
| OS736 | 41.06 to 41.41 | 41.07 to 41.08 | 2024 | 17σ |
| NS558 | 36.28 to 36.30 | 36.29 to 36.30 | 2023-2025 | 13σ |

NF190 is seen in two frames only, and NE191 clearly on two nights. The first analysis scored OB742 twice, the repeat ordered after the first score was known. The second passed it first time. The positions are the first analysis's, and the second agrees within 0.42″.

2025 OG345 and 2025 OU736 were seen by one analysis. A second found the same dots, but its own safety test did not allow a verdict, so they are not counted. Of the other 25, 13 had pictures too shallow and 12 could not be tried. None was looked for and missed.

## Discussion

These are likely joins, not confirmed orbits. The Minor Planet Center has not accepted them, and the alerts are Rubin's to report. Among the 28, two need care. OS737 has one strong night, with weaker support on two. MH397 is on one track over three nights, but 1.7 to 1.9 times brighter than predicted.

For six more the picture test gave no verdict, and twelve were not tried. 2025 NH561 and NX560 are handled separately.

## Corrections

1 January 2027. Nine more of the 28 are seen in older pictures. The page had tested only 2025 NQ190. Added ten bodies with two nights of alerts. The orbits of the 28 from alerts are unchanged. The full table is now attached.
