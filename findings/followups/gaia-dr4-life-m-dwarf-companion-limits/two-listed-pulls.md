---
parent: gaia-dr4-life-m-dwarf-companion-limits
id: two-listed-pulls
title: "The pull that Gaia lists on the red dwarf LP 666-9 holds up; the one on DENIS J1048-3956 rests on three visits"
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-27'
summary: "Gaia DR4 lists a pull on both stars, as if by unseen companions. On DENIS J1048-3956 it rests on the first three visits. On LP 666-9, one bad visit set aside, it survives leaving out any six in a row, but Gaia's two telescopes agree on it only roughly. No orbit is established."
reproduce:
  command: cd findings/followups/gaia-dr4-life-m-dwarf-companion-limits/code/two-listed-pulls/ && uv run --with numpy,scipy python analyse.py
  files:
  - path: findings/followups/gaia-dr4-life-m-dwarf-companion-limits/code/two-listed-pulls/README.md
    label: What each file is, and how the numbers were obtained
  - path: findings/followups/gaia-dr4-life-m-dwarf-companion-limits/code/two-listed-pulls/analyse.py
    label: Every number in the text (about twelve minutes)
  - path: findings/followups/gaia-dr4-life-m-dwarf-companion-limits/code/two-listed-pulls/numbers.json
    label: Results of analyse.py
  - path: findings/followups/gaia-dr4-life-m-dwarf-companion-limits/code/two-listed-pulls/visits.csv
    label: Gaia DR4 positions of the 17 stars used, one row per visit
  - path: findings/followups/gaia-dr4-life-m-dwarf-companion-limits/code/two-listed-pulls/readings.csv
    label: The 1,085 single camera readings of DENIS J1048-3956
  - path: findings/followups/gaia-dr4-life-m-dwarf-companion-limits/code/two-listed-pulls/late_dwarfs.csv
    label: The 36 late dwarfs and their listed pulls
  - path: findings/followups/gaia-dr4-life-m-dwarf-companion-limits/code/two-listed-pulls/stars.csv
    label: Gaia numbers, velocities and masses
  - path: findings/followups/gaia-dr4-life-m-dwarf-companion-limits/code/two-listed-pulls/curves.csv
    label: The curves in the figure
  - path: findings/followups/gaia-dr4-life-m-dwarf-companion-limits/code/two-listed-pulls/make_figure.py
    label: Draws the figure
  - path: findings/followups/gaia-dr4-life-m-dwarf-companion-limits/code/two-listed-pulls/prepare.py
    label: How the tables were made from the Gaia files
  data_inputs: Gaia DR4 epoch astrometry (ESA Gaia Archive); machine-readable tables of Gaia Collaboration, Kervella et al. 2026 (Zenodo 25077138)
images:
  figure: findings/followups/gaia-dr4-life-m-dwarf-companion-limits/assets/two-listed-pulls/figure.webp
  figure_caption: 'Top: chance that noise alone gives such a pull, with six visits in a row left out, everywhere in turn (LP 666-9 without one bad visit). Middle: mass limits for DENIS J1048-3956. Bottom: how well an orbit of each period fits LP 666-9.'
evidence:
- label: DENIS J1048-3956, chance of the pull from noise alone
  value: 0.003 with all 125 visits; 0.24 without the first three
- label: Dark planets that would have been found (9 in 10)
  value: above 30 Earth masses at 560 to 3,200 days; above 17 at 1,000 to 2,300 days
- label: LP 666-9, chance of the pull from noise alone
  value: about 3 in a million with all 64 visits; far less without one bad visit
- label: LP 666-9, if one dark companion is the cause
  value: period above about 1,600 days (1,400 with every visit kept), mass at least about 0.3 Jupiter masses
---

