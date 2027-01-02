---
id: pantheon-group-redshift-conventions
discoverer: "@citizenlee"
discovered_date: "2027-01-02"
moving: false
viewer: data-plot
name: Which velocity correction went into Pantheon+?
short_description: "Two Pantheon+ tables use different galaxy motions for the same supernovae, with little effect on cosmic expansion"
claim: "All 132 group redshifts in the auxiliary table fit the individual velocity correction within rounding. Only 66 fit the group correction. The distance file uses the group velocities. Switching tables in a fixed sample shifts a two-parameter Hubble fit by −0.019 km/s/Mpc."
claim_type: measurement
kind: Supernova redshift audit
topic: cosmology
uat: ["Type Ia supernovae", "Galaxy groups", "Hubble constant"]
hunt: resolve-hubble-tension
summary_rows:
  - label: Grouped supernovae
    value: "132"
    dim: "188 light curves in the distance file"
  - label: Incompatible with group velocity
    value: "66 auxiliary redshifts"
    dim: "Even allowing for rounding"
  - label: Effect on the expansion rate
    value: "−0.019 km/s/Mpc"
    dim: "Fixed sample and covariance"
credit:
  observed_by: "Surveys contributing to Pantheon+, SH0ES, Arecibo ALFALFA and FAST FASHI"
  measured_by: "Carr, Peterson, Brout, Scolnic, Riess, Haynes, Zhang and collaborators"
  found_by: "OpenAI Codex performed the analysis, adversarial checks and writing for @citizenlee."
data:
  survey: "Pantheon+ and SH0ES"
  release: "DataRelease 82af144, ALFALFA alpha.100 and FASHI DR2"
  usage_rules: "Public tables and light curve. Credits and exact sources in README.md and inputs.csv."
known_check:
  date: "2027-01-02"
  sources: ["Skydex and pull requests", "Pantheon+ release and issues", "Carr et al. 2022", "Peterson et al. 2022 and 2025", "Brout et al. 2022", "arXiv", "OpenAlex", "Zenodo"]
  result: "Individual and group corrections are established alternatives. I found no previous row-level reconciliation of these two public products or report of this particular SN 1981B override. The covariance order concern was raised separately in issue 17."
reported_to: "not yet"
reproduce:
  command: python3 findings/code/pantheon-group-redshift-conventions/check.py
  data_inputs: "Attached redshift comparisons, fitted parameters and weights. See README.md for a full rerun including the covariance and light curve."
  files:
    - path: findings/code/pantheon-group-redshift-conventions/README.md
      label: Methods, scope and source credits
    - path: findings/code/pantheon-group-redshift-conventions/inputs.csv
      label: Input file locations and integrity checks
    - path: findings/code/pantheon-group-redshift-conventions/derive.py
      label: Rebuild joins, radio comparisons and expansion fits
    - path: findings/code/pantheon-group-redshift-conventions/refit.py
      label: Refit the light curve under two redshifts
    - path: findings/code/pantheon-group-redshift-conventions/check.py
      label: Verify the tables and main sensitivity offline
    - path: findings/code/pantheon-group-redshift-conventions/audit.csv
      label: All 2,287 matched microwave background redshifts
    - path: findings/code/pantheon-group-redshift-conventions/groups.csv
      label: Individual, group and implied velocities
    - path: findings/code/pantheon-group-redshift-conventions/linked.csv
      label: Grouped supernovae in distance file order
    - path: findings/code/pantheon-group-redshift-conventions/aliases.csv
      label: Alternate identifiers checked by position
    - path: findings/code/pantheon-group-redshift-conventions/velocities.csv
      label: Chart offsets relative to group velocity
    - path: findings/code/pantheon-group-redshift-conventions/host.csv
      label: Radio measurements of NGC 4536
    - path: findings/code/pantheon-group-redshift-conventions/lightcurve.csv
      label: SN 1981B fits by band and redshift
    - path: findings/code/pantheon-group-redshift-conventions/influence.csv
      label: Data and weights for the main expansion test
    - path: findings/code/pantheon-group-redshift-conventions/sensitivity.csv
      label: Sample, covariance and calibrator checks
