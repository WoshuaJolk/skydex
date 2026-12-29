---
parent: gaia-dr4-tess-426-eclipsing-triples
id: less-secure-stars-timed-in-ztf
title: "20 of 39 less secure candidates show the same swing in ZTF; Andrew Roberts had 19 of the 20 first"
kind: follow-up
author: Prashanth BN (@praz88)
date: '2026-12-29'
summary: "I looked up 39 of the less secure candidates in ZTF and could time 38. 20 can be judged and all 20 repeat, but Andrew Roberts' files had 19 of them first. The one I add, TIC 53676377, swings at 0.48 to 0.61 of the size listed here; its size is not settled."
evidence:
- label: Data checked
  value: 39 candidates outside the stricter tier (listed swing 3 minutes or more, G 13.2 to 15.9), 38 of them timed in ZTF light curves, 2018 to 2025; ZTF has no usable measurements of the other, TIC 126040805
- label: Can be judged
  value: 20 of 39 (at least 40 of 50 planted swings of the listed size are caught); all 20 repeat, at 0.61 to 1.45 of the listed size
- label: Who had it first
  value: Andrew Roberts passed 16 of the 20 (doi:10.5281/zenodo.25611593, 24 December 2026) and had measured the swing in 3 more
- label: TIC 53676377
  value: 0.48 ± 0.08 of the listed size with a slow drift allowed, the better fit; 0.61 ± 0.03 only if there is no drift; worth timing again
- label: Can't tell
  value: 19 of 39; ZTF is too weak for 18 and has no usable measurements of 1, which is no evidence against them
reproduce:
  command: python3 findings/followups/gaia-dr4-tess-426-eclipsing-triples/code/less-secure-stars-timed-in-ztf/reproduce.py
  files:
  - path: findings/followups/gaia-dr4-tess-426-eclipsing-triples/code/less-secure-stars-timed-in-ztf/reproduce.py
    label: Recounts the numbers from the table and explains its columns
  - path: findings/followups/gaia-dr4-tess-426-eclipsing-triples/code/less-secure-stars-timed-in-ztf/thirty-nine-stars.csv
    label: The 39 stars, with my sizes, how many planted swings are caught, and Roberts' two measurements
  data_inputs: "ZTF light curves (IRSA); this entry's triples_catalog.csv and timing_all.csv.gz (doi:10.5281/zenodo.25597508); A. Roberts (doi:10.5281/zenodo.25611593 and doi:10.5281/zenodo.25643213)"
plot:
  mode: scatter
  x_label: Swing listed here, from TESS (minutes)
  y_label: Swing in ZTF (minutes)
  series:
  - label: In Roberts' files first (19 stars)
    color: '#2a78d6'
    style: points
    points: [[-10.68, -10.03], [13.55, 14.46], [4.05, 4.86], [-3.37, -3.58], [-5.44, -4.35], [-6.95, -6.60], [-10.99, -10.95], [12.24, 11.60], [4.47, 4.70], [-6.76, -9.09], [-7.48, -5.61], [-5.19, -4.27], [4.68, 4.13], [-7.16, -6.04], [7.49, 6.86], [8.83, 8.64], [3.20, 4.66], [7.00, 5.98], [-7.25, -8.04]]
  - label: TIC 53676377, if there is no drift
    color: '#e8a33d'
    style: points
    points: [[11.09, 6.79]]
  - label: TIC 53676377, slow drift allowed (better fit)
    color: '#c4432b'
    style: points
    points: [[11.09, 5.32]]
---

## Findings

