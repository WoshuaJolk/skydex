---
id: eclipse-clocks-third-stars-gaia-dr4
name: 'Gaia DR4 sees 72 of 141 third-star orbits claimed from eclipse timing'
short_description: 'Gaia DR4 sees 72 of 141 claimed orbits of eclipsing pairs around a third star, but not that of KIC 10724533'
claim: 'We checked 141 published orbits of eclipsing pairs around a third star, claimed from eclipse timing, against the visit-by-visit positions of Gaia DR4. In 72 the light moves with the claimed period, size, date and shape. By period and size alone it is 76, but that test just missed one of the limits we had set for it. In 20 the published orbit does not fit if the third star gives little light. The clearest is KIC 10724533: at least 0.93 milliarcseconds demanded, at most 0.08 allowed.'
claim_type: confirmation
kind: triple stars claimed from eclipse timing
uat:
- Eclipsing binary stars
- Trinary stars
- Eclipsing binary minima timing method
- Astrometric binary stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-28'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/eclipse-clocks-third-stars-gaia-dr4/figure.webp
  figure_caption: 'Left: motion of the pair on the sky, measured (blue) or at most allowed (orange) by Gaia DR4, against the smallest motion that the published timing orbit demands (edge-on, third star dark). The filled triangles hold even if as much other light is mixed in as the eclipses allow. So does the open one furthest right, TIC 230002837, but Gaia caught only two of its eclipses, so it is not counted among the clearest. Right: each Gaia visit of two stars, measured shift against the shift from the published orbit, whose tilt and direction are set to fit best because timing does not give them. Straight-line motion and parallax are taken out.'
coords:
  ra_deg: 289.15828
  dec_deg: 48.09703
  epoch_mjd: null
identifiers:
- KIC 10724533
- Gaia DR4 2130953590190102784
- KIC 6615041
- KIC 3936357 (V865 Lyr)
- KIC 2708156 (UZ Lyr)
- TIC 284800646
- TIC 353990339
- TIC 357034252
summary_rows:
- label: Motion seen as claimed
  value: 72 of 141
  dim: 76 by period and size alone; that test just missed one of our own limits
- label: By the authors' own grades
  value: 47 of 60, 19 of 36, 6 of 45
  dim: most certain, less certain, very uncertain
- label: Published orbit does not fit
  value: 20 of 141
  dim: if the third star gives little light; the 7 clearest hold with other light mixed in too
- label: KIC 10724533
  value: under 0.08 mas, 0.93 or more demanded
  dim: published period 1,874 days
reproduce:
  command: 'cd findings/code/eclipse-clocks-third-stars-gaia-dr4/ && uv run --no-project --with numpy python check.py'
  files:
  - path: findings/code/eclipse-clocks-third-stars-gaia-dr4/README.md
    label: 'What each file is, the rules, the control that missed its limit, all caveats'
  - path: findings/code/eclipse-clocks-third-stars-gaia-dr4/check.py
    label: 'Recomputes the counts, the date-and-shape test and the limits'
  - path: findings/code/eclipse-clocks-third-stars-gaia-dr4/free_orbit.py
    label: 'Second version of the registered test'
  - path: findings/code/eclipse-clocks-third-stars-gaia-dr4/claims.csv
    label: 'The 141 published timing orbits'
  - path: findings/code/eclipse-clocks-third-stars-gaia-dr4/results.csv
    label: 'Result for each star'
  - path: findings/code/eclipse-clocks-third-stars-gaia-dr4/controls.csv
    label: '260 eclipsing pairs without a claim, tested the same way'
  - path: findings/code/eclipse-clocks-third-stars-gaia-dr4/visits_1.csv
    label: 'Gaia DR4 positions visit by visit, part 1'
  - path: findings/code/eclipse-clocks-third-stars-gaia-dr4/visits_2.csv
    label: 'Gaia DR4 positions visit by visit, part 2'
  - path: findings/code/eclipse-clocks-third-stars-gaia-dr4/make_figure.py
    label: 'Draws the figure'
  repo: null
  data_inputs: 'Published tables and Gaia DR4 positions (one per visit, made from the public epoch astrometry) are attached.'
