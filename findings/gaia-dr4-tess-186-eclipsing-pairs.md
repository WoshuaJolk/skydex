---
id: gaia-dr4-tess-186-eclipsing-pairs
name: 186 eclipsing star pairs from TESS
short_description: "186 star pairs that eclipse each other, eight with a likely third star"
subtitle: "G = 11.7 to 19.5 · periods 6.5 hours to 13.2 days"
claim: "186 eclipsing star pairs in public TESS data that no earlier list known to us names as eclipsing with their period. Gaia or ZTF data clearly show the eclipses of 175 of them too. 55 of the stars stand in none of the lists that we compared; the other 131 had been noticed before in some other way and are credited. By a stricter rule (an earlier public table gives the period, but not as that of eclipses, or a computer had marked the star) others were first for 92 of the 186. In nine pairs the eclipse times follow an outer orbit in Gaia's data, as a third star would cause: two strong, six likely, one possible. Three pairs are doubtful and marked."
claim_type: "candidates: eclipsing pairs whose period no earlier list gives for an eclipsing star (no prior report found as of 2026-12-26; NASA ADS not checked, ExoFOP through public copies of its lists)"
kind: eclipsing-binary
moving: false
discoverer: "Danielius Stasiulis (@xndanius)"
discovered_date: "2026-12-26"
viewer: data-plot
coords:
  ra_deg: 1.475131
  dec_deg: 71.161161
  epoch_mjd: 57936.4
identifiers:
  - "Gaia DR4 531258802793821312 (no. 1 of the list)"
  - "Zenodo doi:10.5281/zenodo.25652004"
summary_rows:
  - label: objects
    value: "186 pairs, 3 of them doubtful"
    dim: "55 stand in none of the lists that we compared"
  - label: second telescope
    value: "175 also clearly seen by Gaia or ZTF"
    dim: "six more only weakly by Gaia, five by TESS alone"
  - label: third star
    value: "strong in nos. 127 and 148; likely in nos. 14, 93, 118, 135, 160 and 228; only possible in no. 109"
    dim: "the eclipse times agree with Gaia's outer orbit; in nos. 14 and 109 with our own fit to Gaia's positions"
  - label: visible companion
    value: "61 pairs"
    dim: "about the same distance and motion in Gaia DR4, within 5.3 arcseconds"
viewer_data:
  export_pill: "186 eclipsing star pairs"
  plot:
    mode: timeseries
    title: "Eclipses that come early and late, as a third star would cause"
    x_label: "Year"
    y_label: "Eclipses late (minutes)"
    series:
      - label: "No. 148: measured eclipses"
        color: "#dc2626"
        style: points
        points:
          - [2019.583, 9.88, 0.64]
          - [2019.945, 5.33, 0.74]
          - [2020.020, 4.53, 0.55]
          - [2020.477, -1.41, 0.83]
          - [2021.517, -13.60, 0.46]
          - [2022.033, -17.86, 0.44]
          - [2022.480, -18.27, 0.47]
          - [2022.940, -17.49, 0.48]
          - [2024.043, -4.79, 0.49]
          - [2024.425, 0.50, 0.47]
          - [2024.924, 8.63, 0.52]
          - [2019.582, 8.73, 0.80]
          - [2019.946, 5.68, 0.99]
          - [2020.021, 5.02, 0.74]
          - [2020.476, -2.90, 0.98]
          - [2021.517, -13.34, 0.56]
          - [2022.033, -17.36, 0.52]
          - [2022.483, -18.75, 0.57]
          - [2022.941, -17.41, 0.57]
          - [2024.044, -4.88, 0.64]
          - [2024.426, 0.94, 0.57]
          - [2024.924, 8.54, 0.65]
      - label: "No. 148: outer orbit, 2,127 days"
        color: "#fca5a5"
        style: line
        points:
          - [2019.418, 9.86]
          - [2019.500, 9.67]
          - [2019.583, 9.27]
          - [2019.665, 8.70]
          - [2019.747, 7.97]
          - [2019.829, 7.12]
          - [2019.911, 6.16]
          - [2019.993, 5.12]
          - [2020.076, 4.02]
          - [2020.158, 2.88]
          - [2020.240, 1.71]
          - [2020.322, 0.52]
          - [2020.404, -0.67]
          - [2020.487, -1.86]
          - [2020.569, -3.03]
          - [2020.651, -4.18]
          - [2020.733, -5.31]
          - [2020.815, -6.41]
          - [2020.897, -7.48]
          - [2020.980, -8.50]
          - [2021.062, -9.49]
          - [2021.144, -10.43]
          - [2021.226, -11.33]
          - [2021.308, -12.18]
          - [2021.391, -12.98]
          - [2021.473, -13.73]
          - [2021.555, -14.43]
          - [2021.637, -15.08]
          - [2021.719, -15.67]
          - [2021.801, -16.20]
          - [2021.884, -16.67]
          - [2021.966, -17.09]
          - [2022.048, -17.45]
          - [2022.130, -17.74]
          - [2022.212, -17.98]
          - [2022.294, -18.15]
          - [2022.377, -18.26]
          - [2022.459, -18.31]
          - [2022.541, -18.29]
          - [2022.623, -18.20]
          - [2022.705, -18.05]
          - [2022.788, -17.82]
          - [2022.870, -17.53]
          - [2022.952, -17.17]
          - [2023.034, -16.73]
          - [2023.116, -16.23]
          - [2023.198, -15.65]
          - [2023.281, -15.00]
          - [2023.363, -14.27]
          - [2023.445, -13.47]
          - [2023.527, -12.60]
          - [2023.609, -11.65]
          - [2023.692, -10.63]
          - [2023.774, -9.54]
          - [2023.856, -8.37]
          - [2023.938, -7.15]
          - [2024.020, -5.85]
          - [2024.102, -4.51]
          - [2024.185, -3.12]
          - [2024.267, -1.69]
          - [2024.349, -0.24]
          - [2024.431, 1.21]
          - [2024.513, 2.64]
          - [2024.596, 4.03]
          - [2024.678, 5.34]
          - [2024.760, 6.54]
          - [2024.842, 7.60]
          - [2024.924, 8.48]
          - [2025.006, 9.16]
          - [2025.089, 9.62]
      - label: "No. 127: measured eclipses"
        color: "#2563eb"
        style: points
        points:
          - [2019.192, 2.20, 0.82]
          - [2021.219, 22.91, 0.74]
          - [2023.155, 14.57, 0.92]
          - [2023.223, 13.02, 0.68]
          - [2025.233, 20.66, 0.73]
          - [2026.039, 1.61, 0.87]
          - [2026.866, 15.74, 1.12]
          - [2019.193, 0.35, 1.36]
          - [2021.220, 25.59, 1.23]
          - [2023.155, 15.32, 1.36]
          - [2023.222, 15.15, 1.17]
          - [2025.232, 19.45, 1.33]
          - [2026.039, -1.27, 1.45]
          - [2026.867, 12.54, 2.13]
      - label: "No. 127: outer orbit, 1,326 days"
        color: "#93c5fd"
        style: line
        points:
          - [2019.028, -4.00]
          - [2019.144, -0.11]
          - [2019.260, 5.00]
          - [2019.376, 9.16]
          - [2019.492, 12.54]
          - [2019.608, 15.33]
          - [2019.724, 17.64]
          - [2019.840, 19.56]
          - [2019.956, 21.15]
          - [2020.072, 22.43]
          - [2020.188, 23.45]
          - [2020.304, 24.22]
          - [2020.420, 24.77]
          - [2020.536, 25.09]
          - [2020.652, 25.22]
          - [2020.768, 25.14]
          - [2020.884, 24.87]
          - [2021.000, 24.41]
          - [2021.116, 23.77]
          - [2021.232, 22.93]
          - [2021.348, 21.90]
          - [2021.464, 20.68]
          - [2021.580, 19.26]
          - [2021.696, 17.63]
          - [2021.812, 15.77]
          - [2021.928, 13.69]
          - [2022.044, 11.35]
          - [2022.160, 8.73]
          - [2022.276, 5.81]
          - [2022.391, 2.58]
          - [2022.507, -0.90]
          - [2022.623, -3.82]
          - [2022.739, -1.76]
          - [2022.855, 3.52]
          - [2022.971, 7.97]
          - [2023.087, 11.57]
          - [2023.203, 14.53]
          - [2023.319, 16.98]
          - [2023.435, 19.01]
          - [2023.551, 20.69]
          - [2023.667, 22.07]
          - [2023.783, 23.16]
          - [2023.899, 24.01]
          - [2024.015, 24.62]
          - [2024.131, 25.02]
          - [2024.247, 25.20]
          - [2024.363, 25.19]
          - [2024.479, 24.98]
          - [2024.595, 24.58]
          - [2024.711, 23.99]
          - [2024.827, 23.21]
          - [2024.943, 22.24]
          - [2025.059, 21.08]
          - [2025.175, 19.72]
          - [2025.291, 18.15]
          - [2025.407, 16.37]
          - [2025.523, 14.35]
          - [2025.639, 12.09]
          - [2025.755, 9.57]
          - [2025.871, 6.74]
          - [2025.987, 3.61]
          - [2026.103, 0.18]
          - [2026.219, -3.14]
          - [2026.335, -3.15]
          - [2026.451, 1.95]
          - [2026.567, 6.71]
          - [2026.683, 10.54]
          - [2026.799, 13.68]
          - [2026.915, 16.27]
          - [2027.031, 18.43]
