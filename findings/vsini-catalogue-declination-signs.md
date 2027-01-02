---
id: vsini-catalogue-declination-signs
name: "155 Stars in a Rotation Speed Catalogue Are Placed on the Wrong Side of the Celestial Equator"
short_description: "Near the equator, many rows of a much-used list of stellar rotation speeds have the declination sign reversed"
claim: "In the copy of III/244/catalog (Glebocki and Gnacinski 2005) served by VizieR's IDIA mirror, 206 of the 601 rows (155 of 365 stars) listed 5 arcmin to 1 degree from the celestial equator and resolved by SIMBAD have the declination sign reversed: they sit more than 10 arcmin from the named star and within 2 arcmin of it once the sign is flipped. No reversed row was found among 31,700 rows farther from the equator that have a Hipparcos position."
claim_type: audit
kind: literature-correction
batch_count: 155
uat:
  - "Astronomy databases"
  - "Catalogs"
  - "Stellar rotation"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "VizieR III/244"
summary_rows:
  - label: "Rows with the sign reversed"
    value: "206 of 601"
    dim: "155 of 365 stars, within 1 degree of the equator"
  - label: "Farther than 1 degree from the equator"
    value: "0 of 31,700"
    dim: "rows with a Hipparcos position"
  - label: "Stars listed with both signs"
    value: "21"
    dim: "different rows of the same table"
  - label: "Brightness agrees with the named star"
    value: "192 of 206"
    dim: "about 42 when brightnesses are shuffled"
  - label: "Same fault in the 2000 edition"
    value: "101 of 300"
    dim: "HD-named rows of III/226"
reproduce:
  command: "python3 findings/code/vsini-catalogue-declination-signs/check.py"
  files:
    - path: findings/code/vsini-catalogue-declination-signs/rows.csv
      label: "All 626 rows listed 5 arcmin to 1 degree from the equator, with SIMBAD position and V magnitude (25 unresolved)"
    - path: findings/code/vsini-catalogue-declination-signs/rows_2000.csv
      label: "The same strip in the older edition, III/226, rows with an HD number"
    - path: findings/code/vsini-catalogue-declination-signs/check.py
      label: "Recomputes every number (Python standard library)"
    - path: findings/code/vsini-catalogue-declination-signs/chart.csv
      label: "Listed and SIMBAD declinations"
  data_inputs: "VizieR III/244/catalog, III/226/catalog, I/239 (Hipparcos) and V/50 from the IDIA mirror, and SIMBAD, all queried 2027-01-01"
credit:
  observed_by: "The observers whose rotation speeds the catalogue compiles"
  measured_by: "Glebocki and Gnacinski, compilers"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "VizieR III/244 and III/226; SIMBAD; Hipparcos"
  release: "As served on 2027-01-01"
  usage_rules: "Public catalogues, CDS."
