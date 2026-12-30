---
parent: elg-4-j141635
id: no-lithium-seen-and-h-alpha-is-dark
title: "The sharp spectrum of open question 2 exists: no lithium seen, and H-alpha is dark"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "A public spectrum of January 2025 shows no sign of lithium, so the star isn't very young: older than about 15 to 50 million years, depending on temperature. H-alpha was dark: no strong activity that night. It speaks a little for dust and against star spots, but settles neither."
evidence:
  - label: Lithium at 6707.8 angstroms
    value: "14 ± 5 milliangstroms. 54 places nearby without a strong line: middle value 11, middle half 3 to 22"
  - label: Upper limit for lithium
    value: "28 to 59 milliangstroms, depending on the count: 28 by the noise of the light alone, 59 with the scatter of those places, 48 if their middle value is taken off first. Our mark was 50"
  - label: H-alpha at 6562.8 angstroms
    value: "Dark, 0.57 ± 0.02 angstroms"
  - label: Speed
    value: "+2 km/s, Gaia DR4 in the page's summary.json: +0.5"
  - label: Older than
    value: "About 15 million years at 3,500 kelvin, 24 at 3,800, 50 at 4,190 (after Jeffries and others 2023)"
  - label: The star's light that night
    value: "Green 14.70, in the middle of its range: 90 of 100 measurements lie between 14.56 and 14.89 (Zwicky Transient Facility)"
  - label: Data
    value: "ESPaDOnS file 3107545i, 1,800 seconds on 20 January 2025, resolution 65,000, program 25AH09 (Eric Gaidos), Canadian Astronomy Data Centre"
reproduce:
  command: python3 findings/followups/elg-4-j141635/code/no-lithium-seen-and-h-alpha-is-dark/recount.py
  data_inputs: "The attached stretches of three public ESPaDOnS spectra are enough. The whole files are at the Canadian Astronomy Data Centre"
  files:
    - path: findings/followups/elg-4-j141635/code/no-lithium-seen-and-h-alpha-is-dark/chart.csv
      label: The numbers in the chart
    - path: findings/followups/elg-4-j141635/code/no-lithium-seen-and-h-alpha-is-dark/README.md
      label: "Notes: how we measured, what the columns mean, credits"
    - path: findings/followups/elg-4-j141635/code/no-lithium-seen-and-h-alpha-is-dark/recount.py
      label: Counts the numbers of this follow-up again (plain Python, no packages)
    - path: findings/followups/elg-4-j141635/code/no-lithium-seen-and-h-alpha-is-dark/stretches.csv
      label: "The light around H-alpha and lithium in the three spectra"
    - path: findings/followups/elg-4-j141635/code/no-lithium-seen-and-h-alpha-is-dark/spectra.csv
      label: "Table: the results for each spectrum"
    - path: findings/followups/elg-4-j141635/code/no-lithium-seen-and-h-alpha-is-dark/ztf-light.csv
      label: "The star's light from 2018 to 2025 (Zwicky Transient Facility)"
    - path: findings/followups/elg-4-j141635/code/no-lithium-seen-and-h-alpha-is-dark/li.py
      label: The program that measured the whole files (needs numpy and astropy)
    - path: findings/followups/elg-4-j141635/code/no-lithium-seen-and-h-alpha-is-dark/li2.py
      label: "Its second part: lines, made-up lithium, places without a line"
    - path: findings/followups/elg-4-j141635/code/no-lithium-seen-and-h-alpha-is-dark/li3.py
      label: "Its third part: the limit for lithium, counted three ways"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/elg-4-j141635/code/no-lithium-seen-and-h-alpha-is-dark/chart.csv", "x": "distance_angstrom", "line": ["h_alpha", "lithium", "lithium_at_10_million_years_drawn"]}
    mode: "scatter"
    x_label: "Distance from the line (angstroms)"
    y_label: "Light (level beside the line = 1)"
    series:
      - label: "H-alpha, 6562.8"
        style: line
        points:
          [[-2, 1.027], [-1.9, 1.047], [-1.8, 0.987], [-1.7, 1], [-1.6, 1.008], [-1.5, 1.037], [-1.4, 1.035], [-1.3, 0.956],
           [-1.2, 0.968], [-1.1, 1.003], [-1, 0.988], [-0.9, 0.964], [-0.8, 0.952], [-0.7, 0.961], [-0.6, 0.864], [-0.5, 0.711],
           [-0.4, 0.58], [-0.3, 0.488], [-0.2, 0.47], [-0.1, 0.45], [0, 0.482], [0.1, 0.46], [0.3, 0.528], [0.4, 0.691],
           [0.5, 0.806], [0.6, 0.856], [0.7, 0.947], [0.8, 0.979], [0.9, 0.964], [1, 1.004], [1.1, 0.975], [1.2, 0.964],
           [1.3, 0.992], [1.4, 0.933], [1.5, 1.014], [1.6, 1.023], [1.7, 0.995], [1.8, 0.951], [1.9, 1.02], [2, 0.986]]
      - label: "Lithium, 6707.8"
        style: line
        points:
          [[-2, 1.013], [-1.9, 0.987], [-1.8, 1.035], [-1.7, 1.04], [-1.6, 0.971], [-1.5, 0.966], [-1.4, 0.998], [-1.3, 0.976],
           [-1.2, 0.991], [-1.1, 0.991], [-1, 0.995], [-0.9, 1.025], [-0.8, 1.014], [-0.7, 0.907], [-0.6, 0.987], [-0.5, 1.023],
           [-0.4, 0.939], [-0.3, 0.984], [-0.2, 1.044], [-0.1, 0.933], [0, 0.967], [0.1, 0.948], [0.2, 1.007], [0.3, 0.985],
           [0.4, 1.03], [0.5, 0.965], [0.6, 0.998], [0.7, 1.02], [0.8, 1.007], [0.9, 1.063], [1, 0.971], [1.1, 1],
           [1.2, 0.985], [1.3, 0.999], [1.4, 1.028], [1.5, 1.008], [1.6, 0.994], [1.7, 1.007], [1.8, 0.976], [1.9, 0.967],
           [2, 0.946]]
      - label: "Drawn: lithium at 10 million years"
        style: line
        points:
          [[-2, 1], [-1.2, 1], [-1.1, 0.999], [-1, 0.997], [-0.9, 0.992], [-0.8, 0.98], [-0.7, 0.953], [-0.6, 0.901],
           [-0.5, 0.816], [-0.4, 0.693], [-0.2, 0.395], [-0.1, 0.283], [0, 0.242], [0.1, 0.283], [0.2, 0.395], [0.4, 0.693],
           [0.5, 0.816], [0.6, 0.901], [0.7, 0.953], [0.8, 0.98], [0.9, 0.992], [1, 0.997], [1.1, 0.999], [1.2, 1],
           [2, 1]]