reproduce:
  command: null
  files:
    - path: findings/code/gaia-dr4-tess-186-eclipsing-pairs/pairs.csv
      label: "The 186 pairs: positions, periods, depths, checks, credits, remarks"
    - path: findings/code/gaia-dr4-tess-186-eclipsing-pairs/third_stars.csv
      label: "Signs of a third star and the outer orbits"
    - path: findings/code/gaia-dr4-tess-186-eclipsing-pairs/eclipse_times.csv
      label: "Eclipse times in every TESS sector"
    - path: findings/code/gaia-dr4-tess-186-eclipsing-pairs/check_pairs.py
      label: "Program that measures all pairs again from the light curves on Zenodo"
    - path: findings/code/gaia-dr4-tess-186-eclipsing-pairs/check_gaia.py
      label: "Program that tests whether Gaia's points show the eclipses"
  repo: "https://doi.org/10.5281/zenodo.25652004"
  data_inputs: "TESS full-frame images, sectors 1 to 111 (TESSCut, MAST); TGLC light curves; Gaia DR4 (ESA); ZTF (IPAC)"
credit:
  observed_by: "NASA TESS; ESA Gaia (DPAC); Zwicky Transient Facility"
  measured_by: "Danielius Stasiulis with Claude (Anthropic)"
  found_by: "Danielius Stasiulis with Claude (Anthropic); 131 of the stars were noticed before in some other way (column Noticed before)"
data:
  survey: "TESS; Gaia; ZTF"
  release: "TESS sectors 1 to 111; Gaia DR4; ZTF public data"
  usage_rules: "Public data"
