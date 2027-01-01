---
id: de-circini-1929-outburst
name: DE Circini, a candidate recurrent nova in the Milky Way
short_description: Discovery of a 1929 outburst strengthens the case for DE Circini as a recurrent nova
claim: Three April 1929 plates place the outburst 0.33″ from DE Circini’s proposed counterpart, making it a candidate earlier eruption. Monard’s published position for the 2003 nova favors a neighboring star.
claim_type: precovery
kind: Candidate recurrent nova
uat:
- Recurrent novae
- Photographic photometry
- Photographic astrometry
moving: false
discoverer: Joshua Wicoff (@jowicoff)
discovered_date: '2026-12-16'
viewer: data-plot
coords:
  ra_deg: 229.46953907126
  dec_deg: -61.9545167492
images:
  figure: https://raw.githubusercontent.com/jowicoff/skydex/197d38978be776c4df5f78bf8927347f7ef7b8c9/findings/assets/de-circini-1929-outburst/measurements.png
  figure_caption: Left, ten plate detections and limits. Right, the April centroid and the 2003 display fit in coordinates relative to P at each epoch. The dashed circle gives the 68th percentile for isolated controls. The interactive plot shows detections only.
  cutout: null
  fov_arcsec: 90
  survey: auto
identifiers:
- DE Cir
- V* DE Cir
- Nova Circini 2003
- Nova Cir 2003
- AAVSO 000-BCY-261
- VSX 136666
- Gaia DR4 5875274742759861632
summary_rows:
- label: March 15
  value: B > 15.5 (approx.)
  dim: MF12900
- label: March 19
  value: B ≈ 10.3 ± 0.3
  dim: RB00213
- label: April 3–4
  value: B ≈ 13.7 ± 0.3
  dim: three plates
- label: April offset
  value: 0.33″
  dim: from proposed counterpart
- label: Eruption spacing
  value: 74.6 yr
  dim: if the same system
viewer_data:
  plot:
    mode: scatter
    x_label: Days since 1929 March 1.0 UT
    y_label: Photographic B (mag)
    invert_y: true
    series:
    - label: RB00213 • trailed
      color: '#07988B'
      style: points
      points:
      - [18.0222836, 10.3, 0.3]
    - label: Metcalf Triplet • three plates
      color: '#E47339'
      style: points
      points:
      - [33.9921007, 13.7, 0.3]
      - [34.0246505, 13.7, 0.3]
      - [34.9893704, 13.7, 0.3]
    - label: RB00245 • supporting
      color: '#688ADA'
      style: points
      points:
      - [36.9337002, 14.2, 0.4]
reproduce:
  command: python3 findings/code/de-circini-1929-outburst/check.py
  files:
  - path: findings/code/de-circini-1929-outburst/check.py
    label: Recalculate the stated tests on the reduced data
  - path: findings/code/de-circini-1929-outburst/figure.py
    label: Rebuild the figure beside the script with Matplotlib
  - path: findings/code/de-circini-1929-outburst/controls.csv
    label: Residuals on the 2003 display, in arcseconds
  - path: findings/code/de-circini-1929-outburst/limit.csv
    label: Injection recoveries and background samples
  - path: findings/code/de-circini-1929-outburst/peaks.csv
    label: Rank checks across three reference choices
  - path: findings/code/de-circini-1929-outburst/plates.csv
    label: Ten plate epochs, detections and limits
  - path: findings/code/de-circini-1929-outburst/positions.csv
    label: Native-plate offsets and held-out residuals
  data_inputs: Zenodo 25320973, DE-Cir-1929-Data-and-Code.zip, README and derived tables. DASCH DR7 solution 0, 835 px at 1.44 arcsec per pixel, centered on the listed ICRS position. Plate IDs in plates.csv. P and NW are propagated from J2017.5. Python 3.11+.
credit:
  observed_by: Harvard College Observatory, Boyden Station (MF and RB series). W. Liller discovered the 2003 nova. L. A. G. (Berto) Monard supplied 2003 astrometry and the archived VSNET image.
  measured_by: DASCH DR7 scans, ESA Gaia DR3 synthetic photometry and DR4 astrometry. Joshua Wicoff directed the plate reductions, recovery tests and image registration.
  found_by: Joshua Wicoff, Independent Researcher (ORCID 0009-0004-8884-2305). Identification and analysis of the 1929 outburst. Pagnotta and Schaefer had already proposed recurrence.
data:
  survey: Harvard Plate Stacks, Center for Astrophysics | Harvard & Smithsonian. Astronomical Photographic Glass Plate Collection. DASCH (Grindlay et al. 2012), NSF AST-0407380, AST-0909073, AST-1313370 and the Smithsonian American Women’s History Initiative Pool. ESA Gaia, data processed by DPAC with national funding through the Gaia Multilateral Agreement.
  release: DASCH DR7, Gaia DR3 and DR4, PHaEDRA, VSNET via National Diet Library WARP.
  usage_rules: Original reductions only. Source scans and the 2003 display remain with their respective archives. The live survey cutout locates the field.
