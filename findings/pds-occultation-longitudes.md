---
id: pds-occultation-longitudes
name: Longitude signs disagree for 2,400 asteroid occultation timings in NASA’s PDS
short_description: For 1,640 timings the star falls below the horizon. The earlier longitudes resolve all 1,640 cases.
claim: In 8,950 uniquely matched disappearance and reappearance records, PDS v4.0 gives an eastern longitude for every one of the 2,400 records placed between 0° and 100° west in v3.0. No other longitude signs reverse.
claim_type: audit
kind: asteroid occultation archive audit
uat:
- Asteroid occultation
- Astrometry
- Catalogs
moving: false
discoverer: Wentao Li (@VictorLiwentao)
github:
- VictorLiwentao
discovered_date: '2026-12-29'
viewer: figure
images:
  cutout: findings/assets/pds-occultation-longitudes/main.webp
  cutout_label: The same 2,400 timing records with the longitude signs in two releases. Orange indicates that the star was more than 5° below the horizon. Each point represents a timing record. Several can share a site.
  crosshair: false
  figure: findings/assets/pds-occultation-longitudes/detail.webp
  figure_caption: Five Apophis observations. The projected separation between star and asteroid at the reported midpoint drops from thousands of kilometres to under 1.7 km after reversing longitude. Left labels are event and observer numbers
    in v4.
summary_rows:
- label: Matched timings
  value: 8,950
- label: Longitude conflicts
  value: 2,400
- label: Distinct events affected
  value: 1,226
- label: Below −5° after the change
  value: 0 of 1,640
reproduce:
  command: python3 -B findings/code/pds-occultation-longitudes/verify.py
  data_inputs: Station geometry and cross-release matching from three PDS versions. The supplement contains the matched flags, reduced audit, JPL Horizons samples and archive queries.
  files:
  - path: findings/code/pds-occultation-longitudes/README.md
    label: Methods, source links and full replay
  - path: findings/code/pds-occultation-longitudes/verify.py
    label: Offline checks
  - path: findings/code/pds-occultation-longitudes/figures.py
    label: Recreate the two panels
  - path: findings/code/pds-occultation-longitudes/geography.csv
    label: State boundary test for 6,404 records with postal codes
  - path: findings/code/pds-occultation-longitudes/flags.csv
    label: Rows for review with both longitude values
  - path: findings/code/pds-occultation-longitudes/checks.csv
    label: Apophis positions in the plane of the sky
  - path: findings/code/pds-occultation-longitudes/pdsrun.py
    label: Reconstruct both time tolerances
  - path: findings/code/pds-occultation-longitudes/archive.py
    label: archive.py
  - path: findings/code/pds-occultation-longitudes/audit1.csv
    label: audit1.csv
  - path: findings/code/pds-occultation-longitudes/audit2.csv
    label: audit2.csv
  - path: findings/code/pds-occultation-longitudes/compare.py
    label: compare.py
  - path: findings/code/pds-occultation-longitudes/design.py
    label: design.py
  - path: findings/code/pds-occultation-longitudes/event.py
    label: event.py
  - path: findings/code/pds-occultation-longitudes/geography.py
    label: geography.py
  - path: findings/code/pds-occultation-longitudes/inputs.json
    label: inputs.json
  - path: findings/code/pds-occultation-longitudes/observer.json
    label: observer.json
  - path: findings/code/pds-occultation-longitudes/pair.py
    label: pair.py
  - path: findings/code/pds-occultation-longitudes/replay.py
    label: replay.py
  - path: findings/code/pds-occultation-longitudes/split.py
    label: split.py
  - path: findings/code/pds-occultation-longitudes/survey.py
    label: survey.py
credit:
  observed_by: Occultation observers worldwide, compiled by Herald and colleagues for the NASA Planetary Data System.
  measured_by: Wentao Li. Station geometry and cross-release matching from three PDS versions.
  found_by: Wentao Li, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: PDS Small Bodies Occultations and JPL Horizons
  release: Asteroid Occultations v4.0 (March 2024 table), v3.0 and v2.0.
  usage_rules: Public NASA PDS and JPL products. Derived tables and selected ephemeris samples with source links in the supplement.
known_check:
  date: '2026-12-29'
  sources:
  - PDS Small Bodies Node v2.0, v3.0 and v4.0
  - PDS XML labels
  - JPL Horizons
  - Skydex
  result: Version-specific comparison of existing observations. Earlier releases provide the signed longitudes. Prior reporting of the issue has not been ruled out.
reported_to: not yet
---

## Plain-language summary

When an asteroid passes in front of a star, observers time the disappearance and reappearance. For 1,640 of the matched timings, the latest table we tested puts the observer where the star was well below the horizon. Restoring the older longitude sign brings every one of those stars back above the −5° test threshold.

## Introduction

An observer's location determines which part of the asteroid's silhouette the timing measures. The [archive team](https://sbnarchive.psi.edu/pds4/non_mission/smallbodiesoccultations_V4_0/document/bundle_description.txt) already warned about rare historical sign errors near Greenwich. We first checked [the NASA PDS archive](https://sbn.psi.edu/pds/resource/occ.html) while testing the geometry of observations of asteroid 99942 Apophis. Five timings put the star below the horizon. We then checked the entire asteroid table.

## Methods

We compared [v4.0](https://doi.org/10.26033/ap0g-wf63) with [v3.0](https://doi.org/10.26033/t5sa-v018) using the asteroid, date, event code, disappearance time and the absolute latitude and longitude. This let us match records without assuming which hemisphere was correct. We required one match in each direction.

We calculated the star's altitude at disappearance using the listed coordinates and sidereal time. We also queried JPL Horizons for Apophis from both possible locations at each of the five suspect midpoints.

## Results

Of 18,403 usable timings, 8,950 have unique matches. Every v3 longitude between 0° and 100° west in this subset appears east in v4. The 2,400 conflicts span 1,226 events. No other matched longitude reverses sign. In [v2.0](https://doi.org/10.26033/1jy4-f864), 1,871 of 1,873 comparable records support the western sign.

A separate state-boundary test supports reversal in 1,527 of 1,564 conflicts with US-style postal codes. It flags another 1,126 records lacking a unique v3 match. Two-letter codes can be ambiguous. We keep these warnings separate.

A horizon check alone would miss at least 643 conflicts where the star still appears above the horizon. For the five Apophis examples, reversing longitude reduces the projected separation at mid-event from over 4,500 km to under 1.7 km.

## Discussion

The pattern is consistent with a sign lost in formatting. We have not identified where the change occurred. The archive versions share observations. The residuals can exceed the size of Apophis, so the comparison cannot validate individual chords. Check station logs before using a replacement coordinate. We have no evidence that a published asteroid orbit used these values.