known_check:
  date: "2026-12-26"
  sources:
    - "VSX (18 October 2026), ASAS-SN, ATLAS, ZTF, Gaia DR2, DR3 and DR4 tables of variable, eclipsing and double stars"
    - "Kostov et al. 2025 (both lists, 883,000 stars); Eclipses by Appointment (GitHub, 24 December 2026, 4,310 systems)"
    - "SIMBAD and about 38,000 tables of VizieR that give places, by position (25 December 2026; of 818 that hold something near one of our stars, 224 were not compared row by row); 2,045 smaller VizieR catalogues of variable and eclipsing stars also by star number and period"
    - "EMONT catalogue of 100,000 new eclipsing pairs (Zenodo, 7 December 2026); OGLE collection of variable stars (files of 25 December 2026); planet candidates of Roth et al. 2026 and of Lafarga et al. 2026"
    - "Large lists in which computers sorted stars into classes: first PLATO field (Zenodo 20699361), SCoPe (20057104, the fields that hold our stars), ZTF/4MOST (7826045), ALeRCE (4279623)"
    - "23,600 data files from 8,300 Zenodo records and 919 GitHub projects, by star number, place and period; Not compared: about 1,500 files of more than 60 MB in 303 of these works (mostly light curves, models, spectra and pictures; we read 71 others that could hold lists of stars), about 380 files that Zenodo did not hand to our program, works without open files, and four encrypted projects on GitHub (`eartigau/gaia-dr4-explorer-data1` to `-data4`)."
    - "Skydex, new arXiv papers, the 2026 issues of the Open European Journal on Variable Stars"
  result: "No earlier list known to us names one of the 186 stars as eclipsing with its period. 131 are listed in some other way and credited; 13 of these were noticed only because computers had marked them as possibly eclipsing, without the right period, in large lists. NASA ADS was not checked, because we could not open it. The planet candidates on the site ExoFOP were compared only through public copies of 8 and 24 December 2026. NASA's lists of raw TESS detections at the MAST archive, VarWISE, an infrared list, and OpenOrbit, a list of 4.14 million orbits fitted to Gaia's single positions, could not be opened; some of the outer orbits of our third stars may stand there. 224 VizieR tables that hold something near one of our stars (galaxies, radio, infrared or X-ray sources, plain lists of brightness) were not compared row by row. Of the open files on Zenodo, about 1,500 files of more than 60 MB (mostly light curves, models, spectra and pictures) and about 380 that Zenodo did not hand to our program were not read."
reported_to: "Zenodo doi:10.5281/zenodo.25652004"
---

## Plain-language summary
Two stars that circle each other edge-on to us hide each other twice per orbit. Here are 186 such pairs that no earlier list known to us names as eclipsing with their period. In nine of them the eclipses come some minutes early or late. In eight of these it is probably, and in one only possibly, a third star that moves the pair.

## Methods
We searched 77.4 million public TGLC light curves of NASA's TESS satellite (370 of 880 fields) for dips that repeat, and reviewed everything that the search had flagged or rejected. For each pair we then measured the star and its neighbours in the TESS images of all sectors, found the place in the image where the light is lost, tested other periods, and compared the eclipses with Gaia's own single measurements and with public ZTF data. A second, separate program measured all pairs again: for two out of three pairs the main eclipses agree within about 3 % and the second ones within about 6 %. Three separate AI reviewers tried to find mistakes. The first was asked to disprove each of the 234 pairs of our first list: it accepted 190, doubted 26 and found a mistake in 18. The second read the whole record and found no wrong pair, but 54 faults in numbers, words and labels. The third read the list of 186 pairs and found no wrong pair and no wrong period, but 32 faults in words, labels and credits. We checked and corrected all of this.

## Results
In 169 pairs the light is nearly steady between the eclipses, in 15 it changes all the time, and two look like stars that touch. 18 pairs are so faint for their distance that both stars should be red dwarfs. For the third stars we compared the eclipse times with the outer orbit in Gaia's data (in nos. 14 and 109 with our own fit to Gaia's single positions). We did the same with 3,000 orbits of other Gaia stars. At most 0.1 % of them fit as well in the strong cases, up to 3 % in the likely ones and 21 % in the one that is only possible. Depths below are the light lost in the middle of the eclipse.

