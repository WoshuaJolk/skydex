---
id: jwst-2025-2026-four-supernova-candidates
name: "Four JWST supernova candidates (AT 2026aqmq, AT 2025anfn, AT 2025anfo, AT 2025anfp)"
batch_count: 4
short_description: "Four likely exploding stars, found by comparing old and new Webb images of the same distant galaxies"
claim: "A search of public 2025-2026 JWST NIRCam images found four supernova candidates beside or in distant galaxies: AT 2026aqmq behind the lensing cluster MACS J1149.5+2223, and AT 2025anfn, AT 2025anfo and AT 2025anfp in GOODS-South. Each is a stationary point source seen in at least two filters and absent from earlier images; none has a spectrum."
claim_type: new discovery
kind: supernova
status: candidate
uat:
  - Supernovae
  - Transient sources
  - High-redshift galaxies
  - James Webb Space Telescope
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  fov_arcsec: 3
  scale_label: "3 arcsec wide (north up, east left)"
  cutouts:
    - src: findings/assets/jwst-2025-2026-four-supernova-candidates/at2026aqmq_before.webp
      label: "AT 2026aqmq before: JWST F150W, 2024-01-24"
    - src: findings/assets/jwst-2025-2026-four-supernova-candidates/at2026aqmq_after.webp
      label: "AT 2026aqmq after: JWST F150W, 2026-05-30"
    - src: findings/assets/jwst-2025-2026-four-supernova-candidates/at2025anfn_before.webp
      label: "AT 2025anfn before: JWST F150W, 2022-10-04"
    - src: findings/assets/jwst-2025-2026-four-supernova-candidates/at2025anfn_after.webp
      label: "AT 2025anfn after: JWST F150W, 2025-09-30"
    - src: findings/assets/jwst-2025-2026-four-supernova-candidates/at2025anfo_before.webp
      label: "AT 2025anfo before: JWST F150W, 2022-09-30"
    - src: findings/assets/jwst-2025-2026-four-supernova-candidates/at2025anfo_after.webp
      label: "AT 2025anfo after: JWST F150W, 2025-10-06"
    - src: findings/assets/jwst-2025-2026-four-supernova-candidates/at2025anfp_before.webp
      label: "AT 2025anfp before: JWST F150W, 2023-10-03"
    - src: findings/assets/jwst-2025-2026-four-supernova-candidates/at2025anfp_after.webp
      label: "AT 2025anfp after: JWST F150W, 2025-11-18"
coords:
  ra_deg: 177.4079676
  dec_deg: 22.413181
  epoch_mjd: 61190.4346
identifiers:
  - AT 2026aqmq
  - AT 2025anfn
  - AT 2025anfo
  - AT 2025anfp
  - "doi:10.5281/zenodo.25663977"
summary_rows:
  - label: candidates
    value: "4, each with an official AT name"
    dim: "Transient Name Server report 302507, 2026-12-26"
  - label: brightness
    value: "24.7 to 27.6 AB at first detection"
    dim: "earlier images reach 27.3 to 28.7 AB (3 sigma)"
  - label: fading
    value: "0.9 to 1.6 mag in 43 to 86 days"
    dim: "the three in GOODS-South; AT 2026aqmq was seen on one date"
  - label: search test
    value: "17 of 19 published JWST supernovae recovered"
    dim: "191 of 200 simulated sources recovered; no false detections in 155 square arcmin of same-day pairs"
reproduce:
  command: "python3 findings/code/jwst-2025-2026-four-supernova-candidates/verify.py"
  files:
    - path: findings/code/jwst-2025-2026-four-supernova-candidates/light_curves.csv
      label: The numbers in the chart
    - path: findings/code/jwst-2025-2026-four-supernova-candidates/catalog.csv
      label: "The four candidates: names, positions, first and last dates, hosts"
    - path: findings/code/jwst-2025-2026-four-supernova-candidates/photometry.csv
      label: "All 30 brightness measurements"
    - path: findings/code/jwst-2025-2026-four-supernova-candidates/verify.py
      label: "Checks the catalogue and chart against the measurements (standard library only)"
    - path: findings/code/jwst-2025-2026-four-supernova-candidates/make_stamps.py
      label: "Rebuilds the before and after images from the public JWST files"
  repo: null
  data_inputs: "Public JWST NIRCam mosaics from MAST, programs 1176, 1180, 4549, 6541, 6882, 7336, 8060 and 12577. Full report and search statistics: https://doi.org/10.5281/zenodo.25663977"
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope, NIRCam. Programs 1176 (PI R. Windhorst), 1180 (PI D. Eisenstein), 4549 (PI G. Rieke), 6882 (PI S. Fujimoto), 8060 and 12577 (PI E. Egami), and 6541 and 7336"
  measured_by: "Brian Jordan (@bcjordan), with AI tools for code, analysis and writing"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "JWST NIRCam archive"
  release: "Public MAST data available on 2026-12-26"
  usage_rules: "Public data. Please credit NASA, ESA, CSA, STScI and the observing programs."
