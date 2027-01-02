---
id: wrong-equinox-star-tables
name: "1,926 Stars, Betelgeuse and Cygnus X-1 Among Them, Are Placed Up to 42 Arcminutes Off in Three VizieR Catalogues"
short_description: "Positions of 1950, 1975 and 2000 that carry the label of another equinox"
claim: "VizieR gives three star catalogues the wrong equinox, so the J2000 positions it computes for 1,926 stars are off by 0.6 to 42 arcminutes. The FK4 file for 1975 (I/143, 1,535 stars) has columns labelled B1950, though its title says 1975, the Perseus photometry II/197 (189 stars, 1950 numbers) is labelled J2000, and the Bordeaux radio stars J/A+AS/89/311 (221 stars, 2000 numbers) are labelled B1950. In each table every checked star misses its place under the label. Read at the right equinox, 1,814 of 1,862 agree with SIMBAD to within seconds of arc. The listed numbers themselves are good and only the label needs to change."
claim_type: audit
kind: literature-correction
batch_count: 1926
uat:
  - "Astronomy databases"
  - "Equinox"
  - "Catalogs"
  - "Astrometry"
  - "Equatorial coordinate system"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-02"
identifiers:
  - "VizieR I/143"
  - "VizieR II/197"
  - "VizieR J/A+AS/89/311"
  - "1963VeARI..10....1F"
  - "1993BaltA...2..214C"
  - "1991A&AS...89..311R"
summary_rows:
  - label: "FK4, file for 1975 (I/143)"
    value: "0.6 to 21 arcmin"
    dim: "1,535 stars; 1975 numbers labelled B1950. 1,499 of 1,523 checked fit 1975, none fits 1950"
  - label: "Perseus OB2 and IC 348 photometry (II/197)"
    value: "40 to 41 arcmin"
    dim: "189 stars; 1950 numbers labelled J2000. 109 of 132 checked fit 1950 within 15 arcsec, none fits 2000"
  - label: "Bordeaux radio stars (J/A+AS/89/311)"
    value: "3 to 42 arcmin"
    dim: "221 stars; 2000 numbers labelled B1950. 206 of 207 checked fit 2000, none fits 1950"
  - label: "FK4 polar files for 1955, 1960, 1965, 1970"
    value: "1 to 9 arcmin"
    dim: "the same 52 stars in each, also labelled B1950; counted once, with the 1975 file"
reproduce:
  command: "python3 findings/code/wrong-equinox-star-tables/check.py"
  files:
    - path: findings/code/wrong-equinox-star-tables/rows.csv
      label: "All rows of the eight tables: listed position, label, equinox that fits, VizieR's J2000 position, SIMBAD position"
    - path: findings/code/wrong-equinox-star-tables/check.py
      label: "Recomputes the counts (Python standard library)"
    - path: findings/code/wrong-equinox-star-tables/chart.csv
      label: "Distance between star and labelled position, up to 300 stars per catalogue"
  data_inputs: "VizieR tables I/143, II/197 and J/A+AS/89/311 (IDIA mirror and China-VO copy) and their archived files (China-VO copy of the CDS archive); SIMBAD (IDIA mirror); the FK4 volume of 1963 as scanned by the Astronomisches Rechen-Institut; the 1991 article as held by NASA ADS. Read 2027-01-01 and 2027-01-02"
credit:
  observed_by: "W. Fricke, A. Kopff and colleagues (FK4); K. Cernis (II/197); Y. Requieme and J. M. Mazurier (Bordeaux radio stars)"
  measured_by: "The same authors; files prepared with the Astronomical Data Center and the CDS"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "VizieR I/143, II/197, J/A+AS/89/311; SIMBAD"
  release: "As served on 2027-01-01"
  usage_rules: "Public catalogues, CDS."
