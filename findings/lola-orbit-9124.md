---
id: lola-orbit-9124
name: One lunar orbit contains both extremes in NASA’s laser altitude archive
short_description: Two readings 53 minutes apart set the database limits. Both miss the local terrain by several kilometres.
claim: Two returns from LRO orbit 9124 pass the LOLA quality-byte test and match both global topography limits in the PDS point service, but disagree with Kaguya terrain by over 6 km each.
claim_type: correction
kind: correction
uat:
  - Lunar surface
  - Astronomy databases
moving: false
discoverer: Naelis (@NaelisSegal)
discovered_date: '2026-12-30'
status: candidate
viewer: data-plot
identifiers:
  - LOLARDR_111661400_DAT
  - LRO orbit 9124
summary_rows:
  - label: Observation
    value: 15 June 2011
  - label: Global limits
    value: −10.344 and +12.565 km
  - label: Pulses with a split over 1 km
    value: 4,903 of 114,017
    dim: among pulses with at least two accepted returns
credit:
  observed_by: NASA LRO/LOLA and JAXA SELENE (Kaguya) Terrain Camera
  measured_by: OpenAI Codex, directed by Naelis
  found_by: OpenAI Codex, directed by Naelis, with diagnostic suggestions from Claude Opus 5.6
data:
  survey: Lunar Orbiter Laser Altimeter
  release: LRO-L-LOLA-3-RDR-V1.0, product LOLARDR_111661400 version 1.1
  usage_rules: Credit NASA PDS, the LOLA team and JAXA/SELENE.
reproduce:
  command: python3 findings/code/lola-orbit-9124/verify.py
  files:
    - path: findings/code/lola-orbit-9124/profile.csv
      label: The numbers in the chart
    - path: findings/code/lola-orbit-9124/verify.py
      label: Download four orbit files, compare beams and rebuild the plot
  data_inputs: NASA PDS LOLA RDR files in LRO_SM_10 and the GDS global limits query. Requires NumPy and requests. Kaguya tiles are linked separately below.