known_check:
  date: "2026-12-31"
  sources:
    - "Transient Name Server (within 5 arcsec, 2026-12-26, just before reporting)"
    - "arXiv, OpenAlex and Zenodo (2026-12-26)"
    - "SIMBAD (within 5 arcsec, 2026-12-31)"
    - "Skydex findings (within 60 arcsec, 2026-12-31)"
  result: "No earlier report found for any of the four. SIMBAD lists galaxies but no star, quasar or active galaxy within 5 arcsec of any of them; an X-ray source 2.6 arcsec from AT 2025anfn belongs to a neighboring galaxy. Detections that the observing teams hold privately would not appear in these checks."
reported_to: "IAU TNS (Report 302507, 2026-12-26)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/jwst-2025-2026-four-supernova-candidates/light_curves.csv", "x": "days", "y": ["ab_mag"], "err": "error", "by": "object"}
    mode: "scatter"
    x_label: "Days since first detection"
    y_label: "Brightness (AB magnitude)"
    invert_y: true
    series:
      - label: "AT 2026aqmq (F150W)"
        style: points
        points:
          [[0, 25.75, 0.086]]
      - label: "AT 2025anfn (F356W)"
        style: points
        points:
          [[0.04, 25.281, 0.081], [0.16, 25.317, 0.063], [5.69, 25.447, 0.025], [48.49, 26.761, 0.113]]
      - label: "AT 2025anfo (F277W)"
        style: points
        points:
          [[0, 26.5, 0.056], [43.02, 26.828, 0.071], [86.05, 27.985, 0.159]]
      - label: "AT 2025anfp (F150W)"
        style: points
        points:
          [[0.05, 26.845, 0.054], [43.08, 27.759, 0.123]]
---

## Plain-language summary

Webb has photographed some patches of sky more than once, and in four places a new point of light appeared beside or inside a distant galaxy. They are probably exploding stars seen billions of years after the fact, though nobody has yet taken the spectra that would prove it.

## Introduction

JWST can see supernovae too faint and distant for most other telescopes, but they show up only when new images are compared with old ones. We compared public 2025-2026 NIRCam images with earlier or later visits to the same fields.

## Methods

We subtracted aligned image pairs and kept point sources that were seen in at least two filters and did not move between individual exposures, which rules out asteroids and cosmic rays. With the settings fixed before the search began, the method recovered 17 of 19 published JWST supernovae and 191 of 200 simulated ones, with no false detections in 155 square arcminutes of same-day pairs. An earlier version recovered only 14 of 19 and was revised once, before the search. The search covered 681 of 770 planned image pairs.

## Results

| Name | First detection | AB magnitude | Last seen empty | Possible host |
|---|---|---|---|---|
| AT 2026aqmq | 2026-05-30 | 25.75 ± 0.09 (F150W) | 2024-01-24, > 27.31 | [PCB2012] 2912, z = 1.013 |
| AT 2025anfn | 2025-09-30 | 24.74 ± 0.02 (F150W) | 2024-01-01, > 28.00 | CANDELS 19533, z about 0.81 (photometric) |
| AT 2025anfo | 2025-10-06 | 26.50 ± 0.06 (F277W) | 2023-11-28, > 27.99 | CANDELS 18229, z about 1.25-1.36 (photometric) |
| AT 2025anfp | 2025-11-18 | 27.57 ± 0.17 (F277W) | 2023-10-03, > 28.72 | z = 1.038 or 3.722 |

The three GOODS-South sources faded by 0.9 to 1.6 magnitudes over 43 to 86 days and by 2026-10-10 each was below 15% of its first F150W brightness. AT 2026aqmq lies near the northwest end of a galaxy behind the cluster, so the cluster probably magnifies it; we have not modeled by how much. The same search also found three transients that others had already reported.

## Discussion

AT 2026aqmq is the least certain, because it was seen on one date only. AT 2025anfp sits between two galaxies at very different distances, so its host is unknown. The same field is watched by a dedicated JWST transient program, whose team may have found some of these sources on its own. We left out three weaker or ambiguous candidates. A small group of corrupt pixels at the edge of the AT 2025anfo image is blanked. The other three have faded, so host redshifts can help but no longer a spectrum; a new image of AT 2026aqmq would show whether it is fading as a supernova should.
