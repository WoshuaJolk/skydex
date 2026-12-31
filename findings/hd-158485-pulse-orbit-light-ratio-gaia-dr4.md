---
id: hd-158485-pulse-orbit-light-ratio-gaia-dr4
name: "The Two Pulsating Stars of HD 158485 Shine Almost Equally"
short_description: "Gaia positions fit the 383-day pulse orbit; the two stars are much closer in brightness than expected"
claim: "The individual Gaia DR4 positions of HD 158485 agree with the 383 d orbit found from its pulsations (arXiv:2610.14371) and prefer it over the 41.7 d orbit that Gaia DR4 lists as its main solution. The light centre moves by only 0.171 +/- 0.007 mas, so the light ratio of the two stars is 0.77 (0.69 to 0.86) or 0.87 (0.78 to 0.97), not the 0.42 expected from their masses."
claim_type: audit
kind: literature-correction
uat:
  - "Astrometric binary stars"
  - "Delta Scuti variable stars"
  - "Timing variation methods"
  - "Orbit determination"
moving: false
coords:
  ra_deg: 261.520069
  dec_deg: 58.651969
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-29"
identifiers:
  - "HD 158485"
  - "HIP 85317"
  - "HR 6514"
  - "TIC 198456033"
  - "Gaia DR4 1434752727380965760"
  - "Lv et al. 2026 (arXiv:2610.14371)"
  - "Research note, doi:10.5281/zenodo.25833604"
summary_rows:
  - label: "Orbital period"
    value: "382.80 +/- 0.78 d"
    dim: "from the pulsations (arXiv:2610.14371); Gaia DR4 main solution 41.7 d"
  - label: "Motion of the light centre"
    value: "0.171 +/- 0.007 mas"
    dim: "92 passes"
  - label: "Light ratio of the two stars"
    value: "0.77 or 0.87"
    dim: "published expectation 0.42"
  - label: "Tilt of the orbit"
    value: "45 deg (26 to 56)"
    dim: "95 percent range; weakly fixed"
reproduce:
  command: "python3 findings/code/hd-158485-pulse-orbit-light-ratio-gaia-dr4/check_hd158485.py"
  files:
    - path: findings/code/hd-158485-pulse-orbit-light-ratio-gaia-dr4/hd158485_light_ratio.csv
      label: The numbers in the chart
    - path: findings/code/hd-158485-pulse-orbit-light-ratio-gaia-dr4/check_hd158485.py
      label: "Joint fit of positions and pulse orbit (Python with numpy, about a minute)"
    - path: findings/code/hd-158485-pulse-orbit-light-ratio-gaia-dr4/hd158485_transits.csv
      label: "Gaia DR4 position for each of 92 passes"
    - path: findings/code/hd-158485-pulse-orbit-light-ratio-gaia-dr4/hd158485_timing_samples.csv
      label: "Resampled times of closest approach measured from TESS"
  data_inputs: "Gaia DR4 epoch astrometry (ESA archive); period, eccentricity and delays from arXiv:2610.14371; time of closest approach measured by us from 43 TESS sectors (MAST) and given as samples. Measuring that time is not part of the script."
credit:
  observed_by: "ESA Gaia; NASA TESS"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC. Public TESS data, NASA/MAST."
known_check:
  date: "2026-12-31"
  sources:
    - "arXiv by name and number, 2026-12-31"
    - "Zenodo by name, 2026-12-31 (the one match on the star is our own note, record 25833604)"
    - "Skydex findings and data files on GitHub (commit 26525d715), 2026-12-31"
    - "SIMBAD paper list for the star (mirror simbad.idia.ac.za), titles since 2015, 2026-12-31"
  result: "No earlier work found that compares the pulse times of the star with the Gaia DR4 positions. arXiv:2610.14371 found the 383 d orbit from the pulsations. The Skydex finding gaia-dr4-long-orbits-hipparcos-test lists the Gaia 380.5 d solution as a control and does not reject it."
