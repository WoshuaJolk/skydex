---
id: polarization-catalogue-latitudes
name: "982 Stars in the 1976 Starlight Polarization Catalogue Are Listed Up to 3 Degrees North of Where They Are"
short_description: "Betelgeuse, Capella and 980 other stars have a shifted galactic latitude in VizieR II/178"
claim: "In the catalogue of linear polarization of 5,070 stars (Axon and Ellis 1976, VizieR II/178) the galactic latitude of 982 of the 4,341 stars that could be compared is 0.25 to 2.95 degrees too far north, while the longitude agrees within 0.25 degrees. The listed latitude is the one in the older galactic system plus 1.40 degrees; 982 of the 1,040 stars with a right longitude that are listed too far north fit this within 0.15 degrees. The likely cause is that the zero point was moved to the present one without turning the axes. The table has no other position, so the right ascension and declination that VizieR computes are off by the same amount. In part of these rows the polarization angle is off as well. Right positions and angles are in VizieR II/34A and II/226."
claim_type: audit
kind: literature-correction
batch_count: 873
uat:
  - "Starlight polarization"
  - "Astronomy databases"
  - "Catalogs"
  - "Galactic coordinate system"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "VizieR II/178"
  - "VizieR II/34A"
  - "VizieR II/226"
summary_rows:
  - label: "Stars with a shifted latitude"
    value: "982"
    dim: "of 4,341 compared; 873 of them are in no other entry of ours and make up the count"
  - label: "Size of the shift"
    value: "0.25 to 2.95 degrees"
    dim: "median 2.1; always north; 152 of the 982 end up on the wrong side of the Galactic plane"
  - label: "Independent check, II/34A"
    value: "866 of 869"
    dim: "counted stars have the right latitude there"
  - label: "Polarization angles, second result"
    value: "237 of 322"
    dim: "angles that could be compared are off by more than 5 degrees; found by looking, see the text"
reproduce:
  command: "python3 findings/code/polarization-catalogue-latitudes/check.py"
  files:
    - path: findings/code/polarization-catalogue-latitudes/rows.csv
      label: "4,341 stars of II/178 as the file lists them, with SIMBAD positions and the values of II/34A and II/226"
    - path: findings/code/polarization-catalogue-latitudes/check.py
      label: "Recomputes the counts (Python standard library)"
    - path: findings/code/polarization-catalogue-latitudes/chart.csv
      label: "Latitude difference against longitude, a part of the rows within 30 degrees of the plane"
  data_inputs: "Files and documentation of II/178, II/34A and II/226 from the China-VO copy of the CDS archive; the VizieR table of II/178 and SIMBAD from the IDIA mirrors. All read 2027-01-01"
credit:
  observed_by: "Hiltner, Smith, Hall, Behr, Appenzeller, Mathewson and Ford, Klare and colleagues, Schroeder"
  measured_by: "D. J. Axon and R. S. Ellis (compilation, 1976); file documented by N. G. Roman"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "VizieR II/178, II/34A, II/226; SIMBAD"
  release: "As served on 2027-01-01"
  usage_rules: "Public catalogues, CDS."
