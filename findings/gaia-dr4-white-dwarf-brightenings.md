---
id: gaia-dr4-white-dwarf-brightenings
name: 'White dwarfs near 11,000 K are caught brighter than usual far more often than hotter ones'
short_description: Gaia catches white dwarfs near 11,000 K brighter than usual far more often than hotter ones
claim: 'In Gaia DR4, white dwarf candidates at 10,000 to 11,600 K (brighter than G 18.5) are brighter than usual in every pass of a visit, with matching colour, far more often than hotter ones: 26 of 4,482 stars against 4 of 14,952 for 0.05 mag or more, and 9 against 0 for 0.15 mag or more. Rare outbursts of the cooler pulsating white dwarfs were known from Kepler (Bell et al. 2015, 2016; Hermes et al. 2015); new is the count by temperature in Gaia and ZTF. A quarter to a third of these events may be chance pairs of ordinary pulses. ZTF supports the excess more weakly; ATLAS took images within four hours of three ZTF events, two of them in stars just above this temperature range, and shows all three stars brighter. Single stars on the list are candidates. The brightening of WDJ1918+5839 in October 2019 was reported by Guidry et al. (2021); we add that a single exponential does not fit its fade.'
claim_type: 'measurement: how often white dwarfs are caught brighter than usual, by temperature, from public light curves'
kind: brightenings of white dwarfs, counted by temperature
uat:
- White dwarf stars
- ZZ Ceti stars
- Variable stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-23'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/gaia-dr4-white-dwarf-brightenings/figure.webp
  figure_caption: 'Top: share of stars with a brighter (blue circles) or fainter (open squares) visit or night, by temperature. Left: Gaia, first count, bad dates left out. Right: ZTF, from a second count with its own rules; outside 10,000 to 12,000 K stars fade there as often as they brighten (95 and 98 of 4,649), so that floor is false alarms. The band marks 10,000 to 11,600 K; points are moved slightly sideways to keep them apart. Bottom left: every Gaia measurement of WDJ0240+6636. Bottom right: WDJ1918+5839 in ZTF. Day zero is the start fitted with the power law, 0.24 days before the first bright point, so the positions depend on that fit. The lines are fits to the second to twentieth night, drawn for green light; nights after day 9.5 and one red point at zero (day 9) are not drawn.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- WD J024029.66+663637.06
- Gaia DR4 516606710842437248
- WD J191852.42+583914.09
- Gaia DR4 2143272965142309888
summary_rows:
- label: Gaia, brighter by 0.05 mag (5%) or more
  value: 26 of 4,482 stars against 4 of 14,952
  dim: 10,000 to 11,600 K against 12,500 to 30,000 K
- label: Gaia, brighter by 0.15 mag or more
  value: 9 against 0
  dim: same stars
- label: Gaia, second count with other rules
  value: 48 of 3,244 stars against 8 of 21,719
  dim: 10,000 to 11,500 K against all below 10,000 and above 12,000 K
- label: ZTF, brighter by 0.15 mag or more
  value: 25 of 1,099 stars against 19 of 2,298
  dim: 10,000 to 11,600 K against 13,000 to 17,100 K
- label: ATLAS, within four hours of three ZTF events
  value: 24, 24 and 16% brighter
  dim: averages of 4 to 8 images, measurement errors 2 to 3%
