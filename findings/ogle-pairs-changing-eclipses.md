---
id: ogle-pairs-changing-eclipses
name: 32 star pairs in the OGLE survey whose eclipses grew, faded or vanished
short_description: '32 OGLE star pairs whose eclipses grew, faded or vanished since 1997; for three we see both the start and the end'
claim: 'In 32 eclipsing pairs of the OGLE Collection of Variable Stars (25 toward the galactic bulge, 7 in the disk) the depth of the eclipses changed between 1997 and 2026. In 18 the eclipses became shallower, in 10 deeper, and in 4 they grew and then faded. Three pairs (BLG-ECL-114214, 223737 and 248114) had no eclipses in the first years of data, then had them for years, and had none when last observed (2023 to 2025). In BLG-ECL-183782, 226535 and 280867 the eclipses ended, and in BLG-ECL-141689 they began. Of the 32, 25 (23 in the bulge, 2 in the disk) pass a test that none of 200 constant bulge pairs passes; it was not tried on constant disk pairs. The other seven are listed because TESS shows the change, by a rule written after we had seen the TESS depths. Gaia DR4 lists long orbits for two of the 32 (BLG-ECL-114214 and 315905), which point to a third star there; the eclipse times of 315905 agree. Such pairs are a known class (Graczyk et al. 2011, Jurysek et al. 2018), and Barbhuiya (2026) and Stasiulis (2026) published lists from other surveys. OGLE does not flag these 32 as changing, and we found no earlier report. A list of 14 likely cases is added.'
claim_type: 'measurement: changing eclipse depths in known eclipsing pairs (no earlier report of the change found as of 2026-12-26)'
kind: eclipsing binaries with changing eclipses
uat:
- Eclipsing binary stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/ogle-pairs-changing-eclipses/figure.webp
  figure_caption: 'Light lost in the middle of the eclipses for nine of the 32 pairs. Filled marks: OGLE, one per night. Open diamonds: TESS, one per 27-day sector. Blue is the main eclipse, orange the other one. Zero means no eclipse. TESS depths are usually right to about 30 % of their value (the scale depends on the star image). TESS points with errors above 3.6 % of the light are not drawn (all of those of BLG-ECL-183782).'
coords:
  ra_deg: 269.687
  dec_deg: -28.89619
  epoch_mjd: null
identifiers:
- OGLE-BLG-ECL-223737 (position given above)
- Gaia DR4 4062564180580694400 (the same star)
- OGLE-BLG-ECL-114214
- Gaia DR4 4068572732249948288 (the same star)
- OGLE-BLG-ECL-248114
- Gaia DR4 4043729954246253568 (the same star)
summary_rows:
- label: Pairs
  value: '32, and 14 likely ones'
  dim: 'periods 0.8 to 82 days, I = 11.7 to 18.4 mag'
- label: Kind of change
  value: '18 shallower, 10 deeper, 4 grew and then faded'
  dim: 'positions in list.csv, measured depths in nights.csv'
- label: Start and end both seen
  value: BLG-ECL-114214, 223737, 248114
  dim: periods 6.01, 20.65 and 5.69 days
- label: False-alarm test
  value: 0 of 200 constant pairs pass
  dim: 'of 110 more with a wrong period given on purpose, 53 looked variable and 1 passes'
