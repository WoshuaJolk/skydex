---
id: hipass-j1917-11-recombination
name: "HIPASS J1917+11 and the missing galaxy in the Zone of Avoidance"
short_description: "Two extra radio peaks suggest a Milky Way nebula accounts for a missing galaxy signal"
claim: "The 4542.4 km/s catalogue line of HIPASS J1917+11 is a candidate Galactic H167α detection. Separate H166α and H168α peaks in the same Parkes spectrum fall in the channels predicted from Arecibo observations of G046.495−00.241."
claim_type: link
kind: "Candidate Galactic recombination line in an H I catalogue"
uat: ["H II regions", "Radio spectroscopy", "H I line emission"]
moving: false
discoverer: "@uson1x"
discovered_date: "2026-12-26"
viewer: figure
images:
  survey: dss2
  fov_arcsec: 2400
  crosshair: false
  figure: findings/assets/hipass-j1917-11-recombination/parkes.png
  figure_caption: "Individual ATNF Parkes spectra at the catalogue position after local baseline fitting. The left column gives the peak channel frequencies and their apparent H I velocities. Maps show fitted peaks across a grid of requests spaced 8′ apart."
coords:
  ra_deg: 289.35
  dec_deg: 11.886944444444444
identifiers:
  - "HIPASS J1917+11"
  - "WISE H II G046.495-00.241"
  - "GLOSTAR G046.495-0.252"
summary_rows:
  - label: "Northern HIPASS"
    value: "4542.4 km/s"
    dim: "Catalogue H I half-power centre"
  - label: "H II region"
    value: "2.89′ away"
    dim: "Parkes beam 15.5′"
  - label: "Arecibo SIGGMA"
    value: "+58.4 ± 0.2 km/s"
    dim: "Hydrogen recombination lines"
  - label: "H166α, H167α, H168α"
    value: "+54.1, +56.7, +53.6 km/s"
    dim: "Parkes peak channels, radio LSRK"
  - label: "Weaker companion"
    value: "75.3 mJy/beam"
    dim: "18.0 maximum in 28 offset positions"
reproduce:
  command: "python findings/code/hipass-j1917-11-recombination/audit.py"
  files:
    - path: findings/code/hipass-j1917-11-recombination/README.md
      label: "Methods, prior work, source credits and limits"
    - path: findings/code/hipass-j1917-11-recombination/archive.py
      label: "Retrieve public spectra, tables and the optional stacked cube"
    - path: findings/code/hipass-j1917-11-recombination/audit.py
      label: "Reproduce the association, line fits and controls"
    - path: findings/code/hipass-j1917-11-recombination/plot.py
      label: "Draw the three profiles and sampled maps"
    - path: findings/code/hipass-j1917-11-recombination/summary.json
      label: "Reference velocities, line measurements and robustness checks"
    - path: findings/code/hipass-j1917-11-recombination/pairs.csv
      label: "HIPASS and WISE H II pairs within 8′ with measured velocities"
    - path: findings/code/hipass-j1917-11-recombination/spectra.csv
      label: "Individual channels after local baseline subtraction"
    - path: findings/code/hipass-j1917-11-recombination/sky.csv
      label: "37 pointings and fitted amplitudes"
    - path: findings/code/hipass-j1917-11-recombination/shifts.csv
      label: "Reference and velocity-shifted fits at every position"
    - path: findings/code/hipass-j1917-11-recombination/sensitivity.csv
      label: "Sensitivity to fitting window, velocity and width"
  data_inputs: "ATNF HIPASS H480 spectra, HIPASS and related VizieR catalogues, WISE H II v3.0, SIGGMA and GLOSTAR, Parkes HIPASS+ZOA RRL cube v1.02."
credit:
  observed_by: "CSIRO ATNF Murriyang and the Multibeam Survey Working Group, Arecibo SIGGMA and VLA GLOSTAR teams."
  measured_by: "Wong et al., Meyer et al., Alves et al., Liu et al., Khan et al. and the WISE H II catalogue team. OpenAI Codex agents measured the individual HIPASS lines."
  found_by: "OpenAI Codex agents performed the association, analysis, independent review, plotting and writing under @uson1x's direction."
data:
  survey: "HIPASS, HIPASS+ZOA, WISE H II, SIGGMA, GLOSTAR"
  release: "ATNF HIPASS northern v1.0, NHICAT, WISE H II v3.0, Alves et al. v1.02"
  usage_rules: "Public archive measurements. Derived tables and figure only. ATNF acknowledgement and full source credits in the methods."
known_check:
  date: "2026-12-26"
  sources: ["NHICAT and NOIRCAT Table 3", "Donley et al. 2005", "EZOA 2019", "Alves et al. 2015", "SIGGMA", "GLOSTAR", "WISE H II", "NED", "SIMBAD", "arXiv", "OpenAlex", "Zenodo", "Skydex findings"]
  result: "Known H II region and known Parkes recombination-line background. EZOA explicitly discusses this missed HIPASS source near continuum. We found no earlier attribution of this catalogue entry to H167α in the sources checked."
reported_to: "not yet"
---

## Plain-language summary

The brightest Parkes galaxy signal missing from the Effelsberg catalogue in their shared patch of sky may come from a glowing cloud in the Milky Way. If the cloud produced the signal, hydrogen should emit two more radio lines at predictable frequencies, and both appear in the original Parkes spectrum.

## Introduction

[Wong et al. (2006)](https://arxiv.org/abs/astro-ph/0607491) list HIPASS J1917+11 with a 106 mJy peak and a positive narrowband follow-up flag. [NOIRCAT Table 3](https://doi.org/10.1111/j.1365-2966.2009.15436.x) reports a possible optical match without a measured velocity, and [Schröder et al. (2019)](https://arxiv.org/pdf/1908.05910#page=9) attribute the EZOA non-detection to nearby continuum emission.

## Methods

Among 5,317 northern and southern HIPASS entries, J1917+11 was the only narrow line (W50 ≤ 60 km/s) within 8′ of a [WISE H II region](https://astro.phys.wvu.edu/wise/) with a measured velocity. Reinterpreting its frequency as H167α gives +53.0 km/s at the half-power centre, close to [GLOSTAR's +58.08 ± 1.59](https://doi.org/10.26093/cds/vizier.36890081) and [Arecibo SIGGMA's +58.4 ± 0.2 km/s](https://doi.org/10.3847/1538-4365/aaef8e). We fitted the Arecibo profile broadened to Parkes resolution plus a local linear baseline in each of three separate [ATNF HIPASS](https://www.atnf.csiro.au/research/multibeam/release/) frequency windows.

## Results

Each channel nearest the Arecibo prediction is a local maximum. Excluding H167α, the weaker of the two fitted companions reaches 75.3 mJy/beam, versus maxima of 18.0 in 28 pointings offset by at least 16′ and 28.6 across 444 trials at shifted velocities.

| Line | Peak channel (MHz) | Radio LSRK (km/s) | Fitted peak (mJy/beam) |
| --- | ---: | ---: | ---: |
| H166α | 1424.563 | +54.1 | 99.2 |
| H167α | 1399.188 | +56.7 | 103.5 |
| H168α | 1374.438 | +53.6 | 75.3 |

## Discussion

The three lines favor Galactic emission as the main source of the catalogue signal. H166α lies near a noisy band edge, the controls overlap, and the 15.5′ beam could hide superposed 21 cm emission. Higher-resolution maps of the three transitions could isolate any additional component confined to 1399 MHz.