credit:
  observed_by: ESA Gaia (DPAC); eclipse times from NASA Kepler, TESS and OGLE as published
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'The timing orbits are by Borkovits et al. (2016, 2025, 2026) and Hajdu et al. (2019). ag8 (GitHub, SCI archive, December 2026) had tested 83 quadruple stars in Gaia DR4 in a similar way, and Islam (2026) had compared the periods of ten Kepler triples. Check of these 141 orbits by Haden Wasserbaech, working with Claude AI agents.'
data:
  survey: Gaia DR4; Kepler, TESS and OGLE eclipse timing as published
  release: 'Gaia DR4 epoch astrometry, epoch photometry, source and two-body orbit tables; orbit tables of Borkovits et al. 2016, 2025, 2026 and Hajdu et al. 2019'
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). Orbits: Borkovits et al. 2016 (MNRAS 455, 4136), 2025 (A&A 695, A209), 2026 (Universe 12, 107), Hajdu et al. 2019 (MNRAS 485, 2562).'
known_check:
  date: '2026-12-28'
  sources:
  - Skydex entries and pull requests by star and topic (3,146 entries, 28 December)
  - ADS full text, papers citing Borkovits et al. (2025), and arXiv
  - Descriptions of 4,827 astronomy records on Zenodo (up to 27 December); titles and descriptions of newer ones by topic through DataCite (28 December)
  - The SCI archive (github.com/ag8/sci-archive), gaia-tess-eb-atlas and 19 other result archives on GitHub; GitHub code and repositories
  - Gaia DR3 orbit tables and the two papers that matched them with timing (VizieR)
  result: 'We found no check of these timing orbits against Gaia DR4 visits and no earlier report that the seven clearest ones do not fit. Close relatives: ag8 (SCI archive, exploratory) detected orbits in 51 of 83 quadruple stars, which agree on average with the timing in phase; Czavalinga et al. (2023) and Mitnyan et al. (2024) matched timing with Gaia DR3 orbits; Nagarajan et al. (2026, arXiv:2601.22071) refuted the timed companion of BE Lyn; Jack Wallner (Skydex, gaia-dr4-preregistered-predictions) those of RR Cae and QS Vir. In the same way, MV2 of Munim (Zenodo 25004049, 9 December 2026) excluded the inner brown dwarf claimed around V470 Cam, and Mark Hustad (Zenodo 25337517, 17 December 2026) did not see the planet proposed around DE CVn. Matías Nahuel Dos Santos (Zenodo 25668012, 26 December 2026) tested 27 planets proposed from the slow turning of eclipsing pairs'' orbits against DR4''s own solutions and confirmed none as a planet. Dimitrios Kapsoulis (Skydex, tic-317701811-sealed-dr4-third-star-confirmed, 28 December 2026) confirmed in DR4 a third star that Josh Meads had predicted for a pair with shifting eclipses. T. J. Schultz (Zenodo 25311245, 28 December 2026) measured in DR4 the third body that eclipse times had suggested for AS Cam. Dominic Oddo (GitHub, doddo15/gaia-tess-eb-atlas, December 2026) searched TESS eclipse times and DR4 data together for third stars around 3,836 pairs, 31 of ours among them, without testing published timing orbits; for KIC 10724533 (TIC 299156852) their table has a signal in the eclipse times (at about 1,226 days) and none in the positions. Before DR4, Baycroft et al. (2023, arXiv:2309.05716) excluded some companions claimed around HW Vir with Hipparcos and Gaia. Xiao et al. (2026, ApJ 998, 155) fitted eclipse timing together with Hipparcos and Gaia astrometry for V Pup and CY Ari and did not confirm an earlier 5.47-year signal of V Pup. Islam (2026, arXiv:2612.32025) compared DR4 orbits with the Kepler timing orbits of Borkovits et al. (2016): 9 of 10 with secure periods agree within 10%, and nine of these ten stars are among our 141. Going the other way, from Gaia DR4 orbits to eclipse times, Islam, Andrew Roberts (Zenodo 25456074, 20 December 2026) and Antoine Boubée (Zenodo 25456684; Skydex, gaia-dr4-tess-426-eclipsing-triples) have at least 39 of our 72 in their tables and none of the 20 that fail; Anton Wilhelm Doos (Skydex, gaia-dr4-bh-impostor-triples) and Jack Wallner (Skydex, bd-38-3383-eclipse-timing-triples) also list a few of our stars. For UZ Lyr, Temelci (2026, New Astronomy 125, 102533) already prefers other orbits. SIMBAD was offline.'
