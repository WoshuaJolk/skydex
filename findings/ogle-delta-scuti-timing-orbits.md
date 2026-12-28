---
id: ogle-delta-scuti-timing-orbits
name: 'The beat of 591 pulsating stars toward the Galactic bulge runs early and late in cycles of 50 to 997 days'
batch_count: 591
short_description: 591 of 9,901 delta Scuti stars show delays of 13 to 464 seconds in OGLE-IV; Gaia shows them for 466 stars together
claim: 'In OGLE-IV, the beat of 591 of 9,901 delta Scuti stars toward the Galactic bulge runs early and late by 13 to 464 seconds, repeating every 50 to 997 days, as expected if each star circles a companion. About 5% may be false alarms. Checks not used in the search show the same delays: OGLE-III in 129 of the 130 stars it can test one by one, a second pulsation of the same star, within the errors, in 54 of 54, and Gaia DR4 0.96 ± 0.03 of the size for 466 stars together. The orbits are inferred from timing alone. The stars are from the OGLE catalogue, and finding companions from the timing of pulsations is a standard method (Murphy et al. 2018).'
claim_type: 'measurement: timing of known pulsating stars'
kind: pulsating stars with a repeating timing delay
uat:
- Delta Scuti variable stars
- SX Phoenicis variable stars
- Binary stars
- Galactic bulge
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/ogle-delta-scuti-timing-orbits/figure.webp
  figure_caption: 'Top: delay of the pulsation of OGLE-BLG-DSCT-03829; each dot is a group of nights, the line an orbit fitted to OGLE-IV alone. Bottom left: size of the delay in OGLE-III against OGLE-IV for the 130 stars that OGLE-III can test one by one. Bottom right: how much of the OGLE-IV delay other data show, for all stars together (1 = all of it). Orange: stars with periods of 1,000 to 2,000 days, not part of the claim. Grey: control with the orbits of other stars.'
coords:
  ra_deg: 268.3430
  dec_deg: -29.0990
  epoch_mjd: null
identifiers:
- OGLE-BLG-DSCT-03829
- Gaia DR4 4056577438368890112
- OGLE-BLG-DSCT-06399
- OGLE-BLG-DSCT-05262
- OGLE-BLG-DSCT-04466
- OGLE-BLG-DSCT-06001
- OGLE-BLG-DSCT-05756
- OGLE-BLG-DSCT-05818
- OGLE-BLG-DSCT-04586
- All 591 names are in stars.csv, with Gaia DR4 numbers for 576
summary_rows:
- label: Stars with a repeating delay
  value: 591 of 9,901
  dim: periods of 50 to 997 days; about 5% may be false alarms
- label: Size of the delay
  value: 13 to 464 s, median 126 s
  dim: to each side, counted as a round orbit
- label: OGLE-III, 2001 to 2009
  value: 129 of 130 repeat
  dim: same period, size and phase within the errors; about 27% would by chance
- label: Gaia DR4 against OGLE-IV
  value: 0.96 ± 0.03 of the size
  dim: 466 stars together; 0.97 ± 0.06 for 101 stars with periods near one year
- label: Largest delay, OGLE-BLG-DSCT-03829 (I 14.0)
  value: about 710 days, orbit of 492 to 499 light-seconds
  dim: 'if it is an orbit; along the line of sight; partner of at least 1.0 to 1.5 Suns if the pulsating star has 1 to 2 (assumed)'
reproduce:
  command: 'cd findings/code/ogle-delta-scuti-timing-orbits/ && uv run --no-project --with numpy,scipy,astropy python check.py && uv run --no-project --with numpy,scipy,astropy python timing.py OGLE-BLG-DSCT-03829'
  files:
  - path: findings/code/ogle-delta-scuti-timing-orbits/README.md
    label: 'What each file is, the rule, all controls, what we do not understand'
  - path: findings/code/ogle-delta-scuti-timing-orbits/stars.csv
    label: 'The 591 stars: position, delay, period, and the same delay in other data'
  - path: findings/code/ogle-delta-scuti-timing-orbits/stars_long.csv
    label: '177 less certain stars at 1,000 to 2,000 days, not part of the claim'
  - path: findings/code/ogle-delta-scuti-timing-orbits/check.py
    label: 'Recounts the numbers of this page and repeats the Gaia test'
  - path: findings/code/ogle-delta-scuti-timing-orbits/timing.py
    label: 'Finds the delay in the light curve of any of these stars'
  - path: findings/code/ogle-delta-scuti-timing-orbits/search.py
    label: 'The search with its controls and its rule'
  - path: findings/code/ogle-delta-scuti-timing-orbits/search_peaks.csv
    label: 'Strongest signals, real and control'
  - path: findings/code/ogle-delta-scuti-timing-orbits/searched.csv
    label: 'All 9,901 stars searched, with their timing errors'
  - path: findings/code/ogle-delta-scuti-timing-orbits/planted.csv
    label: '600 artificial orbits and what the search made of them'
  - path: findings/code/ogle-delta-scuti-timing-orbits/planted_walks.csv
    label: 'Artificial wandering clocks, the same way'
  - path: findings/code/ogle-delta-scuti-timing-orbits/gaia_visits_1.csv
    label: 'Gaia DR4 brightness, visit by visit (first half of the stars)'
  - path: findings/code/ogle-delta-scuti-timing-orbits/gaia_visits_2.csv
    label: 'Gaia DR4 brightness, visit by visit (second half)'
  - path: findings/code/ogle-delta-scuti-timing-orbits/make_figure.py
    label: 'Draws the figure'
  repo: null
  data_inputs: 'OGLE light curves of OGLE-BLG-DSCT-03829 and Gaia DR4 brightness of 466 stars (attached); timing.py fetches the light curves of the other stars from the OGLE Collection of Variable Stars.'
