---
id: five-short-eclipse-cycles
name: 5 eclipsing binary candidates with 93 to 144 minute cycles
short_description: Gaia caught one star fading by 2.33 mag beside a bright neighbour. Ten TESS sectors recover its 131.42 minute cycle.
claim_type: candidate
claim: I measure five candidate eclipse periods in TESS. They predict the times of 17 deep Gaia fades to within 3.2 minutes. The five periods differ from the short timescale entries in Gaia DR4.
kind: Short-period eclipsing binary candidates
uat:
- Eclipsing binary stars
- Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-30'
coords:
  ra_deg: 290.51649253
  dec_deg: 42.25904335
identifiers:
- Gaia DR4 2101985070870393856
- TIC 1882363997
summary_rows:
- label: Gaia DR4 6003523466959792768
  value: 93.41918 min
  dim: Four Gaia fades on four separate dates
- label: Gaia DR4 5579580606800791808
  value: 105.96958 min
  dim: Seven deep visits to Gaia 19ajr
- label: Gaia DR4 5919001873523800704
  value: 108.52547 min
  dim: Four of eight TESS sectors agree
- label: Gaia DR4 2101985070870393856
  value: 131.42111 min
  dim: Two deep fades beside a steady neighbour
- label: Gaia DR4 4728005037157927808
  value: 143.58073 min
  dim: Six TESS sectors and two Gaia fades
viewer: figure
images:
  survey: auto
  fov_arcsec: 35
  figure_caption: TESS profiles at left and Gaia visits at right. The shaded intervals come from TESS alone. Orange points mark deep fades.
  figure: findings/assets/five-short-eclipse-cycles/profiles.webp
credit:
  observed_by: ESA Gaia / DPAC and NASA TESS
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia and TESS
  release: Gaia DR3 and DR4, MAST TESSCut
  usage_rules: Reduced photometry with credits in README.md
known_check:
  date: '2026-12-30'
  sources:
  - Gaia DR3 and DR4 variability tables, including short timescale and eclipsing binary periods
  - SIMBAD by Gaia ID and within 10 arcsec, VizieR VSX and TIC
  - OGLE eclipsing binaries and van Roestel catalogue matches
  - SkyDex findings, attachments and pull requests by Gaia ID
  result: All five have Gaia short timescale frequencies. VSX lists four sources and SkyDex lists two of them in a quasar redshift study. I compare the Gaia periods with recurrent dips in TESS and resolve the two deepest visits of the 131 minute source in Gaia.
