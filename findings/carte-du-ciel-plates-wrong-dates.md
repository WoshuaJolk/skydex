---
id: carte-du-ciel-plates-wrong-dates
name: "Ten plates of the Carte du Ciel listed under a wrong date"
batch_count: 10
short_description: "Moving stars show that ten photographs of the first great sky survey are listed under a wrong date, one by 22 years"
claim: "Ten plates of the Astrographic Catalogue (Carte du Ciel, 1891 to 1950) are listed 3 to 22 years off: five in AC 2000.2, the version in general use, and seven in the plate-by-plate files of Roeser (1990), two of them in both. The motions of the stars give the right dates to about a year. Three of the five wrong dates in AC 2000.2 show in the star catalogue Tycho-2 as well: the stars of these fields move 4 to 9% too fast or too slowly there."
claim_type: correction
kind: correction
hunt: misdated-historical-images
uat:
  - Sky surveys
  - Photographic astrometry
  - Proper motions
  - Astronomy databases
moving: false
discoverer: "Maxime Alay-Eddine (@tarraschk)"
discovered_date: "2026-12-30"
status: candidate
viewer: data-plot
identifiers:
  - "AC 2000.2 (VizieR I/275)"
  - "Astrographic Catalogue, zones -2 to +31 (VizieR I/154)"
  - "Astrographic Catalogue, Strasbourg version (VizieR I/21A, I/22A)"
  - "Tycho-2 (VizieR I/259)"
  - "Tycho Reference Catalogue (VizieR I/250)"
summary_rows:
  - label: Wrong in AC 2000.2
    value: "5 plates"
    dim: "Tacubaya 1905.573, Uccle 1946.575 and 1948.926, Bordeaux 1917.595 and 1912.811"
  - label: Wrong in Roeser's files
    value: "7 plates"
    dim: "of 6,227 tested one by one, with a typical uncertainty of 0.8 years; for five of them AC 2000.2 has the right date"
  - label: Control
    value: "none beyond 4.9 times the uncertainty"
    dim: "among 5,653 plates of Roeser and 11,021 of AC 2000.2 with 100 stars or more, when the motions of the stars are turned by 90 degrees; the ten cases reach 5.8 to 18"
  - label: Checked by a second AI agent
    value: "10 of 10"
    dim: "dated again from the raw files with programs of its own: all wrong, by 6 to 22 times the uncertainty"
  - label: Seen in Tycho-2
    value: "-9%, +5%, +4%"
    dim: "motions in the fields of the plates listed under 1905, 1917 and 1946; two thirds of 400 other fields are within 0.8%"
reproduce:
  command: "python3 findings/code/carte-du-ciel-plates-wrong-dates/verify.py"
  files:
    - path: findings/code/carte-du-ciel-plates-wrong-dates/chart.csv
      label: The numbers in the chart
    - path: findings/code/carte-du-ciel-plates-wrong-dates/wrong_dates.csv
      label: "The ten plates: dates in each version, date from the stars, effect on Tycho-2, plates nearby"
    - path: findings/code/carte-du-ciel-plates-wrong-dates/stars.csv
      label: The stars of the ten plates, for a check by hand
    - path: findings/code/carte-du-ciel-plates-wrong-dates/RULES.md
      label: Rules of the test, when they were made, and how to read the tables
    - path: findings/code/carte-du-ciel-plates-wrong-dates/verify.py
      label: Recounts the numbers of this entry and dates the ten plates again with a simpler fit
    - path: findings/code/carte-du-ciel-plates-wrong-dates/moscow.csv
      label: Whether the typing of the volumes in Moscow has the ten wrong dates
    - path: findings/code/carte-du-ciel-plates-wrong-dates/moscow_stars.csv
      label: The stars behind that table
    - path: findings/code/carte-du-ciel-plates-wrong-dates/printed.csv
      label: Five other plates looked up in the printed volumes
    - path: findings/code/carte-du-ciel-plates-wrong-dates/differences.csv
      label: The 179 plates for which AC 2000.2 and Roeser's files give different dates
    - path: findings/code/carte-du-ciel-plates-wrong-dates/plates_roeser.csv
      label: Result for each plate of the zones -2 to +31
    - path: findings/code/carte-du-ciel-plates-wrong-dates/plates_ac2000_north.csv
      label: Result for the plates of AC 2000.2, northern sky
    - path: findings/code/carte-du-ciel-plates-wrong-dates/plates_ac2000_south.csv
      label: Result for the plates of AC 2000.2, southern sky
    - path: findings/code/carte-du-ciel-plates-wrong-dates/controls.csv
      label: What the control finds
    - path: findings/code/carte-du-ciel-plates-wrong-dates/fetch.py
      label: Step 1, downloads the catalogues
    - path: findings/code/carte-du-ciel-plates-wrong-dates/stars.py
      label: Step 2, reads them and finds the stars in Gaia
    - path: findings/code/carte-du-ciel-plates-wrong-dates/dates.py
      label: Step 3, dates every plate, with the control
    - path: findings/code/carte-du-ciel-plates-wrong-dates/tables.py
      label: Step 4, the wrong dates, Tycho-2, tables
    - path: findings/code/carte-du-ciel-plates-wrong-dates/moscow.py
      label: Step 5, the typing in Moscow
  data_inputs: "VizieR I/275, I/154, I/21A, I/22A, I/259 and I/250 (mirror at the Center for Astrophysics); Gaia DR3 brighter than magnitude 13 (GAVO data centre); printed volumes at the Internet Archive; read 2026-12-29 and 30"
