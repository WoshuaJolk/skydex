---
parent: gaia-four-block-periods
id: eleven-minute-star
title: "The 11.01-minute star Gaia DR4 4103649803175021696: the wave is its own and its clock is steady"
kind: follow-up
author: "Haden Wasserbaech (@spartanhaden)"
date: '2026-12-28'
summary: "Xinghang Yu found this cycle and flagged the star for possible blending. Gaia's own position measurements put the varying light within 0.035 arcsec of the star; the nearest known neighbour is 1.83 arcsec away. Its period held steady from 2014 to 2025, to within 0.1 ms a year."
evidence:
  - label: Period, Gaia and ZTF together
    value: "660.68801 ± 0.00007 s = 11.01147 minutes"
  - label: Brightest
    value: "BJD (TDB) 2458800.0051 + 0.007646852 n"
  - label: Change of the period
    value: "0.01 ± 0.03 ms a year, so none seen (2014 to 2025)"
  - label: Place of the varying light
    value: "within 0.035 arcsec of the star (99.7 percent); nearest known neighbour at 1.83 arcsec"
  - label: Temperature, inferred from colours, distance and dust
    value: "above about 12,000 K, if it is one small, dense star behind standard dust"
images:
  figure: findings/followups/gaia-four-block-periods/assets/eleven-minute-star/figure.webp
  figure_caption: "Top: light curves folded on the common period (curves are fitted sines), and how late the crests come, year by year. Bottom left: Gaia stars around this one; the cross is where the varying light sits. Bottom right: colours of the star, of its field, and of two model stars behind growing dust (lines). With the u-band zero point of the image header, star and field would sit 0.3 lower, the star right beside the 6,250 K model. Bars are one sigma."
  fov_arcsec: 30
coords:
  ra_deg: 278.948195
  dec_deg: -14.68095
reproduce:
  command: "cd findings/followups/gaia-four-block-periods/code/eleven-minute-star/ && uv run --with numpy python check.py"
  files:
    - path: findings/followups/gaia-four-block-periods/code/eleven-minute-star/README.md
      label: What each file is
    - path: findings/followups/gaia-four-block-periods/code/eleven-minute-star/check.py
      label: Recomputes every number on this page
    - path: findings/followups/gaia-four-block-periods/code/eleven-minute-star/numbers.json
      label: Output of check.py
    - path: findings/followups/gaia-four-block-periods/code/eleven-minute-star/search.py
      label: Tries every period from 2 minutes to 1 day
    - path: findings/followups/gaia-four-block-periods/code/eleven-minute-star/gaia.csv
      label: Gaia DR4 brightness of the star and four neighbours
    - path: findings/followups/gaia-four-block-periods/code/eleven-minute-star/ztf.csv
      label: ZTF g and r
    - path: findings/followups/gaia-four-block-periods/code/eleven-minute-star/ps1.csv
      label: Pan-STARRS single exposures
    - path: findings/followups/gaia-four-block-periods/code/eleven-minute-star/positions.csv
      label: Gaia DR4 position at each visit
    - path: findings/followups/gaia-four-block-periods/code/eleven-minute-star/bands.csv
      label: Brightness in six bands
    - path: findings/followups/gaia-four-block-periods/code/eleven-minute-star/colours_field.csv
      label: Colours of the field stars
    - path: findings/followups/gaia-four-block-periods/code/eleven-minute-star/dust_stars.csv
      label: Dust in front of nearby stars on the sky
    - path: findings/followups/gaia-four-block-periods/code/eleven-minute-star/models.csv
      label: Model stars behind dust
    - path: findings/followups/gaia-four-block-periods/code/eleven-minute-star/known_subdwarfs.csv
      label: Known pulsating hot subdwarfs, two temperatures each
    - path: findings/followups/gaia-four-block-periods/code/eleven-minute-star/make_inputs.py
      label: How the tables were made from the public files
    - path: findings/followups/gaia-four-block-periods/code/eleven-minute-star/make_figure.py
      label: Draws the figure
  data_inputs: "Gaia DR4 epoch photometry, epoch astrometry and source table (ESA); ZTF light curves (SNAD viewer); VPHAS+ images (ESO archive); Pan-STARRS1 DR2 (MAST); model spectra and filter curves (SVO)"
---

## Findings
Xinghang Yu's parent entry found this star's 11.0115-minute cycle in Gaia, measured the wave at that period in both ZTF colours, and listed the star under "Additional checks needed" for possible blending. This page makes those checks.