reported_to: not yet
reproduce:
  command: python3 findings/code/five-short-eclipse-cycles/check.py
  data_inputs: Attached reduced photometry. Python 3, NumPy, Astropy and SciPy. Use Matplotlib and Pillow for the figure.
  files:
  - path: findings/code/five-short-eclipse-cycles/2101_s14.csv
    label: Gaia 2101, TESS sector 14
  - path: findings/code/five-short-eclipse-cycles/2101_s40.csv
    label: Gaia 2101, TESS sector 40
  - path: findings/code/five-short-eclipse-cycles/2101_s41.csv
    label: Gaia 2101, TESS sector 41
  - path: findings/code/five-short-eclipse-cycles/2101_s54.csv
    label: Gaia 2101, TESS sector 54
  - path: findings/code/five-short-eclipse-cycles/2101_s55.csv
    label: Gaia 2101, TESS sector 55
  - path: findings/code/five-short-eclipse-cycles/2101_s74.csv
    label: Gaia 2101, TESS sector 74
  - path: findings/code/five-short-eclipse-cycles/2101_s75.csv
    label: Gaia 2101, TESS sector 75
  - path: findings/code/five-short-eclipse-cycles/2101_s80.csv
    label: Gaia 2101, TESS sector 80
  - path: findings/code/five-short-eclipse-cycles/2101_s81.csv
    label: Gaia 2101, TESS sector 81
  - path: findings/code/five-short-eclipse-cycles/2101_s82.csv
    label: Gaia 2101, TESS sector 82
  - path: findings/code/five-short-eclipse-cycles/4728_s2.csv
    label: Gaia 4728, TESS sector 2
  - path: findings/code/five-short-eclipse-cycles/4728_s29.csv
    label: Gaia 4728, TESS sector 29
  - path: findings/code/five-short-eclipse-cycles/4728_s3.csv
    label: Gaia 4728, TESS sector 3
  - path: findings/code/five-short-eclipse-cycles/4728_s30.csv
    label: Gaia 4728, TESS sector 30
  - path: findings/code/five-short-eclipse-cycles/4728_s69.csv
    label: Gaia 4728, TESS sector 69
  - path: findings/code/five-short-eclipse-cycles/4728_s96.csv
    label: Gaia 4728, TESS sector 96
  - path: findings/code/five-short-eclipse-cycles/4728_s97.csv
    label: Gaia 4728, TESS sector 97
  - path: findings/code/five-short-eclipse-cycles/4728_s97b.csv
    label: Gaia 4728, TESS sector 97 (second part)
  - path: findings/code/five-short-eclipse-cycles/5579_s108.csv
    label: Gaia 5579, TESS sector 108
  - path: findings/code/five-short-eclipse-cycles/5579_s109.csv
    label: Gaia 5579, TESS sector 109
  - path: findings/code/five-short-eclipse-cycles/5579_s110.csv
    label: Gaia 5579, TESS sector 110
  - path: findings/code/five-short-eclipse-cycles/5579_s33.csv
    label: Gaia 5579, TESS sector 33
  - path: findings/code/five-short-eclipse-cycles/5579_s34.csv
    label: Gaia 5579, TESS sector 34
  - path: findings/code/five-short-eclipse-cycles/5579_s6.csv
    label: Gaia 5579, TESS sector 6
  - path: findings/code/five-short-eclipse-cycles/5579_s61.csv
    label: Gaia 5579, TESS sector 61
  - path: findings/code/five-short-eclipse-cycles/5579_s7.csv
    label: Gaia 5579, TESS sector 7
  - path: findings/code/five-short-eclipse-cycles/5579_s87.csv
    label: Gaia 5579, TESS sector 87
  - path: findings/code/five-short-eclipse-cycles/5579_s88.csv
    label: Gaia 5579, TESS sector 88
  - path: findings/code/five-short-eclipse-cycles/5919_s100.csv
    label: Gaia 5919, TESS sector 100
  - path: findings/code/five-short-eclipse-cycles/5919_s103.csv
    label: Gaia 5919, TESS sector 103
  - path: findings/code/five-short-eclipse-cycles/5919_s104.csv
    label: Gaia 5919, TESS sector 104
  - path: findings/code/five-short-eclipse-cycles/5919_s12.csv
    label: Gaia 5919, TESS sector 12
  - path: findings/code/five-short-eclipse-cycles/5919_s13.csv
    label: Gaia 5919, TESS sector 13
  - path: findings/code/five-short-eclipse-cycles/5919_s39.csv
    label: Gaia 5919, TESS sector 39
  - path: findings/code/five-short-eclipse-cycles/5919_s66.csv
    label: Gaia 5919, TESS sector 66
  - path: findings/code/five-short-eclipse-cycles/5919_s93.csv
    label: Gaia 5919, TESS sector 93
  - path: findings/code/five-short-eclipse-cycles/6003_s102.csv
    label: Gaia 6003, TESS sector 102
  - path: findings/code/five-short-eclipse-cycles/6003_s103.csv
    label: Gaia 6003, TESS sector 103
  - path: findings/code/five-short-eclipse-cycles/6003_s11.csv
    label: Gaia 6003, TESS sector 11
  - path: findings/code/five-short-eclipse-cycles/6003_s38.csv
    label: Gaia 6003, TESS sector 38
  - path: findings/code/five-short-eclipse-cycles/6003_s65.csv
    label: Gaia 6003, TESS sector 65
  - path: findings/code/five-short-eclipse-cycles/catalog.csv
    label: Gaia IDs, positions, eclipse windows and timing solutions
  - path: findings/code/five-short-eclipse-cycles/check.py
    label: Repeat each sector search and compare with Gaia
  - path: findings/code/five-short-eclipse-cycles/gaia.csv
    label: Gaia DR4 G photometry
  - path: findings/code/five-short-eclipse-cycles/neighbours.csv
    label: Gaia measurements of nearby stars during the fades
  - path: findings/code/five-short-eclipse-cycles/plot.py
    label: Rebuild the eclipse profiles
  - path: findings/code/five-short-eclipse-cycles/README.md
    label: Survey credits, selection and timing conventions
