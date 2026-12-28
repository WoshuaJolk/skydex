---
parent: grb-251115a-251214b-lensed
id: all-swift-and-fermi-bursts
title: "No other Swift or Fermi burst matches as well: r = 0.90 at best, the pair 0.97 (lensing itself not tested)"
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-28'
summary: "We compared each burst of the pair with every usable burst of the other spacecraft: 1,656 from Swift, 4,173 from Fermi. The best unrelated match is r = 0.90 in both cases, the pair has 0.97. Light-curve shape only; this does not test lensing."
reproduce:
  command: cd findings/followups/grb-251115a-251214b-lensed/code/all-swift-and-fermi-bursts/ && uv run --with numpy,astropy python check.py && uv run --with numpy,astropy python match.py pair
  files:
  - path: findings/followups/grb-251115a-251214b-lensed/code/all-swift-and-fermi-bursts/README.md
    label: What each file is
  - path: findings/followups/grb-251115a-251214b-lensed/code/all-swift-and-fermi-bursts/check.py
    label: The numbers on this page, from the tables
  - path: findings/followups/grb-251115a-251214b-lensed/code/all-swift-and-fermi-bursts/match.py
    label: The comparison from NASA's raw files (the pair and its closest rivals, or everything)
  - path: findings/followups/grb-251115a-251214b-lensed/code/all-swift-and-fermi-bursts/swift_scores.csv
    label: Every Swift burst against GRB 251115A
  - path: findings/followups/grb-251115a-251214b-lensed/code/all-swift-and-fermi-bursts/fermi_scores.csv
    label: Every Fermi burst against GRB 251214B
  - path: findings/followups/grb-251115a-251214b-lensed/code/all-swift-and-fermi-bursts/fermi_vs_fermi.csv
    label: Every Fermi burst against GRB 251115A
  - path: findings/followups/grb-251115a-251214b-lensed/code/all-swift-and-fermi-bursts/same_burst.csv
    label: Bursts seen by both spacecraft
  - path: findings/followups/grb-251115a-251214b-lensed/code/all-swift-and-fermi-bursts/entry_sample.csv
    label: Unrelated pairs that pass the entry's cuts
  - path: findings/followups/grb-251115a-251214b-lensed/code/all-swift-and-fermi-bursts/pairs_at_the_bar.csv
    label: The same without the sample cuts
  - path: findings/followups/grb-251115a-251214b-lensed/code/all-swift-and-fermi-bursts/swift_bursts.csv
    label: List of Swift bursts
  - path: findings/followups/grb-251115a-251214b-lensed/code/all-swift-and-fermi-bursts/fermi_bursts.csv
    label: List of Fermi bursts
  - path: findings/followups/grb-251115a-251214b-lensed/code/all-swift-and-fermi-bursts/curves.csv
    label: Light curves in the figure
  - path: findings/followups/grb-251115a-251214b-lensed/code/all-swift-and-fermi-bursts/make_figure.py
    label: Draws the figure
  data_inputs: Raw 0.064 s rates of Swift-BAT and CTIME and photon files of Fermi-GBM, from NASA's HEASARC archive
images:
  figure: findings/followups/grb-251115a-251214b-lensed/assets/all-swift-and-fermi-bursts/figure.webp
  figure_caption: 'Left: the pair, and the best unrelated Swift burst, scaled to GRB 251115A (band: photon noise). Right: r of the unrelated bursts (four below 0.2 not drawn), and of single bursts seen by both spacecraft.'
evidence:
- label: GRB 251115A (Fermi) against 1,656 other Swift bursts
  value: best r = 0.900 (GRB 111103A); the pair 0.966
- label: GRB 251214B (Swift) against 4,173 other Fermi bursts
  value: best r = 0.900 (trigger 200909168); the pair 0.968
- label: One burst seen by both spacecraft, noise like the pair
  value: median r = 0.97 (36 bursts)