reproduce:
  command: 'cd findings/code/ogle-pairs-changing-eclipses/ && uv run --with numpy python depth_test.py OGLE-BLG-ECL-223737'
  files:
  - path: findings/code/ogle-pairs-changing-eclipses/README.md
    label: What each file is, the tests, the controls and the cautions
  - path: findings/code/ogle-pairs-changing-eclipses/list.csv
    label: The 32 pairs
  - path: findings/code/ogle-pairs-changing-eclipses/likely.csv
    label: The 14 likely ones
  - path: findings/code/ogle-pairs-changing-eclipses/left_out.csv
    label: 23 stars we took off the list, with the reason
  - path: findings/code/ogle-pairs-changing-eclipses/nights.csv
    label: Measured depth of the eclipses, night by night
  - path: findings/code/ogle-pairs-changing-eclipses/depths.csv
    label: The same nights averaged over two years
  - path: findings/code/ogle-pairs-changing-eclipses/tess.csv
    label: Depth in TESS
  - path: findings/code/ogle-pairs-changing-eclipses/ogle_blind.csv
    label: Two of the stars measured again in OGLE by another AI agent
  - path: findings/code/ogle-pairs-changing-eclipses/tess_blind.csv
    label: Two of the stars measured again in TESS by the same agent
  - path: findings/code/ogle-pairs-changing-eclipses/depth_test.py
    label: Downloads a star from OGLE, measures its depths and applies two of the five conditions
  - path: findings/code/ogle-pairs-changing-eclipses/five_lines.py
    label: Decides, with all five conditions, and scores the controls
  - path: findings/code/ogle-pairs-changing-eclipses/extra_checks.py
    label: Two more checks of the seven stars in the results table (moved eclipses, any other period)
  - path: findings/code/ogle-pairs-changing-eclipses/all_periods.c
    label: The search over all periods, used by extra_checks.py
  - path: findings/code/ogle-pairs-changing-eclipses/quiet_years.csv
    label: The years without eclipses, looked at over the whole orbit
  - path: findings/code/ogle-pairs-changing-eclipses/all_periods.csv
    label: Changing eclipses against constant ones at every period
  - path: findings/code/ogle-pairs-changing-eclipses/gap.py
    label: Measures the gap between the two eclipses in the seven stars of the results table
  - path: findings/code/ogle-pairs-changing-eclipses/gap.csv
    label: That gap, for groups of years
  - path: findings/code/ogle-pairs-changing-eclipses/line_test.py
    label: Straight line against constant depths, for the disk pairs observed since 2013
  - path: findings/code/ogle-pairs-changing-eclipses/line_control.csv
    label: Its results, with 1,000 other disk pairs as control
  - path: findings/code/ogle-pairs-changing-eclipses/gaia_orbits.csv
    label: Entries of our stars in the orbit table of Gaia DR4
  - path: findings/code/ogle-pairs-changing-eclipses/third_star.py
    label: Tests those long orbits against the OGLE eclipse times
  - path: findings/code/ogle-pairs-changing-eclipses/blind_period.py
    label: Searches the eclipse times of BLG-ECL-315905 for any period, without using Gaia
  - path: findings/code/ogle-pairs-changing-eclipses/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public data. The script downloads up to three small files per star from the OGLE server. TESS images are not attached.
credit:
  observed_by: OGLE (Las Campanas Observatory); NASA TESS; ESA Gaia (DPAC)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'The eclipsing pairs: OGLE (Pietrukowicz et al. 2013; Soszynski et al. 2016 and 2026). Their periods: Soszynski et al. 2026. The long orbits: Gaia DR4. The changes of depth: Haden Wasserbaech, working with Claude AI agents.'
data:
  survey: OGLE-II, OGLE-III, OGLE-IV; TESS; Gaia DR4
  release: 'OGLE Collection of Variable Stars, eclipsing and ellipsoidal binaries of the bulge and disk (I band, 1997 to 2024), read on 24 December 2026; TESS full-frame images, 2019 to 2026; Gaia DR4 table nss_two_body_orbit'
  usage_rules: 'Public data. OGLE: Soszynski et al. 2026, Acta Astronomica 76, 1 (arXiv:2611.25024); Soszynski et al. 2016, Acta Astronomica 66, 405; Pietrukowicz et al. 2013, Acta Astronomica 63, 115; Udalski et al. 2015. TESS: images from the Mikulski Archive for Space Telescopes (MAST), cut out with TESSCut (Brasseur et al. 2019); the TESS mission is funded by the NASA Science Mission Directorate. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required).'
known_check:
  date: '2026-12-26'
  sources:
  - The remarks of the OGLE catalogue (read again on 26 December) and the papers of 2016 and 2026 with their figures
  - NASA ADS full text, by star number, older OGLE names and Gaia number; arXiv; Zenodo (records up to 23 December); GitHub code
  - 'AAVSO VSX (copy at VizieR, October 2026), all VizieR tables at the seven positions of the results table, and the triple-star list of Hajdu et al. 2019'
  - 'Barbhuiya 2026 (Zenodo 25292580) and Stasiulis 2026 (Zenodo 25590811), by position'
  - Gaia DR4 table of two-body orbits (nss_two_body_orbit), by Gaia number
  - Skydex entries, code files and pull requests, by name, position and Gaia number
  result: 'No earlier report of a changing depth found for the 32. VSX has 29 of them, as ordinary eclipsing pairs. Three other stars of our search had been reported and are not counted here: OGLE-GD-ECL-036373 (Barbhuiya), OGLE-GD-ECL-081893 and 170853 (Stasiulis). In Skydex, OGLE-BLG-ECL-315905 is in a data file of vultur-eb-catalogue-purity, which found no credible eclipse in TESS and does not discuss a change. Gaia DR4 has long orbits for three of the 32 (one poorly constrained) and ordinary eclipsing-pair solutions for three; none speaks of a change. Not checked: SIMBAD, which was offline.'
reported_to: not yet
---

## Plain-language summary
Two stars that circle each other edge-on hide each other twice per orbit, normally by the same amount every time. We list 32 pairs where that amount changed since 1997, measured in the public data of OGLE (a sky survey with a telescope in Chile) and TESS (a NASA satellite). In three, the eclipses came and went. An orbit slowly tilted by a third star explains this naturally. Two of the pairs show signs of a third star, but we have not shown that it tilts them.

