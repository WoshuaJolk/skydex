---
id: quick-v-plate-timestamp-corrections
name: "Corrected times for 10 Palomar Quick-V plates"
batch_count: 10
short_description: "Asteroids reveal wrong dates and times on Palomar sky photographs from the 1980s"
claim: "Thirteen of 613 Pal-QV plates break the survey's plate-number sequence or carry a placeholder time. Known asteroids support corrected mid-exposure times for nine of them (40 of 45 asteroids matched, none at the recorded times) and provisionally for a tenth."
claim_type: correction
kind: correction
hunt: misdated-historical-images
uat:
  - Astronomy databases
  - Photographic astrometry
  - Sky surveys
moving: false
discoverer: "Anthony Keen (@Ktell123)"
discovered_date: "2026-12-29"
status: candidate
viewer: data-plot
images:
  cutouts:
    - src: findings/assets/quick-v-plate-timestamp-corrections/N483_corrected.webp
      label: "N483 · asteroid 377 at the corrected time, 1982-12-17 09:22 UT"
    - src: findings/assets/quick-v-plate-timestamp-corrections/N483_recorded.webp
      label: "N483 · empty sky at the recorded time, 1982-11-17 09:22 UT"
  fov_arcsec: 121
  scale_label: '30"'
  crosshair: true
identifiers:
  - Pal-QV ST187
  - Pal-QV ST267
  - Pal-QV ST357
  - Pal-QV ST781
  - Pal-QV ST789
  - Pal-QV ST147
  - Pal-QV ST276
  - Pal-QV ST298
  - Pal-QV ST924
  - Pal-QV ST144
summary_rows:
  - label: Corrections
    value: "9 confirmed by asteroids, 1 provisional"
  - label: Asteroid matches
    value: "40 of 45 at the corrected times, 0 of 39 at the alternatives"
  - label: Control plates
    value: "28 of 29 asteroids at the recorded time, 0 of 29 one day later"
  - label: Null tests
    value: "1 of 203 on neighbouring nights, 0 of 1,436 at shifted positions"
  - label: Suspect labels
    value: "N466 and N240 match their recorded times; their plate numbers look wrong"
reproduce:
  command: python3 findings/code/quick-v-plate-timestamp-corrections/quickv_audit.py
  files:
    - path: findings/code/quick-v-plate-timestamp-corrections/quickv_audit.py
      label: Recompute results, rerun the screen or re-measure one plate
    - path: findings/code/quick-v-plate-timestamp-corrections/corrections.csv
      label: Correction table with recorded and corrected times
    - path: findings/code/quick-v-plate-timestamp-corrections/tested_plates.csv
      label: Candidate times and asteroid counts for 23 plates
    - path: findings/code/quick-v-plate-timestamp-corrections/asteroid_measurements.csv
      label: Measurements for every asteroid and candidate time
    - path: findings/code/quick-v-plate-timestamp-corrections/all_plates.csv
      label: Status of all 613 Pal-QV plates
    - path: findings/code/quick-v-plate-timestamp-corrections/n558_n269_search.csv
      label: Exploratory date search for N558 and N269
    - path: findings/code/quick-v-plate-timestamp-corrections/hits_by_plate.csv
      label: Asteroid hits per corrected plate
    - path: findings/code/quick-v-plate-timestamp-corrections/README.md
      label: Screening, search and measurement rules
  data_inputs: "STScI SurveyPlateListLatest.csv (read 2026-12-28), DSS quickv cutouts from dss_search, IMCCE SkyBoT, JPL Horizons (observer 675), Gaia DR3"
credit:
  observed_by: "Palomar Observatory Quick-V survey for the Hubble Guide Star Catalog, digitized by STScI"
  measured_by: "Anthony Keen, with an AI coding agent"
  found_by: "Anthony Keen, with an AI coding agent"
data:
  survey: "Digitized Sky Survey, Palomar Quick-V (Pal-QV)"
  release: "STScI SurveyPlateListLatest.csv as served on 2026-12-28; DSS v3 quickv cutouts retrieved 2026-12-29"
  usage_rules: "Cutouts from the Digitized Sky Survey, produced at STScI under U.S. Government grant NAG W-2166. Pal-QV copyright STScI."
