---
id: nine-stars-months-of-flicker
name: 'Four stars that flickered for months, then calmed down'
batch_count: 4
short_description: 'Four stars were up to 0.36 mag brighter and flickered for 6 to 9 months, then calmed down; five weaker cases'
claim: 'Four stars between magnitude 13 and 18 (A to D) each had one main spell of 6 to 9 months in 2019 in which they were brighter, by up to 0.36 mag in single Gaia visits, and changed within hours. Gaia and ZTF saw each spell separately, and in ZTF, in red and in green light, no other 100 days reach half of the rise. Comparison stars nearby showed no extra flicker. In star A the light rose and fell every 1.26 days during the spell. Five more stars (E to I) showed spells of this kind with weaker evidence. The cause is open.'
claim_type: new behaviour of catalogued stars (no earlier report found as of 2026-12-27)
kind: stars with a months-long spell of brightening and flicker
uat:
- Variable stars
- F stars
- Time domain astronomy
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/nine-stars-months-of-flicker/figure.webp
  figure_caption: 'Top: the nine stars over eleven years; E to I are the weaker cases. Bottom: C in 2019, and A folded on 1.26 days. Up is brighter.'
coords:
  ra_deg: 340.387755
  dec_deg: 29.114304
  epoch_mjd: null
identifiers:
- Gaia DR4 1887459528970229504
- Gaia DR4 4322955987267065984
- Gaia DR4 2030119577834775168
- Gaia DR4 2053680290950666496
- Gaia DR4 508085598809840768
- Gaia DR4 5612158075488662400
- Gaia DR4 1876489941976371584
- Gaia DR4 1966243179238441856
- Gaia DR4 5711661438258378496
summary_rows:
- label: Strongest 100 days
  value: 0.03 to 0.15 mag brighter on average in red light, 0.05 to 0.26 in green
  dim: ZTF, stars A to D
- label: Length of the spell
  value: about 6 to 9 months
  dim: in steps of 30 days, stars A to D
- label: Wave in star A
  value: 1.26 days
  dim: TESS and ZTF separately
- label: False alarms of the ZTF test
  value: 1 in 497
  dim: same stars, other dates
- label: Coordinates on this page
  value: star B
  dim: the brightest one
