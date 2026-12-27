---
parent: tic-333716609
id: older-eclipse-seasons
title: Harvard plates show eclipses in 1908-20, about a century before the star's modern eclipse season
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-26'
summary: 'Harvard plates show eclipses of 0.13 to 0.27 mag in 1908-20 and none in 1921-32; few cover the years just before. A. W. Doos had predicted seasons every 43.00 ± 1.83 years. The spacing is open: 49 and 98 years fit these plates equally well, and 43.0 is 2.3 sigma from 49.'
evidence:
- label: Older season
  value: 'Centred near 1914. Among the plates of 1908-22, those that show the star fainter in eclipse run from 1908.97 to 1920.28; when the season began is not measured. All Harvard plates of 1908-22 together: eclipses 0.20 to 0.27 mag deep (range over six versions of the data), or 0.13 to 0.22 mag without the fitted clock shift'
- label: 1921-32, deepest part of a 43.0-year cycle
  value: 'No eclipses seen: -0.10 to +0.04 mag, each ± 0.04 to 0.06. Planted 43.0-year eclipses come back there at about 0.3 mag'
- label: 1964-70
  value: 'Six to nine Bamberg plates point to eclipses of 0.17 to 0.28 mag, 3.0 to 5.9 times the scatter of neighbour stars (range over two measurements and three assumed clocks)'
- label: Spacing of the seasons
  value: 'Open. The Harvard plates alone fit 49 and 98 years equally well. If the 1964-70 season is real: 49 years, 95% range 45 to 52. Published: 43.00 ± 1.83'
images:
  figure: findings/followups/tic-333716609/assets/older-eclipse-seasons/figure.webp
  figure_caption: 'Top: light lost in mid-eclipse. Circles: Harvard plates. Square: Bamberg plates. Diamonds: ASAS-3, Gaia and TESS, from the parent entry. Black: the published model of the modern season, repeated every 49 years; grey, every 45 to 52 years; dashed, every 43.0 years. Which spacing is right is open, and so are the return dates on the right. Bottom: single plates against hours from the middle of the nearest eclipse, main and second eclipses together, fainter downwards; the shaded strip is the length of an eclipse. Eclipse middles are set 1.2 hours (Harvard) and 0.5 hours (Bamberg) before the published clock. Harvard points are from the first of three analyses, Bamberg points the mean of two; hollow squares were usable in only one.'
reproduce:
  command: 'cd findings/followups/tic-333716609/code/older-eclipse-seasons/ && uv run --with numpy python check.py'
  files:
  - path: findings/followups/tic-333716609/code/older-eclipse-seasons/README.md
    label: What each file is, both tests written beforehand, plates that do not fit, acknowledgements
  - path: findings/followups/tic-333716609/code/older-eclipse-seasons/check.py
    label: Recomputes depths, spacing and controls from the tables here
  - path: findings/followups/tic-333716609/code/older-eclipse-seasons/plates.csv
    label: The star on 2,357 Harvard plates, 1888-1990, in three analyses
  - path: findings/followups/tic-333716609/code/older-eclipse-seasons/neighbours.csv
    label: Ten neighbour stars on the Harvard plates of 1908-22
  - path: findings/followups/tic-333716609/code/older-eclipse-seasons/bamberg.csv
    label: The star and its neighbours on the Bamberg plates of 1964-74, in two analyses
  - path: findings/followups/tic-333716609/code/older-eclipse-seasons/seasons.csv
    label: Modern depths and depth curve by A. W. Doos, copied from the parent entry
  - path: findings/followups/tic-333716609/code/older-eclipse-seasons/make_figure.py
    label: Draws the figure
  - path: findings/followups/tic-333716609/code/older-eclipse-seasons/build_data.py
    label: How the tables were joined (needs intermediate files that are not attached)
  data_inputs: DASCH DR7 light curves (Harvard plates); APPLAUSE DR4 scans of Bamberg plates; Gaia DR3 (VizieR I/355) to calibrate the Bamberg plates; tables of the parent entry. No plate images are attached.
---

## Findings
A. W. Doos found that this star's eclipses come and go. From data of 2000 to 2026 he predicted seasons that return every 43.00 ± 1.83 years. We looked for earlier ones on old photographic plates. There was one, as his picture requires. How far apart the seasons are stays open.

