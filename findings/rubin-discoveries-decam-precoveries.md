---
id: rubin-discoveries-decam-precoveries
name: "Rubin discoveries: DECam precoveries"
batch_count: 549
short_description: "549 distant objects found by Rubin, seen years earlier in old DECam images"
claim: "549 designated distant objects (548 Rubin X05 discoveries and 2026 FU46, found by V00) have archival positions of mine in DECam images (for 2026 HQ29 and 2026 HQ26 in CFHT images), most from years before discovery: the published arcs go from a median of 70 days to 10.0 years. 517 come from arXiv:2611.38833 (396 secure, 121 probable); 32 were identified later with joint Find_Orb fits."
claim_type: precovery
status: candidate
kind: trans-neptunian-object-precoveries
uat:
  - Trans-Neptunian objects
  - Astrometry
moving: true
discoverer: "Gioele Cerati (@gioelecerati)"
discovered_date: "2026-11-28"
viewer: data-plot
identifiers:
  - "arXiv:2611.38833"
  - "designations: catalog.csv"
summary_rows:
  - label: objects
    value: "549 designated objects (548 Rubin X05 discoveries + 2026 FU46)"
    dim: "517 from arXiv:2611.38833 + 32 identified after it"
  - label: positions
    value: "2,270 rows in ADES PSV"
    dim: "1,501 from the paper · 245 sent to the MPC · 524 other · one file for each of the 51 objects beyond the paper"
  - label: arcs
    value: "median 70 d published -> 10.0 yr with our positions"
  - label: MPC
    value: "rows of 14 objects sent (Oct-Dec 2026), the others not sent"
    dim: "submission IDs in catalog.csv, column sent_to_mpc"
