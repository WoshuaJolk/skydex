---
id: nsvs-02502726-third-star-absent-gaia-dr4
name: "No Third Star on a 2.5-Year Orbit at NSVS 02502726"
short_description: "Gaia sees no trace of the motion that the proposed third star would cause"
claim: "A third star on a 2.51-year orbit was proposed in 2013 to explain shifting eclipse times of the low-mass pair NSVS 02502726. It would swing the pair by at least 0.84 mas on the sky (0.72 at the lower edge of the published error). Gaia DR4 positions show 0.017 mas, as expected from noise, and an orbit of 0.05 mas would have been noticed."
claim_type: audit
kind: literature-correction
uat:
  - "Eclipsing binary stars"
  - "Eclipsing binary minima timing method"
  - "Low mass stars"
  - "Trinary stars"
moving: false
coords:
  ra_deg: 131.045952
  dec_deg: 54.396371
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-30"
viewer: data-plot
identifiers:
  - "NSVS 02502726"
  - "2MASS J08441103+5423473"
  - "TIC 445069009"
  - "Gaia DR4 1030389974598928768"
  - "Lee et al. 2013 (arXiv:1211.1105)"
summary_rows:
  - label: "Swing required"
    value: "0.84 mas"
    dim: "0.194 +/- 0.027 au at Gaia's distance, seen edge-on; larger for any other tilt"
  - label: "Swing found"
    value: "0.017 mas"
    dim: "Gaia DR4, 65 visits over 5.1 years"
  - label: "Smallest swing excluded"
    value: "0.05 mas"
    dim: "fewer than 1 in 1,000 noise copies hide it"
  - label: "Proposed third star"
    value: "at least 0.115 solar masses"
    dim: "Lee et al. 2013; period 2.51 yr"
  - label: "Light needed to hide it"
    value: "10 percent of the total"
    dim: "the 2013 paper gives 0.5 percent"
viewer_data:
  plot:
    mode: scatter
    x_label: "Period of the orbit (years)"
    y_label: "Size of the pair's orbit on the sky (mas)"
    series:
      - label: "found by Gaia"
        color: "#2563eb"
        points: [[1, 1.927], [1.15, 0.026], [1.3, 0.032], [1.45, 0.033], [1.6, 0.022], [1.75, 0.02], [1.9, 0.015], [2.05, 0.009], [2.2, 0.011], [2.35, 0.014], [2.5, 0.017], [2.65, 0.019], [2.8, 0.021], [2.95, 0.021], [3.1, 0.02], [3.25, 0.02], [3.4, 0.019], [3.55, 0.019], [3.7, 0.019], [3.85, 0.019], [4, 0.019]]
      - label: "required by the 2013 orbit"
        color: "#ea580c"
        points: [[2.51, 0.84]]
      - label: "0.05 mas, excluded"
        color: "#9ca3af"
        style: line
        points: [[1, 0.05], [4, 0.05]]
reproduce:
  command: "python3 findings/code/nsvs-02502726-third-star-absent-gaia-dr4/check_nsvs.py"
  files:
    - path: findings/code/nsvs-02502726-third-star-absent-gaia-dr4/check_nsvs.py
      label: "Orbit test and false orbits (Python with numpy, a few seconds)"
    - path: findings/code/nsvs-02502726-third-star-absent-gaia-dr4/gaia_visits.csv
      label: "Gaia DR4 position for each of 65 visits"
  data_inputs: "Gaia DR4 epoch astrometry (ESA archive). The published orbit is entered in the script as constants."
credit:
  observed_by: "ESA Gaia"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC."
known_check:
  date: "2026-12-31"
  sources:
    - "Zenodo by star name and Skydex findings by star name and Gaia number (commit 9c956ee79), 2026-12-31"
    - "arXiv (abstract search) and Zenodo by star name, 2026-12-30"
    - "Local copy of Skydex findings, text and data tables, by name and Gaia number, 2026-12-31 02:41 UTC; titles of later commits to 03:49 UTC"
    - "SIMBAD (mirror simbad.idia.ac.za), papers listed for each star since 2015, 2026-12-31"
    - "Zenodo record 25704062 (Gaia tests of eclipse-timing claims): star not listed"
  result: "No earlier test of this third star with Gaia positions found."
reported_to: "not yet"
---

## Plain-language summary
NSVS 02502726 is a close pair of dwarf stars that eclipse each other. The eclipses do not keep perfect time. A 2013 paper suggested that a small third star, circling every two and a half years, moves the pair back and forth. Gaia would see that motion easily at this distance. It sees none, so the eclipse times need another explanation.

## Introduction
Eclipse times shift when a third star moves the pair towards us and away again, because the light has a shorter or longer way to travel. Lee et al. (2013, AJ 145, 16, arXiv:1211.1105) fitted a cycle of 2.51 +/- 0.06 years and 0.0011 days to 23 eclipse times and one published reference time. They derived an orbit of 0.194 +/- 0.027 au for the pair and a third star of at least 0.115 solar masses that gives 0.5 percent of the light. They called it hypothetical and wrote that more timings were needed. Wolf et al. (2016, A&A 587, A82) later preferred a period of 6.87 years.

## Methods
At Gaia's distance, 0.194 au is 0.84 mas on the sky. Any tilt other than edge-on makes the true orbit larger. We fitted 65 Gaia DR4 visits with a position, a straight motion and a parallax, then added a circular orbit of 2.51 years, the shape used in 2013. To learn what the test can detect, we added false orbits of known size to the data in random directions. For these copies we raised the errors by 0.024 mas, which explains all of the scatter without an orbit.

## Results
The fit without an orbit has a chi-square of 82.6 for 60 degrees of freedom. The orbit lowers it only to 80.0, with four more free numbers, and has a size of 0.017 mas. Noise alone gives 0.022 mas in the middle case. Periods from 2.39 to 2.63 years give the same answer.

With the required orbit added 500 times, chi-square without an orbit was always above 3,600. At the lower edge of the published error, 0.72 mas, it was always above 2,700. An orbit of 0.05 mas looked as small as ours in none of 1,000 copies.

A third star can hide the motion only if its own light balances that of the pair. For 0.115 solar masses that needs 10 percent of the total light, twenty times the share given in 2013.

## Discussion
The third star of the 2013 paper is ruled out for its published orbit, as long as it gives less than about 10 percent of the light. A circular orbit of 6.87 years, the period of Wolf et al., would need 0.54 mas and Gaia gives 0.036. Their orbit is eccentric and longer than Gaia's five years of data, so we do not count it as ruled out.

This result does not say what moves the eclipses. The 2013 paper modelled dark spots on both stars that changed with time, and spots can shift measured eclipse times. We did not examine the eclipse times here.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
