---
id: star-catalogue-equator-signs
name: "280 Stars Just South of the Celestial Equator Are Served With Northern Positions in Three Star Catalogues"
short_description: "Three VizieR tables have lost the minus sign of the declination for stars just south of the equator"
claim: "In the VizieR tables of III/21 (radial velocities, 1953), II/169 (Geneva photometry, 1988) and III/148A appendix 2 (interstellar lines, 1991), read at the IDIA mirror, 350 rows (280 stars) give a northern declination to a star less than a degree south of the equator. Each listed position is more than 6 arcmin from the star named in the row and within 3 arcmin of it once the sign is reversed. The file behind III/21 does hold the right sign, in a second place that the table does not use."
claim_type: audit
kind: literature-correction
batch_count: 280
uat:
  - "Astronomy databases"
  - "Catalogs"
  - "Photometry"
  - "Radial velocity"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "VizieR III/21"
  - "VizieR II/169"
  - "VizieR III/42"
  - "VizieR III/148A"
summary_rows:
  - label: "III/21, Wilson radial velocities"
    value: "149"
    dim: "of 289 rows within a degree of the equator, none of 235 rows 1 to 2 degrees out; sign present in the file"
  - label: "II/169, Geneva photometry"
    value: "195"
    dim: "of 393; none of 389; sign lost in the file itself"
  - label: "III/148A appendix 2"
    value: "6"
    dim: "of 16; none of 21; no sign in the file's 00 degree zone"
  - label: "Henry Draper Catalogue says south"
    value: "329 of 329"
    dim: "reversed rows of these three catalogues whose star is in it"
  - label: "Kept apart: III/42, selected MK types"
    value: "329 rows"
    dim: "323 stars; found with a test added after the data were seen"
reproduce:
  command: "python3 findings/code/star-catalogue-equator-signs/check.py"
  files:
    - path: findings/code/star-catalogue-equator-signs/rows.csv
      label: "Every compared row within 2 degrees of the equator, with listed, SIMBAD and Henry Draper Catalogue positions"
    - path: findings/code/star-catalogue-equator-signs/raw00.csv
      label: "The 00 degree rows of the archived catalogue files, with the characters that carry the sign"
    - path: findings/code/star-catalogue-equator-signs/check.py
      label: "Recomputes the counts (Python standard library)"
    - path: findings/code/star-catalogue-equator-signs/chart.csv
      label: "Listed and SIMBAD declinations"
  data_inputs: "VizieR tables from the IDIA mirror; catalogue files and ReadMes from the China-VO copy of the CDS archive; SIMBAD; Henry Draper Catalogue III/135A; III/78. All read 2027-01-01"
credit:
  observed_by: "The observers whose measurements the catalogues compile"
  measured_by: "R. E. Wilson, F. Rufener, M. Jaschek, B. Garcia and the data centres that prepared the files"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "VizieR III/21, II/169, III/42, III/148A; SIMBAD"
  release: "As served on 2027-01-01"
  usage_rules: "Public catalogues, CDS."
