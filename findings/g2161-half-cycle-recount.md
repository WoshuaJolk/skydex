---
id: g2161-half-cycle-recount
name: "Recounting Half a Cycle Removes the 4.79-Year Timing Cycle of G2161"
short_description: "A 62.6-minute eclipse-timing cycle of a contact binary comes from early times numbered half a cycle off"
claim: "The contact binary G2161 (Gaia DR3 2161226688650387200) was reported with a 4.79-year cycle of 62.6 minutes in its eclipse times and a growing orbital period (arXiv:2608.27601). The 115 published times before October 2021 are numbered half a cycle away from the 2,718 later ones. With that half cycle removed, the same times leave a cycle of 2.0 +- 0.3 minutes and a shrinking period. 87 eclipse times measured here from ZTF, ASAS-SN and TESS agree, and Gaia DR4 positions show no orbit of the size the cycle needs."
claim_type: audit
kind: literature-correction
uat:
  - "Contact binary stars"
  - "Eclipsing binary minima timing method"
  - "Trinary stars"
  - "Astrometric binary stars"
moving: false
coords:
  ra_deg: 274.457480
  dec_deg: 64.250526
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
viewer: data-plot
identifiers:
  - "Gaia DR4 2161226688650387200"
  - "ATO J274.4574+64.2505"
  - "TIC 233152163"
  - "Poro et al. 2026 (arXiv:2608.27601, doi:10.1088/1538-3873/aea18c)"
summary_rows:
  - label: "Jump in the published times"
    value: "197 min in 165 days"
    dim: "July 2021 to January 2022; half a cycle is 214.7 min"
  - label: "Cycle at 4.79 yr in the published times"
    value: "62.6 min as numbered, 2.0 +- 0.3 min recounted"
    dim: "recounted: 115 of 2,833 times moved by half a cycle"
  - label: "Cycle at 4.79 yr in our 87 times"
    value: "2.3 +- 0.7 min"
    dim: "the published cycle, added to our times, comes back as 61.6 min"
  - label: "Period change"
    value: "about -9 to -17, published +40.5 +- 2.2"
    dim: "in units of 1e-7 days per year; the range is the spread between fits"
  - label: "Orbit on the sky at 4.79 yr"
    value: "0.19 mas found, 11.9 mas or more needed"
    dim: "69 Gaia DR4 visits over 5.2 years"
reproduce:
  command: "python3 findings/code/g2161-half-cycle-recount/check_g2161.py"
  files:
    - path: findings/code/g2161-half-cycle-recount/g2161-half-cycle-recount.csv
      label: The numbers in the chart
    - path: findings/code/g2161-half-cycle-recount/check_g2161.py
      label: "All fits, the recount and the orbit test (Python with numpy, a few seconds)"
    - path: findings/code/g2161-half-cycle-recount/eclipse_times.csv
      label: "87 eclipse times measured for this entry, 2014 to 2025"
    - path: findings/code/g2161-half-cycle-recount/published_times_3day.csv
      label: "Published times and cycle numbers, one middle value per 3 days and eclipse type"
    - path: findings/code/g2161-half-cycle-recount/gaia_visits.csv
      label: "Gaia DR4 position for each of 69 visits"
  data_inputs: "ZTF; ASAS-SN Sky Patrol; TESS (MAST); Gaia DR4 epoch astrometry (ESA archive); times of minima from the online supplement of Poro et al. 2026."
credit:
  observed_by: "ZTF; ASAS-SN; NASA TESS; ESA Gaia; BSN project (published eclipse times)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "ZTF, TESS, ASAS-SN, Gaia"
  release: "Gaia DR4"
  usage_rules: "Public ZTF, ASAS-SN and TESS data. Public Gaia data, ESA/Gaia/DPAC. Published times credited to Poro et al. 2026."
