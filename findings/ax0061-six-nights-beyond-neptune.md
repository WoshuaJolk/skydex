---
id: ax0061-six-nights-beyond-neptune
name: "Six nights trace a possible world beyond Neptune"
short_description: "An orbit fitted to five nights predicted a sixth Rubin sighting with a 0.16-arcsecond error."
claim: "Ten Rubin detections spanning 388 days fit a trans-Neptunian candidate with a perihelion of 44.65 ± 0.16 AU. Its identity and discovery priority remain open."
claim_type: "Unconfirmed moving-object candidate"
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
  - Kuiper belt
moving: true
discoverer: "Samir Mohammad (@eidolon3)"
discovered_date: "2026-12-27"
viewer: figure
images:
  cutout: null
  figure: findings/assets/ax0061-six-nights-beyond-neptune/orbit-check.webp
  figure_caption: "The upper line compares the fitted range of solar distances with Neptune’s average. Each bar below gives the largest position error on a night excluded from that fit."
coords: null
identifiers: ["AX0061"]
summary_rows:
  - label: "Observed arc"
    value: "388 days"
    dim: "Seven detections in 2025 and three in 2026"
  - label: "Closest approach to the Sun"
    value: "44.65 AU"
    dim: "Formal uncertainty ± 0.16 AU"
  - label: "Largest prediction error"
    value: "0.201″"
    dim: "Withholding one complete night at a time"
credit:
  observed_by: "NSF–DOE Vera C. Rubin Observatory, LSSTCam"
  measured_by: "Rubin Science Pipelines for the source measurements. Samir Mohammad for the linkage and orbit checks."
  found_by: "Samir Mohammad (@eidolon3), with OpenAI Codex assisting in the analysis. Team comparison records from Mithil Salunkhe, Wentao Li and Samir Mohammad."
data:
  survey: "NSF–DOE Vera C. Rubin Observatory, Legacy Survey of Space and Time"
  release: "Data Preview 2 (https://doi.org/10.71929/rubin/3382528) and the public 2026 alert stream"
  usage_rules: "Derived fit statistics and public alert references only. Checking the 2025 measurements requires Rubin data rights. https://rubinobservatory.org/for-scientists/data-policy"
known_check:
  date: "2026-12-28"
  sources:
    - "MPCORB, 27 December 2026, 1,604,111 entries. Local JPL SBDB and comet snapshots."
    - "MPC Isolated Tracklet File, same-epoch observations. Team records and Huang et al. Rubin catalog."
    - "Skydex tables with usable identifiers or timed positions. Local orbital comparison with the GCT catalog."
  result: "No match in these checks. No propagated MPCORB position came within 60 arcseconds at any of the ten measurements. Incomplete data and uncertain older orbits can hide a known object."
reported_to: "not yet"
reproduce:
  command: null
  files:
    - path: findings/code/ax0061-six-nights-beyond-neptune/night-checks.csv
      label: "Largest error on each omitted night, in arcseconds"
  repo: null
  data_inputs: "Public 2026 Rubin diaSourceId references 170635503096823920, 170635510076145759, 170666261040595143. With authorized DP2 access, compare unassociated 2025 DiaSources to the two public nights and refit after omitting each complete night. The aggregate table reproduces the bars."
---

## Plain-language summary

Ten faint points recorded over 388 days trace a possible object beyond Neptune. Even at its closest to the Sun, it would be nearly one and a half times as far out as [Neptune is on average](https://science.nasa.gov/neptune/facts/).

## Introduction

Both nights of public Rubin alerts for this candidate fell below the confidence threshold of our earlier search. We asked whether their positions fit a single orbit with detections from the previous year. We call this candidate **AX0061**.

## Methods

We linked three nights from [Rubin Data Preview 2](https://doi.org/10.71929/rubin/3377440) in 2025 to two nights of public alerts in 2026, then checked the intervening dates against the fitted orbit. That orbit predicted a fourth 2025 night with an error of **0.16″**. We refitted all ten measurements with planetary perturbations and light travel time, then repeated the fit six times, each time withholding an entire night.

## Results

The fit places AX0061 at 44.82 AU from the Sun at the first observation, on an orbit ranging from **44.7 to 58.1 AU**. The semimajor axis is 51.37 ± 0.10 AU, the inclination is 3.27°, and the root mean square position error is 0.105″. Across all eight ways to use just one measurement per night, the closest approach varied from 44.62 to 44.72 AU.

## Discussion

Five scrambled versions of the search produced one false track in total, and the extra night came from the same catalog. We found no counterpart in the records we checked, including [Huang et al.](https://huggingface.co/datasets/huangzs/decam-tno-candidates), but a catalog miss cannot establish discovery priority. The uncertainties are formal fit errors, and the decisive test is an independent image from another season.