- **What I did.** I took the 39 candidates outside the stricter tier that lie in the part of the sky ZTF covers (declination above -28°, G 13.2 to 18, listed swing of 3 minutes or more) and were not in the three later star lists of Andrew Roberts (doi:10.5281/zenodo.25668010), and measured the eclipse clocks of 38 of them in ZTF. For the other, TIC 126040805, ZTF has no usable measurements. As here, Gaia's orbit was held fixed and only the size was fitted. The rule was written before I looked. Added after I had seen the results, and no part of the rule: the sizes with a slow drift allowed, the planted steady drifts and every comparison with the TESS dates. A star counts as judged only if at least 40 of 50 planted swings of the listed size are caught.
- **Result.** 20 of the 39 can be judged, and all 20 repeat, at 0.61 to 1.45 of the listed size. For 17 of the 20 the two sizes agree within 25 %. The table gives, for each of the 38 stars timed, how many planted swings are caught.
- **Andrew Roberts came first for 19 of the 20.** Roberts timed 32 of the 39 in ZTF and passed 16 (24 December 2026, doi:10.5281/zenodo.25611593); my sizes agree with those within 0.2. Three more did not pass Roberts' rule, but a table of 26 December (doi:10.5281/zenodo.25643213) already has the swing: TIC 468844711 at 0.88 ± 0.08, TIC 269120974 at 0.91 ± 0.14 and TIC 388138464 at 0.53 ± 0.08 of the listed size. I get 0.85 ± 0.06, 1.05 ± 0.15 and 0.84 ± 0.03. The last one is weak: ZTF covers its orbit only about once, a steady drift explains it nearly as well, and with a drift allowed I get 0.57 ± 0.05.
- **The one I add: TIC 53676377.** I know of no other ZTF timing that agrees with the listed swing; Roberts' value of 24 December has the opposite sign and did not pass. I find 0.61 ± 0.03 of the listed size if there is no drift, and 0.48 ± 0.08 when a slow drift is allowed (0.08 is the scatter of planted copies; the fit alone says 0.04). That is 0.95 ± 0.04 or 0.74 ± 0.12 of the delay that Gaia's orbit predicts. The fit prefers the drift, by 22 in scaled chi-square. A drift alone does not make the swing: 200 planted copies with that drift and no swing give 0.00 ± 0.08 when a drift is allowed, at most 0.16. Fitted without one, though, they give 0.38 ± 0.03, so part of the 0.61 could be drift. At the three dates TESS has, the two telescopes agree, though only just.
- **Its size is not settled.** The better fit, with a drift, lies just below 0.5, the lower limit of my own rule, so the star passes only without one. One smooth curve through the TESS and ZTF times together fits poorly. Eclipse times from another telescope, between or after the TESS dates (October 2019, October 2022, October 2024), could settle it.

## What this does not show

- Roberts and I used the same ZTF measurements, so I do not confirm the 19 a second time. For the TESS times of this entry ZTF is a second telescope. Roberts has also tested the 16 passed stars in other pictures (25 December 2026, doi:10.5281/zenodo.25623037). By Roberts' rule Gaia's own brightness measurements support 6 of the 16 and can't decide on 10; TESS, the telescope of this entry, supports 15 and can't decide on 1. In Kepler (25 December 2026, doi:10.5281/zenodo.25622494) Roberts timed two of the 19: TIC 269120974 gives 1.07 ± 0.02 of the listed size and passes, TIC 271879627 gives 0.89 ± 0.14 and does not pass.
- For 19 of the 39 I can't tell: 18 where ZTF is too weak, and TIC 126040805, which I could not time. One of the 18, TIC 421237861, looks like a repeat (1.63 ± 0.25 of the listed size; Roberts has 1.64 ± 0.26), but only 12 of 50 planted swings are caught there, so by the rule it does not count.
- All of this takes Gaia's orbit as given. In checks with planted light curves, 0 of 2,700 with a steady clock and 0 of 1,000 with a steady drift were called a repeat. Period changes that wander were not tested.
- The 20 are the stars where ZTF is good enough, not a random sample, so 20 of 20 says nothing about the rest of the list. One fault in my fitting program was mended after I had seen the results: it moved the size of TIC 53676377 from 0.59 to 0.61, and no verdict changed.
- **Others on these stars.** TIC 269120974 is a known triple (Borkovits et al. 2016), and TIC 11479549 is already in the Multiple Star Catalog, as this entry's table says; Zasche et al. (2022) list it among multiply eclipsing candidates. Md Rashadul Islam tested TIC 56655959 in ZTF without confirming it (17 December 2026, doi:10.5281/zenodo.25340388). In TESS, Islam detected the swing of TIC 336821117 and did not detect that of TIC 274078266 (19 December 2026, doi:10.5281/zenodo.25408167); I can't judge either star. Roberts also found the 2.58-day pair of TIC 53676377 in Gaia's velocities (24 December 2026, doi:10.5281/zenodo.25612145), without eclipse times. SIMBAD, in a copy of April 2026, lists TIC 53676377 as an eclipsing pair, with two papers, neither about a third star.

Claude (Anthropic) was used, at my direction, for the analysis and to draft this text. Licence CC BY 4.0.
