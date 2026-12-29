---
parent: poss1-blue-plate-timestamp-audit
id: asteroid-timing-of-disputed-clocks
title: "Asteroids settle eight disputed clock times on blue Palomar plates"
kind: follow-up
author: "Anthony Keen (@Ktell123)"
date: 2026-12-29
summary: "Asteroid positions on POSS-I blue plates settle eight of twelve cases where the archive and Palomar catalogue clocks differ by 1 to 8 hours. On 19 plates where both sources agree, measured times match the corrected records to within about a minute."
evidence:
  - label: Disputed clocks
    value: "8 of 12 settled by asteroids: 25 hits at the supported time, 0 at the other"
  - label: Agreeing plates
    value: "19 plates, 75 of 79 asteroids found at the corrected time, 0 one day off"
  - label: Clock offset
    value: "Median +0.07 min, scatter 0.39 min (19 agreeing plates)"
  - label: Null test
    value: "6 chance hits at 864 shifted positions"
images:
  cutouts:
    - src: findings/followups/poss1-blue-plate-timestamp-audit/assets/asteroid-timing-of-disputed-clocks/O1199_archive.webp
      label: "O1199 · asteroid 47143 at the archive time, 10:31 UT"
    - src: findings/followups/poss1-blue-plate-timestamp-audit/assets/asteroid-timing-of-disputed-clocks/O1199_catalogue.webp
      label: "O1199 · empty sky at the catalogue time, 09:31 UT"
  fov_arcsec: 120
  scale_label: '30"'
  crosshair: true
  figure: findings/followups/poss1-blue-plate-timestamp-audit/assets/asteroid-timing-of-disputed-clocks/disputed_cutouts.jpg
  figure_caption: "One asteroid per disputed plate at both candidate times. Red marks a detection. Each panel is 90 arcsec wide."
reproduce:
  command: python3 findings/followups/poss1-blue-plate-timestamp-audit/code/asteroid-timing-of-disputed-clocks/asteroid_timing.py
  files:
    - path: findings/followups/poss1-blue-plate-timestamp-audit/code/asteroid-timing-of-disputed-clocks/asteroid_timing.py
      label: Recompute results, rebuild the selection, or re-measure any plate
    - path: findings/followups/poss1-blue-plate-timestamp-audit/code/asteroid-timing-of-disputed-clocks/plates.csv
      label: Candidate and recommended start times for 32 plates
    - path: findings/followups/poss1-blue-plate-timestamp-audit/code/asteroid-timing-of-disputed-clocks/asteroid_measurements.csv
      label: Measurements for every asteroid and candidate time
    - path: findings/followups/poss1-blue-plate-timestamp-audit/code/asteroid-timing-of-disputed-clocks/clock_offsets.csv
      label: Clock offset for each measured plate
    - path: findings/followups/poss1-blue-plate-timestamp-audit/code/asteroid-timing-of-disputed-clocks/README.md
      label: Selection rules, search passes and measurement steps
  data_inputs: "STScI DSS poss1_blue cutouts, STScI SurveyPlateListLatest.csv, VizieR VI/25/nposs, IMCCE SkyBoT, JPL Horizons, Gaia DR3, Caltech Palomar observing log volume 2"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/poss1-blue-plate-timestamp-audit/code/asteroid-timing-of-disputed-clocks/clock_offsets.csv", "x": "year", "y": ["offset_min"], "by": "group"}
    mode: "scatter"
    x_label: "Year of exposure"
    y_label: "Asteroid time minus recorded time (minutes)"
    series:
      - label: "disputed"
        style: points
        points:
          [[1954.676, -0.11], [1953.767, -0.41], [1955.227, -0.55], [1951.531, -0.74], [1954.413, 0.08], [1956.271, 0.04], [1953.862, -1.06], [1954.233, 0.33]]
      - label: "one day early"
        style: points
        points:
          [[1954.178, 0.02], [1955.287, 0.21], [1955.287, 0.07], [1954.501, 0.24], [1954.52, -1.09], [1951.093, -0.28], [1956.189, 0.15], [1954.249, 0.29],
           [1954.679, -0.58], [1955.86, -0.19], [1950.219, 0.59], [1951.912, -0.14], [1951.008, -0.01], [1950.528, 0.24]]
      - label: "correct day"
        style: points
        points:
          [[1949.893, -0.42], [1953.931, 0.12], [1957.32, 0.07], [1953.123, 0.11], [1954.005, -0.57]]
