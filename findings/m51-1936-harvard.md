---
id: m51-1936-harvard
name: M51 field · 1936
short_description: Two faint spots six weeks apart near the Whirlpool Galaxy
claim: Two Ross plates show a positional coincidence near M51 with an apparent brightening of 2.07 photographic magnitudes.
claim_type: archival analysis
status: candidate
kind: archival optical transient candidate
uat:
- Transient sources
- Photographic photometry
- Light curves
moving: false
discoverer: Ben Church (@benvchurch)
github:
- benvchurch
discovered_date: '2026-12-22'
viewer: data-plot
images:
  cutout: findings/assets/m51-1936-harvard/rl00846.webp
  cutout_label: 1936 Apr 14 · RL00846 · detection
  cutouts:
  - src: findings/assets/m51-1936-harvard/rl00814.webp
    label: 1936 Feb 23 · RL00814 · comparison
  - src: findings/assets/m51-1936-harvard/rl00826.webp
    label: 1936 Feb 28 · RL00826 · comparison
  - src: findings/assets/m51-1936-harvard/rl00828.webp
    label: 1936 Mar 02 · RL00828 · detection
  - src: findings/assets/m51-1936-harvard/rl00832.webp
    label: 1936 Mar 23 · RL00832 · comparison
  - src: findings/assets/m51-1936-harvard/rl00837.webp
    label: 1936 Mar 27 · RL00837 · comparison
  - src: findings/assets/m51-1936-harvard/rl00846.webp
    label: 1936 Apr 14 · RL00846 · detection
  - src: findings/assets/m51-1936-harvard/rl00871.webp
    label: 1936 May 15 · RL00871 · comparison
  crosshair: true
  fov_arcsec: 272
  figure: findings/assets/m51-1936-harvard/sequence.webp
  figure_caption: Two Ross detections and eight nominal plate depths. The March source is near the plate limit.
coords:
  ra_deg: 202.556744
  dec_deg: 47.218411
  epoch_mjd: 28272.2277
identifiers: []
summary_rows:
- label: Time apart
  value: 42.87 days
  dim: ''
- label: Positions
  value: 3.73″ apart
  dim: ''
- label: Apparent change
  value: 2.07 mag
  dim: APASS
viewer_data:
  plot:
    mode: scatter
    x_label: Days from 1936-03-02 UTC
    y_label: Photographic magnitude
    invert_y: true
    series:
    - label: DASCH detections
      points:
      - - 0.0
        - 16.071465
        - 0.152233
      - - 42.86701
        - 14.004984
        - 0.095687
    - label: Plate depth only
      points:
      - - -8.01798
        - 15.983
      - - -2.96341
        - 16.364
      - - 20.91357
        - 14.88
      - - 24.92516
        - 14.765
      - - 73.80003
        - 15.078
      - - 78.80023
        - 13.774
      - - 82.80419
        - 14.125
      - - 84.79077
        - 14.747
reproduce:
  command: python3 findings/code/m51-1936-harvard/verify.py
  files:
  - path: findings/code/m51-1936-harvard/README.md
    label: Methods and data access
  - path: findings/code/m51-1936-harvard/coverage.csv
    label: Search coverage
  - path: findings/code/m51-1936-harvard/lightcurve.csv
    label: Light curve and quality information
  - path: findings/code/m51-1936-harvard/plates.csv
    label: Cutout manifest and registration
  - path: findings/code/m51-1936-harvard/ross.csv
    label: Ross aperture comparison
  - path: findings/code/m51-1936-harvard/verify.py
    label: Reproduce numerical checks
  - path: findings/code/m51-1936-harvard/within25.csv
    label: Nearby DASCH entries
  data_inputs: DASCH DR7 cutouts and plate photometry at https://dasch.cfa.harvard.edu/dr7/ using the plate IDs, centers and solution numbers in plates.csv. See README.md.
credit:
  observed_by: Harvard College Observatory plate collection, digitized by DASCH
  measured_by: DASCH DR7 and Ben Church, with OpenAI Codex assistance
  found_by: Ben Church (@benvchurch)
data:
  survey: Harvard College Observatory / DASCH
  release: DR7
  usage_rules: DASCH attribution and acknowledgments at https://dasch.cfa.harvard.edu/citing/ and in the accompanying README.
known_check:
  date: '2026-12-28'
  sources:
  - Skydex
  - Asiago / Open Supernova Catalog historical list
  - Gaia DR3
  - NED
  - AAVSO VSX
  - ALeRCE / ZTF
  - SIMBAD (unavailable)
  result: No matching historical supernova identified in the list checked. No Gaia DR3 source within 15″. NED lists WISEA J133013.72+471258.5 at 7.8″. SN 1945A is about 4.1 arcmin away and nine years later. No VSX match within 20″ or ZTF alert object within 15″. SIMBAD was unavailable. Identification remains open.
reported_to: not yet
---

## Plain-language summary

A small spot appears just southeast of the Whirlpool Galaxy in two Harvard photographs taken six weeks apart. It looks brighter in April, but both photographs came from the same camera and the March measurement is close to the faintest stars the plate recorded.

## Introduction

I searched Harvard plate cutouts for changes that recur at approximately the same position. This candidate lies about 3.7 arcmin from the center of M51. Its distance and any connection to the galaxy are unknown.

## Methods

I checked the image peaks against the DASCH DR7 source tables, using the APASS calibration first and ATLAS as a fallback where needed. The search covered 3,980 distinct plate IDs, with very different sensitivities. For the two detections I also compared both calibrations on the same pixels.

I measured a fixed 7.2″ radius aperture on 44 available Ross cutouts. I subtracted the median in a surrounding annulus and compared the result with neighboring apertures on each plate. The plot distinguishes measured magnitudes from nominal plate depths. A depth alone is a guide to sensitivity and cannot establish a source-specific upper limit.

## Results

Only RL00828 and RL00846 have catalog peaks within 8″ in the tables examined. The two peaks are separated by 3.73″ on the sky and 42.87 days in time. The quoted local calibration errors omit image defects, source confusion and selection bias.

| UTC date in 1936 | Plate | Photographic magnitude | Local limit |
|---|---|---:|---:|
| Mar 2 | RL00828 | 16.07 ± 0.15 | 16.40 |
| Apr 14 | RL00846 | 14.00 ± 0.10 | 14.68 |

The apparent change is 2.07 mag with APASS and 1.98 mag with ATLAS. The March 23 and 27 Ross plates reach only about 14.9 and 14.8, so a source at the March 2 brightness could escape both.

![Plate sequence and light curve](assets/m51-1936-harvard/sequence.webp)

## Discussion

These dates rank first and second in the aperture test, which reuses the discovery images. Both spots are more compact than typical comparison stars. The March APASS measurement has [quality flags](https://dasch.cfa.harvard.edu/data-guide/) for local scatter and proximity to the plate limit. A pair of defects or a variable source could explain the observations.

I have requested Sonneberg plates SON014A005572 and SON014A005576, which bracket April 14. A stellar image at the same position on another camera would make the case much stronger. Two detections alone cannot establish a supernova or the shape of a light curve.
