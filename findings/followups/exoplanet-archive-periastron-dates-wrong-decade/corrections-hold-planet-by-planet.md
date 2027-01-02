---
parent: exoplanet-archive-periastron-dates-wrong-decade
id: corrections-hold-planet-by-planet
title: The corrected dates hold up planet by planet, and 12 more dates are wrong for other reasons
kind: follow-up
author: "@Kierkegaardist"
date: 2027-01-02
summary: "Fitted one at a time, 49 of 53 corrected dates fall within 0.01 orbit of where the velocities put closest approach; none do as listed. Twelve more archive dates are wrong: nine copied between planets, three fit epochs."
evidence:
  - label: Velocities, one planet at a time
    value: "49 of 53 corrected dates within 0.01 orbit; 0 of 53 as listed"
  - label: Dates in other papers
    value: "76 of 80 comparisons agree after correction; 19 of 80 as listed (41 planets)"
  - label: Copied between planets
    value: "9 dates from Feng et al. 2022, all in the one-row-per-planet table"
  - label: Fit epoch listed as periastron
    value: "3 dates: HD 82943 b (Lee et al. 2006), HD 128311 b and c (Rein 2015)"
reproduce:
  command: python3 findings/followups/exoplanet-archive-periastron-dates-wrong-decade/code/corrections-hold-planet-by-planet/audit.py
  files:
    - path: findings/followups/exoplanet-archive-periastron-dates-wrong-decade/code/corrections-hold-planet-by-planet/audit.py
      label: Every number on this page (numpy and scipy, under a minute)
    - path: findings/followups/exoplanet-archive-periastron-dates-wrong-decade/code/corrections-hold-planet-by-planet/planets.csv
      label: The 53 planets, with the offset before and after correction
    - path: findings/followups/exoplanet-archive-periastron-dates-wrong-decade/code/corrections-hold-planet-by-planet/archive_dates.csv
      label: All 1,836 periastron dates in the archive
    - path: findings/followups/exoplanet-archive-periastron-dates-wrong-decade/code/corrections-hold-planet-by-planet/feng2022_table3.csv
      label: Periods and dates from Feng et al. 2022, table 3
    - path: findings/followups/exoplanet-archive-periastron-dates-wrong-decade/code/corrections-hold-planet-by-planet/luhn2019_orbits.csv
      label: Orbits of six stars, Luhn et al. 2019
    - path: findings/followups/exoplanet-archive-periastron-dates-wrong-decade/code/corrections-hold-planet-by-planet/luhn2019_velocities.csv
      label: Velocities of six stars, Luhn et al. 2019
  data_inputs: "NASA Exoplanet Archive tables ps and pscomppars (read again 2 January 2027), VizieR J/AJ/156/213 and J/ApJS/262/21 (Cape Town mirror), arXiv sources 1809.01228, 1603.03738, 1205.5835, 0912.2730, 1811.03043, astro-ph/0512551, 1501.00980"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/exoplanet-archive-periastron-dates-wrong-decade/code/corrections-hold-planet-by-planet/planets.csv", "x": "period_days", "y": ["listed", "corrected"], "log": "x"}
    mode: "scatter"
    x_label: "Orbital period (days)"
    y_label: "Distance from true closest approach (orbits)"
    x_log: true
    series:
      - label: "As listed"
        style: points
        points:
          [[4.465, 0.496], [3.213, 0.302], [5.634, 0.089], [2.9, -0.41], [3.056, -0.094], [1053.2, 0.495], [5.24, 0.438], [1622.1, 0.165],
           [223.41, -0.241], [557.04, -0.046], [4.155, -0.348], [2835, -0.473], [328.55, 0.437], [5062, -0.025], [2.876, 0.181], [4.072, -0.095],
           [577.2, 0.321], [2149, -0.341], [75.195, -0.012], [1267.4, -0.111], [280.17, -0.317], [1532, -0.483], [21.217, 0.327], [14.479, -0.339],
           [160.07, -0.084], [1558, 0.421], [1854.4, 0.393], [3.835, -0.45], [4682, 0.042], [26.69, -0.332], [141.63, -0.392], [18.199, 0.479],
           [55.013, -0.225], [2720, -0.324], [687.14, -0.448], [36.999, 0.281], [44.073, -0.105], [638.6, -0.343], [877, 0.4], [1827, 0.473],
           [1721, -0.195], [341.5, 0.282], [3878, -0.42], [422.9, -0.349], [1807, -0.397], [2.138, -0.389], [3.415, 0.354], [498.1, 0.076],
           [968.8, 0.323], [6.674, 0.376], [147.747, -0.317], [981.8, 0.192], [4.188, -0.091]]
      - label: "After the 10,000-day correction"
        style: points
        points:
          [[4.465, 0.002], [3.213, 0.003], [5.634, -0.001], [2.9, 0], [3.056, 0.006], [1053.2, 0], [5.24, 0.001], [1622.1, 0],
           [223.41, -0.002], [557.04, 0.002], [4.155, -0.006], [2835, 0], [328.55, 0], [5062, -0.001], [2.876, -0.002], [4.072, 0.001],
           [577.2, -0.004], [2149, 0.006], [75.195, 0], [1267.4, -0.001], [280.17, -0.01], [1532, -0.01], [21.217, 0], [14.479, 0.006],
           [160.07, 0.443], [1558, 0.003], [1854.4, 0], [3.835, -0.066], [4682, -0.094], [26.69, 0.001], [141.63, 0.001], [18.199, 0.001],
           [55.013, 0], [2720, 0], [687.14, -0.001], [36.999, 0.001], [44.073, -0.001], [638.6, -0.002], [877, -0.003], [1827, 0],
           [1721, -0.006], [341.5, -0.001], [3878, 0.001], [422.9, 0.005], [1807, 0.069], [2.138, -0.001], [3.415, -0.001], [498.1, 0],
           [968.8, 0.001], [6.674, 0], [147.747, 0], [981.8, 0.007], [4.188, -0.002]]