known_check:
  date: "2027-01-01"
  sources:
    - "arXiv by star name, Gaia number and author, 2027-01-01"
    - "Zenodo by star name, 2027-01-01"
    - "Skydex findings and pull requests by Gaia number, star name and paper number, 2027-01-01"
  result: "No earlier recount or new timing study of this star found, and no newer version of the paper. NASA ADS full text was not searched."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/g2161-half-cycle-recount/g2161-half-cycle-recount.csv", "x": "year", "y": ["as_numbered", "half_a_cycle_less", "published_2022_on", "our_ztf_asassn", "our_tess"], "line": ["fitted_cycle"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Eclipse shift (min)"
    series:
      - label: "Published, before October 2021, as numbered"
        style: points
        points:
          [[2015.33, -4], [2019.32, -58], [2019.64, -53.2], [2019.72, -53.8], [2019.85, -61.2], [2019.96, -65.1], [2020.04, -68.5], [2020.19, -71.1],
           [2020.32, -72.3], [2020.44, -75.3], [2020.5, -77], [2021.52, -98.2]]
      - label: "The same times, half a cycle less"
        style: points
        points:
          [[2015.33, 210.6], [2019.32, 156.7], [2019.64, 161.5], [2019.72, 160.8], [2019.85, 153.5], [2019.96, 149.5], [2020.04, 146.2], [2020.19, 143.5],
           [2020.32, 142.4], [2020.44, 139.4], [2020.5, 137.7], [2021.52, 116.4]]
      - label: "Published, 2022 and later"
        style: points
        points:
          [[2022.03, 97.2], [2022.11, 93.7], [2022.24, 93.3], [2022.4, 83.9], [2022.48, 85.1], [2022.61, 83.9], [2022.72, 78.9], [2022.84, 75.6],
           [2022.99, 69.3], [2023.04, 68.9], [2023.95, 39.8], [2024.04, 39.6], [2024.17, 35.4], [2024.26, 30.8], [2024.4, 27.4], [2024.52, 26.6],
           [2024.61, 20.1], [2024.76, 15.7], [2024.85, 13.1], [2025.33, -1.5]]
      - label: "Our ZTF and ASAS-SN times"
        style: points
        points:
          [[2014.56, 220.9], [2015.49, 207.2], [2016.44, 202.1], [2017.49, 186.3], [2018.35, 182], [2018.52, 178.1], [2018.59, 179.1], [2018.78, 172.1],
           [2019.32, 171.1], [2019.6, 169.1], [2019.77, 165.6], [2020.13, 136.1], [2020.34, 146], [2020.55, 135.9], [2020.78, 129.6], [2021.32, 118],
           [2021.55, 107.2], [2021.75, 105], [2022.32, 88.5], [2022.53, 86.4], [2022.76, 78], [2023.32, 61.4], [2023.51, 53.3], [2023.75, 47.9],
           [2024.3, 28.8], [2024.49, 24.2], [2024.74, 13.9], [2025.25, 2.8], [2025.49, -2.6], [2025.71, -11.9]]
      - label: "Our TESS times"
        style: points
        points:
          [[2019.64, 164.1], [2019.71, 164.3], [2019.84, 157.3], [2019.96, 151], [2020.04, 149.2], [2020.19, 140.4], [2020.31, 144.4], [2020.43, 136.9],
           [2021.52, 110.2], [2022.04, 98.2], [2022.14, 98.7], [2022.26, 92.1], [2022.4, 91.2], [2022.48, 85.3], [2022.61, 81.2], [2022.71, 81.3],
           [2022.84, 75.1], [2023, 69.7], [2023.04, 68.8], [2023.95, 39.9], [2024.11, 37.4], [2024.27, 30.4], [2024.36, 27.1], [2024.48, 26.7],
           [2024.59, 24.1], [2024.73, 15.7], [2024.84, 13]]
      - label: "Cycle fitted to the published numbering"
        style: line
        points:
          [[2015, 19.8], [2015.15, 7.6], [2015.3, -2.4], [2015.45, -9.9], [2015.6, -14.9], [2015.75, -17.3], [2015.9, -17.2], [2016.05, -14.8],
           [2016.2, -10.3], [2016.35, -4], [2016.5, 3.6], [2016.65, 12.1], [2016.95, 30.1], [2017.1, 38.6], [2017.25, 46.2], [2017.4, 52.5],
           [2017.55, 57.1], [2017.7, 59.7], [2017.85, 60.2], [2018, 58.5], [2018.15, 54.5], [2018.3, 48.4], [2018.45, 40.2], [2018.6, 30.3],
           [2018.75, 19.1], [2018.9, 6.7], [2019.2, -19.2], [2019.35, -31.9], [2019.5, -43.7], [2019.65, -54.3], [2019.8, -63.3], [2019.95, -70.2],
           [2020.1, -74.9], [2020.25, -77.1], [2020.4, -76.7], [2020.55, -73.8], [2020.7, -68.3], [2020.85, -60.6], [2021, -50.8], [2021.15, -39.3],
           [2021.3, -26.4], [2021.45, -12.7], [2021.75, 15.7], [2021.9, 29.3], [2022.05, 42], [2022.2, 53.3], [2022.35, 62.9], [2022.5, 70.6],
           [2022.65, 76.1], [2022.8, 79.4], [2022.95, 80.5], [2023.1, 79.4], [2023.25, 76.3], [2023.4, 71.4], [2023.55, 65.2], [2023.7, 58],
           [2023.85, 50.3], [2024, 42.4], [2024.15, 34.9], [2024.3, 28.3], [2024.45, 23], [2024.6, 19.3], [2024.75, 17.7], [2024.9, 18.4],
           [2025.05, 21.5], [2025.2, 27.2], [2025.35, 35.5], [2025.5, 46.3]]