known_check:
  date: '2026-12-30'
  sources:
    - Skydex findings and GitHub pull requests
    - PDS LOLA release notes, product labels and GDS global parameters
    - NASA NTRS, OpenAlex and Zenodo searches for the product stem and LOLA with orbit 9124
    - Web searches for LOLARDR_111661400, orbit 9124 and the two extreme elevations
  result: PDS documents earlier filtering and attitude revisions. I found no report tying these two limits to this file. Priority remains open.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/lola-orbit-9124/profile.csv", "x": "minute", "y": ["low_km", "median_km", "high_km"]}
    mode: "scatter"
    x_label: "Minutes since start"
    y_label: "Elevation (km)"
    series:
      - label: "Lowest"
        style: points
        points:
          [[0, -1.05], [1, -1.28], [2, -1.78], [3, -4.05], [4, -8.25], [5, -10.09], [6, -6.9], [7, -1.8],
           [8, -2.04], [9, -7.32], [10, -8.47], [11, -8.99], [12, -8.24], [13, -9.56], [14, -9.35], [15, -8.98],
           [16, -9.15], [17, -8.43], [18, -9.01], [19, -8.81], [20, -7.64], [21, -6.87], [22, -7.62], [23, -9.07],
           [24, -6.96], [25, -7.49], [26, -8.11], [27, -8.73], [28, -8.21], [29, -8.35], [30, -9.07], [31, -9.37],
           [32, -8.54], [33, -7.83], [34, -7.25], [35, -8.68], [36, -10.27], [37, -10.25], [38, -10.09], [39, -9.24],
           [40, -7.07], [41, -6.93], [42, -5.56], [43, -5.78], [44, -7.98], [45, -10.34], [46, -9.78], [47, -7.58],
           [48, -8.17], [49, -7.77], [50, -8.69], [51, -7.26], [52, -7.54], [53, -9.23], [54, -9.87], [55, -6.25],
           [56, -6.06], [57, -5.26], [58, -5.06], [59, -6.6], [60, -8.08], [61, -8.79], [62, -9.24], [63, -6.78],
           [64, -6.39], [65, -6.9], [66, -7.04], [67, -9.25], [68, -7.72], [69, -8.01], [70, -7.12], [71, -10.22],
           [72, -5.79], [73, -6.85], [74, -8.6], [75, -7.26], [76, -6.9], [77, -8.92], [78, -8.7], [79, -8.09],
           [80, -8.21], [81, -10.21], [82, -10.19], [83, -8.66], [84, -9.45], [85, -8.54], [86, -9.57], [87, -9.47],
           [88, -10.34], [89, -9.05], [90, -8.25], [91, -8.79], [92, -8.76], [93, -8.94], [94, -10.32], [95, -9.74],
           [96, -10.17], [97, -10], [98, -10.28], [99, -9.94], [100, -9.47], [101, -9.9], [102, -10.06], [103, -6.35],
           [104, -6.6], [105, -7.12], [106, -7.11], [107, -7.37], [108, -5.47], [109, -3.63], [110, -0.68], [111, -0.62],
           [112, -3.52], [113, 1.12]]
      - label: "Median"
        style: points
        points:
          [[0, -0.37], [1, -0.75], [2, -1.51], [3, -1.69], [4, -1.72], [5, -1.75], [6, -1.78], [7, -1.72],
           [8, -1.94], [9, -2], [10, -2.23], [11, -2.27], [12, -2.29], [13, -2.26], [14, -2.27], [15, -2.2],
           [16, -2.08], [17, -1.75], [18, -1.69], [19, -1.64], [20, -1.03], [21, -0.4], [22, -1.55], [23, -0.57],
           [24, -0.09], [25, -0.67], [26, -0.65], [27, -1.35], [28, -1.28], [29, -0.9], [30, -2.41], [31, -0.92],
           [32, -0.81], [33, -0.81], [34, -0.13], [35, -1.58], [36, -3.41], [37, -3.34], [38, -3.34], [39, -2.17],
           [40, 0.14], [41, 0.83], [42, 2.06], [43, 0.81], [44, -0.58], [45, -3.3], [46, -0.88], [47, -0.41],
           [48, -1.01], [49, -0.75], [50, -0.81], [51, -0.64], [52, -0.25], [53, 0.09], [54, -0.24], [55, 0.84],
           [56, 0.91], [57, 1.62], [58, 2.68], [59, -1.1], [60, -0.9], [61, -0.15], [62, -1.65], [63, 0.31],
           [64, 0.78], [65, 0.22], [66, 0.18], [67, -0.99], [68, -1.65], [69, -0.81], [70, -0.72], [71, -3.19],
           [72, 0.83], [73, 0.72], [74, -1.76], [75, -0.18], [76, -0.19], [77, -1.36], [78, -1.28], [79, 0.49],
           [80, -0.68], [81, -3.01], [82, -2.79], [83, -3], [84, 0.03], [85, -2.1], [86, -2.45], [87, -4.63],
           [88, -3.99], [89, -1.91], [90, 1.48], [91, -0.95], [92, -0.83], [93, -0.08], [94, 2.65], [95, 1.74],
           [96, 2.54], [97, 2.08], [98, 1.08], [99, 0.94], [100, 0.67], [101, 1.07], [102, 1.71], [103, 0.67],
           [104, 1.13], [105, -0.14], [106, 1.29], [107, 1.12], [108, 0.77], [109, 2.24], [110, -0.01], [111, -0.04],
           [112, -0.44], [113, 1.16]]
      - label: "Highest"
        style: points
        points:
          [[0, 7.67], [1, 7.46], [2, 6.36], [3, 6.62], [4, 6.89], [5, 5.94], [6, 5.92], [7, 6.45],
           [8, 5.65], [9, 5.4], [10, 5.91], [11, 5.47], [12, 5.38], [13, 5.76], [14, 5.68], [15, 5.66],
           [16, 6.24], [17, 6.23], [18, 6.25], [19, 6.65], [20, 7.24], [21, 7.51], [22, 7.14], [23, 8.34],
           [24, 8.34], [25, 7.18], [26, 7.79], [27, 8.06], [28, 6.84], [29, 7.05], [30, 7.27], [31, 7.4],
           [32, 6.68], [33, 7.36], [34, 7.92], [35, 6.98], [36, 4.42], [37, 5.32], [38, 5.08], [39, 6.49],
           [40, 8.92], [41, 8.5], [42, 9.84], [43, 9.39], [44, 7.73], [45, 5.13], [46, 7.99], [47, 7.34],
           [48, 6.81], [49, 7.76], [50, 7.22], [51, 7.43], [52, 7.43], [53, 8.21], [54, 8.01], [55, 8.06],
           [56, 9.74], [57, 9.91], [58, 10.73], [59, 7.3], [60, 8.52], [61, 10], [62, 7.48], [63, 8.9],
           [64, 8.64], [65, 9.21], [66, 8.4], [67, 7.11], [68, 8.33], [69, 9.99], [70, 8.12], [71, 8.63],
           [72, 8.33], [73, 9.65], [74, 10.37], [75, 8.25], [76, 7.9], [77, 6.2], [78, 6.73], [79, 9.66],
           [80, 7.99], [81, 7.14], [82, 5.32], [83, 6.79], [84, 7.95], [85, 6.25], [86, 5.15], [87, 6.92],
           [88, 8.73], [89, 8.62], [90, 10.42], [91, 8.63], [92, 6.43], [93, 5.95], [94, 12.4], [95, 11.72],
           [96, 12.56], [97, 12.56], [98, 12.02], [99, 12.1], [100, 12.42], [101, 12.5], [102, 12.35], [103, 9],
           [104, 9.43], [105, 8.23], [106, 9.59], [107, 9.37], [108, 8.62], [109, 10.42], [110, 10.57], [111, 7.84],
           [112, 7.87], [113, 5.98]]
