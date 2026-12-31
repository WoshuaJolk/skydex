---
id: two-neutron-star-candidates-barium-dwarfs-gaia-dr4
name: "One of Two Neutron-Star Candidates Is Lighter in Gaia DR4"
short_description: "Gaia DR4 lowers one companion to about 1.1 solar masses; the other stays near the white dwarf limit"
claim: "Two barium dwarfs were put forward as possible hosts of neutron stars from Gaia DR3 orbits (arXiv:2512.07972). From the individual Gaia DR4 positions, the companion of Gaia 1386979565629462912 has 1.09 (1.01 to 1.24) solar masses, not 1.6 +/- 0.2, on a 1006 d orbit of eccentricity 0.25, not about 870 d and 0.76. The companion of Gaia 5648541293198448512 has 1.51 (1.41 to 1.65) solar masses, or 1.36 (1.28 to 1.48) with the parallax corrected, so it can lie on either side of 1.4."
claim_type: audit
kind: literature-correction
uat:
  - "Astrometric binary stars"
  - "Barium stars"
  - "Neutron stars"
  - "White dwarf stars"
moving: false
coords:
  ra_deg: 244.108159
  dec_deg: 46.950104
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-31"
identifiers:
  - "Gaia DR4 1386979565629462912"
  - "Gaia DR4 5648541293198448512"
  - "2MASS J16162598+4657006"
  - "2MASS J09070078-2643474"
  - "Yamaguchi et al. (arXiv:2512.07972)"
  - "Hallakoun et al. (arXiv:2601.08903)"
summary_rows:
  - label: "Companion of 1386979565629462912"
    value: "1.09 solar masses (1.01 to 1.24)"
    dim: "0.98 with corrected parallax; published 1.61 +/- 0.22"
  - label: "Its orbit"
    value: "1006 +/- 13 d, eccentricity 0.25 +/- 0.10"
    dim: "published 873 d, 0.76"
  - label: "Companion of 5648541293198448512"
    value: "1.36 to 1.51 solar masses"
    dim: "corrected and listed parallax; published 1.50 +/- 0.23"
  - label: "Its orbit"
    value: "1099 +/- 4 d, eccentricity 0.68 +/- 0.02"
    dim: "published 960 d, 0.71"
reproduce:
  command: "python3 findings/code/two-neutron-star-candidates-barium-dwarfs-gaia-dr4/check_ns_candidates.py"
  files:
    - path: findings/code/two-neutron-star-candidates-barium-dwarfs-gaia-dr4/ns_companion_mass.csv
      label: The numbers in the chart
    - path: findings/code/two-neutron-star-candidates-barium-dwarfs-gaia-dr4/check_ns_candidates.py
      label: "Orbit fits and companion masses (Python with numpy, about a minute)"
    - path: findings/code/two-neutron-star-candidates-barium-dwarfs-gaia-dr4/orbit.py
      label: "Orbit fitter used by the script"
    - path: findings/code/two-neutron-star-candidates-barium-dwarfs-gaia-dr4/visits_1386979565629462912.csv
      label: "Gaia DR4 position for each of 78 visits to the first star"
    - path: findings/code/two-neutron-star-candidates-barium-dwarfs-gaia-dr4/visits_5648541293198448512.csv
      label: "Gaia DR4 position for each of 100 visits to the second star"
  data_inputs: "Gaia DR4 epoch astrometry, source, orbit and mass tables (ESA archive); star masses and earlier orbits from arXiv:2512.07972 and the table in arXiv:2601.08903, entered in the script as constants."
credit:
  observed_by: "ESA Gaia; Keck HIRES (published spectra)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC."
