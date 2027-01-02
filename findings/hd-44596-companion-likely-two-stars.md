---
id: hd-44596-companion-likely-two-stars
name: "HD 44596's Heavy Companion Is Too Faint to Be One Star"
short_description: "Its pulses and Gaia DR4 give the companion 2 suns, but only a tenth of the light of a 2-sun star"
claim: "The pulsating star HD 44596 and an unseen companion circle each other every 200 days. The delays of its pulses and the Gaia DR4 tilt (112.4 +/- 0.9 deg) give the companion 2.0 suns (1.9 to 2.1), against 1.34 in Gaia DR4's mass table. The motion of the light shows that the companion supplies about 16 percent of it (14 to 18), roughly a tenth of what one ordinary star of that mass would give. Two stars of about one sun each fit both numbers. A follow-up by Avi Agola finds that the companion is two stars circling every 5.065 d, and we find the same period in Gaia's speeds."
claim_type: audit
kind: measurement
uat:
  - "Delta Scuti variable stars"
  - "Astrometric binary stars"
  - "Stellar masses"
  - "Trinary stars"
moving: false
coords:
  ra_deg: 94.836
  dec_deg: -54.8656
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-31"
identifiers:
  - "HD 44596"
  - "TIC 260353074"
  - "Gaia DR4 5499581450730107392"
  - "Dholakia et al. 2025 (arXiv:2410.19729)"
summary_rows:
  - label: "Companion's mass"
    value: "2.0 suns (1.9 to 2.1)"
    dim: "for a pulsating star of 1.59 +/- 0.10 suns; Gaia DR4 lists 1.34"
  - label: "Companion's share of the light"
    value: "16% (14 to 18)"
    dim: "absolute G about 3.7; one ordinary star of 2 suns has about 1.3"
  - label: "Tilt of the orbit"
    value: "112.4 +/- 0.9 deg"
    dim: "75 Gaia visits, chi-square 18"
  - label: "Size of the pulsating star's orbit, times the sine of the tilt"
    value: "262 +/- 5 light seconds"
    dim: "published 267.5 +/- 1.4"
reproduce:
  command: "python3 findings/code/hd-44596-companion-likely-two-stars/check_hd44596.py"
  files:
    - path: findings/code/hd-44596-companion-likely-two-stars/mass_and_brightness.csv
      label: "The numbers in the chart"
    - path: findings/code/hd-44596-companion-likely-two-stars/check_hd44596.py
      label: "Orbits, companion mass and light, with tests (Python with numpy and scipy, 10 seconds)"
    - path: findings/code/hd-44596-companion-likely-two-stars/orbit_tools.py
      label: "Orbit fits and brightness table used by the script (numpy and scipy)"
    - path: findings/code/hd-44596-companion-likely-two-stars/gaia_visits.csv
      label: "Gaia DR4 position for each of 75 visits"
    - path: findings/code/hd-44596-companion-likely-two-stars/pulse_delays.csv
      label: "How late the pulses arrive, in 120 stretches of TESS data"
    - path: findings/code/hd-44596-companion-likely-two-stars/pulse_orbit.py
      label: "How the delays were measured from the TESS light curves (2 minutes, 50 MB of input)"
    - path: findings/code/hd-44596-companion-likely-two-stars/make_inputs.py
      label: "How the visit and spectrum tables were made from the ESA downloads"
  data_inputs: "Gaia DR4 epoch astrometry, orbit and mass tables (ESA archive); TESS 120 s light curves (MAST); pulse orbit from arXiv:2410.19729, entered in the script as constants. Star brightness by mass from E. Mamajek's table (2022.04.16)."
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
    - "SIMBAD paper list for HD 44596 (mirror simbad.idia.ac.za), 21 papers, 2026-12-31"
    - "Text of arXiv:2410.19729, 2612.37695 and 2612.03531, 2026-12-31"
    - "Gaia DR4 orbit, speed-orbit and mass tables, 2026-12-31"
    - "Skydex repository and Zenodo by star name, TIC and Gaia number, 2026-12-31"
  result: "The pulse orbit is published (Dholakia et al. 2025), with no tilt and no companion mass beyond the minimum it implies. Gaia DR4 lists the tilt (112.9 +/- 0.6 deg) and a companion of 1.34 suns with 3 percent of the star's light. No text found that combines the two or notes that the companion is too faint for its mass."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-44596-companion-likely-two-stars/mass_and_brightness.csv", "x": "mass_suns", "y": ["measured"], "line": ["one_star", "two_equal_stars"]}
    mode: "scatter"
    x_label: "Mass of the companion (suns)"
    y_label: "Absolute G magnitude (brighter is up)"
    invert_y: true
    series:
      - label: "HD 44596's companion, measured"
        style: points
        points:
          [[2.05, 3.71]]
      - label: "One ordinary star"
        style: line
        points:
          [[1.2, 3.8], [1.25, 3.56], [1.3, 3.38], [1.35, 3.21], [1.4, 3.05], [1.55, 2.66], [1.6, 2.54], [1.65, 2.46],
           [1.8, 2.28], [1.85, 2.06], [1.9, 1.97], [1.95, 1.69], [2, 1.31], [2.05, 1.22], [2.1, 1.14], [2.15, 1.05]]
      - label: "Two equal ordinary stars"
        style: line
        points:
          [[1.2, 7.18], [1.25, 6.96], [1.3, 6.69], [1.35, 6.39], [1.4, 6.08], [1.5, 5.68], [1.55, 5.49], [1.6, 5.31],
           [1.7, 4.97], [1.8, 4.59], [1.95, 4.08], [2, 3.89], [2.05, 3.74], [2.1, 3.6], [2.15, 3.47]]