---

## Plain-language summary
G2161 is a pair of stars so close that they touch. They eclipse each other twice in every orbit of 7 hours 9 minutes. A 2026 paper found that the eclipses run early and late by an hour in a cycle of almost five years, and that the orbit is getting longer. Both results come from the way the eclipses were counted. The two eclipses in each orbit look alike, and the early ones were given numbers half an orbit away from the later ones. With the count made continuous, the cycle almost vanishes and the orbit is slowly getting shorter.

## Introduction
To follow the period of a close pair, each eclipse gets a cycle number: whole numbers for one kind of eclipse, half numbers for the other. The observed time minus the time predicted for that number shows whether the period changes. Poro et al. (arXiv:2608.27601) did this for ten contact binaries. For G2161 they fitted a cycle of 4.79 years and 62.6 minutes, on top of a period that grows by 4.0e-6 days per year. They named magnetic activity or a third star as possible causes. The paper calculates that a third star would need 28 times the mass of the Sun.

## Methods
The online supplement of the paper lists 2,833 eclipse times of G2161 with cycle numbers. We refitted the formula of the paper to this list and got its printed values back, so we read the formula as its authors did.

We measured 87 eclipse times of our own from public brightness data of ZTF, ASAS-SN and TESS, from 2014 to 2025. Each time comes from a block of data fitted with the star's average light curve. ZTF covers every year from 2018 to 2025, and the period measured within each season is good enough to count every cycle to the next one, so the count can be followed through the gap in the TESS data in late 2021. We fitted both lists with a steady period change, with and without a 4.79-year cycle.

We also tested 69 Gaia DR4 visits for an orbit of 4.79 years.

## Results
The published times drift from -4 minutes in 2015 to -99 minutes in July 2021; only two of them are from before 2019. The next one, in January 2022, is at +98 minutes. That is a jump of 197 minutes in 165 days. Half a cycle is 214.7 minutes, and the drift seen on both sides of the gap accounts for most of the rest.

Our own times cross the gap without a jump. The published times before October 2021 lie 214 minutes from the curve fitted to our times. After half a cycle is taken off their numbers, they lie a median of 1 minute from it, with a scatter of about 5 minutes.

With this one change the published list gives a period change of -1.5e-6 days per year without a cycle. With a 4.79-year cycle added, its size is 2.0 +- 0.3 minutes and the period change is -1.7e-6. The scatter falls from 18 to under 4 minutes. The attached script uses one middle value per 3 days, which gives a cycle of 65.9 minutes as numbered; the full list gives 62.6. The scatters quoted here are for the 3-day values. Our times give 2.3 +- 0.7 minutes at 4.79 years. The published cycle, added to our times as a test, is recovered as 61.6 minutes.

The period shrinks in all our fits without a cycle, by 0.9e-6 to 1.7e-6 days per year. The value depends on which surveys and years are used and on how the errors are treated.

A third star that causes the published cycle would swing the pair by at least 11.9 mas (thousandths of an arcsecond) on the sky. Gaia shows 0.19 mas at that period. An orbit of the needed size, added 500 times in random directions, was always found with 11.7 mas or more.

## Discussion
The 62.6-minute cycle and the growing period are not supported, and no third star of 28 solar masses is needed.

A small change beyond a steady drift may remain. A cycle of about 8.6 years and 4.4 +- 0.9 minutes fits our times better than no cycle. The data cover little more than one such cycle, and star spots can also move the measured times by a few minutes, so we do not claim it. The TESS times alone, fitted with a 4.79-year cycle, give 5.9 +- 1.3 minutes, and in that fit the period grows, by 1.3 +- 0.6e-6 days per year.

Gaia's positions scatter about 2.5 times more than their errors, so the 0.19 mas is not a detection. We have not explained this scatter. It could come from a much shorter orbit or from the direction in which Gaia scans. The Gaia test assumes that the third star adds little light.

We began with a test of two stars of the paper, G2161 and V702 Aurigae, and a rule written in advance that both had to miss the published curve. V702 Aurigae did not meet it, so that joint test failed. This entry makes no claim about V702 Aurigae or the other stars of the paper. The recount was made after the first results were known.

The light curves were measured with other programs that are not attached, so the script starts from the measured times.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 2 January 2027: Stated that the 1 minute offset of the recounted times is a median, and added their scatter. No result changed.