viewer_data:
  plot:
    made_from: {"file": "findings/code/rubin-discoveries-decam-precoveries/chart.csv", "x": "published_arc_days", "y": ["arc_with_archive_years"], "log": "x"}
    mode: "scatter"
    x_label: "published arc before (days)"
    y_label: "arc with our positions (years)"
    x_log: true
    series:
      - label: "arc with our positions (years)"
        style: points
        points:
          [[406, 13.08], [380, 10.11], [12, 3.51], [109, 3.22], [103, 6.05], [33, 6], [49, 4.01], [109, 4.09],
           [42, 2.89], [2263, 9.96], [109, 4.42], [109, 3.22], [384, 6.89], [93, 4.18], [38, 3.16], [38, 2],
           [38, 4.15], [29, 6.14], [23, 6.37], [27, 11.24], [29, 12.26], [31, 8.97], [31, 1.98], [25, 12.19],
           [29, 10.17], [327, 12.03], [31, 3.93], [68, 6.97], [25, 11.22], [68, 2.95], [29, 10.16], [29, 10.27],
           [33, 10.11], [78, 6.27], [29, 5.91], [68, 1.05], [29, 4.31], [31, 10.09], [30, 3.93], [29, 10.17],
           [55, 2.08], [29, 11.24], [109, 10.41], [33, 4.01], [25, 7.9], [93, 2.36], [29, 11.23], [68, 1.05],
           [29, 6.13], [28, 11.21], [23, 6.37], [23, 4.3], [67, 9.37], [29, 11.22], [354, 9.29], [33, 2.89],
           [29, 10.16], [358, 10.18], [87, 4.08], [68, 7.07], [29, 6.39], [23, 10.15], [29, 4.41], [29, 11.21],
           [29, 11.21], [20, 10.17], [12, 3.34], [57, 4.08], [2181, 6.11], [29, 11.24], [51, 6.19], [32, 6.9],
           [24, 11.24], [38, 3.95], [28, 12.19], [29, 6.39], [67, 4.03], [57, 4.11], [34, 2.07], [75, 7.98],
           [19, 12.05], [51, 8.02], [36, 6], [72, 7.98], [59, 7.95], [23, 4.01], [41, 4], [64, 12.38],
           [21, 4.01], [45, 6.21], [21, 8.89], [58, 7.29], [145, 7.21], [65, 2.34], [83, 4.16], [25, 2.03],
           [74, 2.31], [47, 9.05], [55, 2.99], [72, 1.1], [47, 6.21], [20, 9], [56, 3.03], [54, 6.02],
           [65, 7.03], [128, 9.11], [17, 11.77], [41, 8.35], [44, 1.02], [75, 7.09], [74, 13.38], [74, 4.16],
           [75, 7.99], [37, 6.95], [21, 6.95], [45, 4.08], [74, 2.13], [67, 6.05], [56, 9.12], [48, 6.06],
           [21, 4.03], [57, 2.08], [85, 9.12], [31, 4.94], [75, 2.28], [58, 1.05], [74, 3.06], [137, 9.26],
           [58, 6.98], [57, 6.98], [72, 1.1], [74, 11.15], [55, 9.05], [22, 7.85], [34, 4.05], [22, 6.95],
           [74, 7.03], [75, 8.96], [75, 8.06], [72, 8.14], [58, 10.26], [74, 8.28], [21, 5.13], [59, 5.04],
           [135, 8.33], [17, 8.93], [133, 4.25], [22, 12.27], [73, 6.14], [26, 2.86], [27, 3.95], [131, 8.28],
           [22, 4.11], [75, 7.01], [75, 12.08], [138, 9.26], [69, 3.03], [74, 8.07], [2162, 6.97], [57, 7.94],
           [21, 3.93], [50, 6.12], [75, 12.04], [42, 11.96], [69, 8.15], [38, 6.15], [41, 2.01], [135, 8],
           [29, 0.95], [58, 11.97], [41, 6.98], [47, 12.38], [41, 4.04], [41, 4.04], [57, 7.02], [58, 9.09],
           [5, 4.64], [47, 4.13], [133, 7.18], [72, 8.14], [41, 7.94], [30, 2.09], [58, 10.08], [41, 7],
           [57, 12.41], [37, 5], [41, 8.14], [42, 8.02], [74, 6.1], [30, 7.03], [8, 11.18], [11, 8.48],
           [119, 11.29], [112, 10.25], [94, 11.29], [101, 10.25], [92, 13.27], [89, 8.16], [87, 5.22], [84, 9.08],
           [5564, 15.23], [94, 11.17], [94, 4.15], [86, 11.17], [52, 6.88], [112, 13.22], [104, 9.13], [82, 5.19],
           [74, 6.15], [103, 8.36], [56, 10.06], [51, 10.11], [64, 6.23], [96, 10.38], [103, 8.22], [97, 10.26],
           [84, 12.13], [96, 6.24], [119, 10.32], [2832, 12.92], [84, 12.2], [84, 10.09], [90, 13.1], [8, 3.02],
           [75, 3.08], [75, 3.97], [90, 11.1], [103, 10.19], [75, 11.08], [4837, 13.24], [86, 5.06], [86, 12.08],
           [90, 9.01], [99, 10.27], [117, 11.16], [92, 9.17], [75, 12.91], [105, 13.19], [84, 7.92], [88, 10.07],
           [117, 13.15], [105, 12.13], [34, 5.03], [135, 10.26], [103, 2.19], [120, 10.31], [97, 10.29], [39, 11.1],
           [19, 7.95], [119, 5.22], [84, 12.08], [100, 9.24], [103, 10.27], [42, 13.05], [27, 11.96], [78, 9.19],
           [105, 6.36], [103, 10.11], [103, 12.13], [26, 9.99], [25, 6.18], [74, 12.16], [72, 6.28], [117, 11.21],
           [103, 5.29], [104, 5.22], [111, 12.16], [39, 8.16], [54, 13.14], [103, 13.15], [103, 12.13], [4092, 12.25],
           [15, 7.08], [111, 11.35], [54, 8.26], [2602, 13.21], [108, 13.2], [103, 13.15], [120, 13.19], [118, 13.24],
           [131, 11.07], [61, 7.19], [120, 13.24], [38, 11.99], [96, 7.69], [117, 10.24], [111, 13.18], [74, 12.16],
           [112, 9.25], [109, 12.18], [120, 11.04], [37, 6.21], [26, 7.1], [37, 10.26], [36, 8.15], [56, 8.19],
           [84, 12.07], [105, 5.22], [24, 8.21], [53, 8.22], [86, 13.39], [115, 11.19], [115, 13.15], [111, 12.16],
           [119, 12.16], [103, 13.16], [120, 7.13], [35, 5.09], [90, 13.18], [115, 5.25], [105, 12.14], [105, 9.11],
           [105, 12.11], [35, 12.12], [19, 9.73], [34, 10.05], [38, 7.49], [71, 10.35], [97, 9.08], [105, 11.18],
           [119, 13.2], [105, 9.29], [25, 6.17], [42, 9.26], [39, 11.17], [104, 13.16], [85, 12.07], [105, 8.09],
           [39, 5.08], [112, 8.37], [120, 8.12], [118, 10.25], [128, 12.21], [26, 10.02], [124, 13.23], [62, 11.08],
           [62, 12.14], [73, 13.07], [105, 11.21], [97, 4.15], [33, 10.04], [109, 9.32], [102, 10.23], [105, 5.22],
           [39, 10.11], [109, 9.42], [105, 11.02], [25, 6.17], [97, 5.23], [109, 10.33], [2711, 7.42], [71, 10.11],
           [103, 11.13], [12, 12.07], [118, 10.24], [103, 12.05], [13, 8.99], [59, 13.07], [120, 13.24], [39, 8.11],
           [18, 9.08], [36, 4.29], [74, 6.29], [92, 5.17], [24, 9.02], [23, 7.92], [99, 9.3], [92, 12.13],
           [99, 13.14], [111, 11.02], [18, 8.94], [13, 9.06], [74, 10.21], [97, 11.17], [103, 10.26], [30, 13.15],
           [31, 13.03], [114, 12.21], [60, 11.12], [71, 8.25], [98, 9.3], [103, 12.13], [103, 9.06], [111, 5.19],
           [90, 12.18], [89, 7.06], [69, 13.14], [102, 7.4], [69, 12.12], [91, 13.14], [73, 10.26], [49, 7.22],
           [76, 11.15], [115, 13.07], [76, 11.37], [76, 13.16], [76, 3], [104, 10.2], [89, 11.19], [89, 7.38],
           [90, 13.14], [92, 9.36], [102, 13.23], [75, 12.21], [92, 13.2], [104, 13.23], [76, 10.21], [92, 7.34],
           [92, 6.35], [87, 12.14], [80, 9.39], [91, 12.26], [91, 11.2], [17, 5.16], [76, 11.38], [81, 9.95],
           [38, 13.11], [85, 10.01], [104, 12.22], [84, 8.09], [69, 4.88], [44, 12.16], [82, 12.19], [86, 7.35],
           [44, 10.36], [78, 7.07], [21, 1.06], [93, 11.46], [69, 10.19], [42, 8.11], [71, 13.2], [84, 12.27],
           [81, 10.44], [81, 6.4], [92, 10.34], [94, 11.45], [69, 5.2], [91, 11.46], [65, 11.2], [83, 13.16],
           [84, 12.19], [81, 8.28], [63, 9.35], [69, 12.14], [96, 7.1], [30, 5.27], [83, 12.26], [68, 12.22],
           [4821, 13.2], [66, 11.98], [80, 10.17], [47, 13.06], [55, 11.3], [82, 11.04], [67, 5.35], [67, 13.16],
           [61, 9.26], [64, 12.22], [64, 5.22], [81, 11.2], [67, 13.15], [65, 12.13], [58, 3.2], [64, 11.38],
           [92, 13.26], [42, 5.16], [46, 11.13], [10, 12.06], [90, 11.23], [64, 13.23], [65, 11.13], [42, 3.22],
           [95, 13.24], [69, 10.27], [82, 11.06], [91, 13.09], [59, 12.12], [9, 13.27], [92, 13.23], [63, 12.11],
           [82, 12.15], [44, 11.32], [90, 12.2], [80, 5.25], [78, 11.25], [48, 13.11], [4110, 11.25], [67, 11.03],
           [79, 10.25], [82, 11.25], [65, 12.04], [62, 5.23], [71, 9.16], [71, 11.22], [53, 10.26], [3764, 10.31],
           [54, 5.26], [79, 4.12], [79, 12.2], [53, 11.36], [56, 6.35], [84, 10.25], [54, 11.01], [45, 12.11],
           [66, 13.24], [80, 12.29], [37, 10.22], [54, 12.13], [52, 11.83], [84, 8.31], [52, 12.05], [31, 12],
           [75, 12.21], [64, 12.13], [57, 12.13], [79, 12.21], [53, 10.26], [68, 12.16], [82, 11.15], [45, 1.76],
           [49, 12.28], [57, 13.15], [18, 10.35], [49, 3.08], [83, 13.19], [65, 13.24], [70, 11.06], [54, 5.24],
           [53, 4.88], [83, 13.31], [80, 13.23], [28, 5.29], [79, 12.2], [78, 7.35], [52, 12.11], [70, 12.26],
           [52, 5.11], [57, 8.25], [59, 5.32], [62, 11.46], [55, 10.33], [55, 10.24], [54, 10.24], [38, 4.08],
           [46, 11.18], [50, 10.32], [55, 12.2], [48, 11.27], [48, 12.21]]
  export_pill: "549 Rubin discoveries · archival DECam precoveries · arcs 70 d -> 10 yr"