---

## Plain-language summary

The highest and lowest readings in NASA’s lunar laser point service came from one spacecraft pass. Both look wrong. At the supposed low point, three beams from the same pulse measured elevations of −10,344 m, −3,554 m and −3,553 m. Japan’s Kaguya spacecraft puts the ground near −3,536 m.

## Introduction

I was investigating a line of implausibly deep craters across the Moon’s north pole when I found [orbit 9124](https://pds-geosciences.wustl.edu/lro/lro-l-lola-3-rdr-v1/lrolol_1xxx/data/lola_rdr/lro_sm_10/lolardr_111661400.lbl). Two readings in that file match both [global query limits](https://oderest.rsl.wustl.edu/livegds?query=glolardr&output=json) on 30 December 2026. These are limits of the point database. The findings do not imply that published lunar maps contain these errors.

## Methods

I checked all 190,008 records in the [binary file](https://pds-geosciences.wustl.edu/lro/lro-l-lola-3-rdr-v1/lrolol_1xxx/data/lola_rdr/lro_sm_10/lolardr_111661400.dat). I accepted beams with a zero [quality byte](https://pds-geosciences.wustl.edu/lro/lro-l-lola-3-rdr-v1/lrolol_1xxx/label/lolardr.fmt) and subtracted a lunar radius of 1,737.4 km. The plot shows each minute’s lowest, median and highest accepted elevation. I checked the two extremes against every valid Kaguya terrain pixel within 500 m.

## Results

- **Far side, 14:46:14 UTC.** Record 76,141, beam 1, at 34.662014° N, 105.753289° E reads −10,344.488 m. [Kaguya](https://data.darts.isas.jaxa.jp/pub/pds3/sln-l-tc-5-dtm-map-v2.0/lon105/data/DTM_MAP_02_N36E105N33E108SC.lbl) spans −3,570 to −3,525 m.
- **Near side, 15:38:53 UTC.** Record 164,584, beam 3, at 48.281730° S, 284.704577° E reads +12,564.797 m. [Kaguya](https://data.darts.isas.jaxa.jp/pub/pds3/sln-l-tc-5-dtm-map-v2.0/lon282/data/DTM_MAP_02_S48E282S51E285SC.lbl) spans +3,360 to +3,666 m.

Of 114,017 pulses with multiple accepted beams, 4,903 had a height difference over 1 km. Across all 246,635 comparable pulses in the surrounding available files for orbits 9105, 9125 and 9126, the largest difference was 49.969 m.

## Discussion

The LOLA team already documented false returns classified as ground in releases 17 and 18. I found no earlier report connecting this specific pass to both database limits. False returns may have survived filtering here too. The automatic editing bit is absent throughout file 9124 and present in all three comparison files. The [release notes](https://pds-geosciences.wustl.edu/lro/lro-l-lola-3-rdr-v1/lrolol_1xxx/document/release_notes.txt) describe reprocessing, but the cause remains uncertain. Does anyone have an earlier version or the editing history for this pass?