| No. | Gaia DR4 | RA, Dec (deg) | Period (d) | Main eclipse (%) | Second eclipse (%) | Second telescope | Noticed before | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | 531258802793821312 | 1.47513, +71.16116 | 3.67824 | 7.6 | 7.6 | Gaia (one visit) and ZTF |  | or 1.8391 days |
| 2 | 2544849040064039680 | 2.18289, -1.25834 | 6.48581 | 15 | 9.9 | Gaia and ZTF | marked by a computer as possibly eclipsing |  |
| 3 | 564616130149808768 | 2.46936, +79.40371 | 0.81847 | 11 | 11 | Gaia and ZTF | the period, as something else | times shift, cause open; or 0.4092 days |
| 4 | 531090508794433664 | 4.28569, +70.72510 | 3.20724 | 4.1 | 4.1 | Gaia and ZTF | the period, as something else | or 1.6036 days |
| 5 | 537659747173685632 | 7.18155, +73.03338 | 3.50783 | 4.0 | 0.7 | Gaia and ZTF | the period, as something else |  |
| 6 | 536455953734923136 | 7.36686, +71.98377 | 3.67124 | 52 | 48 | Gaia and ZTF |  | companion 1.4″ |
| 7 | 4901012783766686208 | 8.57731, -62.50869 | 1.50026 | 17 | 6.9 | Gaia | variable star |  |
| 8 | 5004470780625585920 | 9.08925, -35.27105 | 1.55426 | 51 | 45 | Gaia | variable star | companion 0.8″ |
| 9 | 4908185894547353728 | 9.20374, -57.32721 | 12.86138 | 20 | 18 | Gaia | one dip, Juenemann 2026 |  |
| 10 | 2529216840871959296 | 10.90915, -3.28931 | 1.00375 | 46 | 44 | Gaia and ZTF | marked by a computer as possibly eclipsing; variable star | companion 1.1″ |
| 11 | 387360012345109632 | 11.11912, +42.67053 | 1.27147 | 49 | 44 | Gaia and ZTF | the period, as something else | companion 0.8″ |
| 12 | 4902627382231528064 | 13.02147, -61.43861 | 1.55215 | 19 | 9.5 | Gaia | variable star; the period, as something else | companion 1.3″ |
| 13 | 408302169806456576 | 28.96771, +53.95671 | 1.70813 | 3.3 | 2.9 | Gaia | outer orbit in Gaia DR4; signal of a planet search | third star? (Gaia only); or 0.8541 days |
| 14 | 4937103668834029568 | 28.97723, -52.18334 | 1.85208 | 2.8 | 2.0 | Gaia |  | third star (likely) |
| 16 | 99278001543900544 | 34.55172, +20.75027 | 0.85989 | 23 | 4.6 | Gaia and ZTF | variable star |  |
| 17 | 337837630674687616 | 36.83552, +39.66992 | 3.43848 | 29 | 5.0 | Gaia (weak) and ZTF | marked by a computer as possibly eclipsing; variable star | companion 1.5″ |
| 18 | 545872927231235456 | 37.88193, +72.37018 | 1.24700 | 25 | 24 | Gaia | variable star; signal of a planet search |  |
| 19 | 561718607775159296 | 40.62054, +78.69286 | 1.25602 | 33 | 24 | Gaia | variable star | companion 1.5″ |
| 20 | 4612138815358733440 | 46.25177, -87.94396 | 0.28367 | 45 | 37 | Gaia | variable star; signal of a planet search | companion 0.6″ |
| 21 | 549336595017278080 | 46.86568, +77.38138 | 4.04112 | 8.2 | 2.1 | Gaia and ZTF | the period, as something else |  |
| 23 | 4736051679862542336 | 51.29191, -51.95477 | 4.41367 | 9.8 | 3.7 | Gaia (one visit) | variable star |  |
| 25 | 236067040568014464 | 51.78753, +40.29081 | 4.43300 | 50 | 44 | Gaia (weak) and ZTF | the period, as something else |  |
| 26 | 4737435758842373760 | 52.19808, -49.98267 | 0.98212 | 19 | 15 | Gaia | variable star | times shift, cause open; companion 1.4″ |
| 27 | 4860943212796786432 | 52.30055, -35.37535 | 1.93458 | 29 | 21 | Gaia |  | companion 3.7″ |
| 29 | 167851277595858304 | 57.19510, +29.36411 | 3.68456 | 26 | 23 | Gaia | the period, as something else; signal of a planet search |  |
| 30 | 230972350362475904 | 58.11206, +41.34847 | 4.80919 | 4.9 | 0.6 | Gaia and ZTF | marked by a computer as possibly eclipsing; variable star |  |
| 31 | 162570185809064320 | 61.76423, +26.19842 | 1.23566 | 2.2 | 0.1 | Gaia and ZTF |  |  |
| 32 | 162159002819008896 | 61.98193, +25.10559 | 8.32255 | 6.2 | 6.1 | Gaia and ZTF |  | or 4.1613 days |
| 35 | 165142111006688000 | 67.06240, +30.05768 | 2.76968 | 3.3 | – | Gaia and ZTF | raw signal, Planodia (planet search) | or 5.5394 days |
| 37 | 4612373011333575296 | 68.42596, -87.53012 | 6.87514 | 14 | 11 | Gaia | variable star |  |
| 38 | 151053179462313216 | 68.53781, +25.80306 | 2.66655 | 2.4 | 0.6 | Gaia | variable star |  |
| 39 | 482330569714157056 | 71.28025, +65.31863 | 1.40867 | 4.0 | 0.3 | Gaia | the period, as something else; marked by a computer as possibly eclipsing | companion 1.4″ |
| 40 | 153577829959361792 | 73.14808, +26.49545 | 8.41367 | 6.0 | 5.8 | Gaia (one visit) | marked by a computer as possibly eclipsing | or 4.2068 days |
| 41 | 283994335811260160 | 76.22655, +59.31556 | 6.25291 | 41 | 38 | Gaia and ZTF | variable star |  |
| 42 | 4771270652207618816 | 77.57233, -52.40286 | 12.18964 | 34 | 22 | Gaia (one visit) | marked by a computer as possibly eclipsing |  |
| 45 | 4825730906242252544 | 78.62248, -34.67690 | 2.35782 | 46 | 11 | Gaia | marked by a computer as possibly eclipsing | companion 2.0″ |
| 46 | 4771185921093037824 | 79.06080, -52.95105 | 3.64047 | 12 | 3.5 | Gaia | marked by a computer as possibly eclipsing |  |
| 47 | 284472593300929920 | 80.23247, +60.29380 | 0.93051 | 47 | 20 | Gaia and ZTF | the period, as something else |  |
| 48 | 280225420404392448 | 80.58280, +57.90466 | 13.22255 | 49 | 48 | Gaia (one visit) | the period, as something else |  |
| 49 | 4648000864565465728 | 84.03416, -77.41022 | 0.88744 | 1.2 | 0.2 | Gaia | the period, as something else |  |
| 50 | 4648727538678772480 | 84.18269, -74.90470 | 1.57048 | 16 | 4.8 | Gaia | planet candidate, Roth et al. 2026 |  |
| 52 | 4660011276774773376 | 86.72099, -65.58495 | 3.97854 | 5.2 | 1.7 | Gaia (weak) | marked by a computer as possibly eclipsing | companion 0.3″ |
| 53 | 3315019968538884352 | 88.72818, +1.10414 | 3.94145 | 5.7 | 4.8 | Gaia (one visit) | variable star | companion 1.1″; or 1.9707 days |
| 54 | 3024194985464983296 | 89.91874, -4.40827 | 5.23851 | 7.2 | 5.3 | Gaia (one visit) and ZTF |  |  |
| 55 | 5572085137250380928 | 90.17638, -43.12346 | 5.32674 | 7.4 | 0.7 | Gaia | variable star | companion 1.0″ |
| 56 | 5210736378859262208 | 90.32371, -80.76755 | 12.66105 | 36 | 23 | Gaia (one visit) |  | times shift, cause open |
| 58 | 3315234132789661824 | 91.31429, +1.54228 | 9.09946 | 2.8 | – | Gaia and ZTF | variable star | times shift, cause open; or 18.1989 days |
| 59 | 3005095403339343872 | 91.73552, -10.00481 | 0.36749 | 9.0 | 5.0 | Gaia | variable star | companion 0.2″ |
| 61 | 3440680472418758656 | 95.34697, +34.68697 | 7.27841 | 11 | 4.3 | Gaia (one visit) and ZTF |  |  |
| 65 | 2938610924507622656 | 98.64415, -21.72159 | 0.45697 | 1.6 | 0.8 | Gaia | the period, as something else; marked by a computer as possibly eclipsing |  |
| 66 | 5555744848275214848 | 98.80053, -45.32138 | 5.22601 | 3.9 | 3.5 | Gaia | variable star | or 2.6130 days |
| 67 | 1113267175370082048 | 99.70344, +72.27748 | 0.94296 | 6.9 | 4.5 | Gaia | the period, as something else |  |
| 69 | 938434827871721984 | 99.74803, +34.05827 | 4.67120 | 7.7 | 1.6 | Gaia |  |  |
| 70 | 2939322549050428032 | 100.44409, -19.82342 | 3.80337 | 1.1 | 1.1 | Gaia | raw signal, Planodia (planet search); variable star; outer orbit or curved path in Gaia DR4 | third star? (Gaia only); or 1.9017 days |
| 71 | 5552874332652646144 | 100.84381, -45.92784 | 10.26245 | 19 | 1.4 | Gaia (one visit) |  |  |
| 75 | 2919455782683228416 | 102.55696, -26.08362 | 3.07697 | 4.2 | 0.4 | Gaia (one visit) |  |  |
| 77 | 5286681777294391680 | 104.87390, -63.19193 | 8.34160 | 12 | 11 | Gaia | marked by a computer as possibly eclipsing |  |
| 80 | 3363837322741554048 | 110.05336, +20.47423 | 1.56489 | 5.0 | 3.4 | ZTF | the period, as something else; variable star; possible double star |  |
| 81 | 3166712514425707136 | 111.16612, +14.11776 | 9.57402 | 6.9 | 6.5 | Gaia | marked by a computer as possibly eclipsing | or 4.7870 days |
| 82 | 5281311071013285888 | 111.41122, -65.91331 | 1.68071 | 41 | 30 | Gaia | the period, as something else |  |
| 83 | 5507001814190117120 | 111.46176, -48.10601 | 9.97967 | 6.4 | 5.6 | Gaia (one visit) |  | eclipses drift apart |
| 85 | 3042589299604380288 | 117.35572, -8.07998 | 3.29788 | 7.8 | 3.1 | Gaia and ZTF | raw signal, Planodia (planet search); variable star |  |
| 86 | 5492894014855032320 | 117.48576, -51.23927 | 1.01262 | 22 | 5.1 | Gaia | the period, as something else |  |
| 87 | 5512712299629353088 | 119.43153, -53.09819 | 10.65963 | 11 | 8.4 | Gaia (one visit) |  |  |
| 88 | 3042777590970244096 | 119.53079, -7.90845 | 5.68727 | 10 | 0.9 | Gaia (one visit) |  |  |
| 89 | 5269286266392485888 | 119.77907, -71.76195 | 2.55900 | 6.8 | 2.8 | Gaia | planet candidate, Roth et al. 2026 |  |
| 90 | 5320247324672920704 | 120.22153, -54.44459 | 4.87274 | 18 | 8.6 | Gaia | planet candidate, Roth et al. 2026; signal of a planet search; marked by a computer as possibly eclipsing |  |
| 92 | 3082837781731053056 | 120.83029, -1.57986 | 10.64327 | 6.5 | 3.8 | Gaia (one visit) | marked by a computer as possibly eclipsing |  |
| 93 | 5289593043567852544 | 120.89798, -62.39404 | 7.82073 | 23 | 21 | Gaia (one visit) | outer orbit in Gaia DR4; marked by a computer as possibly eclipsing | third star (likely); eclipses probably grow |
| 96 | 5213700696568471808 | 123.06162, -75.43893 | 5.43537 | 15 | 2.5 | Gaia |  |  |
| 97 | 3067684930949031680 | 123.09568, -4.92816 | 1.40834 | 20 | 19 | Gaia and ZTF | variable star; marked by a computer as possibly eclipsing | companion 1.3″ |
| 98 | 5728514443242059264 | 123.31879, -10.33343 | 5.68123 | 4.9 | 4.9 | Gaia | variable star | or 2.8406 days |
| 99 | 5210165526165015296 | 125.81990, -77.38013 | 0.27101 | 15 | 6.8 | Gaia | the period, as something else | eclipses drift apart; companion 1.2″ |
| 104 | 5216311555649033728 | 130.84948, -76.29738 | 0.63458 | 54 | 22 | Gaia | raw signal, Planodia (planet search) | companion 0.3″ |
| 107 | 5302998289341675776 | 135.32165, -60.13535 | 3.61928 | 1.6 | 0.2 | TESS only | marked by a computer as possibly eclipsing | doubtful |
| 108 | 5216918486068692608 | 135.57408, -74.45298 | 0.49077 | 24 | 12 | Gaia | the period, as something else | companion 0.3″ |
| 109 | 5731258686825249152 | 137.68692, -15.53681 | 0.62048 | 19 | 17 | Gaia and ZTF | the period, as something else; variable star | third star (possible); companion 1.5″ |
| 110 | 5299855747675066752 | 137.88723, -60.14407 | 4.69709 | 4.8 | 3.3 | Gaia | outer orbit in Gaia DR4; marked by a computer as possibly eclipsing | third star? (Gaia only) |
| 111 | 5430676981163971584 | 139.64749, -38.03754 | 1.58593 | 45 | 44 | Gaia |  | companion 0.8″ |
| 113 | 5427583294744718336 | 140.27319, -41.96723 | 9.18014 | 35 | 19 | TESS only |  | times shift, cause open |
| 115 | 5631334073660903552 | 141.27906, -31.94218 | 0.89376 | 58 | 27 | Gaia | the period, as something else | companion 0.6″ |
| 116 | 5247596234875685504 | 142.29049, -66.41711 | 4.62821 | 10 | 1.1 | Gaia |  |  |
| 117 | 5247474051648240768 | 143.98513, -66.57027 | 0.72167 | 4.5 | 2.8 | Gaia | the period, as something else |  |
| 118 | 5424704434010601856 | 144.02083, -43.72969 | 1.39911 | 1.6 | 0.2 | Gaia | the period, as something else; signal of a planet search; outer orbit or curved path in Gaia DR4 | third star (likely) |
| 119 | 5243779211540098048 | 144.88145, -68.84226 | 4.83013 | 6.0 | 0.6 | Gaia | planet candidate, Roth et al. 2026 |  |
| 120 | 5249807662009651328 | 146.12114, -63.98401 | 4.93175 | 48 | 32 | Gaia | planet candidate, Roth et al. 2026 |  |
| 122 | 5438359131469533824 | 147.14114, -33.77447 | 2.00968 | 18 | 2.4 | Gaia (weak) |  | doubtful |
| 123 | 5432046525978428288 | 148.36747, -39.33111 | 0.80101 | 5.2 | 4.7 | Gaia | the period, as something else; marked by a computer as possibly eclipsing | companion 1.1″ |
| 124 | 5246530842482061696 | 149.54384, -64.65485 | 0.47420 | 28 | 12 | Gaia | the period, as something else | companion 0.5″ |
| 127 | 5415519079507387520 | 151.98589, -42.64245 | 0.34132 | 1.4 | 0.8 | Gaia | the period, as something else; outer orbit or curved path in Gaia DR4 | third star (strong) |
| 128 | 810607633248654592 | 153.66515, +47.56398 | 3.03774 | 25 | 6.5 | Gaia and ZTF | the period, as something else; possible double star | companion 0.8″ |
| 129 | 5667974920697772672 | 155.55938, -20.82693 | 1.61321 | 29 | 29 | Gaia | variable star; marked by a computer as possibly eclipsing | companion 0.6″ |
| 130 | 5440906253231064448 | 157.54736, -38.85333 | 0.27521 | 45 | 40 | Gaia | the period, as something else | companion 0.8″ |
| 131 | 5232130916640664320 | 157.75699, -70.34402 | 3.09435 | 2.3 | 2.3 | Gaia | the period, as something else; marked by a computer as possibly eclipsing; outer orbit or curved path in Gaia DR4 | third star? (Gaia only) |
| 132 | 5364554997578622467 | 160.29081, -47.97372 | 2.70158 | 18 | 1.6 | TESS only |  | doubtful |
| 133 | 5390957467209975552 | 162.06192, -43.91962 | 4.61147 | 7.1 | 5.1 | Gaia | variable star; outer orbit or curved path in Gaia DR4 | third star? (Gaia only) |
| 134 | 3872580734435318016 | 163.77847, +12.67011 | 1.51632 | 12 | 12 | Gaia and ZTF | the period, as something else; marked by a computer as possibly eclipsing | or 0.7582 days |
| 135 | 5401343007367289600 | 163.94159, -35.31495 | 3.64545 | 2.9 | 2.7 | Gaia | outer orbit in Gaia DR4 | third star (likely); or 1.8227 days |
| 136 | 5227897693791499776 | 167.50956, -72.31575 | 0.83532 | 15 | 13 | Gaia |  |  |
| 137 | 5403312335771429760 | 167.59780, -33.08721 | 2.94415 | 16 | 1.9 | Gaia | planet candidate, Roth et al. 2026 |  |
| 138 | 3790698041930858496 | 169.17483, -2.49954 | 8.59198 | 17 | 16 | Gaia (one visit) | planet candidate, Lafarga et al. 2026; signal of a planet search |  |
| 139 | 763944840802577280 | 170.06006, +37.59852 | 0.85266 | 25 | 15 | Gaia | variable star | companion 2.0″ |
| 140 | 5383136945939429504 | 171.26767, -41.52688 | 0.47271 | 1.8 | 1.1 | Gaia |  | companion 1.4″ |
| 141 | 5375241185445258880 | 173.23489, -46.65475 | 1.56545 | 13 | 1.7 | Gaia | possible double star, Li et al. 2025 |  |
| 142 | 5369948514433764096 | 173.94520, -50.21832 | 2.88687 | 48 | 47 | Gaia |  | companion 0.2″ |
| 143 | 5224396195925761664 | 177.43362, -76.90001 | 8.06473 | 25 | 22 | Gaia |  |  |
| 144 | 5191111814291851264 | 179.76271, -84.61311 | 11.49969 | 7.0 | 5.0 | Gaia (one visit) |  |  |
| 145 | 5841534068101605120 | 181.14741, -73.91192 | 1.25901 | 9.9 | 1.3 | Gaia |  |  |
| 146 | 3706495242452950656 | 188.34565, +2.87486 | 2.94507 | 23 | 3.8 | Gaia | variable star |  |
| 147 | 5770285611536916736 | 190.31779, -84.92001 | 3.40353 | 5.2 | 1.0 | Gaia |  |  |
| 148 | 1726859947172516096 | 192.20277, +85.23731 | 0.30152 | 2.6 | 2.0 | Gaia | the period, as something else; one dip in Gaia data; outer orbit or curved path in Gaia DR4 | third star (strong); companion 5.3″ |
| 149 | 6133948597093511808 | 193.95750, -47.41691 | 0.83774 | 13 | 3.5 | Gaia | the period, as something else | companion 5.2″ |
| 150 | 6084659041308624896 | 193.95976, -50.09105 | 1.44452 | 9.7 | 5.3 | Gaia (weak) | variable star | companion 0.5″ |
| 151 | 6135953595197307008 | 194.94219, -43.50893 | 2.29586 | 13 | 10 | Gaia |  |  |
| 152 | 6182408133269317760 | 197.78671, -30.66963 | 1.43733 | 42 | 16 | Gaia |  | companion 1.8″ |
| 153 | 6080636203131261056 | 199.45138, -51.47566 | 0.60804 | 31 | 11 | Gaia | the period, as something else; signal of a planet search |  |
| 154 | 5769571547451666944 | 202.60171, -85.07329 | 5.49663 | 27 | 11 | Gaia |  |  |
| 155 | 6168570538917130368 | 203.83915, -32.82331 | 1.95464 | 16 | 3.0 | Gaia | variable star | times shift, cause open |
| 156 | 6070459157871648128 | 205.82697, -49.91491 | 6.58773 | 15 | 12 | Gaia | variable star |  |
| 157 | 6114902895328358912 | 206.71114, -38.72764 | 0.55752 | 3.5 | 2.8 | Gaia |  | times shift, cause open |
| 158 | 1451449391271022720 | 207.17552, +26.96258 | 1.35895 | 17 | 16 | Gaia and ZTF | the period, as something else; variable star | companion 1.3″ |
| 159 | 5846830209447125760 | 207.84382, -70.36075 | 6.39133 | 50 | 34 | Gaia |  |  |
| 160 | 6113761945864162304 | 208.03030, -40.68113 | 0.36130 | 0.9 | 0.8 | Gaia | the period, as something else; outer orbit or curved path in Gaia DR4 | third star (likely) |
| 161 | 5846827117070470272 | 208.31450, -70.39836 | 3.73328 | 13 | 2.0 | Gaia |  |  |
| 162 | 1509228937761357056 | 208.84480, +47.60776 | 1.59486 | 27 | 27 | Gaia |  | companion 1.3″ |
| 163 | 5796659493875739904 | 216.21049, -72.85783 | 1.65099 | 39 | 31 | Gaia |  | companion 1.8″ |
| 164 | 1284650595413014912 | 218.02147, +31.31576 | 2.83554 | 14 | 13 | Gaia (one visit) and ZTF | the period, as something else; marked by a computer as possibly eclipsing; outer orbit or curved path in Gaia DR4 | third star? (Gaia only) |
| 165 | 6104892318701430784 | 220.22719, -39.73132 | 1.58147 | 19 | 3.0 | Gaia | the period, as something else |  |
| 167 | 6004940943601393664 | 225.79961, -40.93030 | 8.12793 | 7.8 | 7.4 | Gaia | variable star; signal of a planet search | companion 2.4″; or 4.0640 days |
| 168 | 5903635756160735872 | 226.60785, -46.94178 | 6.20426 | 7.9 | 6.6 | Gaia |  |  |
| 169 | 5903294529608764288 | 227.55987, -48.05521 | 0.35997 | 3.4 | 1.7 | Gaia | the period, as something else; signal of a planet search |  |
| 170 | 5779541884537958656 | 228.84859, -78.55066 | 0.54280 | 47 | 17 | Gaia |  | companion 0.8″ |
| 171 | 1595746479801421184 | 229.94889, +51.48239 | 0.73194 | 24 | 22 | Gaia | variable star | companion 2.2″ |
| 174 | 6010347104840854400 | 238.64100, -37.53036 | 4.68296 | 37 | 18 | Gaia | planet candidate, Roth et al. 2026 |  |
| 175 | 5765690202688140288 | 238.83584, -86.24565 | 1.07235 | 15 | 12 | Gaia (weak) |  |  |
| 176 | 6022532201948366848 | 242.64739, -36.42780 | 8.28102 | 20 | 16 | TESS only |  |  |
| 177 | 6036775481728761728 | 242.68268, -30.95292 | 0.66161 | 10 | 3.1 | Gaia | variable star | companion 2.2″ |
| 178 | 5931249647159738880 | 245.60618, -57.16804 | 5.07137 | 17 | 14 | Gaia | variable star; marked by a computer as possibly eclipsing |  |
| 179 | 6017309315538795648 | 247.17185, -39.52450 | 2.65284 | 56 | 14 | Gaia |  |  |
| 181 | 6024471499939024256 | 248.60981, -32.68754 | 1.73421 | 8.1 | 2.8 | Gaia | the period, as something else | companion 1.4″ |
| 182 | 5927865453398934656 | 248.62465, -58.76586 | 5.76876 | 9.7 | 9.4 | Gaia |  | or 2.8844 days |
| 184 | 5930437245491370880 | 248.84054, -54.55260 | 2.68764 | 6.0 | 5.8 | Gaia | variable star; marked by a computer as possibly eclipsing; outer orbit or curved path in Gaia DR4 | third star? (Gaia only); or 1.3438 days |
| 186 | 5930170923105893888 | 250.23628, -55.13579 | 1.20333 | 17 | 5.6 | Gaia |  |  |
| 187 | 5767803498396555648 | 250.64640, -83.95041 | 6.79087 | 39 | 12 | Gaia | planet candidate, Roth et al. 2026 |  |
| 188 | 5929402330149718528 | 251.11792, -55.48460 | 4.46856 | 5.2 | 3.2 | Gaia |  |  |
| 189 | 5914710690109994240 | 252.73444, -60.60233 | 0.58889 | 17 | 6.2 | Gaia | the period, as something else |  |
| 190 | 5929658344555562112 | 253.67163, -55.00915 | 7.27485 | 33 | 25 | Gaia |  |  |
| 191 | 5917681742347334528 | 254.84951, -55.14943 | 3.85010 | 11 | 1.2 | Gaia | variable star |  |
| 192 | 5935793413299418752 | 255.07055, -53.58350 | 1.85859 | 39 | 38 | Gaia | variable star |  |
| 193 | 1407981096712650240 | 255.25813, +47.26758 | 1.73686 | 23 | 14 | Gaia and ZTF | the period, as something else | companion 1.0″ |
| 194 | 5914527174743587328 | 255.45318, -60.55024 | 9.23413 | 26 | 24 | Gaia | planet candidate, Roth et al. 2026; variable star | times shift, cause open |
| 195 | 5916850305388943744 | 256.69090, -57.37980 | 0.32169 | 37 | 17 | Gaia |  | eclipses drift apart; companion 0.4″ |
| 196 | 5916446131782798592 | 258.25735, -57.13540 | 6.17405 | 9.2 | 8.5 | Gaia |  | companion 0.5″; or 3.0870 days |
| 197 | 5800940850415970176 | 262.66845, -77.15068 | 11.66830 | 28 | 10 | Gaia | planet candidate, Roth et al. 2026; variable star |  |
| 198 | 5921129840836296960 | 265.35230, -55.52122 | 2.63376 | 5.7 | 3.4 | Gaia | variable star |  |
| 199 | 5919420894834052736 | 265.68106, -57.23470 | 7.37574 | 10 | 10 | Gaia | variable star; the period, as something else | or 3.6879 days |
| 200 | 5911341923913109376 | 266.12995, -61.88838 | 0.55901 | 24 | 22 | Gaia | possible double star, Medan and Lépine 2023 | companion 0.7″ |
| 201 | 5947607833180372736 | 269.59391, -49.06676 | 4.75685 | 7.0 | 5.3 | Gaia | the period, as something else |  |
| 202 | 4528726977057726464 | 274.44296, +20.58074 | 1.27864 | 47 | 10 | Gaia (weak) |  | companion 0.3″ |
| 203 | 2267151302407966976 | 277.86828, +73.43910 | 0.28133 | 24 | 12 | Gaia and ZTF | the period, as something else | companion 0.8″ |
| 204 | 4538732807752853632 | 279.96779, +27.22144 | 1.43344 | 19 | 15 | Gaia | the period, as something else | companion 2.8″ |
| 206 | 6742965686831722368 | 290.63916, -34.93761 | 7.92065 | 29 | 9.0 | Gaia (one visit) |  |  |
| 207 | 6757861801643075456 | 290.74138, -31.12042 | 0.45761 | 19 | 7.7 | Gaia | the period, as something else; variable star |  |
| 208 | 6713662946036722944 | 291.49090, -40.90019 | 10.69085 | 11 | 8.8 | Gaia (one visit) | raw signal, Planodia (planet search); marked by a computer as possibly eclipsing |  |
| 209 | 6758264463422288000 | 291.55392, -30.64598 | 0.36690 | 1.4 | 1.3 | Gaia | the period, as something else; signal of a planet search |  |
| 210 | 6416265426047749760 | 295.16784, -72.45422 | 9.47629 | 23 | 4.2 | Gaia | raw signal, Planodia (planet search) |  |
| 211 | 6689614255914946560 | 295.20229, -41.10433 | 1.12537 | 26 | 21 | Gaia | variable star | companion 2.2″ |
| 212 | 6690659410434574464 | 298.06573, -38.77312 | 0.35529 | 57 | 28 | Gaia | the period, as something else; signal of a planet search | companion 0.5″ |
| 213 | 6697510879706371200 | 301.88545, -36.32836 | 0.48238 | 4.1 | 4.0 | TESS only |  | companion 0.2″; or 0.2412 days |
| 215 | 6348165627191423232 | 311.36899, -82.62571 | 0.84968 | 25 | 6.7 | Gaia | variable star | companion 2.6″ |
| 217 | 6780556821152476160 | 314.34232, -34.16600 | 4.66045 | 29 | 11 | Gaia (one visit) |  |  |
| 218 | 6478324714176371840 | 315.51968, -49.20830 | 1.15936 | 6.5 | 5.9 | Gaia | variable star | times shift, cause open; companion 0.6″; or 0.5797 days |
| 219 | 2272358967433273600 | 320.71085, +70.51153 | 4.69425 | 30 | 30 | Gaia and ZTF | variable star |  |
| 220 | 6560885805356182400 | 330.08242, -47.74794 | 6.95645 | 35 | 20 | Gaia |  |  |
| 221 | 1948803241190480384 | 330.74569, +36.02027 | 1.76122 | 41 | 23 | Gaia and ZTF | variable star | companion 1.6″ |
| 222 | 1954604401979476352 | 332.20903, +36.29183 | 0.40512 | 7.5 | 4.5 | Gaia and ZTF | the period, as something else |  |
| 223 | 1898517901528336512 | 332.67474, +31.63862 | 1.45279 | 3.9 | 3.3 | Gaia | the period, as something else; signal of a planet search | companion 0.5″; or 0.7264 days |
| 224 | 2226254452020095872 | 337.13284, +69.68391 | 2.60241 | 1.6 | 0.1 | Gaia and ZTF |  |  |
| 225 | 2225502351706893184 | 344.90159, +69.04211 | 0.75828 | 18 | 4.7 | Gaia and ZTF | the period, as something else; marked by a computer as possibly eclipsing | companion 0.2″ |
| 226 | 1930030488893544960 | 346.33560, +40.29400 | 4.65457 | 4.9 | 2.6 | ZTF | signal dropped by the Ogiebo Survey (planet search) |  |
| 227 | 1930427172072956800 | 346.93399, +40.71673 | 1.71089 | 13 | 12 | Gaia and ZTF | variable star | companion 0.8″; or 0.8554 days |
| 228 | 6493808758472867840 | 347.92115, -56.06148 | 0.85705 | 1.0 | 0.8 | Gaia | outer orbit in Gaia DR4 | third star (likely) |
| 230 | 6487253676305226368 | 351.03637, -61.74406 | 1.51664 | 33 | 33 | Gaia | variable star | companion 1.0″ |
| 231 | 1923132221660297216 | 351.06558, +39.52840 | 2.67285 | 14 | 12 | Gaia |  |  |
| 232 | 6341693214558367616 | 351.60078, -87.75733 | 0.44266 | 38 | 24 | Gaia (weak) | variable star | companion 0.5″ |
| 233 | 2214456722314594048 | 353.93533, +69.42201 | 3.41159 | 7.1 | 0.6 | Gaia (one visit) and ZTF |  |  |

## Discussion
We have no spectra of these pairs, so the masses are not known. Five pairs are seen by TESS alone, and in six more Gaia shows the eclipses only weakly. The two programs use the same TESS images. In six of the nine pairs with a third star (nos. 14, 127, 135, 148, 160 and 228) most of the light seems to come from the third star. The pairs keep the numbers of our first list of 234. 48 of these are missing, among them the last one, because earlier lists already name them as eclipsing pairs with their period. The eclipses of no. 93 probably grow by about 2 % of their depth every year, as if the third star slowly tilted the orbit. No other telescope has confirmed this yet. A few spectra per pair would give the masses.