known_check:
  date: "2026-12-29"
  sources:
    - https://skydex.org/llms.txt
    - https://skydex.org/hunts/misdated-historical-images
    - https://skydex.org/poss2-plate-dates-and-times
    - https://github.com/profjsb/blinddate
    - https://arxiv.org/abs/2611.02371
    - https://doi.org/10.5281/zenodo.24623030
    - "arXiv, OpenAlex, Zenodo and GitHub searches for Quick-V and Pal-QV"
  result: "No earlier correction of Pal-QV times found. Color Blind Date++ sampled POSS-I E and UK Schmidt plates, dss-precovery can search Quick-V without correcting its times, and other Skydex entries only use Quick-V cutouts. NASA ADS was not searched."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/quick-v-plate-timestamp-corrections/hits_by_plate.csv", "x": "plate_number", "y": ["corrected", "other"]}
    mode: "scatter"
    x_label: "Plate number (ST)"
    y_label: "Asteroids found"
    series:
      - label: "At the corrected time"
        style: points
        points:
          [[144, 1], [147, 5], [187, 2], [267, 3], [276, 5], [298, 5], [357, 5], [781, 5],
           [789, 5], [924, 5]]
      - label: "At the recorded or alternative time"
        style: points
        points:
          [[144, 0], [147, 0], [187, 0], [267, 0], [276, 0], [298, 0], [357, 0], [781, 0],
           [789, 0], [924, 0]]
---

## Plain-language summary

Ten photographs from the 1980s Palomar Quick-V survey, which helped guide the Hubble Space Telescope, have wrong dates or times in their archive records. Asteroids visible on the plates pin down the actual exposure times to within about two minutes.

## Introduction

The 613 Pal-QV plates are numbered ST31 to ST935 in the order they were taken, usually 28 minutes apart. A plate that falls outside this sequence therefore points to a mistyped or misplaced timestamp.

## Methods

We screened the STScI plate list for out-of-sequence plates, disagreeing date columns, unusual hour angles and placeholders, and fixed one candidate correction per suspect before the asteroid searches. For each candidate time we compared JPL Horizons positions of up to five numbered asteroids brighter than V 18.5 with sources in 8 arcmin DSS cutouts, scoring a match within 3 arcsec. The same scoring was repeated on six control plates, on six neighbouring nights and at 1,436 shifted positions.

## Results

| Region | Plate | Recorded (UT) | Corrected (UT) | Asteroid matches |
|---|---|---|---|---|
| N571 | ST187 | 1982-06-25 06:30 | 1982-07-25 06:30 | 2/5 |
| N345 | ST267 | 1982-11-18 04:56 | 1982-10-18 04:56 | 3/5 |
| N483 | ST357 | 1982-11-17 09:22 | 1982-12-17 09:22 | 5/5 |
| N255 | ST781 | 1984-01-08 11:28 | 1983-11-07 11:30 | 5/5 |
| N315 | ST789 | 1983-11-07 11:30 | 1984-01-08 11:28 | 5/5 |
| N562 | ST147 | 1982-06-24 09:03 | 1982-06-24 05:03 | 5/5 |
| N299 | ST276 | 1982-10-18 13:09 | 1982-10-18 09:09 | 5/5 |
| N463 | ST298 | 1982-10-21 09:24 | 1982-10-21 05:24 | 5/5 |
| N488 | ST924 | 1985-01-18 06:37 | 1985-01-18 08:37 | 5/5 |
| N453 | ST144 | 1952-08-22 05:53 | 1982-06-23 09:34 (provisional) | 1/1 |

Three plates carry the wrong month, two have swapped timestamps, and four are off by two or four hours. None of the 39 asteroids tested at the alternative times on the suspect plates was found. Measured mid-exposures on these nine plates lie within 1.5 minutes of the corrected times, and we assign each an uncertainty of 2 minutes. N453 carries a 1952 placeholder, and its single asteroid match gives 1982-06-23 09:34 ± 3 minutes.

## Discussion

These look like isolated transcription errors, although the three identical +4 hour offsets in 1982 may share a cause. N460, N183 and N569 also break the sequence but lack a usable asteroid, and N558 and N269 show none of the asteroids expected at their recorded times, so their true dates remain open. Most remaining plates were checked through their metadata only, and the original Quick-V observing log would provide the independent check this audit still lacks.
