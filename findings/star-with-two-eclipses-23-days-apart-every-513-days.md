---
id: star-with-two-eclipses-23-days-apart-every-513-days
name: "Gaia DR4 1817778593741639168"
short_description: "Star eclipsed twice, 23 days apart, then not again for 16 months"
claim: "Gaia DR4 1817778593741639168 (G 12.98, Vulpecula) is an eclipsing binary with a period of 513.3 ± 0.4 days and two eclipses only 22.7 days apart in each orbit, confirming the very stretched orbit that Gaia DR4 had flagged as poorly constrained."
claim_type: new discovery
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - Astrometric binary stars
moving: false
discoverer: "Andy Turner (@a91t) with Claude (Anthropic)"
discovered_date: "2027-01-02"
viewer: data-plot
coords:
  ra_deg: 310.8738
  dec_deg: 20.9921
identifiers: ["Gaia DR4 1817778593741639168", "Gaia DR3 1817778593741639168"]
summary_rows:
  - {label: "Position", value: "RA 310.8738, Dec +20.9921"}
  - {label: "Period", value: "513.3 ± 0.4 d"}
  - {label: "Eclipses", value: "two, 22.7 d apart, each lasting under about 4 d"}
  - {label: "Next", value: "about 13 Apr and 5 May 2027"}
credit:
  observed_by: "ZTF and Gaia (ESA)"
  measured_by: "Andy Turner with Claude (Anthropic)"
  found_by: "Andy Turner with Claude (Anthropic)"
data:
  survey: "ZTF DR23 light curves; Gaia DR4 epoch photometry and binary orbits"
  release: "Public copies at ESA, IRSA and AWS Open Data"
  usage_rules: "Public data"
known_check:
  date: "2027-01-02"
  sources: ["AAVSO VSX", "SIMBAD", "ZTF periodic variables (Chen+2020)", "ATLAS variable stars (Heinze+2018)", "ASAS-SN variable stars", "Gaia DR3 eclipsing binaries and long-period variables", "Web search", "Skydex entries"]
  result: "Not listed as variable or eclipsing in any of these. Gaia DR4 lists an orbit of 516.2 ± 3.1 d, flagged as poorly constrained."
reported_to: "not yet"
reproduce:
  files:
    - path: findings/code/star-with-two-eclipses-23-days-apart-every-513-days/vulpecula-eclipses.csv
      label: The numbers in the chart
    - path: findings/code/star-with-two-eclipses-23-days-apart-every-513-days/vulpecula.csv
      label: "Full light curve"
    - path: findings/code/star-with-two-eclipses-23-days-apart-every-513-days/vulpecula_fit.py
      label: "Period fit"
  data_inputs: "ZTF DR23 light curves (IRSA public bucket); Gaia DR4 epoch photometry and nss_two_body_orbit (ESA Gaia archive)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/star-with-two-eclipses-23-days-apart-every-513-days/vulpecula-eclipses.csv", "x": "days_since_first_eclipse", "y": ["percent"], "by": "telescope"}
    mode: "scatter"
    x_label: "Days since the first eclipse of each pair (all years stacked)"
    y_label: "Brightness (% of normal)"
    series:
      - label: "Gaia G"
        style: points
        points:
          [[-11.83, 100], [8.19, 100.2], [22.19, 86.8], [8.01, 100.3], [36.31, 100]]
      - label: "ZTF g"
        style: points
        points:
          [[-2.22, 97.3], [0.78, 81.1], [3.76, 99.4], [6.78, 99.4], [22.81, 84.9], [25.78, 101.9], [28.81, 100.5], [32.82, 100],
           [38.79, 100.6], [-14.65, 100.7], [-12.64, 99.5], [-10.59, 99.8], [-6.74, 98.8], [-4.68, 100.6], [-2.62, 99.5], [-0.69, 84.3],
           [3.34, 100.7], [5.36, 99.7], [7.36, 100.6], [9.31, 101], [11.38, 99.3], [15.3, 100.1], [18.34, 98.9], [21.32, 98.4],
           [23.37, 83.9], [25.36, 98.3], [29.25, 101.7], [32.28, 100.6], [34.28, 99.7], [36.31, 100.9], [-11.08, 100.9], [-9.06, 100.2],
           [-7.06, 99.8], [-5.08, 100.6], [-2.08, 99.4], [-0.09, 78.5], [1.9, 99.4], [3.92, 98.9], [6.92, 100], [8.87, 99.6],
           [12.92, 99.8], [18.85, 102.1], [20.9, 101.1], [22.84, 85.9], [25.84, 100.5], [27.9, 102], [33.84, 100.7], [36.89, 99.4],
           [38.83, 100.5]]
      - label: "ZTF i"
        style: points
        points:
          [[5.84, 99.8], [23.8, 89], [31.76, 99.4], [37.74, 99.7], [-12.69, 101.1], [-8.63, 99.2], [-5.67, 99.1], [3.36, 100],
           [6.39, 101.1], [9.25, 99.1], [12.38, 100], [16.23, 100], [19.26, 98.5], [22.25, 85.4], [25.29, 99.5], [28.36, 99.4],
           [31.25, 100.6], [34.19, 100.2]]
      - label: "ZTF r"
        style: points
        points:
          [[14.69, 99.7], [35.83, 100.5]]
---

## Plain-language summary
This star dims twice in just over three weeks, then shines steadily for 16 months before doing it again. Two stars are circling each other on a path so stretched that both eclipses happen close together, as they race through their nearest point.

## Introduction
Gaia DR4 published an orbit for this star but marked it as poorly constrained. If the orbit were right, the stars should eclipse each other, so the eclipses are a way to test it.

## Methods
Gaia's brightness measurements were folded on its less certain giant-star orbits, and this star's dips were then looked for in ZTF. The period comes from a straight-line fit to seven eclipses, three of the first kind and four of the second, between 2017 and 2024. TESS sectors 14 and 41 were checked for a shorter period and show none.

## Results
| | |
|---|---|
| Period | 513.3 ± 0.4 d |
| First eclipse | 16 to 22% of the green light, seen in 2018, 2021 and 2024 |
| Second eclipse | 11 to 16%, seen in 2017, 2020, 2021 and 2024 |
| Gap between them | 22.7 d |
| Gaia's orbit | 516.2 ± 3.1 d, eccentricity 0.87, tilt 97° |

The two eclipses of 2021, and the two of 2024, were each caught about three weeks apart. The eclipse times fit one period to within a day.

## Discussion
The first eclipse lasts less than four days and the second about the same, so most were caught on only one or two nights and the exact depths are uncertain. At magnitude 13 the star is within reach of small telescopes. The next pair is due around 13 April and 5 May 2027, give or take two days, in the morning sky, and nightly images around both dates would confirm the timetable.

Claude (Anthropic) wrote the analysis code, ran the search and checks, and drafted this entry, which Andy Turner reviewed.
