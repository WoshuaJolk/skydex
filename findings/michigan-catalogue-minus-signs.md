---
id: michigan-catalogue-minus-signs
name: "378 Stars Just South of the Galactic Plane Are Listed North of It, and 89 Others 2 to 18 Degrees Off, in Two Star Catalogues"
short_description: "A lost minus sign in the galactic coordinates of Michigan Catalogue volume 3 and of an ultraviolet extinction list"
claim: "Volume 3 of the Michigan Catalogue of HD stars (VizieR III/80) lists 378 stars that lie 0.1 to 1 degree south of the Galactic plane as lying north of it: every latitude that should read between about -0.1 and -0.98 has lost its minus sign. In the ultraviolet extinction catalogue II/114, all 89 stars with a 1950 declination between -1 and -10 degrees, Theta1 Orionis C among them, have galactic coordinates wrong by 2 to 18 degrees. VizieR serves both columns that way. Right ascension and declination are correct in both tables, so both faults can be repaired."
claim_type: audit
kind: literature-correction
batch_count: 466
uat:
  - "Astronomy databases"
  - "Catalogs"
  - "Stellar spectral types"
  - "Galactic coordinate system"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "VizieR III/80"
  - "VizieR III/51B"
  - "VizieR III/214"
  - "VizieR III/133"
  - "VizieR II/114"
  - "VizieR II/237"
summary_rows:
  - label: "Galactic latitude, III/80"
    value: "378 of 378"
    dim: "stars 0.1 to 0.98 degrees south of the plane, listed as north; none of 16,700 further south"
  - label: "Galactic coordinates, II/114"
    value: "89 of 89"
    dim: "stars between declination -1 and -10 (1950), 2 to 18 degrees off; 0 of the other 1,326"
  - label: "Other volumes of the Michigan catalogue"
    value: "0"
    dim: "of 1,433 such latitudes in volumes 2, 4 and 5: every sign is there"
  - label: "Smaller losses, not counted"
    value: "988 and 11"
    dim: "small precessions in declination (volumes 2, 3 and 5) and latitudes in II/237; in the archived files, not in VizieR's tables"
reproduce:
  command: "python3 findings/code/michigan-catalogue-minus-signs/check.py"
  files:
    - path: findings/code/michigan-catalogue-minus-signs/rows.csv
      label: "10,814 rows near the zero line, as the archived files have them, with SIMBAD positions"
    - path: findings/code/michigan-catalogue-minus-signs/rows2.csv
      label: "Rows of II/114 (declination -16 to +10) and II/237 (latitude within 2 degrees of the plane), with their own 1950 positions"
    - path: findings/code/michigan-catalogue-minus-signs/check.py
      label: "Recomputes the counts (Python standard library)"
    - path: findings/code/michigan-catalogue-minus-signs/count.py
      label: "Counts every row of the archived files against its own position (needs numpy and the six files)"
    - path: findings/code/michigan-catalogue-minus-signs/chart.csv
      label: "Listed and true galactic latitude, volume 3"
  data_inputs: "Catalogue files and documentation from the China-VO copy of the CDS archive; the VizieR tables of III/80 and II/114 from the IDIA mirror; SIMBAD (IDIA mirror). All read 2027-01-01"
credit:
  observed_by: "N. Houk and colleagues, University of Michigan"
  measured_by: "N. Houk and colleagues; files prepared with the Astronomical Data Center and the CDS"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "VizieR III/51B, III/80, III/133, III/214, II/114, II/237; SIMBAD"
  release: "As served on 2027-01-01"
  usage_rules: "Public catalogues, CDS."