---

## Findings

We used known asteroids to test the blue-plate times in [@krisengeman's audit](https://skydex.org/poss1-blue-plate-timestamp-audit). On twelve publicly served plates, the decoded archive clock and the Palomar catalogue (VizieR VI/25) differ by 1 to 8 hours. We placed both clocks on the corrected UT date and looked for numbered asteroids at each predicted position.

Asteroids settle eight of the twelve. Four favour the archive and four favour the catalogue. In every case the supported time fits within about a minute.

| Plate | Region | Recommended start (UT) | Source | Asteroids (catalogue / archive of scored) |
|---|---|---|---|---|
| O1595 | XO617 | 1956-04-09 06:29 | catalogue | 6 / 0 of 6 |
| O1079 | XO498 | 1954-06-01 04:30 | catalogue | 5 / 0 of 6 |
| O1011 | XO787 | 1954-03-27 05:20 | catalogue | 2 / 0 of 2 |
| O289 | XO394 | 1951-07-14 09:15 | catalogue | 2 / 0 of 5 |
| O846 | XO118 | 1953-10-08 12:01 | archive | 0 / 4 of 4 |
| O1199 | XO827 | 1954-09-05 10:31 | archive | 0 / 3 of 3 |
| O894 | XO780 | 1953-11-12 11:19 | archive | 0 / 2 of 2 |
| O1368 | XO175 | 1955-03-25 09:08 | archive | 0 / 1 of 1 |
| O866 | XO032 | 1953-10-14 11:17 | archive | metadata only |
| O596 | XO079 | 1952-09-16 07:28 | archive | metadata only |
| O263 | XO388 | 1951-07-05 05:55 | archive | metadata only |
| O1425 | XO098 | 1955-05-17 06:56 | catalogue | metadata only |

## Why the clocks disagree

On all twelve plates, the archive clock lies within about 6 minutes of the time implied by the catalogue's start hour angle on the date the archive lists. That time is wrong whenever the date or the hour angle is wrong.

- O1079, O1011 and O1425 are listed under the wrong date, shifting their archive clocks by about 4, 8 and 4 hours. The catalogue clock matches the handwritten hour angle on the corrected date ([O1079](https://authors.library.caltech.edu/records/yq9hz-y6423/files/volume_2.pdf?download=1#page=69), [O1011](https://authors.library.caltech.edu/records/yq9hz-y6423/files/volume_2.pdf?download=1#page=57), [O1425](https://authors.library.caltech.edu/records/yq9hz-y6423/files/volume_2.pdf?download=1#page=136)).
- For O1595, the [handwritten log](https://authors.library.caltech.edu/records/yq9hz-y6423/files/volume_2.pdf?download=1#page=165) gives hour angle 22:35, or 1h 25m east. The catalogue records 1h 25m west, and the archive clock follows that error.
- For O289, the recorded hour angle 1h 53m west would put the exposure during the red exposure E290. The measured time implies 0h 53m west.
- Where the archive wins, the catalogue start appears to be mistyped. Several of those catalogue starts also overlap another exposure from the same night.

## Clock accuracy on agreeing plates

We drew 20 plates near the ecliptic where both clocks agree within a minute. Nineteen had usable asteroids, 14 of them listed one day early and 5 listed on the correct day. All 19 support the corrected date. The median offset of the asteroid positions is +0.07 minutes, with every plate between -1.09 and +0.59 minutes.

## Checks and limits

Each prediction was also tested 90 arcsec away in four directions, which gave 6 chance hits in 864 tries. The first search, fixed in advance, used asteroids brighter than V = 17 and settled O1595 and O1199. We then added fainter searches with a tighter 1.5 arcsec match, each written down before its images were fetched. The results for O289 and O1368 come from the last, exploratory search. O1368 has a single asteroid, which agrees with the [handwritten hour angle](https://authors.library.caltech.edu/records/yq9hz-y6423/files/volume_2.pdf?download=1#page=125). The four metadata-only times remain untested in the images because no suitable asteroid fell on those plates.