- **1908-22:** Harvard plates show eclipses 0.20 to 0.27 mag deep in three analyses, one of them blind. Of 16 plates within 1.2 hours of an eclipse's middle, 14 show the star over 0.05 mag fainter than usual.
- **1921-32:** no eclipses seen, though a 43.0-year cycle puts its deepest ones here.
- **Clock:** the old eclipses come about 1.2 hours before the published clock (his period of 4.8437 days, counted back a century), 1.3 times its error at that date. This shift was fitted to the same plates and is used above. Without it, 1908-22 gives 0.13 to 0.22 mag and 9 of 18 plates.
- **Spacing:** six versions of the Harvard data are fitted best by 48.75 to 49.75 years. Exactly 43.0 fits worse than no old eclipses, but 44.8, one published error longer, already fits better than none. Counting both errors, 49 and 43.0 differ by only about 2.3 sigma; the true value may lie between.
- **1964-70:** six to nine Bamberg plates, depending on the assumed clock, point to eclipses of 0.17 to 0.28 mag, 3.0 to 5.9 times the scatter of neighbour stars. Likely, not certain: only one or two of them were taken within 0.6 hours of mid-eclipse. A 43.0-year cycle expects eclipses in these years too, so these plates help to tell 49 from 98 years, not from 43.0.

**Neither test we wrote beforehand confirmed 49 years.** The first counted over 0.12 mag in 1917-36 as agreement with 43.0 years. It gave 0.120 ± 0.027, so by the letter 43.0 just passed; but those years include the end of the older season. The 49 years came from a finer look afterwards. The second asked the Bamberg plates for over 4 sigma; our first measurement reached 3.7.

## Ruled out

| Explanation | Why not |
|---|---|
| Plate faults | Ten neighbour stars at the same times in 1908-22: -0.09 to +0.05 mag |
| Chance | The same search at 20 wrong orbital phases finds nothing |
| A search that favours 49 years | Planted 43.0-year seasons come back at 42 to 44 |

## Limits
- **98 years fits the Harvard plates as well as 49.** Only the Bamberg plates point to a season in between. If 49 years is right, the next season would begin around 2048 (2044 to 2051); published is 2042.4 (95% 2040.0 to 2046.0). If the Bamberg plates mislead, it could be decades later.
- The modern season's start (1999.2), peak (2012.4) and shape are values of the published model. The date of 2048 is that start plus one spacing.
- We give no new masses or orbit: that needs a three-body fit including the plates.
- Two Harvard plates near mid-eclipse (1913.20, 1917.19) show no dip. Few plates cover the older season's start. One of 1904.11, in eclipse, reads about 0.5 mag faint in the two versions that have it; one of 1905.04, nearer mid-eclipse, reads only 0.06 to 0.10. The season may have begun before 1908.

## Already known
The changing eclipses, the third star's role and the prediction of further seasons are Anton Wilhelm Doos's work (parent entry; doi:10.5281/zenodo.25174899). As that entry says, Gaia DR4 lists the outer orbit, and Battley et al. 2022, Gaia DR3 and IJspeert et al. 2024 had catalogued the eclipsing pair. Danielius Stasiulis also measured the fading in TESS (Skydex gaia-dr4-tess-74-pairs-changing-eclipses). On 26 December 2026 we found no earlier use of plates for this star in ADS, arXiv, Zenodo or Skydex. VSX, read through its copy at VizieR, lists the star only as an eclipsing pair with half the true period (2.42 days). SIMBAD was offline.

Measured by Haden Wasserbaech, working with Claude AI agents. Data: DASCH DR7, Harvard (Grindlay et al. 2012, arXiv:1211.1051), with APASS (AAVSO) and ATLAS-REFCAT2 (Tonry et al. 2018, arXiv:1809.09157); Bamberg plates of the Dr. Karl Remeis Observatory from APPLAUSE DR4 (doi:10.17876/plate/dr.4); Gaia DR3 (ESA/Gaia/DPAC); modern depths from the parent entry (ASAS-3, Pojmanski 1997; Gaia DR4; TESS, NASA). Full acknowledgements are in the README.

## Corrections

- 2026-12-27: The title and summary no longer give a spacing of 49 years or a return near 2048, because 98 years fits the Harvard plates as well. The row with the return date was taken out; the date now stands under Limits. Two plates of 1904 and 1905 were added there. The measurements are unchanged.
