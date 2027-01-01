---
id: nova-circini-1940
name: "A nova of February 1940 in Circinus"
short_description: "A star in Circinus jumped to magnitude 7 within five days in 1940, apparently unnoticed until now (candidate)"
claim: "Harvard plates show a nova candidate at RA 211.46808, Dec -66.73930 with no earlier report that we could find. It was fainter than 14.4 on 13 February 1940, about 7 on 17 February, and then faded for 17 months to g 16.4 on 93 plates of four telescope series. No spectrum is known."
claim_type: new candidate
kind: nova
uat:
  - Classical novae
  - Photographic photometry
moving: false
discoverer: "Matt (@millarm), with an AI agent (Claude)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: findings/assets/nova-circini-1940/a-1940-02-12.webp
      label: "1940-02-12, not there (plate reaches 14.3)"
    - src: findings/assets/nova-circini-1940/b-1940-02-17.webp
      label: "1940-02-17, about 7 (image distorted near the plate's edge)"
    - src: findings/assets/nova-circini-1940/c-1940-04-09.webp
      label: "1940-04-09, g 10.3"
    - src: findings/assets/nova-circini-1940/d-1940-06-04.webp
      label: "1940-06-04, g about 10.3"
    - src: findings/assets/nova-circini-1940/e-1941-03-26.webp
      label: "1941-03-26, g 16.1"
  fov_arcsec: 600
  survey: auto
coords:
  ra_deg: 211.46808
  dec_deg: -66.73930
  epoch_mjd: null
identifiers: []
summary_rows:
  - label: "rise"
    value: "from fainter than 14.4 to about 7 in less than five days"
    dim: "13 to 17 February 1940"
  - label: "plates in eruption"
    value: "93, of four telescope series"
    dim: "17 February 1940 to 22 July 1941"
  - label: "position error"
    value: "about 0.5 arcsec"
    dim: "from seven sharp plates of 1941, after correcting each with over 200 stars"
  - label: "other years"
    value: "no eruption on 70 control plates, 1898 to 1988"
    dim: "one plate of 1935 shows a false star: it was exposed twice"
reproduce:
  command: "python3 findings/code/nova-circini-1940/verify.py"
  files:
    - path: findings/code/nova-circini-1940/verify.py
      label: "Recomputes the quoted plate numbers (standard library)"
    - path: findings/code/nova-circini-1940/plates.csv
      label: "Every plate used: brightness with error, or the limit"
    - path: findings/code/nova-circini-1940/control.csv
      label: "70 plates of other years at the same place"
    - path: findings/code/nova-circini-1940/chart.csv
      label: "The points in the chart"
    - path: findings/code/nova-circini-1940/stars.csv
      label: "Position"
    - path: findings/code/nova-circini-1940/plates_used.csv
      label: "Input list for measure.py"
    - path: findings/code/nova-circini-1940/measure.py
      label: "Downloads the measurements and makes plates.csv"
  data_inputs: "DASCH Data Release 7 (Harvard plates), ATLAS g calibration; Gaia DR3"
credit:
  observed_by: "Harvard College Observatory (plates), digitised by DASCH; ESA Gaia"
  measured_by: "Matt, with an AI agent (Claude), from public plate scans"
  found_by: "Matt, with an AI agent (Claude)"
data:
  survey: DASCH
  release: "DASCH DR7; Gaia DR3"
  usage_rules: "Public data. This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. We acknowledge ESA Gaia and DPAC."
