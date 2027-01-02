---
id: sixteen-giant-stars-eclipsed-on-long-orbits
name: "HD 60075 and HD 104466"
batch_count: 16
short_description: "Two bright red giants, and 14 fainter ones, caught being eclipsed on orbits of months to years"
claim: "Sixteen giant stars with measured Gaia DR4 orbits of 81 to 978 days dim at the moments those orbits predict an eclipse. Nine are firm, led by HD 60075 (G 8.05, 532 d) and HD 104466 (G 8.42, 330 d), and seven are candidates. Gaia's automatic eclipse periods for them are wrong."
claim_type: new discovery
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - Red giant stars
  - Astrometric binary stars
moving: false
discoverer: "Andy Turner (@a91t) with Claude (Anthropic)"
discovered_date: "2027-01-02"
viewer: data-plot
coords:
  ra_deg: 112.7816
  dec_deg: -38.5972
identifiers: ["HD 60075", "TIC 173752991", "Gaia DR4 5585406094282345856", "HD 104466", "Gaia DR4 6053970503584608000", "TYC 3666-1106-1", "TYC 8342-312-1"]
summary_rows:
  - {label: "HD 60075", value: "G 8.05, orbit 531.9 d, dips 0.21 and 0.15 mag, next about 23 Mar 2027"}
  - {label: "HD 104466", value: "G 8.42, orbit 330.1 d, dips 0.07 to 0.08 mag, next about 8 Jun 2027"}
  - {label: "Whole set", value: "9 firm, 7 candidates, G 8.1 to 14.1"}
credit:
  observed_by: "Gaia (ESA), TESS and ZTF"
  measured_by: "Andy Turner with Claude (Anthropic)"
  found_by: "Andy Turner with Claude (Anthropic)"
data:
  survey: "Gaia DR4 epoch photometry and binary orbits; TESS full-frame images; ZTF DR23"
  release: "Public copies at ESA, IRSA and AWS Open Data"
  usage_rules: "Public data"
known_check:
  date: "2027-01-02"
  sources: ["AAVSO VSX", "SIMBAD (HD stars)", "ZTF periodic variables (Chen+2020)", "ATLAS variable stars (Heinze+2018)", "ASAS-SN variable stars", "Gaia DR3 eclipsing binaries and long-period variables", "Jordan (172 orbit-locked eclipses, Skydex)", "Wallner (736 long-period eclipses, Skydex)", "Zenodo 25226268", "Web search", "Skydex entries"]
  result: "None is listed as eclipsing. The Gaia orbits were already public, as was the automatic eclipsing flag with its wrong period. Several of the stars appear in other Skydex data files, for their orbits or for TESS timing. Two other stars from the search were left out, one because ATLAS already lists it at half its orbit and one because the Kepler lists were not checked."
