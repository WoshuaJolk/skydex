---
id: el-ara-v0345-sgr
name: 'EL Ara and V0345 Sgr: two Mira stars whose rhythm has changed by more than a tenth since 1900'
short_description: Two pulsating giants changed rhythm since 1900. One now takes 45 days less per cycle, the other 30 more
claim: 'On Harvard plates the Mira variable EL Ara had a period of about 334 d in 1896-1910 and 304 d in 1970-1988; since 2001 it has been 285 to 290 d, and whether it is still shortening is undecided. V0345 Sgr had about 229 d in 1889-1910 and 248 d in 1970-1989, and about 259 d in 2014-2026. We found no earlier report of either change. Ordinary wandering is not excluded; a helium shell flash is a possible cause, not shown.'
claim_type: new behaviour of two catalogued stars
kind: Mira variables with a changing period
uat:
- Mira variable stars
- Variable stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-23'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/el-ara-v0345-sgr/figure.webp
  figure_caption: 'Top: period in each time window, all from our own fits; horizontal bars run from the first to the last night used. Below: ASAS-SN light curves, nightly values. Black ticks: maxima expected if the period changes steadily; dashed ticks: maxima expected from the best constant period (288.8 d and 253.3 d). Both were fitted to plates, ASAS-3 and Gaia data ending in 2019 (dotted line), without ASAS-SN.'
coords:
  ra_deg: 261.327739
  dec_deg: -59.731213
  epoch_mjd: null
identifiers:
- EL Ara
- Gaia DR4 5912522245343564544
- V0345 Sgr (290.092440, -33.416704)
- Gaia DR4 6744062037367356928
summary_rows:
- label: EL Ara
  value: 334 → 304 → 287 days
  dim: 1896-1910, 1970-1988, 2014-2026
- label: V0345 Sgr
  value: 229 → 248 → 259 days
  dim: 1889-1910, 1970-1989, 2014-2026
- label: Two steady Miras, same method
  value: 227 to 232 days in every window
  dim: DL Pav, QX Ara
reproduce:
  command: 'cd findings/code/el-ara-v0345-sgr/ && uv run --with numpy,scipy,pandas python measure.py && uv run --with numpy,scipy,pandas python asassn_test.py && uv run --with numpy,scipy,pandas python blind_test.py'
  files:
  - path: findings/code/el-ara-v0345-sgr/README.md
    label: What each file is, cuts and traps
  - path: findings/code/el-ara-v0345-sgr/measure.py
    label: Periods by window, one count of cycles, prediction test (a few minutes)
  - path: findings/code/el-ara-v0345-sgr/measure_output.txt
    label: Its output
  - path: findings/code/el-ara-v0345-sgr/asassn_test.py
    label: The models against ASAS-SN data, which they had not seen; change since 2001
  - path: findings/code/el-ara-v0345-sgr/asassn_test_output.txt
    label: Its output
  - path: findings/code/el-ara-v0345-sgr/asassn.csv
    label: ASAS-SN nightly medians, V and g
  - path: findings/code/el-ara-v0345-sgr/blind_test.py
    label: The same models against ATLAS (saturated, times only)
  - path: findings/code/el-ara-v0345-sgr/blind_test_output.txt
    label: Its output
  - path: findings/code/el-ara-v0345-sgr/plates.csv
    label: DASCH magnitudes and plate limits, by night
  - path: findings/code/el-ara-v0345-sgr/asas3.csv
    label: ASAS-3 nightly medians
  - path: findings/code/el-ara-v0345-sgr/gaia.csv
    label: Gaia DR4 G magnitudes
  - path: findings/code/el-ara-v0345-sgr/atlas.csv
    label: ATLAS nightly medians
  - path: findings/code/el-ara-v0345-sgr/neowise.csv
    label: NEOWISE medians per visit
  - path: findings/code/el-ara-v0345-sgr/predicted_dates.csv
    label: Dates of maximum written down before the ATLAS data arrived
  - path: findings/code/el-ara-v0345-sgr/plate_check.csv
    label: 44 stars with a doubtful catalogue period, checked on plates
  - path: findings/code/el-ara-v0345-sgr/fake_test.csv
    label: Artificial light curves on real plate nights, change put in and found
  - path: findings/code/el-ara-v0345-sgr/make_figure.py
    label: Makes the figure
  repo: null
  data_inputs: Public survey data, listed under data. The nightly values used are attached.