known_check:
  date: "2027-01-02"
  sources:
    - "ReadMe files of the three catalogues"
    - "Skydex findings"
    - "Web search"
  result: "We found no report of these three labels. The ReadMe of I/143 and the title of its table at VizieR give the right equinox; the column names and the shared column description say B1950. The ReadMe of II/197 says B1950. Zenodo, OpenAlex and Crossref were not searched that night, and the main CDS site was not opened."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/wrong-equinox-star-tables/chart.csv", "x": "ra_deg", "y": ["offset_arcmin"], "by": "group"}
    mode: "scatter"
    x_label: "Right ascension of the star (degrees, J2000)"
    y_label: "Distance from the position under VizieR's label (arcmin)"
    series:
      - label: "FK4 stars, 1975 numbers labelled 1950"
        style: points
        points:
          [[2.6, 15.95], [2.9, 18.74], [5.3, 17.68], [7, 20.35], [7.5, 20.8], [9.6, 19.41], [9.8, 19.07], [11.8, 20.01],
           [12.1, 20.84], [12.2, 8.8], [12.2, 20.61], [15.6, 17.15], [15.7, 20.96], [15.9, 20.81], [16.8, 10.58], [16.9, 15.05],
           [17.1, 20.05], [18.4, 20.89], [19.9, 19.97], [21, 20.21], [21.4, 14.37], [22.8, 12.64], [24.3, 20.94], [24.6, 11.73],
           [25.6, 12.93], [26.4, 20.89], [26.4, 17.45], [27.9, 19.62], [28.4, 20.73], [28.6, 14.14], [28.7, 8.11], [31, 18.53],
           [32.4, 19.56], [33.6, 13.37], [34.2, 19.78], [34.3, 19.8], [34.6, 8.01], [35.4, 7.6], [37, 20.81], [37, 20.32],
           [38, 18.45], [40.2, 12.92], [41.2, 13.85], [42.3, 14.52], [42.9, 20.93], [45.7, 10.49], [47.4, 20.56], [48.7, 20.94],
           [49, 18.82], [50, 9.81], [52.3, 5.63], [56.2, 20.88], [56.7, 15.7], [59.7, 6.07], [60.2, 20.74], [62.2, 18.79],
           [62.3, 20.9], [63.9, 20.46], [68, 17.85], [71, 18.02], [72.5, 20.26], [72.8, 20.04], [75.8, 16.65], [76.1, 20.76],
           [76.4, 14.79], [77.3, 20.37], [78.4, 1.65], [81.6, 20.85], [81.8, 20.85], [83.2, 20.7], [83.2, 15.77], [83.4, 1.79],
           [84.9, 11.27], [86.9, 17.53], [88.7, 17.73], [88.8, 20.11], [91.5, 12.52], [92.2, 0.89], [92.2, 14.57], [92.6, 3.06],
           [92.6, 4.21], [94.7, 14.59], [96.6, 19.86], [97.2, 20.91], [98.4, 19.06], [98.8, 14.51], [100, 5.26], [102, 19.61],
           [102.3, 18.95], [105.4, 13.39], [106, 9.1], [107, 20.22], [108, 19.31], [109, 19.01], [109.5, 19.87], [111, 13.28],
           [111.3, 17.16], [112.3, 20.58], [112.5, 20.64], [114.1, 19.11], [114.8, 20.35], [116.1, 20.93], [116.3, 21.06], [116.5, 20.95],
           [116.9, 8.65], [119.2, 20.87], [120.6, 18.78], [124.2, 10.03], [125, 20.74], [126.4, 5.17], [129.4, 20.48], [134.2, 7.34],
           [134.9, 20.27], [137, 11.76], [138.3, 6.46], [139.3, 8.16], [140.4, 16.27], [140.5, 9.28], [142.9, 6.71], [143.3, 17.46],
           [147.8, 15.5], [147.8, 20.09], [147.8, 12.35], [148.7, 18.22], [149.2, 10.49], [149.6, 12.1], [149.9, 20.75], [151.1, 17.5],
           [151.2, 16.32], [151.8, 20.87], [153.7, 14.01], [154.5, 13.65], [155.9, 15.14], [157, 19.01], [158.8, 15.12], [159.7, 19.48],
           [160.7, 16.66], [160.9, 17.27], [161.5, 19.55], [162.4, 19.44], [162.6, 20.22], [164.8, 8.06], [164.9, 18.07], [165, 15.1],
           [166.2, 21.06], [166.7, 21.04], [168.1, 17.33], [170.3, 20.96], [171.1, 15.6], [175.6, 11.69], [176.5, 15.74], [176.6, 12.14],
           [176.8, 12.72], [177, 20.05], [177.3, 20.63], [178.9, 20.33], [180.2, 20.81], [183.8, 13.36], [183.9, 12.97], [186.7, 18.61],
           [187, 15.49], [187.1, 17.64], [188.1, 10.86], [188.4, 17.45], [188.6, 19.9], [191.9, 13.86], [192, 19.93], [193.5, 20.55],
           [193.5, 12.19], [193.9, 10.18], [196.5, 14.3], [196.6, 18.84], [196.7, 16.3], [198, 18.12], [199.7, 20.31], [202.1, 10.4],
           [203.5, 20.42], [204.8, 11.13], [207.4, 18.33], [207.4, 19.88], [207.5, 20.84], [208.9, 17.59], [209.6, 20.49], [210, 20.73],
           [210.3, 16.78], [211.1, 20.93], [211.6, 20.9], [211.6, 14.23], [211.7, 19.53], [214.5, 14.6], [218.9, 18.91], [221.9, 20.64],
           [222.6, 6.85], [224.6, 18.98], [226.1, 15.57], [228, 18.23], [228.9, 13.68], [229.7, 14.02], [230.3, 19.5], [230.8, 20.9],
           [231.4, 17.56], [232.1, 8.86], [234.6, 9.44], [234.7, 17.8], [235.8, 9.88], [236, 5.41], [239.4, 14.53], [239.4, 6.79],
           [239.6, 20.82], [241.6, 19.16], [243.6, 19.99], [247.7, 4.69], [249.1, 19.51], [249.3, 20.51], [249.7, 7.33], [252.4, 20.95],
           [252.5, 20.74], [255.4, 11.71], [257.4, 20.42], [257.9, 17.96], [260.5, 20.93], [261.3, 17.72], [262.7, 13.62], [263, 1.21],
           [264.3, 19.72], [264.4, 20.74], [264.9, 7.39], [266, 18.42], [269.8, 20.34], [271.4, 20.8], [273.9, 8.66], [274.4, 20.33],
           [275.3, 19.84], [276.7, 19.34], [279.5, 20.93], [281.4, 20.86], [281.5, 13.58], [281.6, 3.51], [282.2, 19.59], [283.8, 20.89],
           [284.7, 11.98], [286.4, 16.89], [288.9, 3.34], [289.1, 10.58], [291.9, 17.77], [293.5, 18.28], [294.1, 7.22], [294.2, 20.88],
           [295.2, 20.82], [297, 17.22], [298.8, 19.58], [299.5, 20.85], [301, 18.63], [301.9, 17.8], [305.6, 11.35], [306.4, 16.9],
           [307.4, 14.14], [307.4, 5.79], [307.9, 5.32], [309.4, 18.51], [310, 20.95], [310.1, 20.27], [311.6, 8.64], [311.9, 20.44],
           [312.1, 18.9], [314.4, 20.91], [315.3, 20.26], [316.2, 11.7], [317.4, 20.82], [323.5, 11.98], [324.4, 17.81], [324.7, 9.26],
           [326.8, 20.85], [330.3, 19.17], [332.7, 10.1], [335.4, 19.56], [336.4, 18.77], [337.2, 18.61], [337.3, 19.97], [337.3, 17.88],
           [338.7, 20.5], [340.2, 19.99], [341.5, 9.65], [342.1, 16.07], [343.6, 8.03], [344.4, 19.44], [345.9, 18.72], [346, 20.67],
           [346.8, 20.32], [346.9, 13.67], [347.9, 20.42], [349.2, 13.18], [349.4, 14.06], [349.7, 18.88], [351.7, 20.85], [355.1, 15.61],
           [355.5, 20.98], [357, 10.79], [358.6, 13.15], [359.7, 20.95]]
      - label: "Perseus stars, 1950 numbers labelled 2000"
        style: points
        points:
          [[52.9, 39.93], [53.8, 39.87], [54, 39.84], [54.1, 40.99], [54.2, 40.97], [54.3, 41.1], [54.3, 39.94], [54.3, 39.97],
           [54.4, 41.02], [54.4, 41.01], [54.7, 40.81], [54.7, 40.98], [54.7, 41.13], [54.9, 40.81], [55, 41.01], [55, 41.01],
           [55.1, 41], [55.2, 41], [55.3, 40.91], [55.3, 40.99], [55.3, 41.02], [55.4, 41.02], [55.4, 39.9], [55.5, 40.99],
           [55.5, 40.86], [55.6, 41.12], [55.6, 41.05], [55.6, 40.69], [55.6, 41.05], [55.6, 40.93], [55.8, 41.04], [55.8, 40.88],
           [55.8, 40.73], [55.8, 40.71], [55.9, 40.69], [55.9, 40.93], [56, 40.97], [56, 40.74], [56, 40.17], [56, 41.02],
           [56.1, 40.91], [56.1, 40.95], [56.1, 40.29], [56.3, 41.29], [56.3, 41.25], [56.4, 41.07], [56.4, 41.01], [56.5, 40.93],
           [56.6, 41], [56.7, 41.02], [56.7, 40.93], [56.8, 40], [56.9, 40.95], [57, 40.5], [57, 40.99], [57.1, 41.08],
           [57.3, 41.08], [57.4, 40.66], [57.4, 40.81], [57.6, 40.98], [57.6, 40.98], [57.8, 40.99], [57.8, 40.95], [57.8, 40.24],
           [57.9, 40.55], [58, 40.63], [58, 40.74], [58, 40.6], [58, 41.11], [58.1, 40.95], [58.1, 40.91], [58.1, 40.75],
           [58.1, 40.99], [58.2, 41.05], [58.2, 40.72], [58.2, 40.21], [58.3, 40.61], [58.3, 40.54], [58.4, 40.42], [58.4, 40.97],
           [58.4, 40.62], [58.5, 41.09], [58.6, 40.9], [58.6, 41.21], [58.9, 41.25], [59, 40.72], [59, 41.14], [59, 41.1],
           [59.1, 40.62], [59.2, 40.63], [59.3, 40.93], [59.4, 40.54], [59.7, 40.97], [59.7, 40.48], [60, 41.2], [60, 40.46],
           [60.2, 41.09], [60.4, 41.07], [60.4, 41.15], [60.5, 40.58], [60.6, 41], [60.7, 40.58], [60.9, 40.67], [61.1, 41.12],
           [61.2, 40.8], [61.2, 41.11], [61.5, 40.93], [61.7, 41.15], [61.7, 41.06]]
      - label: "Radio stars, 2000 numbers labelled 1950"
        style: points
        points:
          [[0.8, 27.52], [1, 24.68], [1.3, 41.69], [3.8, 41.61], [5.7, 40.67], [10.9, 25.28], [11.8, 39.97], [19.1, 41.31],
           [19.2, 41.88], [20.7, 41.59], [20.7, 41.86], [21.4, 40.75], [32.2, 41.71], [32.2, 41.7], [34.4, 36.77], [35.7, 31.43],
           [40.1, 30.72], [42.2, 26.91], [45.6, 40.9], [47.7, 38.76], [48.3, 36.67], [48.5, 32.22], [51.6, 41.32], [53.1, 38.92],
           [54.2, 39.8], [54.3, 41.61], [62.4, 36.84], [63, 35.92], [63.4, 41.15], [63.5, 41.61], [64.6, 36.85], [65.2, 37.2],
           [65.5, 41.62], [65.5, 41.88], [67.1, 41.06], [69.2, 41.71], [69.6, 40.72], [70.9, 35.26], [72.2, 41.79], [73.5, 30.46],
           [76.2, 29.87], [76.5, 39.69], [76.5, 33.93], [83.4, 39.06], [83.8, 37.05], [84, 38.11], [84.7, 37.67], [85, 40.62],
           [85.2, 30.3], [85.2, 37.87], [85.3, 37.62], [85.4, 39.46], [88.6, 41.88], [89, 41.84], [90, 38.73], [90.6, 26.36],
           [91, 41.51], [100.2, 33.64], [103.5, 28.81], [105.8, 36.91], [109.1, 26.71], [109.9, 32.89], [110.2, 37.28], [111.8, 41.65],
           [112, 35.11], [113.5, 34.02], [115.8, 41.53], [120.7, 33.96], [124.1, 41.51], [126.3, 37.79], [129.4, 41.76], [129.8, 40.85],
           [131, 41.9], [134.9, 30.82], [137.5, 33.83], [141.2, 33.56], [143.1, 38.21], [143.9, 37.22], [146.4, 39.44], [146.9, 41.88],
           [150, 41.1], [154.9, 41.52], [157.8, 19.13], [158.8, 30.26], [163.4, 41.67], [163.9, 28.03], [165.1, 38.68], [175.2, 29.84],
           [178.2, 41.53], [181.1, 39.95], [181.2, 34.17], [182.1, 38.9], [183.3, 41.6], [183.9, 19.66], [188.4, 19.86], [192.2, 22.82],
           [195.7, 41.13], [197.7, 32.35], [198.8, 41.42], [199.2, 40.3], [199.9, 27.76], [201.1, 41.65], [202.4, 40.87], [202.7, 35.89],
           [203.2, 41.87], [203.7, 30.63], [207.3, 40.29], [209, 34.31], [211.6, 38.09], [212.9, 40.54], [213.1, 40.52], [216.1, 33.23],
           [216.8, 39.8], [218.1, 34.3], [218.9, 41.86], [223.6, 35.77], [225.2, 41.48], [228.4, 24.88], [230.3, 28.21], [230.4, 35.68],
           [230.9, 41.04], [234.8, 28.35], [237.7, 34.59], [240.4, 8.44], [242.6, 29.55], [246.4, 32.11], [253.2, 37.07], [257.6, 13.41],
           [263.2, 5.85], [269.1, 34.47], [269.5, 32.74], [269.7, 29.3], [271, 41.9], [272, 36.53], [272, 41.9], [272.1, 25.1],
           [273.6, 29.93], [275.8, 41.18], [276.4, 41.18], [276.8, 38.43], [282.5, 41.78], [282.5, 23.41], [283.9, 35.86], [284, 29.01],
           [286.3, 13.33], [286.6, 36.06], [286.9, 25.58], [287.1, 11.87], [287.3, 25.98], [289.7, 31.43], [290.7, 41.89], [290.7, 41.51],
           [292.8, 39.51], [294.5, 35.23], [294.9, 40.43], [295.5, 33.24], [297.5, 40.8], [297.6, 25.44], [298.3, 41.66], [299, 41.48],
           [299.3, 21.77], [299.4, 39.75], [299.6, 24.46], [301.8, 35.38], [303, 23.3], [304.4, 22.86], [304.4, 23.75], [304.9, 23.44],
           [305.1, 20.62], [307.4, 41.88], [307.5, 36.02], [308.1, 22.67], [310.3, 19.45], [313.5, 22.19], [313.8, 29.41], [315.6, 30.92],
           [317.4, 12.81], [323.6, 41.9], [324.9, 41.87], [325.4, 41.95], [326.1, 37.42], [327.8, 38.26], [329.2, 17.15], [330.1, 41.4],
           [330.4, 26.32], [331, 33.35], [331.2, 24.93], [331.4, 30.49], [332.2, 25.87], [337.5, 25.42], [339.7, 41.04], [341, 23.38],
           [343.3, 38.84], [345, 23.69], [346.1, 39.49], [346.7, 40.49], [347.4, 25.95], [348.4, 41.58], [354.4, 30.29], [356, 40.93],
           [356, 23.91], [357.4, 34.75], [358.8, 37.37], [359.6, 29.14], [359.9, 39.5], [360, 39.54]]
