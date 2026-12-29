---
id: fashi-dr1-desi-optical-velocity-check
name: DESI redshifts flag 591 FASHI DR1 galaxy matches for review
short_description: "The farther a galaxy lies from the center of a radio signal, the more often their redshifts disagree."
claim: "In 591 of 1,886 tested FASHI DR1 Table 6 listings (31.3%), every qualifying DESI DR1 redshift within 3″ of the proposed galaxy conflicts with the H I redshift. Requiring a DR2 radio match and excluding clean SDSS galaxy spectra gives 286 of 1,558 (18.4%)."
claim_type: catalog audit
kind: hi-catalogue-audit
status: candidate
batch_count: 591
uat:
  - H I line emission
  - Radio source catalogs
  - Redshift surveys
moving: false
hunt: hi-dark-galaxies
discoverer: "Erich Hixson (@gostorm21)"
discovered_date: "2026-12-28"
viewer: data-plot
coords: null
identifiers: []
summary_rows:
  - label: "DESI redshift conflicts"
    value: "591 of 1,886 (31.3%)"
    dim: "Selected from 10,975 photometric associations in Table 6"
  - label: "Excluding SDSS galaxy spectra"
    value: "363 of 1,654 (21.9%)"
    dim: "Further requiring a DR2 radio match gives 286 of 1,558 (18.4%)"
  - label: "Conflicts beyond 90″"
    value: "133 of 152 (87.5%)"
    dim: "46 of 65 (70.8%) after the same SDSS exclusion"
  - label: "Nearby candidates"
    value: "180 of 591 fields"
    dim: "At least one DESI galaxy within 90″ and 100 km/s of the radio source"
viewer_data:
  plot:
    made_from: {"file": "findings/code/fashi-dr1-desi-optical-velocity-check/offsets.csv", "x": "median_arcsec", "y": ["percent", "no_sdss_percent", "strict_percent"]}
    mode: "scatter"
    x_label: "Gas to galaxy separation (arcsec)"
    y_label: "Redshift conflicts (%)"
    series:
      - label: "All tested"
        style: points
        points:
          [[7.27, 18.3], [15.19, 17.22], [24.56, 19.95], [34.21, 34.18], [44.73, 38], [53.72, 53.57], [67.02, 50], [83.86, 68.29],
           [103.79, 74.65], [132.96, 97.06], [165.9, 100]]
      - label: "Excluding SDSS galaxy spectra"
        style: points
        points:
          [[7.27, 17.6], [15.19, 15.09], [24.56, 17.09], [34.21, 26.19], [44.73, 26.4], [53.72, 33.33], [67.02, 32.69], [83.86, 43.48],
           [103.79, 48.57], [132.96, 91.67], [165.9, 100]]
      - label: "Also requiring a DR2 match"
        style: points
        points:
          [[7.27, 15.18], [15.19, 13.12], [24.56, 14.93], [34.21, 18.52], [44.73, 18.92], [53.72, 28.85], [67.02, 29.17], [83.86, 40],
           [103.79, 43.75], [132.96, 90], [165.9, 100]]
reproduce:
  command: "python3 findings/code/fashi-dr1-desi-optical-velocity-check/check.py"
  files:
    - path: findings/code/fashi-dr1-desi-optical-velocity-check/catalog.csv
      label: "All 1,886 tested listings, with 591 flags and both survey IDs"
    - path: findings/code/fashi-dr1-desi-optical-velocity-check/offsets.csv
      label: "Conflict rates by angular separation for all three samples"
    - path: findings/code/fashi-dr1-desi-optical-velocity-check/neighbors.csv
      label: "DESI galaxy spectra within 90 arcseconds of flagged radio positions"
    - path: findings/code/fashi-dr1-desi-optical-velocity-check/sdss_check.csv
      label: "SDSS primary spectra matched by optical object ID"
    - path: findings/code/fashi-dr1-desi-optical-velocity-check/lines.csv
      label: "Emission and control windows for the 591 flagged listings"
    - path: findings/code/fashi-dr1-desi-optical-velocity-check/dr2.csv
      label: "DR2 positional and redshift matches"
    - path: findings/code/fashi-dr1-desi-optical-velocity-check/alfalfa.csv
      label: "Reciprocal ALFALFA radio matches and optical positions"
    - path: findings/code/fashi-dr1-desi-optical-velocity-check/sensitivity.csv
      label: "Effect of changing the selection and thresholds"
    - path: findings/code/fashi-dr1-desi-optical-velocity-check/README.md
      label: "Methods, field definitions, limitations and credits"
    - path: findings/code/fashi-dr1-desi-optical-velocity-check/check.py
      label: "Offline check of the reported numbers, chart and randomized comparisons"
    - path: findings/code/fashi-dr1-desi-optical-velocity-check/fetch.py
      label: "Public catalogue and query retrieval"
    - path: findings/code/fashi-dr1-desi-optical-velocity-check/rebuild.py
      label: "Repeat the cross-matches and sensitivity tests"
    - path: findings/code/fashi-dr1-desi-optical-velocity-check/coadds.py
      label: "Fetch selected spectra from DESI DR1 coadds"
    - path: findings/code/fashi-dr1-desi-optical-velocity-check/lines.py
      label: "Measure emission windows and shifted controls"
  repo: null
  data_inputs: "FASHI DR1 Tables 2 and 6, DESI DR1 zpix and iron coadds, SDSS DR20 PhotoObjAll and SpecObj, FASHI DR2 and ALFALFA alpha.100. Public URLs and queries in fetch.py and coadds.py."
