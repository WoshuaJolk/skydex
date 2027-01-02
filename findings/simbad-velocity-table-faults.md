---
id: simbad-velocity-table-faults
name: "SIMBAD's Velocity Table Holds Only the Decimals for Three Papers"
short_description: "1516 velocities in SIMBAD's measurement table show only the digits after the decimal point"
claim: "Read on 2027-01-01 through the SIMBAD mirror at IDIA: for three papers the velocity measurements table holds only the digits after the decimal point. Every row compared fits the paper's own table: 949 of 949 for 2006ApJ...648..580H, 516 of 516 for 2006ApJ...648.1090F and 51 of 51 for 2003ApJ...582..756K. The papers' own numbers are not affected. Separately, the default velocities of 38 H II regions taken from the third paper appear to be local standard of rest (LSR) values without that label."
claim_type: correction
kind: correction
batch_count: 979
uat:
  - "Astronomy databases"
  - "Catalogs"
  - "Radial velocity"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "2006ApJ...648..580H"
  - "2006ApJ...648.1090F"
  - "2003ApJ...582..756K"
  - "J/ApJ/648/580"
  - "J/ApJ/648/1090"
  - "J/ApJ/582/756"
summary_rows:
  - label: "Huang & Gies rows"
    value: "949 of 949 are the decimal"
    dim: "20% expected by chance"
  - label: "Furesz et al. rows"
    value: "516 of 516 are the decimals"
    dim: "1.4% expected by chance"
  - label: "Kolpak et al. rows"
    value: "51 of 51 are the decimal"
    dim: "12% expected by chance"
  - label: "H II default velocities"
    value: "38 appear to be LSR"
    dim: "14.5 to 18.3 km/s"
reproduce:
  command: "python3 findings/code/simbad-velocity-table-faults/check.py"
  files:
    - path: findings/code/simbad-velocity-table-faults/check.py
      label: "Recomputes every number (Python, no extra packages)"
    - path: findings/code/simbad-velocity-table-faults/huang_gies_rows.csv
      label: "Each single-digit row with the velocities from the paper's table"
    - path: findings/code/simbad-velocity-table-faults/furesz_rows.csv
      label: "The same for the stars of NGC 2264"
    - path: findings/code/simbad-velocity-table-faults/kolpak_rows.csv
      label: "Each row with the paper's velocity and the heliocentric value"
    - path: findings/code/simbad-velocity-table-faults/control_miras.csv
      label: "Control: a source that SIMBAD converts from LSR"
    - path: findings/code/simbad-velocity-table-faults/chart.csv
      label: "The numbers in the chart"
  data_inputs: "SIMBAD mesVelocities and basic tables; VizieR J/ApJ/648/580, J/ApJ/648/1090 and J/ApJ/582/756; LSR velocities from the WISE, ATLASGAL and RMS catalogues."
credit:
  observed_by: "Huang & Gies (2006); Furesz et al. (2006); Kolpak et al. (2003)"
  measured_by: "The same authors"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "SIMBAD; VizieR"
  release: "Read on 2027-01-01 from the mirrors at IDIA"
  usage_rules: "SIMBAD and VizieR are services of the CDS, Strasbourg."
