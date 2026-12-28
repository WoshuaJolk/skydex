---
parent: j0406-2517-galaxy-flare-2016
id: atlas-light-curve
title: "ATLAS followed the 2016 flare on 34 nights in two filters, at 87 to 100% of the brightness Gaia's data predict"
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-27'
summary: "ATLAS, which the entry had not used, saw the flare from September 2016 to March 2017. It was blue and fell as fast as Gaia's few dates predict, also between those dates. ATLAS shows no second flare in the months it covers up to March 2019. The cause stays open."
evidence:
- label: Data
  value: 863 ATLAS exposures, 2 October 2015 to 27 March 2019; 803 usable, on 209 nights
- label: The flare in ATLAS
  value: 34 nights, 8 September 2016 to 19 March 2017; 27 of them above 3 times the error
- label: Brightness against Gaia's prediction
  value: Cyan 0.95 ± 0.03, orange 1.00 ± 0.07 (zero level from before the flare); 0.87 ± 0.02 and 0.89 ± 0.06 (zero level from winter 2018/19)
- label: Time to fall by a factor e (2.7)
  value: Cyan 109 to 120 days (± 9), orange 113 to 129 (± 24); Gaia's curve on the same nights gives 109 and 112
- label: Colour, cyan divided by orange
  value: 1.31 ± 0.10; a black body of 25,000 K gives 1.37, one of 10,000 K 1.05
- label: Second flare
  value: None seen; an extra 30 µJy averaged over 30 days, 4% of Gaia's brightest visit, would have stood out
images:
  figure: findings/followups/j0406-2517-galaxy-flare-2016/assets/atlas-light-curve/figure.webp
  figure_caption: "Top and middle: light of the flare on each ATLAS night, with both choices of the zero level, against the curve expected from the entry's Gaia data (not a fit). Two nights with errors above 60 µJy are left out. Bottom: all nights with errors below 25 µJy. Bars are 1 sigma."
reproduce:
  command: 'cd findings/followups/j0406-2517-galaxy-flare-2016/code/atlas-light-curve/ && uv run --with numpy python check.py'
  files:
  - path: findings/followups/j0406-2517-galaxy-flare-2016/code/atlas-light-curve/README.md
    label: What each file is, the cuts, and the ATLAS acknowledgement
  - path: findings/followups/j0406-2517-galaxy-flare-2016/code/atlas-light-curve/check.py
    label: Recomputes every number
  - path: findings/followups/j0406-2517-galaxy-flare-2016/code/atlas-light-curve/atlas_exposures.csv
    label: The 863 ATLAS exposures
  - path: findings/followups/j0406-2517-galaxy-flare-2016/code/atlas-light-curve/nights.csv
    label: The 209 nights, with both zero levels and the prediction
  - path: findings/followups/j0406-2517-galaxy-flare-2016/code/atlas-light-curve/gaia_g.csv
    label: Gaia G of the parent entry
  - path: findings/followups/j0406-2517-galaxy-flare-2016/code/atlas-light-curve/passbands.csv
    label: Filter curves of Gaia G and ATLAS
  - path: findings/followups/j0406-2517-galaxy-flare-2016/code/atlas-light-curve/build_tables.py
    label: From the downloaded files to the tables
  - path: findings/followups/j0406-2517-galaxy-flare-2016/code/atlas-light-curve/make_figure.py
    label: Draws the figure
  data_inputs: ATLAS forced photometry on difference images at RA 61.53504, Dec -25.29686; Gaia table of the parent entry; ATLAS filter curves from the SVO Filter Profile Service
---

## Findings
The entry rests on Gaia, with a few DECam and SkyMapper dates. ATLAS, a separate survey, looked far more often.

- **Same flare, same brightness.** We took the entry's Gaia light curve and a black body of 25,000 K as seen from Earth, and worked out what ATLAS should see in each filter. ATLAS saw 87 to 100% of that. Any temperature from 18,000 to 36,000 K changes the prediction by at most 5%.
- **The gaps are filled.** Ten ATLAS nights fall between Gaia's dates of 18 September and 14 November 2016, and seven between 14 November and 9 January. They follow one steady fall. Orange nights scatter 1.3 times more than their errors.
- **Blue in ATLAS too.** The colour alone asks for more than about 11,000 K as seen from Earth (two errors). It gives no upper limit. We see no change of colour with time, but the test is weak.

## The zero level
ATLAS gives the galaxy minus an older comparison image, so "no flare" need not read zero. Before the flare it read -29 ± 4 µJy in cyan and -32 ± 3 in orange, as expected if the comparison image holds some light of the flare. In the winter of 2018/19 it read -15 ± 1 and -19 ± 2, when Gaia still saw 5 to 6 µJy of the flare. That leaves 8 to 9 µJy unexplained. We therefore give both results.

## Limits
- ATLAS has no usable night between 29 March and 8 September 2016. It missed the rise and the peak.
- The night of 8 September, the brightest, has a single exposure. The brightest night with more is 28 September: 252 ± 24 µJy in cyan.
- A flare that came and went between April and July of 2017 or 2018 could be missed. ATLAS data after March 2019 were not requested.
- Three cyan nights from 28 September to 6 October 2016 lie 15 to 26% below the prediction, together about three errors. We do not know why.
- We measured no comparison star in the same images.

**Data.** ATLAS: Tonry et al. 2018, Smith et al. 2020, Heinze et al. 2018, Shingles et al. 2021 (full acknowledgement in the README). Gaia DR4: ESA, DPAC. Filter curves: SVO (Rodrigo et al. 2012, 2024; Rodrigo & Solano 2020). Work done with Claude AI agents.
