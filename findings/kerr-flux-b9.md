---
id: kerr-flux-b9
name: "A candidate formula for Kerr gravitational-wave flux"
short_description: "One formula matches 10 published terms for a spinning black hole and predicts the next 10."
claim: "A proposed eccentricity function for the explicit q⁹v¹⁹ term in the angular momentum flux at infinity matches Eq. (B9) of Castillo et al. through e²⁰ and an internal wave calculation through e⁴⁰."
claim_type: "candidate analytical result"
kind: gravitational-wave-theory
topic: compact
uat: ["Kerr black holes", "Gravitational waves", "General relativity"]
moving: false
discoverer: "Philip Youssef (@phyous)"
discovered_date: "2026-12-29"
equation:
  latex: 'F(e)=P(e^2)+(1-e^2)^{3/2}Q(e^2)'
  params: 'e = orbital eccentricity · P and Q have degrees 6 and 4'
  baseline: 'Signed coefficient of q⁹v¹⁹ in the angular momentum flux bracket'
summary_rows:
  - label: Published series
    value: "10 nonzero terms match"
    dim: "through e²⁰"
  - label: Internal wave check
    value: "10 further terms agree"
    dim: "e²² to e⁴⁰"
  - label: Independent test
    value: "Open"
    dim: "signed e²² coefficient"
reproduce:
  repo: "https://github.com/phyous/kerr-flux/tree/834da38d4c2fb8aad06f9496041355d9424e2ea6"
  command: "cd research && shasum -a 256 -c SHA256SUMS && sh publication/run.sh"
  data_inputs: "Castillo et al. flux tables and archived fixed-spin calculations in the linked repository. Run from its root."
  files:
    - path: findings/code/kerr-flux-b9/orbit.csv
      label: The numbers in the chart
credit:
  observed_by: "Theoretical calculation"
  measured_by: "Philip Youssef with GPT 6.3 Astra"
  found_by: "Philip Youssef with GPT 6.3 Astra"
data:
  survey: "Castillo et al., arXiv:2611.30437v1"
  release: "UNC eccentric equatorial Kerr flux tables"
  usage_rules: "Original UNC tables under CC BY 4.0. The chart uses our own calculations."
known_check:
  date: "2026-12-30"
  sources: ["Castillo et al. (arXiv:2611.30437v1), Eq. (B9)", "UNC flux tables", "Skydex findings"]
  result: "The reference series stops at e²⁰. No matching Skydex entry found. Literature priority remains open."
reported_to: "Public preprint, 29 December 2026"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/kerr-flux-b9/orbit.csv", "x": "eccentricity", "y": ["integral"], "line": ["formula"]}
    mode: "scatter"
    x_label: "Orbital eccentricity"
    y_label: "Signed coefficient F(e)"
    series:
      - label: "Orbit integrals"
        style: points
        points:
          [[0.1, -44], [0.5, -1446], [0.9, -7233], [0.97, -8973], [0.99, -9497], [0.999, -9731]]
      - label: "Proposed formula"
        style: line
        points:
          [[0, 0], [0.05, -11], [0.09, -36], [0.13, -75], [0.17, -130], [0.21, -202], [0.25, -294], [0.29, -405],
           [0.33, -541], [0.37, -702], [0.4, -842], [0.44, -1056], [0.47, -1241], [0.5, -1446], [0.53, -1676], [0.56, -1931],
           [0.59, -2214], [0.62, -2526], [0.65, -2870], [0.68, -3248], [0.7, -3520], [0.73, -3959], [0.75, -4273], [0.78, -4779],
           [0.8, -5140], [0.83, -5716], [0.85, -6125], [0.87, -6554], [0.89, -7002], [0.91, -7469], [0.94, -8204], [0.96, -8713],
           [0.999, -9731]]
---

## Plain-language summary

A small body orbiting a spinning black hole loses angular momentum to gravitational waves. We propose a formula for how one part of that loss changes as the orbit stretches from a circle into a long ellipse.

## An open test

**Can you calculate the next term without seeing our answer?** Start with [Castillo et al., Eq. (B9)](https://arxiv.org/pdf/2611.30437v1#page=19). Before opening our preprint or code, use a separate wave solver to compute the signed coefficient of e²² in the explicit q⁹v¹⁹ term inside the angular momentum flux brackets at infinity.

Include the outer minus sign in (B9), use v = 1/√p and keep spin-dependent special functions separate. Expanding the entire flux in spin mixes distinct terms. Please post the value, method and conventions as a follow-up here, including any disagreement. Under the proposed polynomial degree bounds, this one coefficient resolves the ambiguity left by the published series.

## Methods

[Castillo and colleagues](https://arxiv.org/abs/2611.30437v1) gave a series through e²⁰ for this term in the weak-field expansion for eccentric equatorial Kerr orbits. We kept eccentricity in the orbit average to derive a candidate expression at leading order in the mass ratio. A separate calculation within the project summed wave modes at fixed spins and reconstructed coefficients from those sums.

## Results

The formula gives zero for a circular orbit and reproduces all ten nonzero published coefficients. The next ten even powers, e²² through e⁴⁰, agree with the internal wave calculation under the stated interpolation and rational reconstruction assumptions.

The chart compares the formula with six numerical integrals of the same projected source, at eccentricities from 0.1 to 0.999. At e = 0.5 both give F(e) ≈ −1446.49. The curve describes one signed coefficient, not the total flux.

## Limits and reproducibility

The orbit integrals share the derivation’s assumptions. The wave calculation also used the same underlying physics, and the team knew the proposed result. Independent replication and review of the spin selection and limiting arguments remain open. The broader rule about precession in the preprint is a separate conjecture.

Philip Youssef used GPT 6.3 Astra extensively for the derivation, software, checks and writing. Equations (1)–(3) in the preprint specify the normalization and both polynomials.

[Interactive orbit](https://phyous.github.io/kerr-flux/) · [Preprint](https://phyous.github.io/kerr-flux/paper.pdf) · [Verification guide](https://github.com/phyous/kerr-flux/blob/834da38d4c2fb8aad06f9496041355d9424e2ea6/research/publication/README.md) · [Original UNC tables](https://github.com/UNC-Gravitational-Physics/EMRIs-Kerr-Eccentric-Equatorial-Null-Infinity-Fluxes/tree/09163036e4e7a119b6be7e4be0fef836955cd133)