reported_to: "not yet"
reproduce:
  files:
    - path: findings/code/sixteen-giant-stars-eclipsed-on-long-orbits/two-bright-giants.csv
      label: The numbers in the chart
    - path: findings/code/sixteen-giant-stars-eclipsed-on-long-orbits/giants-catalog.csv
      label: "All 16 stars"
    - path: findings/code/sixteen-giant-stars-eclipsed-on-long-orbits/giants-dips.csv
      label: "Every Gaia dip and its offset from the prediction"
    - path: findings/code/sixteen-giant-stars-eclipsed-on-long-orbits/giants_check.py
      label: "Compares the dips with the orbits"
  data_inputs: "Gaia DR4 epoch photometry and nss_two_body_orbit (ESA Gaia archive); TESS full-frame images (MAST public bucket); ZTF DR23 (IRSA public bucket)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/sixteen-giant-stars-eclipsed-on-long-orbits/two-bright-giants.csv", "x": "days_from_predicted_eclipse", "y": ["brightness_percent"], "by": "star"}
    mode: "scatter"
    x_label: "Days from the nearest predicted eclipse"
    y_label: "Brightness (% of normal)"
    series:
      - label: "HD 60075"
        style: points
        points:
          [[-171.4, 100.3], [-139.4, 100.2], [-112.4, 100.1], [-68.4, 100], [-43.4, 99.4], [-7.4, 99.9], [27.6, 99.7], [-6.9, 100.1],
           [8.1, 100], [50.1, 100.1], [72.1, 100.1], [106.1, 100], [141.1, 100.2], [166.1, 99.9], [210.1, 99.9], [-195.2, 100.2],
           [-163.2, 100.3], [-125.2, 99.8], [-105.2, 100.2], [-62.2, 99.9], [-47.2, 100], [-6.2, 100.2], [18.8, 100.1], [-48.8, 99.8],
           [-11.8, 100.2], [13.2, 100], [55.2, 100.3], [85.2, 100.2], [114.2, 100], [153.2, 100], [171.2, 99.8], [215.2, 100],
           [-201.1, 99.8], [-161.1, 100], [-135.1, 99.9], [-104.1, 99.5], [-64.1, 100.1], [-40.1, 100], [0.9, 82.1], [31.9, 100.8],
           [-40.7, 99.9], [-0.7, 87.5], [16.3, 100.4], [59.3, 100], [78.3, 99.8], [115.3, 99.9], [173.3, 99.9], [215.3, 100.1],
           [-192, 99.8], [-154, 100], [-121, 99.5], [-96, 100], [-55, 99.9], [-31, 99.6], [-5, 100], [33, 100],
           [-33.5, 100.1], [-9.5, 99.8], [29.5, 100.1]]
      - label: "HD 104466"
        style: points
        points:
          [[-47.8, 100.2], [31.2, 99.8], [44.2, 100], [84.2, 99.8], [-55.6, 99.9], [-14.6, 99.7], [8.4, 99.8], [-49.9, 99.7],
           [-20.9, 99.8], [19.1, 100], [35.1, 100.1], [77.1, 100], [92.1, 99.8], [-64.7, 100], [-37.7, 100.6], [-8.7, 100.3],
           [36.3, 99.8], [59.3, 100.2], [-33.1, 100.3], [-0.1, 93.5], [66.9, 100.5], [80.9, 99.8], [-18.9, 100.4], [11.1, 100.2],
           [39.1, 100.2], [-49.2, 100], [-25.2, 99.9], [48.8, 99.9], [72.8, 99.9], [-81, 100.5], [-68, 100.4], [-27, 100],
           [-7, 100.1], [27, 100.4], [61, 100.3], [-48.3, 100], [-0.3, 93.9], [-0.3, 93.8], [25.7, 100.1], [61.7, 100],
           [-97.1, 100], [-34.1, 99.6], [-21.1, 99.8], [18.9, 100.1], [40.9, 100.2], [-61.5, 100], [-24.5, 100.2], [-0.5, 93.2],
           [-0.5, 93.2], [47.5, 99.9], [76.5, 100.8], [89.5, 100], [-8.3, 99.9], [37.7, 99.5], [64.7, 99.8]]
---

## Plain-language summary
Sixteen swollen old stars turn out to have partners that pass in front of them, or behind them, once every few months to every few years. The two brightest, HD 60075 and HD 104466, can be followed with amateur equipment from the southern hemisphere, and the next eclipse is due around 23 March 2027.

## Introduction
Eclipsing pairs with a giant star and a long orbit let astronomers weigh and measure both stars directly, but few are known because the eclipses are brief and far apart. Gaia DR4 now gives the orbits, so the eclipses can be looked for on the right days.

## Methods
The search took 448 giants whose robust Gaia DR4 orbit disagrees with the period Gaia's automatic software gave their eclipses, and folded Gaia's own brightness measurements on the orbit. A star was kept if its dips fell where the orbit puts one star in front of the other. TESS and ZTF were then checked on the predicted days as an independent test.

## Results
In the five cases where TESS or ZTF was watching at the right time, the star was eclipsed every time.

| Star | G | Orbit (d) | Deepest dip (mag) | Gaia dips | Also seen by | Status |
|---|---|---|---|---|---|---|
| HD 60075 | 8.05 | 531.9 | 0.21 | 2 | | firm |
| HD 104466 | 8.42 | 330.1 | 0.08 | 3 | | firm |
| TYC 3666-1106-1 | 9.78 | 221.1 | 0.20 | 3 | TESS | firm |
| TYC 8342-312-1 | 9.96 | 80.8 | 0.28 | 3 | TESS | firm |
| Gaia DR4 4265388062393352064 | 12.62 | 262.0 | 0.11 | 2 | | firm |
| Gaia DR4 3403097756231447552 | 12.86 | 245.0 | 0.17 | 2 | ZTF | firm |
| Gaia DR4 4043032932559303936 | 13.07 | 81.0 | 0.26 | 3 | | firm |
| Gaia DR4 5313663174180864384 | 13.15 | 331.0 | 0.35 | 3 | TESS | firm |
| Gaia DR4 278099755190757504 | 13.66 | 500.0 | 0.27 | 1 | ZTF | firm |

Both dips of HD 60075 and all three of HD 104466 fall within a day of the prediction. TESS saw HD 60075 stay flat in five other sectors, which rules out Gaia's automatic 19.7-day period. The seven candidates are in the attached catalog.

## Discussion
"Firm" means another telescope saw the eclipse, or the dips match the orbit so closely that fewer than 0.1 false matches are expected among the 448 stars, even if every one of them had that many random dips. The candidates match less tightly, so a few could be chance. Each HD 60075 eclipse was seen on a single Gaia visit. Nightly photometry from about 17 to 29 March 2027 would settle it.

Claude (Anthropic) wrote the analysis code, ran the search and checks, and drafted this entry, which Andy Turner reviewed.