The Gaia paper on the nearest stars ([Kervella et al. 2026](https://arxiv.org/abs/2612.03619)) lists a pull (acceleration) on each star. The parent entry refitted both first: it detected LP 666-9; for DENIS J1048-3956 it got nearly the paper's value, with errors almost twice as large, and no detection.

## DENIS J1048-3956 (4.05 pc): rests on the first visits
- **Why it looked strong.** The paper's table gives a signal-to-noise of 5.9. We get about the same pull and errors if all 1,085 camera readings count as independent. But those of one visit share part of their error, as DR4's authors say themselves ([Hernández et al. 2026](https://arxiv.org/abs/2612.03167)). Allowing for that, noise alone gives such a pull with a chance of 0.003 (0.005 in simulated noise; most other chances here were not simulated and are likewise somewhat too small).
- **It was picked** as the strongest of 33 single dwarfs of type M6 or later without an orbit in the paper. The strongest of 33 reaches 0.003 about one time in ten.
- **It rests on the first visits**, as we saw only after fitting:

| Visits used | Chance from noise alone |
|---|---|
| All 125 | 0.003 |
| Without the most deviant one (2019) | 0.001 |
| Without the first one | 0.04 |
| Without the first three | 0.24 |
| All, with a separate error before 2015.2 | 0.06 |
| All, letting the pull change steadily, as Gaia DR4's own solution does | 0.0009 |
| The same without the first three | 0.29 |
| Gaia's first telescope alone / second alone | 0.0004 / 0.4 |

- **Limits.** Dark planets above 30 Earth masses, with periods of 560 to 3,200 days and eccentricities below 0.5, would have been found 9 times in 10. Smaller ones remain possible.
- **A 62.7-day orbit** (0.35 Jupiter masses) stands in the paper's machine-readable table, which lists a best fit for each of 201 single stars; the paper does not claim it. Nor do our fits support it: of such orbits planted in noise, only 0.6% leave as weak a signal as we see.

## LP 666-9 (LHS 2065, 8.7 pc): holds up, but no orbit yet
- The pull is more than noise, but that does not prove a companion. It survives leaving out any six visits in a row (tested without the bad visit of October 2019, see below), and it changes with time (with all visits used, noise alone would fake that with a chance of 1 or 2 in 100,000). None of 13 other M6 to M9 dwarfs, without an orbit in the paper and measured the same way, shows a pull (chance never below 0.08). Elsewhere one visit of October 2019 is left out: the other telescope, 1.8 hours later, contradicts it.
- Each of Gaia's two telescopes shows a pull alone, but they agree only roughly. A constant pull differs strongly between them (noise alone: chance below 0.002); a steadily changing one still differs (0.02 with each telescope fitted alone, 0.001 with position, motion and parallax shared, but 0.14 then without the two visits of October 2014). An error in one telescope could therefore shape part of the signal and shift the period limit below.
- The paper already names LP 666-9 as one of four single stars whose motion fits a long-period companion, with a poorly constrained circular orbit of 2,239 ± 349 days and about 0.3 Jupiter masses. In our fit an orbit does no better than a pull that changes steadily.
- If one dark companion is the cause, periods below about 1,600 days are excluded (3 sigma; below about 1,400 if the October 2019 visit is kept); from 1,750 to at least 20,000 days all fit equally well. It has at least about 0.3 Jupiter masses, more if it shines; an upper limit would depend on our assumptions.

## Limits
Everything here comes from Gaia alone. We checked no sharp images ourselves; those of [Neuhäuser et al. (2002)](https://arxiv.org/abs/astro-ph/0206022) showed no companion of DENIS J1048-3956 above about 40 Jupiter masses beyond 0.15 arcseconds.

## Prior work
[Ghavami (2026)](https://doi.org/10.5281/zenodo.25138179) showed that red dwarfs have larger errors in DR4 than stated; neither star stands out in that period search. [Lurie et al. (2014)](https://arxiv.org/abs/1407.4820) found no companion of DENIS J1048-3956 in 12 years of positions from the ground. Apart from the parent entry, we found no other test of these two pulls (26 and 27 December 2026: Skydex and its pull requests, ADS, arXiv, GitHub, a local index of Zenodo; SIMBAD was offline).

Measured by Haden Wasserbaech, working with Claude AI agents. Data: Gaia DR4 (ESA/Gaia/DPAC, CC BY-NC 3.0 IGO).

## Corrections
- 2026-12-27: Title, summary and headings now say what the tests show, in place of "real" and "not convincing". Added: how well Gaia's two telescopes agree on LP 666-9 without the two visits of October 2014, and that the test with six visits left out was made without the bad visit of October 2019. The measurements are unchanged.