reproduce:
  command: null
  files:
    - path: findings/code/rubin-discoveries-decam-precoveries/chart.csv
      label: The numbers in the chart
    - path: findings/code/rubin-discoveries-decam-precoveries/catalog.csv
      label: "One row per object: discovery, our ids, epochs, arcs, fits, MPC submissions, PSV file"
    - path: findings/code/rubin-discoveries-decam-precoveries/README.md
      label: "Columns and file layout"
    - path: findings/code/rubin-discoveries-decam-precoveries/psv/archival_positions_ades.psv
      label: "ADES PSV of arXiv:2611.38833 (1,501 rows, unchanged)"
  repo: null
  data_inputs: "NOIRLab Astro Data Archive, DECam (CTIO Blanco 4 m) single exposures; CFHT MegaCam images from CADC for 2026 HQ29 and 2026 HQ26; MPC get-obs by designation"
credit:
  observed_by: "DECam archival programmes at CTIO (NOIRLab Astro Data Archive); PIs in the PSV headers. CFHT MegaCam programmes (CADC archive)"
  measured_by: "G. Cerati"
  found_by: "Discoveries: Rubin Observatory (X05), 2026 FU46 Bok (V00). Archival identifications: G. Cerati"
data:
  survey: "DECam (W84) archival images 2013-2026; CFHT MegaCam (568) 2013-2016 for two objects"
  release: "NOIRLab Astro Data Archive; CADC"
  usage_rules: "Public archival data. No Rubin positions are included: every row here is my measurement on DECam or CFHT images."
