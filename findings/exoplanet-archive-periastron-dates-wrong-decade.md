---
id: exoplanet-archive-periastron-dates-wrong-decade
name: 57 orbit dates in NASA's Exoplanet Archive are off by 5,000 to 50,000 days, mostly from misprinted labels
short_description: "57 orbit dates in NASA's planet table are 14 to 137 years off, mostly because three papers printed a wrong label"
claim: "The NASA Exoplanet Archive lists 57 periastron dates that are wrong by a round 5,000 to 50,000 days, and two more that are likely wrong in the same way. The 53 dates from Ment et al. 2018 carry an offset of +10,000 days from a misprinted table label: of 30,001 common shifts tried, the published velocities of the 41 stars fit best at -10,000. The one-row-per-planet table shows 32 of the confirmed wrong dates."
claim_type: catalog audit
kind: catalog audit
uat:
- Exoplanets
- Exoplanet catalogs
- Radial velocity
- Astronomy databases
moving: false
discoverer: "@Kierkegaardist"
github:
- Kierkegaardist
discovered_date: '2027-01-02'
viewer: data-plot
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- HAT-P-2 b
- HD 33283 b
- HD 148164 b
- HD 55696 b
- HD 211810 b
- HD 17156 b
- GJ 649 b
- HIP 8541 b
summary_rows:
- label: Wrong periastron dates
  value: "57 confirmed, 2 likely"
  dim: "of 1,836 in the archive"
- label: Largest batch
  value: "52 confirmed, 1 likely"
  dim: "all 53 dates of Ment et al. 2018, 10,000 days late"
- label: Best shift for the velocities
  value: "-10,000 days"
  dim: "30,001 shifts tried, 41 stars"
- label: Shown in the one-row-per-planet table
  value: "32 planets"
  dim: "plus 2 likely"
- label: Wrong for other reasons
  value: "12 more dates"
  dim: "found in a later check, not in the 57"
reproduce:
  command: python3 findings/code/exoplanet-archive-periastron-dates-wrong-decade/reproduce.py
  files:
  - path: findings/code/exoplanet-archive-periastron-dates-wrong-decade/chart.csv
    label: The numbers in the chart
  - path: findings/code/exoplanet-archive-periastron-dates-wrong-decade/dates.csv
    label: The 59 dates, listed and corrected, with the reason and doubts for each
  - path: findings/code/exoplanet-archive-periastron-dates-wrong-decade/reproduce.py
    label: Tests the shifts against the published velocities (numpy, about 3 minutes)
  - path: findings/code/exoplanet-archive-periastron-dates-wrong-decade/velocities_ment2018.csv
    label: Velocities of 41 stars, Ment et al. 2018
  - path: findings/code/exoplanet-archive-periastron-dates-wrong-decade/velocities_jones2016.csv
    label: Velocities of 3 stars, Jones et al. 2016
  - path: findings/code/exoplanet-archive-periastron-dates-wrong-decade/velocities_gj649.csv
    label: Velocities of GJ 649, Johnson et al. 2010
  - path: findings/code/exoplanet-archive-periastron-dates-wrong-decade/README_columns.txt
    label: What the columns mean
  repo: null
  data_inputs: "NASA Exoplanet Archive tables ps and pscomppars (read 2 January 2027), VizieR J/AJ/156/213, arXiv sources 1809.01228, 1603.03738, 1205.5835, 0912.2730, 0912.2716, 2204.13706, astro-ph/0604348"
credit:
  observed_by: "The teams of Ment et al. 2018, Jones et al. 2016, Boisse et al. 2012 and Johnson et al. 2010"
  measured_by: "The same papers. NASA Exoplanet Archive for the table. Comparison by @Kierkegaardist with AI assistance."
  found_by: "@Kierkegaardist, with AI assistance from Claude (Anthropic)"
data:
  survey: NASA Exoplanet Archive
  release: Tables read 2 January 2027
  usage_rules: Public archive data and published tables
