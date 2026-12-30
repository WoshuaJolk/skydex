---
id: ztf-white-dwarf-eclipse-survey
name: "Eclipsing white dwarfs in ZTF: 139,895 stars searched, one new system and a limit on the rest"
batch_count: null
short_description: "ZTF and ATLAS independently detected eclipses of 41 white dwarfs; for one of them we found no earlier report"
claim: "In a search of the ZTF light curves of 139,895 white dwarf candidates for eclipses of 2 to 65 minutes every 1 to 24 hours, ATLAS independently shows the eclipses of 41 stars at the period and phase ZTF predicts: 40 known systems, 11 of them too weak in ZTF for the survey's own lists, and WDJ083605.04+225818.10, for which we found no earlier report. The search finds 51% of planted eclipses 0.3 to 3 mag deep, so at most 0.34% (95% confidence, every listed star counted) of the 114,587 stars the limit covers are such systems, 63 known ones aside."
claim_type: archival survey
kind: "search for eclipsing white dwarfs with measured recovery"
uat:
  - White dwarf stars
  - Eclipsing binary stars
  - Compact binary stars
  - Surveys
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-29"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: ps1
  figure: "findings/assets/ztf-white-dwarf-eclipse-survey/figure.webp"
  figure_caption: "Top: share of planted eclipses found, by depth and length. Middle: the same by period and by brightness, for depths of 0.3 to 3 mag; bars are 95% intervals. Bottom: what the 211 stars on the main list are. Data: ZTF; Gaia and ATLAS for the checks."
coords:
  ra_deg: 129.020956
  dec_deg: 22.971542
  epoch_mjd: null
identifiers:
  - "WDJ083605.04+225818.10"
  - "Gaia DR3 666075283592407040"
  - "Gaia DR4 666075283592407040"
summary_rows:
  - label: Searched
    value: "139,895 white dwarf candidates"
    dim: "Gaia EDR3, G below 20, north of -30 degrees, at least 30 usable ZTF points. 138,073 of them could enter the lists: 1,517 fast-moving stars have no calibrated line, 305 have single bad exposures. The limit covers 114,587"
  - label: Ordinary stars above the line
    value: "17 of 9,388, 0.18%"
    dim: "95% range 0.11 to 0.29%; the line was set for 0.10%. Four of the 17 are known eclipsing systems; without them 0.14%. The second list has its own line: 20 of 9,388"
  - label: Recovery
    value: "51% of planted eclipses 0.3 to 3 mag deep"
    dim: "1,113 of 2,196. From bright to faint stars 65, 61, 53 and 41%"
  - label: Known systems kept apart
    value: "10 of 20 found"
    dim: "9 of 18 without two whose ZTF data we had studied before"
  - label: Eclipses confirmed by ATLAS
    value: "41 stars, 40 of them known"
    dim: "The other is WDJ083605.04+225818.10, 66.64 minutes, entry wdj0836p2258-eclipsing-brown-dwarf-candidate. 30 of the 41 are on the two lists; 11 known ones lie below both lines, at the right period"
  - label: Limit
    value: "at most 0.34% are such systems"
    dim: "95% confidence, all 146 listed stars counted, 63 known systems set aside; 0.39% with them."
  - label: Unresolved
    value: "94 of 211 stars on the main list"
    dim: "None shows a clean repeating eclipse. 11 were tested in a second survey and not confirmed, 13 could not be tested, 70 were not tested."
viewer_data:
  export_pill: "Share of planted white dwarf eclipses found in ZTF, and what the listed stars are"