credit:
  observed_by: OGLE; ESA Gaia (DPAC)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The stars and their pulsations are from OGLE (Pietrukowicz et al. 2020; Soszynski et al. 2021), and Netzel et al. (2022) studied the second pulsations of most of them. Finding companions from the timing of pulsations is a standard method: Murphy et al. (2018) for 341 Kepler delta Scuti stars, Dholakia et al. (2025) with TESS, and in OGLE data Hajdu et al. (2015, 2021) and Prudil et al. (2019) for RR Lyrae stars, Rathour et al. (2024) for Cepheids, and Ádám et al. (2023) for delta Scuti stars seen in the light of eclipsing binaries.'
data:
  survey: OGLE-IV; OGLE-III; Gaia DR4
  release: OGLE Collection of Variable Stars, delta Scuti stars toward the Galactic bulge, I and V light curves 2001 to 2019; Gaia DR4 epoch photometry
  usage_rules: 'Public data. OGLE: Pietrukowicz et al. 2020 (Acta Astron. 70, 241), Soszynski et al. 2021 (Acta Astron. 71, 189), Udalski et al. 2008 and 2015. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required).'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex entries and their code files by star name and topic, and pull requests by topic (up to number 4330)
  - ADS by topic, by star names, and papers citing the OGLE lists; arXiv by topic
  - Zenodo records that mention Gaia DR4, by topic; GitHub code and repositories by star name and topic; VizieR table titles
  - Remarks of the OGLE list (stars with eclipses or changes of shape)
  - Gaia DR4 tables of two-body orbits and of possible compact companions, by Gaia number
  result: 'We found no search of the whole OGLE delta Scuti list for timing orbits, and no such orbit for any of the 591. Ádám et al. (2023, A&A 674, A170) timed delta Scuti stars whose OGLE-IV light also shows eclipses or changes of shape: in OGLE-BLG-ECL-262353 pulsation and eclipses shift together every 1,249 days, and the beat of OGLE-BLG-DSCT-06913 seems to shift back and forth. Neither is among ours. OGLE lists 34 of its delta Scuti stars with eclipses or changes of shape that show a companion; none is among ours. None of the 576 with a Gaia DR4 number is in the DR4 table of two-body orbits. Gaia DR4 lists OGLE-BLG-DSCT-03829 as a possible close pair of 0.2988 days, but that is twice its pulsation period. ADS often misses names inside tables, and SIMBAD was offline and not asked. Mathur (2026, Zenodo 25104052) searched 4,560 eclipsing, ellipsoidal and pulsating stars for longer orbits with ZTF and Gaia; his star list is not public, so an overlap is possible. Our own entry sx-phe-timing-orbits covers 40 other stars, timed with ZTF.'
reported_to: not yet
---

## Plain-language summary
Some stars swell and shrink about every hour and a half, almost as steadily as a clock. If one circles a companion, its beat arrives late when the star is farther away and early when it is nearer. In 591 stars toward the center of the Milky Way the beat shifts back and forth like this, by up to eight minutes to each side.

## Methods
We searched the 9,901 OGLE-IV delta Scuti stars with at least 150 points for a repeating delay. The rule, settled on a trial sample of 160 stars before we looked at the others, asks for one clear period, seen alike in both halves of the data. OGLE-III, second pulsations and Gaia were kept for checks.

## Results
- **OGLE-III agrees.** Of the 130 stars it can test one by one, 129 show the same delay years earlier.
- **Second pulsations agree.** In 54 stars the first overtone can be timed too. In all 54 its delay is the same within the errors, and 46 show it clearly on their own.
- **Gaia agrees.** With the orbits fixed from OGLE, Gaia's own times show 0.96 ± 0.03 of the delay, in a test written down before we opened the Gaia data.
- **Largest delay.** OGLE-BLG-DSCT-03829 seems to follow a slightly stretched orbit (eccentricity about 0.25) of 710 days. If it has the mass of 1 to 2 Suns (assumed), its partner has at least 1.0 to 1.5, which an ordinary star can have.

**Ruled out or disfavoured**

| Explanation | Why |
| --- | --- |
| Noise | with whole seasons shuffled, 23 to 29 of the 9,101 stars without a candidate pass with periods below 1,000 days |
| A yearly error in OGLE | 101 stars with periods near one year show 0.97 ± 0.06 of the delay in Gaia |
| Two close rhythms beating | would also change the size of the pulsation; we kept only stars where that signal is under a fifth as strong |
| A wandering beat | of 375 artificial ones none passes below 480 days (425 of our stars), 7 pass at 480 to 1,000 days |

## Limits
- No velocities confirm the orbits. A star that slowly changes as a whole could shift all its pulsations alike.
- About 5% may be false alarms, most of them among the 275 weakest signals (strength below 100 in stars.csv).
- Small delays are mostly missed: 22 of 93 artificial ones of 60 seconds were found.
- In the V band the sizes come out 7% smaller, which we cannot explain.
- Another 177 stars, at 1,000 to 2,000 days, are not counted. We drew this line after seeing that they agree less well with OGLE-III (42 of 53) and the other data.

## Discussion
Murphy et al. (2018) found 341 such binaries with Kepler, so many were expected here. Velocities averaged over a whole beat would test each orbit. The clearest case, OGLE-BLG-DSCT-03829, should move by about 16 km/s to each side.

## Corrections
- 2026-12-27: The title and short description now state only the measured delays; companions are named in the claim as the expected cause, inferred from timing alone. The claim now names the OGLE catalogue and earlier work on the method. The measurements are unchanged.