known_check:
  date: '2027-01-02'
  sources:
  - NASA Exoplanet Archive list of literature discrepancies and notes on the overview pages of all affected systems
  - Wright et al. 2011, Exoplanet Orbit Database (arXiv 1012.5676)
  - Householder and Weiss 2022 (arXiv 2212.06966) and Carrion-Gonzalez et al. 2021 (arXiv 2104.04296), on the angle of periastron
  - arXiv listings for the affected stars, web searches
  - Skydex findings, including exoplanet-archive-default-transit-times-wrong-clock and nasa-ps-transit-radius-consistency (same table, other columns)
  result: "The kind of error is known: Wright et al. 2011 found that most misreported orbits had a wrong Julian Date offset for periastron, and the archive lists one such case, gam Cep b. No earlier report found of the cases listed here. The journal table of Ment et al. prints the same label as the arXiv version; the journal tables of the other three papers were not read."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/exoplanet-archive-periastron-dates-wrong-decade/chart.csv", "x": "shift", "y": ["unexplained"]}
    mode: "scatter"
    x_label: "Days added to every listed date"
    y_label: "Velocity scatter left unexplained (%)"
    series:
      - label: "Velocity scatter left unexplained (%)"
        style: points
        points:
          [[-20000, 55.3], [-19900, 56.4], [-19800, 52.4], [-19700, 44.6], [-19600, 42.9], [-19500, 43.1], [-19400, 42.1], [-19300, 39.2],
           [-19200, 37.8], [-19100, 47.6], [-19000, 41.1], [-18900, 42], [-18800, 53.3], [-18700, 47.2], [-18600, 51.5], [-18500, 48.7],
           [-18400, 49.7], [-18300, 51.7], [-18200, 53.7], [-18100, 52.2], [-18000, 50.8], [-17900, 57], [-17800, 47.8], [-17700, 43.6],
           [-17600, 43.7], [-17500, 52], [-17400, 40], [-17300, 47.4], [-17200, 51.3], [-17100, 57.7], [-17000, 51.4], [-16900, 49.1],
           [-16800, 46.9], [-16700, 46.8], [-16600, 53.4], [-16500, 48.4], [-16400, 49.7], [-16300, 50.4], [-16200, 48.4], [-16100, 48.5],
           [-16000, 57.8], [-15900, 57.3], [-15800, 55.8], [-15700, 52.6], [-15600, 45.4], [-15500, 42.7], [-15400, 49.5], [-15300, 52.3],
           [-15200, 50.2], [-15100, 49.1], [-15000, 46.8], [-14900, 42.8], [-14800, 37.7], [-14700, 43.7], [-14600, 41.4], [-14500, 43.7],
           [-14400, 50], [-14300, 47.4], [-14200, 39.2], [-14100, 49.2], [-14000, 51.6], [-13900, 52.6], [-13800, 43.5], [-13700, 47],
           [-13600, 42.2], [-13500, 50], [-13400, 44.1], [-13300, 47.6], [-13200, 53.4], [-13100, 42.7], [-13000, 49.6], [-12900, 50.9],
           [-12800, 50.2], [-12700, 55.7], [-12600, 56.8], [-12500, 47], [-12400, 58.6], [-12300, 56.2], [-12200, 45.8], [-12100, 48.6],
           [-12000, 46.9], [-11900, 42.4], [-11800, 45.3], [-11700, 51.1], [-11600, 43], [-11500, 50.2], [-11400, 48.9], [-11300, 46.8],
           [-11200, 55.4], [-11100, 57.6], [-11000, 50.2], [-10900, 51.6], [-10800, 55.2], [-10700, 55.2], [-10600, 59.9], [-10500, 53.2],
           [-10400, 50.7], [-10300, 43.8], [-10200, 48.1], [-10100, 29.6], [-10000, 2.1], [-9900, 27.7], [-9800, 50.9], [-9700, 44.3],
           [-9600, 42], [-9500, 54.6], [-9400, 59], [-9300, 55.7], [-9200, 58.1], [-9100, 54.7], [-9000, 48.1], [-8900, 55.6],
           [-8800, 57.6], [-8700, 45.7], [-8600, 51.9], [-8500, 49.5], [-8400, 41.2], [-8300, 45.2], [-8200, 44.6], [-8100, 44.2],
           [-8000, 50], [-7900, 49.7], [-7800, 51.3], [-7700, 54.8], [-7600, 58.6], [-7500, 46.6], [-7400, 55], [-7300, 50.2],
           [-7200, 50.2], [-7100, 51], [-7000, 51], [-6900, 43.7], [-6800, 53.2], [-6700, 46.2], [-6600, 42.7], [-6500, 46.4],
           [-6400, 42.7], [-6300, 46.8], [-6200, 48.4], [-6100, 54.3], [-6000, 52.4], [-5900, 49.5], [-5800, 48.3], [-5700, 48.4],
           [-5600, 49.5], [-5500, 45.5], [-5400, 42.3], [-5300, 43.9], [-5200, 39], [-5100, 46.7], [-5000, 47.4], [-4900, 45.7],
           [-4800, 49.6], [-4700, 48.8], [-4600, 47.7], [-4500, 43.4], [-4400, 48.1], [-4300, 54.8], [-4200, 57.3], [-4100, 55.7],
           [-4000, 52.8], [-3900, 48.5], [-3800, 49.5], [-3700, 49.6], [-3600, 47.1], [-3500, 46.4], [-3400, 56.7], [-3300, 45.2],
           [-3200, 47.8], [-3100, 47], [-3000, 49.5], [-2900, 51.6], [-2800, 49.9], [-2700, 47.5], [-2600, 40.9], [-2500, 52.1],
           [-2400, 44.9], [-2300, 47.8], [-2200, 46.3], [-2100, 56.2], [-2000, 52], [-1900, 54.1], [-1800, 53.1], [-1700, 52.9],
           [-1600, 51.5], [-1500, 50.6], [-1400, 52.1], [-1300, 48], [-1200, 49.4], [-1100, 47.6], [-1000, 43], [-900, 50.7],
           [-800, 40.3], [-700, 43.7], [-600, 46.4], [-500, 46.3], [-400, 38.7], [-300, 40.1], [-200, 47.5], [-100, 55.9],
           [0, 56], [100, 59], [200, 53.8], [300, 53.2], [400, 44.9], [500, 44.3], [600, 47.8], [700, 47],
           [800, 45.8], [900, 44.1], [1000, 42.7], [1100, 53.6], [1200, 50.3], [1300, 60.2], [1400, 51.5], [1500, 52.2],
           [1600, 40.3], [1700, 51.2], [1800, 56.7], [1900, 56.7], [2000, 54.5], [2100, 54.8], [2200, 52.6], [2300, 47.7],
           [2400, 48.6], [2500, 47.9], [2600, 45.2], [2700, 48.7], [2800, 53.3], [2900, 54.9], [3000, 38.9], [3100, 51.4],
           [3200, 54.5], [3300, 58.1], [3400, 51.5], [3500, 51.4], [3600, 40.5], [3700, 42.3], [3800, 43.6], [3900, 42.1],
           [4000, 44.9], [4100, 39.9], [4200, 40], [4300, 46.5], [4400, 41.3], [4500, 37.8], [4600, 45.7], [4700, 47.4],
           [4800, 47.1], [4900, 47.8], [5000, 48.4], [5100, 47], [5200, 54.4], [5300, 51.5], [5400, 48.6], [5500, 49.2],
           [5600, 45.2], [5700, 45.6], [5800, 48.5], [5900, 53.1], [6000, 56.2], [6100, 58.6], [6200, 56.6], [6300, 45.6],
           [6400, 44.4], [6500, 44.9], [6600, 43.2], [6700, 46.9], [6800, 52], [6900, 50.3], [7000, 52], [7100, 50.3],
           [7200, 47.1], [7300, 49.4], [7400, 45.2], [7500, 52.2], [7600, 60.9], [7700, 55.6], [7800, 48.4], [7900, 46.2],
           [8000, 54.9], [8100, 54.4], [8200, 52.7], [8300, 56.8], [8400, 41.7], [8500, 36.7], [8600, 37.7], [8700, 47.8],
           [8800, 39.2], [8900, 45.3], [9000, 38.8], [9100, 44.9], [9200, 48.8], [9300, 51.6], [9400, 47.7], [9500, 48.8],
           [9600, 55], [9700, 51.6], [9800, 50.4], [9900, 47.3]]
