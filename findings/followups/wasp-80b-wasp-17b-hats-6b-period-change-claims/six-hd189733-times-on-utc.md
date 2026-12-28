---
parent: wasp-80b-wasp-17b-hats-6b-period-change-claims
id: six-hd189733-times-on-utc
title: "Six listed transit times of HD 189733 b match UTC, not TDB; corrected, they shift a 2026 ephemeris"
kind: follow-up
author: "Haden Wasserbaech (@spartanhaden)"
date: '2026-12-28'
summary: "Six HD 189733 b times in a widely used table match a list stated to be on UTC, so they very probably run 65 s early. Corrected, the ephemeris of Wu et al. 2026 puts the 2026 transits 12 to 18 s earlier. Five rows of WASP-12 b and WASP-17 b are wrong too, with less effect."
evidence:
  - label: HD 189733 b, ephemeris of Wu et al. 2026
    value: "with six times corrected: reference time (November 2005) +67 s, period −24 ms, each about 18 times the printed error; transits of 2026 come 14 to 18 s earlier (12 to 15.5 s with Agol et al.'s times)"
  - label: Check with TESS, July and August 2024
    value: "nine transits come 11 ± 2 s before the printed ephemeris, 3 ± 2 s before the corrected one"
  - label: HD 189733 b, change of period
    value: "−3.8 ± 0.9 ms/yr with the times as listed, −0.8 ± 0.9 corrected (Winn, Spitzer and TESS times, 2005 to 2024; errors scaled to the scatter)"
  - label: WASP-12 b, two times
    value: "decay unchanged: −29.4 becomes −29.2 ± 1.2 ms/yr"
images:
  figure: findings/followups/wasp-80b-wasp-17b-hats-6b-period-change-claims/assets/six-hd189733-times-on-utc/figure.webp
  figure_caption: "Transit times of HD 189733 b against the corrected steady orbit. Error bars are one sigma. Eight ground-based times of 2005 and 2006, with errors of 23 to 276 s, are in the fits but not drawn."
reproduce:
  command: "cd findings/followups/wasp-80b-wasp-17b-hats-6b-period-change-claims/code/six-hd189733-times-on-utc/ && uv run --with numpy python analyze.py"
  files:
    - path: findings/followups/wasp-80b-wasp-17b-hats-6b-period-change-claims/code/six-hd189733-times-on-utc/README.md
      label: What each file is, and notes
    - path: findings/followups/wasp-80b-wasp-17b-hats-6b-period-change-claims/code/six-hd189733-times-on-utc/corrected_rows.csv
      label: The eleven rows, listed, printed and corrected
    - path: findings/followups/wasp-80b-wasp-17b-hats-6b-period-change-claims/code/six-hd189733-times-on-utc/analyze.py
      label: Prints every number that rests on published times
    - path: findings/followups/wasp-80b-wasp-17b-hats-6b-period-change-claims/code/six-hd189733-times-on-utc/results.json
      label: Those numbers
    - path: findings/followups/wasp-80b-wasp-17b-hats-6b-period-change-claims/code/six-hd189733-times-on-utc/hd189733_times.csv
      label: HD 189733 b, published times
    - path: findings/followups/wasp-80b-wasp-17b-hats-6b-period-change-claims/code/six-hd189733-times-on-utc/tess_times.csv
      label: HD 189733 b, our TESS times
    - path: findings/followups/wasp-80b-wasp-17b-hats-6b-period-change-claims/code/six-hd189733-times-on-utc/tess_transit_times.py
      label: Measures the TESS times, with a test on shifted transits
    - path: findings/followups/wasp-80b-wasp-17b-hats-6b-period-change-claims/code/six-hd189733-times-on-utc/wasp12_times.csv
      label: WASP-12 b, published times
    - path: findings/followups/wasp-80b-wasp-17b-hats-6b-period-change-claims/code/six-hd189733-times-on-utc/wasp17_times.csv
      label: WASP-17 b, times of the parent entry
    - path: findings/followups/wasp-80b-wasp-17b-hats-6b-period-change-claims/code/six-hd189733-times-on-utc/wasp17_clock.py
      label: Tests the clock of the WASP-17 b light curves
    - path: findings/followups/wasp-80b-wasp-17b-hats-6b-period-change-claims/code/six-hd189733-times-on-utc/wasp17_light_curves.csv
      label: Those light curves (Southworth et al. 2012)
    - path: findings/followups/wasp-80b-wasp-17b-hats-6b-period-change-claims/code/six-hd189733-times-on-utc/wasp17_clock.json
      label: Output of wasp17_clock.py
    - path: findings/followups/wasp-80b-wasp-17b-hats-6b-period-change-claims/code/six-hd189733-times-on-utc/make_figure.py
      label: Draws the figure
  data_inputs: "Transit table of Ivshina & Winn 2022 (VizieR J/ApJS/259/62); times fitted by Wu et al. 2026 (github.com/bluecloud135/TTV_JWST_paper); TESS SPOC 2-minute light curves of TIC 256364928, sectors 41, 54 and 81 (MAST); CDS J/MNRAS/426/1338; two Spitzer times of Knutson et al. 2012 (arXiv:1206.6887)"