reproduce:
  command: "python3 findings/code/ztf-white-dwarf-eclipse-survey/verify.py"
  files:
    - path: findings/code/ztf-white-dwarf-eclipse-survey/README.md
      label: "What each file is, and its limits"
    - path: findings/code/ztf-white-dwarf-eclipse-survey/verify.py
      label: "Recomputes the quoted numbers and the limit (standard library, seconds)"
    - path: findings/code/ztf-white-dwarf-eclipse-survey/listed_stars.csv
      label: "All 307 stars on the two lists, with period, score, status and second-survey result"
    - path: findings/code/ztf-white-dwarf-eclipse-survey/second_survey_tests.csv
      label: "The 135 stars tested in ATLAS, Gaia DR4 and Pan-STARRS: confirmed, not confirmed, not testable"
    - path: findings/code/ztf-white-dwarf-eclipse-survey/planted_eclipses.csv
      label: "The 3,200 planted eclipses and which were found"
    - path: findings/code/ztf-white-dwarf-eclipse-survey/sample.csv
      label: "Stars, lines and recovery by brightness"
    - path: findings/code/ztf-white-dwarf-eclipse-survey/twenty_known_eclipsers.csv
      label: "The 20 known systems kept apart"
    - path: findings/code/ztf-white-dwarf-eclipse-survey/catalogue_check.csv
      label: "88 systems of the public ZTF catalogue in this search"
    - path: findings/code/ztf-white-dwarf-eclipse-survey/limit_by_kind.csv
      label: "The limit for each depth and length"
    - path: findings/code/ztf-white-dwarf-eclipse-survey/detector_column_test.csv
      label: "Two listed stars whose faint points sit on one detector column"
    - path: findings/code/ztf-white-dwarf-eclipse-survey/detector_column_nights.csv
      label: "The same two stars on their best-covered nights: brightness against detector column"
    - path: findings/code/ztf-white-dwarf-eclipse-survey/wdj1350p0522_near_dip.csv
      label: "ZTF points of WDJ135024.28+052252.36 near its predicted dip"
    - path: findings/code/ztf-white-dwarf-eclipse-survey/limit.py
      label: "The limit for any number of listed stars (needs numpy, scipy)"
    - path: findings/code/ztf-white-dwarf-eclipse-survey/make_figure.py
      label: "Draws the figure"
    - path: findings/code/ztf-white-dwarf-eclipse-survey/searches.json
      label: "Where earlier reports were looked for"
  data_inputs: "ZTF public data release 23 light curves and exposure tables; public ATLAS images, measured by us, and photometry from the ATLAS forced-photometry server; Gaia DR4 and Pan-STARRS DR2 epoch photometry; Gaia EDR3 white dwarf catalogue (arXiv:2106.07669); public ZTF catalogue of eclipsing white dwarfs (doi:10.5281/zenodo.15007293)"
credit:
  observed_by: "ZTF; ATLAS; ESA Gaia (DPAC); Pan-STARRS"
  measured_by: "ZTF, ATLAS, Gaia and Pan-STARRS pipelines; Josh Ludan with AI agents (photometry on ATLAS images)"
  found_by: "Known systems: their discoverers, most of them in the public ZTF catalogue of eclipsing white dwarfs (van Roestel 2026, doi:10.5281/zenodo.15007293). Search, recovery test, ATLAS checks and WDJ083605.04+225818.10: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ZTF; ATLAS; Gaia DR4; Pan-STARRS"
  release: "ZTF DR23; ATLAS public image archive and forced photometry; Gaia DR4; Pan-STARRS DR2"
  usage_rules: "Public data"
known_check:
  date: "2026-12-26"
  sources: ["ZTF catalogue of eclipsing white dwarfs (Zenodo 15007293)", "VSX (copy of 18 October 2026)", "Gaia DR4 classes", "arXiv", "Skydex", "NASA ADS"]
  result: "All 307 listed stars were compared by Gaia number and position with the public ZTF catalogue of eclipsing white dwarfs (1,349 rows), VSX, tables of recent papers (arXiv:2609.08923, 2608.19493, 2412.15153, 2607.22836, 2505.15580) and every text file on Skydex as of 26 December 2026; 96 are known eclipsing systems and 42 known variables of other kinds. Related searches of the same telescope: arXiv:2105.14028 and 2505.15580, and on Skydex ztf-dr24-hats-30m-compact-stars-survey and white-dwarf-periodic-candidates-gaia-dr4-ztf-tess. Two stars that ztf-dr24-hats-30m-compact-stars-survey lists as candidate eclipsing systems, WDJ183418.10+223432.42 and WDJ080345.75+074422.09, count as detector artefacts here: on their best-covered nights (MJD 58646 and 58794) they are faint in 25 of 25 and 16 of 17 exposures while they lie on columns 331.2 to 333.2 of ZTF detector 16, quadrant 2, and in 6 of 110 and 6 of 184 exposures elsewhere (detector_column_nights.csv). NASA ADS (26 December 2026) finds no paper that names WDJ083605.04+225818.10 or WDJ135024.28+052252.36. Earlier searches with limits: 194 white dwarfs in WASP (arXiv:1008.1089), about 1,700 in Pan-STARRS (arXiv:1410.0052), 1,148 in K2 (arXiv:1711.09691) and 313 with metal lines in TESS (arXiv:2407.21743); eclipses were also looked for in 23,000 white dwarfs in GALEX (arXiv:1812.05614)."
