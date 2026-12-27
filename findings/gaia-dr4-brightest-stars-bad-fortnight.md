---
id: gaia-dr4-brightest-stars-bad-fortnight
name: 'A bad fortnight in Gaia DR4: displaced visits in the positions of Betelgeuse, Rigel and seven other bright stars'
short_description: Gaia saw its brightest stars up to 0.9 arcsec out of place in early 2018; Betelgeuse's position is 1 arcsec off
claim: 'In Gaia DR4''s table of the very brightest stars, 25 of 39 visits between 27 January and 9 February 2018 are displaced by 0.12 to 0.94 arcsec, all the same way along the scan; at other times it is 3 of the 519 we could test. ESA''s solution used 14 of them, for Betelgeuse, Rigel, Aldebaran, Antares, Capella, Bellatrix, Elnath, Alnilam and Lambda Velorum, whose published positions are 0.25 to 1.0 arcsec off; eight of them also have too few visits to measure their motion. We list the visits to leave out.'
claim_type: archival audit
kind: data-release fault with a list of affected visits
uat:
- Astrometry
- Space astrometry
- Catalogs
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  figure: findings/assets/gaia-dr4-brightest-stars-bad-fortnight/figure.webp
  figure_caption: 'Top: offsets of the 558 visits that could be tested, from the same star''s visits outside the fortnight. Bottom: published and new positions against the USNO catalogue.'
coords: null
identifiers:
- Gaia DR4 bright_source_astrometry
- Gaia DR4 bright_source_epoch_astrometry
summary_rows:
- label: Displaced visits, 27 January to 9 February 2018
  value: 25 of 39, by 0.12 to 0.94 arcsec
  dim: the other 14 within 0.011 arcsec
- label: Displaced visits at other times
  value: 3 of 519
  dim: one of Dubhe, two of Gacrux
- label: Betelgeuse, published position
  value: 1.0 arcsec off
  dim: ESA quotes errors of 0.73 and 0.48 arcsec
- label: Lambda Velorum, published position
  value: 0.34 arcsec off
  dim: ESA quotes errors of 0.016 and 0.015 arcsec
reproduce:
  command: 'cd findings/code/gaia-dr4-brightest-stars-bad-fortnight/ && uv run --with numpy python measure.py'
  files:
  - path: findings/code/gaia-dr4-brightest-stars-bad-fortnight/README.md
    label: What each file is
  - path: findings/code/gaia-dr4-brightest-stars-bad-fortnight/displacements.csv
    label: Every visit that could be tested, with its offset; leave_out = 1 marks the 26 visits to drop
  - path: findings/code/gaia-dr4-brightest-stars-bad-fortnight/positions.csv
    label: New positions of the nine stars, with errors
  - path: findings/code/gaia-dr4-brightest-stars-bad-fortnight/measure.py
    label: Every number on this page
  - path: findings/code/gaia-dr4-brightest-stars-bad-fortnight/results.json
    label: Results with checks
  - path: findings/code/gaia-dr4-brightest-stars-bad-fortnight/visits.csv
    label: Input, one row per visit
  - path: findings/code/gaia-dr4-brightest-stars-bad-fortnight/stars.csv
    label: Input, published, Hipparcos and USNO values per star
  - path: findings/code/gaia-dr4-brightest-stars-bad-fortnight/extract.py
    label: How the input tables were made from the public files
  - path: findings/code/gaia-dr4-brightest-stars-bad-fortnight/make_figure.py
    label: How the figure was made
  repo: null
  data_inputs: 'Gaia DR4 files BrightSourceAstrometry_001 and BrightSourceEpochAstrometry_001 (cdn.gea.esac.esa.int/Gaia/gdr4/); VizieR I/311 and J/AJ/164/36.'
credit:
  observed_by: ESA Gaia (DPAC)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The observations and tables are by Delgado et al. 2026 (A&A, in press). For five of the nine stars the USNO Bright Star Catalog (Zacharias et al. 2022) already gave positions at least as good as ours.'