---

## Findings
Wentao Li's parent entry and earlier [audit](https://skydex.org/wasp-121b-tres-1b-period-change-clock-errors) traced false orbit changes to rows of the [Ivshina & Winn (2022)](https://arxiv.org/abs/2202.03401) table with a wrong clock; [Adams et al. (2024)](https://arxiv.org/abs/2404.07339) found other wrong times in it. We add eleven rows, all listed on TDB, the astronomers' clock, then 65 to 66 s ahead of UTC.

| Rows | In fact | Correction |
| :--- | :--- | :--- |
| HD 189733 b, 6 ([Morvan et al. 2020](https://arxiv.org/abs/2001.03370)) | very probably on UTC (inferred) | +65.184 s |
| WASP-12 b, 2 ([Cowan et al. 2012](https://arxiv.org/abs/1112.0574)) | on UTC: made from Spitzer's BMJD_OBS times | +66.184 s |
| WASP-17 b, 3 ([Southworth et al. 2012](https://arxiv.org/abs/1207.5797)) | on TDB, as its light curves are labelled, before the table added 67.4 s (66.2 s for the clock, about 1 s for the step from the Sun's centre to the solar system's) | −67.4 s |

- **HD 189733 b, the evidence.** Morvan et al. re-fitted six Spitzer transits and wrote only "BJD", which the table reads as TDB. [Agol et al. (2010)](https://arxiv.org/abs/1007.4378) timed the same six and state UTC; the lists differ by −4 to +32 s (median 5 s), not by 65 s. Two later Spitzer transits, also stated UTC ([Knutson et al. 2012](https://arxiv.org/abs/1206.6887)) and here put on TDB, come 46 and 47 s after the ephemeris (timetable) of Wu et al. but within 5 s of the corrected one.
- **What it changes.** [Wu et al. (2026)](https://arxiv.org/abs/2610.19328) fitted these rows with TESS and Webb times. Corrected, their period drops by 24 ms, about 18 times the printed error, and the transits of 2026 come 14 to 18 s earlier (12 to 15.5 s with Agol et al.'s times). The corrected line better predicts the TESS transits of 2024, which neither fit used (figure). The ExoClock period ([Kokori et al. 2023](https://arxiv.org/abs/2209.09673)) does not show the error.
- **No period change seen.** [Wang et al. (2024)](https://arxiv.org/abs/2310.17225) gave −8.4 ± 2.4 ms/yr but called it questionable, as dropping any one of three Morvan et al. times undoes it. With TESS to August 2024 and errors scaled to the scatter, the times as listed give −3.8 ± 0.9, the corrected ones −0.8 ± 0.9.
- **The other rows.** WASP-12 b keeps its decay. WASP-17 b, with its 2008 time moved as in the parent entry, goes from +7 ± 9 to +27 ± 9 ms/yr, or ± 21 with errors scaled to the scatter, so there is still no secure change. Its published +78 ± 8 still rests on that one time.

## Ruled out
| Could it be | Result |
| :--- | :--- |
| Morvan et al. used TDB | Chi-square against Agol et al.'s six times: 590, against 45 if both are on UTC |
| BMJD_OBS is on TDB | Four raw frame headers show UTC; the two WASP-12 b rows sit 77 ± 25 s early on the decay curve |
| WASP-17 b is on UTC, as the column head "HJD" suggests | The light curves match the paper's observing log at 7 of 8 starts and ends on TDB, at none on UTC |

## Limits
- The clock of the six HD 189733 b rows is inferred: Morvan et al. never name it and have not been asked.
- Even on one clock the two lists differ by more than their errors, mostly in the sixth transit (32 s). Agol et al.'s times plus 65.184 s are safer; `corrected_rows.csv` has both.
- The clock alone does not undo Wang et al.'s rate: with errors widened to give nearly their number, the corrected rows give −10.4 ± 2.6 ms/yr, Agol et al.'s times −3.4 ± 2.2.
- TESS transits still come slightly before the corrected line, by 3.7 ± 2.5 s in 2022 and 3.1 ± 1.8 s in 2024; we do not know why.
- We had the text of 263 of the table's 495 source papers; more such rows may exist.

## Already known
[Maciejewski et al. (2016)](https://arxiv.org/abs/1602.09055) list one of the two WASP-12 b times converted. We found no other notice of these rows in Skydex, ADS, arXiv, GitHub, the SCI archive (ag8) or our index of Zenodo titles and summaries (28 December 2026, UTC).

Measured by Haden Wasserbaech, working with Claude AI agents; separate agents repeated the timing and fits with their own code. Data: TESS (NASA, MAST); Spitzer (NASA/JPL-Caltech, IRSA); VizieR and CDS; the papers above; early HD 189733 b times from [Winn et al. (2007)](https://arxiv.org/abs/astro-ph/0612224).