known_check:
  date: "2027-01-01"
  sources:
    - "arXiv abstract search"
    - "Zenodo search"
    - "DOI records through DataCite"
    - "Skydex findings"
    - "Catalogue ReadMes (China-VO copy)"
    - "Paunzen 2022, arXiv:2111.04810, full text"
  result: "We found no report of these reversed signs. The four ReadMes do not mention them. Paunzen (2022, arXiv:2111.04810) calls the II/169 coordinates very inaccurate and gives new ones, without mentioning signs. The main CDS site was not opened and NASA ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/star-catalogue-equator-signs/chart.csv", "x": "listed_dec_arcmin", "y": ["simbad_dec_arcmin"], "by": "group"}
    mode: "scatter"
    x_label: "Declination as listed (arcmin)"
    y_label: "Declination from SIMBAD (arcmin)"
    series:
      - label: "sign reversed"
        style: points
        points:
          [[47, -46.8], [20, -19.6], [36, -35.8], [47, -46.8], [47, -46.7], [15, -15.0], [32, -32.0], [46, -46.3], [43, -42.6], [39, -39.5],
           [12, -12.1], [35, -34.8], [51, -51.0], [23, -22.6], [24, -24.2], [4, -3.9], [54, -54.4], [15, -15.1], [47, -46.5], [40, -40.3],
           [27, -27.2], [3, -3.3], [8, -8.1], [24, -24.2], [37, -37.4], [9, -9.0], [50, -50.4], [41, -41.0], [11, -10.6], [11, -10.7],
           [10, -10.2], [47, -46.6], [16, -16.0], [34, -34.4], [28, -27.9], [26, -25.8], [12, -12.3], [56, -56.3], [20, -20.1], [19, -19.2],
           [9, -9.3], [46, -46.0], [22, -21.9], [30, -30.2], [11, -10.9], [30, -29.5], [13, -13.4], [21, -21.0], [54, -53.6], [31, -30.7],
           [55, -54.8], [15, -14.7], [29, -28.7], [14, -14.1], [37, -37.0], [15, -15.0], [43, -42.6], [13, -13.1], [25, -24.5], [4, -4.4],
           [25, -24.6], [9, -8.7], [30, -30.0], [41, -40.7], [59, -59.0], [15, -14.8], [28, -28.3], [25, -25.3], [28, -27.8], [17, -17.2],
           [58, -57.8], [55, -54.9], [53, -53.3], [13, -13.4], [8, -7.6], [39, -38.9], [44, -44.0], [23, -22.8], [5, -5.0], [54, -54.1],
           [4, -2.6], [34, -34.4], [33, -32.9], [46, -45.7], [17, -16.7], [7, -7.2], [31, -30.6], [23, -23.3], [29, -29.4], [35, -34.6],
           [4, -3.5], [20, -20.4], [41, -40.5], [21, -20.8], [37, -36.6], [28, -28.0], [38, -38.4], [3, -3.1], [17, -16.8], [51, -50.7],
           [24, -23.8], [43, -43.3], [9, -8.9], [45, -45.1], [35, -35.4], [50, -49.5], [56, -55.5], [23, -23.4], [7, -6.9], [21, -21.2],
           [26, -25.8], [17, -16.5], [26, -25.6], [19, -19.1], [18, -17.6], [27, -27.2], [48, -48.2], [36, -35.6], [31, -31.4], [47, -47.0],
           [47, -47.1], [55, -54.9], [40, -40.5], [59, -59.2], [21, -20.9], [31, -31.3], [21, -20.8], [15, -14.6], [44, -44.3], [51, -51.0],
           [49, -49.4], [58, -58.3], [17, -16.5], [48, -48.2], [19, -19.5], [5, -4.7], [37, -36.9], [17, -16.7], [34, -33.8], [17, -16.6],
           [17, -16.6], [23, -22.5], [5, -5.0], [42, -41.8], [14, -14.5], [56, -56.3], [10, -10.1], [33, -33.5], [21, -21.2], [29, -28.8],
           [11, -10.8], [24, -23.5], [36, -36.2], [34, -34.0], [42, -42.6], [23, -22.9], [17, -17.6], [12, -11.9], [55, -55.1], [40, -40.0],
           [21, -21.2], [49, -49.2], [50, -49.2], [27, -26.6], [55, -55.2], [4, -3.7], [11, -11.2], [6, -6.2], [28, -27.4], [45, -45.7],
           [50, -49.3], [36, -36.7], [4, -4.8], [33, -32.4], [19, -20.0], [16, -15.5], [41, -41.4], [4, -3.2], [9, -8.7], [31, -30.9],
           [29, -28.9], [15, -15.2], [57, -57.6], [59, -59.2], [38, -38.0], [43, -44.0], [41, -41.1], [8, -7.3], [6, -6.0], [27, -27.0],
           [22, -21.5], [22, -22.4], [30, -30.2], [47, -47.1], [20, -19.9], [8, -8.8], [32, -32.7], [50, -49.9], [27, -27.3], [57, -57.1],
           [57, -57.1], [11, -11.4], [53, -52.9], [20, -20.2], [48, -48.1], [59, -58.0], [51, -50.5], [47, -46.7], [22, -23.5], [51, -50.7],
           [22, -22.0], [45, -45.8], [45, -45.5], [50, -50.3], [14, -14.9], [14, -14.6], [14, -14.6], [12, -12.4], [58, -59.1], [48, -47.6],
           [31, -30.5], [13, -12.3], [17, -17.0], [45, -44.7], [28, -28.5], [21, -20.0], [53, -52.4], [52, -53.1], [13, -13.0], [19, -18.3],
           [12, -11.3], [44, -44.0], [16, -15.9], [25, -25.2], [19, -19.6], [18, -19.7], [58, -57.1], [38, -38.2], [51, -51.8], [31, -31.6],
           [8, -8.2], [20, -19.6], [6, -5.9], [4, -4.1], [31, -28.9], [15, -16.3], [21, -22.1], [32, -32.8], [51, -52.6], [17, -17.3],
           [9, -9.4], [36, -35.5], [49, -49.2], [22, -23.0], [17, -17.2], [6, -5.5], [49, -49.2], [41, -41.3], [8, -8.1], [57, -57.7],
           [8, -7.4], [44, -44.3], [38, -38.4], [51, -51.7], [4, -4.8], [59, -58.5], [16, -16.3], [31, -31.5], [15, -15.7], [42, -41.8],
           [53, -53.2], [58, -57.2], [14, -13.9], [7, -6.7], [33, -33.3], [17, -18.3], [54, -54.2], [13, -12.8], [52, -51.7], [9, -8.9],
           [19, -18.6], [51, -50.7], [5, -5.1], [25, -25.1], [22, -22.4], [33, -33.2], [34, -33.6], [4, -4.8], [46, -46.1], [59, -59.7],
           [55, -54.1], [46, -46.9], [58, -57.8], [6, -5.7], [40, -39.9], [51, -50.8], [14, -13.8], [42, -43.9], [28, -28.1], [51, -50.6],
           [45, -45.3], [57, -56.9], [9, -9.8], [58, -58.8], [27, -27.3], [47, -47.1], [24, -23.6], [41, -41.0], [38, -38.2], [51, -51.1],
           [36, -35.3], [45, -45.1], [26, -26.5], [26, -27.1], [7, -7.1], [42, -42.9], [59, -59.3], [58, -58.0], [27, -26.8], [15, -15.0],
           [19, -19.3], [16, -15.2], [13, -13.2], [50, -50.3], [30, -30.2], [10, -10.4], [48, -48.3], [45, -44.2], [32, -31.9], [38, -38.0],
           [42, -42.2], [6, -7.0], [21, -21.1], [57, -57.8], [44, -44.1], [7, -7.5], [56, -57.4], [16, -15.5], [6, -6.1], [33, -33.1],
           [6, -6.8], [27, -26.8], [50, -50.3], [43, -43.2], [26, -25.8], [20, -20.1], [19, -19.2], [37, -37.0], [50, -49.5], [26, -25.8]]
      - label: "agrees"
        style: points
        points:
          [[11, 10.9], [4, 4.3], [31, 30.6], [42, 41.6], [4, 5.1], [10, 10.1], [7, 6.8], [14, 14.1], [15, 14.8], [33, 33.2],
           [13, 13.4], [26, 25.6], [15, 14.7], [5, 4.5], [38, 38.5], [16, 16.3], [54, 53.9], [29, 28.6], [29, 29.6], [1, 1.3],
           [23, 23.3], [56, 56.0], [39, 39.1], [59, 58.7], [30, 30.2], [29, 28.6], [4, 4.2], [19, 18.8], [58, 57.6], [33, 33.0],
           [52, 52.3], [37, 37.1], [5, 5.0], [51, 51.1], [52, 52.3], [20, 19.8], [56, 55.9], [38, 38.5], [40, 40.4], [50, 49.9],
           [48, 47.5], [30, 30.3], [21, 21.5], [15, 14.7], [10, 10.4], [19, 18.6], [25, 24.7], [52, 52.0], [24, 23.7], [19, 18.7],
           [3, 3.3], [4, 3.9], [42, 42.0], [16, 16.1], [12, 12.2], [24, 24.4], [2, -2.4], [50, 49.8], [49, 48.5], [51, 51.2],
           [2, 2.0], [8, 7.7], [37, 36.8], [19, 19.0], [56, 55.6], [2, 2.0], [3, 3.4], [33, 33.4], [54, 53.8], [37, 37.0],
           [37, 37.5], [12, 11.7], [47, 46.5], [21, 21.2], [36, 36.1], [5, 4.6], [46, 46.5], [43, 43.5], [25, 24.7], [22, 22.2],
           [23, 22.6], [41, 40.6], [4, 4.3], [38, 37.8], [11, 11.1], [10, 9.6], [10, 9.9], [10, 9.9], [0, 0.1], [6, 6.1],
           [31, 31.0], [6, 6.3], [28, 28.0], [47, 46.7], [12, 12.0], [30, 30.1], [51, 50.6], [13, 12.8], [58, 58.1], [15, 14.8],
           [26, 25.6], [34, 33.6], [14, 14.2], [9, 8.5], [28, 28.1], [1, -0.9], [8, 8.3], [14, 13.8], [35, 35.2], [33, 33.3],
           [53, 52.6], [8, 8.5], [6, 6.4], [43, 43.0], [54, 54.3], [19, 18.6], [17, 17.3], [7, 6.6], [16, 16.3], [54, 54.2],
           [52, 52.1], [3, -2.8], [19, 19.0], [53, 53.3], [7, 7.1], [18, 18.3], [22, 21.8], [20, 20.2], [2, -1.8], [9, 8.5],
           [57, 57.3], [48, 47.9], [42, 41.7], [59, 58.9], [51, 50.9], [8, 8.3], [26, 26.1], [1, -0.9], [15, 15.2], [48, 47.9],
           [29, 30.5], [23, 23.6], [15, 14.5], [50, 49.9], [27, 27.3], [12, 11.7], [50, 49.7], [56, 56.2], [46, 45.8], [40, 38.4],
           [53, 52.7], [48, 49.4], [40, 39.8], [5, 4.1], [16, 15.7], [16, 15.7], [5, 5.1], [0, -1.1], [12, 12.3], [47, 48.2],
           [46, 46.0], [48, 47.8], [47, 46.1], [56, 55.1], [23, 23.0], [59, 58.6], [19, 18.3], [51, 50.1], [52, 51.4], [34, 34.6],
           [55, 54.9], [24, 23.5], [26, 26.6], [33, 33.5], [36, 36.0], [3, 2.6], [8, 6.8], [58, 57.7], [21, 20.6], [34, 34.1],
           [46, 46.2], [41, 40.5], [25, 25.9], [45, 44.7], [43, 42.6], [11, 10.0], [43, 42.2], [15, 13.6], [2, 2.2], [33, 33.0],
           [26, 25.8], [55, 54.5], [56, 55.7], [52, 51.1], [17, 17.1], [30, 29.6], [42, 41.5], [7, 7.4], [46, 45.4], [57, 57.0],
           [1, 0.9], [32, 32.6], [52, 52.4], [52, 52.4], [12, 11.1], [54, 54.5], [2, 2.9], [21, 21.1], [57, 57.7], [43, 42.6],
           [54, 54.0], [21, 21.6], [43, 43.4], [45, 46.1], [58, 58.2], [14, 13.9], [36, 35.3], [43, 43.3], [4, 3.6], [53, 53.1],
           [25, 24.9], [40, 40.2], [32, 32.2], [27, 26.7], [37, 36.1], [36, 35.1], [34, 34.7], [29, 29.3], [35, 34.3], [35, 34.9],
           [34, 34.8], [18, 18.4], [29, 29.4], [8, 8.2], [6, 5.5], [2, 0.8], [22, 21.7], [22, 22.0], [24, 22.7], [26, 25.6],
           [10, 10.8], [10, 10.8], [57, 58.7], [11, 10.8], [20, 19.8], [3, 1.9], [2, 2.0], [49, 48.1], [59, 60.1], [1, 0.7],
           [58, 58.0], [33, 32.7], [7, 7.0], [23, 22.6], [21, 19.8], [-18, -18.8], [-19, -18.8], [32, 32.3], [29, 28.5], [22, 21.8],
           [41, 40.9], [14, 14.2], [4, 6.0], [11, 11.9], [7, 7.1], [22, 23.3], [1, 2.6], [10, 10.5], [8, 8.5], [9, 9.3],
           [33, 31.8], [14, 14.1], [13, 14.1], [14, 15.3], [44, 44.6], [44, 44.5], [37, 36.8], [1, 1.0], [59, 60.3], [2, 2.4],
           [24, 25.4], [52, 53.3], [15, 14.9], [12, 10.9], [51, 51.0], [29, 28.4], [56, 56.1], [25, 24.7], [42, 41.1], [5, 4.8],
           [38, 38.1], [55, 54.3], [58, 58.3], [8, 8.2], [2, -2.1], [44, 43.4], [30, 29.2], [55, 54.2], [10, 9.4], [9, 8.4],
           [2, 2.4], [19, 19.7], [3, -2.7], [21, 21.8], [45, 44.9], [1, 0.7], [5, 5.1], [10, 10.2], [34, 34.1], [45, 44.7],
           [33, 33.2], [38, 38.5], [8, 8.1], [5, 4.9], [40, 40.5], [6, 6.1], [34, 34.8], [49, 49.8], [22, 23.0], [20, 20.3],
           [7, 7.5], [56, 55.6], [7, 6.2], [52, 52.2], [32, 31.9], [26, 25.7], [46, 46.1], [12, 12.3], [46, 45.9], [42, 42.5],
           [34, 34.4], [31, 31.3], [9, 8.4], [40, 40.4], [50, 49.9], [48, 47.5], [30, 30.3], [21, 21.5], [41, 40.6], [10, 9.9],
           [58, 58.1], [26, 25.6], [34, 33.6]]