known_check:
  date: '2026-12-19'
  sources:
  - SIMBAD V* DE Cir, AAVSO VSX, VizieR
  - IAUC 8219 and 8221, VSOLJ News 116
  - Pagnotta & Schaefer (2014), Pagnotta PoS 255, 065, Schaefer (2025) §3.6
  - DASCH DR7, PHaEDRA notebook 2592, Gaia, VSNET/WARP
  - Wicoff (2026), doi:10.5281/zenodo.25320973
  - Skydex main, follow-ups and open pull requests
  result: The nova and its recurrence candidacy were known. No earlier identification of this particular 1929 outburst was located in these sources before Wicoff’s preprint. The crowded field leaves a competing identification.
reported_to: Zenodo preprint and supplement, 2026-12-17, doi:10.5281/zenodo.25320973.
---

## Plain-language summary

I found a previously overlooked outburst near DE Circini on Harvard plates from March 1929. If it was an earlier eruption of Nova Circini 2003, DE Circini is a recurrent nova with eruptions 74.6 years apart.

## Introduction

William Liller [discovered Nova Circini 2003](https://www.cbat.eps.harvard.edu/iauc/08200/08219.html) on October 9. An [October 11 spectrum](https://www.cbat.eps.harvard.edu/iauc/08200/08221.html) showed broad Hα emission. [Pagnotta and Schaefer](https://doi.org/10.1088/0004-637X/788/2/164) identified DE Cir as a recurrence candidate. Conflicting 2003 positions leave the identification open. Earlier searches by [Pagnotta](https://pos.sissa.it/255/065/a3.pdf#page=10) and [Schaefer](https://arxiv.org/pdf/2511.04787#page=28) reported no prior eruption. My [preprint and data](https://doi.org/10.5281/zenodo.25320973) document the [1929 plate measurements](https://joshuawicoff.com/de-circini/).

[Frostig and colleagues](https://arxiv.org/abs/2612.13832) reported AT 2026lck as the eleventh observationally confirmed Galactic recurrent nova. If confirmed, DE Cir would be the 12th by that December 2026 count.

## Methods

I used [Gaia](https://arxiv.org/abs/1609.04153) positions and [DR4](https://arxiv.org/abs/2612.06191) proper motions to account for stellar motion. I compared [Boyden plates](https://dasch.cfa.harvard.edu/dr7/data-products/) with quiet exposures and calibrated the trailed [March 19 image](https://starglass.cfa.harvard.edu/plate/rb00213) against stars of similar brightness. On [March 15](https://starglass.cfa.harvard.edu/plate/mf12900), all 320 simulated stars (14.85 < B ≤ 15.85) exceeded the 99.5th percentile of 1,800 background trials. Of these, 288 were recovered within 3″. Subtracting reference images placed the strongest peak in the 17.3′ field within 12″ of the target on each of three April plates. The 1930 control showed no such coincidence. The field was preselected, so the test cannot give a blind false-alarm probability.

## Results

On March 15 the star was undetected to a photographic limit near B = 15.5. It reached B = 10.3 ± 0.3 on March 19 and faded to B = 13.7 ± 0.3 by April 3–4. These working allowances include a shared April calibration uncertainty.

Four plates give the main detections. The graph includes a fifth, supporting detection on [April 6](https://starglass.cfa.harvard.edu/plate/rb00245). The first two April exposures were 47 minutes apart and nearly overlap in the graph. The [two-panel figure](https://raw.githubusercontent.com/dexes-org/skydex/5cedc8930729a9d4db2a58fcc46b79a1c514a247/findings/assets/de-circini-1929-outburst/measurements.png) also shows five limits and the positions.

The mean position on [MF12944](https://starglass.cfa.harvard.edu/plate/mf12944), [MF12945](https://starglass.cfa.harvard.edu/plate/mf12945) and [MF12956](https://starglass.cfa.harvard.edu/plate/mf12956) lies 0.33″ from the proposed counterpart (P) and 1.73″ from its northwestern neighbor (Gaia DR4 5875274747102303616). The 68th percentile of 92 isolated comparison-star offsets is 0.64″.

## Discussion

[Monard’s published coordinates](https://www.cbat.eps.harvard.edu/iauc/08200/08221.html) lie 1.46″ from P and 1.05″ from the neighbor. His [archived display](https://warp.ndl.go.jp/web/20140509164358/http://vsnet.kusastro.kyoto-u.ac.jp/vsnet/Novae/ncir03.html) gives a different result. After allowing for P’s motion, the two events lie 0.67″ apart. Pairing the 92 plate offsets with 36 display offsets gives a 68th percentile of 0.74″. Because these pairs reuse stars, this scale measures scatter and cannot establish common identity.

The script takes the measured display offset as input. It appears in the first data row of `derived/oct2003_models.csv` in the [supplement](https://doi.org/10.5281/zenodo.25320973). Its README identifies `mon1.gif`. The display lacks an exposure header, and no 1929 spectrum is known. Original 2003 frames could test the association.

[Joshua Wicoff](https://orcid.org/0009-0004-8884-2305), Independent Researcher, directed this investigation. OpenAI ChatGPT helped search the archives, identify the event, design and run tests, interpret measurements, draw figures and draft the text.

## Corrections

- 2027-01-01: Clarified the evidence for recurrence and added the December 2026 count. Measurements and candidate status are unchanged.