credit:
  observed_by: "The observatories of the Carte du Ciel: Tacubaya, Uccle, Bordeaux, Toulouse, Paris, Algiers, Oxford and others"
  measured_by: "Claude (Anthropic AI agent), directed by the discoverer"
  found_by: "Claude (Anthropic AI agent) for Maxime Alay-Eddine"
data:
  survey: "Astrographic Catalogue / Carte du Ciel"
  release: "AC 2000.2 (Urban et al. 2001), Astrographic Catalogue, zones -2 to +31 (Roeser 1990; Lacroute and Valbousquet 1974 to 1981), as served by VizieR"
  usage_rules: "VizieR catalogues: cite the authors and VizieR (CDS). Gaia: ESA/Gaia/DPAC. Tables CC BY 4.0, code MIT."
known_check:
  date: "2026-12-30"
  sources:
    - "Introduction of AC 2000.2 (VizieR I/275): suspects two dates of the Oxford zone +32 and +33 and names none of the ten; its notes on Paris, Bordeaux and Toulouse mention corrections made at Roeser's institute in 1991"
    - "Notes of VizieR I/154, I/21A, I/22A and I/247: no word on wrong dates. AC 2000 of 1997 (I/247) has the same five wrong dates as AC 2000.2"
    - "Papers on the typing in Moscow (Nesterov et al. 1998, Kuzmin et al. 1999): lists of errors were worked in and misprinted places of stars searched for; nothing on dates"
    - "Skydex index of 30 December: all entries of this hunt and all that use the Astrographic Catalogue"
    - "arXiv, OpenAlex and web searches for errors of plate dates in the Astrographic Catalogue"
  result: "That dates of the Astrographic Catalogue can be misprinted is known; its editors suspect two (the stars support one of these, 1918.906, as it stands). Three of the five errors that only Roeser's files have may have been known at his institute by 1991, because AC 2000.2 used corrections from there. Several groups have compared parts of the catalogue with modern positions to derive motions of stars. We found no test of the dates of all plates and no mention of these ten. Nearest on Skydex: bright-stars-gone-since-1900 (looks for vanished stars in AC 2000.2; takes the dates as they are). NASA ADS was not searched."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/carte-du-ciel-plates-wrong-dates/chart.csv", "x": "listed_date", "y": ["right", "wrong_in_ac2000", "wrong_in_roeser_only"]}
    mode: "scatter"
    x_label: "Date in the catalogue (year)"
    y_label: "Date from the stars minus date in the catalogue (years)"
    series:
      - label: "Right (every seventh plate, zones -2 to +31)"
        style: points
        points:
          [[1897.99, 1.46], [1891.88, 0.96], [1891.88, 1.43], [1896.96, 0.21], [1891.88, 1.82], [1899.97, 1.37], [1892.14, 2.56], [1892.14, 2.91],
           [1892.16, 0.02], [1896.12, 0.02], [1897.19, 0.84], [1897.21, 0.55], [1894.3, -0.21], [1894.31, -0.84], [1897.44, 0.51], [1895.55, 0.19],
           [1895.55, -0.16], [1896.77, -0.68], [1896.73, 0.75], [1896.76, 0.23], [1891.84, -1.02], [1891.9, 0.03], [1899.03, -1.35], [1899.06, 0.1],
           [1901.11, 0.52], [1891, 0.39], [1894.03, 0.26], [1896.01, -0.71], [1901.21, -0.47], [1897.1, 0.63], [1892.21, -1.44], [1896.19, -0.63],
           [1894.3, -0.23], [1894.28, -0.36], [1894.31, -0.98], [1895.38, 0.42], [1892.47, -0.43], [1895.42, 1.12], [1895.46, -1.1], [1896.65, -0.38],
           [1896.65, -0.55], [1896.77, 1.3], [1902.79, 0.63], [1902.8, -0.06], [1902.91, -0.92], [1893.89, 0.39], [1896.96, -1.18], [1896.99, -0.22],
           [1891.92, -0.59], [1894.02, -0.56], [1892.09, -1.71], [1900.18, 0.94], [1896.1, 0.13], [1892.13, -0.49], [1902.21, 0.36], [1892.26, 0.95],
           [1897.19, -0.22], [1897.2, -1.4], [1892.28, -0.48], [1894.4, -0.77], [1894.41, -1.11], [1892.48, 0.46], [1908.56, -0.51], [1901.48, -0.88],
           [1892.53, 0.7], [1901.75, -0.02], [1896.77, -0.83], [1896.77, 0.44], [1896.79, -0.23], [1908.83, -0.99], [1908.86, 0.68], [1908.86, 1.15],
           [1908.97, 0], [1908.97, 0.08], [1909.04, 1.24], [1909.04, 0.31], [1909.08, 0.5], [1909.08, -1.33], [1909.15, 0.01], [1909.21, 0.58],
           [1909.21, 0.37], [1909.23, 0.27], [1909.36, 0.02], [1909.36, 1.46], [1909.42, 0.41], [1909.41, 0.59], [1909.45, 0.58], [1909.48, 0.03],
           [1909.48, 0.86], [1909.49, 0.23], [1909.56, 0.62], [1909.64, -0.34], [1909.65, 0.23], [1909.86, 0.09], [1909.88, 0.26], [1909.89, -0.11],
           [1909.93, 1.02], [1909.99, -0.3], [1909.99, 0.21], [1910.03, -0.03], [1910.01, 0.89], [1910.01, 0.49], [1910.03, 0.37], [1909.16, 0.09],
           [1909.19, 0.01], [1909.23, 1.28], [1909.23, 1.07], [1909.36, -0.03], [1909.28, -0.1], [1909.4, -0.7], [1909.42, -0.19], [1909.44, 0.76],
           [1909.5, 0.22], [1909.5, -0.52], [1909.51, 0.27], [1909.55, -0.12], [1909.57, 0.99], [1909.74, 0.25], [1909.74, -0.02], [1909.88, -0.29],
           [1909.88, -0.26], [1909.91, -0.3], [1909.92, 0.69], [1909.91, 0.39], [1910.03, 0.6], [1910.04, -0.65], [1910.04, -0.91], [1910.19, 0.14],
           [1910.16, -0.61], [1910.19, 0.62], [1910.27, -0.27], [1910.29, -0.44], [1910.33, 0.09], [1910.35, 0.1], [1910.3, 0.16], [1910.35, 1.69],
           [1910.45, 0.63], [1910.43, -0.53], [1910.45, 0.35], [1910.48, 0.35], [1910.73, 0.75], [1910.75, 0.08], [1910.8, -0.81], [1910.72, -0.8],
           [1910.8, -0.97], [1911.89, -0.27], [1910.89, -0.2], [1910.86, 1.32], [1910.86, 1.86], [1911.08, -0.61], [1911.07, -0.55], [1911.07, 0.35],
           [1910.14, 0.19], [1910.15, 0.75], [1910.19, 0.89], [1910.2, -0.52], [1910.2, 0.55], [1910.2, 0.18], [1910.3, 0.44], [1910.34, 0.38],
           [1910.45, -0.81], [1910.44, -1.06], [1910.45, 0.81], [1910.44, 0.09], [1910.44, 0.32], [1910.45, 0.67], [1910.49, -0.41], [1910.74, 1.02],
           [1910.75, -0.2], [1910.85, 0.4], [1910.89, -0.27], [1910.8, 0.62], [1897.82, 0.41], [1895.79, 0.67], [1897.82, -0.4], [1897.9, 0.49],
           [1895.96, 2.15], [1898.05, -1.08], [1900.96, 0.8], [1910.11, -0.08], [1898.05, -0.09], [1899.15, -0.54], [1903.26, -0.35], [1903.3, -0.95],
           [1898.32, -1.17], [1898.38, -0.43], [1907.43, -0.8], [1907.46, -0.14], [1906.47, 0.47], [1898.46, -0.99], [1898.44, 0.03], [1898.51, 0.08],
           [1908.58, -0.63], [1908.58, 0.36], [1908.74, 1.09], [1908.75, 0.2], [1898.8, 0.14], [1897.79, -0.48], [1917.93, 0.33], [1917.8, 0.25],
           [1917.87, 0.33], [1917.93, 0.86], [1918.08, -0.58], [1918.08, 0.97], [1918.1, 0.1], [1918.11, 0.12], [1918.08, -0.46], [1918.12, -0.01],
           [1918.19, 0], [1932.27, 0.47], [1919.29, 0.34], [1932.41, -0.39], [1918.37, 1.14], [1918.37, -0.25], [1918.45, -0.51], [1918.45, -1.08],
           [1918.51, 0.86], [1917.56, 0.44], [1918.65, 0.58], [1918.65, 0.04], [1918.66, 0.81], [1918.75, -0.61], [1918.77, 0.45], [1918.82, 0.07],
           [1893.78, 1.67], [1897.82, -0.84], [1897.91, 1.6], [1897.9, 1.57], [1897.02, 0.28], [1897.01, -0.34], [1903.13, 0.42], [1903.13, 0.57],
           [1903.23, 1.23], [1903.29, -0.86], [1903.21, 1.37], [1897.23, -0.62], [1907.35, 0.21], [1907.45, 0.24], [1906.45, 0.89], [1896.42, -0.39],
           [1898.51, -0.09], [1900.42, -1.86], [1906.54, 0.51], [1908.59, -0.23], [1908.74, 0.22], [1908.74, 0.03], [1906.8, 0.07], [1893.79, 0.48],
           [1919.8, -0.8], [1919.87, -0.52], [1919.9, 1.03], [1920.04, 0.33], [1919.9, 0.83], [1920.12, 0.7], [1920.12, -0.69], [1920.11, 0.56],
           [1931.11, -0.14], [1931.23, -0.36], [1920.21, 0], [1920.22, 0.19], [1920.31, -0.75], [1919.3, 0.4], [1919.4, -0.59], [1919.38, 0.29],
           [1919.39, -0.27], [1919.48, 0.03], [1919.49, 0.7], [1919.55, -0.11], [1919.56, -0.79], [1919.7, -0.53], [1919.7, 0.66], [1919.8, 0.11],
           [1919.8, -0.07], [1919.79, -0.54], [1897.8, 0.24], [1895.8, -0.61], [1895.87, 0.94], [1895.96, 1.24], [1897.99, 0.69], [1897.02, 1.08],
           [1902.04, -0.9], [1897.1, 0.09], [1897.1, 0.06], [1903.29, 0.2], [1903.21, 1.27], [1897.23, 0], [1898.3, 0.01], [1898.31, 0.88],
           [1905.47, 1.18], [1896.44, -0.04], [1897.41, -0.97], [1897.47, -0.5], [1906.54, 0.51], [1898.53, -1.08], [1898.56, -0.39], [1898.71, -0.12],
           [1906.79, -0.6], [1898.78, -1.31], [1895.8, 1.45], [1920.8, 0.91], [1920.9, -0.62], [1920.9, -0.34], [1921.1, -0.01], [1920.9, 0.11],
           [1921, -0.4], [1921.1, 0.48], [1921, 0.12], [1921.2, 0.98], [1921.2, -0.45], [1921.3, -0.22], [1923.3, 0.92], [1921.3, -0.07],
           [1921.3, -1.12], [1921.3, -0.56], [1923.4, -0.09], [1919.5, 0.63], [1921.5, -0.42], [1920.5, -0.18], [1920.5, 0.13], [1920.6, 0.84],
           [1920.7, 1.13], [1920.7, -0.1], [1920.7, -0.23], [1920.8, -1.83], [1920.9, 0.01], [1899.7, -1.07], [1899.7, 0.53], [1899.7, 0.56],
           [1900.97, 0.44], [1901.12, -1.32], [1900.98, 0.08], [1910.16, 0.58], [1910.17, 0.12], [1910.17, -0.13], [1910.17, -1.14], [1910.21, -0.74],
           [1910.25, 0.84], [1910.32, 0.81], [1910.43, -0.89], [1910.44, 0.59], [1910.45, -0.22], [1910.43, 0.03], [1906.48, -1.03], [1910.49, 0.75],
           [1910.49, 0.72], [1910.6, -0.61], [1910.61, 0.14], [1910.73, -0.09], [1910.73, 0.24], [1910.74, -0.35], [1912.97, 1.04], [1912.99, -0.01],
           [1912.94, -1.44], [1912.99, 0.37], [1913.02, 0.78], [1913.02, -0.54], [1913.02, 0.2], [1913.1, 0.98], [1912.18, 1.07], [1911.18, 0.57],
           [1911.25, 0.16], [1912.28, 1.14], [1911.33, -0.12], [1911.33, 0.71], [1911.33, 0.49], [1911.39, -0.75], [1912.43, -0.46], [1911.48, 0.63],
           [1909.53, -1.24], [1909.63, -0.14], [1908.56, 0.58], [1912.76, 0.38], [1912.76, -0.67], [1912.76, -1.2], [1912.85, 0.42], [1912.92, -0.39],
           [1912.85, -1.38], [1912.92, -0.2], [1912.85, -0.5], [1910.97, 0.05], [1912.99, 0.89], [1912.99, 1.48], [1911.13, -0.59], [1908.15, -0.49],
           [1912.2, 0.44], [1908.22, 0.01], [1908.25, 0.39], [1909.27, 0.36], [1912.31, 0.59], [1909.37, 0.91], [1909.36, 0.53], [1912.31, 0.64],
           [1909.38, -0.5], [1907.46, -0.08], [1907.46, 0.33], [1907.46, 1.41], [1907.62, 0.2], [1907.62, 0.08], [1907.66, 0.63], [1907.68, -0.28],
           [1912.84, 0.48], [1910.97, 1.36], [1908.88, -0.26], [1907.85, 0.72], [1909.96, -0.4], [1909.76, -0.06], [1908.1, 0.58], [1909.14, 0.51],
           [1909.15, 1.35], [1908.06, 1.32], [1908.23, -0.1], [1908.22, 0.81], [1907.2, 1.53], [1907.3, -0.81], [1907.3, 0.51], [1908.33, -0.26],
           [1907.34, 0.68], [1907.43, 0.35], [1906.47, -0.5], [1905.51, 1.49], [1905.51, 0.6], [1907.43, 1.04], [1907.53, -0.36], [1906.64, 2],
           [1907.58, -0.13], [1904.71, -0.49], [1907.85, 0.18], [1906.78, 0.01], [1904.91, 0.17], [1902.92, 0.08], [1904.87, -1], [1908.06, 0.12],
           [1908.06, 0.56], [1908.06, 0.23], [1908.15, 0.2], [1897.15, -1.3], [1896.12, 1.96], [1906.21, -0.26], [1906.2, 0.12], [1905.26, 0.56],
           [1907.3, -0.16], [1907.3, 0.41], [1901.38, 1], [1906.44, -0.03], [1897.46, 0.24], [1896.51, 2.34], [1897.56, 0.19], [1905.66, 0.29],
           [1903.87, 0.23], [1904.71, 0.39], [1913.97, 0.85], [1897.82, 0.43], [1897.96, 1.93], [1901.92, 0.89], [1897.91, 0.62], [1906.06, 0.9],
           [1905.07, 1.89], [1906.05, -0.84], [1906.06, 1.07], [1906.21, -0.63], [1906.21, 0.18], [1904.22, -1.47], [1905.24, 0.57], [1904.28, 0.25],
           [1904.28, 0.43], [1905.36, 0.27], [1906.44, 0.31], [1902.43, 0.28], [1903.48, -0.33], [1903.48, -0.95], [1903.49, -0.71], [1900.63, 0],
           [1904.55, -0.97], [1903.81, -1.24], [1903.73, 0.88], [1903.78, 0.57], [1903.8, 1.53], [1901.85, 0.31], [1901.85, -0.36], [1899.94, 1.11],
           [1904.01, 0.15], [1905.02, -0.64], [1905.02, 1.01], [1905.16, 0.93], [1905.16, 0.98], [1905.24, 0.69], [1900.17, 1.88], [1899.24, 0.92],
           [1899.26, 0.92], [1904.27, 0.31], [1905.36, -0.74], [1901.44, -1.44], [1901.47, -1.11], [1900.56, 0.06], [1900.56, -2.69], [1897.58, 1.1],
           [1904.51, 0.21], [1903.73, 0.35], [1903.71, -0.22], [1901.84, 0.71], [1902.83, -1.94], [1897.82, -0.18], [1897.88, -0.88], [1897.99, -0.45],
           [1899.94, 0.56], [1901.14, 1.1], [1902.04, -0.43], [1899.16, 0.1], [1899.16, -0.35], [1899.19, 0.16], [1899.2, -0.02], [1899.2, 0.61],
           [1900.25, 0.54], [1900.33, 0.15], [1899.41, -0.81], [1899.42, -1.9], [1901.44, 0.35], [1900.49, 0.01], [1899.57, 0.02], [1900.63, 0.54],
           [1900.62, 0.03], [1900.72, -0.66], [1901.84, 0.24], [1897.87, -0.02], [1896.74, -1.75], [1895.79, 1.43], [1897.86, -0.17], [1896.93, 1.1],
           [1896.94, 0.95], [1897.99, 0.99], [1897.06, 0], [1896.12, 0.47], [1896.1, -0.07], [1895.2, 1.32], [1895.18, -0.04], [1895.21, -0.56],
           [1895.27, 0.53], [1895.28, -0.87], [1896.32, -0.68], [1897.41, -0.5], [1899.41, 0.36], [1898.5, 1.28], [1898.52, 0.47], [1901.49, -1.05],
           [1899.67, -0.18], [1896.74, -0.71], [1895.71, 0.17], [1904.78, -0.96], [1895.79, 0.63], [1895.73, 0.14], [1895.87, 0.41], [1895.88, 0.56],
           [1897.96, -0.39], [1898.85, -0.12], [1898, -0.45], [1896.11, 1.71], [1895.13, -0.43], [1905.02, 0.72], [1894.22, 0.38], [1894.22, -1.01],
           [1894.22, -1.71], [1894.21, 0.82], [1894.32, 0.16], [1923.38, 0.37], [1896.3, 0.58], [1899.45, 1.22], [1899.45, -0.44], [1898.45, 1.05],
           [1899.45, 0.68], [1900.52, 0.79], [1895.65, -0.55], [1895.62, 0.65], [1895.62, 0.89], [1895.7, -0.77], [1895.72, 0.4], [1895.82, 0.55],
           [1894.81, 1.13], [1894.92, 0.21], [1894.92, -0.97], [1896.91, -0.91], [1894.92, -0.04], [1898.07, 0.38], [1895.04, 1.68], [1895.09, 2.08],
           [1894.14, -2.94], [1894.15, 0.9], [1893.27, -0.49], [1893.27, 0.83], [1893.3, -0.41], [1893.32, 1.74], [1893.32, -0.11], [1896.35, -0.12],
           [1898.43, 1.54], [1897.45, 1.44], [1896.48, -0.25], [1896.56, -0.48], [1896.56, -1.12], [1895.7, 0.93], [1895.66, 0], [1895.68, 0.81],
           [1894.83, 0.22], [1893.92, -0.04], [1893.92, 0.39], [1894.91, -1.72], [1896.89, -0.52], [1893.92, 0.11], [1896.91, -0.24], [1892.99, 1.42],
           [1894.16, 0.65], [1894.14, -0.51], [1894.12, 0.66], [1893.27, 1.11], [1893.26, -0.88], [1893.21, 0.22], [1895.3, 0], [1895.3, 0.93],
           [1896.33, -0.16], [1907.46, -0.27], [1897.45, -0.13], [1897.44, -0.52], [1896.55, 0.63], [1896.55, 0.21], [1897.6, 1.21], [1894.71, -0.49],
           [1894.71, -1.17], [1894.78, -0.63], [1895.82, -0.6], [1897.79, 0.49], [1891.94, 0.06], [1896.89, 0.71], [1895.88, -0.06], [1898.97, 0.71],
           [1895.09, 1.37], [1906.06, 1.18], [1894.12, -0.53], [1895.14, -0.8], [1893.22, -0.14], [1893.21, 0.92], [1900.31, -0.64], [1892.26, 0.79],
           [1895.27, -1.6], [1893.33, -0.87], [1896.38, -0.15], [1892.44, -1.28], [1895.48, -0.12], [1895.48, -0.44], [1898.52, 0.49], [1896.6, -0.2],
           [1895.65, 1.34], [1892.69, 0.33], [1899.72, 0.66], [1892.75, -1.08], [1895.87, 1.37], [1892.89, -0.75], [1892.89, 1.01], [1892.95, -0.15],
           [1895.01, -1.03], [1894.06, 1.25], [1893.09, -0.24], [1893.09, 0.51], [1894.06, 2.21], [1894.06, 1.02], [1893.15, 1.22], [1893.21, 0.1],
           [1893.26, -0.94], [1893.34, -0.29], [1896.3, 0.75], [1893.33, 0.65], [1895.4, 1.05], [1895.4, -0.22], [1894.49, -0.16], [1894.47, 0.38],
           [1894.49, -0.64], [1894.71, 0.9], [1894.7, -0.04], [1894.69, 0], [1894.69, -0.24], [1893.74, -0.88], [1893.74, 0.14], [1891.9, 0.21],
           [1891.82, -1.53], [1893.92, -0.63], [1895.01, 0.41], [1895.01, -0.58], [1891.97, 1.72], [1895.14, 1.84], [1894.16, -0.13], [1892.2, 0.33],
           [1892.17, -0.16], [1894.28, -0.17], [1894.22, 0.01], [1892.27, 0.05], [1892.27, 0.57], [1893.33, 0.37], [1892.39, 0.37], [1894.46, 0.16],
           [1892.43, 0.5], [1894.53, 1.96], [1901.65, 1.67], [1892.69, -0.08], [1892.67, -0.48], [1891.73, 0.53], [1891.74, -0.05], [1894.79, 0.09],
           [1895.75, 0.41], [1895.75, -0.5], [1908.85, -1.02], [1898.99, -1.24], [1899.07, -0.39], [1894.06, 1.45], [1894.06, -1.36], [1899.15, -1.05],
           [1910.05, 0.77], [1905.19, -0.12], [1910.16, -0.96], [1909.14, 0.16], [1909.97, 0.6], [1909.14, 0.22], [1909.14, 0.77], [1910.35, 2.07],
           [1899.41, 0.86], [1904.66, 1.05], [1898.61, 0.62], [1893.62, -1.54], [1903.75, -0.45], [1895.75, -0.01], [1892.9, 2.26], [1910.24, 0.56],
           [1897.76, -0.38], [1907.84, -0.18], [1893.95, -1.01], [1892.95, -0.64], [1893.95, 2.66], [1898.15, -0.27], [1908.09, 0], [1908.09, 0.13],
           [1899.27, 0.31], [1898.25, 0.89], [1899.22, 0.28], [1899.27, 1.16], [1908.25, 0.88], [1908.25, 0.74], [1907.54, 2.06], [1907.54, -0.17],
           [1894.49, -1.88], [1897.58, 1.43], [1897.69, -1.71], [1893.62, 1.85], [1907.78, -0.24], [1894.87, 0.46], [1893.85, -1.79], [1896.85, 0.11],
           [1897.91, -0.28], [1896.85, 0.09], [1897.91, 0.38], [1909.14, 1.93], [1895.04, 0.6], [1909.18, 0.74], [1909.18, 1.08], [1899.28, 0.11],
           [1896.3, 0.05], [1899.28, 0.29], [1900.04, 0.15], [1896.3, 1.3], [1909.28, -1.34], [1896.36, -1.87], [1900.04, -0.04], [1899.41, -2.18],
           [1899.56, 0.52], [1897.59, -0.69], [1897.63, -0.25], [1897.63, -0.46], [1897.8, 1.43], [1907.72, -0.1], [1897.91, -0.14], [1897.82, 0.29],
           [1894.88, 0.18], [1894.87, 0.34], [1900.04, 1.99], [1907.04, 1.15], [1900.04, 1.52], [1901.83, 1.84], [1901.25, -0.37], [1901.25, -0.13],
           [1900.3, 0.83], [1901.25, -0.22], [1901.36, -1.68], [1901.36, 0.23], [1901.38, 1.31], [1901.55, 1.55], [1901.54, 0.07], [1900.62, -1.07],
           [1895.73, 0.55], [1907.54, 0.75], [1899.64, -0.69], [1892.77, 0.38], [1895.72, 1.46], [1898.83, -0.94], [1901.83, -0.38], [1901.81, -0.48],
           [1899.14, -1], [1899.14, -0.64], [1906.26, 1.01], [1901.23, -0.18], [1901.23, -0.42], [1906.27, 0.78], [1901.96, 0.5], [1896.27, -1.28],
           [1896.3, 1.11], [1906.44, 0], [1896.3, 0.04], [1896.33, 0.65], [1906.46, 1.05], [1895.49, 1.11], [1898.83, -0.43], [1894.75, 0.38],
           [1894.75, -0.98], [1895.71, -0.67], [1895.81, 0.31], [1903.03, -0.36], [1903.03, 0.18], [1903.09, -0.82], [1903.13, 1.81], [1903.13, 0.02],
           [1903.2, -1.16], [1903.13, -0.31], [1903.09, -0.53], [1903.31, -0.52], [1902.32, -0.04], [1902.34, -0.16], [1902.34, 0.38], [1902.47, 0.31],
           [1902.35, 0.9], [1902.35, -0.43], [1902.47, 0.64], [1900.7, 0.28], [1901.83, -0.59], [1900.64, 0.28], [1900.62, -0.56], [1901.83, 1.41],
           [1900.7, -0.9], [1902.91, 1.39], [1902.85, 0.38], [1902.86, 0.85], [1903.77, 0.05], [1903.16, 1.16], [1903.3, -0.11], [1903.3, -0.39],
           [1903.3, 1.96], [1903.42, 0.71], [1903.42, 1.39], [1903.3, 0.11], [1903.3, 0.21], [1902.48, -1.48], [1902.49, 1.36], [1900.7, 0.45],
           [1902.52, 1.2], [1901.57, 0.05], [1902.65, 0.23], [1901.5, 0.71], [1902.67, 0.37]]
      - label: "Wrong in AC 2000.2"
        style: points
        points:
          [[1917.6, -9.3], [1912.81, -3.1], [1946.58, -5.3], [1948.93, -5.7], [1905.57, 21.9]]
      - label: "Wrong only in Roeser 1990"
        style: points
        points:
          [[1893.98, 5.4], [1907.8, -10.7], [1893.21, 10.8], [1902.02, -9.5], [1898.75, -4.5]]