## How they were found
Such pairs are a known class (Graczyk et al. 2011; Jurysek et al. 2018), with recent lists from other surveys by Barbhuiya (2026) and Stasiulis (2026). OGLE flags 56 in the bulge and disk and calls its flags incomplete. We searched 569,890 of its pairs, 302,567 of them measured well enough to notice a change. The search gave 148 finds, 116 in the bulge and 32 in the disk. We set aside 35 that OGLE flags or others had reported, and 44 more, nearly all because their light curves did not convince us by eye. Of the 69 left, 32 hold up in a second test or in TESS, 14 are likely and 23 were taken off.

## Results
Light lost in the main eclipse:

| Star | Period, days | At first | Strongest | Later |
|---|---|---|---|---|
| BLG-ECL-114214 | 6.01 | none, 1997 to 1999; 6 % on one night in 2000 | 21 %, 2011 | none, 2025 (TESS) |
| BLG-ECL-223737 | 20.65 | none, 1997 to 2003 | about 25 %, 2011 | none, 2023 (two nights) |
| BLG-ECL-248114 | 5.69 | none, 2003 to 2011 | 26 %, 2016 | none, 2021 to 2025 (TESS) |
| BLG-ECL-183782 | 7.25 | 9 to 13 %, 2004 | | none since 2018 |
| BLG-ECL-226535 | 16.17 | about 28 %, 1998 to 2006 | | none since 2022 |
| BLG-ECL-280867 | 45.12 | 21 to 44 %, 2004 to 2005 | | none since 2022 |
| BLG-ECL-141689 | 4.77 | none, 1997 to 1999 | about 30 %, 2004 to 2019 | 18 %, 2023; may be ending (last two nights) |

In each of the seven, the other eclipse was missing in the same years. In GD-ECL-007173 the eclipses fell from 11 % in 2002 to 6 % in 2007; TESS leaves room for about 2 % since 2019.

Gaia DR4 lists orbits of 428 ± 5 days for BLG-ECL-114214 and 838 ± 19 days for BLG-ECL-315905, from a wobble on the sky. Their eclipses repeat every 6.0 and 7.5 days, so the long orbits point to a third star. In BLG-ECL-315905 the OGLE eclipse times agree: both eclipses run early and late as that orbit predicts (0.71 ± 0.15 of the predicted size, 4.7 sigma). A second program, not told Gaia's period, tried all periods from 60 to 3,500 days on those times and found 832 days best. In BLG-ECL-114214 the times are not precise enough to tell.

Two more AI agents found the same changes with their own programs: one, not shown our numbers, in GD-ECL-007173, BLG-ECL-223737 and 248114, the other in the seven stars of the table.

## Ruled out
| Idea | Why not |
|---|---|
| Wrong period, so that eclipses slip into daytime | All 69 were compared with constant pairs at simple multiples of the period; six were taken off. For the seven stars of the table, constant eclipses fit far worse at every period tried, up to 150 days |
| The eclipses only moved along the orbit | In the years without eclipses OGLE covers 83 to 100 % of the orbit of the seven stars; the most significant dip anywhere takes about 4 % of the light. TESS covers all of it for BLG-ECL-114214 |
| Change of camera | OGLE changed cameras in 2001 and 2010. The change shows while one camera was in use, or the eclipses are missing altogether for years |
| Only an oval orbit turning in its own plane | Where both eclipses were once seen in the same years, as in the seven stars, this can hide one of them at other times, never both. Both were absent |
| Chance, for most of the list | Copies of a quarter of the pairs, with constant eclipses, went through the same search. One false find came out in the bulge and one in the disk, so about 4 of the 116 bulge finds and 4 of the 32 disk finds should be chance. The second test then passes 0 of 200 constant bulge pairs. It was not tried on constant disk pairs. There we added a simpler check last: in the six disk pairs observed since 2013, a straight line in time beats constant depths by 278 to 903 in chi-square, against at most 223 in 1,000 other disk pairs (above 56 in 15 of them) |

## Limits
- Seven of the 32 fail at least one of the five conditions of our OGLE test. They are listed because TESS shows the change, by a rule written after we had seen the TESS depths. In GD-ECL-092760 and 135753 the OGLE test alone sees no change, but TESS itself saw the main eclipse change between its visits: from about 9 to 5 % (2023 to 2026) and from about 10 to 17 % (2019 to 2025).
- Three of the five conditions were added after the first two had let through too many pairs with a wrong period.
- Starts and ends are uncertain by the gaps between nights. BLG-ECL-223737 still lost 2 to 3 % in 2018.
- We fitted no orbits and have no spectra. In BLG-ECL-223737, 226535 and, less surely, 280867 the gap between the two eclipses also drifted, by 0.7 to 1.6 % of the period in about 9 to 15 years. Most likely these orbits turn in their own plane as well; that alone cannot remove both eclipses.

## Corrections
- 2026-12-27: The claim now names earlier work on such pairs, and says how many of the 32 pass the test in OGLE alone and how many are listed because of TESS. The measurements are unchanged.