---

## Plain-language summary
To know where a planet is on an oval orbit, astronomers need a date when it passed closest to its star. In NASA's public planet table, 57 of those dates are off by 14 to 137 years, mostly because three papers printed the wrong offset in a table label and the archive copied it.

## Introduction
Papers shorten Julian dates by leaving out a fixed number, such as 2,440,000, and name it in a label. If the label names the wrong number, every date copied from the table moves by the same amount. Wright et al. (2011) already met this problem when they built an earlier planet catalogue.

## Methods
I compared the archive's 1,836 periastron dates with the year their paper appeared and looked for dates more than one orbit after publication or decades before it. Long orbits can do that without any error, so I read the source tables only where a wrong offset looked possible. A few of those dates match their papers, and I found no label error in them. To test the largest batch, I shifted its 53 dates together by every whole number of days from −20,000 to +10,000 and fitted the 2,079 velocities published in the same paper, keeping period, eccentricity and orientation as published. Earlier checks had already pointed to −10,000; I wrote that down before this run.

## Results
The best of the 30,001 shifts is −10,000 days. There, 2% of the velocity scatter is left unexplained (geometric mean over the stars), against 84% with the dates as listed and 28% at the best shift more than 50 days away. The same paper's velocity table does say JD − 2,440,000. An outside check: Johnson et al. (2006) give 2453017.60 for HD 33283 b, and the archive lists 2463017.31 from Ment et al.