reproduce:
  command: 'cd findings/code/gaia-dr4-white-dwarf-brightenings/ && python3 check_counts.py && uv run --with numpy,scipy python fit_fade.py'
  files:
  - path: findings/code/gaia-dr4-white-dwarf-brightenings/README.md
    label: What each file is, the exact rules, and the tests behind the page
  - path: findings/code/gaia-dr4-white-dwarf-brightenings/check_counts.py
    label: Recounts the numbers from the tables
  - path: findings/code/gaia-dr4-white-dwarf-brightenings/fit_fade.py
    label: Fits the fade of WDJ1918+5839 and estimates its energy
  - path: findings/code/gaia-dr4-white-dwarf-brightenings/candidates.csv
    label: The 26 Gaia stars and 37 ZTF stars, with date, size and what is known about each
  - path: findings/code/gaia-dr4-white-dwarf-brightenings/gaia_visits.csv
    label: Every brighter or fainter Gaia visit found, with the result of each rule
  - path: findings/code/gaia-dr4-white-dwarf-brightenings/scan_angle.csv
    label: Scan-angle check of the 26 stars
  - path: findings/code/gaia-dr4-white-dwarf-brightenings/bad_dates.csv
    label: Dates on which many Gaia stars were off together
  - path: findings/code/gaia-dr4-white-dwarf-brightenings/gaia_stars.csv
    label: Stars and visits searched, by temperature
  - path: findings/code/gaia-dr4-white-dwarf-brightenings/ztf_stars.csv
    label: ZTF stars searched
  - path: findings/code/gaia-dr4-white-dwarf-brightenings/ztf_nights.csv
    label: Brighter and fainter ZTF nights
  - path: findings/code/gaia-dr4-white-dwarf-brightenings/atlas_windows.csv
    label: ATLAS exposures around nine of the events
  - path: findings/code/gaia-dr4-white-dwarf-brightenings/second_count.csv
    label: Result of the second count
  - path: findings/code/gaia-dr4-white-dwarf-brightenings/wdj0240_gaia.csv
    label: Gaia light curve of WDJ0240+6636
  - path: findings/code/gaia-dr4-white-dwarf-brightenings/wdj1918_ztf.csv
    label: ZTF light curve of WDJ1918+5839, 200 days to both sides of the event
  - path: findings/code/gaia-dr4-white-dwarf-brightenings/make_figure.py
    label: Draws the figure from these tables
  repo: null
  data_inputs: Public light curves, listed under data. Only those of the two stars in the figure are attached.
credit:
  observed_by: ESA Gaia (DPAC); ZTF; ATLAS
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. Outbursts of cool pulsating white dwarfs were found with Kepler by Bell et al. (2015) and Hermes et al. (2015); Bell et al. (2016) found them only in the coolest pulsators. The ZTF events of WDJ1918+5839 and WDJ1448+5724 were reported by Guidry et al. (2021), who also named WDJ0601+5417 as a possible case and confirmed WDJ0240+6636, the Gaia star in the figure, as a pulsator. WDJ0938+2758 was found to pulsate by Vincent et al. (2020). The event of LP 119-10 (WDJ0502+5401) was reported by Krone (2026, Zenodo 23290445).'
data:
  survey: Gaia DR4; ZTF; ATLAS
  release: Gaia DR4 epoch photometry; ZTF public light curves, read through the SNAD mirror; ATLAS forced photometry on difference images; temperatures from Gentile Fusillo et al. 2021
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD mirror (Malanchev et al. 2023). ATLAS: Tonry et al. 2018, Smith et al. 2020, Heinze et al. 2018, Shingles et al. 2021. Catalogues: AAVSO VSX (Watson et al. 2006); VizieR, CDS, Strasbourg.'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex entries, code files and pull requests, by topic and by the Gaia numbers of the stars
  - ADS full text by topic and by the names of the stars at 10,000 to 12,500 K; arXiv, Zenodo and GitHub by topic
  - Guidry et al. 2021 and Vincent et al. 2020 (VizieR tables) and AAVSO VSX, by the positions or Gaia numbers of the stars
  result: 'We found no earlier count of such brightenings by temperature in Gaia or ZTF. The closest work is Bognár & Sódor (2026, arXiv 2610.38798), who searched TESS light curves of known pulsators; none of their three candidates (EC 11266-2217, G 117-B15A, GD 842) is among our events. A conference abstract by Clark & Kawaler (2026, AAS 247) announces four new outbursting stars without naming them, so an overlap is possible. At least four of the 26 Gaia stars and eight of the 25 ZTF stars in the window are known pulsators, and four ZTF stars had brightenings reported before (see credit); candidates.csv gives this star by star. SIMBAD was offline on 2026-12-24 and 2026-12-26, so it was not checked. ADS full text can miss tables, so a published listing of a single star may have escaped us.'
reported_to: not yet
---

## Plain-language summary
White dwarfs are the small, dense cores that stars like the Sun leave behind. Some pulsate, and a few of the cooler pulsating ones are known to brighten for hours now and then. We counted how often Gaia caught white dwarfs brighter than usual: such visits pile up near 11,000 K, where the known cases are.