---

## Plain-language summary
HD 44596 is a star that pulses many times a day, and the pulses keep time like a clock. As the star circles an unseen companion, the pulses arrive up to about four minutes early or late, which shows how far the star moves. Gaia shows the tilt of the orbit. Together they give the companion twice the mass of the Sun, more than the pulsating star itself. A single ordinary star that heavy would outshine the one we see. The companion gives only a sixth of the light, so it is probably two stars like the Sun.

## Introduction
Dholakia and co-workers (arXiv:2410.19729) measured the orbit from the pulses in TESS data: 200.29 days, an eccentricity of 0.56 and a size of 267.5 +/- 1.4 light seconds, which is the true size times the sine of the tilt. Gaia DR4 measures the same orbit from the star's position and gives the tilt. Its mass table lists 1.59 suns for the star and 1.34 for the companion. That table does not use the pulses.

## Methods
We measured the pulse orbit again from 27 TESS light curves, with 25 pulsation frequencies and one orbit fitted together. We averaged the Gaia DR4 positions within each of 75 visits and fitted a free orbit to them.

The pulses give the true orbit of the pulsating star once the tilt is known, and with the star's mass they give the companion's mass. Gaia follows the light of both stars together. If the companion were dark, Gaia would see the star's full orbit. Light from the companion pulls the measured orbit inward, and the amount gives its share of the light.

## Results
Our pulse orbit has a period of 200.9 +/- 0.1 days, an eccentricity of 0.50 and a size of 262 +/- 5 light seconds. Fits with 20 and 35 frequencies give 262 and 265, and the two halves of the data give 254 +/- 10 and 270 +/- 5. The published size is 267.5. Gaia's positions give 200.4 +/- 0.3 days, an eccentricity of 0.58 +/- 0.03, a tilt of 112.4 +/- 0.9 deg and an orbit of 1.34 +/- 0.04 mas. Odd and even visits give 111.5 and 113.2 deg.

The pulsating star's orbit has a radius of 0.57 to 0.58 au. The companion then has 2.05 suns (1.98 to 2.11) with the published pulse orbit and 1.98 (1.89 to 2.06) with ours. Gaia's light moves on only 70 to 73 percent of the star's orbit. The companion must therefore give 15 to 17 percent of the light, and its absolute G magnitude is about 3.7. One ordinary star of 2 suns would have about 1.3. The correction to Gaia's parallax changes none of this.

Gaia DR4 also has an orbit from the lines in its spectra. The speed is 26.9 +/- 0.9 km/s, about three quarters of what the pulses require. Light from the companion mixed into the lines lowers a measured speed in the same way. Gaia DR4's mass table, which combines this speed with the positions, puts the companion's light at 3 percent of the star's (1 to 5). With that speed in place of the pulses the companion would have 1.33 suns, which matches the table's 1.34. We rely on the pulses, which mixed light does not slow.

## Discussion
Two ordinary stars of about one sun each would together have an absolute magnitude of 3.7 to 4.0, which matches. A star of 1.2 suns with a white dwarf of 0.8 suns would have 3.8 and matches the brightness equally well. Avi Agola's [follow-up](https://skydex.org/hd-44596-companion-likely-two-stars#followup-two-stars-found-with-a-five-day-orbit) finds the companion to be two stars circling every 5.065 d. It reports the light of both in Gaia's spectra, masses of about 1.17 and 0.88 suns, and a much worse fit with a dark partner. We checked the period with Gaia's 33 speeds, which give 5.067 d on top of the 200 d orbit. We have not repeated the work on the spectra. A single dark object does not fit, because something must supply a sixth of the light. An unrelated star too close for Gaia to separate could supply it, and we cannot exclude that.

The mass of the pulsating star comes from Gaia DR4's model of its brightness and color. A lower mass would lower the companion's mass by a smaller amount. After removing the pulses we saw no eclipses deeper than about 0.03 percent in the TESS data, so two close stars would have to miss each other as seen from here. Spectra with high resolution could show the companion's lines and settle whether it is one star or two.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: The companion is a close pair with a period of 5.065 d, found by [Avi Agola's follow-up](https://skydex.org/hd-44596-companion-likely-two-stars#followup-two-stars-found-with-a-five-day-orbit) (was: two stars, or a star and a white dwarf, fit equally well). Changed: claim and discussion. Masses, tilt and light share stay.