---

## Plain-language summary
Declination says how far north or south of the celestial equator a star is. In three old catalogues that are still served to astronomers, many stars just south of the equator appear just north of it, up to two degrees from where they are. A search by position misses them or picks up another star. Their names and catalogue numbers are right.

## Methods
We scanned VizieR tables from the IDIA mirror that name their stars, then read the archived files behind the tables (China-VO copy of the CDS archive). For each row within 2 degrees of the equator we took the SIMBAD position of the named star, turned to the catalogue's own equinox (B1950 or B1900). A row counts as reversed if it is more than 6 arcmin from its star and within 3 arcmin once the sign is flipped. This rule was written before the scan. The counts below come from a second, separate reading of the files.

## Where the sign is lost
**III/21: only in the reading.** The file holds the sign twice. In 163 rows of the 00 degree zone a minus stands in byte 25, which the ReadMe calls a repetition of the sign, and byte 22, which it calls the sign, is blank. The table shows these rows as +00. With byte 25 every compared row of that zone is right: 154 southern stars have the minus and 135 northern ones do not. The velocities and the catalogue are not in doubt.

**II/169: in the file.** The 00 degree zone has 470 rows signed + and 2 signed -. In 188 of the 470 the row's own BD number is from zone -00. The row's own galactic latitude fits the southern star in 103 of the 111 reversed rows where it can tell, so the sign was probably lost after those latitudes were worked out.