## Introduction
Hydrogen white dwarfs pulsate between roughly 10,500 and 12,500 K. Kepler found outbursts in some of the cooler ones (Bell et al. 2015; Hermes et al. 2015). Bell et al. (2016) looked through more than 300 white dwarfs and found outbursts only in pulsators near the cool edge of this range. We found no earlier count of such events by temperature in Gaia or ZTF.

## Methods
Gaia passes each star many times; passes less than half a day apart make one visit. A visit counts when all its passes, two or more, are brighter than the star's median by over three times its own scatter, and by 0.05 mag (5%) on average. The window, 10,000 to 11,600 K, was written down before counting, but its largest event (WDJ0643-3834) had prompted the test. A colour rule against red neighbours came later.

## Results

| Gaia, G < 18.5 | 6,000-10,000 K | 10,000-11,600 K | 11,600-12,500 K | 12,500-30,000 K |
|---|---|---|---|---|
| Stars | 8,428 | 4,482 | 2,337 | 14,952 |
| Brighter by 0.05 mag or more | 3 | 26 | 2 | 4 |
| Brighter by 0.15 mag or more | 0 | 9 | 1 | 0 |
| Fainter by 0.05 mag or more | 2 | 5 | 1 | 10 |
| Brighter / fainter without bad dates | 2 / 1 | 25 / 3 | 2 / 0 | 3 / 4 |

On bad dates many Gaia stars were off together. Without WDJ0643-3834 the window has 25 stars brighter by 0.05 mag or more, 8 by 0.15 mag or more. The hot range first written down, 13,000-20,000 K, has 3 of 11,311. A separate analysis with its own rules finds 48 of 3,244 at 10,000-11,500 K and 8 of 21,719 outside 10,000-12,000 K.

ZTF is weaker: 25 of 1,099 stars in the window have a night brighter by 0.15 mag or more, against 19 of 2,298 at 13,000-17,100 K (p = 0.0007). Our written target, a fivefold excess of candidates, was missed (3.5).

For three of the eight ZTF events we looked up, ATLAS has usable images within four hours. All three stars were brighter: on average by 24 ± 3% (WDJ2105-1912), 24 ± 2% (WDJ0938+2758) and 16 ± 3% (WDJ0201-1054). No other ATLAS visit in those weeks averages above 10%. In the first two, images minutes apart range from normal to about 45% brighter, which suggests strong flicker. Both lie just above the window, at 11,614 and 11,938 K; WDJ0938+2758 is a known pulsator (Vincent et al. 2020). Gaia had also caught WDJ0201-1054 bright, in August 2015.

WDJ1918+5839 (Guidry et al. 2021) rose within a day. A single exponential does not fit its fade (chi-square 156 for 34 degrees of freedom); time to the power -1.3 ± 0.2 (54 for 33) or two exponentials do better.

## Discussion

| Other explanation | Test |
|---|---|
| Chance pairs of pulses | May explain a quarter to a third of the Gaia events (22 to 28% in five tests, 35% in a sixth, looser one) and up to about half in ZTF. Not covered: pulses that grow stronger for only some hours (beating) |
| Measurement errors | No significant peak of fainter visits (p = 0.25); a stricter count has 13 brighter, 8 fainter (4 on bad dates) |
| Red neighbours | Stars with no Gaia source within 15 arcsec: 12 of 1,945 against 3 of 6,471 |
| Blends at one scan angle | 25 of 26 stars normal at similar angles, WDJ0506-1405 undecided |

Limits:
- The size of the excess depends on the rules: 22-fold here, but 5.5-fold with a stricter one (13 of 4,466 stars against 2 of 3,807 at 13,000 to 20,000 K; chance 0.009).
- Most Gaia events are two passes 1.8 hours apart; their lengths are unknown.
- None of the first six known outbursting pulsators (Bell et al. 2017) passes our Gaia rules, though our written test asked for it: the count misses events.
- Single stars in the list are candidates. Temperatures come from Gaia colours and assume hydrogen atmospheres; they are not from spectra.
- For WDJ1918+5839 a flare of an unseen cool companion is not excluded (Guidry et al. 2021).

## Corrections
- 2026-12-27: The claim now names the earlier work on such outbursts, and the limits give the smaller excess of a stricter count, which was only in the README. The measurements are unchanged.