reported_to: not yet
---

## Plain-language summary
Two stars that eclipse each other keep time like a clock. If the clock runs early and late in turns, a third star may be swinging the pair around. If so, the pair must also move on the sky. Gaia sees that motion in about half of 141 claimed cases. In others, among them the bright KIC 10724533, the claimed motion is missing.

## Introduction
Czavalinga et al. (2023) and Mitnyan et al. (2024) matched such timing with Gaia DR3. In DR4, ag8 ([SCI archive](https://github.com/ag8/sci-archive/tree/main/sci/publications/cd/cd7202ee77be7a981edad0826f5105d6151f2dfbb3827e16ff35ab029f1d859d)) did so for 83 quadruple stars, and [Islam (2026)](https://arxiv.org/abs/2612.32025) found the timed period, within 10%, in 9 of 10 Kepler triples. Islam, Antoine Boubée and Andrew Roberts also tested Gaia's own orbits with eclipse times: at least 39 of our 72 are in their tables, none of the 20 misfits. MV2 of Munim (V470 Cam), Mark Hustad (DE CVn) and Jack Wallner (RR Cae, QS Vir) found single claimed companions missing. In the search of Dominic Oddo ([gaia-tess-eb-atlas](https://github.com/doddo15/gaia-tess-eb-atlas)) KIC 10724533 (as TIC 299156852) shows a signal in its eclipse times only.

New here: 141 published orbits tested star by star, and the names of those that fail.

## Methods
From four papers we took every orbit whose motion Gaia should see well, and fitted Gaia's positions visit by visit. The rules were fixed before this fit, but after a first round with 108 of the stars.

## Results
| Authors' own grade | Orbits | Seen (period, size) | Also date and shape | Published orbit does not fit |
| --- | --- | --- | --- | --- |
| most certain | 60 | 47 | 47 | 3 |
| less certain | 36 | 21 | 19 | 6 |
| very uncertain | 45 | 8 | 6 | 11 |

The other 45 are undecided or differ in size or period.

Seven misfits hold even if other light is mixed in: KIC 10724533 (graded most certain), KIC 2708156 (UZ Lyr), TIC 284800646 and 353990339 (less certain), KIC 6615041, KIC 3936357 and TIC 357034252 (very uncertain). TIC 230002837 would be an eighth, but Gaia caught only two of its eclipses, so we cannot show that it is the right star. For KIC 10724533 the visits scatter by 0.04 milliarcseconds around a straight line and by 0.38 around the published orbit.

**Ruled out**

| Explanation | Why |
| --- | --- |
| Chance | 1 of 260 eclipsing pairs without a claim passes with a borrowed one |
| Gaia is blind to it | added to the visits of these 20 stars 2,400 times, the published orbits were wrongly ruled out twice |
| Wrong star | for all seven, Gaia's own light repeats at the published eclipse period, to 0.002% |

## Limits
- **One control missed its limit.** Claims dealt to other stars pass in 5.2% of cases; above 5% we had meant to drop the test. We kept it and added one of date and shape: 72 stars pass both, and 1.4% of the dealt claims.
- **For most of the 20, only the exact published period and shape are excluded.** With both set free and no other light mixed in, 14 of the 20 are no longer ruled out. Of the seven clearest, only KIC 6615041 then stays clearly excluded (0.10 milliarcseconds allowed, 0.21 demanded); KIC 10724533 (0.78 against 0.93) and TIC 284800646 (0.40 against 0.44) do so only narrowly.
- A third star that shines could cancel the motion at special tilts (chance below 5% for each of the seven).
- UZ Lyr: later work already prefers other orbits (Temelci 2026).

## Discussion
We do not say that these stars have no third star, and we do not know what shifts their clocks. Precise velocities of KIC 10724533 over several years would be an independent test: its published orbit demands a swing of 1.5 km/s each way in 1,874 days.
