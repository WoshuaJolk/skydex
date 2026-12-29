---
id: palomar-two-plate-vanishing-star-search-001
name: "95 dots seen on both 1950s Palomar plates and on no later plate"
batch_count: 95
short_description: "Of 95 'vanished stars' on 1950s Palomar plates, at least 54 are asteroids. Nine remain unexplained"
claim: "Null result with open cases. In about 21,000 square degrees, 95 sources lie within 1 arcsecond on both the red and the blue first-epoch Palomar plates (red magnitude 19.5 or brighter) and are blank on later plates. 54 match named asteroids, 1 is the known dwarf nova ATLAS22odc, 24 more lie near the ecliptic with no name found, 7 have a faint source there today and 9 have none. No vanished star is claimed."
claim_type: null-result
kind: vanished-star-search
uat:
- Sky surveys
- Photographic astrometry
- Asteroids
- Time domain astronomy
moving: false
status: candidate
discoverer: "Zesen Huang (@huangzesen)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: null
  figure: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- "USNO-B1.0 first-epoch pairs"
- "ATLAS22odc"
- "19 Fortuna"
summary_rows:
- label: Dots checked on plate scans
  value: "27,175"
  dim: "from 199,607 catalogue pairs with no later detection"
- label: Blank on later plates
  value: "95"
- label: Named asteroids
  value: "54"
  dim: "within 15 arcseconds, all within 20 degrees of the ecliptic"
- label: Near the ecliptic, no name found
  value: "24"
  dim: "about half of their lookups failed"
- label: Far from the ecliptic
  value: "7 with a faint source today, 9 with none"
- label: Main weakness
  value: "Six of the nine lookups for the unexplained cases failed, and the labels were made by an AI looking at images"
viewer_data:
  plot:
    made_from: {"file": "findings/code/palomar-two-plate-vanishing-star-search-001/plate-only-dots.csv", "x": "ecliptic_lat_deg", "y": ["red_mag"], "by": "group"}
    mode: "scatter"
    x_label: "Degrees from the ecliptic"
    y_label: "Red magnitude in the 1950s"
    invert_y: true
    series:
      - label: "Near the asteroid belt, no name found"
        style: points
        points:
          [[-10.9, 12.09], [9.7, 13.62], [1.5, 18.31], [-1.1, 18.38], [1.6, 18.46], [4.4, 18.56], [0.1, 18.59], [-4.5, 18.73],
           [-9.6, 18.74], [17.3, 18.77], [6.4, 18.98], [0.4, 19.01], [-7.2, 19.03], [18.3, 19.03], [-18.9, 19.07], [-7.3, 19.13],
           [4, 19.14], [-7.2, 19.2], [13.2, 19.31], [-3.1, 19.32], [-3.8, 19.34], [-10, 19.34], [-15.7, 19.4], [17.6, 19.5]]
      - label: "Named asteroid"
        style: points
        points:
          [[-0.2, 12.47], [-4, 15.15], [8.3, 16.55], [0, 16.67], [-3.9, 16.84], [-7.8, 16.94], [-5.4, 16.99], [0.2, 17.06],
           [-19.8, 17.1], [0.7, 17.15], [-8.1, 17.18], [-2.5, 17.49], [2.2, 17.6], [0.5, 17.63], [-4.1, 17.64], [-5.2, 17.67],
           [-3.2, 17.73], [5.3, 17.77], [-3.7, 17.79], [2.6, 17.81], [-2.4, 18.04], [2.9, 18.05], [-1.7, 18.06], [2.9, 18.17],
           [0.6, 18.17], [-1.4, 18.19], [-2.2, 18.29], [0.5, 18.31], [7.6, 18.33], [-2.7, 18.46], [-4.8, 18.5], [0, 18.53],
           [-2.6, 18.55], [-2.5, 18.58], [-3.3, 18.58], [1.7, 18.59], [3.4, 18.72], [-4.6, 18.78], [2.5, 18.85], [6.8, 18.86],
           [0.3, 18.87], [-0.1, 18.89], [-2.1, 18.95], [-3.6, 19.01], [-2.7, 19.02], [-5.8, 19.04], [5.2, 19.04], [-3.9, 19.16],
           [6.6, 19.19], [-0.8, 19.29], [-11.9, 19.31], [-4.1, 19.45], [7.3, 19.45], [3.1, 19.5]]
      - label: "Far from the belt, nothing there today"
        style: points
        points:
          [[61.1, 17.7], [31.7, 18.2], [22.9, 18.45], [24.5, 18.67], [36.3, 18.76], [75.3, 18.81], [23.3, 18.82], [43.2, 19.22],
           [36.9, 19.46]]
      - label: "Known dwarf nova"
        style: points
        points:
          [[-2.9, 17.78]]
      - label: "Far from the belt, faint source there today"
        style: points
        points:
          [[52.4, 19.12], [-20, 19.17], [-23.3, 19.27], [54.8, 19.27], [-30.7, 19.42], [33.8, 19.43], [57.3, 19.5]]