data:
  survey: Gaia DR4
  release: Gaia DR4 bright_source_astrometry and bright_source_epoch_astrometry; Hipparcos (2007 reduction); USNO Bright Star Catalog version 1
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). Hipparcos: ESA 1997, van Leeuwen 2007. USNO Bright Star Catalog: Zacharias et al. 2022. Both catalogues via VizieR, CDS. ALMA position of Betelgeuse: Harper et al. 2017.'
known_check:
  date: '2026-12-27'
  sources:
  - ESA's Gaia DR4 documentation on these stars (chapter 10 and its validation pages), ESA's DR4 known issues page, and the DR4 papers arXiv 2612.02792, 2612.03167, 2612.03619 and 2612.06191
  - Skydex (entries, code and pull requests), GitHub code search for the table names and the files it found, ADS full text, arXiv, web search, and a local index of Zenodo records up to 2026-12-26
  result: 'No mention found of the bad fortnight or of these visits. ESA''s documentation says that commanding problems left some stars only partly inside the window, and that anomalous detections were found by eye, without dates or a list. Not read: the ESA paper on this table (Delgado et al. 2026, doi 10.1051/0004-6361/202662818), which our tools could not open and which may describe the problem. A public reading note on it (GitHub, dr-guangtou/gaia_fun) mentions no fault in early 2018. It says the paper compares these positions with Hipparcos and the USNO catalogue, and puts differences larger than the errors down probably to multiplicity and non-linear motion.'
reported_to: not yet
---

## Plain-language summary
Gaia was not built for the very brightest stars, so ESA observed them in a special mode. For about two weeks in early 2018 most of those observations put the star in the wrong place, and some went into the published positions of Betelgeuse, Rigel and seven others.

## Introduction
Delgado et al. (2026) publish positions for these stars and the measurements from each visit (one crossing of Gaia's camera). Anyone refitting them, for example to look for companions, needs to know which to leave out.

## Methods
We compared each visit with the position from the same star's visits outside the fortnight, using motion and parallax from Hipparcos (van Leeuwen 2007). We call a visit displaced if it is more than 0.1 arcsec off. Sirius, Alpha Crucis and Alnitak are not counted: too few good visits, or some caught a companion instead. Nine more visits outside the fortnight could not be tested, because the star's others all scan in nearly one direction; our new positions use them.

## Results
From 27 January to 8 February 2018, 25 visits to 17 stars are displaced. They can be recognised without any catalogue: up to nine CCDs measure the star in one visit, and their results scatter by more than 12 milliarcseconds in all 25, but in only 9 of the 519 tested visits at other times. ESA's solution left out 11 and used 14. The attached list marks these and one more Bellatrix visit whose CCDs disagree.

| Star | Displaced visits / all visits ESA used | Published position off by (arcsec) |
|---|---|---|
| Betelgeuse | 3 / 6 | 1.00 |
| Rigel | 1 / 5 | 0.60 |
| Aldebaran | 2 / 5 | 0.56 |
| Capella | 1 / 6 | 0.54 |
| Alnilam | 1 / 6 | 0.51 |
| Elnath | 1 / 6 | 0.46 |
| Bellatrix | 2 / 6 | 0.43 |
| Lambda Velorum | 2 / 16 | 0.34 |
| Antares | 1 / 5 | 0.25 |

"Off by" is the distance from our new position without the displaced visits. For Lambda Velorum, leaving them out is enough: the motion in right ascension and declination changes from the published (-185 ± 10, +74 ± 8) to (-26 ± 3, +15 ± 2) milliarcseconds a year; Hipparcos has (-24.0, +13.5). The other eight keep only 3 to 5 visits, too few to measure motion and parallax, so our new positions also use the Hipparcos motion and parallax. With those but the displaced visits kept, they would still be 0.09 to 0.56 arcsec off.

The USNO Bright Star Catalog (Zacharias et al. 2022) agrees with the new positions to 0.01 arcsec for Betelgeuse, Aldebaran, Capella, Elnath and Bellatrix; its values there are at least as good as ours. For the other four it used a second telescope and agrees to 0.02 to 0.04, as it does for unaffected bright stars. Betelgeuse has three displaced and three good visits, so other data must decide: its ALMA radio position (Harper et al. 2017), carried forward with its measured motion, lies 0.02 arcsec from our new position and 0.98 from the published one.

## Discussion
For eight of the nine, ESA quotes errors of 0.38 to 0.95 arcsec, so the table is honest about them. Lambda Velorum's quoted error is 0.016 arcsec, though its RUWE of 18.8 warns of a poor fit.

| Could it be | Answer |
|---|---|
| The stars themselves | No: 17 stars, 13 days, always the same way along a scan whose direction differs by up to 141 degrees from star to star, good visits in between |
| The only cause of large errors here | No: Sargas (1.7 arcsec), Castor, Shaula and Spica (0.15 to 0.3) are off too, without displaced visits in ESA's solution |

We did not establish the cause. ESA's documentation says that commanding problems or sheer brightness left some stars only partly inside the window, but gives no dates; the ESA paper (Delgado et al. 2026), which we could not open, may describe the bad fortnight. According to a public reading note, that paper already compares these positions with Hipparcos and the USNO catalogue, and names Lambda Velorum as the one star with a large parallax error (7.7 milliarcseconds). The new positions of Betelgeuse and Bellatrix are good to only about 0.01 arcsec.