---

## Plain-language summary
The Earth's axis turns slowly, so the grid of sky coordinates moves by about 50 arcseconds a year along the ecliptic. A star list therefore says for which year its numbers hold, and a database uses that year to bring all lists to the same grid. In three catalogues at VizieR the year is wrong. Betelgeuse ends up 20 arcminutes from its place, Sirius 16, Vega 10 and the black hole binary Cygnus X-1 24.5. The full Moon is 30 arcminutes wide. The printed numbers are good, and with the right year the stars fall where they should.

## How the error arises
- **I/143, Fourth Fundamental Catalogue.** The archive holds the catalogue for six equinoxes, one file each, from 1950 to 1975. The printed catalogue of 1963 gives two lines per star under the heading "Equinox and epoch 1950.0 and 1975.0", and its page 8 says that the second was computed for equinox and epoch 1975.0. The archive's file list and the title of the table at VizieR give each file its own year, so a careful reader can find it. One column description serves all six files and says B1950. VizieR's columns RAB1950 and DEB1950 follow it in every file, and so do the J2000 positions it computes.
- **II/197, interstellar extinction towards IC 348 and Per OB2.** The author's own tables, kept in the archive as a TeX file, head the columns α(1950) and δ(1950), and the ReadMe says B1950. VizieR's columns are named RAJ2000 and DEJ2000.
- **J/A+AS/89/311, optical positions of radio stars.** The article says its positions are for equinox J2000.0. The ReadMe and VizieR say B1950.