**III/148A, appendix 2: in the file.** These interstellar velocities are taken from III/21. None of the 17 rows in the 00 degree zone has a sign, and the table shows all of them as +00. Six have the minus in III/21 under the same number, and those six are the reversed rows.

## Controls
No row 1 to 2 degrees from the equator is reversed (0 of 645). A flipped position moved by 10 arcmin matches no row. All 329 reversed rows whose star is in the Henry Draper Catalogue are south of the equator there. Brightness agrees with the named star in 321 of 330 rows, against about 60 when shuffled. Within a degree of the equator no northern star is listed south.

## Kept apart: III/42
In III/42 (selected MK types, 1978), 53 rows fit a flip in the catalogue's B1900 system, but so do 5 rows with the flipped position moved 10 arcmin north (60 when moved south), where our rule allowed one. By that rule III/42 fails, and it is not in the count above.

A test added after seeing this explains it. Flipped in J2000, 329 rows (323 stars) fit, including all 53 and the 5, and one fits when moved by 10 arcmin. None of 593 northern stars is affected. The 1983 edition of Kennedy's list ([III/78](https://vizier.china-vo.org/ftp/cats/III/78/ReadMe)), one of III/42's two sources, gives positions for 2000: for 225 of the 226 reversed rows found there it has the same place with the minus sign. It looks as if III/42's B1900 values were worked out from such positions after the sign was lost.

## Who is affected
- III/21: a position search for an old velocity misses these 149 stars.
- II/169: 192 stars with Geneva colours are matched to the wrong place. [Paunzen (2022)](https://arxiv.org/abs/2111.04810) gives new positions for this catalogue and should be used instead.
- III/148A: six interstellar velocities are attached to the wrong line of sight.
- III/42: a position search for an MK type misses 323 stars.

Match by star number and take coordinates from SIMBAD or Gaia. The J2000 columns that VizieR computes carry the same fault. Owen Colegrove's earlier entry, [38 star tables with lost minus signs](https://skydex.org/lost-minus-signs-18-star-tables), reports the same kind of fault in other VizieR tables. Related entries on other catalogues: [II/215](https://skydex.org/uvby-catalogue-positions) and [III/244](https://skydex.org/vsini-catalogue-declination-signs).

## Limits
- Only rows whose star number SIMBAD resolves were compared, so the counts are lower limits.
- The tables were read from one mirror. The main CDS site was not opened.
- Whether the printed catalogues have the fault was not checked.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: Added batch_count: 280, the number of objects that carry the finding. Nothing else changed.
- 2 January 2027: Added credit and a link to Owen Colegrove's earlier entry on the same kind of fault in other tables. No count or result changed.
