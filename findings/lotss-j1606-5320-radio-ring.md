---
id: lotss-j1606-5320-radio-ring
name: J1606+5320
short_description: "A faint radio ring appears in three LOFAR observations"
claim: "The catalogued radio emission near J1606+5320 shows a roughly 13″-radius rim at 144 MHz. The rim is brighter than the center and exterior in three LoTSS pointings. The source remains unclassified."
claim_type: morphology candidate
kind: ring-shaped radio source candidate
uat: ["Radio continuum emission", "Sky surveys"]
moving: false
discoverer: "Erich Hixson (@gostorm21)"
discovered_date: "2026-12-27"
viewer: figure
images:
  cutout: findings/assets/lotss-j1606-5320-radio-ring/j1606.webp
  cutout_label: "LoTSS DR3 · 144 MHz · 6″ beam · north up, east left"
  crosshair: false
  fov_arcsec: 78
  figure: findings/assets/lotss-j1606-5320-radio-ring/pointings.webp
  figure_caption: "The three 2016 images contribute to the discovery mosaic. Each bar measures one section of the rim. Some barely clear the orange reference line. Adjacent sections share signal through the telescope beam."
coords:
  ra_deg: 241.5881
  dec_deg: 53.3340
identifiers: ["J1606+5320", "ILTJ160621.51+532007.6", "ILTJ160621.42+531952.6"]
summary_rows:
  - label: Rim radius tested
    value: "13″"
    dim: "6″ beam"
  - label: Pointings
    value: "3"
    dim: "March to May 2016"
  - label: 144 MHz aperture flux
    value: "5.30 mJy"
    dim: "0.35 mJy local scatter"
reproduce:
  command: "python3 findings/code/lotss-j1606-5320-radio-ring/remeasure.py --fetch"
  files:
    - path: findings/code/lotss-j1606-5320-radio-ring/README.md
      label: Methods, archive queries, limitations and observatory credits
    - path: findings/code/lotss-j1606-5320-radio-ring/remeasure.py
      label: Fetch the public data and repeat the measurements
    - path: findings/code/lotss-j1606-5320-radio-ring/sectors.csv
      label: Brightness in the center, exterior and twelve rim sectors
    - path: findings/code/lotss-j1606-5320-radio-ring/sensitivity.csv
      label: Effects of changing center, radius and sector orientation
    - path: findings/code/lotss-j1606-5320-radio-ring/comparison.csv
      label: The same shape test on J1606 and twelve other search picks
  data_inputs: "LoTSS DR3 high- and low-resolution mosaics and three individual pointing images from lofar-surveys.org. The comparison list contains the original search positions."
credit:
  observed_by: "LOFAR Surveys Key Science Project"
  measured_by: "Erich Hixson, with Codex for the image and catalogue checks"
  found_by: "Erich Hixson, with Claude for the initial search"
data:
  survey: LoTSS
  release: DR3
  usage_rules: "Public LoTSS data. Shimwell et al. (2026) and facility acknowledgments in README.md."
known_check:
  date: "2026-12-28"
  sources:
    - "Skydex index, related radio catalogues and pull requests"
    - "de Gasperin et al. 2026, Table 1, and searches by position name and catalogue identifiers"
    - "VizieR LoTSS DR2, DR3 and Mostert et al. 2024"
    - "CatWISE2020, Legacy Surveys DR8 photo-z catalogue, SDSS DR16 and Pan-STARRS1"
  result: "Known radio emission. No previous ring description located in the sources checked. A CatWISE source lies near the southern radio component. SIMBAD and NED queries failed, so the literature check is incomplete."
reported_to: "not yet"
---

## Plain-language summary

Three LOFAR observations show a faint ring of radio emission with two bright patches along its southern edge. The ring could trace bent jets from a nearby galaxy, and we have yet to identify what powers it.

## Introduction

[LoTSS DR2 and DR3](https://lofar-surveys.org/dr3_release.html) already catalogue radio emission here. We found no description of its ring shape in the [published DR3 search for odd radio circles](https://arxiv.org/abs/2602.18294) or in the Skydex entries we checked.

## Methods

A neural network trained on simulated rings flagged this position in a search of LoTSS DR3. We chose the center and 13″ radius on the combined image, then kept them fixed in three contributing observations. We split the rim into twelve equal sectors and compared each sector's median brightness with the medians of the central disk and an outer annulus.

## Results

At the adopted geometry, all twelve sectors were brighter than both reference regions in each observation. The table gives brightness relative to local background scatter, with the rim measured as the median of the twelve sector values.

| Observation | Center | Exterior | Rim |
|:--|--:|--:|--:|
| 11 March 2016 | 0.30 | 0.71 | 2.49 |
| 7 April 2016 | 1.16 | 0.78 | 3.05 |
| 18 May 2016 | 0.88 | 0.99 | 2.35 |

The 20″ map gives 5.30 mJy within 28″ of the center, with 0.35 mJy scatter across 80 nearby apertures.

## Discussion

The observations share the original selection, and the 6″ beam blurs adjacent sectors together. Shifting the center by 3″ and varying the radius and sector boundaries left as few as eight sectors above both reference levels. One of twelve other search picks scored higher in a separate comparison, so a dim middle alone cannot distinguish an odd radio circle from a bent radio galaxy.

A [CatWISE](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=II/365) infrared source lies 0.69″ from the DR3 position of a southern radio component. A deeper radio image at 1–2″ resolution could reveal whether jets connect that position to the bright patches or whether a continuous rim persists between them.