known_check:
  date: "2027-01-01"
  sources:
    - "ReadMe and documentation files of the six catalogues"
    - "Skydex findings"
    - "DataCite, Crossref, arXiv and Zenodo searches"
    - "Web search"
  result: "We found no report of these two faults. The ReadMe of II/114 says that lost declination signs in the -00 zone were put back, and does not mention the galactic coordinates. The documentation of volume 3 describes the latitude column without a remark. Owen Colegrove's entry lost-minus-signs-18-star-tables describes the same kind of loss, in declinations, in 38 other tables. The main CDS site did not answer with the files, and NASA ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/michigan-catalogue-minus-signs/chart.csv", "x": "listed_latitude_deg", "y": ["true_latitude_deg"], "by": "group"}
    mode: "scatter"
    x_label: "Galactic latitude as listed (degrees)"
    y_label: "Galactic latitude from the star's position (degrees)"
    series:
      - label: "sign kept"
        style: points
        points:
          [[-1.2, -1.18], [-1.2, -1.21], [-1.1, -1.12], [-1.1, -1.05], [-1.2, -1.15], [-1.1, -1.05], [-1.2, -1.21], [-1.1, -1.11],
           [-1, -1], [-1.2, -1.15], [-1.1, -1.12], [-1.1, -1.06], [-1.1, -1.13], [-1.1, -1.1], [0.1, 0.12], [0.2, 0.23],
           [0.2, 0.16], [0.4, 0.36], [-1.1, -1.08], [0.5, 0.51], [-1, -1.01], [0.2, 0.17], [0.6, 0.61], [-1.2, -1.16],
           [0.7, 0.73], [0.2, 0.18], [-1.1, -1.1], [0.7, 0.72], [-1.2, -1.23], [0.4, 0.43], [0.3, 0.34], [-1, -1.04],
           [0.2, 0.14], [0.1, 0.11], [0.9, 0.86], [0.4, 0.43], [-1.2, -1.18], [0.9, 0.93], [0.4, 0.43], [-1.1, -1.07],
           [0.7, 0.67], [0.9, 0.93], [0.3, 0.3], [0.8, 0.76], [0.3, 0.33], [-1.1, -1.1], [0.8, 0.79], [0.2, 0.2],
           [0.2, 0.16], [-1.2, -1.24], [0.6, 0.65], [0.4, 0.4], [0.3, 0.26], [-1.2, -1.16], [0.8, 0.8], [0.7, 0.65],
           [0.3, 0.3], [0.2, 0.21], [1.1, 1.07], [1.1, 1.08], [0.4, 0.35], [0.2, 0.22], [1.1, 1.04], [0.4, 0.36],
           [0.8, 0.8], [0.2, 0.16], [0.7, 0.71], [-1.1, -1.05], [0.1, 0.11], [-1.1, -1.12], [0.8, 0.8], [1, 0.97],
           [0.3, 0.27], [1.1, 1.06], [0.5, 0.51], [0.4, 0.44], [0.8, 0.84], [0.3, 0.25], [-1.2, -1.21], [1.1, 1.08],
           [0.5, 0.5], [0.2, 0.18], [0.7, 0.68], [0.8, 0.78], [0.9, 0.9], [0.6, 0.58], [1.1, 1.14], [-1.1, -1.11],
           [0.2, 0.23], [0.5, 0.53], [-1, -1.03], [0.7, 0.71], [0.2, 0.22], [0.4, 0.35], [0.4, 0.39], [1, 1.04],
           [1, 0.98], [0.6, 0.62], [0.2, 0.22], [-1.1, -1.12], [0.4, 0.41], [0.5, 0.46], [1.2, 1.23], [0.9, 0.9],
           [1.1, 1.13], [0.4, 0.39], [1.2, 1.17], [1, 0.96], [0.5, 0.51], [0.4, 0.44], [0.7, 0.74], [0.3, 0.33],
           [1, 0.99], [0.9, 0.87], [0.8, 0.82], [0.2, 0.18], [0.9, 0.88], [0.9, 0.87], [1, 1.04], [0.8, 0.83],
           [-1.2, -1.19], [0.6, 0.57], [1.2, 1.22], [0.2, 0.19], [0.5, 0.46], [0.9, 0.94], [0.8, 0.82], [0.8, 0.77],
           [0.4, 0.4], [0.1, 0.14], [1.1, 1.14], [1, 1.02], [1.2, 1.16], [0.8, 0.82], [1, 0.99], [1.1, 1.13],
           [0.9, 0.9], [0.9, 0.85], [-1, -1.04], [1.2, 1.16], [1.1, 1.14], [0.5, 0.54], [1, 1], [0.8, 0.79],
           [0.3, 0.26], [-1.1, -1.1], [1, 1], [0.7, 0.71], [-1.1, -1.06], [0.7, 0.74], [1, 1], [0.6, 0.57],
           [0.6, 0.64], [0.2, 0.23], [0.2, 0.16], [0.7, 0.67], [0.6, 0.63], [0.5, 0.48], [0.3, 0.27], [1, 1],
           [0.6, 0.58], [1, 1.02], [1.2, 1.16], [1.1, 1.07], [0.9, 0.9], [1, 1], [1.2, 1.22], [0.8, 0.78],
           [0.8, 0.77], [0.7, 0.73], [1, 1.02], [1.1, 1.1], [1.1, 1.04], [-1.1, -1.08], [1.2, 1.14], [0.3, 0.33],
           [0.2, 0.18], [-1.2, -1.19], [0.2, 0.23], [0.6, 0.64], [0.5, 0.5], [0.7, 0.72], [0.9, 0.86], [0.3, 0.29],
           [-1.2, -1.19], [0.9, 0.91], [-1.1, -1.05], [-1.2, -1.2], [-1.1, -1.13], [1.2, 1.18], [0.7, 0.74], [-1.1, -1.12],
           [-1.1, -1.09], [0.6, 0.6], [-1.1, -1.12], [0.5, 0.48], [1.2, 1.19], [1.2, 1.17], [-1, -1], [-1, -1.01],
           [-1, -1.03], [-1, -1], [-1.2, -1.18], [0.6, 0.55], [-1.2, -1.18], [1.2, 1.21], [0.7, 0.67], [-1.2, -1.2],
           [0.3, 0.31], [0.6, 0.55], [0.2, 0.24], [0.8, 0.76], [0.2, 0.21], [-1.2, -1.18], [0.2, 0.22], [-1.1, -1.05],
           [1.1, 1.12], [0.1, 0.12], [-1.2, -1.18], [0.9, 0.9], [0.5, 0.53], [1.1, 1.08], [1.1, 1.13], [1, 1.01],
           [0.1, 0.14], [0.5, 0.47], [0.6, 0.57], [0.5, 0.45], [0.3, 0.32], [0.3, 0.31], [0.3, 0.34], [-1, -1.01],
           [0.5, 0.45], [1.2, 1.16], [0.5, 0.49], [0.4, 0.4], [1.2, 1.23], [0.6, 0.59], [-1.1, -1.14], [-1.1, -1.07],
           [1, 0.96], [-1.2, -1.15], [1, 0.95], [1, 0.97], [0.8, 0.84], [0.2, 0.23], [1, 1], [1.1, 1.06],
           [1.1, 1.13], [0.5, 0.54], [0.2, 0.23], [0.3, 0.25], [0.9, 0.92], [1.1, 1.09], [1.1, 1.11], [0.2, 0.22],
           [0.3, 0.26], [0.4, 0.35], [1.1, 1.08], [0.2, 0.17], [0.4, 0.36], [1, 1.03], [0.7, 0.67], [1, 0.98],
           [0.8, 0.76], [1.1, 1.11], [0.5, 0.47], [0.7, 0.74], [1.1, 1.05], [1.2, 1.18], [0.9, 0.93], [0.8, 0.79],
           [0.1, 0.13], [1.1, 1.13], [0.3, 0.3], [1.1, 1.08], [0.8, 0.75], [0.5, 0.49], [0.4, 0.4], [0.3, 0.31],
           [0.6, 0.6], [0.3, 0.32], [0.3, 0.31], [0.5, 0.51], [1.2, 1.22], [1.2, 1.23], [0.8, 0.8], [0.5, 0.53],
           [0.7, 0.68], [1.1, 1.11], [1, 1.03], [0.9, 0.91], [0.8, 0.83], [0.7, 0.7], [0.8, 0.8], [1, 1.04],
           [1.1, 1.09], [0.8, 0.82], [1.1, 1.14], [1, 1.01], [0.9, 0.91], [1.2, 1.17], [1.1, 1.1], [0.9, 0.9],
           [1.1, 1.07], [1.2, 1.15], [0.7, 0.68], [0.7, 0.72], [0.9, 0.89], [1.1, 1.07], [1.1, 1.05], [0.5, 0.54],
           [1, 1], [1.2, 1.17], [0.2, 0.15], [1, 1], [0.5, 0.53], [0.8, 0.79], [1.1, 1.06], [0.7, 0.74],
           [0.8, 0.75], [0.9, 0.85], [1.1, 1.08], [0.9, 0.9], [0.8, 0.74], [0.7, 0.65], [1.1, 1.06], [1, 0.95],
           [0.7, 0.74], [1.1, 1.1], [1, 0.99], [0.5, 0.52], [0.3, 0.28], [1.2, 1.24], [1, 0.99], [0.3, 0.27],
           [0.8, 0.76], [0.2, 0.17], [0.7, 0.65], [1.1, 1.07], [0.1, 0.12], [1.2, 1.24], [0.8, 0.78], [0.6, 0.55],
           [0.6, 0.59], [1.1, 1.06], [0.6, 0.61], [0.3, 0.33], [0.7, 0.67], [0.1, 0.13], [0.6, 0.55], [0.3, 0.28],
           [1.2, 1.24], [0.2, 0.15], [0.2, 0.19], [-1, -1.01], [1, 0.96], [0.4, 0.38], [-1.1, -1.05], [-1, -1.04],
           [-1.1, -1.13], [0.4, 0.38], [0.3, 0.34], [-1.2, -1.16], [-1.1, -1.13], [-1.2, -1.16], [0.9, 0.85], [0.9, 0.9],
           [-1.2, -1.18], [0.7, 0.7], [0.2, 0.17], [0.5, 0.48], [0.2, 0.16], [-1, -1.03], [-1.1, -1.12], [0.7, 0.66],
           [0.7, 0.74], [-1, -1.03], [0.6, 0.59], [0.3, 0.28], [-1, -1.04], [0.7, 0.65], [-1.2, -1.18], [1.2, 1.21],
           [-1, -1], [0.5, 0.55], [-1.2, -1.23], [0.9, 0.94], [-1.2, -1.16], [-1.1, -1.13], [0.7, 0.66], [1.2, 1.16],
           [0.6, 0.56], [0.8, 0.83], [0.7, 0.68], [0.6, 0.62], [0.8, 0.77], [1.2, 1.15], [0.3, 0.33], [-1.1, -1.08],
           [0.5, 0.45], [-1, -1.03], [0.6, 0.62], [0.8, 0.77], [0.9, 0.84], [-1.2, -1.17], [1, 0.95], [0.6, 0.56],
           [0.8, 0.82], [0.3, 0.33], [1, 0.94], [0.2, 0.24], [1.2, 1.14], [1.1, 1.09], [0.2, 0.19], [1.1, 1.05],
           [0.2, 0.17], [-1.1, -1.14], [0.2, 0.24], [0.8, 0.78], [1, 0.97], [1.2, 1.2], [0.6, 0.6], [0.4, 0.39],
           [1.1, 1.13], [0.9, 0.94], [1.1, 1.07], [0.8, 0.75], [0.7, 0.65], [0.2, 0.16], [-1, -1], [0.1, 0.14],
           [0.7, 0.66], [1.1, 1.11], [1.1, 1.1], [0.1, 0.13], [0.7, 0.69], [1, 0.98], [0.4, 0.34], [0.4, 0.44],
           [0.3, 0.28], [0.8, 0.74], [-1.2, -1.23], [-1.1, -1.04], [0.6, 0.59], [0.3, 0.34], [0.3, 0.34], [0.9, 0.88],
           [0.2, 0.2], [1.1, 1.07], [0.8, 0.84], [0.4, 0.39], [0.8, 0.83], [1.1, 1.14], [-1.1, -1.14], [0.1, 0.13],
           [0.6, 0.63], [0.2, 0.16], [0.9, 0.85], [0.6, 0.6], [0.9, 0.92], [-1.1, -1.15], [-1.2, -1.18], [-1.2, -1.23],
           [0.3, 0.3], [-1.1, -1.07], [1, 0.98], [0.2, 0.21], [0.1, 0.11], [-1.1, -1.06], [-1.2, -1.2], [0.5, 0.53],
           [-1.2, -1.24], [0.9, 0.91], [0.2, 0.16], [0.6, 0.6], [0.3, 0.33], [0.7, 0.68], [0.9, 0.9], [1.1, 1.09],
           [0.1, 0.14], [1, 0.99], [1, 1.03], [0.6, 0.58], [1.1, 1.05], [0.9, 0.86], [0.5, 0.45], [-1.1, -1.08],
           [-1.1, -1.08], [0.5, 0.51], [0.3, 0.28], [-1.1, -1.05], [0.5, 0.47], [0.3, 0.34], [0.3, 0.27], [1.2, 1.18],
           [0.9, 0.85], [0.4, 0.37], [1, 0.95], [0.6, 0.61], [0.5, 0.52], [1.2, 1.18], [1.1, 1.05], [0.1, 0.13],
           [0.7, 0.7], [0.2, 0.21], [1, 0.98], [0.7, 0.67], [-1.2, -1.23], [0.5, 0.48], [-1.5, -1.48], [-1.8, -1.79],
           [-1.8, -1.79], [-1.9, -1.89], [0.4, 0.35], [0.3, 0.25], [0.5, 0.46], [-1.1, -1.12], [-1.8, -1.84], [-1.8, -1.8],
           [-1.9, -1.88], [-1.6, -1.61], [0.3, 0.31], [-1.8, -1.8], [-2, -1.99], [-1, -1.01], [-1.6, -1.57], [0.2, 0.17],
           [-1, -1.01], [-1.2, -1.16], [-1.4, -1.35], [-1.6, -1.6], [-1.9, -1.94], [-1.7, -1.65], [-1.9, -1.92], [-1.4, -1.37],
           [-1, -1.01], [-1.5, -1.47], [-1.6, -1.56], [-1.4, -1.41], [-1.6, -1.64], [-1.7, -1.7], [-1.8, -1.84], [-1.2, -1.22],
           [-1.7, -1.67], [-1.9, -1.87], [-1.5, -1.53], [-1.3, -1.3], [-1.5, -1.49], [-1.9, -1.85], [-1.7, -1.65], [-1.2, -1.23],
           [-1.7, -1.74], [-1.8, -1.83], [-1.9, -1.88], [-1.7, -1.7], [-2, -2], [-1.6, -1.57], [-1.6, -1.61], [-2, -1.96],
           [-1.6, -1.64], [-1.6, -1.61], [-1, -1], [-1.7, -1.74], [-2, -2], [-1.4, -1.44], [-1.7, -1.74], [-1.7, -1.65],
           [-1.6, -1.63], [-1.3, -1.33], [-1.4, -1.42], [-1.5, -1.5], [-1.7, -1.71], [-1.5, -1.46], [-1.5, -1.5], [-1.6, -1.55],
           [-1.7, -1.65], [-1.7, -1.67], [-1.9, -1.9], [-1.7, -1.73], [-1.8, -1.8], [-1.9, -1.94]]
      - label: "sign lost"
        style: points
        points:
          [[0.9, -0.93], [1, -0.94], [0.8, -0.76], [0.7, -0.7], [0.7, -0.69], [0.7, -0.67], [0.7, -0.7], [0.7, -0.69],
           [1, -0.95], [1, -0.97], [0.5, -0.51], [0.8, -0.81], [0.4, -0.34], [0.6, -0.6], [0.7, -0.68], [0.6, -0.64],
           [0.4, -0.42], [0.8, -0.81], [0.3, -0.34], [0.5, -0.53], [0.3, -0.3], [1, -0.95], [0.1, -0.14], [0.3, -0.26],
           [0.9, -0.9], [0.5, -0.45], [0.5, -0.52], [0.7, -0.72], [0.8, -0.81], [0.1, -0.11], [0.8, -0.81], [0.3, -0.32],
           [0.9, -0.92], [0.6, -0.61], [0.5, -0.5], [0.5, -0.49], [0.2, -0.2], [0.2, -0.18], [0.2, -0.19], [0.2, -0.23],
           [0.2, -0.15], [0.9, -0.9], [0.2, -0.14], [0.3, -0.31], [0.7, -0.65], [0.4, -0.36], [0.7, -0.74], [0.4, -0.43],
           [0.7, -0.74], [1, -0.97], [0.3, -0.29], [0.4, -0.39], [0.5, -0.54], [0.6, -0.55], [0.2, -0.23], [0.9, -0.85],
           [0.2, -0.17], [0.2, -0.19], [0.1, -0.1], [0.9, -0.87], [0.5, -0.53], [0.1, -0.12], [0.1, -0.12], [0.2, -0.2],
           [0.4, -0.36], [0.4, -0.44], [0.4, -0.43], [1, -0.95], [0.3, -0.33], [0.3, -0.29], [0.6, -0.58], [0.4, -0.41],
           [0.3, -0.25], [0.9, -0.86], [0.2, -0.2], [0.9, -0.93], [0.9, -0.93], [0.3, -0.26], [0.4, -0.37], [0.8, -0.82],
           [0.2, -0.2], [0.5, -0.46], [0.5, -0.47], [0.4, -0.4], [0.2, -0.23], [0.7, -0.65], [0.8, -0.76], [0.4, -0.43],
           [0.4, -0.41], [0.6, -0.62], [0.8, -0.76], [0.3, -0.3], [0.3, -0.25], [1, -0.96], [0.4, -0.36], [0.4, -0.41],
           [0.5, -0.5], [0.6, -0.64], [0.3, -0.25], [0.5, -0.49], [0.8, -0.84], [0.6, -0.55], [0.7, -0.72], [0.7, -0.74],
           [0.4, -0.37], [0.4, -0.4], [0.6, -0.62], [0.3, -0.28], [0.4, -0.41], [0.8, -0.83], [0.6, -0.57], [0.7, -0.71],
           [0.2, -0.18], [0.7, -0.7], [0.8, -0.79], [0.3, -0.3], [0.2, -0.16], [0.4, -0.38], [0.7, -0.69], [0.6, -0.6],
           [0.9, -0.85], [0.8, -0.78], [0.9, -0.91], [0.9, -0.9], [0.3, -0.3], [0.2, -0.19], [0.8, -0.76], [0.4, -0.42],
           [0.2, -0.23], [0.4, -0.35], [0.2, -0.18], [0.4, -0.39], [0.9, -0.92], [0.8, -0.82], [0.8, -0.77], [0.7, -0.69],
           [1, -0.96], [0.9, -0.91], [1, -0.98], [0.2, -0.26], [0.6, -0.57], [0.7, -0.66], [0.2, -0.19], [0.5, -0.53],
           [1, -0.96], [0.6, -0.57], [0.8, -0.84], [0.2, -0.16], [0.4, -0.4], [0.1, -0.11], [0.5, -0.49], [1, -0.96],
           [0.8, -0.83], [0.5, -0.48], [0.7, -0.69], [0.8, -0.82], [0.7, -0.69], [0.9, -0.85], [0.5, -0.51], [0.3, -0.3],
           [0.4, -0.43], [0.4, -0.38], [0.5, -0.52], [0.2, -0.2], [0.2, -0.24], [0.7, -0.72], [0.6, -0.54], [0.9, -0.87],
           [0.2, -0.23], [0.9, -0.91], [0.2, -0.22], [0.5, -0.46], [0.6, -0.64], [0.9, -0.94], [0.9, -0.88], [0.4, -0.42],
           [0.7, -0.65], [0.5, -0.51], [0.2, -0.16], [0.4, -0.36], [0.8, -0.83], [0.4, -0.44], [0.4, -0.36], [0.9, -0.92],
           [0.8, -0.78], [0.9, -0.88], [0.3, -0.34], [0.4, -0.41], [0.7, -0.68], [0.6, -0.59], [0.6, -0.57], [0.6, -0.61],
           [0.7, -0.65], [0.7, -0.65], [0.9, -0.89], [0.9, -0.93], [0.5, -0.47], [0.5, -0.54], [0.5, -0.54], [0.7, -0.65],
           [0.9, -0.9], [0.7, -0.68], [0.8, -0.82], [0.9, -0.87], [0.2, -0.17], [0.8, -0.84], [0.2, -0.2], [0.7, -0.73],
           [0.9, -0.87], [0.7, -0.66], [0.9, -0.87], [0.7, -0.7], [0.4, -0.36], [0.5, -0.52], [0.5, -0.48], [0.2, -0.15],
           [0.2, -0.24], [0.1, -0.12], [0.6, -0.62], [0.4, -0.37], [0.2, -0.22], [0.7, -0.68], [0.4, -0.39], [0.1, -0.11],
           [0.4, -0.35], [0.8, -0.81], [0.3, -0.27], [0.7, -0.7], [0.2, -0.24], [0.8, -0.83], [0.4, -0.38], [0.7, -0.65],
           [0.5, -0.47], [0.4, -0.38], [0.7, -0.7], [0.3, -0.26], [0.7, -0.69], [0.3, -0.3], [0.4, -0.39], [0.4, -0.38],
           [0.9, -0.9], [0.9, -0.94], [0.6, -0.6], [1, -0.98], [0.3, -0.28], [0.9, -0.86], [1, -0.97], [0.9, -0.94],
           [0.3, -0.34], [0.3, -0.26], [0.8, -0.79], [0.8, -0.79], [0.7, -0.73], [0.5, -0.51], [0.5, -0.52], [0.5, -0.46],
           [0.3, -0.3], [0.8, -0.81], [0.5, -0.5], [0.1, -0.12], [0.4, -0.37], [0.5, -0.53], [0.8, -0.82], [0.8, -0.75],
           [0.1, -0.14], [0.9, -0.94], [0.8, -0.76], [0.8, -0.81], [0.9, -0.92], [0.9, -0.87], [0.4, -0.37], [0.1, -0.13],
           [0.8, -0.75], [0.8, -0.82], [1, -0.97], [0.2, -0.22], [0.3, -0.29], [0.3, -0.29], [0.3, -0.28], [0.5, -0.47],
           [0.3, -0.25], [0.9, -0.91], [0.3, -0.25], [0.7, -0.69], [0.4, -0.4], [0.6, -0.63], [0.4, -0.41], [0.2, -0.2],
           [0.5, -0.54], [0.5, -0.52], [0.5, -0.56], [0.2, -0.17], [0.9, -0.95], [0.7, -0.72], [0.6, -0.63], [0.9, -0.85],
           [0.6, -0.62], [0.3, -0.3], [0.1, -0.11], [0.2, -0.19], [0.2, -0.22], [0.1, -0.15], [0.5, -0.46], [0.7, -0.74],
           [0.3, -0.3], [0.6, -0.64], [0.6, -0.55], [0.9, -0.9], [0.6, -0.61], [0.9, -0.87], [0.1, -0.12], [0.5, -0.52],
           [0.6, -0.6], [0.7, -0.68], [0.7, -0.69], [0.7, -0.66], [0.8, -0.76], [0.6, -0.58], [0.8, -0.82], [0.7, -0.69],
           [0.8, -0.75], [0.8, -0.79], [0.6, -0.58], [0.7, -0.74], [0.8, -0.79], [0.7, -0.67], [0.8, -0.78], [0.9, -0.87],
           [0.8, -0.79], [0.9, -0.87], [0.9, -0.85], [0.9, -0.94], [0.4, -0.37], [0.9, -0.94], [0.4, -0.38], [0.6, -0.59],
           [0.2, -0.16], [0.4, -0.38], [1, -0.97], [0.3, -0.26], [0.9, -0.94], [0.3, -0.28], [0.2, -0.21], [0.6, -0.56],
           [0.4, -0.41], [0.3, -0.34], [0.6, -0.57], [0.4, -0.43], [0.5, -0.48], [0.4, -0.43], [0.2, -0.18], [0.2, -0.17],
           [0.1, -0.14], [0.8, -0.75], [0.4, -0.39], [0.8, -0.84], [0.3, -0.25], [0.9, -0.92], [1, -0.97], [0.4, -0.4],
           [0.5, -0.5], [0.2, -0.24], [0.7, -0.75], [0.9, -0.88], [0.2, -0.24], [0.5, -0.47], [0.2, -0.17], [0.5, -0.46],
           [0.3, -0.32], [0.4, -0.37], [0.8, -0.77], [0.7, -0.65], [0.3, -0.28], [0.5, -0.5], [0.5, -0.46], [0.9, -0.87],
           [0.9, -0.94], [0.7, -0.71]]