credit:
  observed_by: Harvard College Observatory plate collection (DASCH); ASAS-3; ESA Gaia (DPAC); ASAS-SN; ATLAS; NEOWISE
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents. Both stars were already catalogued as Mira variables.
data:
  survey: DASCH (Harvard plates); ASAS-3; Gaia DR4; ASAS-SN; ATLAS; NEOWISE
  release: DASCH Data Release 7; ASAS-3 V light curves 2001-2009; Gaia DR4 epoch photometry and long-period variable table; ASAS-SN Sky Patrol V3, release 85548276addd484b (EL Ara) and its forced photometry of 2026-12-26 (V0345 Sgr); ATLAS forced photometry 2015-2026; NEOWISE single exposures 2014-2024
  usage_rules: 'Public data. This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370; work on DASCH Data Release 7 received support from the Smithsonian American Women''s History Initiative Pool (Grindlay et al. 2012). The table holds DASCH magnitudes and plate limits, averaged by night; no plate images. ASAS-3: Pojmanski 1997, 2002. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ASAS-SN: Shappee et al. (in prep.), Kochanek et al. 2017, Shappee et al. 2014; supported by the Gordon and Betty Moore Foundation (GBMF5490, GBMF10501), the Alfred P. Sloan Foundation (G-2021-14192, G-2026-79678) and the U.S. National Science Foundation (AST-2407205). ATLAS: Tonry et al. 2018, Smith et al. 2020, Heinze et al. 2018, Shingles et al. 2021. NEOWISE: Mainzer et al. 2014, via the NASA/IPAC Infrared Science Archive, which is funded by the National Aeronautics and Space Administration and operated by the California Institute of Technology. Catalogues: GCVS (Samus et al. 2017), AAVSO VSX (Watson et al. 2006).'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex (entries, code files and pull requests), GitHub code search, Zenodo (by name, and files of December 2026 records by Gaia number)
  - ADS full text and arXiv, by name
  - T. Karlsson's O-C diagrams of 510 Miras (var.saaf.se)
  - Tables of Templeton et al. 2005, Lebzelter & Andronache 2011, Vogt et al. 2016, Merchan-Benitez et al. 2023; full text of Nesci 2021 and 2022 and Basu 2026; Coolican 2026; every journal table in VizieR within 2 arcsec of EL Ara
  - General Catalogue of Variable Stars (GCVS), editions of 1988 and 1998 and the current one; AAVSO VSX (copy of November 2026)
  result: 'No report of a period change found for either star, and neither is among the 510 stars of Karlsson. The catalogues do hold differing periods, without comment: for EL Ara the GCVS gave 320 d in 1998 (it cites H. H. Swope 1936, Harvard Annals 90, 207, which we have not read) and gives 293 d now, VSX has 290.2 d, and Uttenthaler et al. 2025 (A&A 700, A187) list 286.9 d, close to our recent values; for V0345 Sgr the GCVS gives 141 d (it cites R. Innes 1917, also not read) and VSX 253 d. Not checked: SIMBAD, which was offline.'
reported_to: not yet
---

## Plain-language summary
Mira stars are old giants that swell and shrink about once a year. Most keep their rhythm to within a few percent. Harvard's photographs of the southern sky, which begin in 1889, show that two have not: EL Ara now takes about 45 days less for a cycle than around 1900, V0345 Sgr about 30 days more.

## Methods
We measured the period separately in each time window. Plates that do not show the star are used too: it was then fainter than the plate could record. The errors include an assumed random wander of 2.2% per cycle.

