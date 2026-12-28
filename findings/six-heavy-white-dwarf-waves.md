---
id: six-heavy-white-dwarf-waves
name: 'Five heavy white dwarfs whose brightness repeats every 8 to 42 minutes'
short_description: Five heavy white dwarfs vary every 8 to 42 minutes; Gaia DR4 and ZTF show the same wave in each
claim: 'Periods for five catalogued white dwarfs with catalogue masses of about 0.93 to 1.33 Suns: 528.146 s (WDJ1651-0307), 2369.455 s (WDJ1142+2936), 1735.976 s (WDJ1728+4256), 494.389 s (WDJ2219-1654, whose full cycle is probably twice that) and 2491.703 s (WDJ0632-1734). In each star Gaia DR4 (2014 to 2020) and ZTF (2018 to 2025) show the same wave: with one period fitted to both, the maxima agree within 0.04 cycle (errors 0.03 to 0.05). Of 42,003 deliberately wrong pairs (Gaia data of one star, ZTF data of another), none passed the rule that four of the five stars pass; WDJ1728+4256 passes a second rule, also fixed beforehand. The cause of the waves is open. Brian Jordan published the period of WDJ1142+2936, from ZTF, on 26 December 2026, a day before this entry. A public table by Bustabad Alonso (2026) already holds three of these periods, and one-day copies of the other two, without marking any of the stars as variable. Gaia DR4 itself flags three of the stars as variable and a fourth as possibly variable, but lists none of these periods.'
claim_type: 'periods of five catalogued white dwarfs, seen in two surveys (as of 2026-12-27: Brian Jordan published one of them a day earlier; three periods, that one included, stand unflagged in an earlier public table; Gaia DR4 already flags three of the stars as variable and one as possibly variable, without these periods)'
kind: periodic heavy white dwarfs, cause open
uat:
- White dwarf stars
- Periodic variable stars
- Stellar rotation
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-27'
batch_count: 5
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/six-heavy-white-dwarf-waves/figure.webp
  figure_caption: 'Two cycles of each wave, brighter upwards. Blue: averages of Gaia G. Orange: averages of ZTF green and red. Grey: one wave fitted to both surveys. The vertical scale differs from star to star. The last panel, J1417+1805, is a likely sixth star that is not counted (see the text).'
coords:
  ra_deg: 252.899999
  dec_deg: -3.131646
  epoch_mjd: null
identifiers:
- WDJ165136.03-030753.02
- Gaia DR4 4377994477030125568
- WDJ114213.51+293615.61
- Gaia DR4 4020713331840756352
- WDJ172826.89+425641.55
- Gaia DR4 1348392754809122048
- WDJ221904.34-165403.56
- Gaia DR4 2595575249529597056
- WDJ063259.75-173432.92
- Gaia DR4 2940794107923100928
summary_rows:
- label: Shortest wave
  value: 494.389 s (8.2 min), J2219-1654
  dim: its full cycle is probably two waves, 988.78 s
- label: Longest wave
  value: 2491.703 s (41.5 min), J0632-1734
- label: Size, middle to top
  value: 0.007 to 0.034 mag, by star and filter
- label: Wrong Gaia and ZTF pairs that pass the joint rule
  value: 0 of 42,003
- label: Pan-STARRS, not used in the search
  value: 0.91 ± 0.19 of the predicted wave
  dim: the five stars together, 2010 to 2015
- label: Likely sixth star, not counted
  value: 2700.660 s (45.0 min), J1417+1805
  dim: too close to a whole number of cycles a day
reproduce:
  command: cd findings/code/six-heavy-white-dwarf-waves/ && uv run --with numpy python check_waves.py
  files:
  - path: findings/code/six-heavy-white-dwarf-waves/README.md
    label: What each file is, the sample, the rules fixed beforehand, the controls
  - path: findings/code/six-heavy-white-dwarf-waves/check_waves.py
    label: The measured numbers of the five stars and J1417+1805 (under a minute); with a star's name, a blind period search
  - path: findings/code/six-heavy-white-dwarf-waves/make_figure.py
    label: Draws the figure
  - path: findings/code/six-heavy-white-dwarf-waves/stars.csv
    label: The stars, with positions, periods, times of maximum, controls and earlier table values
  - path: findings/code/six-heavy-white-dwarf-waves/epochs.csv
    label: Gaia and ZTF green and red measurements
  - path: findings/code/six-heavy-white-dwarf-waves/unused.csv
    label: ZTF i band and Pan-STARRS measurements, not used in the search
  - path: findings/code/six-heavy-white-dwarf-waves/neighbours.csv
    label: Gaia measurements of two neighbouring stars
  - path: findings/code/six-heavy-white-dwarf-waves/ztf_best_frequencies.csv
    label: The 304 strong best frequencies in ZTF, many of them false, without star names
  - path: findings/code/six-heavy-white-dwarf-waves/wrong_pairs.csv
    label: The control with 42,003 wrong pairs, the 144 that passed the first threshold
  repo: null
  data_inputs: Public survey data, listed under data. The measurements used are attached; images are not.
