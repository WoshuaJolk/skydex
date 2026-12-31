---
id: bd-39-4926-companion-mass-gaia-dr4
name: "The Companion of the Dying Star BD+39 4926 Has About 1.6 Solar Masses"
short_description: "Gaia's tilt and published speeds give the unseen companion 1.4 to 1.8 solar masses, not 4.0"
claim: "Gaia DR4 gives the 871-day orbit of the post-AGB star BD+39 4926 a tilt of 129.8 +/- 1.2 deg. With the published speeds (arXiv:1810.01842) the unseen companion has 1.57 +/- 0.05 solar masses for a star of 0.6, or 1.37 to 1.75 for 0.4 to 0.8, without using the distance. The 4.02 solar masses listed for it in an earlier Skydex catalogue would need a star of 4.9 solar masses, far above the mass of a post-AGB star."
claim_type: audit
kind: literature-correction
uat:
  - "Post-asymptotic giant branch stars"
  - "Astrometric binary stars"
  - "Spectroscopic binary stars"
  - "Stellar masses"
moving: false
coords:
  ra_deg: 341.546760
  dec_deg: 40.107297
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-30"
viewer: data-plot
identifiers:
  - "BD+39 4926"
  - "Gaia DR4 1932229409071269248"
  - "Oomen et al. 2018 (arXiv:1810.01842)"
summary_rows:
  - label: "Tilt of the orbit"
    value: "129.8 +/- 1.2 deg"
    dim: "Gaia DR4 orbit; our own fit gives 130.5 +/- 1.3"
  - label: "Companion's mass"
    value: "1.57 +/- 0.05 solar masses"
    dim: "for a star of 0.6; error from the tilt only"
  - label: "Range for a star of 0.4 to 0.8"
    value: "1.37 to 1.75 solar masses"
    dim: "speeds and tilt, no distance"
  - label: "Lowest mass known before"
    value: "1.03 solar masses"
    dim: "edge-on limit from the 2018 speeds, for a star of 0.6"
  - label: "Mass listed in a Skydex catalogue"
    value: "4.02 solar masses"
    dim: "needs a star of 4.9"
viewer_data:
  plot:
    mode: scatter
    x_label: "Mass of the post-AGB star (Suns)"
    y_label: "Mass of the companion (Suns)"
    series:
      - label: "speeds with Gaia's tilt"
        color: "#2563eb"
        style: line
        points: [[0.30, 1.261], [0.45, 1.424], [0.60, 1.571], [0.75, 1.705], [0.90, 1.830], [1.05, 1.948], [1.20, 2.060], [1.35, 2.167], [1.50, 2.269], [1.65, 2.368], [1.80, 2.464], [1.95, 2.556], [2.10, 2.646], [2.25, 2.734], [2.40, 2.819], [2.55, 2.903], [2.70, 2.984], [2.85, 3.064], [3.00, 3.143], [3.15, 3.220], [3.30, 3.295], [3.45, 3.369], [3.60, 3.443], [3.75, 3.515], [3.90, 3.585], [4.05, 3.655], [4.20, 3.724], [4.35, 3.792], [4.50, 3.859], [4.65, 3.926], [4.80, 3.991], [4.95, 4.056], [5.10, 4.120], [5.25, 4.183], [5.40, 4.246]]
      - label: "post-AGB star of 0.4 to 0.8"
        color: "#a855f7"
        points: [[0.4, 1.37], [0.5, 1.47], [0.6, 1.57], [0.7, 1.66], [0.8, 1.75]]
      - label: "catalogue value"
        color: "#ea580c"
        points: [[4.90, 4.02]]
reproduce:
  command: "python3 findings/code/bd-39-4926-companion-mass-gaia-dr4/check_bd39_4926.py"
  files:
    - path: findings/code/bd-39-4926-companion-mass-gaia-dr4/check_bd39_4926.py
      label: "Orbit fit and companion's mass (Python with numpy, a few seconds)"
    - path: findings/code/bd-39-4926-companion-mass-gaia-dr4/gaia_visits.csv
      label: "Gaia DR4 position for each of 116 visits"
  data_inputs: "Gaia DR4 epoch astrometry and orbit table (ESA archive); speeds orbit from arXiv:1810.01842. The orbit values are entered in the script as constants."
credit:
  observed_by: "ESA Gaia; HERMES spectrograph on the Mercator telescope (published speeds)"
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
    - "arXiv and Zenodo, 2026-12-30"
    - "Skydex findings on GitHub, 2026-12-30"
    - "SIMBAD (mirror simbad.idia.ac.za), papers listed for each star since 2015, 2026-12-31"
  result: "No earlier report found that combines the Gaia tilt with the published speeds. Gaia DR4 itself tabulates the orbit. The Skydex findings gaia-dr4-spherex-channel0-cl2-falsification-audit and gaia-dr4-wave2-uv-giant-audit-and-rvs-refutations by Naman Dhakad list the star, the first with a companion of 4.02 solar masses."
reported_to: "not yet"
---

## Plain-language summary
BD+39 4926 is a star near the end of its life. It has lost most of its mass and is on its way to becoming a white dwarf. It circles an unseen companion every 2.4 years. Gaia now shows how the orbit is tilted, which turns the known speeds into a mass. The companion has about 1.6 times the mass of the Sun. A list made this month has it as an unconfirmed candidate with 4 solar masses, using Gaia's mass for a normal star.

## Introduction
The orbit was found by Kodaira et al. in 1970. Oomen et al. (arXiv:1810.01842) refined it from speeds: 871.7 +/- 0.4 days, nearly circular. Speeds alone give only a lower limit for the companion, 1.03 solar masses if the star has 0.6.

Gaia DR4 lists an orbit with the tilt. Its table of masses gives the star 4.67 and the companion 3.89 solar masses. Those values come from comparing the star with models of normal stars. A post-AGB star is far brighter than its mass suggests, because it shines from a thin shell around a small core.

## Methods
We fitted an orbit to 116 Gaia DR4 visits without using Gaia's own solution, as a check of the tilt. We then combined the speeds with Gaia's tilt. This gives the companion's mass for any assumed mass of the star and does not depend on the distance or on how bright the companion is, as long as the speeds are those of the star.

## Results
Our fit gives 871.6 +/- 3.5 days and a tilt of 130.5 +/- 1.3 degrees, in agreement with Gaia. The chi-square falls from 8,417 without an orbit to 103 for 104 degrees of freedom, after adding an error of 0.032 mas to each visit.

The companion has 1.37, 1.57 or 1.75 solar masses for a star of 0.4, 0.6 or 0.8. To reach 4.02 it would need a star of 4.9. The mirror image of the tilt, 50 degrees, gives the same masses.

The size of the orbit on the sky gives a second estimate that does depend on the distance. For a dark companion it is 1.84 solar masses with the listed parallax and 1.37 with the correction that Gaia suggests for it. The speeds lie between the two. They match at a parallax of 0.378 mas.

## Discussion
A companion of this mass can be a normal star, which would be lost in the light of the bright post-AGB star, or a heavy white dwarf or neutron star. The orbit does not decide between them. Companions of post-AGB stars in such orbits are usually thought to be normal stars. Flanagan (Zenodo 25795535) makes a similar argument for five other hot stars with heavy companions in Gaia DR4 and does not list BD+39 4926.

The mass of the star is assumed, not measured, and is the main uncertainty. Oomen et al. note that some stars of this kind may have left the red giant branch early instead. A star of 0.3 to 0.45 solar masses would lower the companion to 1.3 to 1.4. The two parallax values show that the distance is still uncertain by more than its formal error.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
