---
id: j0248-6054-outer-arc
name: "J0248−6054 · Candidate outer arc beside a known Einstein ring"
short_description: "Six Euclid exposures show a faint streak southeast of a known gravitational lens."
claim: "A candidate outer arc in EUCL-DR1-L020283 peaks at 2.5 arcsec in the selected southeast sector in six VIS frames. Its curvature, lensing origin and source distance remain unresolved."
claim_type: measurement
status: candidate
kind: "candidate outer arc in a known strong lens"
uat: ["Strong gravitational lensing"]
hunt: einstein-spirals-multiply-lensed
moving: false
discoverer: "Tomi Blanchard (@Tomiblanchard)"
discovered_date: "2026-12-27"
coords:
  ra_deg: 42.2401301368
  dec_deg: -60.9009636451
identifiers: ["EUCL-DR1-L020283", "DESJ0248-6054", "DES J0248-6054", "DESJ024857-605403", "DES J024857.61-605403.4", "DES DR2 1335051094", "WISEA J024857.62-605403.5"]
viewer: data-plot
images:
  cutout: findings/assets/j0248-6054-outer-arc/all.webp
  cutout_label: "Euclid VIS · north up, east left · look lower left"
  cutouts:
    - src: findings/assets/j0248-6054-outer-arc/all.webp
      label: "All six exposures"
    - src: findings/assets/j0248-6054-outer-arc/all-detail.webp
      label: "Fine structure"
    - src: findings/assets/j0248-6054-outer-arc/split-a-detail.webp
      label: "Detail · frames 2, 6, 10"
    - src: findings/assets/j0248-6054-outer-arc/split-b-detail.webp
      label: "Detail · frames 5, 8, 11"
  fov_arcsec: 8.1
  scale_label: "1 arcsec"
  crosshair: false
summary_rows:
  - label: "Peak radius"
    value: "2.5 arcsec on a 0.1 arcsec grid"
  - label: "Sector"
    value: "110–163° east of grid north"
  - label: "Positive local contrast"
    value: "6 of 6 exposures"
viewer_data:
  plot:
    mode: scatter
    x_label: "Radius from visible core (arcsec)"
    y_label: "Median VIS signal (native units)"
    series:
      - label: "Southeast sector, median across six exposures"
        points: [[1.9,33.17],[2.0,33.03],[2.1,32.73],[2.2,32.58],[2.3,32.97],[2.4,34.17],[2.5,36.03],[2.6,34.32],[2.7,32.47],[2.8,30.82],[2.9,29.81],[3.0,29.22],[3.1,29.01]]
reproduce:
  command: "python3 findings/code/j0248-6054-outer-arc/confirm.py && python3 findings/code/j0248-6054-outer-arc/native.py"
  files:
    - path: findings/code/j0248-6054-outer-arc/confirm.py
      label: "Fetch VIS strips, measure the ridge and make split images"
    - path: findings/code/j0248-6054-outer-arc/frames.csv
      label: "Euclid DR1 filenames, detector quadrants and FITS byte offsets"
    - path: findings/code/j0248-6054-outer-arc/measurements.csv
      label: "Exposure contrasts, rotated controls, profile and shortened sector"
    - path: findings/code/j0248-6054-outer-arc/native.py
      label: "Measure medians in native detector pixels without interpolation"
    - path: findings/code/j0248-6054-outer-arc/native.csv
      label: "Dates, medians, pixel counts and contrasts"
  data_inputs: "Run from a clean directory with Python 3.12, numpy, scipy, requests, astropy and Pillow. Uses public NASA/IPAC IRSA Euclid DR1 VIS_QUAD files. Local IDs in frames.csv."
credit:
  observed_by: "ESA/Euclid/Euclid Consortium/NASA. Public VIS DR1 data via NASA/IPAC IRSA."
  measured_by: "OpenAI Codex performed the analysis at Tomi Blanchard’s request."
  found_by: "Jacobs et al. catalogued the lens. Tomi Blanchard initiated this search and Codex selected the outer feature during archival screening. Priority for the feature is unknown."
data:
  survey: "Euclid VIS"
  release: "DR1 VIS_QUAD, observations 5307 and 5339"
  usage_rules: "Public scientific data. Derived crops are registered, median combined, stretched and in detail views spatially filtered. Original Euclid terms apply."
known_check:
  date: "2026-12-27"
  sources: ["Jacobs et al. 2019", "DES Space Warps", "Euclid ECLIPSE", "Li et al. DR1", "NED", "VizieR", "SIMBAD snapshot", "arXiv", "OpenAlex", "Zenodo", "Skydex", "ExoFOP"]
  result: "Known lens. No explicit report of this southeastern feature as a separate arc located in the material searched. The complete Space Warps double-comment list was unavailable. SIMBAD live failed, a pinned snapshot matched the known lens. ExoFOP returned no TIC for the coordinates. Prior recognition in images, other aliases or private inspection remains possible."
reported_to: "not yet"
---

## Plain-language summary

Look below and to the left of the bright ring. A short streak appears repeatedly, but the images cannot tell us whether gravity bent the light of another galaxy into that shape.

## Introduction

[Jacobs et al.](https://arxiv.org/abs/1905.10522) and [González et al.](https://doi.org/10.3847/1538-4357/ae450c) already catalogued this lens. The [ECLIPSE record](https://euclid-eclipse-lenses.org/lens.html?lens=Tile102010528RA0422401301368DECNEG0609009636451) has zero double-source-plane flags in four inspections, and the system is absent from the 84 [Li et al. candidates](https://arxiv.org/abs/2611.20166).

## Methods

After selecting the feature from combined images in a screen of 8,073 lenses and candidates, we registered six 560.52-second VIS exposures from 16 and 18 December 2024 on the ECLIPSE grid and sampled the southeast sector at 1° intervals from 110° through 163°. At each radius we took the median over angles, then compared the mean of three samples at 2.4–2.6″ with the average of two flanking strips at 2.0–2.2″ and 2.8–3.0″. We repeated the test at five rotations spaced by 60° and shortened the original sector to 110–146° to exclude the bright knot at its end.

## Results

In each frame the highest sector median from 1.9″ through 3.1″ fell at 2.5″. Local contrast ranged from 3.03 to 4.12 native units, with a median of 3.39, and remained positive in every shortened sector. A second test using detector pixels directly gave positive contrast in all six frames using the median in each 0.3″ strip. All five rotated controls had negative medians across exposures, although individual frames contained large outliers.

## Discussion

These observations overlap the data used for selection, so this is a repeatability check with no blind significance estimate. A short nearly straight galaxy, structure in the known source or a separate lensed source remain plausible. A secure spatially resolved spectrum compared with the inner ring, together with a lens model predicting matching repeated images, would test the second-source interpretation.
