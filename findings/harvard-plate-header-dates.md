---
id: harvard-plate-header-dates
name: Seven Harvard plate scans have FITS dates off by 200 to 20,000 days
short_description: One photograph carries a 1990 date. Its handwritten jacket and the DASCH catalog agree on April 1935.
claim: Seven GAVO FITS products disagree with the DASCH plate catalog by 200 to 20,000 days. In every case the handwritten jacket supports the catalog year.
claim_type: audit
kind: archival photographic plate timing audit
uat:
- Photographic astrometry
- Catalogs
moving: false
discoverer: Wentao Li (@VictorLiwentao)
github:
- VictorLiwentao
discovered_date: '2026-12-29'
viewer: figure
hunt: misdated-historical-images
images:
  cutout: findings/assets/harvard-plate-header-dates/main.webp
  cutout_label: Two Harvard plates of the same field taken about 12 minutes apart on 12 December 1920 UTC. The dates shown are the years stored in the two FITS headers. The second is wrong. Registered DASCH scans via GAVO, north up, east left,
    about 7.5° wide.
  crosshair: false
  figure: findings/assets/harvard-plate-header-dates/detail.webp
  figure_caption: Handwritten Harvard plate jackets for MC27709 and MF07380, with the dates in the corresponding FITS headers. The observing night of 11 December extends into 12 December UTC. Harvard College Observatory, DASCH and GAVO.
summary_rows:
- label: Matched plates
  value: 106,844
- label: Selected discrepancies
  value: '50'
- label: FITS dates contradicted by jackets
  value: '7'
- label: Largest date offset
  value: 20,000 days
reproduce:
  command: python3 -B findings/code/harvard-plate-header-dates/verify.py
  data_inputs: Comparison of plate identifiers, observing epochs and FITS headers with visual checks of seven jackets. Includes GAVO queries, product hashes and 91 scan measurements.
  files:
  - path: findings/code/harvard-plate-header-dates/README.md
    label: Methods, source links and full replay
  - path: findings/code/harvard-plate-header-dates/verify.py
    label: Offline checks
  - path: findings/code/harvard-plate-header-dates/figures.py
    label: Recreate the two panels
  - path: findings/code/harvard-plate-header-dates/plates.csv
    label: Timing comparison and checksums for 91 FITS products
  - path: findings/code/harvard-plate-header-dates/jackets.csv
    label: Handwritten observing nights and years
  - path: findings/code/harvard-plate-header-dates/inputs.csv
    label: Jackets, TAP queries and comparison list
  - path: findings/code/harvard-plate-header-dates/correlate.py
    label: correlate.py
  - path: findings/code/harvard-plate-header-dates/design.py
    label: design.py
  - path: findings/code/harvard-plate-header-dates/fetch.py
    label: fetch.py
  - path: findings/code/harvard-plate-header-dates/inspectplates.py
    label: inspectplates.py
  - path: findings/code/harvard-plate-header-dates/sample.py
    label: sample.py
credit:
  observed_by: Harvard College Observatory plate series. DASCH digitization and GAVO distribution.
  measured_by: Wentao Li. Comparison of plate identifiers, observing epochs and FITS headers with visual checks of seven jackets.
  found_by: Wentao Li, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: DASCH, WFPDB and GAVO
  release: GAVO dasch.plates, wfpdb.main, fits-16 images and plate jackets, December 2026.
  usage_rules: Public GAVO archive products. Two registered plate fields and two cropped jacket photographs credited to Harvard and DASCH.
known_check:
  date: '2026-12-29'
  sources:
  - GAVO DASCH and WFPDB
  - DASCH plate jackets
  - Skydex Harvard plate date and FA timing reports
  result: None of the seven plate IDs occurs in the 2,933-plate correction list. The FA series is separate. Archive staff may already know individual discrepancies.
reported_to: not yet
---

## Plain-language summary

Two glass plates taken less than twelve minutes apart have image headers that put them eleven years apart. A handwritten date on the second plate's jacket places it in December 1920. A search through the Harvard collection found six more scans where the year in the image file disagrees with both the jacket and the plate catalog.

## Introduction

An astronomer looking for a past outburst or an asteroid can select the right plate in a catalog and still assign it to the wrong year by reading the file header. The question here is which date travels with the downloaded image.

[James Guillochon's earlier work](https://skydex.org/harvard-plate-dates-and-times) identifies 2,933 other plates. [Michael Coughlin's study](https://skydex.org/harvard-fa-plate-times-1949-1954) concerns the FA series.

## Methods

We linked 106,844 records from the Wide-Field Plate Database and the Digitized Sky at Harvard project by series and plate number. Of these, 55,166 agree within 1.5° in pointing and one minute in exposure duration. We saw clusters of offsets in multiples of 100 days. We selected 50 plates whose estimated midpoints differ by such an offset to within three minutes.

We read DATE-OBS from the first image extension of the [GAVO](https://dc.g-vo.org/) 16-fold reduced scans and compared the seven discrepant years with original jacket photographs.

## Results

The seven header offsets range from 200 to 20,000 days in absolute value. The jacket of [MC27709](https://dc.g-vo.org/dasch/q/getprod/qp/jacket/mc27709) says 6–7 April 1935. The [image](https://dc.g-vo.org/dasch/q/getprod/qp/fits-16/mc27709) says 8 January 1990.

All 24 WFPDB epochs from MF07368 through MF07391 are 4,000 days late relative to DASCH. Only MF07380 and MF07391 retain that displacement in the images. None of 40 available neighboring scans shows a whole-day shift.

## Discussion

For these files the catalog years agree with the surviving physical labels. Use the plate number to look up the exposure before assigning an epoch. The sample deliberately favors large discrepancies. It cannot estimate their frequency in the archive, resolve the exposure start to the second or establish which processing step introduced them.