---

## Plain-language summary
Galactic latitude says how far a star is from the plane of the Milky Way: plus for north, minus for south. In volume 3 of the Michigan Catalogue, 378 stars just south of the plane have lost the minus and are listed just north of it. In a list of stars with measured ultraviolet extinction, a lost sign has moved 89 stars, many of them in Orion, by 2 to 18 degrees in galactic coordinates. The ordinary positions of all these stars are right, so the numbers are easy to repair.

## Methods
We looked through 2,422 signed columns in the files of about 580 catalogues for an empty stretch just below zero. In III/80 the latitude column has 385 rows from -1.9 to -1.0 degrees and none from -0.9 to -0.1.

We then computed the galactic coordinates of every row of both catalogues from its own right ascension and declination (count.py, which needs the archived files). The script check.py repeats this offline for the rows near the plane, with SIMBAD positions, and gives the same 378 and 89. A latitude counts when it agrees with the star's in size (to 0.08 degrees) but not in sign, and the star is more than 0.1 degrees from the plane.

## Results
**III/80, Michigan Catalogue volume 3.** Of 30,314 stars, 380 lie between 0.1 and 1 degree south of the plane. 378 are listed as north, 0.2 to 2 degrees from where they are. The other two lie at -0.995 and -0.997 and are listed as -1.0, while 16 stars between -0.94 and -0.98 are listed as +1.0. This is what happens if a program takes the sign from the whole-number part, which is 0, and rounds afterwards. We did not see that program.

