---
id: fashi-zero-hour-pairs
discoverer: "@citizenlee"
discovered_date: "2027-01-02"
moving: false
viewer: data-plot
name: Two pairs of hydrogen signals straddle zero hours in FASHI DR2
batch_count: 2
short_description: "The first two rows of a hydrogen survey closely match its last two"
claim: "Of 1,586 FASHI DR2 pairs within 60 arcsec, only two differ by less than 1 km/s in optical velocity. Both cross zero hours of right ascension. In each field their integration windows share over 90% of the signed Arecibo line integral."
claim_type: catalog audit
kind: Possible repeated hydrogen detections
uat: ["H I line emission", "Radio source catalogs", "Radio spectroscopy"]
topic: extragalactic
hunt: hi-dark-galaxies
identifiers: ["FASHI 20260000001", "FASHI 20260177834", "FASHI 20260000002", "FASHI 20260177833", "AGC 105367", "AGC 333313"]
summary_rows:
  - label: Closest velocity matches
    value: "0.21 and 0.32 km/s"
    dim: "Next smallest gap within 60″ is 23.69 km/s"
  - label: Sky separations
    value: "41.42″ and 37.38″"
    dim: "FAST beam about 174″ wide"
  - label: Shared Arecibo integral
    value: "92.3% and 90.4%"
    dim: "Common channels divided by the union"
credit:
  observed_by: "FAST FASHI, ALFALFA at Arecibo and the DESI Legacy Imaging Surveys"
  measured_by: "Zhang et al., Haynes et al. and Legacy Surveys DR9"
  found_by: "OpenAI Codex conducted the search, measurement checks and drafting for @citizenlee."
data:
  survey: "FASHI, ALFALFA, Legacy Surveys"
  release: "FASHI DR2 Tables 2 and 3, DR1 Table 2, ALFALFA alpha.100 spectra and catalogue, Legacy Surveys DR9"
  usage_rules: "Public catalogues and spectra. FAST, NED, Legacy Surveys and archive credits in README.md."
known_check:
  date: "2027-01-02"
  sources: ["Zhang et al. DR2 and Tables 2 and 3", "ALFALFA alpha.100", "Skydex findings and PRs", "SIMBAD and NED by position", "arXiv, OpenAlex and Zenodo"]
  result: "Known galaxy fields. The DR2 paper describes merging different extraction methods. Related audits found shared coordinates between surveys and overlapping triplets. I found no earlier report singling out the two zero-hour pairs by velocity rank."
reported_to: "not yet"
reproduce:
  command: python3 findings/code/fashi-zero-hour-pairs/check.py
  data_inputs: "Attached pairs and Arecibo channels. The public source list, full rebuild and independent check are in inputs.csv and README.md."
  files:
    - path: findings/code/fashi-zero-hour-pairs/README.md
      label: Method, selection limits and sources
    - path: findings/code/fashi-zero-hour-pairs/check.py
      label: Rerun the interval calculations offline
    - path: findings/code/fashi-zero-hour-pairs/survey.py
      label: Search all DR2 pairs and reconstruct the extracts
    - path: findings/code/fashi-zero-hour-pairs/verify.py
      label: Independent declination and distance check
    - path: findings/code/fashi-zero-hour-pairs/inputs.csv
      label: Public archive locations and file checks
    - path: findings/code/fashi-zero-hour-pairs/pairs.csv
      label: All 1,586 unordered pairs within one arcminute
    - path: findings/code/fashi-zero-hour-pairs/sensitivity.csv
      label: Ten angular limits and velocity counts
    - path: findings/code/fashi-zero-hour-pairs/box.csv
      label: Pairs in the broader coordinate window
    - path: findings/code/fashi-zero-hour-pairs/chart.csv
      label: All close pairs through 100 km/s
    - path: findings/code/fashi-zero-hour-pairs/members.csv
      label: Matched radio fields and third component
    - path: findings/code/fashi-zero-hour-pairs/channels.csv
      label: All 2,048 Arecibo spectral channels
    - path: findings/code/fashi-zero-hour-pairs/optical.csv
      label: Legacy Surveys optical neighbors
    - path: findings/code/fashi-zero-hour-pairs/positions-source.csv
      label: Full local optical sample
    - path: findings/code/fashi-zero-hour-pairs/optical-query.txt
      label: Legacy Surveys archive query
