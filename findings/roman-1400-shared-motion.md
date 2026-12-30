---
id: roman-1400-shared-motion
name: Four close pairs in Roman and Subaru images
short_description: Two points of light 1.22″ apart appear to move together. Three other pairs show weaker evidence.
claim: At P01 the two stars keep nearly the same separation and direction across archival Subaru and Roman images. A shared-motion model fits better than a stationary background companion in three bands.
claim_type: candidate characterization
kind: multiple-star
uat:
- Binary stars
- Proper motions
moving: false
discoverer: Philip Youssef (@phyous)
discovered_date: '2026-12-29'
credit:
  observed_by: NASA Roman WFI program 1400 and Subaru HSC DR3
  measured_by: Philip Youssef with AI assistance
  found_by: Philip Youssef (@phyous), AI-assisted analysis
data:
  survey: Roman WFI, XMM-LSS
  release: Program 1400, 23–27 December 2026 UTC
  usage_rules: Public data via STScI MAST. Derived measurements and source credits below.
known_check:
  date: '2026-12-30'
  sources:
  - Gaia DR3
  - Washington Double Star Catalog via VizieR
  - UKIDSS DXS
  - Legacy Surveys DR11
  - Subaru HSC
  - Skydex
  result: P01 and P08 have prior resolved counterparts. No matching WDS pair was found. A gravitational bond and stellar types remain unconfirmed.
reported_to: Roman Field Notes, public analysis
viewer: sky-cutout
batch_count: 4
coords:
  ra_deg: 34.6273992
  dec_deg: -3.85731985
identifiers:
- Gaia DR3 2492898627479957248
- Gaia DR3 2492792838141113984
- Gaia DR3 2489767768119926528
- Gaia DR3 2489581710136618112
summary_rows:
- label: P01 separation
  value: 1.224″
- label: P01 relative offset change
  value: 0.009″ median
- label: Roman exposures for P01
  value: 16 across four filters
reproduce:
  files:
  - path: findings/code/roman-1400-shared-motion/pairs.csv
    label: Positions, separation, Gaia motion, model ratios and prior detections
  - path: findings/code/roman-1400-shared-motion/fits.csv
    label: Subaru g, r, z image fits for the four pairs
  - path: findings/code/roman-1400-shared-motion/images.csv
    label: Exposure IDs and sky to detector transformations
  repo: https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6
  data_inputs: Public Roman WFI program 1400. The linked analysis includes methods, per-exposure references and checks.
images:
  cutouts:
  - src: findings/assets/roman-1400-shared-motion/P01f106.webp
    label: P01 · Roman F106
  - src: findings/assets/roman-1400-shared-motion/P01f129.webp
    label: P01 · Roman F129
  - src: findings/assets/roman-1400-shared-motion/P02f106.webp
    label: P02 · Roman F106
  - src: findings/assets/roman-1400-shared-motion/P02f129.webp
    label: P02 · Roman F129
  - src: findings/assets/roman-1400-shared-motion/P03f106.webp
    label: P03 · Roman F106
  - src: findings/assets/roman-1400-shared-motion/P03f129.webp
    label: P03 · Roman F129
  - src: findings/assets/roman-1400-shared-motion/P08f106.webp
    label: P08 · Roman F106
  - src: findings/assets/roman-1400-shared-motion/P08f129.webp
    label: P08 · Roman F129
  cutout: findings/assets/roman-1400-shared-motion/P01f106.webp
  cutout_label: P01 · Roman F106
  crosshair: false
  fov_arcsec: 3.0
---

## Plain-language summary

The two points in the first pair have shifted about one arcsecond since UKIDSS saw them, yet their positions relative to one another barely change in the Subaru and Roman comparison. They could be a wide binary. Two unrelated moving stars can also align this way.

## What was already known

UKIDSS DXS already resolved [P01](https://phyous.github.io/roman-1400/#P01) as J021830.53−035126.1 and J021830.48−035127.0. Legacy Surveys DR11 lists both components of P01 and also resolves P08. The result here concerns their relative motion. P01’s primary appears in a [white dwarf catalog](https://doi.org/10.1093/mnras/stab2672), but blended Gaia colors cannot establish either star’s classification.

## Testing a chance alignment

We inspected 20 pairs selected from over 31,000 Gaia neighborhoods. All 20 split into two peaks in both Roman F106 and F129. In earlier Subaru HSC g, r and z images we compared a fixed Roman separation vector with a stationary background source, allowing either component to move. We varied the time baseline and fitted the shapes of the two light profiles. The table gives the median ratio of background to common-motion residual RMS. Larger values favor common motion. These ratios are descriptive and have no direct probability interpretation.

| Pair | Separation | RMS ratio | Gaia DR3 primary |
|---|---:|---:|---|
| [P01](https://phyous.github.io/roman-1400/#P01) | 1.224″ | 7.63 | 2492898627479957248 |
| [P02](https://phyous.github.io/roman-1400/#P02) | 0.615″ | 1.47 | 2492792838141113984 |
| [P03](https://phyous.github.io/roman-1400/#P03) | 0.736″ | 1.93 | 2489767768119926528 |
| [P08](https://phyous.github.io/roman-1400/#P08) | 0.880″ | 1.66 | 2489581710136618112 |

## Follow-up

For P01 a free fit to the Subaru separation vector differed from Roman by a median 0.009″. In the local field 480 of 147,885 random positions fell within 1.224″ of an object at least as bright as the fainter member. Selection and clustering prevent treating that fraction as the probability of a false pair.

P02, P03 and P08 are weaker. P03 also has a negative Gaia parallax. A new resolved epoch could measure each component’s motion separately. Spectra and separate distances would help test physical association.

[AI-assisted analysis and image credits](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/review/pairs) · [Roman WFI via STScI MAST](https://mast.stsci.edu/search/ui/#/roman_wfi) · [Legacy Surveys viewer](https://www.legacysurvey.org/viewer/) · [All 20 cases](https://phyous.github.io/roman-1400/#pairs)