known_check:
  date: "2027-01-01"
  sources:
    - "ReadMe and documentation of II/178, II/34A and II/226"
    - "Axon and Ellis 1976 (MNRAS 177, 499), full text in the ADS scan"
    - "Heiles 2000 (arXiv astro-ph/9910303), full text"
    - "Panopoulou and others 2023 (arXiv 2307.05752), text search"
    - "Skydex findings, Zenodo, Semantic Scholar list of citing papers, web search"
  result: "We found no report of the shifted positions or the turned angles. The 1976 paper does not print the table and does not say how the coordinates were made. Heiles 2000 says that the older compilations, this one included, had not been purged of errors, and replaces positions and averages angles in II/226; it describes no fault of this kind in II/178. It refers to Heiles 1997 (ApJS 111, 245) for a few problems with typed-in data. We could not open that paper, so a mention there is possible."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/polarization-catalogue-latitudes/chart.csv", "x": "longitude_deg", "y": ["latitude_difference_deg"], "by": "group"}
    mode: "scatter"
    x_label: "Galactic longitude (degrees)"
    y_label: "Listed minus true latitude (degrees)"
    series:
      - label: "right place"
        style: points
        points:
          [[360, 0.01], [0.3, 0.01], [0.5, 0.02], [0.7, 0.08], [0.9, 0.02], [1.3, -0.01], [1.6, -0.02], [1.9, -0.02],
           [3, -0.05], [3.6, -0.02], [4.7, -0.04], [5.2, -0.06], [5.4, -0.03], [5.9, -0.02], [6.1, -0], [6.3, 0.01],
           [6.4, -0.05], [6.7, -0.01], [7.1, -0.06], [7.2, -0.01], [7.3, -0.07], [7.7, -0.03], [8.2, -0.15], [8.3, -0.05],
           [8.5, -0.08], [9.4, -0.09], [10, -0.05], [10.4, -0.09], [10.7, -0.04], [11.1, 0], [11.3, 0.01], [11.7, -0.05],
           [11.8, -0.02], [11.9, -0.07], [12, -0.07], [12.3, 0.03], [12.4, -0.13], [12.6, -0.04], [12.7, -0.1], [12.7, -0.03],
           [13, -0.11], [13.4, -0.11], [13.5, -0.12], [13.7, -0.05], [13.8, -0.04], [14.1, -0.08], [14.2, -0.09], [14.3, -0.04],
           [14.4, 0.02], [14.5, -0.08], [14.6, -0.05], [14.8, -0.06], [15, 0.04], [15.1, -0.03], [15.4, 0.03], [15.9, -0.14],
           [16.7, -0.09], [16.9, -0.04], [17, -0.04], [17.2, -0.1], [17.5, -0.01], [17.9, -0.02], [18.3, -0.08], [18.4, -0.12],
           [18.6, -0.05], [18.7, 0], [19.3, -0.03], [20, -0.04], [20.4, -0.01], [20.8, 0.02], [21, -0.08], [21.4, -0.08],
           [21.9, 0], [22.2, -0.12], [22.6, -0.06], [23.7, 0.02], [24.5, -0.05], [24.7, 0.02], [25, -0.05], [25.3, -0.05],
           [25.6, -0.01], [26, -0.01], [26.8, -0.05], [27.2, -0.05], [27.5, 0.02], [28.2, -0.13], [28.2, -0.09], [28.5, 0],
           [28.9, 0.03], [29.1, -0.02], [29.8, -0.03], [29.9, 0.01], [30.2, 0], [30.4, -0.03], [30.5, -0.01], [30.6, -0.01],
           [30.6, 0.03], [30.9, 0.02], [31.1, -0.02], [31.2, 0.03], [31.4, 0.03], [31.6, 0.02], [32.3, 0], [32.6, -0.04],
           [32.7, -0.04], [33.5, -0.15], [33.6, -0.06], [34.8, -0.02], [35, -0.06], [35.3, 0.02], [35.9, 0.24], [36.2, 0.05],
           [36.6, 0.02], [37, -0.01], [37.1, -0.02], [37.4, -0.01], [38.3, -0.05], [39, 0.01], [39.9, 0.06], [40.9, -0.03],
           [41.3, -0], [41.5, -0.01], [43.3, 0.01], [44.3, 0.01], [44.5, -0.03], [44.9, 0.04], [45.8, 0.02], [46.8, -0.01],
           [47.4, 0.01], [47.7, 0.01], [48.7, 0.12], [48.9, 0.03], [49.7, 0.11], [51.3, -0.03], [51.7, 0.1], [52.3, -0.02],
           [54.4, 0.17], [54.7, -0.04], [55.2, 0.22], [55.4, -0.01], [56.4, 0.15], [56.5, 0.03], [56.6, 0.2], [58.4, 0.04],
           [61.6, -0.03], [61.9, 0.06], [65.2, 0.02], [66.2, -0.01], [67, 0.05], [68.7, -0], [72, 0.01], [75.7, -0.02],
           [76.4, -0.05], [79.8, 0.05], [80.1, 0.06], [82.1, 0.08], [82.5, 0.06], [82.8, -0.02], [100.2, -0], [108.2, -0],
           [112.9, -0.04], [134.2, -0.04], [137.5, -0.06], [145.6, -0.03], [146.1, 0.01], [150.2, 0], [152, 0.01], [155.7, 0.08],
           [172.9, 0.03], [178, 0.01], [178.4, 0.08], [179.1, 0.04], [180.7, -0.05], [184.2, 0.01], [186.8, 0.03], [188, -0.03],
           [189.7, -0.03], [193.2, -0.01], [194.1, 0.09], [195.5, 0.02], [195.8, 0.06], [200.4, 0.01], [202.2, 0.01], [202.7, 0.08],
           [203.4, 0.03], [207.2, 0.07], [209.3, 0.01], [210.8, 0.05], [215.6, -0.05], [218, 0.05], [221.3, -0.01], [224, -0.01],
           [224.7, 0.08], [227.3, 0.05], [227.5, 0.05], [233.5, 0.09], [233.7, 0.03], [234.6, -0.01], [235.5, -0.01], [236.1, 0.01],
           [237.5, 0.03], [238.7, 0.01], [239.3, 0], [242.4, 0.03], [242.8, -0.01], [243.2, -0.02], [245.2, 0.05], [247.1, 0.08],
           [248.5, 0.02], [249.1, 0.01], [251.5, 0.04], [252.4, 0.04], [253.1, 0.03], [253.7, -0.01], [254.5, 0.02], [255.7, -0.05],
           [256.3, 0.05], [258.1, -0.19], [259.8, -0.04], [260.1, -0], [260.2, 0.06], [260.6, -0], [261.5, -0.02], [261.8, -0.05],
           [262.6, -0.04], [262.8, -0], [263.1, 0.05], [263.8, 0.03], [264.5, -0.06], [264.6, -0.01], [265.1, -0.06], [265.3, -0.04],
           [265.9, -0.01], [266.4, -0.06], [266.7, 0.01], [266.9, -0.05], [267.3, 0.01], [267.9, 0], [268.4, 0.05], [268.7, -0.04],
           [269.2, -0.02], [269.6, -0.03], [270.2, -0.01], [273.1, -0.03], [275.1, -0.03], [275.8, 0.07], [276.9, -0.01], [277.3, -0],
           [278.1, 0.07], [279.7, -0.05], [280, 0.03], [282.1, 0], [283.8, -0.04], [284.1, -0.04], [285, -0.03], [285.3, 0.03],
           [285.6, 0.05], [285.9, 0.01], [286.3, 0.02], [286.7, 0.03], [286.9, -0.03], [287.4, 0.01], [287.6, 0.02], [287.8, 0.06],
           [289.3, -0.03], [289.4, 0.02], [289.8, -0.01], [290, 0.04], [290.2, -0.05], [290.5, 0.04], [290.8, -0.01], [291.1, -0.02],
           [291.3, 0.01], [291.8, -0.03], [293, -0.01], [293.6, 0.03], [293.9, -0.01], [294.1, 0.04], [294.5, 0.04], [294.9, -0.05],
           [295, 0.01], [295.9, 0], [296.3, 0.01], [297.7, -0.03], [298.2, -0.01], [298.9, 0.03], [299.1, 0.02], [299.4, 0.03],
           [300.4, -0.02], [300.8, -0.02], [301.8, 0], [302.4, -0.05], [302.5, 0.03], [303, 0.01], [303.3, 0.01], [303.4, -0.02],
           [303.7, -0.05], [303.9, 0.03], [304.2, 0.03], [305, -0.02], [305.5, -0.04], [305.6, -0.04], [306.9, -0], [307.1, 0.02],
           [307.4, -0.03], [307.7, -0], [309.1, -0.02], [310.2, 0.05], [311.1, 0.02], [311.4, 0], [312.2, -0.03], [312.7, -0.02],
           [314.1, 0.01], [314.3, 0.04], [314.7, -0.05], [315.3, -0.05], [315.9, -0.06], [316.4, -0.04], [317.7, -0.04], [318, 0.02],
           [318.5, -0.02], [318.8, 0.03], [318.9, -0.02], [321.6, -0.02], [323.1, 0.02], [325.3, -0.02], [327, -0.03], [327.2, -0.03],
           [327.5, 0.01], [327.8, 0], [328.1, -0.04], [329, -0.07], [329.8, -0.02], [330.7, -0], [331, -0.06], [331.9, -0.03],
           [332.2, -0.04], [332.4, 0.03], [332.9, 0.04], [333, 0.01], [333.3, -0.01], [333.6, -0.03], [334.6, -0.04], [335.1, -0.01],
           [335.5, -0.05], [336.8, 0.04], [338.4, 0.01], [338.7, -0.01], [339.1, -0.03], [339.3, 0.06], [339.5, 0.01], [340.7, -0.05],
           [341.1, -0.01], [343.1, 0.03], [343.1, 0.07], [343.3, 0.02], [343.5, -0.02], [343.8, 0.03], [344, 0.03], [344.3, -0.03],
           [344.4, 0.05], [344.5, 0.04], [344.6, -0.04], [344.8, -0.01], [345.2, 0.02], [345.7, 0], [346.1, -0.01], [346.7, 0.15],
           [347.1, 0.12], [347.9, 0.02], [349.5, -0], [349.8, 0.07], [350, -0.07], [351, 0.02], [351.2, 0.03], [351.5, 0.02],
           [351.5, -0], [351.8, 0.05], [352.2, -0.02], [352.4, -0.02], [352.5, 0.03], [352.6, 0.03], [352.7, -0.07], [353.7, 0.04],
           [355.2, -0.02], [355.6, -0.02], [355.7, 0.03], [355.9, 0], [356, -0], [356.2, 0.03], [357, 0.07], [357.2, 0.03],
           [357.6, -0.04], [357.8, 0.03], [358, -0.01], [358.8, -0.03], [359.2, 0.03], [359.6, -0.02], [359.7, -0.02], [359.9, -0.05]]
      - label: "same recipe (not counted)"
        style: points
        points:
          [[51.7, 0.14], [54.5, 0.2], [57.6, 0.25], [58.5, 0.24], [59.5, 0.23], [59.6, 0.24], [63, 0.35], [63.9, 0.37],
           [67.3, 0.39], [70.9, 0.5], [77.6, 0.59], [80.6, 0.71], [82.4, 0.67], [90.1, 0.92], [89.9, 0.9], [91.1, 0.94],
           [91.7, 0.89], [92.5, 0.95], [93.6, 0.95], [95, 1.04], [95.7, 1.01], [95.7, 1.04], [96.4, 1.05], [96.5, 1.07],
           [96.7, 1.08], [96.8, 1.03], [97.7, 1.08], [98.9, 1.06], [100.1, 1.16], [101.4, 1.15], [102.3, 1.18], [104.1, 1.21],
           [104.2, 1.29], [104, 1.31], [104.7, 1.29], [106.6, 1.34], [110.4, 1.4], [109.8, 1.41], [109.9, 1.44], [115.6, 1.51],
           [117.6, 1.59], [119, 1.58], [119.5, 1.65], [120.8, 1.67], [121.4, 1.73], [121.5, 1.73], [121.8, 1.67], [123.3, 1.74],
           [125, 1.77], [127.2, 1.88], [131.9, 1.95], [132.7, 2], [134.5, 1.99], [142.6, 2.22], [144.1, 2.26], [148, 2.32],
           [149.6, 2.32], [149, 2.3], [151.9, 2.37], [156.3, 2.45], [158.9, 2.5], [158.9, 2.5], [160.4, 2.48], [162.3, 2.59],
           [163.7, 2.64], [164.3, 2.63], [166.2, 2.65], [166.7, 2.66], [167.1, 2.62], [168.1, 2.69], [230.6, 2.71], [233.3, 2.63],
           [241, 2.55], [347.2, 0.17], [350.1, 0.11], [353.2, 0.1], [354.6, -0]]
      - label: "shifted"
        style: points
        points:
          [[59, 0.26], [59.1, 0.3], [60.4, 0.29], [60.8, 0.25], [61.9, 0.34], [62.9, 0.27], [64, 0.31], [63.9, 0.28],
           [64.1, 0.36], [64.7, 0.29], [64.8, 0.39], [65.3, 0.38], [65.8, 0.4], [65.6, 0.41], [66.4, 0.38], [67.1, 0.43],
           [67.4, 0.44], [68.9, 0.46], [70.6, 0.45], [70.7, 0.41], [70.9, 0.44], [71.2, 0.43], [71.5, 0.5], [72.2, 0.52],
           [72.3, 0.49], [72.5, 0.48], [72.6, 0.49], [72.7, 0.47], [72.7, 0.52], [72.8, 0.46], [72.9, 0.49], [73, 0.48],
           [73.2, 0.52], [73.3, 0.5], [73.5, 0.55], [73.9, 0.51], [73.9, 0.53], [73.9, 0.53], [73.9, 0.53], [74.2, 0.51],
           [74.9, 0.57], [74.9, 0.51], [75.4, 0.55], [75.7, 0.57], [75.9, 0.5], [75.8, 0.56], [76, 0.57], [76.3, 0.56],
           [76.4, 0.62], [76.6, 0.58], [76.5, 0.58], [76.9, 0.58], [76.9, 0.56], [77.5, 0.58], [78.1, 0.58], [78.1, 0.62],
           [78.6, 0.64], [78.6, 0.63], [78.7, 0.61], [78.7, 0.6], [79.3, 0.59], [79.4, 0.68], [79.8, 0.63], [80.2, 0.64],
           [81.1, 0.68], [81, 0.65], [81.8, 0.68], [81.7, 0.64], [82.2, 0.72], [82.8, 0.7], [82.9, 0.72], [83, 0.71],
           [83.4, 0.76], [84.3, 0.8], [84.4, 0.78], [84.8, 0.81], [85.4, 0.82], [85.8, 0.81], [85.8, 0.84], [85.9, 0.78],
           [86.3, 0.79], [86.9, 0.8], [87.3, 0.86], [87.5, 0.78], [87.7, 0.88], [88, 0.83], [88.2, 0.88], [88.9, 0.87],
           [89.4, 0.85], [89.7, 0.88], [90.4, 0.9], [90.6, 0.93], [91.8, 0.97], [94.2, 1.01], [95.9, 1.03], [96.6, 1.11],
           [97.4, 1.14], [98, 1.07], [98.5, 1.11], [99.2, 1.15], [99.3, 1.06], [99.6, 1.11], [99.8, 1.18], [99.8, 1.15],
           [99.8, 1.13], [100.5, 1.18], [100.5, 1.18], [100.8, 1.18], [101.6, 1.13], [101.8, 1.21], [102, 1.22], [102.3, 1.17],
           [103.1, 1.18], [103.3, 1.2], [103.5, 1.23], [103.8, 1.29], [104.1, 1.23], [104.5, 1.28], [104.9, 1.31], [105.9, 1.35],
           [106.3, 1.27], [106.5, 1.33], [107.1, 1.3], [107.1, 1.3], [107.7, 1.29], [108.1, 1.39], [108.5, 1.42], [109.3, 1.37],
           [109.6, 1.35], [109.6, 1.37], [109.9, 1.41], [109.9, 1.38], [110.4, 1.45], [110.2, 1.38], [110.6, 1.45], [110.8, 1.49],
           [111.3, 1.39], [111.2, 1.41], [111.4, 1.47], [111.8, 1.47], [112.1, 1.49], [112.6, 1.43], [112.7, 1.46], [113.1, 1.48],
           [114.5, 1.54], [115, 1.56], [115.3, 1.52], [115.3, 1.52], [115.4, 1.54], [115.6, 1.56], [116, 1.54], [116.2, 1.51],
           [116.5, 1.53], [116.2, 1.55], [116.1, 1.59], [116.5, 1.59], [116.9, 1.54], [117.2, 1.54], [117.4, 1.54], [117.5, 1.58],
           [118.6, 1.63], [119.5, 1.69], [120.9, 1.67], [120.7, 1.64], [120.8, 1.71], [121.4, 1.7], [121.6, 1.71], [122, 1.74],
           [122.8, 1.7], [123.4, 1.7], [123.6, 1.75], [123.6, 1.78], [124.5, 1.83], [124.4, 1.81], [124.9, 1.76], [125.4, 1.78],
           [125.4, 1.87], [125.7, 1.77], [126.1, 1.81], [126.4, 1.86], [126.7, 1.83], [127, 1.8], [127.2, 1.85], [127.7, 1.87],
           [128.4, 1.9], [128.4, 1.89], [129, 1.83], [129.8, 1.95], [130.2, 1.89], [130.4, 1.93], [130.4, 1.89], [130.9, 1.84],
           [131, 1.92], [131.1, 1.98], [131.3, 1.93], [131.6, 1.91], [132.2, 1.97], [132.7, 1.96], [132.9, 1.94], [133.1, 2.01],
           [133, 1.95], [133.2, 2.03], [133.4, 1.98], [133.5, 1.97], [134.1, 1.99], [134.2, 2.02], [134.4, 2.01], [134.5, 1.99],
           [134.5, 2.04], [134.5, 2.02], [134.7, 2.08], [134.6, 2.03], [134.6, 2.06], [134.7, 2.01], [134.6, 2.05], [134.8, 2.01],
           [135, 2], [135, 2.06], [135.1, 2.02], [135, 2.02], [135.1, 2.01], [135.3, 2.01], [135.3, 2.08], [135.7, 2.05],
           [135.5, 1.99], [135.8, 2.07], [136.1, 2.02], [136.1, 1.99], [135.9, 2.03], [136.3, 2.06], [136.3, 2.01], [136.5, 2.04],
           [136.8, 2.03], [137.1, 2.04], [137.2, 2.1], [137.3, 2.12], [137.3, 2.11], [137.7, 2.04], [138.1, 2.06], [138, 2.07],
           [137.9, 2.05], [138.2, 2.13], [138.5, 2.08], [140, 2.15], [140.1, 2.16], [141.4, 2.17], [142.2, 2.24], [142.1, 2.23],
           [142.7, 2.24], [143.7, 2.25], [145.5, 2.27], [145.9, 2.29], [145.7, 2.22], [146.6, 2.26], [146.8, 2.3], [147.4, 2.26],
           [147.1, 2.33], [147.4, 2.3], [148.1, 2.29], [148.5, 2.33], [148.8, 2.31], [149.8, 2.38], [150.6, 2.38], [151, 2.38],
           [151.6, 2.42], [151.9, 2.45], [152.7, 2.35], [153, 2.47], [153.3, 2.44], [153.9, 2.42], [158, 2.56], [160.1, 2.56],
           [160.4, 2.51], [160.8, 2.62], [161.8, 2.55], [162.2, 2.58], [162.8, 2.62], [163.1, 2.54], [163.2, 2.52], [165.4, 2.63],
           [165.4, 2.63], [165.8, 2.68], [166, 2.62], [166.4, 2.64], [166.6, 2.67], [166.9, 2.63], [167.5, 2.69], [167.7, 2.66],
           [168.1, 2.7], [169.1, 2.73], [170.1, 2.69], [170.4, 2.68], [170.7, 2.72], [171.2, 2.75], [171.6, 2.69], [171.8, 2.72],
           [172.1, 2.76], [172.9, 2.74], [172.8, 2.73], [173.1, 2.78], [174.3, 2.78], [174.5, 2.78], [174.6, 2.73], [175.8, 2.71],
           [176.6, 2.77], [177, 2.76], [177.6, 2.82], [179.2, 2.76], [179.6, 2.75], [179.6, 2.83], [180.1, 2.76], [180.3, 2.77],
           [180.9, 2.79], [181.3, 2.79], [181.6, 2.84], [182.1, 2.78], [182.3, 2.83], [182.7, 2.85], [182.9, 2.77], [183, 2.82],
           [183.1, 2.8], [183.8, 2.87], [184.6, 2.83], [185.3, 2.81], [185.2, 2.88], [186.1, 2.88], [187.2, 2.9], [187.8, 2.83],
           [188, 2.82], [188.5, 2.83], [188.7, 2.81], [188.8, 2.88], [189, 2.88], [189.1, 2.87], [189, 2.9], [189.3, 2.82],
           [189.5, 2.87], [189.9, 2.86], [190, 2.92], [190.2, 2.84], [190.8, 2.83], [191.1, 2.89], [191.7, 2.91], [192.2, 2.85],
           [192.2, 2.89], [192.4, 2.85], [192.3, 2.91], [192.6, 2.84], [193.3, 2.92], [194.1, 2.82], [194.3, 2.87], [194.5, 2.87],
           [195.1, 2.9], [195.1, 2.94], [195.7, 2.9], [196, 2.91], [196.2, 2.87], [196.3, 2.9], [196.4, 2.9], [196.6, 2.85],
           [196.8, 2.85], [196.9, 2.85], [197.5, 2.9], [198, 2.84], [198.2, 2.85], [198.5, 2.85], [198.8, 2.84], [199.2, 2.86],
           [199.4, 2.88], [200.1, 2.92], [200.4, 2.9], [200.5, 2.87], [200.5, 2.94], [200.7, 2.9], [201, 2.89], [201.3, 2.94],
           [201.7, 2.93], [201.9, 2.94], [202.2, 2.9], [202.4, 2.88], [202.5, 2.88], [202.5, 2.88], [203, 2.9], [202.9, 2.9],
           [203.3, 2.86], [203.6, 2.86], [204.2, 2.91], [204.7, 2.88], [204.8, 2.91], [204.9, 2.91], [205, 2.95], [205.1, 2.92],
           [205.4, 2.85], [205.3, 2.85], [205.4, 2.88], [206.2, 2.89], [206.3, 2.87], [206.4, 2.92], [206.5, 2.89], [206.9, 2.94],
           [206.9, 2.84], [207, 2.83], [207.3, 2.85], [207.4, 2.84], [208, 2.93], [208.1, 2.86], [208.2, 2.86], [208.4, 2.91],
           [208.5, 2.87], [208.7, 2.85], [208.8, 2.84], [208.9, 2.86], [208.9, 2.87], [209.1, 2.89], [209.5, 2.88], [209.8, 2.85],
           [209.8, 2.85], [210.1, 2.91], [210.4, 2.89], [210.4, 2.87], [211.8, 2.87], [212.6, 2.87], [212.7, 2.84], [213.1, 2.86],
           [213.6, 2.84], [213.9, 2.84], [214.3, 2.86], [214.5, 2.8], [214.8, 2.84], [215.8, 2.87], [216.7, 2.81], [217.3, 2.83],
           [217.5, 2.86], [217.7, 2.85], [218, 2.8], [219.1, 2.79], [220.3, 2.82], [221.5, 2.78], [222.2, 2.75], [222.3, 2.81],
           [222.7, 2.82], [223.2, 2.76], [223.7, 2.8], [223.6, 2.81], [224.2, 2.76], [224.4, 2.77], [224.7, 2.79], [224.7, 2.74],
           [225.4, 2.8], [226.1, 2.77], [226.1, 2.75], [227.8, 2.71], [228.3, 2.72], [228.6, 2.66], [229.1, 2.72], [229.2, 2.63],
           [229.8, 2.73], [230.5, 2.68], [230.7, 2.64], [231.3, 2.62], [231.4, 2.65], [232.6, 2.69], [233.4, 2.59], [234.8, 2.67],
           [235.1, 2.64], [237.4, 2.6], [237.8, 2.57], [238.5, 2.6], [241.5, 2.48], [242.1, 2.47], [243, 2.44], [247.4, 2.39],
           [247.5, 2.39], [255, 2.23], [261.8, 2.07], [271.6, 1.97], [273.9, 1.78], [276.2, 1.75], [284.5, 1.5], [285.8, 1.5],
           [285.9, 1.53], [285.9, 1.44], [286.2, 1.47], [287.5, 1.46], [287.9, 1.51], [289.9, 1.4], [290.7, 1.39], [292.3, 1.32],
           [296.8, 1.22], [302, 1.1], [302.1, 1.13], [302.8, 1.11], [305.3, 0.94], [305.4, 0.94], [305.9, 0.97], [306.6, 0.97],
           [328, 0.44], [331.4, 0.4]]