---

## Plain-language summary

**Ten photographs of the first great sky survey are listed under a wrong date, one of them by 22 years.** Around 1900, observatories all over the world photographed the whole sky for the Carte du Ciel. The stars have moved since then, and the Gaia satellite has measured how fast, so every old plate tells its own date. An AI agent did the analysis. No astronomer has reviewed it.

## Introduction

The measured part of the survey, the Astrographic Catalogue, holds the places of 4.6 million stars from about 1900. Later star catalogues such as Tycho-2 took the motions of their stars partly from it, and so rest on the dates of its 22,660 plates. We found no test of all these dates.

## Methods

For every plate we compared how far its stars are from Gaia's places at the listed date with how fast they move. This dates 6,227 plates between declination -2 and +31, which Roeser listed one by one, to 0.8 years (typical uncertainty). AC 2000.2 lists stars and not plates; there we could date about 16,500 plates to 1.6 years. We call a date wrong if it is off by 5 times its uncertainty; in AC 2000.2 we also ask for 100 stars. As a control we turned the motions by 90 degrees: then no plate passes.

## Results

Dates are decimal years: 1905.573 is a day in late July 1905. Wrong dates are in bold.

| Plate | AC 2000.2 | Roeser 1990 | The stars say |
|---|---|---|---|
| Tacubaya -13°, 18h 11m | **1905.573** | | 1927.5 ± 1.2 |
| Bordeaux +11°, no. 138 | **1917.595** | **1917.59** | 1908.3 ± 0.7 |
| Uccle +35°, 22h 47m | **1948.926** | | 1943.2 ± 0.9 |
| Uccle +35°, 19h 02m | **1946.575** | | 1941.3 ± 0.6 |
| Bordeaux +11°, no. 160 | **1912.811** | **1912.81** | 1909.7 ± 0.5 |
| Toulouse +9°, no. 68 | 1903.215 | **1893.21** | 1904.0 ± 1.4 |
| Toulouse +7°, no. 176 | 1897.808 | **1907.80** | 1897.1 ± 0.6 |
| Paris +24°, no. 176 | 1891.749 | **1902.02** | 1892.5 ± 0.8 |
| Algiers 0°, no. 7 | 1898.982 | **1893.98** | 1899.4 ± 0.7 |
| Oxford +29°, no. 146 | 1894.758 | **1898.75** | 1894.2 ± 0.8 |