viewer_data:
  plot:
    made_from: {"file": "findings/code/pantheon-group-redshift-conventions/velocities.csv", "x": "predicted", "y": ["auxiliary", "release"]}
    mode: "scatter"
    x_label: "Individual minus group (km/s)"
    y_label: "Offset from group (km/s)"
    series:
      - label: "Auxiliary table"
        style: points
        points:
          [[47, 47.2], [0, -0.3], [0, 1.3], [-79, -78], [158, 157.8], [0, -1.3], [97, 96.9], [-3, -1.3],
           [0, 0.4], [-93, -92.7], [0, -0.5], [0, 1.2], [0, -0.3], [0, 0.6], [0, 1.1], [0, -1.1],
           [-366, -364.5], [0, 0], [0, 1.5], [0, 1.2], [-167, -167.9], [0, 0.7], [-145, -146.5], [0, -0.9],
           [0, -1.6], [67, 65.2], [0, -0.1], [-30, -29.1], [63, 63], [0, -0.9], [0, 1.8], [-22, -22.4],
           [-6, -5.4], [-121, -119.9], [-98, -98], [-438, -438], [461, 460.2], [91, 91.8], [0, -1.3], [-341, -341.6],
           [-72, -71.5], [260, 261], [0, 0.9], [-70, -70.8], [-151, -150], [0, 0.8], [0, -0.1], [0, -0.1],
           [-107, -107.4], [25, 24.3], [-11, -11.5], [0, 1.5], [0, 0.1], [120, 119.9], [-20, -19.8], [-244, -243.2],
           [390, 389.2], [0, -0.6], [391, 391.9], [577, 578.6], [0, -1.4], [-10, -9.9], [-241, -239.5], [138, 137.6],
           [0, -0.9], [0, 1.4], [0, 0.6], [0, 1], [-38, -36.3], [0, 0.3], [-53, -53.2], [0, -1.1],
           [-51, -50.4], [-123, -123.8], [-83, -84.1], [0, -1], [3, 2.7], [-140, -138.4], [0, 0.1], [-1, -1.3],
           [0, 1], [-1, 0.4], [-300, -299.9], [-79, -78.3], [0, 1.5], [17, 17.6], [-356, -357.1], [-263, -264.1],
           [-127, -127.9], [-83, -83.8], [0, -1.5], [0, -1.7], [0, 1.4], [31, 30.7], [0, 1.7], [0, 0.2],
           [136, 134.7], [0, 1.1], [0, 0.8], [20, 20.4], [0, 1.3], [62, 62.2], [-71, -70.3], [0, -0.8],
           [0, -1], [0, 0.8], [3, 2.5], [-3, -4.7], [0, 0.7], [0, 1.5], [0, -1.4], [0, -0.8],
           [327, 327.6], [49, 49.3], [29, 29.8], [0, 0.1], [220, 221.5], [0, 1], [0, 0.1], [16, 16],
           [0, -0.9], [0, -0.3], [-4, -2.7], [-123, -123.5], [0, 1.1], [194, 194.1], [85, 84.4], [0, 0.9],
           [0, -0.1], [1, 1.6], [119, 118.7], [0, 0.1]]
      - label: "Distance file"
        style: points
        points:
          [[47, 0.4], [0, 0.1], [0, 0.4], [-79, -0.4], [158, 0], [0, -0.2], [97, -0.4], [-3, 0.4],
           [0, -0.4], [-93, -0.2], [0, -0.4], [0, -0.4], [0, -0.2], [0, -0.3], [0, -0.1], [0, -0.4],
           [-366, 0.1], [0, 0.1], [0, 0.1], [0, 0.1], [-167, -0.5], [0, 0.1], [-145, 0.4], [0, -0.4],
           [0, -0.3], [67, 0], [0, -0.2], [-30, -0.5], [63, 0.1], [0, -0.3], [0, 0.5], [-22, 0.1],
           [-6, -0.1], [-121, -0.3], [-98, -0.2], [-438, -0.2], [461, 0.4], [91, 0.1], [0, 0], [-341, 0.2],
           [-72, -0.1], [260, -0.3], [0, -0.1], [-70, 0.4], [-151, 0.5], [0, -0.1], [0, -0.1], [0, -0.3],
           [-107, -0.4], [25, 0.1], [-11, -0.1], [0, 0.3], [0, 0.3], [120, 0.1], [-20, 0.3], [-244, -0.2],
           [390, -0.4], [0, -0.4], [391, 0.2], [577, 0.2], [0, -0.2], [-10, -0.4], [-241, 0.4], [138, -0.4],
           [0, 0.4], [0, 0.2], [0, -0.3], [0, 0], [-38, 0.1], [0, 0.2], [-53, 0.1], [0, -0.1],
           [-51, 0.2], [-123, 0.5], [-83, 0.2], [0, -0.4], [3, 0.1], [-140, 0.5], [0, -0.2], [-1, 0],
           [0, 0.5], [-1, 0.1], [-300, -0.2], [-79, -0.4], [0, 0.3], [17, 0], [-356, -0.3], [-263, 0.1],
           [-127, -0.4], [-83, 0.2], [0, -0.5], [0, -0.4], [0, 0.3], [31, 0.1], [0, 0.3], [0, 0.2],
           [136, -0.3], [0, 0.1], [0, 0], [20, -0.5], [0, 0], [62, -0.4], [-71, -0.2], [0, 0.3],
           [0, -0.2], [0, 0], [3, 0.5], [-3, 0.2], [0, -0.5], [0, 0.4], [0, 0], [0, -0.2],
           [327, 0.1], [49, -0.2], [29, -0.5], [0, 0.5], [220, -0.4], [0, -0.2], [0, 0.5], [16, -0.5],
           [0, 0.4], [0, -0.2], [-4, 0.3], [-123, 0.5], [0, 0.1], [194, -0.1], [85, 0.5], [0, -0.3],
           [0, 0.3], [1, 0], [119, 0.1], [0, -0.4]]