known_check:
  date: "2026-12-31"
  sources:
    - "arXiv and Zenodo by Gaia number, 2026-12-31"
    - "Skydex findings and their data files on GitHub (commit 26525d715), 2026-12-31"
    - "SIMBAD (mirror simbad.idia.ac.za), 2026-12-31"
    - "Text of arXiv:2512.07972, 2601.08903 and 2612.42178, 2026-12-31; the full machine-readable table of 2612.42178 was not seen"
    - "Gaia DR4 orbit and mass tables, and the GAMS catalogue of arXiv:2612.15890 (tap.gams-triage.org), 2026-12-31"
  result: "The DR4 orbits and masses are public: Gaia DR4 lists 0.71 to 1.04 solar masses for the first companion and 1.35 (1.25 to 1.45) for the second, and the GAMS catalogue lists both stars. No text found that compares them with the neutron-star suggestion. The Skydex finding gaia-dr4-dark-companions-third-stars lists the second star in a data file."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/two-neutron-star-candidates-barium-dwarfs-gaia-dr4/ns_companion_mass.csv", "x": "star_mass", "line": ["g1386", "g5648", "limit"]}
    mode: "scatter"
    x_label: "Mass of the visible star (Suns)"
    y_label: "Companion's mass (Suns)"
    series:
      - label: "Companion of 1386979565629462912"
        style: line
        points:
          [[0.6, 0.8441], [0.65, 0.8755], [0.7, 0.9061], [0.75, 0.9358], [0.8, 0.9649], [0.85, 0.9932], [0.9, 1.0209], [0.95, 1.0481],
           [1, 1.0747], [1.05, 1.1009], [1.1, 1.1265], [1.15, 1.1518], [1.25, 1.201], [1.35, 1.2489], [1.4, 1.2723]]
      - label: "Companion of 5648541293198448512"
        style: line
        points:
          [[0.6, 1.2408], [0.65, 1.281], [0.7, 1.3201], [0.75, 1.3582], [0.8, 1.3954], [0.85, 1.4317], [0.9, 1.4673], [0.95, 1.5022],
           [1, 1.5364], [1.05, 1.5699], [1.15, 1.6353], [1.25, 1.6986], [1.3, 1.7296], [1.4, 1.7902]]
      - label: "1.4 solar masses"
        style: line
        points:
          [[0.6, 1.4], [1.4, 1.4]]
---

## Plain-language summary
Two stars rich in barium have unseen companions that were suggested, with caution, to be neutron stars. The suggestion rested on orbits from Gaia's previous release. The new data change one case clearly: the companion is about as heavy as the Sun, which a white dwarf can easily be. The other stays close to the dividing line of 1.4 solar masses.

## Introduction
Yamaguchi and co-workers (arXiv:2512.07972) identified two barium dwarfs whose companions might exceed 1.4 solar masses: 1.6 +/- 0.2 for Gaia 1386979565629462912 and 1.5 +/- 0.3 for Gaia 5648541293198448512. They cautioned that the Gaia DR3 orbits had not been validated and that both could be massive white dwarfs. Hallakoun and co-workers (arXiv:2601.08903) also ask for independent checks.

## Methods
For each star we averaged the Gaia DR4 positions within each visit and fitted a position, a straight motion, a parallax and one orbit, searching periods from 10 to 4000 d. For the first star an extra error of 0.154 mas per visit was needed. We then held the earlier period and eccentricity. The companion mass follows from the size of the orbit, the period, the parallax and the mass of the visible star, assuming that the companion gives no light. Results are given with Gaia's parallax and with the parallax corrected for its estimated bias.

## Results
**Gaia 1386979565629462912.** The orbit has 1006 +/- 13 d, eccentricity 0.25 +/- 0.10, size 0.983 +/- 0.052 mas and tilt 87 deg. Holding the earlier period and eccentricity raises chi-square by 121. For a visible star of 1.03 solar masses the companion has 1.09 (1.01 to 1.24, 68 percent range), or 0.98 with the corrected parallax. Gaia DR4's mass for the visible star, 0.84, gives 0.99 and 0.88. About 2 percent of the draws with the listed parallax exceed 1.4.

**Gaia 5648541293198448512.** The orbit has 1099 +/- 4 d, eccentricity 0.68 +/- 0.02, size 1.73 mas and tilt 107 deg. Holding the earlier period and eccentricity raises chi-square by about 1400. For a visible star of 0.96 solar masses the companion has 1.51 (1.41 to 1.65) with the listed parallax and 1.36 (1.28 to 1.48) with the corrected one. The share of draws above 1.4 falls from 87 to 43 percent between the two.

## Discussion
A companion that shines would have to be heavier still to explain the same motion, but a normal star of this mass would outshine the visible dwarf. A pair of fainter objects in place of one companion is not tested here. The first star needs an extra error of 0.154 mas per visit, which may mean that one orbit does not describe all of its motion. The second star remains open: the answer depends on the parallax correction and on the mass of the visible star. Radial velocities over part of an orbit would test both orbits without the parallax.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