## Methods
We took the listed position of every row, moved it to J2000 once from the equinox on the label and once from the other one, and compared both with the star's SIMBAD position, found by its HD, BD, CD or variable-star name. A position counts as right within 10 arcsec (15 for II/197, which is rounded to a second of time) plus 50 years of proper motion.

The three came out of a wider test with the rule written down first: 1,073 VizieR tables with at least ten stars or galaxies that could be checked, 199,379 rows. A table was called wrong when 80% of its rows fit another equinox and fewer than 20% the one on the label.

## Results
| Table | Stars | Label | Fits | At the star under the label | At the star under the other |
|---|---|---|---|---|---|
| I/143/fk4_1975 | 1,535 | B1950 | 1975 | 0 of 1,523 | 1,499 |
| II/197/table1 | 189 | J2000 | 1950 | 0 of 132 | 109 |
| J/A+AS/89/311/rad_strs | 221 | B1950 | 2000 | 0 of 207 | 206 |
| I/143/fk4_1955, 1960, 1965, 1970 | 52 each | B1950 | the year in the name | 0 of 51 each | 51 each |

The median distance between the star and the labelled place is 18, 41 and 37 arcminutes in the first three. Read correctly, it is 1.5, 4.8 and 0.4 arcseconds.

The 24 FK4 stars that fit neither year miss in the 1950 file too, so there the catalogue number leads to another star. In II/197, 19 more stars lie within 2.5 arcminutes of the 1950 place, and four names lead elsewhere.