---

## Plain-language summary
Dust between the stars polarizes starlight, and the direction shows the magnetic field of the Milky Way. A catalogue of 1976 collects such measurements for 5,070 stars. For 982 of them it gives the wrong height above the plane of the Milky Way, up to 3 degrees too far north. That is six times the width of the full Moon. Betelgeuse is listed at galactic latitude -6.1, but stands at -9.0. Capella is listed at +7.2 and stands at +4.6.

The table gives no other position. VizieR works out the sky position from these numbers, so a search within half a degree of Betelgeuse does not find it, while a search at the listed place, 3 degrees away, does. Two other catalogues have the right values.

## Methods
We took the position of each star with an HD number from SIMBAD (4,341 of 4,343) and compared it with the listed galactic coordinates.

Before 1958 astronomers used an older galactic system (pole at 12h40m, +28, equinox 1900). A star counts as shifted when its longitude agrees within 0.25 degrees, its listed latitude is more than 0.25 degrees too far north, and that latitude is its older latitude plus 1.40 degrees, within 0.15 degrees.

**How the rule came about.** We found the fault and the 1.40 degrees by looking at the table. The count rule was written down afterwards, before the final count. A second test by another agent repeated the count with its own code.

## Results
**Latitudes.** 1,040 stars have a right longitude and a latitude too far north, and 982 of them follow the formula, with a scatter of 0.03 degrees. The shift is largest near longitude 200. Another 2,786 stars have the right latitude. Files and VizieR table have the same values. The 1976 paper says that the table was not printed and was given out as a computer listing, so there is no printed version to compare.