viewer_data:
  plot:
    made_from: {"file": "findings/code/fashi-zero-hour-pairs/chart.csv", "x": "arcsec", "y": ["gap"], "by": "position", "log": "y"}
    mode: "scatter"
    x_label: "Angular separation (arcsec)"
    y_label: "Velocity difference (km/s)"
    y_log: true
    series:
      - label: "Across zero hours"
        style: points
        points:
          [[41.42, 0.21], [37.38, 0.32], [45.18, 52.26]]
      - label: "Elsewhere"
        style: points
        points:
          [[49.79, 23.69], [54, 28.59], [9.41, 32.48], [36.89, 38.14], [43.62, 41.1], [22.28, 42.86], [58.57, 44.41], [59.12, 44.52],
           [56.52, 44.6], [56.79, 44.91], [47.9, 45.64], [51.27, 45.96], [45.97, 45.99], [38.75, 46.27], [57.95, 46.42], [28.35, 46.79],
           [48.14, 46.88], [35.43, 47.25], [34.86, 47.8], [35.78, 47.8], [33.77, 48.16], [50.57, 48.27], [52.83, 48.31], [51.34, 48.37],
           [27.84, 48.71], [32.55, 48.76], [33.13, 48.84], [53.94, 48.9], [49.6, 48.93], [30.82, 49.07], [19, 49.08], [26.2, 49.13],
           [19.55, 49.44], [17.1, 49.53], [28.43, 49.64], [15.02, 49.77], [19.4, 49.79], [23.92, 49.8], [44.11, 49.82], [38.17, 50.02],
           [9.17, 50.21], [9.04, 50.21], [33.93, 50.29], [43.65, 50.38], [15.82, 50.44], [37.23, 50.52], [31.16, 50.58], [14.23, 50.59],
           [15.28, 50.78], [42.03, 50.89], [43.41, 50.91], [25.49, 50.97], [22.92, 51.01], [26.77, 51.1], [32.41, 51.1], [7.67, 51.15],
           [51.8, 51.3], [9.47, 51.33], [13.16, 51.4], [6.24, 51.45], [37.17, 51.64], [36.03, 51.73], [41.35, 51.81], [44.98, 52.03],
           [39.91, 52.04], [54.5, 52.04], [30.49, 52.23], [53.94, 52.39], [49.33, 52.4], [31.96, 52.44], [37.16, 52.44], [3.9, 52.47],
           [12.38, 52.52], [17.14, 52.53], [17.22, 52.78], [44.18, 52.88], [37.27, 52.88], [23.57, 53.1], [37.99, 53.12], [17.83, 53.31],
           [25.87, 53.55], [37.87, 53.67], [21.08, 53.82], [33.81, 53.88], [34.74, 53.96], [54.79, 54.03], [35.88, 54.19], [5.08, 54.21],
           [9.21, 54.26], [40.12, 54.62], [39.39, 54.77], [35.31, 54.79], [21.04, 54.85], [35.54, 54.86], [41.16, 54.9], [31.1, 54.91],
           [14.41, 54.98], [44.91, 55.05], [12.63, 55.07], [57.16, 55.21], [35.91, 55.25], [49.73, 55.28], [47.24, 55.45], [17.36, 55.48],
           [52.01, 55.61], [7.09, 55.65], [39.68, 55.67], [48.79, 55.76], [11.98, 55.84], [16.97, 55.85], [11.82, 55.9], [58.45, 56.01],
           [8.41, 56.03], [58.32, 56.1], [31.55, 56.12], [32.42, 56.31], [33.67, 56.36], [23.02, 56.36], [38.61, 56.56], [55.08, 56.69],
           [44.48, 56.8], [2.5, 56.88], [19.72, 57.14], [10.43, 57.16], [34.91, 57.31], [18.41, 57.34], [14.9, 57.38], [34.8, 57.4],
           [11.61, 57.43], [5.44, 57.6], [39.35, 57.61], [47.37, 57.69], [10.75, 57.7], [18.57, 57.84], [47.59, 57.99], [11.23, 58],
           [10.13, 58.26], [24.13, 58.31], [51.04, 58.55], [33.89, 58.62], [2, 58.67], [18.91, 58.71], [51.13, 58.76], [17.23, 58.83],
           [9.26, 58.87], [3.18, 59.13], [56.62, 59.22], [46.39, 59.33], [54.14, 59.58], [20.52, 59.85], [33.2, 60.04], [58.33, 60.14],
           [45.21, 60.18], [34.47, 60.4], [36.38, 60.45], [14.07, 60.45], [7.4, 60.9], [54.31, 60.91], [12.39, 61.17], [30, 61.51],
           [45.5, 61.57], [28.95, 61.68], [21.77, 61.69], [10.96, 61.79], [29.66, 61.88], [53.42, 62.04], [13.44, 62.05], [37.12, 62.09],
           [57.37, 62.2], [41.7, 62.3], [53.36, 62.43], [11.08, 62.46], [46.32, 62.53], [36.6, 62.57], [23.2, 62.66], [5.8, 62.88],
           [7.21, 63.08], [53.57, 63.22], [20.05, 63.29], [25.2, 63.48], [15.46, 63.5], [39.69, 63.63], [23.17, 63.77], [32.32, 63.97],
           [45.8, 64.01], [6.23, 64.14], [36.54, 64.15], [32.23, 64.2], [9.32, 64.24], [20.39, 64.35], [28.44, 64.39], [19.03, 64.47],
           [7.71, 64.49], [20.4, 64.56], [7.18, 64.66], [13.39, 64.69], [14.69, 64.69], [24.39, 64.7], [43.42, 64.71], [43.37, 64.82],
           [21.53, 64.94], [46.7, 65.01], [15.03, 65.06], [16.75, 65.17], [40.63, 65.63], [25.12, 65.64], [11.48, 65.87], [44.32, 65.97],
           [10.78, 66.1], [17.79, 66.11], [28.52, 66.25], [26.46, 66.41], [13.84, 66.48], [38.29, 66.65], [17.55, 66.73], [15.51, 66.93],
           [42.29, 67.01], [14.41, 67.03], [14.22, 67.11], [19.29, 67.24], [12.22, 67.37], [10.51, 67.48], [32.47, 67.53], [58.16, 67.65],
           [25.6, 67.76], [22.24, 68.13], [25.21, 68.2], [21.55, 68.22], [39.47, 68.3], [53.51, 68.53], [21.7, 68.6], [24.58, 68.7],
           [27.87, 68.96], [23.68, 68.99], [18.33, 69.11], [23.9, 69.36], [7.01, 69.54], [25.18, 69.55], [50.21, 69.55], [55.93, 69.96],
           [59.1, 69.99], [55.46, 70.36], [22.74, 70.43], [49.84, 70.82], [27.14, 71.06], [23.23, 71.08], [40.94, 71.11], [51, 71.13],
           [50.43, 71.19], [23.88, 71.19], [6.64, 71.29], [21.95, 71.31], [5.18, 71.44], [47.38, 71.48], [51.95, 71.52], [44.95, 71.66],
           [33.63, 71.75], [18.43, 71.84], [44.32, 71.9], [12.5, 71.98], [24.25, 72.28], [38.82, 72.33], [6.9, 72.36], [12.24, 72.4],
           [19.98, 72.41], [24.96, 72.6], [54.16, 72.68], [8.75, 72.94], [7.27, 73.1], [45.51, 73.14], [5.69, 73.14], [32.77, 73.36],
           [5.32, 73.43], [43.76, 73.51], [37.84, 73.75], [28.48, 74.11], [14.99, 74.31], [52.61, 74.65], [55.92, 74.82], [24.76, 75.47],
           [36.85, 75.47], [11.84, 75.5], [24.15, 75.55], [52.34, 75.65], [23.94, 75.79], [34.07, 76.16], [27.66, 76.22], [56.69, 76.43],
           [40.86, 76.54], [13.06, 76.87], [23.4, 77.03], [59.92, 77.09], [5.33, 77.1], [48.29, 77.21], [44.52, 77.21], [38.44, 77.41],
           [8.12, 77.41], [50.55, 77.61], [54.29, 77.7], [13.33, 77.82], [20.43, 77.9], [44.18, 77.96], [6.2, 78.42], [19.19, 78.45],
           [29.6, 78.88], [37.67, 78.91], [12.48, 78.91], [31.32, 78.95], [30.15, 79.29], [50.06, 79.32], [21.68, 79.38], [34.99, 79.38],
           [22.58, 79.47], [26.18, 79.48], [0.17, 79.71], [51.84, 80.05], [23.77, 80.14], [37.28, 80.33], [48.73, 80.37], [7.39, 80.44],
           [18.74, 80.8], [19.21, 80.87], [19.39, 80.92], [30.33, 81.02], [42.79, 81.19], [35.06, 81.38], [51.5, 81.58], [59.15, 81.68],
           [36.71, 81.87], [8.41, 82.09], [16.49, 82.13], [49.99, 82.33], [52.07, 82.37], [19.39, 82.38], [55.9, 82.51], [45.35, 83.09],
           [29.19, 83.25], [20.92, 83.53], [27.25, 83.73], [38.38, 83.75], [9.09, 83.95], [12.5, 84.1], [25.87, 84.27], [23.93, 84.32],
           [35.64, 84.66], [49.96, 84.69], [34.36, 85.09], [37.5, 85.1], [43.05, 85.11], [50.09, 85.12], [26.74, 85.14], [53.92, 85.25],
           [43.49, 85.26], [28.64, 85.56], [49.05, 85.59], [26.28, 85.69], [31.32, 86.02], [16.6, 86.03], [19.59, 86.27], [11.28, 86.55],
           [28.18, 86.93], [34.13, 87.58], [20.81, 87.59], [42.91, 87.78], [31.32, 87.83], [54.86, 88.11], [34.62, 88.16], [45.6, 88.22],
           [59.62, 88.25], [27.46, 88.25], [33.52, 88.28], [49.92, 88.47], [10.56, 88.53], [20.79, 88.65], [8.35, 88.83], [13.83, 88.85],
           [19.56, 88.88], [45.78, 88.93], [26.08, 88.96], [55.89, 89.36], [34.97, 89.67], [10.93, 89.74], [39.96, 89.81], [42.26, 90.07],
           [41.03, 90.29], [37.14, 90.39], [34.91, 90.57], [35.85, 90.64], [16.41, 90.77], [28.74, 91.11], [26.26, 91.6], [7.63, 91.69],
           [26.64, 91.82], [36.07, 91.93], [51.24, 92.83], [31.16, 92.93], [25.56, 93.04], [23.92, 93.13], [15.95, 93.21], [29.98, 93.49],
           [12.66, 93.66], [40.3, 93.95], [8.51, 94.2], [8.25, 94.32], [26.73, 94.83], [10.16, 94.85], [44.65, 95.38], [53.89, 95.4],
           [48.57, 95.47], [41.32, 96.38], [23.2, 96.4], [16.53, 96.41], [20.01, 96.78], [51.06, 97.21], [19.79, 97.26], [23.44, 97.66],
           [58.19, 97.85], [36.35, 97.94], [4.94, 98.71], [1.27, 98.82], [39.31, 98.86], [15.64, 98.87], [45.14, 98.88], [21.38, 99.06],
           [41.49, 99.07], [6.73, 99.1], [59.5, 99.23], [30.2, 99.33], [9.24, 99.36], [45.86, 99.36], [41.46, 99.65], [30.86, 99.66],
           [14.91, 99.89], [53.48, 99.96]]