known_check:
  date: "2027-01-01"
  sources:
    - "Zenodo and Crossref searches; DataCite"
    - "Skydex list of findings"
  result: "We found no report of this. NASA ADS could not be searched, and the CDS site in Strasbourg did not answer, so CDS correction pages were not read."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/simbad-velocity-table-faults/chart.csv", "x": "paper", "y": ["simbad"], "line": ["equal"]}
    mode: "scatter"
    x_label: "Velocity in the paper's table (km/s)"
    y_label: "Value in SIMBAD's measurement table"
    series:
      - label: "Value in SIMBAD's measurement table"
        style: points
        points:
          [[-144.1, 1], [-136.8, 8], [-133.5, 5], [-131.7, 7], [-115.6, 6], [-108, 0], [-98.2, 2], [-94, 0],
           [-90.4, 4], [-90.2, 2], [-89.8, 8], [-89.4, 4], [-88.5, 5], [-88, 0], [-86.9, 9], [-86.7, 7],
           [-86.1, 1], [-81.6, 6], [-80.7, 7], [-80, 0], [-79.7, 7], [-79.5, 5], [-78.7, 7], [-78.1, 1],
           [-74.4, 4], [-73.5, 5], [-72.9, 9], [-71.9, 9], [-71.1, 1], [-70, 0], [-69.9, 9], [-69.7, 7],
           [-68.7, 7], [-68.6, 6], [-68.4, 4], [-68.2, 2], [-67.9, 9], [-66.9, 9], [-66.2, 2], [-66, 0],
           [-65.9, 9], [-65.9, 9], [-65.3, 3], [-64.6, 6], [-64.3, 3], [-62.7, 7], [-62.3, 3], [-61.9, 9],
           [-61.8, 8], [-61.7, 7], [-61.5, 5], [-61.3, 3], [-61, 0], [-60.9, 9], [-60.8, 8], [-60.6, 6],
           [-60.5, 5], [-60.4, 4], [-59.9, 9], [-59.6, 6], [-59.5, 5], [-59.5, 5], [-59.1, 1], [-58.9, 9],
           [-58.8, 8], [-58.6, 6], [-58.6, 6], [-58.5, 5], [-58.4, 4], [-58.3, 3], [-58.1, 1], [-58.1, 1],
           [-57.4, 4], [-57.4, 4], [-56.9, 9], [-56.8, 8], [-56.5, 5], [-56.4, 4], [-56.3, 3], [-56.3, 3],
           [-56.2, 2], [-56, 0], [-54.8, 8], [-54.4, 4], [-53.9, 9], [-53.8, 8], [-53.7, 7], [-53.6, 6],
           [-53.6, 6], [-53.5, 5], [-53.5, 5], [-53.4, 4], [-52.8, 8], [-52.7, 7], [-52.3, 3], [-52.2, 2],
           [-52.2, 2], [-52, 0], [-51.9, 9], [-51.7, 7], [-51.6, 6], [-51.6, 6], [-51.2, 2], [-51.2, 2],
           [-51.1, 1], [-51.1, 1], [-51.1, 1], [-50.8, 8], [-50.6, 6], [-50.4, 4], [-50.3, 3], [-49.8, 8],
           [-49.7, 7], [-49.7, 7], [-49.4, 4], [-49.4, 4], [-49.2, 2], [-49, 0], [-48.9, 9], [-48.7, 7],
           [-48.4, 4], [-48, 0], [-48, 0], [-47.9, 9], [-47.9, 9], [-47.6, 6], [-47.5, 5], [-47.4, 4],
           [-47.2, 2], [-47, 0], [-46.9, 9], [-46.6, 6], [-46.1, 1], [-46, 0], [-45.6, 6], [-45.6, 6],
           [-45.4, 4], [-45.2, 2], [-45.2, 2], [-45.1, 1], [-45.1, 1], [-44.9, 9], [-44.8, 8], [-44.7, 7],
           [-44.7, 7], [-44.6, 6], [-44.4, 4], [-44.1, 1], [-44, 0], [-44, 0], [-43.9, 9], [-43.7, 7],
           [-43.7, 7], [-43.3, 3], [-43.3, 3], [-43.3, 3], [-43.3, 3], [-42.9, 9], [-42.8, 8], [-42.8, 8],
           [-42.8, 8], [-42.4, 4], [-42.3, 3], [-42.3, 3], [-42, 0], [-42, 0], [-41.9, 9], [-41.7, 7],
           [-41.5, 5], [-41.4, 4], [-41.4, 4], [-41.4, 4], [-41.4, 4], [-41.3, 3], [-41.3, 3], [-41, 0],
           [-41, 0], [-40.9, 9], [-40.9, 9], [-40.8, 8], [-40.6, 6], [-40.5, 5], [-40.5, 5], [-40.5, 5],
           [-40.4, 4], [-40.1, 1], [-40, 0], [-40, 0], [-40, 0], [-40, 0], [-40, 0], [-39.7, 7],
           [-39.6, 6], [-39.6, 6], [-39.6, 6], [-39.6, 6], [-39.1, 1], [-39, 0], [-38.9, 9], [-38.9, 9],
           [-38.6, 6], [-38.6, 6], [-38.6, 6], [-38.5, 5], [-38.5, 5], [-38.5, 5], [-38.5, 5], [-38.3, 3],
           [-38.1, 1], [-38.1, 1], [-38, 0], [-37.9, 9], [-37.7, 7], [-37.7, 7], [-37.7, 7], [-37.6, 6],
           [-37.6, 6], [-37.6, 6], [-37.6, 6], [-37.5, 5], [-37.4, 4], [-37.3, 3], [-37.3, 3], [-37.3, 3],
           [-37.2, 2], [-37.2, 2], [-37.1, 1], [-37.1, 1], [-36.9, 9], [-36.8, 8], [-36.8, 8], [-36.7, 7],
           [-36.7, 7], [-36.6, 6], [-36.6, 6], [-36.5, 5], [-36.5, 5], [-36.2, 2], [-36.2, 2], [-36, 0],
           [-35.9, 9], [-35.9, 9], [-35.7, 7], [-35.7, 7], [-35.3, 3], [-34.4, 4], [-34.1, 1], [-33.9, 9],
           [-33.8, 8], [-33.6, 6], [-33.6, 6], [-33.5, 5], [-33.5, 5], [-33.2, 2], [-33.2, 2], [-33.2, 2],
           [-33.2, 2], [-33.1, 1], [-33.1, 1], [-32.9, 9], [-32.9, 9], [-32.9, 9], [-32.9, 9], [-32.8, 8],
           [-32.7, 7], [-32.6, 6], [-32.5, 5], [-32.5, 5], [-32.4, 4], [-32.3, 3], [-32.2, 2], [-32.2, 2],
           [-31.9, 9], [-31.8, 8], [-31.8, 8], [-31.7, 7], [-31.7, 7], [-31.7, 7], [-31.7, 7], [-31.6, 6],
           [-31.6, 6], [-31.4, 4], [-31.3, 3], [-31.2, 2], [-31.2, 2], [-31.1, 1], [-31.1, 1], [-31.1, 1],
           [-31.1, 1], [-31.1, 1], [-30.9, 9], [-30.9, 9], [-30.8, 8], [-30.8, 8], [-30.8, 8], [-30.8, 8],
           [-30.4, 4], [-30.2, 2], [-30.2, 2], [-30, 0], [-29.8, 8], [-29.8, 8], [-29.8, 8], [-29.7, 7],
           [-29.6, 6], [-29.5, 5], [-29.4, 4], [-29.3, 3], [-29.3, 3], [-29.3, 3], [-29.1, 1], [-29.1, 1],
           [-29.1, 1], [-28.9, 9], [-28.5, 5], [-28.4, 4], [-28.4, 4], [-28.2, 2], [-28.1, 1], [-28.1, 1],
           [-27.9, 9], [-27.9, 9], [-27.9, 9], [-27.8, 8], [-27.8, 8], [-27.8, 8], [-27.7, 7], [-27.5, 5],
           [-27.5, 5], [-27.3, 3], [-27.1, 1], [-27.1, 1], [-27.1, 1], [-27.1, 1], [-27.1, 1], [-27, 0],
           [-26.9, 9], [-26.6, 6], [-26.4, 4], [-26.4, 4], [-26.4, 4], [-26.4, 4], [-26.4, 4], [-25.8, 8],
           [-25.8, 8], [-25.7, 7], [-25.7, 7], [-25.7, 7], [-25.7, 7], [-25.1, 1], [-25.1, 1], [-25.1, 1],
           [-25, 0], [-24.9, 9], [-24.9, 9], [-24.6, 6], [-24.4, 4], [-24.4, 4], [-24.4, 4], [-24.2, 2],
           [-24.2, 2], [-24.1, 1], [-24, 0], [-23.8, 8], [-23.7, 7], [-23.7, 7], [-23.6, 6], [-23.4, 4],
           [-23.4, 4], [-23.3, 3], [-23.1, 1], [-23, 0], [-22.7, 7], [-22.4, 4], [-22.3, 3], [-22.3, 3],
           [-22.2, 2], [-22.2, 2], [-22.2, 2], [-22.1, 1], [-21.9, 9], [-21.9, 9], [-21.7, 7], [-21.7, 7],
           [-21.5, 5], [-21.5, 5], [-21.4, 4], [-21, 0], [-21, 0], [-21, 0], [-21, 0], [-20.8, 8],
           [-20.6, 6], [-20.6, 6], [-20.5, 5], [-20.4, 4], [-20.3, 3], [-20.3, 3], [-20.3, 3], [-20.2, 2],
           [-20.2, 2], [-20.1, 1], [-20.1, 1], [-20.1, 1], [-20.1, 1], [-20, 0], [-19.7, 7], [-19.6, 6],
           [-19.6, 6], [-19.6, 6], [-19.6, 6], [-19.6, 6], [-19.4, 4], [-19.3, 3], [-19.3, 3], [-19.2, 2],
           [-19, 0], [-19, 0], [-19, 0], [-19, 0], [-18.9, 9], [-18.9, 9], [-18.9, 9], [-18.8, 8],
           [-18.6, 6], [-18.6, 6], [-18.5, 5], [-18.3, 3], [-18.3, 3], [-18.3, 3], [-18.3, 3], [-18.3, 3],
           [-18.1, 1], [-18, 0], [-18, 0], [-17.8, 8], [-17.7, 7], [-17.7, 7], [-17.6, 6], [-17.6, 6],
           [-17.5, 5], [-17.5, 5], [-17.4, 4], [-17.3, 3], [-17.2, 2], [-17.2, 2], [-16.9, 9], [-16.9, 9],
           [-16.9, 9], [-16.8, 8], [-16.8, 8], [-16.3, 3], [-16.3, 3], [-16.3, 3], [-16.3, 3], [-16.2, 2],
           [-16.1, 1], [-15.9, 9], [-15.8, 8], [-15.7, 7], [-15.7, 7], [-15.7, 7], [-15.7, 7], [-15.6, 6],
           [-15.6, 6], [-15.6, 6], [-15.4, 4], [-15.2, 2], [-15, 0], [-14.9, 9], [-14.9, 9], [-14.9, 9],
           [-14.9, 9], [-14.6, 6], [-14.5, 5], [-14.4, 4], [-14.4, 4], [-14.3, 3], [-14.3, 3], [-14.3, 3],
           [-14.1, 1], [-14.1, 1], [-14.1, 1], [-14, 0], [-14, 0], [-13.9, 9], [-13.9, 9], [-13.8, 8],
           [-13.6, 6], [-13.5, 5], [-13.5, 5], [-13.5, 5], [-13.5, 5], [-13.5, 5], [-13.5, 5], [-13.4, 4],
           [-13.4, 4], [-13.4, 4], [-13.4, 4], [-13.2, 2], [-12.8, 8], [-12.8, 8], [-12.7, 7], [-12.7, 7],
           [-12.5, 5], [-12.5, 5], [-12.2, 2], [-12.1, 1], [-12.1, 1], [-11.8, 8], [-11.8, 8], [-11.6, 6],
           [-11.6, 6], [-11.5, 5], [-11.4, 4], [-11.4, 4], [-11.3, 3], [-11.2, 2], [-11.2, 2], [-10.9, 9],
           [-10.9, 9], [-10.9, 9], [-10.9, 9], [-10.7, 7], [-10.7, 7], [-10.7, 7], [-10.7, 7], [-10.5, 5],
           [-10.5, 5], [-10.1, 1], [-10, 0], [-9.7, 7], [-9.7, 7], [-9.7, 7], [-9.6, 6], [-9.5, 5],
           [-9.5, 5], [-9.4, 4], [-9.2, 2], [-9, 0], [-8.8, 8], [-8.8, 8], [-8.8, 8], [-8.8, 8],
           [-8.4, 4], [-8.3, 3], [-8.3, 3], [-8.3, 3], [-8.2, 2], [-8.1, 1], [-8, 0], [-8, 0],
           [-7.8, 8], [-7.7, 7], [-7.6, 6], [-7.5, 5], [-7.5, 5], [-7.5, 5], [-7.5, 5], [-7.4, 4],
           [-7.4, 4], [-7.3, 3], [-7.3, 3], [-7.3, 3], [-7.2, 2], [-7.2, 2], [-7.1, 1], [-6.9, 9],
           [-6.8, 8], [-6.8, 8], [-6.7, 7], [-6.6, 6], [-6.3, 3], [-6.3, 3], [-6.1, 1], [-6.1, 1],
           [-6, 0], [-5.6, 6], [-5.6, 6], [-5.5, 5], [-5.4, 4], [-5.3, 3], [-5.2, 2], [-4.8, 8],
           [-4.7, 7], [-4.7, 7], [-4.7, 7], [-4.6, 6], [-4.3, 3], [-4.3, 3], [-4.3, 3], [-4.3, 3],
           [-4.2, 2], [-4.1, 1], [-3.9, 9], [-3.8, 8], [-3.7, 7], [-3.4, 4], [-3.4, 4], [-2.9, 9],
           [-2.9, 9], [-2.7, 7], [-2.7, 7], [-2.7, 7], [-2, 0], [-1.9, 9], [-1.6, 6], [-1.6, 6],
           [-1.6, 6], [-1.3, 3], [-1.3, 3], [-1.1, 1], [-1, 0], [-1, 0], [-0.7, 7], [-0.5, 5],
           [-0.5, 5], [-0.4, 4], [-0.4, 4], [-0.2, 2], [-0.1, 1], [0, 0], [0, 0], [0, 0],
           [0.1, 1], [0.7, 7], [0.8, 8], [1.2, 2], [1.4, 4], [1.4, 4], [1.8, 8], [2, 0],
           [2, 0], [2.4, 4], [2.5, 5], [2.7, 7], [2.7, 7], [2.7, 7], [2.8, 8], [3.2, 2],
           [3.3, 3], [3.5, 5], [3.6, 6], [3.7, 7], [4.1, 1], [4.2, 2], [4.2, 2], [4.3, 3],
           [4.4, 4], [4.7, 7], [4.7, 7], [4.8, 8], [5.4, 4], [5.4, 4], [5.4, 4], [5.4, 4],
           [5.4, 4], [6.1, 1], [6.1, 1], [6.1, 1], [6.4, 4], [6.6, 6], [6.8, 8], [7.4, 4],
           [7.5, 5], [8.8, 8], [9.4, 4], [10, 0], [10.2, 2], [10.7, 7], [11.3, 3], [11.5, 5],
           [11.8, 8], [12.1, 1], [12.6, 6], [12.6, 6], [12.9, 9], [13.2, 2], [13.2, 2], [13.4, 4],
           [13.4, 4], [13.4, 4], [13.5, 5], [14.2, 2], [14.2, 2], [14.2, 2], [14.3, 3], [14.4, 4],
           [14.8, 8], [14.9, 9], [15.1, 1], [15.1, 1], [15.3, 3], [16.3, 3], [16.8, 8], [17, 0],
           [17.2, 2], [17.3, 3], [17.5, 5], [17.8, 8], [18.2, 2], [18.3, 3], [18.6, 6], [18.8, 8],
           [18.8, 8], [19.1, 1], [19.1, 1], [19.2, 2], [19.3, 3], [20.1, 1], [20.2, 2], [20.2, 2],
           [20.4, 4], [21.2, 2], [21.5, 5], [21.5, 5], [21.7, 7], [21.9, 9], [22, 0], [22.2, 2],
           [22.8, 8], [22.8, 8], [23.1, 1], [23.3, 3], [23.5, 5], [23.6, 6], [23.7, 7], [23.8, 8],
           [23.9, 9], [24.1, 1], [24.1, 1], [24.2, 2], [24.9, 9], [24.9, 9], [25.2, 2], [25.2, 2],
           [25.5, 5], [25.5, 5], [25.8, 8], [25.8, 8], [26, 0], [26.1, 1], [26.5, 5], [26.8, 8],
           [27, 0], [27, 0], [27.1, 1], [27.1, 1], [27.3, 3], [27.3, 3], [27.4, 4], [27.6, 6],
           [27.8, 8], [28.3, 3], [28.5, 5], [28.8, 8], [28.9, 9], [29, 0], [29.1, 1], [29.2, 2],
           [29.3, 3], [29.3, 3], [29.3, 3], [29.4, 4], [29.5, 5], [29.7, 7], [29.9, 9], [29.9, 9],
           [29.9, 9], [30.1, 1], [30.2, 2], [30.2, 2], [30.3, 3], [30.7, 7], [30.8, 8], [31.1, 1],
           [31.4, 4], [31.5, 5], [31.5, 5], [31.6, 6], [31.8, 8], [31.8, 8], [31.9, 9], [32, 0],
           [32, 0], [32.6, 6], [32.7, 7], [32.8, 8], [32.8, 8], [33, 0], [33.1, 1], [33.1, 1],
           [33.3, 3], [33.3, 3], [33.4, 4], [33.5, 5], [33.6, 6], [33.9, 9], [34, 0], [34.3, 3],
           [34.3, 3], [34.4, 4], [34.5, 5], [34.5, 5], [34.9, 9], [35, 0], [35, 0], [35.3, 3],
           [35.4, 4], [35.5, 5], [35.9, 9], [36.1, 1], [36.2, 2], [36.3, 3], [36.4, 4], [36.4, 4],
           [36.5, 5], [36.8, 8], [36.8, 8], [36.9, 9], [37.1, 1], [37.2, 2], [37.2, 2], [37.5, 5],
           [37.5, 5], [37.7, 7], [37.8, 8], [37.9, 9], [37.9, 9], [38.4, 4], [38.5, 5], [38.6, 6],
           [38.9, 9], [38.9, 9], [38.9, 9], [40.1, 1], [40.5, 5], [40.5, 5], [40.5, 5], [40.8, 8],
           [40.8, 8], [41.3, 3], [41.3, 3], [41.4, 4], [41.4, 4], [41.4, 4], [41.5, 5], [42.1, 1],
           [42.2, 2], [42.4, 4], [42.6, 6], [42.9, 9], [43, 0], [43.1, 1], [43.2, 2], [43.2, 2],
           [43.3, 3], [43.3, 3], [43.8, 8], [44, 0], [44.1, 1], [44.1, 1], [44.1, 1], [44.3, 3],
           [44.4, 4], [45, 0], [45.6, 6], [46.1, 1], [46.8, 8], [47.1, 1], [47.8, 8], [48, 0],
           [48.2, 2], [48.5, 5], [49.9, 9], [50.2, 2], [50.4, 4], [50.9, 9], [51.2, 2], [51.5, 5],
           [51.6, 6], [51.7, 7], [51.8, 8], [51.9, 9], [52.1, 1], [52.1, 1], [52.8, 8], [53.1, 1],
           [53.5, 5], [54, 0], [54.5, 5], [54.8, 8], [55.2, 2], [55.4, 4], [55.8, 8], [56.3, 3],
           [56.3, 3], [57.1, 1], [59, 0], [60.7, 7], [61.1, 1], [61.2, 2], [61.3, 3], [61.5, 5],
           [61.7, 7], [61.7, 7], [62.1, 1], [62.7, 7], [63.2, 2], [63.2, 2], [64.4, 4], [64.6, 6],
           [67, 0], [67.2, 2], [69.6, 6], [70, 0], [70.1, 1], [71.1, 1], [72, 0], [72.9, 9],
           [73.5, 5], [74.5, 5], [74.8, 8], [74.8, 8], [75.7, 7], [78.2, 2], [79.8, 8], [81.4, 4],
           [82.8, 8], [87.8, 8], [87.8, 8], [90.5, 5], [90.9, 9], [91.1, 1], [92.2, 2], [94.2, 2],
           [97.5, 5], [102, 0], [102.2, 2], [103.7, 7], [103.8, 8], [103.9, 9], [105.6, 6], [107, 0],
           [108.2, 2], [110.4, 4], [110.7, 7], [112.7, 7], [118, 0]]
      - label: "Where a correct copy would lie"
        style: line
        points:
          [[-144.1, -144.1], [118, 118]]
