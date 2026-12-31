---
id: psr-j1740-5340a-third-body-period-formula
name: "A Third-Body Formula for the Pulsar J1740-5340A Uses the Wrong Power"
short_description: "A 2003 paper's third-body period should rise as mass to the 3/4, and its mass limit drops to about 15 Earths"
claim: "Orosz and van Kerkwijk (2003, A&A 397, 237, p. 244) give the period of a possible third body around PSR J1740-5340A as 400 (f M3/0.1)^(3/2) (M/1.7)^(-1/2) yr. Their own two relations give a power of 3/4 and 2226 yr at f M3 = 0.1 solar masses. Their lower limit of 0.007 solar masses for a period above 7 yr becomes 4.4e-5/f. Later timing removes the need for a third body, so nothing about the pulsar changes."
claim_type: audit
kind: literature-correction
uat:
  - "Millisecond pulsars"
  - "Globular star clusters"
  - "Pulsar timing method"
moving: false
coords:
  ra_deg: 265.185917
  dec_deg: -53.678222
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-28"
identifiers:
  - "PSR J1740-5340A"
  - "NGC 6397"
  - "Orosz and van Kerkwijk 2003 (astro-ph/0210009)"
summary_rows:
  - label: "Power of f M3 in the period"
    value: "3/4"
    dim: "printed 3/2"
  - label: "Period at f M3 = 0.1 solar masses"
    value: "2226 yr"
    dim: "printed 400 yr"
  - label: "Lowest third-body mass for more than 7 yr"
    value: "4.4e-5 / f solar masses"
    dim: "printed 0.007; about 15 Earth masses at f = 1"
reproduce:
  command: "python3 findings/code/psr-j1740-5340a-third-body-period-formula/check_j1740.py"
  files:
    - path: findings/code/psr-j1740-5340a-third-body-period-formula/j1740_third_body_period.csv
      label: The numbers in the chart
    - path: findings/code/psr-j1740-5340a-third-body-period-formula/check_j1740.py
      label: "Printed and recomputed numbers, with two control systems (Python, no packages, seconds)"
  data_inputs: "Constants from the paper (spin period, period derivative, formulas), entered in the script."
credit:
  observed_by: "Parkes radio telescope (published timing); HST and VLT (published optical data)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "published literature"
  release: "A&A 397, 237 (2003)"
  usage_rules: "Numbers quoted from the published paper."
known_check:
  date: "2026-12-31"
  sources:
    - "Crossref, OpenAlex, arXiv and web search for an erratum, 2026-12-28"
    - "30 of the 39 works citing the paper (OpenAlex), 2026-12-28"
    - "SIMBAD paper list for the pulsar (mirror simbad.idia.ac.za), 2026-12-31"
    - "arXiv and Zenodo by pulsar name, and Skydex findings on GitHub (commit 26525d715), 2026-12-31"
  result: "No erratum or earlier correction found. None of the citing works that were opened repeats 400 yr or 0.007 solar masses."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/psr-j1740-5340a-third-body-period-formula/j1740_third_body_period.csv", "x": "f_m3_earths", "line": ["printed_yr", "corrected_yr", "seven_years"], "log": "xy"}
    mode: "scatter"
    x_label: "Third-body mass times f (Earth masses)"
    y_label: "Third-body period (years)"
    x_log: true
    y_log: true
    series:
      - label: "Printed formula"
        style: line
        points:
          [[3.329, 0.0004], [332946, 12649.1]]
      - label: "Corrected"
        style: line
        points:
          [[3.329, 2.29033], [2644.68, 341.89], [9383.68, 878.675], [23570.8, 1731.96], [52768.3, 3094.16], [105287, 4987.16], [187229, 7250.1], [264468, 8946.36],
           [332946, 10219.8]]
      - label: "7 years"
        style: line
        points:
          [[3.329, 7], [332946, 7]]
---

## Plain-language summary
In 2003 the pulsar J1740-5340A seemed to be slowing in a way that a distant third object could explain. A formula in one paper for how long that object would take to orbit has the wrong power in it. Corrected, a much lighter object would have been allowed. Later measurements showed that no third object is needed at all.

## Introduction
Orosz and van Kerkwijk modelled the light of the companion of PSR J1740-5340A in the cluster NGC 6397. In Section 4.1 they ask whether a third body could explain the measured slow-down of the pulsar.

## Methods
We recomputed the printed numbers from the paper's own two relations: the distance of the third body needed to produce the acceleration, and Kepler's third law. We ran the same code on two published triple systems, PSR B1620-26 and PSR J0337+1715, as controls.

## Results
The distance, 200 AU times the square root of f M3/0.1, is right (we find 207 AU). Put into Kepler's law it gives a period that rises as f M3 to the power 3/4, not 3/2, and equals 2226 yr at f M3 = 0.1 solar masses for a total mass of 1.7 plus M3 (2290 yr with 1.7 alone). The condition that the period exceed 7 yr then gives M3 above 4.4e-5/f solar masses, not 0.007/f. Both controls agree with their published values within 3 percent. We did not find where the number 400 comes from.

## Discussion
The paper's argument that a third body could explain the slow-down does not depend on the error. A later timing result, a period derivative of 4.0(9)e-20 (Possenti et al. 2005, ASP Conf. Ser. 328, 189), removes the excess slow-down, so no third body is required now. The correction therefore matters only to someone who reuses the formula or the mass limit. We read the arXiv version and an archived copy of the journal file.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