## Results
| Star seen in | EL Ara (days) | V0345 Sgr (days) |
|---|---|---|
| Plates 1889-1910 | 334 ± 2 (from 1896) | 229 ± 1 |
| Plates 1913-1929 | 325 ± 2 | 234 ± 1 |
| Plates 1930-1939 | 323 ± 2 | 237 ± 1 |
| Plates 1940-1952 | 319 ± 2 | 240 ± 1 |
| Plates 1970-1989 | 304 ± 2 | 248 ± 1 |
| ASAS-3 2001-2009 | 290 ± 2 | 253 ± 2 |
| Gaia DR4 2014-2019 | 286 ± 3 | 255 ± 2 |
| ASAS-SN 2014-2026 | 287 ± 2 | 259 ± 1 |
| ATLAS to 2026 | 289 ± 3 (from 2022) | 260 ± 2 (from 2015) |

NEOWISE infrared data (2014-2024) give about 285 and 259 days.

Models fitted to data ending in 2019 were then compared with ASAS-SN and ATLAS, with rules fixed before we looked at those light curves.

- **V0345 Sgr:** a steadily growing period misses the ASAS-SN maxima since 2020 by 8 days (median), a constant period by 68. In ATLAS (since 2017) the misses are 16 and 60 days, or 16 and 45 without two maxima that fall in gaps. Since 2001 alone the growth is 0.32 ± 0.14 days a year (2.3 sigma, not significant).
- **EL Ara:** still shortening or not is undecided. In ASAS-SN steady shortening does better (7 days, against 16 for a constant 288.8 days). In ATLAS the constant period does (10 days, against 16), but without two maxima that fall in gaps it is a tie. Since 2001 alone the change is −0.18 ± 0.16 days a year.

Models with a bend fit the data to 2019 better than a steady change (only slightly for V0345 Sgr), but predicted the later maxima worse.

## Ruled out
| Explanation | Why not |
|---|---|
| Wrong catalogue period | None was used |
| Today's period all along | Plate years left out of the fit are missed by 1.0 mag with a constant period, by 0.4 to 0.5 with a changing one |
| Fault of the plates or method | Artificial light curves on 40 Miras' plate nights, run with an earlier version of our fit: steady ones came back within 0.9%, changes of 6 to 15% within 1.6 percentage points |
| Light of a neighbour | A steady neighbour can fill in the minima, not change the period |

## Limits
EL Ara was seen on only 21 nights before 1912 and 32 in 1970-1988; in 1914-1929 and 1970-1988 those plates alone do not firmly exclude half the period. ATLAS is saturated for most of the cycle, so only its times were used. QX Ara, one of our two steady stars, had also drifted 50 days from its constant-period dates by 2026, so doing better than a constant period proves little by itself. No spectrum was examined. A blind second analysis of the same archives agrees (335 and 230 days before 1912).

## Discussion
About one Mira in ten wanders up and down by up to 10% over decades (Merchan-Benitez et al. 2023); these two changed by 14% and 13%, each in one direction. That is only a little more, so ordinary wandering is not excluded. Highly significant changes are rare: 8 of 547 Miras in Templeton et al. (2005). One, R Hya, shortened from 495 to 385 days and seemed to level off around 1950 (Zijlstra et al. 2002), but has been shortening again since about 2000 (Joyce et al. 2024). As its cause, a helium shell flash (a burst of helium burning around the core; Wood & Zarro 1981, according to Joyce et al.) and a slow readjustment of its outer layers (Zijlstra et al.) have been proposed. For our two stars the cause is open. Lebzelter & Andronache (2011) compared old and ASAS periods of other Miras. Others were reported this month: V391 Cyg, 485 to 422 days (Coolican, Zenodo 24842129), and V0646 CrA, 305 to 379 days, with three more (Josh Ludan, [Skydex](https://skydex.org/miras-whose-pulse-changed)).