---

## Who did this
This is a second check by the author of the original finding, with AI assistance, so it is not an independent review. It uses new downloads and new code. The main velocity test uses the same published velocities as before.

## The corrections hold
All 59 listed dates are still in the archive, and the labels in the four papers read as described. I fitted each of the 53 planets from Ment et al. 2018 separately, instead of shifting all the dates together. For 49, the corrected date is within 0.01 orbit of where the velocities put periastron. The exceptions are HD 207832 b, already listed as only likely, and the three planets with seven velocities each: HD 219828 b, HD 219828 c and HD 79498 b.

Other papers give dates precise enough to compare for 41 of the 59 planets. Of 80 comparisons, 76 agree after the correction and 19 as listed. Many of these papers share observations, so they are not 80 separate proofs.

The first version of the parent said HD 219828 b, HD 219828 c and HD 79498 b rest on the label alone. Other papers now support all three corrections. They also rule out the listed dates of HD 219828 b and HD 79498 b, but not that of HD 219828 c.

## Odd dates that are fine
Luhn et al. 2019 give dates as early as 1944 and as late as 2029 for six stars. They look like label errors but fit that paper's velocities as listed, and no shift of 5,000, 10,000 or 15,000 days does. The parent was right to leave them out.

## Twelve more wrong dates
**Copied between planets (9).** In 8 systems, table 3 of Feng et al. 2022 prints one date, with identical error bars, for companions on very different orbits. The archive repeats it. HD 18143 b circles in 10.3 days, but its date has an error of up to 18,206 days. The other affected dates are HD 183263 c, HD 199509 b, HD 204313 c, HD 204313 e, HD 205158 b, HD 213519 b, HD 217786 c, and either HD 203387 b or c. Their true dates are not in the table.

**Fit epochs (3).** Lee et al. 2006 and Rein 2015 give the planet's angle at a fixed date. The archive lists that fixed date as periastron. By the papers' own angles, it is 0.43 orbit off for HD 82943 b, 0.28 for HD 128311 b and 0.49 for HD 128311 c. The one-row-per-planet table uses other papers for these.

## Limits
- The parent's `orbit_fraction_off` means little for HD 179079 b, HD 89307 b, HD 154345 b and GJ 649 b. Their periods are too uncertain to count orbits across the shift. The count of 12 planets off by more than a quarter orbit becomes 11 to 14.
- Which planet a copied date belongs to is inferred from the error bars and from other papers.
- I did not search every paper for copied dates or fit epochs, so there may be more.
- I found no erratum or earlier report of these 12 dates in the archive's list of literature discrepancies, web searches or Skydex on 2 January 2027. The papers' authors have not been asked.