known_check:
  date: "2027-01-01"
  sources:
    - "arXiv abstract searches"
    - "DOI records through DataCite and Crossref"
    - "Skydex findings"
    - "The VizieR landing page of III/244"
  result: "We found no report of the reversed signs. The catalogue ReadMe and the main CDS site could not be opened, so a note or erratum there is not excluded. NASA ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/vsini-catalogue-declination-signs/chart.csv", "x": "listed_dec_arcmin", "y": ["simbad_dec_arcmin"], "by": "group"}
    mode: "scatter"
    x_label: "Declination as listed (arcmin)"
    y_label: "Declination from SIMBAD (arcmin)"
    series:
      - label: "sign agrees"
        style: points
        points:
          [[-30.2, -30.18], [-18.2, -18.18], [19.3, 19.27], [22.7, 22.67], [31.2, 31.23], [9.8, 9.82], [26.3, 26.25], [-30.3, -30.34],
           [15.2, 15.2], [22.9, 22.92], [-58.4, -58.43], [-52.1, -52.05], [-52.4, -52.05], [-23.9, -23.94], [-9.5, -9.46], [58.4, 58.41],
           [56.7, 56.69], [-57.4, -57.39], [7.7, 7.71], [19.4, 19.37], [-46.8, -46.79], [-53.1, -53.09], [-47.4, -47.37], [8.8, 8.78],
           [-41.7, -41.74], [57.8, 57.83], [-40.8, -40.78], [51.7, 51.68], [44.4, 44.36], [-55.8, -55.82], [35.3, 35.27], [24.1, 24.1],
           [45.1, 45.07], [-16.1, -16.14], [14.7, 14.73], [47.0, 46.98], [10.7, 10.74], [44.1, 44.14], [59.9, 59.9], [33.2, 33.19],
           [34.5, 34.48], [49.0, 49.0], [-44.6, -44.64], [-5.3, -5.33], [28.0, 28.03], [59.5, 59.52], [27.2, 27.23], [59.5, 59.46],
           [30.9, 30.87], [-25.0, -24.99], [-22.9, -22.95], [-9.6, -9.59], [-52.0, -52.0], [-53.5, -53.48], [-32.6, -32.64], [31.2, 31.21],
           [11.9, 11.92], [-48.2, -48.15], [41.3, 41.34], [5.9, 5.93], [-17.1, -17.07], [-17.9, -17.95], [-28.6, -28.58], [-45.8, -45.8],
           [-23.2, -23.19], [-7.4, -7.37], [-48.9, -48.93], [-16.2, -16.18], [-44.1, -44.12], [-59.7, -59.48], [-59.2, -59.21], [-46.8, -46.8],
           [-18.2, -18.22], [-42.1, -42.12], [-46.7, -46.7], [58.1, 58.12], [-11.1, -11.06], [-8.9, -8.87], [20.3, 20.27], [27.7, 27.86],
           [58.1, 58.12], [33.2, 33.18], [-51.6, -51.62], [-30.7, -30.73], [-32.3, -32.35], [39.0, 38.95], [-56.8, -56.75], [53.4, 53.41],
           [29.7, 29.72], [37.2, 37.21], [20.4, 20.41], [18.3, 18.3], [-32.4, -32.45], [-29.9, -31.24], [55.0, 55.01], [5.0, 5.01],
           [-18.1, -18.12], [-29.6, -29.57], [13.9, 13.85], [-15.6, -15.57], [10.6, 10.63], [34.5, 34.49], [11.4, 11.36], [-54.6, -54.56],
           [49.7, 49.7], [31.1, 31.05], [-43.6, -43.56], [53.8, 53.82], [6.3, 6.27], [56.7, 56.65], [-45.0, -45.03], [35.5, 35.5],
           [50.5, 50.46], [44.2, 44.22], [-49.4, -49.42], [48.3, 48.27], [36.5, 36.55], [33.1, 33.13], [31.8, 31.84], [23.9, 23.91],
           [37.4, 37.44], [35.0, 35.01], [29.7, 29.71], [5.1, 5.1], [35.1, 35.1], [30.3, 30.35], [7.2, 7.15], [29.9, 29.94],
           [-50.7, -50.73], [23.1, 23.06], [59.6, 59.56], [49.7, 49.74], [43.0, 43.04], [-50.9, -50.86], [43.9, 43.9], [-56.9, -56.88],
           [22.2, 22.18], [22.3, 22.33], [47.8, 47.78], [14.7, 14.68], [42.9, 42.92], [-36.9, -36.87], [53.0, 53.01], [27.4, 27.42],
           [53.5, 53.46], [40.3, 40.33], [-22.3, -22.29], [39.9, 39.9], [15.3, 15.26], [53.4, 53.43], [42.2, 42.15], [-53.5, -53.52],
           [39.1, 39.13], [21.1, 21.12], [-26.7, -26.72], [19.8, 19.84], [21.3, 21.29], [40.2, 40.22], [37.8, 37.77], [6.3, 6.27],
           [-21.5, -21.52], [23.5, 23.48], [11.8, 11.77], [11.8, 11.81], [47.8, 47.82], [57.1, 57.07], [-18.6, -18.57], [6.4, 6.37],
           [-22.4, -22.41], [-57.7, -57.7], [50.2, 50.17], [-33.6, -33.62], [15.9, 15.91], [-31.6, -31.58], [-30.2, -30.24], [38.5, 38.46],
           [-25.7, -25.69], [20.3, 20.34], [-53.5, -53.53], [23.0, 22.98], [8.6, 8.62], [20.3, 20.31], [-19.3, -19.33], [21.3, 21.25],
           [5.5, 5.47], [-37.3, -37.27], [40.5, 40.54], [5.3, 5.34], [-42.5, -42.56], [-52.4, -52.46], [37.2, 37.19], [-40.7, -40.69],
           [59.1, 59.08], [-49.3, -49.29], [52.0, 52.02], [-52.0, -52.01], [44.4, 44.45], [40.0, 40.0], [5.8, 5.82], [-55.5, -55.48],
           [43.6, 43.63], [-57.8, -57.8], [-59.4, -59.38], [-49.9, -49.92], [9.7, 9.69], [40.5, 40.46], [37.7, 37.67], [23.7, 23.73],
           [58.5, 58.53], [-23.4, -23.43], [20.8, 20.76], [26.7, 26.73], [51.0, 51.05], [51.0, 50.96], [48.6, 48.59], [-54.4, -54.38],
           [-19.2, -19.19], [34.2, 34.22], [52.6, 52.59], [-14.3, -14.26], [-50.1, -50.06], [-7.0, -7.05], [-50.4, -50.5], [-18.0, -18.96],
           [26.4, 26.36], [43.0, 42.66], [24.6, 24.58], [26.7, 26.73], [-22.0, -22.98], [-9.3, -9.33], [42.7, 42.74], [15.7, 15.72]]
      - label: "sign reversed"
        style: points
        points:
          [[55.8, -55.78], [22.4, -22.39], [30.3, -30.34], [9.8, -9.76], [53.7, -53.68], [22.9, -22.88], [40.5, -40.48], [15.9, -15.92],
           [45.0, -44.97], [58.4, -58.43], [-42.7, 42.72], [9.5, -9.46], [-21.8, 21.77], [46.8, -46.79], [27.5, -27.52], [30.3, -30.31],
           [-15.3, 15.35], [21.0, -20.99], [-19.7, 19.71], [-26.2, 26.21], [-26.9, 26.87], [37.6, -37.64], [40.8, -40.78], [25.1, -25.05],
           [44.3, -44.33], [-24.2, 24.1], [16.1, -16.14], [34.1, -34.14], [34.4, -34.37], [58.1, -58.14], [35.4, -35.41], [52.2, -52.18],
           [38.9, -38.94], [52.0, -52.0], [42.3, -42.29], [30.5, -30.48], [53.2, -53.19], [18.5, -18.53], [30.7, -30.73], [32.3, -32.35],
           [56.8, -56.75], [-50.5, 50.46], [-18.0, 17.95], [43.8, -43.76], [43.3, -43.27], [32.5, -32.45], [28.8, -28.83], [51.9, -51.93],
           [9.7, -9.68], [31.1, -31.11], [8.3, -8.26], [48.7, -48.74], [46.6, -46.59], [45.0, -44.99], [54.6, -54.56], [8.4, -8.41],
           [56.3, -56.28], [43.6, -43.56], [39.6, -39.57], [37.4, -37.43], [46.5, -46.45], [23.9, -23.91], [8.6, -8.64], [29.2, -29.23],
           [37.1, -37.13], [48.6, -48.62], [24.3, -24.3], [22.3, -22.3], [38.2, -38.23], [13.2, -13.22], [24.1, -24.11], [38.2, -38.22],
           [12.1, -12.1], [20.7, -20.72], [18.7, -18.72], [45.1, -45.14], [6.7, -6.66], [24.9, -24.89], [19.1, -19.12], [37.8, -37.8],
           [47.2, -47.23], [40.0, -40.01], [8.7, -8.68], [16.9, -16.93], [37.2, -37.23], [21.6, -21.56], [46.1, -46.09], [57.3, -57.28],
           [40.6, -40.56], [19.0, -18.95], [50.4, -50.41], [18.8, -18.83], [35.7, -35.75], [55.9, -55.86], [27.5, -27.48], [50.7, -50.73],
           [16.9, -16.89], [15.4, -15.45], [10.1, -10.06], [18.7, -18.69], [16.2, -16.19], [6.6, -6.65], [15.8, -15.81], [42.5, -42.48],
           [24.7, -24.69], [45.9, -45.91], [59.0, -59.05], [46.4, -46.43], [45.9, -45.88], [50.1, -50.11], [40.4, -40.43], [40.9, -40.86],
           [14.2, -14.17], [47.5, -47.45], [42.7, -42.67], [42.7, -42.7], [35.7, -35.71], [25.1, -25.13], [-14.8, 14.76], [-5.5, 5.47],
           [-16.4, 16.42], [52.5, -52.46], [52.0, -52.01], [-14.4, 14.37], [-29.2, 29.19], [7.1, -7.14], [42.2, -42.18], [-27.8, 27.83],
           [-18.1, 18.07], [-9.7, 9.69], [-32.1, 32.06], [-13.3, 13.3], [-33.8, 33.8], [-26.7, 26.73], [-12.1, 12.05], [36.4, -36.36],
           [40.8, -40.79], [-15.7, 15.67], [14.3, -14.26], [-40.3, 40.32], [12.3, -12.3], [33.9, -33.88], [-21.8, 21.84], [43.9, -43.91],
           [47.1, -47.09], [-11.2, 11.15], [25.8, -25.78], [11.8, -11.77], [30.0, -29.98], [28.0, -27.99], [24.9, -24.89], [50.1, -50.14],
           [-24.0, 24.96], [46.5, -46.49], [17.2, -17.16]]