VizieR adds a J2000 position computed from the columns. We read it for all 2,153 rows of these seven tables. For 2,140 it lies within 2 arcseconds of where the label puts the star, after proper motion. Of the 2,066 rows with a SIMBAD position, none lies nearer than 38 arcseconds to its star.

We also searched the tables around the true places of Vega, Betelgeuse, Zeta Persei and Cygnus X-1, with a radius under half the shift. None of the four was found. A wider circle found each of them, 9.8, 20.1, 41.1 and 24.5 arcminutes away. The same search in the FK4 file for 1950 found Betelgeuse at once.

## Controls
- **FK4 without names.** The files for 1950 and 1975 hold the same stars. Each read at its own year, they agree for 1,532 of 1,535, with a median of 1.4 arcseconds. With 1950 for both, the median is 1,069.
- **The file for 1950** is labelled correctly, and 1,500 of its 1,524 checked stars are in place.
- **Exchanged stars.** With the SIMBAD positions shuffled inside each table, 0 of 1,862 match. In the wider test no table was called wrong after shuffling, though only 306 then kept ten names that could be tested.
- **Planted errors.** We gave 40 good tables a wrong equinox ourselves, and the test found 37. A second draw of 40 gave 38. The misses are tables with coarse positions or few good names.
- The wider test flagged a few more tables. They are not counted, because our program had paired the wrong columns or the slip could not be placed in the copy.
- 808 of the 1,073 tables fit their label for at least 80% of their rows. Most of the others list galaxies or clusters by names that do not lead to the listed object.

## Who is affected
Anyone who matches these tables by VizieR's J2000 position, or converts the columns by their names. The FK4 file for 1950 gives the same stars with the right label. In the other two tables the columns can be used as they are once the equinox is changed: 1950 for II/197 and 2000 for the radio stars.

## Limits
- The count is 1,926 because 19 stars are in two of the catalogues. For 83 rows no SIMBAD position was found by name; they are counted because the label belongs to the whole table.
- VizieR was read at two mirrors (IDIA and China-VO), which agree, and not at the main site. Cone searches were run for four stars only; the next one got an empty answer and we stopped.
- The article of II/197 could not be opened. The author's TeX tables in the archive say which year is right.
- The wider test covers tables with names that SIMBAD knows, mostly from papers up to 2001. Others with the same fault may remain.

## Related entries
On signs and coordinates in catalogue tables: [star catalogues near the equator](https://skydex.org/star-catalogue-equator-signs), [II/215](https://skydex.org/uvby-catalogue-positions) and [Michigan and ultraviolet lists](https://skydex.org/michigan-catalogue-minus-signs). None of them covers the tables here.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