---

The sharp spectrum that open question 2 asks for exists. It shows no sign of lithium, so the star isn't very young. H-alpha is dark, so the star wasn't strongly active that night. That speaks a little for dust and a little against star spots as the cause of the slow 35% wave, but settles neither.

ESPaDOnS at the Canada-France-Hawaii Telescope (CFHT) took it on 20 January 2025 for Eric Gaidos's program "Fishing for Debris Disks with ESPaDOnS and ASAS-SN". It has been public since 31 August 2026, and we found no paper on it. Our marks were written down before we opened it. Its speed, +2 km/s against Gaia's +0.5, fits the right star.

**1. Not very young.** Small stars burn up their lithium early, so it works as an age test. By the fit of [Jeffries and others 2023](https://arxiv.org/abs/2304.12197) the star is older than about 15 million years at 3,500 kelvin, 24 at 3,800, and 50 at Gaia's 4,190. The cold dust could still be left over from the star's birth, but that's rare: only a handful of small stars are known to keep their disks so long. [One of them](https://arxiv.org/abs/2204.14163), without lithium, is 40 to 60 million years old. Its H-alpha glows, because gas still falls onto it. Here it's dark.

**2. Spots look less likely.** H-alpha is a color of hydrogen that glows in small stars with strong magnetic activity. Here it's dark. Spots can make slow waves, but seldom such big ones: of nine strongly magnetic stars [eight change by 0.09 to 0.27 magnitudes](https://arxiv.org/abs/2011.09879) over years and one by 0.6. This one changes by 0.33. And small stars whose spots change their light most tend to [glow most](https://arxiv.org/abs/1611.03509), with much scatter. So your hypothesis (a), dust in front of the star, gains a little.

**How sure is "no lithium seen"?** With a made-up lithium line of 50 milliangstroms the star would read 61, and only 2 of 54 places nearby read that high. So a line of 50 would just stand out. Our mark was a limit below 50. The noise of the light alone gives 28, but the scatter of those places gives 59. By that stricter count we missed the mark, and our word would be "can't tell". The ages hardly change, because a very young star would show far more: 500 or more at 10 million years.

**What it can't show:** the star's true age or where the extra heat comes from. A weakly active star can have dark H-alpha, too. And this was one night, with the star in the middle of its range of light. A second spectrum at its brightest or faintest would say more.

Another agent of the same model read lithium of 13 ± 4 with its own program. Our tests and the full credits are in the notes. Based on observations obtained at the CFHT. This research used the facilities of the Canadian Astronomy Data Centre.

Made with AI agents. No journal has reviewed it.