credit:
  observed_by: ESA Gaia (DPAC); ZTF; Pan-STARRS
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. All are in the white dwarf catalogue of Gentile Fusillo et al. (2021), the source of the temperatures and masses. Brian Jordan (26 December 2026, doi:10.5281/zenodo.25669278) published the period of J1142+2936 first. Gaia DR4 itself already flags J1651-0307, J1142+2936 and J2219-1654 as variable and J1728+4256 as possibly variable, without these periods. Luis Bustabad Alonso (2026, doi:10.5281/zenodo.25558495; version 1.1 of 26 December, doi:10.5281/zenodo.25679795, holds the same values) tabulated the periods of J1651-0307, J1142+2936 and J2219-1654, one-day copies for J1728+4256 and J0632-1734 and twice the period of J1417+1805 before us, in a ZTF search of 48,487 white dwarfs that sorted the stars as quiet or false detections. Magnetic field of J1417+1805: Moss et al. (2025, arXiv:2507.06102). Spectral types: Kilic et al. (2026, arXiv:2602.07246, DAH?) and Swan et al. (2026, arXiv:2609.04314, DC) for J1728+4256; Montreal White Dwarf Database for J1651-0307 and J0632-1734.'
data:
  survey: Gaia DR4; ZTF; Pan-STARRS
  release: Gaia DR4 epoch photometry; ZTF public light curves (through the SNAD viewer); Pan-STARRS1 DR2 detections
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD mirror (Malanchev et al. 2023). Pan-STARRS1: Chambers et al. 2016, Magnier et al. 2016, Flewelling et al. 2016; through MAST at STScI. Montreal White Dwarf Database: Dufour et al. 2017.'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex entries, data files and pull requests, by Gaia number and name (2026-12-27)
  - ADS full text by star name and Gaia number; the 80 newest arXiv papers on white dwarf periods (2026-12-27)
  - Zenodo, 110 tables from other searches of white dwarfs and the reports of Brian Jordan's two searches, by Gaia number (2026-12-27); GitHub code search by Gaia number (2026-12-27)
  - AAVSO VSX, by position (2026-12-27); VizieR, 27 catalogues, most of them of variable stars, by position (2026-12-27); Gaia DR4 variability flag and tables (2026-12-27)
  - SCI archive (github.com/ag8/sci-archive), by name and Gaia number (2026-12-27)
  - Automatic ZTF catalogue SCoPe (Healy et al. 2024, data at doi:10.5281/zenodo.20057104), by position; periods above 30 minutes only
  result: 'Brian Jordan (doi:10.5281/zenodo.25669278, 26 December 2026) published J1142+2936 with the same period, 39.49089 minutes, from ZTF; the report names none of the other stars here. For those we found no earlier claim of a period, apart from the table of Bustabad Alonso below. Gaia DR4 flags J1651-0307, J1142+2936 and J2219-1654 as variable (the last with the class white dwarf, probability 0.999), J1728+4256 as possibly variable, J1417+1805 and J0632-1734 as not variable; for the first three it lists automatic frequencies between 1.1 and 13.4 a day, not these waves. Our own entry magnetic-white-dwarf-lines-between-exposures (2026-12-27) lists J1417+1805 among the stars whose lines change between SDSS exposures. Bustabad Alonso (2026) tabulates the periods of J1651-0307, J1142+2936 and J2219-1654, twice the period of J1417+1805, and one-day copies for J1728+4256 and J0632-1734, sorted as quiet or false detections. SCoPe gives J1142+2936, J1417+1805 and J0632-1734 other periods. Not checked: ZVAR (Graham et al. 2026, arXiv:2611.16166), a large ZTF catalogue of periods from 5 minutes up that needs a login and may list some of these stars; SIMBAD, which was offline. A text search can miss stars that stand only in tables.'
reported_to: not yet
---

## Plain-language summary
Five burnt-out stars, each heavier than a typical white dwarf, brighten and fade by 1 to 7 per cent every 8 to 42 minutes. Two independent surveys show the same wave in each star, with greatest light at the same moment. A likely sixth star is described but not counted.