---

## Plain-language summary

The sky wraps around at zero hours, so two entries at opposite ends of a catalogue can be neighbors. The first two rows of a large hydrogen survey match the last two so closely that counting all four may count some gas twice.

## Introduction

A second radio entry near a known galaxy can look like a gas cloud with no stars. While comparing nearby profiles in [FASHI DR2](https://arxiv.org/abs/2606.31539), I noticed that two especially close matches crossed the boundary between 24 and zero hours.

## Methods

I searched all 156,411 entries by spherical distance and repeated the search in declination order. For each flagged pair I applied both FAST velocity windows to a single independent [ALFALFA](https://doi.org/10.3847/1538-4357/aac956) spectrum from Arecibo, following [an earlier study of overlapping triplets](https://skydex.org/fashi-dr2-overlapping-hi-profiles). I compared the signed flux in channels common to both windows with the flux in their union.

## Results

Of 1,586 pairs within 60″, three cross zero hours. Two have the smallest velocity differences in the entire set. The next smallest gap is 23.69 km/s. The chart shows all 437 pairs through 100 km/s.

| FAST IDs, omitting 20260 | Separation | Velocity gap | Arecibo source | Shared integral |
|---|---:|---:|---|---:|
| 000001 and 177834 | 41.42″ | 0.21 km/s | AGC 105367 | 92.3% |
| 000002 and 177833 | 37.38″ | 0.32 km/s | AGC 333313 | 90.4% |

In each field, DR2 Table 3 links only the first member to Arecibo. Both spectra retain over 90% overlap after local baseline subtraction. The FAST fitted fluxes differ by 11% and 8%. A third entry in the first field, 20260177832, lies 52.26 km/s from the first row.

## Discussion

The 60″ cut is exploratory. At 90″ there are ten pairs below 1 km/s. Applying the paper’s wider merger tolerances to the final table (2′ per coordinate and 50 km/s) gives 356 pairs, 13 with gaps below 1 km/s. The two methods used to find sources are not distinguished in the release.

One member in each field nearly coincides with a bright optical galaxy or [shares Arecibo coordinates](https://skydex.org/fashi-alfalfa-position-dependence). The Arecibo beam blends each field, and the shared integral cannot tell us how much FAST flux is repeated. Check the original FAST cubes and extraction histories before adding masses or treating the second rows as distinct dark clouds.

## Corrections

- 2027-01-02 — Set the topic to extragalactic and made the wider comparison in box.csv explicit. The two flagged matches and their measurements are unchanged.