reproduce:
  command: null
  files:
    - path: findings/code/palomar-two-plate-vanishing-star-search-001/plate-only-dots.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "USNO-B1.0, Gaia DR3 and CatWISE2020 from IRSA; Pan-STARRS DR2 mean objects from MAST; Digitized Sky Survey scans from STScI; SkyBoT asteroid positions from IMCCE; AAVSO VSX. All read on 2026-12-23."
credit:
  observed_by: "Palomar Observatory Sky Survey; plates scanned for the Digitized Sky Survey (STScI) and measured for USNO-B1.0 (US Naval Observatory)"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  survey: "Palomar Observatory Sky Survey (first epoch) through USNO-B1.0 and the Digitized Sky Survey"
  release: "Public archive data"
  usage_rules: "Digitized Sky Survey images are copyrighted by their institutions, so none are shown. The table holds catalogue values and our own labels."
known_check:
  date: "2026-12-29"
  sources:
  - "Villarroel et al. 2020 (arXiv 1911.05068), the VASCO search, read 2026-12-23"
  - "Solano, Villarroel and Rodrigo 2022 (arXiv 2206.00907), read 2026-12-23"
  - "Hambly and Blair 2024 (arXiv 2402.00497) on flaws that look like single-plate transients, read 2026-12-23"
  - "Hayes 2026 (arXiv 2604.04810), an independent plate search, read 2026-12-23"
  - "SkyBoT for known asteroids and VSX for known variable stars, 2026-12-23. Many SkyBoT lookups failed"
  - "Skydex findings on vanished stars and plate dates, searched 2026-12-29"
  result: "Earlier searches relied mostly on dots seen on one red plate and set much stronger limits on vanished stars. On Skydex, bright-stars-gone-since-1900 covers brighter stars on older plates, and gavo-usnob-945-misdated-plates and dss-quick-v-southern-plate-dates treat wrong plate dates. We did not find these 95 sources listed together, and we did not check each one against the literature."
reported_to: "not yet"
---

## Plain-language summary

If a star vanished in the last 70 years, old photographs of the sky could show it. We found 95 dots that appear on two plates from the 1950s and on none taken later, but most turn out to be asteroids, and we cannot show that any star disappeared.

## Introduction

Earlier searches mostly used dots seen on a single red Palomar plate, where a flaw in the emulsion can pass for a star. We asked what is left when the same dot must also appear on the blue plate of the same field.

## Methods

We paired red and blue first-epoch entries of USNO-B1.0 that lie within 1 arcsecond, are at red magnitude 19.5 or brighter and have no later detection. We removed matches in Gaia and Pan-STARRS, glare and stars that had moved. An automatic test then checked that each dot is visible on both plate scans, and an AI labelled the 211 that were blank at the same spot later. The main controls were planted vanished stars (87% survived the catalogue cuts), ordinary stars (81% passed the image test) and asteroid positions computed for a wrong date.

## Results

| Group | Count |
|---|---|
| Named asteroids | 54 |
| Known dwarf nova (ATLAS22odc) | 1 |
| Within 20 degrees of the ecliptic, no name found | 24 |
| Farther away, faint source there today | 7 |
| Farther away, nothing there today | 9 |

An asteroid near its turning point barely moves for a while, so it can look like a star on both plates. The brightest case with a name, at red magnitude 12.5, is 19 Fortuna. The match became clear only after we moved the dates in the scan headers one day later: 42 of the 95 dots then fell within 5 arcseconds of a known asteroid, against none at 25 days (68 and 45 lookups succeeded).

## Discussion

The nine unexplained dots are candidates only. Faint outbursts, supernovae, high-latitude asteroids and rare plate flaws could all explain them, and the asteroid lookups failed for six of the nine. If all nine were real, fewer than about 1 star in 1.5 million vanished between the 1950s and the 1990s (95% confidence). That is far weaker than published limits. We added the image test after seeing 12 objects, and thought of the test for faint sources after seeing the data. One control failed: chance pairs are not spread evenly with distance, so we give no exact chance count. Repeating the failed lookups and inspecting the nine on the original plates would settle most of this.

AI agents (mainly Claude) did this analysis and drafted the entry. No astronomer has reviewed it. A longer write-up is at <https://explore.xhelio.ai/vanishing-stars/>.