**The cause.** By our calculation the zero point of the present system stands at longitude 327.69, latitude -1.40 in the older one, and the axes are tilted by 1.5 degrees. A full conversion needs both changes. Adding 32.31 and 1.40 degrees to the older coordinates moves the zero point and leaves out the tilt. That gives the listed latitudes, with no fitted number.

The same recipe also covers stars that our rule leaves out because their longitude is off. Of all 1,564 stars listed more than 0.25 degrees from their place, it describes 1,317 within 0.15 degrees. We made this wider count after seeing the data, nobody has retested it, and it is not used for the count of this entry.

**Angles, a second result.** Among the 873 counted stars, 322 have no remark in the table, more than 0.8% polarization and an angle in II/226. For 237 of them the angle differs by more than 5 degrees, by about +13 degrees in the far south and -13 in the far north. A galactic pole at right ascension 11h49m instead of 12h49m (1950) would bring 218 of these within 5 degrees. We found this by trying models, without a rule written first, so the pole is a likely cause and not a proven one. The degree of polarization agrees within 10% for 92% of the 322, so the star names are right.

## Controls
- Stars marked SCHROEDER (449), KLARE (234) and APPENZELLER (93): none shifted.
- The same test turned south gives 2 stars.
- With the expected shifts exchanged between stars, 17% of the 1,040 would fit by chance; 94% do. For the wider recipe it is 6% against 84%.
- II/34A (Mathewson and others 1978) played no part in finding the fault. It has the right latitude for 866 of the 869 counted stars it contains. Its angles agree with II/226 for all 321 stars compared, and with II/178 for 84.
- Stars with a right latitude and no remark: 179 of 190 angles agree with II/226 within 5 degrees. Shifted stars marked HALL: 138 of 142. So the two faults are separate.

## Who is affected
- **Searches by position in VizieR's II/178.** We tried seven shifted stars: none was found within half a degree of its true place, and all seven at the listed one.
- **Maps and cross-matches built on its coordinates or Stokes parameters.** We did not look for published ones.

Searches by HD number work. For positions and angles, use II/226, which took its positions from star catalogues, or II/34A. The archive links these tables to II/178 without a warning.

## Limits
- The count is 873 because 109 of the 982 stars already stand in other entries of ours, for other reasons. Our rule asked to leave out only stars from our entries on catalogue faults; while counting we also left out those in our entries on groups of stars, which lowers the count.
- The 721 rows without an HD number were not tested. Another 58 stars are too far north but do not fit the formula; they are not counted. Where the two systems nearly agree, the fault cannot be seen.
- Files were read at one copy of the archive and tables at one mirror.

Related: [galactic coordinates in two other catalogues](https://skydex.org/michigan-catalogue-minus-signs), and Owen Colegrove's [38 star tables](https://skydex.org/lost-minus-signs-18-star-tables) with lost minus signs.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