- label: Unrelated bursts bright enough to reach the pair's r
  value: 907, none does; chance below about 1 in 300 per burst (95%)
---

The parent entry by Cameron Buccellato proposes that GRB 251115A and GRB 251214B are one explosion seen twice, through a galaxy acting as a lens. One argument is their light-curve shape: the first burst seen by Fermi and the second seen by Swift agree with a correlation of r = 0.966 in steps of 0.256 s, where 1 means the same shape.

**Earlier controls** compared Fermi with Fermi: none of 282 (parent entry), 273 (Joshua Wolk), 160 (Varun Mathur) and 398 dimmed (Ricardo Pinho) bursts matched GRB 251115A as well as Fermi's own, noisier record of GRB 251214B does. In the full Fermi sample, 5 of 4,173 unrelated bursts match better (r = 0.86 to 0.90, against 0.856); a recount with other settings gives 4. Mathur and the [manuscript by Buccellato and colleagues](https://github.com/guillochon/grb251115a-251214b) note that Fermi-only controls do not calibrate a Swift–Fermi match. [@pmcao, Anna Cao and Alex Cao](https://skydex.org/swift-fermi-lensed-grb-optical-depth) scored 970 Swift–Fermi pairs chosen by position and time; this pair came first. We compare each burst with all usable bursts of the other spacecraft.

## Result

| Compared | The pair | Best unrelated burst | Pass the entry's cuts |
|---|---|---|---|
| GRB 251115A (Fermi) with 1,656 other Swift bursts | 0.966 | 0.900 (GRB 111103A) | 0 |
| GRB 251214B (Swift) with 4,173 other Fermi bursts | 0.968 | 0.900 (trigger 200909168) | 0 |

The cuts are r ≥ 0.9662 in steps of 0.256 s and ≥ 0.8738 in steps of 0.064 s.

- **One burst, two spacecraft:** 36 bursts seen by both, with noise like the pair's, have a median r of 0.97, two thirds between 0.967 and 0.982. The pair, at the lower edge, is normal for one burst seen twice, but 30 of the 36 match better.
- **How rare:** only 907 unrelated bursts are bright enough to reach 0.966 through their noise. None does: fewer than about 1 in 300 match this well (95%).
- **Any two bursts:** with the entry's sample limits (6 to 25 s long; brightness limit for the Fermi bursts only), 341 of 251,350 unrelated Swift–Fermi pairs pass the cuts (0.14%), nearly three times the entry's Fermi–Fermi rate (0.05%). All but one involve a Fermi burst without a clear second pulse, as Wolk found for Fermi pairs. With hardness also within 20%, 51 remain (0.020%); for Fermi pairs the entry has 0.023% (hardness limit not stated), Wolk 0.089% with brighter bursts.

## Limits
- The pair itself sets the bar, and its two separate pulses are distinctive, so finding no equal is partly built in. This is a ranking, not a significance.
- We did not test the X-ray source, the ultraviolet image, the galaxy or the delay. The manuscript says the pair was picked by position alone, which we did not check.
- The pair's r depends on processing: 0.966 with the Swift curve shifted along the Fermi curve, 0.968 the other way round (the two table rows), 0.963 with shifts by whole 0.064 s bins (ours: 0.016 s), 0.938 with mask-weighted instead of raw Swift counts, 0.937 to 0.962 in earlier follow-ups.
- The burst lists end on 17 October 2026 (Swift, the last in NASA's table) and 23 December 2026 (Fermi). About 80 Swift bursts have no usable 0.064 s data.

We found no such comparison elsewhere (28 December 2026: Skydex, ADS, arXiv, GitHub, part of Zenodo).

Measured by Haden Wasserbaech, working with Claude AI agents. Data: NASA Swift-BAT and Fermi-GBM through HEASARC; burst lists: Lien et al. 2016, NASA's Swift GRB table, von Kienlin et al. 2020.