reproduce:
  command: 'cd findings/code/nine-stars-months-of-flicker/ && uv run --with numpy,pandas python measure.py'
  files:
  - path: findings/code/nine-stars-months-of-flicker/README.md
    label: What each file is, how the stars were found, all checks
  - path: findings/code/nine-stars-months-of-flicker/measure.py
    label: Recomputes the quoted numbers from the tables
  - path: findings/code/nine-stars-months-of-flicker/make_figure.py
    label: Draws the figure
  - path: findings/code/nine-stars-months-of-flicker/position_test.py
    label: Finds where the added light sits (needs Gaia's CCD positions)
  - path: findings/code/nine-stars-months-of-flicker/stars.csv
    label: The stars, with Gaia values and earlier listings
  - path: findings/code/nine-stars-months-of-flicker/results.csv
    label: Measured numbers for each star
  - path: findings/code/nine-stars-months-of-flicker/gaia_visits.csv
    label: Gaia DR4 visits
  - path: findings/code/nine-stars-months-of-flicker/ztf_points_1.csv
    label: ZTF points, stars A to C
  - path: findings/code/nine-stars-months-of-flicker/ztf_points_2.csv
    label: ZTF points, stars D to H
  - path: findings/code/nine-stars-months-of-flicker/asassn_nights.csv
    label: ASAS-SN nights
  - path: findings/code/nine-stars-months-of-flicker/tess_star_A.csv
    label: TESS light curve of star A, summer 2019
  - path: findings/code/nine-stars-months-of-flicker/gaia_comparison.csv
    label: Gaia comparison stars
  - path: findings/code/nine-stars-months-of-flicker/ztf_comparison.csv
    label: ZTF comparison stars
  - path: findings/code/nine-stars-months-of-flicker/candidates_judged_by_ztf.csv
    label: The 64 candidates judged with ZTF
  - path: findings/code/nine-stars-months-of-flicker/test_at_other_dates.csv
    label: The same test at 497 other dates
  - path: findings/code/nine-stars-months-of-flicker/steady_stars_matched.csv
    label: Temperatures of 500 matched steady stars
  - path: findings/code/nine-stars-months-of-flicker/positions.csv
    label: Offsets of the added light from the stars
  repo: null
  data_inputs: Public survey data, listed under data. The light curves of the nine stars are attached.
credit:
  observed_by: ESA Gaia (DPAC); ZTF; ASAS-SN; NASA TESS; LAMOST
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. Known before as variable, without a description of the spell: all nine (Gaia DR4 variability flag; A, C and E also with a high automatic score for microlensing); star C also in AAVSO VSX and in Chen et al. (2020, ApJS 249, 18); ZTF alerts for A, B, C, D and G.'
data:
  survey: Gaia DR4; ZTF; ASAS-SN; TESS; LAMOST
  release: Gaia DR4 epoch photometry, epoch astrometry and source tables; ZTF public light curves, March 2018 to October 2025; ASAS-SN Sky Patrol V3 (release 85548276addd484b); TESS sector 14 full-frame images; LAMOST DR10
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; data via the NASA/IPAC Infrared Science Archive, read through the SNAD mirror (Malanchev et al. 2021). ASAS-SN: Shappee et al. 2014, Kochanek et al. 2017. TESS: NASA TESS mission (Ricker et al. 2015), via MAST at STScI (TESScut, Brasseur et al. 2019). LAMOST: Guoshoujing Telescope, National Astronomical Observatories, Chinese Academy of Sciences. ALeRCE: Förster et al. 2021. VizieR: CDS, Strasbourg.'
known_check:
  date: '2026-12-27'
  sources:
  - By Gaia number - Skydex (3,057 entries and their files, pull requests), ADS full text, GitHub code search, copies of 19 public Gaia DR4 lists there, the SCI archive of ag8 on GitHub, the descriptions of about 4,600 Zenodo records on astronomy (to 26 December) and files of some of them, the Gaia science alerts and the microlensing table in DR4
  - By position - AAVSO VSX, ZTF variables (Chen et al. 2020), ATLAS variables (Heinze et al. 2018), ASAS-SN variables, Swift X-ray sources (Harvard copy of VizieR), ALeRCE (ZTF alerts), LAMOST DR7 and DR10, SDSS DR20
  - By behaviour (months of brightening or flicker in F stars) - ADS and arXiv abstracts, Skydex, Zenodo descriptions
  result: 'No description of any of the spells found, and no class of stars with this behaviour. Listed as variable without a description: all nine in Gaia DR4 (C, D, E and H with the automatic class "solar-like"; rotation periods of 1.80, 1.41 and 1.10 days for C, E and H; its preliminary "Multiclass" classifier gives A, C and E scores of 0.994, 0.962 and 0.969 for microlensing, but none of the nine is in its microlensing table); star C in AAVSO VSX (type ROT, no period) and among the suspected variables of Chen et al. (2020). ZTF sent automatic alerts for A, B, C, D and G during the spells. Star A is one of many known variables in a results file of Krausch (2026, Zenodo 25106918). Not checked: SIMBAD (offline), the live version of AAVSO VSX except for B (server errors), ATLAS light curves.'
reported_to: not yet
---

## Plain-language summary
Four almost steady stars became brighter for months in 2019, changed from hour to hour, and then calmed down. Two sky surveys saw each spell. Five more stars may have done the same. We do not know the cause.

## Introduction
Gaia DR4 marks all nine as variable. One of its automatic classifiers gave A, C and E high scores for microlensing (0.96 to 0.99; Chornay et al. 2026, arXiv:2612.02893), but none of the nine is among its 1,360 microlensing candidates (Wyrzykowski et al. 2026, arXiv:2612.04044). Star C is also in AAVSO VSX and among the suspected variables of Chen et al. (2020). We found no description of the spells.

## Methods
We searched Gaia DR4 light curves for stars that are quiet except in one window of up to 200 days. ZTF can judge 64 of the hits. Eight were brighter in that window than in any other, in red and in green light (at other dates 1 in 497 passes this test). Seven of these also flickered (A to G). H and I are earlier hits, seen by ASAS-SN.

We call a spell firm if ZTF, in each colour, has at least 20 nights before, during and after the strongest 100 days and a mean rise at least twice that of any other 100 days, and if Gaia visits a few hours apart differ at least 3 times as much as in quiet years. A to D pass. We set this rule after measuring the stars.

## Results

| Star | Gaia DR4 | Magnitude | Strongest 100 days from | Mean rise, ZTF red / green (mag) | Highest Gaia visit (mag) |
|---|---|---|---|---|---|
| A | 4322955987267065984 | 17.3 | 13 Jul 2019 | 0.07 / 0.15 | 0.19 |
| B | 1887459528970229504 | 13.4 | 29 Aug 2019 | 0.03 / 0.05 | 0.15 |
| C | 2030119577834775168 | 15.6 | 7 Jun 2019 | 0.12 / 0.16 | 0.27 |
| D | 2053680290950666496 | 17.6 | 19 Jul 2019 | 0.15 / 0.26 | 0.36 |

- **One main spell.** Leaving out the 150 days before and the 300 days after the strongest 100 days, no other 100 days with at least 8 ZTF nights (2018 to 2025) reach half of the rise, in either colour.
- **Fast.** Gaia visits 2 to 8 hours apart differ by 0.04 to 0.14 mag (rms), 5 to 16 times as much as in quiet years.
- **Bluer.** The rise in green light is 1.3 to 1.9 times that in red.
- **A wave.** From July to September 2019 star A rose and fell every 1.26 days, in TESS and in ZTF separately. After mid-2020 no such wave above about 1% is left.

**Weaker cases**

| Star | Gaia DR4 | Strongest 100 days from | Mean rise (mag) | Why weaker |
|---|---|---|---|---|
| E | 508085598809840768 | 2 Aug 2018 | 0.16 / 0.23 | Clear, but ZTF began inside the spell, and a second one is possible: 0.12 / 0.16 brighter on 13 Feb 2020, then no ZTF data until October 2022 |
| F | 5612158075488662400 | 5 Nov 2018 | 0.06 / 0.10 | 13 red, 8 green nights; ZTF red began inside the spell |
| G | 1876489941976371584 | 3 Apr 2019 | 0.06 / 0.06 | 15 red, 12 green nights; fast changes only 2.1 times the quiet level |
| H | 1966243179238441856 | 20 Mar 2016 | 0.04 (ASAS-SN) | One colour, 12 nights |
| I | 5711661438258378496 | 2 Nov 2015 | 0.04 (ASAS-SN) | One colour, 22 nights |

## Ruled out

| Explanation | Why not (A to D) |
|---|---|
| Fault of one telescope | Two surveys saw each spell |
| Trouble in the whole field | Of 555 light curves of stars nearby, three show half the rise, none the extra flicker |
| A neighbouring star | Gaia puts the added light within 0.01 arcsec of each star |
| Microlensing (a passing mass that magnifies the star) | A normal event is smooth and equally strong in all colours. The best lensing curve leaves 3 to 12 times the quiet scatter in Gaia, and green rose more than red |

## Discussion
A bright area on a rotating star, or a pulsation, could give star A's wave. Neither is shown. An unseen close companion is not excluded: 0.01 arcsec is more than 10 times the Earth-Sun distance for these stars. We found no spectrum taken during a spell.

## Limits
- All four spells fall in 2019 partly by selection: ZTF began in March 2018, and Gaia's DR4 data end in January 2020.
- Gaia's automatic analysis gives all nine 6,900 to 7,900 K; of 500 comparable steady stars, 38 lie between 6,850 and 8,000 K. We set this range after seeing the first stars, and picked H and I with it in mind. 293 hits that ZTF cannot judge show no such preference; many look like blends.
- Weaker, shorter rises outside the main spell occur in at least A, C and D; A was 0.03 to 0.06 mag brighter in March and April 2017.
- The search keeps only stars with one main spell; its rule was loosened until star A passed.
