---
id: m13i-third-body-relation-audit
name: "The Third-Body Mass for Pulsar M13I, Corrected"
short_description: "A formula error made any third body around pulsar M13I look asteroid-sized; a star fits too, but not for long"
claim: "Section 4.5.1 of arXiv:2612.37356v1 uses P_out = 2 pi G M3 / a^(3/2), which does not have units of time, and concludes that a third body around pulsar M13I would most likely have an asteroid-like mass. With a = 1.07e-7 m/s^2, a 1e-24 solar-mass body would have to lie within 35 m of the pulsar, while one solar mass can supply the pull from up to 236 au in a circular orbit of about 2,100 yr."
claim_type: audit
kind: literature-correction
uat:
  - "Millisecond pulsars"
  - "Globular star clusters"
  - "Trinary stars"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-26"
viewer: data-plot
identifiers:
  - "PSR J1641+3627I (M13I)"
  - "Wang et al. 2026 (arXiv:2612.37356v1)"
  - "Research note, doi:10.5281/zenodo.25831886"
summary_rows:
  - label: "Acceleration"
    value: "1.07e-7 m/s^2"
    dim: "c x Pdot / P, if all of Pdot is a pull"
  - label: "Published third-body mass"
    value: "1e-24 to 1e-18 Msun"
    dim: "for periods of 1 to 1e6 yr"
  - label: "Distance of a 1e-24 Msun body"
    value: "35 m or less"
    dim: "inside the neutron star"
  - label: "One solar mass, corrected"
    value: "236 au, 2,100 yr"
    dim: "largest distance and longest circular period"
  - label: "Deciding test"
    value: "5.6e-10 s/s"
    dim: "growth of the 18.23-day orbit if the pull is real"
viewer_data:
  plot:
    mode: scatter
    x_label: "log10 outer orbital period (years)"
    y_label: "log10 third-body mass (solar masses)"
    series:
      - label: "corrected relation"
        color: "#2563eb"
        style: line
        points: [[0.408, -4.000], [1.158, -3.000], [1.907, -2.000], [2.648, -1.000], [2.986, -0.523], [3.320, 0.000], [3.567, 0.477], [3.769, 1.000], [3.914, 1.477]]
      - label: "relation as printed"
        color: "#ea580c"
        style: line
        points: [[0.880, -23.000], [1.880, -22.000], [2.880, -21.000], [3.880, -20.000]]
reproduce:
  command: "python3 findings/code/m13i-third-body-relation-audit/check_m13i.py"
  files:
    - path: findings/code/m13i-third-body-relation-audit/check_m13i.py
      label: "Both relations, the distance limits and the timing test (Python standard library only)"
  repo: "https://doi.org/10.5281/zenodo.25831886"
  data_inputs: "None beyond the published timing values (arXiv:2612.37356v1, Table 3 and Section 3.2)."
credit:
  observed_by: "Wang et al. (2026), FAST"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Literature audit"
  release: "Wang et al. (2026), arXiv version 1"
  usage_rules: "Derived from published values; no proprietary observations."
known_check:
  date: "2026-12-31"
  sources:
    - "Skydex findings (commit 9c956ee79) and arXiv version history, 2026-12-31"
    - "Skydex findings list on GitHub (file names), 2026-12-30"
    - "arXiv listing for M13I and version history of arXiv:2612.37356, 2026-12-30"
  result: "No Skydex entry, later paper version or published correction found."
reported_to: "Authors of arXiv:2612.37356 by email, 2026-12-27; Zenodo doi:10.5281/zenodo.25831886; no journal submission yet"
---

## Plain-language summary
The pulsar M13I is slowing down oddly fast, and one possible reason is the pull of a hidden third object. A recent paper said that object would be as light as an asteroid. That came from a formula error: a star would also fit, though passing stars would soon pull it away, and a planet would need a rare alignment.

## Introduction
If an outside body pulls on a pulsar, the pulsar appears to slow down or speed up. The size of the effect limits how heavy the body is and how far away it can be.

## Methods
We evaluated the printed relation with the published timing values and compared it with Newton's law of gravity combined with Kepler's third law, for circular orbits around a two solar-mass binary. We also drew 200,000 random tilts and phases for each mass, with the distance set so that the pull equals the measured one, to test the published limit on how fast the acceleration changes.

## Results
The printed relation returns the paper's own numbers (0.76 yr at 1e-24 solar masses, 7.6e20 yr at 0.001), so it was used as printed. The correct relation allows circular orbits of up to 14 yr for 0.001 solar masses, 2,100 yr for one and 8,200 yr for 30. Some circular orbits pass the timing limit at every one of these masses, about 0.07%, 11% and 34% of the random draws.

## Discussion
This corrects an argument; it does not show that a third body exists. A star at 236 au would be loosely bound and would survive for only about 10 to 25 million years on a circular orbit in the core of M13 (calculated in the research note), and an unusually energetic pulsar is not excluded, although archival Chandra images from 2006 show no X-rays from it. The research note gives that measurement. Eccentric orbits can be larger than the circular limits given here. Measuring whether its 18.23-day orbit is lengthening would separate the two cases. The paper's other results do not depend on this relation.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from a large language model (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