| Source | Dates | Correction (days) | What went wrong |
|---|---:|---:|---|
| Ment et al. 2018 | 52, and 1 likely | −10,000 | Label says 2,450,000, values count from 2,440,000 |
| Jones et al. 2016 | 2, and 1 likely | −5,000 | Label says 2,455,000, values count from 2,450,000 |
| Johnson et al. 2010 | 1 | +40,000 | Label says 2,400,000, values count from 2,440,000 |
| Boisse et al. 2012 | 2 | −50,000 | Paper prints five digits labelled JD; the archive added 2,450,000 instead of 2,400,000 |

The archive's one-row-per-planet table shows 32 of the confirmed dates. Of the 19 with a published eccentricity of at least 0.1, 12 are wrong by more than a quarter of an orbit (11 to 14 once the errors in the periods are included).

A later check fitted each of the 53 planets from Ment et al. on its own. For 49, the corrected date falls within 0.01 orbit of where the velocities put closest approach; as listed, none do. Other papers give dates precise enough to compare for 41 of the 59 planets, and 76 of 80 comparisons agree after the correction, against 19 as listed. Many of those papers share observations.

## Discussion
A wrong date puts a planet at the wrong place on its orbit, which matters most for eccentric planets such as HD 33283 b and HD 148164 b. I found no published result that was spoiled by it. Seven of the orbits are circular, so their date is only a reference point.

"Confirmed" means the listed date is wrong and the paper shows why. The two dates from Boisse et al., whose velocity tables do name 2,400,000, rest on that alone. HD 219828 b, HD 219828 c and HD 79498 b have only seven velocities each, but dates in other papers support their corrections.

Two planets are only likely cases. HD 207832 b does not fit at the shifted date even after I corrected its velocities for stellar activity (a separate check, not in the files here), so its printed date seems to have a second problem. HIP 74890 b fits at neither date, and its printed error is 380 days of an 822-day orbit.

Two more suspect dates are not counted. HD 160691 d is listed as 2400052 (the year 1859) because Benedict et al. (2022) print only "52"; I cannot correct it. For HD 134987 c (Jones et al. 2010) the archive added 2,450,000 to the printed number, but 2,440,000 to its sister planet's number in the same table row. That looks 10,000 days too late, but it is exactly two of the planet's orbits, so its place on the orbit hardly changes. Wrong dates that still look plausible would escape this search.

The later check found 12 more wrong dates, not counted in the 57. Nine come from Feng et al. (2022), whose table repeats one date, with the same error bars, for several planets of a star. For three, HD 82943 b (Lee et al. 2006) and HD 128311 b and c (Rein 2015), the archive lists the starting date of the paper's fit as the periastron date. The planets and the evidence are in the follow-up "The corrected dates hold up planet by planet, and 12 more dates are wrong for other reasons". There may be more.

## Corrections
- 2027-01-02: Added the results of a second check by the same author, and 12 more dates that are wrong for other reasons. The 57 dates and their corrections are unchanged. HD 219828 b, HD 219828 c and HD 79498 b no longer rest on the label alone. In dates.csv, `orbit_fraction_off` is now marked as unreliable for HD 179079 b, HD 89307 b, HD 154345 b and GJ 649 b, whose periods are too uncertain to count orbits across the shift.