known_check:
  date: "2027-01-01"
  sources: ["MPC get-obs by designation", "MPC Distant.txt / MPCORB"]
  result: "All 549 are designated objects; this entry is about their earlier positions, not new objects."
reported_to: "MPC: rows of 14 objects in 11 submissions (2026-10-27 to 2026-12-13), all accepted for processing; none in the MPC database yet on 2026-12-18. The other rows are not sent."
---

## Plain-language summary
The Rubin Observatory has found hundreds of new objects beyond Neptune, but most were followed for only a few weeks, so their orbits are rough. I found many of them in older DECam images taken years before, which pins their orbits down.

## Introduction
Rubin discoveries of 2025-2026 usually have arcs of weeks to months. Archival detections before discovery (precoveries) turn these into multi-year orbits without new telescope time.

## Methods
The 517 objects of arXiv:2611.38833 were found by predicting each Rubin orbit back onto 2013-2026 DECam single-night catalogues, checking every hit on its own image and repeating the search on rotated copies of the published arc as controls. The 9 objects added on 18 December came from my own survey (registry and a 2024 DECam field) and matched a designated object; for these and for every object whose rows I sent to the MPC I ran a joint Find_Orb fit (DE440) of my rows with all published MPC rows: 28 fits, 28 converged, at least 94 % of rows kept, rms 0.05-0.19", with the MPC observations as of 2026-12-18.