- **The other version knew.** For the five plates that are wrong only in Roeser's files, AC 2000.2 has the date that the stars give. In four of them only the year differs. Four of the errors are older: the Strasbourg version of 1974 to 1981 has them, too.
- **A second typing has the five, too.** The printed volumes were typed separately in Moscow, and the Tycho Reference Catalogue of 1998 rests on that. Around the five plates that are wrong in AC 2000.2 its motions are off as well: on average by 0.94 ± 0.12 of what these dates would cause. So the wrong dates probably stand in the books. Around the plates of Toulouse and Paris it is -0.18 ± 0.08: Moscow had the right dates.
- **Books settle five more.** For five other plates the versions differ and the printed volume is online (Oxford, Algiers). Each time the book has the date of AC 2000.2. The differences run from a week to two years.
- **Misprint or mix-up?** If only the year is wrong, Bordeaux 160 and the Uccle plate at 22h 47m fit into nights on which the same telescope worked nearby (1909.811 and 1942.925). By chance that happens to 6 plates in 100. But the listed dates of the Tacubaya plate and of the other Uccle plate are such nights as well. There, a second plate of the field may have got the date of the first.
- **Tycho-2 shows it.** In the field of the Tacubaya plate its stars move 9% too slowly, around Bordeaux 138 they move 5% too fast, around the Uccle plate at 19h 02m 4% too fast. The other two leave no clear trace.

## Discussion

On a typical plate, errors below about 4 years (Roeser) or 8 years (elsewhere) can't be seen. Outside Roeser's zones only about half of the plates have 100 usable stars; a wrong date on the others would have been missed. The plate of Uccle at 22h 47m is the weakest case: it rests on five small groups of stars, which agree. Two neighbours, Toulouse +5° nos. 61 and 62, look about 3.5 years off but stay below our limit. We couldn't read the printed volumes of the five plates that are wrong in AC 2000.2 online. If the wrong dates stand there, only the plates themselves or the observers' logs can give the right day. The authors of the catalogues haven't been contacted.