---

## Plain-language summary
SIMBAD is the database many astronomers ask first about a star or a gas cloud. For three papers, its table of velocity measurements shows only what stands after the decimal point: a star moving at 23.7 km/s appears as 7. The main velocity that SIMBAD shows for an object does not have this problem.

## Methods
We searched the velocity table (14.6 million rows) for papers whose values are all small whole numbers, then compared those papers row by row with their own tables at VizieR. Stars were matched by name or position. As a control we shuffled the stars, which shows how often a digit agrees by luck, including for stars with several velocities.

## Results
| Paper | Rows | Equal to the decimals | By luck |
|---|---|---|---|
| Huang & Gies (2006) | 949 | 949 | 20% |
| Furesz et al. (2006), NGC 2264 | 516 | 516 | 1.4% |
| Kolpak et al. (2003) | 51 | 51 | 12% |

The short number is the stored value itself, with its precision given as zero decimals and the error, quality and wavelength fields empty. Other papers from the same years, such as 2004A&A...418..989N, are stored with their decimals. The default velocities that SIMBAD takes from the three papers agree with them.

**A second point: 38 H II regions.** SIMBAD's default velocity for these comes from Kolpak et al. and equals the paper's number. In 29 of them radio catalogues give an independent LSR velocity: the median difference is -1.0 km/s and 21 agree within 5 km/s. None comes within 5 km/s of the value converted to the Sun's frame.

SIMBAD describes this table as holding both heliocentric and LSR velocities, and has a separate type, "lsr", for the latter. These rows carry the ordinary type "v", and the object page we opened shows no frame. An LSR value as published is no error, so the missing label is what a user needs to know.

## What to do
Take these velocities from VizieR J/ApJ/648/580, J/ApJ/648/1090 and J/ApJ/582/756. Read the default velocity of the 38 regions as LSR. The heliocentric value is that number minus the term in `kolpak_rows.csv`, 14.5 to 18.3 km/s (Sun moving at 20 km/s towards 18h, +30 degrees, 1900).

## Limits
Only the mirror at IDIA was read, so the main site may differ. The search finds papers stored wholly this way; a few such rows inside a larger set would pass unseen, and other papers may be affected. The frame of the 38 rests on comparison with other surveys: the text we read does not name it, and VizieR's own column label says heliocentric. We found no published heliocentric velocity for these regions to compare with.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: Added batch_count: 979, the number of objects that carry the finding. Nothing else changed.