reported_to: "Zenodo doi:10.5281/zenodo.25833604; no journal submission yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-158485-pulse-orbit-light-ratio-gaia-dr4/hd158485_light_ratio.csv", "x": "light_ratio", "line": ["tilt45", "tilt32", "measured"]}
    mode: "scatter"
    x_label: "Brightness of star B over star A"
    y_label: "Motion of the light centre (mas)"
    series:
      - label: "Expected motion, tilt 45 deg"
        style: line
        points:
          [[0, 4.643], [0.02, 4.441], [0.04, 4.246], [0.06, 4.059], [0.08, 3.878], [0.1, 3.705], [0.12, 3.537], [0.14, 3.375],
           [0.16, 3.219], [0.18, 3.068], [0.2, 2.922], [0.24, 2.645], [0.28, 2.384], [0.3, 2.26], [0.34, 2.023], [0.38, 1.8],
           [0.4, 1.693], [0.44, 1.488], [0.46, 1.389], [0.5, 1.201], [0.52, 1.11], [0.56, 0.936], [0.62, 0.691], [0.68, 0.463],
           [0.74, 0.251], [0.8, 0.053], [0.82, 0.01], [0.86, 0.132], [0.9, 0.249], [0.94, 0.361], [1, 0.521], [1.04, 0.622],
           [1.1, 0.766], [1.14, 0.858], [1.2, 0.99]]
      - label: "Expected motion, tilt 32.5 deg"
        style: line
        points:
          [[0, 6.111], [0.02, 5.845], [0.04, 5.588], [0.06, 5.342], [0.08, 5.104], [0.1, 4.875], [0.12, 4.655], [0.14, 4.442],
           [0.16, 4.236], [0.18, 4.038], [0.2, 3.846], [0.24, 3.48], [0.28, 3.138], [0.3, 2.974], [0.34, 2.662], [0.38, 2.368],
           [0.4, 2.228], [0.44, 1.958], [0.46, 1.829], [0.5, 1.58], [0.52, 1.461], [0.56, 1.232], [0.62, 0.909], [0.68, 0.609],
           [0.74, 0.33], [0.8, 0.07], [0.82, 0.013], [0.86, 0.174], [0.9, 0.327], [0.94, 0.475], [1, 0.685], [1.04, 0.818],
           [1.1, 1.009], [1.14, 1.13], [1.2, 1.303]]
      - label: "Measured motion"
        style: line
        points:
          [[0, 0.171], [1.2, 0.171]]
---

## Plain-language summary
HD 158485 is a pair of pulsating stars too close to be seen apart. The pulses showed that they circle each other every 383 days. Gaia's positions follow the same orbit. The light centre hardly moves, which means that the two stars are almost equally bright.

## Introduction
Lv and co-workers (arXiv:2610.14371) found two groups of pulsations whose delays run in opposite directions, so both stars pulsate. They derived 382.80 +/- 0.78 d, eccentricity 0.242 +/- 0.046, delays of 195.8 +/- 9.1 and 239.7 +/- 6.8 seconds, and a mass ratio of 0.818 +/- 0.046. They estimated a light ratio of 0.42 from the usual relation between mass and light. Gaia DR4 lists a main orbit of 41.7 d and an alternative of 380.5 +/- 3.5 d.

## Methods
We averaged the Gaia positions within each pass and fitted a position, a straight motion, a parallax and one orbit, with an extra error of 0.036 mas per pass. Gaia's own orbits were not used as input. We measured the time of closest approach from 43 TESS sectors, then fitted the positions together with the pulse orbit.

## Results
Without an orbit, chi-square is 421. It is 94 for the period and eccentricity of the pulse orbit, 98 for Gaia's alternative and 114 for the 41.7 d orbit. Holding the measured time of closest approach raises chi-square by 2.5.

The light centre moves by 0.171 +/- 0.007 mas and the tilt is 45 deg (26 to 56, 95 percent). The two stars are 7.3 mas divided by the sine of the tilt apart, so the light centre stays close to the centre of mass. Two light ratios fit: 0.77 (0.69 to 0.86) or 0.87 (0.78 to 0.97). The corrected parallax changes them by less than 0.01. With our own, less precise delays the two together allow 0.52 to 0.93.

A light ratio of 0.42 would need a motion of at least 1.1 mas at any tilt. If the stars follow the relation between mass and light, the positions require a mass ratio of 0.975 to 0.989, more than three error bars above the value from the pulses.

## Discussion
Either the masses are more nearly equal than the delays suggest, or the fainter-pulsing star is too bright for its mass. The tilt is less secure than the light ratio: at 45 deg the total mass would be 1.7 solar masses, too low for two such stars, and the 32.5 deg that corresponds to 3.9 solar masses costs only 2.3 in chi-square. Spectra that separate the two stars would settle the mass ratio. The star is used to calibrate the James Webb Space Telescope, and the flux model in arXiv:2610.14371 uses the ratio of 0.42.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