The 22 objects added on 31 December come from later searches of the same archives. Fifteen of them (GCP0054 to GCP0068 in the catalogue) were linked in DECam catalogues without using the Rubin orbit, and then recognised. I ran the same joint fit for each: 22 fits, 22 converged, all my rows used, rms 0.06-0.14".

## Results
549 objects and 2,270 positions (58 exposures carry two independent measurements, one from the paper and one sent). The median arc grows from 70 days to 10.0 years. For 14 objects some rows were sent to the MPC between October and December 2026 (submission IDs in the table, every ACK read); the other rows were never sent, and the 1,501 measurements of the paper were never sent as such (for 10 objects, 58 of the same exposures were measured again and sent).

| source | objects | rows |
|---|---:|---:|
| arXiv:2611.38833 (secure / probable) | 517 (396 / 121) | 1,501 |
| my other rows of those 517 (survey registry, 2024 field) | 19 | 319 |
| added after the paper | 9 | 118 |
| added on 31 December 2026 | 22 | 308 |
| added on 1 January 2027 | 1 | 24 |
| of all the above, sent to the MPC | 14 | 245 |

2026 HQ26, a Rubin discovery, is in CFHT images on nine nights of 2014 and 2016, which takes its arc from 49 days to 12.3 years (a 65.95 AU, perihelion 44.34 AU). In 12 orbits followed for 10 million years it always stays in the 13:4 resonance with Neptune.

2025 OP345, a Rubin discovery of July 2025, had a published arc of 5 days in the MPC file I used. I found it on my own in DECam catalogues, listed it in my survey as GCT0749 and recognised it only on 1 January 2027: the credit for the discovery is Rubin's. My 24 positions are on 16 nights from August 2021 to April 2026. All 38 rows fit together, rms 0.08", with a 42.30 AU and perihelion 29.5 AU. In 25 orbits followed for 10 million years it always stays in the 5:3 resonance with Neptune.

## Discussion
Most rows of the objects added on 31 December are values from source catalogues, not yet measured again on the images: all those of the fifteen objects above and of 2026 HQ26, and part of those of 2025 NM548, 2025 NB550 and 2025 MB351. 2025 NB550 is the weakest of these three. The 24 rows of 2025 OP345 are also values from source catalogues, and I have not measured them on the images. For 2025 NQ190, Harvey Yorke showed DECam images of August 2024 first ([lost-icy-28](https://skydex.org/lost-icy-28)).

The 121 "probable" objects of the paper rest on fewer archival nights and a few false identifications are expected among them. Four paper objects also fit an earlier designation (column earlier_designation), still to be confirmed by the MPC. The rows I sent are accepted for processing but not yet published. A new Rubin season on each object is the direct test of these orbits.

## Corrections
- 2026-12-31: +22 objects discovered by Rubin, total 548, with 308 archival positions of mine (not sent to the MPC): 2025 LB3, 2025 LT7, 2025 LV2, 2025 MA397, 2025 MB351, 2025 MB397, 2025 MF443, 2025 MH402, 2025 MM402, 2025 NA550, 2025 NB550, 2025 NH550, 2025 NL551, 2025 NM548, 2025 NQ190, 2025 NU551, 2025 NV551, 2025 OP737, 2026 ER144, 2026 HQ26, 2026 HQ29, 2026 HW26. No other row changed.
- 2027-01-01: +1 object discovered by Rubin, 2025 OP345, total 549, with 24 archival positions of mine (not sent to the MPC). It was in my [survey list](https://skydex.org/gct-archive-407-tnos) as GCT0749 until 1 January 2027. No other row changed.