---

## Plain-language summary

A faint star near a much brighter one lost almost nine tenths of its light. Which star faded? Gaia measured both stars at nearly the same instant. The brighter one stayed steady. The dips repeat every 131 minutes in TESS. Four other stars show similar brief fades.

## Introduction

Gaia can catch a deep eclipse just a few times over several years. Those visits tell us which star faded, but many periods can fit two visits. TESS samples many cycles and blends the light of nearby stars. I used the two surveys to test whether a recurring dip in TESS predicts when a particular Gaia source fades.

## Methods

I selected Gaia DR4 sources with deep fades on two to six dates and checked 21 fields in TESS. These five showed repeated short cycles different from the Gaia short timescale entries. I searched each of 40 TESS light curves separately for dips lasting 5 to 54 minutes. I fitted a common period and eclipse centre to sectors whose strongest peaks agreed. I then compared the times of the deep Gaia visits with that prediction.

## Results

| Gaia DR4 source | TIC | TESS period (min) | Gaia short timescale (min) | Matching sectors | Deep G visits | Deepest fade (mag) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 6003523466959792768 | 1167976111 | 93.41918 | 25.73 | 4/5 | 4/67 | 1.60 |
| 5579580606800791808 | 96852226 | 105.96958 | 37.46 | 10/10 | 7/103 | 1.99 |
| 5919001873523800704 | 1512443630 | 108.52547 | 26.91 | 4/8 | 2/65 | 1.89 |
| 2101985070870393856 | 1882363997 | 131.42111 | 123.57 | 10/10 | 2/43 | 2.33 |
| 4728005037157927808 | 207109906 | 143.58073 | 122.75 | 6/7 | 2/95 | 2.17 |

**The 131 minute pair.** Gaia DR4 2101985070870393856 faded by 2.33 and 1.51 mag. Gaia DR4 2101985070870394368 lies 2.58 arcsec away and is about five magnitudes brighter. It stayed within 0.002 mag of its median on both visits, measured less than 0.02 seconds apart from the faint star. The faint star reached those depths 1.9 and 2.8 minutes before the predicted centre.

**Two previously listed variables.** Haden Wasserbaech's [false quasar redshift sample](https://skydex.org/gaia-false-quasar-redshift-stars) includes Gaia 19ajr ([VSX 241567](https://www.aavso.org/vsx/index.php?view=detail.top&oid=241567)) and ASASSN-V J024954.91-570551.8 ([VSX 626007](https://www.aavso.org/vsx/index.php?view=detail.top&oid=626007)). I measure their 105.97 and 143.58 minute cycles here. Six of seven deep visits to Gaia 19ajr fall inside the fitted window. The seventh lies about ten seconds beyond its edge. The comparison star 8.24 arcsec away stayed within 0.006 mag of its median. At 143.58 minutes, sector 96 gives a different peak and one Gaia visit near the predicted centre shows no fade.

**Two competing time scales.** Gaia classifies the 93 and 109 minute sources as eclipsing. VSX lists the former as [a cataclysmic variable](https://www.aavso.org/vsx/index.php?view=detail.top&oid=10846511) and the latter as [type S](https://www.aavso.org/vsx/index.php?view=detail.top&oid=6574314). All four deep visits to the first star land within three minutes of the predicted centre. Sector 65 has a different peak. For the second star, sectors 13, 66, 100 and 104 agree, while 12, 39, 93 and 103 do not. Its 108.53 minute period is the least secure of the five.

## Discussion

The times of the fades favour the longer cycles for eclipse predictions. The shorter Gaia signals may have other origins. In table order, 1, 0, 8, 1 and 5 additional Gaia visits fall inside the fitted windows without passing the deep fade threshold. Changes in the light from an accretion disc could alter eclipse depth in the cataclysmic variables. Fast colour measurements through successive eclipses could test this and reveal whether alternate events differ. The timing alone does not identify the stars in each binary.
