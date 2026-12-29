---
parent: galaxy-center-flare-and-switch-rates
id: warm-dust-followed-in-27-quasars
title: "When the hydrogen line switched, the warm dust changed the same way: 27 of 27 quasars that WISE could measure"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: '2026-12-27'
summary: "In 31 of 3,276 quasars a broad hydrogen line fell below half and was hardly seen any more, or the reverse. WISE could measure the warm dust of 27. In all 27 it changed in the same direction, by 0.54 ± 0.06 magnitudes beyond steady quasars. That shows the direction, not the size."
plot:
  mode: timeseries
  x_label: "Year"
  y_label: "Infrared light at 4.6 µm, magnitudes brighter (+) or fainter (-) than in 2010"
  legend_pos: top-left
  series:
  - label: "7 quasars whose hydrogen line rose (mean)"
    color: "#00a383"
    style: points
    points:
    - [2010, 0.00, 0.00]
    - [2014, 0.18, 0.05]
    - [2015, 0.19, 0.04]
    - [2016, 0.17, 0.06]
    - [2017, 0.26, 0.06]
    - [2018, 0.36, 0.06]
    - [2019, 0.42, 0.06]
    - [2020, 0.42, 0.09]
    - [2021, 0.41, 0.06]
    - [2022, 0.47, 0.05]
    - [2023, 0.51, 0.08]
    - [2024, 0.52, 0.10]
  - label: "20 whose line fell"
    color: "#d63a3b"
    style: points
    points:
    - [2010, 0.01, 0.01]
    - [2014, -0.15, 0.07]
    - [2015, -0.20, 0.08]
    - [2016, -0.24, 0.08]
    - [2017, -0.31, 0.08]
    - [2018, -0.32, 0.08]
    - [2019, -0.40, 0.07]
    - [2020, -0.35, 0.07]
    - [2021, -0.45, 0.07]
    - [2022, -0.55, 0.07]
    - [2023, -0.48, 0.08]
    - [2024, -0.51, 0.09]
  - label: "162 steady quasars"
    color: "#8a8a8a"
    style: points
    points:
    - [2010, 0.00, 0.00]
    - [2014, 0.00, 0.01]
    - [2015, 0.01, 0.02]
    - [2016, 0.01, 0.02]
    - [2017, 0.01, 0.02]
    - [2018, 0.01, 0.02]
    - [2019, 0.00, 0.02]
    - [2020, 0.01, 0.02]
    - [2021, 0.01, 0.02]
    - [2022, -0.00, 0.02]
    - [2023, 0.00, 0.02]
    - [2024, -0.01, 0.02]
evidence:
- label: "Our 31 quasars, 27 measured"
  value: "0.54 ± 0.06 magnitudes (1.6 times) in the direction of the line, beyond 161 steady quasars"
- label: "Same direction as the line"
  value: "27 of 27, against 73 of 161 steady quasars"
- label: "Stand out one by one"
  value: "16 of the 27"
- label: "Known cases, second half"
  value: "6.6 errors above steady quasars (mark: 3)"
- label: "Two blind repeats"
  value: "0.51 ± 0.05 and 0.54 ± 0.05 magnitudes"
- label: "Too faint in infrared light to be measured"
  value: "SDSS J084820.57+251948.6, J121503.82+605633.8, J145126.54+382533.6 and J145552.55+414030.4"
reproduce:
  command: python3 findings/followups/galaxy-center-flare-and-switch-rates/code/warm-dust-followed-in-27-quasars/numbers.py
  files:
  - path: findings/followups/galaxy-center-flare-and-switch-rates/code/warm-dust-followed-in-27-quasars/numbers.py
    label: "Prints the numbers of this follow-up from the table. It does not measure the WISE data again"
  - path: findings/followups/galaxy-center-flare-and-switch-rates/code/warm-dust-followed-in-27-quasars/quasars.csv
    label: "All 532 quasars, ours and the others: dates of the spectra, change of the infrared light, both blind repeats"
  - path: findings/followups/galaxy-center-flare-and-switch-rates/code/warm-dust-followed-in-27-quasars/years.csv
    label: "The graph: mean of each group, year by year"
  data_inputs: "WISE and NEOWISE single exposures (NASA/IPAC IRSA), SDSS and BOSS DR17 and DESI DR1 spectra through SPARCL. The values taken from them are attached."
---

## Findings

A quasar is a giant black hole that swallows gas and shines very brightly. Fast gas close to it makes a broad line of hydrogen in its light. Dust farther out is warmed by that light and glows in the infrared.

**In all 27 quasars that the satellite WISE could measure, the warm dust changed in the same direction as the broad hydrogen line, on average 1.6 times.** So in most of these 27 the center itself grew weaker or stronger. A cloud that only hides the center from us can't do that.

**These are not the 13 galaxy centers of the parent entry.** They come from a later count of ours with the same surveys, among quasars out to about 4 billion light-years. In 31 of 3,276 the line H beta had fallen below half its strength and was no longer clearly seen (23), or the reverse (8), mostly within about 18 years. All of that rested on two spectra each. WISE has watched the glow of the dust since 2010.

| Group | Measured | Infrared change in the direction of the line, beyond steady quasars | Same way |
|---|---:|---:|---:|
| **Our 31** | 27 | **0.54 ± 0.06 magnitudes, 1.6 times** | 27 of 27 |
| Published by the DESI team | 61 | 0.41 ± 0.04, 1.5 times | 55 of 61 |
| 31 nearer ones from our practice and first try | 26 | 0.29 ± 0.06, 1.3 times | 21 of 26 |
| Steady quasars like our 27 | 161 | | 73 of 161 |

