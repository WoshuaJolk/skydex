---
id: hh666-knot-separation
name: "Two knots pulling apart in HH 666"
short_description: "Hubble catches a young star’s twin outflows moving apart over 20 years"
claim: "The projected separation of the M3 and O3 brightness patterns in HH 666 grew by 313 milliarcseconds between 2014 and 2025. The earlier published motions predict 308 milliarcseconds over that interval."
claim_type: recovery
kind: "Herbig-Haro jet in the Carina Nebula"
uat: ["Herbig-Haro objects", "Proper motions"]
moving: false
discoverer: "@uson1x"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: findings/assets/hh666-knot-separation/E05.webp
  cutout_label: "HH 666 O3 · Hubble ACS F658N · north up, east left"
  cutouts:
    - {src: findings/assets/hh666-knot-separation/E05.webp, label: "O3 · 2005 Mar 30 · F658N"}
    - {src: findings/assets/hh666-knot-separation/E14.webp, label: "O3 · 2014 Feb 21 · F658N"}
    - {src: findings/assets/hh666-knot-separation/E25.webp, label: "O3 · 2025 Sep 16 · F658N"}
  crosshair: false
  fov_arcsec: 3.05
  figure: findings/assets/hh666-knot-separation/overview.webp
  figure_caption: "The circles mark O3 and M3. The dashed line extends the published rate through 2014. Two WFC3 points nearly overlap in 2009."
coords: {ra_deg: 160.97404956, dec_deg: -59.92476966, epoch_mjd: 56709.55391303}
identifiers: ["HH 666", "HH 666 O3", "HH 666 M3"]
summary_rows:
  - {label: "Opening in 2014–2025", value: "313 mas", dim: "294–319 across exposure pairs"}
  - {label: "Earlier rate predicts", value: "308 mas", dim: "Reiter et al. 2015"}
  - {label: "Total opening", value: "0.550″", dim: "20.47 years"}
  - {label: "Mean separation rate", value: "26.9 mas/yr", dim: "ACS F658N"}
viewer_data: {}
reproduce:
  command: >-
    cd findings/code/hh666-knot-separation && python3 -m pip install numpy scipy astropy requests pillow matplotlib && python3 fetch.py && python3 measure.py && python3 plates.py
  files:
    - {path: findings/code/hh666-knot-separation/README.md, label: "Window choices, measurements and limitations"}
    - {path: findings/code/hh666-knot-separation/fetch.py, label: "Retrieve the public Hubble image rows"}
    - {path: findings/code/hh666-knot-separation/inputs.csv, label: "Products, time stamps, crop bounds and checksums"}
    - {path: findings/code/hh666-knot-separation/windows.csv, label: "Approximate 2014 knot windows"}
    - {path: findings/code/hh666-knot-separation/register.py, label: "Field-star alignment"}
    - {path: findings/code/hh666-knot-separation/correlate.py, label: "Local pattern matching"}
    - {path: findings/code/hh666-knot-separation/measure.py, label: "Separation measurements, controls and sensitivity tests"}
    - {path: findings/code/hh666-knot-separation/direct.py, label: "Separate robust fit on unregistered images"}
    - {path: findings/code/hh666-knot-separation/plates.py, label: "Rebuild the O3 sequence, field map and graph"}
    - {path: findings/code/hh666-knot-separation/registration.csv, label: "Affine solutions and residuals"}
    - {path: findings/code/hh666-knot-separation/exploratory.csv, label: "All 23 exploratory windows including poor matches"}
    - {path: findings/code/hh666-knot-separation/motions.csv, label: "Two-way matches, individual exposures and same-visit checks"}
    - {path: findings/code/hh666-knot-separation/sensitivity.csv, label: "180 aperture and filtering variants"}
    - {path: findings/code/hh666-knot-separation/robust.csv, label: "Direct fits on the archive grids"}
  data_inputs: "13 Hubble Advanced Products from MAST, about 398 MB of FITS byte ranges. The manifest identifies every SCI crop."
credit:
  observed_by: "NASA/ESA Hubble Space Telescope. Nathan Smith and teams, programs 10241, 13390 and 17419. Keith Noll and team, program 11501. Public archive products from STScI/MAST."
  measured_by: "OpenAI Codex for @uson1x, including archive selection, image registration, measurements, checks, figures and draft."
  found_by: "Smith et al. identified HH 666. Reiter et al. measured these knots. @uson1x reports an AI-assisted archival recovery using the 2025 visit."
data:
  survey: "HST ACS/WFC F658N and WFC3/UVIS F656N"
  release: "MAST public Hubble Advanced Products, single-visit mosaics and individual drizzles"
  usage_rules: "Public HST data via MAST at the Space Telescope Science Institute, operated by AURA under NASA contract NAS5-26555. https://archive.stsci.edu/publishing/data-use"
known_check:
  date: "2026-12-26"
  sources: ["Smith et al. (2004), 10.1086/383291", "Reiter & Smith (2014), 10.1093/mnras/stu1979", "Reiter et al. (2015), 10.1093/mnras/stv634", "HST GO-17419", "OpenAlex", "Skydex entries and GitHub PR search"]
  result: "The jet, its knot motions and the three-epoch HST program were known. Searches for HH 666 and HH666 with Carina found no later M3–O3 separation measurement using the September 2025 visit in the records checked. No priority claim."
reported_to: "not yet"
---

## Plain-language summary

A young star hidden in a dusty pillar sends jets in opposite directions. Watch the bright crescent in Hubble’s close-ups drift toward the star on its left as a second bright knot moves away on the other side of the pillar.

## Introduction

[Smith et al. (2004)](https://doi.org/10.1086/383291) identified HH 666, and [Reiter et al. (2015)](https://doi.org/10.1093/mnras/stv634) measured its inner knots over 8.9 years. A September 2025 visit from [Hubble program 17419](https://www.stsci.edu/files/live/sites/www/files/home/hst/proposing/approved-programs/_documents/HSTCycle31-Approved-Abstracts.pdf#page=3) lets us test how well the earlier motions predict another 11.57 years of separation.

## Methods

After a check of 23 published knot locations, the analysis focused on two bright patterns, M3 and O3. Cross-correlation tracked each independently in ACS F658N images from 2005 and 2025 aligned to 2014 with 127 and 128 field stars, respectively. Projecting the difference between their shifts onto the 2014 line joining them cancels any shared translation, and pairs of exposures from the same visit test for spurious motion.

## Results

The two intervals sum to **0.550″ in 20.47 years**, or 26.9 milliarcseconds per year. The projected motions in Reiter et al. Table 2 predict 308 milliarcseconds for 2014–2025, within the spread of the eight exposure pairings below.

| ACS interval | Opening | Individual exposure pairs |
| --- | ---: | ---: |
| 2005–2014 | 237 mas | 227–246 mas |
| 2014–2025 | 313 mas | 294–319 mas |
| Same visit | expected zero | 8 pairs, all within 35 mas of zero |

A separate robust fit without stellar alignment gave 311–316 mas for 2014–2025, and two July 2009 WFC3 F656N visits put the knots 135 and 146 mas closer together than in 2014.

## Discussion

The ranges show sensitivity to exposure choice, with shared images across comparisons. Changing illumination or shock structure can shift a brightness pattern, and the different WFC3 passband limits that cross-check. Another ACS F658N epoch could test for a change in separation rate while tracking how each knot changes shape.