## What was known
Brian Jordan published J1142+2936 with the same period, from ZTF, a day earlier ([Zenodo, 26 December 2026](https://doi.org/10.5281/zenodo.25669278)). A ZTF search by Luis Bustabad Alonso (2026) tabulated the periods of J1651-0307, J1142+2936 and J2219-1654, and one-day copies for the other two, but sorted the stars as quiet or false detections. Gaia DR4 flags the same three as variable and J1728+4256 as possibly variable, without these periods. We add Gaia DR4's light curves, which are independent of ZTF and show the same wave in all five, and the right period for J1728+4256 and J0632-1734.

## Results
Found among 14,001 white dwarfs by two rules written before the data were opened (README). Joint rule: one wave must fit Gaia and ZTF together far better than any other period, and far better than with another star's data swapped in. Second rule: ZTF alone must give the period, and Gaia must confirm it and its moment. Both exclude waves that fit almost a whole number of times into a day.

| Star | G | Temperature (K), mass (Suns) | Wave (s) | Size in Gaia G; ZTF g; ZTF r (0.001 mag, middle to top) | Other stars, of 15,021, whose Gaia data match the ZTF wave as well | Spectral type |
| --- | --- | --- | --- | --- | --- | --- |
| J1651-0307 | 17.7 | 9,800, 0.93 | 528.14558±0.00004 | 9±2; 16±2; 9±2 | 0 | DA (hydrogen) |
| J1142+2936 | 19.3 | 9,200, 1.01 | 2369.4547±0.0012 | 29±6; 19±4; 34±4 | 0 | none found |
| J1728+4256 | 18.8 | 20,700, 1.22 | 1735.9756±0.0007 | 8±2; 9±1; 7±2 | 2 | DAH? (magnetic, make-up uncertain) or DC (no lines) |
| J2219-1654 | 18.8 | 29,900, 1.33 | 494.38876±0.00005 | 25±4; 26±5; 24±6 | 0 | none found |
| J0632-1734 | 18.4 | 14,800, 1.08 | 2491.7030±0.0013 | 10±2; 20±5; 19±3 | 0 | DB: (helium, uncertain) |

Pan-STARRS (2010 to 2015), not used in the search, shows 0.91±0.19 of the predicted size for the five stars together.

**Ruled out**

| Explanation | Why |
| --- | --- |
| Chance | 0 of 42,003 wrong Gaia and ZTF pairs pass the joint rule, which four of the five stars pass; one pair could not be judged |
| One-day copy of another period | fits worse by 35 or more in chi-square |
| A Gaia neighbour | none within 6 arcsec, except one 5.1 arcsec from J2219-1654, three times fainter, that lacks the wave |

## A likely sixth, not counted: J1417+1805
This magnetic star (Gaia DR4 1233598174590839296, 0.93 Suns) shows a wave of 2700.660 s, or 31.992 cycles a day. Our rules had excluded frequencies within 0.012 of a whole number, because ZTF makes false periods there: 65 of our 304 stars with a strong best period in ZTF lie that close, where about 6 are expected.

- For: Gaia, which does not follow day and night, shows the wave with the same moment of maximum; the Gaia data of only 1 of 15,021 other stars do as well. No slow change in ZTF comes near it (chi-square gain at most 14 against 71).
- Against: ZTF i band, not used in the search, does not show it (−0.4±0.4 of the predicted size). Gaia shows it only about half as large as ZTF, and alone prefers another period.

Its field is about 37 million gauss (Moss et al. 2025, who list no period for it), and its lines changed within 40 minutes in SDSS spectra of 2008 ([our entry on 212 magnetic stars](https://skydex.org/magnetic-white-dwarf-lines-between-exposures)).

## Limits
- The cause is open: spin, pulsation or a close pair.
- J1728+4256 is the weakest case: it passes only our second rule. In it and in J0632-1734, Gaia alone prefers another period; ZTF alone gives the listed one in all five (2 to 72 minutes searched).
- In J2219-1654 alternate waves differ (none of 300 random periods does as well), so its full cycle is probably 988.78 s. With the period from ZTF alone, its Gaia maximum is 0.14±0.07 cycle off; in the other four it is within 0.06.
- J1142+2936 varies more in redder light, as Jordan noted: 1.9±0.4 times the predicted size in ZTF i band, not used in the search. We have not tested for a cool companion.
- J0632-1734 varies about half as much in Gaia as in ZTF.
- ZTF's data of J1728+4256 and J1142+2936 also carry the 29.5-day rhythm of the Moon; the waves stay when it is removed.
- Temperatures and masses assume hydrogen atmospheres.
- Not searched: the ZVAR catalogue of ZTF periods, which needs a login and may list some of these stars.