---

## Plain-language summary
A star's declination says how far north or south of the celestial equator it is. In this catalogue of rotation speeds, many stars close to the equator carry the wrong sign, so a search by position misses them or matches them to something else. Their names are right.

## Methods
We read all 39,351 rows from the IDIA mirror of VizieR on 2027-01-01. The main site was not reachable. The declinations are the catalogue's own text column (DEJ2000), not degrees worked out by the server.

626 rows are listed between 5 arcmin and 1 degree from the equator, and SIMBAD resolved the names of 601. Closer rows were left out because a reversed sign would move them too little to judge. A row counts as reversed when it is more than 10 arcmin from SIMBAD's position as listed and less than 2 arcmin away with the sign flipped. This rule was written after a first pass had shown the pattern.

## Results
395 rows agree with SIMBAD as listed and 206 are reversed. No row fits neither case. Hipparcos positions give the same picture: 193 of 541 rows in the strip are reversed, and none of 31,700 rows farther out (a separate comparison, not in the attached script). The fault is confined to declinations whose degree part is 00.

The brightness in the catalogue agrees within 0.5 magnitude with the named star in 192 of the 206 rows, against about 42 when the SIMBAD brightnesses are shuffled.

Both directions occur. Of the rows for southern stars, 150 are listed north and 174 are right. Of those for northern stars, 56 are listed south and 221 are right. For 21 stars, such as HD 3229, rows of the same table carry both signs.

The compilers' 2000 edition (III/226) has the fault too: 101 of its 300 HD-named rows in the strip are reversed, 193 are right and six have a right ascension one minute off. Of 58 stars reversed in the later edition and also in the earlier one, 20 are right in every earlier row.

## What may cause it
A minus sign lost from "-00" would explain southern stars listed north. It does not explain the northern stars listed south, and we do not know what does. The mirror's way of showing signs is not the cause: the Bright Star Catalogue (V/50), read the same way, has the right sign in all 130 rows compared. Whether the slip is in the compilers' files or came in when they were loaded is open.

## How to use the catalogue
Match these stars by name. For a position search within a degree of the equator, take coordinates from SIMBAD or Hipparcos.

## Limits
- Only the IDIA copy was read, and its ReadMe did not open.
- 25 rows whose names SIMBAD did not resolve, and rows within 5 arcmin of the equator, are not judged.
- Rows beyond 1 degree were checked only if they have a Hipparcos number.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: Added batch_count: 155, the number of objects that carry the finding. Nothing else changed.