**II/114, ultraviolet extinction of 1,415 stars.** Each row has a 1950 position and galactic coordinates, which should agree. They do not for 89 stars, and these are all the stars with a declination from -1 to -10 degrees. Taking the degrees as positive and the minutes as negative gives the listed values for all 89. Theta1 Orionis C (HD 37022) is listed at longitude 199.8, latitude -14.6; its position in the same row gives 209.0, -19.4. Half of the 89 are 10 degrees off or more.

Both faults are in the archived files, and the VizieR tables repeat them without change. We did not see the printed catalogues, so we cannot say where the signs were lost.

**Two smaller losses, not counted.**
- Volumes 2, 3 and 5 (III/51B, III/80, III/214) list the precession in declination with the wrong sign for all 988 stars where it is between -8 and -60 arcsec per century. The error is at most 2 arcmin after a century, and only the files have this column. Volume 4 (III/133) has the signs.
- In the colour catalogue II/237, 11 latitudes lack the sign and 163 keep it. They belong to stars of volume 3 and may come from there. VizieR's table leaves this column out.

## Controls
- In III/80 none of 13,175 northern stars is listed as south, and none of the 16,700 stars compared that lie more than a degree south has lost its sign.
- Volumes 2, 4 and 5, with nearly the same layout, have the sign in all 1,433 latitudes between -0.1 and -1.
- If each of the 378 is given the latitude of a random star of the volume, about one matches by chance. For the 89, with positions exchanged, one or two match.
- In II/114 none of the 693 northern stars, the 8 stars in the -0 zone or the 625 stars south of -10 is off.