---

## Plain-language summary

Nearby galaxies move around inside groups while the universe expands. Astronomers try to separate those motions. Two public tables of exploding stars make different choices for the same galaxies. This matters for reproducing individual distances, but switching tables barely moves the expansion rate.

## Introduction

[Peterson and colleagues](https://arxiv.org/abs/2110.03487) studied how to correct a galaxy’s motion using either its own position or its group’s center. Which correction reproduces the [Pantheon+ distance file](https://arxiv.org/abs/2202.04077)?

## Methods

I matched the [auxiliary table](https://arxiv.org/abs/2112.01471) to the published corrections by identifier. For each grouped supernova I inferred the velocity needed to turn the group’s redshift in the cosmic microwave background frame into the tabulated expansion redshift. I allowed for rounding in all three columns.

The chart subtracts the listed group velocity from each quantity. The diagonal follows the individual correction. The horizontal series follows the group correction. Points overlap where the two agree.

## Results

The individual correction fits all 132 auxiliary group redshifts. The group correction fits 66. The distance file’s velocity matches the group value on all 188 corresponding light curves. For SN 2009fv the two corrections differ by 577 km/s. The expansion redshift goes from 0.02909 in the auxiliary table to 0.03108 in the distance file.

A separate check found one exception among 2,287 identifiers. For SN 1981B the published replacement redshift in the microwave background frame is 0.003502, against 0.007157 in the auxiliary table. Two radio telescopes put its host NGC 4536 at 1,804 km/s relative to the Sun, close to the original light curve’s 1,802 km/s. The distance file gives 708 km/s in that frame.

## Discussion

Using the auxiliary group redshifts in a fixed fit of 77 calibrator and 277 expansion measurements changed the Hubble constant by −0.019 km/s/Mpc. A wider sample gave +0.012. Both shifts are small compared with the Hubble tension.

SN 1981B gets its distance from Cepheid stars, so replacing its redshift alone has no effect at fixed brightness. An illustrative refit of its light curve changed standardized brightness by 0.017 magnitude, equivalent to +0.012 km/s/Mpc in this test. The shift depends on the filters. The reason for the replacement remains unclear. For replication, use the redshifts in the distance file.