reported_to: "not yet"
---

## Plain-language summary

We searched the light of 139,895 white dwarfs, the cores that dead stars leave behind, for short dips made by a companion passing in front. Nearly every clear case was known, one was not, and fewer than one star in 250 shows such dips.

## Introduction

Eclipses give the sizes and masses of white dwarfs and their companions. ZTF has found many: a public catalogue lists 1,349 (doi:10.5281/zenodo.15007293; earlier searches: arXiv:2105.14028, with artificial light curves too, and arXiv:2505.15580). We measure what such a search misses, and how many can remain. Earlier limits, for planets and brown dwarfs, rest on 194 to about 1,700 stars (arXiv:1008.1089, 1711.09691, 1410.0052).

## Methods

The sample is the Gaia EDR3 white dwarf candidates (arXiv:2106.07669; probability at least 0.75, G below 20, north of -30 degrees) with 30 or more usable points in ZTF data release 23. We fitted dips of 2 to 65 minutes every 1 to 24 hours, counting exposures in which the star was missing. The main list holds stars above a line meant for one ordinary star in 1,000. A second list ignores each signal's strongest night and stays out of the limit. We also planted 3,200 artificial eclipses in real light curves, and tested 135 candidates in ATLAS images, Gaia DR4 and Pan-STARRS.

## Results

**False alarms.** Of 9,388 ordinary stars kept apart, 17 cross the line: 0.18% (95%: 0.11 to 0.29%), not 0.10%.

**Recovery.** The search finds 51% of planted eclipses 0.3 to 3 mag deep: 65, 61, 53 and 41% from bright to faint stars. Of 20 known systems kept apart it finds 10. For 88 other catalogued systems it gives the listed period for 80.

| What the listed stars are | Main list | Second list only | Skydex entries |
|---|---|---|---|
| Known eclipsing systems | 83 | 13 | |
| New eclipsing system | 0 | 1 | wdj0836p2258-eclipsing-brown-dwarf-candidate |
| Known variables of other kinds | 23 | 19 | carbon-white-dwarfs-turning-in-colour (one star) |
| Periodic, no eclipse | 3 | 14 | wdj2120p1432-red-swing-79-minutes |
| Fade for weeks | 2 | 0 | wdj0316p7435-two-fades, wdj1608p3305-fades-2020-2021 |
| Detector artefacts | 6 | 0 | |
| Unresolved | 94 | 49 | |
| All | 211 | 96 | |

Of 126,946 other ordinary stars, 156 cross the line, which should let through about 127. Without 42 known eclipsing systems and 22 known variables, 92 are left: no excess.

**Confirmed.** ATLAS or Gaia confirm 51 of the 135: 42 of 50 known eclipsing systems, eight smooth variables and one new system, WDJ083605.04+225818.10, eclipsed every 66.64 minutes for 1.4 minutes, shorter than any planted eclipse. It and WDJ082809.64+393621.99 pass only the rule for dips of at most 3 minutes, which adds up all images in eclipse. Eighteen of the 51 lie below both lines, at the same period. None of 918 ordinary white dwarfs passes the same tests (248 under the short-dip rule). ATLAS's own photometry, at hand for 33 of its 41 eclipsing systems but not the new one, agrees for 32; the other dips on time, too weakly for our rule.

**Not confirmed.** 58 stars, 8 of them known systems; 26 more could not be tested. One, WDJ135024.28+052252.36, dips every 7.306 hours in red light only: probably a fault.

**Limit.** With all 146 listed stars counted, at most 0.34% of 114,587 stars (95% confidence) are eclipsing systems like the planted ones, or 0.39% with 63 known systems added.

## Discussion

The limit concerns eclipses visible from Earth, not companions in general. It assumes periods, lengths and depths spread evenly on a logarithmic scale; for eclipses under 4.5 minutes and deeper than 1.5 mag it weakens to 1.8%.

None of the 94 unresolved stars shows a clean, repeating eclipse: most have dips on single nights or periods near a day. Continuous 30-second green images through two dips would settle each.