## Who is affected
- **Selections by latitude.** Asking VizieR's III/80 for latitudes between -0.9 and -0.1 returns no star. Counts north and south of the plane, and heights above it, are wrong for this strip.
- **Extinction maps and selections by region from II/114.** Its 49 affected stars in and around Orion are listed 2 to 16 degrees from where they are. The distances and extinctions are not touched.

Searches by position or HD number are not affected, and neither are the spectral types. To repair a row, compute the galactic coordinates from its right ascension and declination.

## Limits
- Stars within 0.1 degrees of the plane were not judged.
- The files were read at the China-VO copy of the archive and the tables at the IDIA mirror of VizieR, both on 2027-01-01. Five other VizieR addresses and the main CDS archive gave no table or file.
- The count is 466, not 467: HD 162236 is already in our entry on [SIMBAD measurement tables](https://skydex.org/simbad-measurement-table-faults), for another reason.

## Related entries
Owen Colegrove described the same kind of loss before us, in the declinations of [38 star tables](https://skydex.org/lost-minus-signs-18-star-tables), and explains clearly how a "-0" loses its sign. His 38 tables do not include the ones here. Ours on declinations: [three star catalogues](https://skydex.org/star-catalogue-equator-signs), [II/215](https://skydex.org/uvby-catalogue-positions) and [III/244](https://skydex.org/vsini-catalogue-declination-signs).

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