credit:
  observed_by: "FAST (FASHI), DESI, SDSS and Arecibo (ALFALFA)"
  measured_by: "The survey teams published the positions, spectra, redshifts and proposed counterparts. This audit compares those measurements and checks for emission in DESI spectra."
  found_by: "Erich Hixson (@gostorm21), with analysis and review assistance from Claude and Codex."
data:
  survey: "FASHI, DESI, SDSS and ALFALFA"
  release: "FASHI DR1 and DR2, DESI DR1, SDSS DR20, ALFALFA alpha.100"
  usage_rules: "Public survey data. DESI DR1 is licensed under CC BY 4.0. The accompanying README gives the FAST acknowledgment, survey credits and data links."
known_check:
  date: "2026-12-29"
  sources:
    - "Zhang et al. on FASHI DR1 (2312.06097), especially Figure 10, and DR2 (2606.31539)"
    - "Nazarova et al. (2604.09082), Monaci et al. (2604.14699) and Haynes et al. (1805.11499)"
    - "Skydex findings, follow-ups and open submissions, plus web and arXiv searches for FASHI Table 6, DESI, optical counterparts and the example IDs"
  result: "The DR1 team tested its method on a spectroscopic comparison sample. Other work reviewed local galaxies, dark candidates and positional offsets. I found no earlier listing-level Table 6 audit with this DESI selection and SDSS comparison. Some individual identifications are already known, including AGC 249674."
reported_to: not yet
---

## Plain-language summary

A radio telescope can detect hydrogen gas from several galaxies in one patch of sky. We compared the gas and galaxy redshifts for 1,886 proposed matches and found 591 worth a closer look.

## Introduction

The [FASHI team](https://arxiv.org/abs/2312.06097) used position and brightness to propose 10,975 optical counterparts in DR1 Table 6 and tested the method on galaxies with known redshifts in Figure 10. We followed up on their suggestion that surveys like DESI could help check fainter galaxies.

## Methods

We recovered the precise SDSS positions by object ID and excluded two [strips with reported position offsets](https://skydex.org/fashi-dr1-dark-galaxy-candidates-dr2-audit). For 1,886 listings we found a qualifying DESI DR1 spectrum within 3″ of the listed galaxy. We flagged a listing only if **every** qualifying redshift there differed from the gas by more than both 500 km/s and twice the H I line width at half peak.

## Results

**591 of 1,886 listings (31.3%)** met that test, including 580 with offsets above 2,000 km/s. Of those 591, 228 also have an SDSS galaxy spectrum with no redshift warning, and in all 228 listings SDSS likewise disagrees with the gas. After excluding all 232 listings with such spectra and requiring a [FASHI DR2](https://arxiv.org/abs/2606.31539) match within 3′ and 100 km/s, **286 of 1,558 (18.4%)** still show a conflict.

| Gas center to listed galaxy | All tested | Excluding clean SDSS galaxy spectra | Also requiring a DR2 match |
|---|---:|---:|---:|
| Up to 20″ | 131/746 (17.6%) | 116/730 (15.9%) | 97/704 (13.8%) |
| Over 20″ through 30″ | 81/406 (20.0%) | 67/392 (17.1%) | 56/375 (14.9%) |
| Over 30″ through 90″ | 246/582 (42.3%) | 134/467 (28.7%) | 93/420 (22.1%) |
| Over 90″ | 133/152 (87.5%) | 46/65 (70.8%) | 40/59 (67.8%) |
| Total | 591/1,886 (31.3%) | 363/1,654 (21.9%) | 286/1,558 (18.4%) |

## Discussion

A nearby DESI galaxy matches the gas within 90″ and 100 km/s in **180 flagged fields**, compared with an average of 28 after shuffling radio redshifts within narrow ranges. For FASHI 20230058619, one such galaxy lies 0.93″ from the optical position already listed by [ALFALFA](https://arxiv.org/abs/1805.11499) for AGC 249674. Given the sample selection and possible blends, we offer these flags as follow-up targets and welcome independent spectra or resolved H I maps to help identify the gas in each field.