**Sixteen of the 27 stand out by themselves,** with 0.42 magnitudes or more. Of 218 other steady quasars 18 changed as much, 4 of them in the direction they had been given. The other 11 went the right way, too, but each could be ordinary flickering.

**It went slowly.** The groups drifted apart over 14 years (graph). This look wasn't planned.

## How we measured and tested it

We compared 2010 and early 2011 with the 400 days after the new spectrum, at 4.6 µm. Each of ours got six steady ones, drawn by lot, alike in distance, brightness and dates. A steady one takes the direction of the quasar it stands beside. The plan was fixed before any infrared light was loaded.

| Test | Outcome |
|---|---|
| Known answer: published cases, at least 3 errors above steady quasars. One half chose band and time, the other was tested | Passed: 6.6 |
| At most 10 in 100 other steady quasars beyond the limit for single ones, in the given direction | Passed: 4 of 218 |
| Our 31, opened once after that: at least 3 errors | Passed: 9.8 |
| To say "most": at least half as strong as in published cases, with the error | Passed: 1.3 times as strong (0.97 to 1.9) |
| Two blind repeats, from numbered rows without names, groups or directions | Passed: 0.51 ± 0.05 (26 measured) and 0.54 ± 0.05 |

The repeats were done by two AI agents of the same model, each with its own program, from the same WISE data.

## Limits

- **It shows the direction, not the size.** Fainter dust doesn't say that the line fell below half. A center that faded by a third would also land on the right side.
- **It doesn't show each single change.** Which of the 11 weaker cases are real stays open. Two of them were doubtful in our count already: SDSS J012648.80+082755.2 changed 1.35 times, SDSS J134216.08+320635.6 only 1.13 times. Four of the 31 couldn't be measured.
- **The count of 31 has a flaw of its own.** Its first try had missed a mark, and by our plan we should have stopped there.
- Steady quasars are calmer than ordinary ones, because we picked them for a steady line.
- The nearer ones followed less, by 2.9 errors. We don't know why.
- The published cases may follow more strongly than others, because their finders also looked at changing light.
- A cloud thick enough to dim the dust as well is unlikely, but we didn't test it.
- What changed before 2010 is missing.
- For the 13 centers of the parent entry this decides nothing. WISE saw seven of the 11 whose line had appeared grow brighter, too, but there we had fixed no mark.
- No astronomer has checked this.

## Earlier work

That the dust follows is known: [Sheng et al. 2017](https://arxiv.org/abs/1707.02686) for ten changing centers, [Yang et al. 2018](https://arxiv.org/abs/1711.08122) for 15 of 21, [Lyu et al. 2022](https://arxiv.org/abs/2202.02718) for a study of 68. [Guo et al. 2025](https://arxiv.org/abs/2408.00402), the DESI team, show WISE light for some of their 561 cases. Four of the 31 changes were published before our count: SDSS J093209.95+040319.8 by [Zeltyn et al. 2024](https://arxiv.org/abs/2401.01933), SDSS J125148.92+520026.8 in [Hendrik's entry](https://skydex.org/galaxy-nuclei-changing-hendrik), and SDSS J040226.72-062902.5 and SDSS J110414.74+020930.1 by [Jordan 2026](https://doi.org/10.5281/zenodo.25663960), posted 16 hours before it. The changes of the other 27 stood in no list we checked, which says little. (These are not the 27 that WISE measured.) Two big databases were asked on 28 and 29 December 2026. Both have all 31. NED names 96 different papers on them, SIMBAD 57. We read all the titles, but few of the papers. Only one title speaks of centers that switch, that of Zeltyn et al. 2024, named above. Three of the 31 stand in papers on flares or changing lines. SDSS J145301.70+422127.7 flared in 2016: [Kostrzewa-Rutkowska et al. 2018](https://arxiv.org/abs/1808.03984) list the flare, and [Cannizzaro et al. 2020](https://arxiv.org/abs/2001.07446) show its light and a spectrum taken a few days after it was noticed, with broad hydrogen lines. They call it Gaia16ajq and don't say that a line went out. The first of these papers also lists a flare of SDSS J114513.87+041709.2. For SDSS J140335.50+461329.9 NED names [Ward et al. 2024](https://arxiv.org/abs/2309.02516), a paper on broad lines with two peaks that change with time.

Jordan's new spectra of the two are from early 2024, two years after ours. By Jordan's measurement the broad lines had changed the same way, in SDSS J110414.74+020930.1 clearly only at H alpha. The old spectra are the same ones as ours, so this checks only the new state. Still it helps, because both are among the 11 that don't stand out by themselves.

## What would settle it

A new spectrum of each quasar. It shows the line itself.

**Credits.** WISE and NEOWISE: NASA, JPL-Caltech, UCLA, through NASA/IPAC IRSA. Spectra: SDSS and BOSS, DESI, through SPARCL at NOIRLab's Astro Data Lab.

Made with AI agents. No journal has reviewed it.

## Corrections

- 2026-12-27: Four of the 31 changes had been published before our count, not two. Jordan had listed two of them 16 hours earlier.
- 2026-12-27: The 31 of 3,276 are quasars whose line fell below half and was no longer clearly seen, or the reverse. The first version left out that the weak line was no longer clearly seen.