- **The wave is this star's own.** If a star close beside it made the wave, the position Gaia measures would swing with the light. It does not: the varying light sits within 0.035 arcsec of the star. An unseen star 0.1 to 1 arcsec away is excluded as the source too: Gaia measures G by [fitting the star's image](https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu5pho/sec_cu5pho_intro/cu5pho_ssec_inputData.html), so such a wave would come and go with the direction of the scan (chi-square worse by 50 or more). The nearest known neighbour is 1.83 arcsec away.
- **One steady clock.** Gaia and ZTF share one period, 660.68801 ± 0.00007 s, and it changes by less than 0.1 ms a year (3 errors). ZTF red alone prefers 10.934 minutes, as Yu's table already shows, but all the data together prefer 11.0115 by far (gain in chi-square over a constant star 357, against 71, and 161 for the best other period between 2 minutes and 1 day).
- **The colours, distance and dust point to a hot star.** There is no detailed spectrum, and the colours alone have a rival fit: a very metal-poor star of about 6,500 K with almost no dust. With the u-band zero point of the image header it fits as well as any hot star (chi-square 0.3, against 0.7 at 17,000 K). Distance and dust speak against it (table below). If they hold, the star is above about 12,000 K, with the best fits between 17,000 and 30,000 K.
- **It is too large for an ordinary white dwarf.** Gaia's parallax (0.13 ± 0.11 mas) puts it beyond about 2 kiloparsecs, or 6,500 light-years (3 errors). To look this bright from there at any temperature up to 60,000 K, it needs a radius of about 0.1 Suns or more. White dwarfs have about 0.01.

## What else it could be
| Could it be | Result |
| --- | --- |
| A neighbour's light | Fails the position test; the three nearest neighbours' own Gaia light curves are also too steady, by 15 errors or more |
| A 6,300 K star, Gaia DR4's main automatic answer (the same release also tags the star as type B, with low confidence, and its fit with hot-star models gives about 15,100 K behind dust) | None of our models below 9,500 K fits with more than 0.5 mag of dust (A_G). All 267 stars with good parallaxes beyond 2 kiloparsecs and within 5 arcmin have 0.7 or more, by Gaia's automatic values |
| Any star of 10,000 K or less behind that dust (surface gravity log g 3 or more) | Chi-square above 20 for 3 degrees of freedom |

Gaia's main automatic answer can be far too low for hot stars: 13 pulsating hot subdwarfs with 27,000 to 44,000 K from spectra ([Bradshaw et al. 2026](https://arxiv.org/abs/2603.00240)) get 7,100 to 15,400 K.

## Limits
- **The kind of star is open.** One smooth 11-minute wave would suit a pulsating hot subdwarf; the 17 in Bradshaw et al. have cycles of 3.5 to 16.6 minutes. Not excluded: a companion within 0.035 arcsec, or a true cycle of 22 minutes with two equal halves.
- **The temperature** assumes one small, dense star behind standard dust (R_V 3.1); for a swollen star (log g 3) the limit would be about 11,000 K. It rests on u-band images of April and June 2018. Their zero point is uncertain by 0.3 mag (the image header against six field stars); the limits above hold at both ends.
- **Pan-STARRS** (29 points, 2009 to 2013) is too noisy to test the wave: 0.9 ± 0.9 percent, where about 2.5 is expected.

**Next test:** one detailed spectrum. We found none in SDSS DR20.

## Already known
The period, also in both ZTF colours, is Xinghang Yu's. New here are the blend test, the common clock and the temperature estimate. We found no other report of this cycle in Skydex and its pull requests, ADS (with its arXiv preprints), GitHub, VizieR and its copy of VSX, the SCI archive (ag8) or our index of Zenodo records (28 December 2026, UTC; the index ends on 26 December). SIMBAD and the VSX site were offline.

Measured by Haden Wasserbaech, working with Claude AI agents; separate agent runs repeated the period, neighbour and temperature work with their own code. Data: ESA Gaia, processed by the Gaia DPAC (CC BY-NC 3.0 IGO); ZTF (Bellm et al. 2019, Masci et al. 2019; supported by the U.S. National Science Foundation) through the SNAD viewer (Malanchev et al. 2023); VPHAS+ (Drew et al. 2014; ESO programme 177.D-3023), ESO Science Archive; Pan-STARRS1 (Chambers et al. 2016); UKIDSS (Lawrence et al. 2007), used only in the code folder. Models: Castelli & Kurucz 2003 and TMAP, through the SVO.