known_check:
  date: "2026-12-31"
  sources:
    - "SIMBAD (copy at simbad.idia.ac.za), within 9 arcminutes"
    - "GCVS and its list of suspected variables, AAVSO index (VSX), Downes and Ritter & Kolb catalogues of cataclysmic variables, Schaefer 2022: all within 2 arcminutes, through VizieR"
    - "Bill Gray's list of galactic novae"
    - "Title index of IAU Circulars 1 to 1380 (1922 to 1952)"
    - "Skydex, by position"
    - "web search"
  result: "No nova is recorded at this place, and no IAU Circular title of 1940 or 1941 names one in Circinus. NOT checked: NASA ADS (not readable for us) and the Harvard Announcement Cards of 1940, which are only partly online. OpenAlex and arXiv were not reachable for a direct query."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/nova-circini-1940/chart.csv", "x": "days", "y": ["seen", "limit"], "err": "error"}
    mode: "scatter"
    x_label: "Days since 17 February 1940"
    y_label: "Brightness (g mag)"
    invert_y: true
    series:
      - label: "Seen"
        style: points
        points:
          [[0, 7.09, 0.5], [19.1, 8.57, 0.5], [20, 8.5, 0.5], [20.1, 8.4, 0.5], [21.1, 9.17, 0.5], [26.1, 9.66, 0.5], [26.2, 9.5, 0.5], [39.1, 10.48, 0.11],
           [40.1, 10, 0.5], [46, 10.22, 0.5], [46.1, 9.54, 0.5], [49.9, 9.67, 0.5], [50, 10.6, 0.48], [51.1, 10.18, 0.5], [52, 10.29, 0.35], [52.1, 10.24, 0.26],
           [52.1, 9.37, 0.5], [53.1, 10.41, 0.5], [53.9, 10.23, 0.5], [56, 10.12, 0.45], [62.1, 10.4, 0.1], [68.1, 10.41, 0.22], [69, 10.8, 0.44], [72, 10.78, 0.46],
           [73.8, 10.68, 0.39], [74, 10.69, 0.24], [75, 10.72, 0.16], [79, 10.64, 0.5], [79.1, 10.93, 0.47], [79.8, 9.28, 0.5], [82, 10.89, 0.32], [82.1, 10.04, 0.5],
           [83, 10.89, 0.22], [83, 11.01, 0.27], [85, 10.77, 0.5], [86, 10.82, 0.34], [86, 10.46, 0.5], [90.1, 11.05, 0.34], [99.9, 10.86, 0.5], [100, 11.22, 0.4],
           [100.1, 11.31, 0.38], [101, 11.28, 0.19], [101.9, 11.3, 0.16], [102, 11.2, 0.5], [102, 11.25, 0.5], [102.9, 11.32, 0.12], [102.9, 11.29, 0.23], [105.9, 11.28, 0.1],
           [106.9, 11.48, 0.37], [107, 11.12, 0.12], [107.9, 11.15, 0.5], [108, 10.29, 0.43], [110, 11.36, 0.27], [117, 11.54, 0.24], [128.9, 11.23, 0.1], [129, 11.69, 0.56],
           [129.8, 11.66, 0.49], [131.9, 11.54, 0.46], [132, 11.65, 0.27], [132, 11.36, 0.22], [133.8, 11.56, 0.41], [133.8, 11.46, 0.23], [133.8, 11.74, 0.49], [133.9, 10.86, 0.56],
           [134.8, 11.46, 0.14], [135.8, 11.82, 0.33], [135.9, 11.86, 0.37], [138.9, 11.84, 0.33], [140.8, 11.55, 0.27], [140.9, 11.61, 0.5], [141.8, 11.72, 0.29], [141.9, 12.06, 0.2],
           [142.8, 11.79, 0.5], [142.9, 11.79, 0.37], [143.8, 11.92, 0.38], [144.9, 12.18, 0.28], [148.9, 11.55, 0.1], [161.8, 11.98, 0.32], [162.8, 12.35, 0.57], [165.8, 11.78, 0.5],
           [166.8, 12.2, 0.24], [169.8, 11.21, 0.51], [171.8, 12.26, 0.1], [172.8, 12.18, 0.12], [185.8, 12.3, 0.56], [190.8, 12.43, 0.37], [402.2, 16.06, 0.1], [408.1, 16.02, 0.12],
           [432.1, 16.01, 0.15], [463, 16.23, 0.33], [484.9, 16.25, 0.17], [512.9, 16.38, 0.1], [520.8, 16.35, 0.15]]
      - label: "Not there: faintest star on the plate"
        style: points
        points:
          [[-90.9, 11.3], [-63.9, 12.5], [-58, 12.1], [-57.9, 12.1], [-39.9, 13.3], [-39, 12.5], [-38.9, 10.7], [-27, 11.4],
           [-25.9, 14.7], [-10.8, 12.5], [-5, 14.3], [-4.9, 14.4], [-4.8, 12.4]]
---

## Plain-language summary
In February 1940 a star in the southern constellation Circinus became several hundred times brighter, or more, in under five days, until it was nearly visible to the naked eye. Harvard's telescopes photographed it 93 times as it faded, but we find no sign that anyone noticed.

## Introduction
Many bright novae of the early 20th century were never reported, above all in the southern sky. Each one recovered helps to measure how often novae happen in our galaxy.

## Methods
We found it by checking again the rejected episodes from a search of DASCH light curves of listed stars. A separate search of whole plates, not told about it, found the same object in its first pass, though the stricter final rules of that search missed it. We looked at plate images before, during and after, and measured each plate against stars of like brightness where at least five exist.

## Results
| Date | g |
|---|---|
| 13 February 1940, 01:02 UT | not there, fainter than about 14.4 |
| 17 February | about 7 (7.1 in the archive) |
| 8 March | about 8.5 |
| 28 March | 10.5 ± 0.1 |
| 20 April | 10.4 ± 0.1 |
| 28 May | 11.3 ± 0.2 |
| 8 August | 12.2 ± 0.1 |
| 26 March 1941 | 16.1 ± 0.1 |
| 22 July 1941 | 16.4 ± 0.1 |

A rise of more than 7 magnitudes in days, then a smooth fade over 17 months, fits a classical nova. An object that stays in one place for 17 months is not an asteroid or comet.

## Discussion
This is a candidate, because no spectrum is known. The peak rests on one plate with a distorted image, so it is uncertain by at least 0.5 magnitude. Two plates were left out because the nova's image runs into a neighbour or is trailed. The star cannot be identified today: the nearest Gaia star (G 18.2) is 1.3 arcseconds away, and two fainter ones lie within 3. A deep image in H-alpha, or spectra of those three, would be the best test.
