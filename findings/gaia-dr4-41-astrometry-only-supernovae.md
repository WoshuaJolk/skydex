---
id: gaia-dr4-41-astrometry-only-supernovae
name: "41 Gaia DR4 AllSourceAstrometry-Only Archival Supernovae (2014-2019)"
batch_count: 41
short_description: "41 unreported 2014-2019 extragalactic supernovae mined directly from Gaia DR4 AllSourceAstrometry"
claim: "Mining ESA Gaia DR4 AllSourceAstrometry-only sources absent from standard Gaia photometric alert streams uncovers 41 previously unreported archival extragalactic supernovae (35 PSN, 6 Other; 2014-2019, G_peak down to 16.89 Vega), all visually vetted against optical host cutouts and minted on WIS-TNS (Bulks #305414 and #305472)."
claim_type: new discovery
kind: supernova
uat:
  - Supernovae
  - Transient sources
  - Time domain astronomy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: null
  survey: auto
coords:
  ra_deg: null
  dec_deg: null
identifiers:
  - AT 2014lh
  - AT 2014li
  - AT 2015oz
  - AT 2015pk
  - AT 2015pl
  - AT 2019abll
summary_rows:
  - label: Supernovae found
    value: "41 AllSourceAstrometry SNe"
    dim: "35 PSN + 6 Other (2014-2019)"
  - label: Brightest peaks
    value: "G = 16.78 to 19.62"
    dim: "AT 2014lh (16.89), AT 2014li (16.99), AT 2015oz (17.02)"
  - label: Method
    value: "AllSourceAstrometry-only sweep"
    dim: "distinct from standard Gaia alert streams"
  - label: WIS-TNS receipts
    value: "Bulks #305414 & #305472"
    dim: "0 prior TNS, GSA, or VSX matches"
reproduce:
  files:
    - path: findings/code/gaia-dr4-41-astrometry-only-supernovae/gaia_dr4_astrometry_only_sne.csv
      label: Complete 41-object Gaia DR4 AllSourceAstrometry-only supernova catalog
    - path: findings/code/gaia-dr4-41-astrometry-only-supernovae/peak_vs_span.csv
      label: Peak Gaia G magnitude vs. observed duration by category
  data_inputs: "ESA Gaia DR4 AllSourceAstrometry and EpochPhotometry tables, Legacy DR10/PS1/DES cutouts, and WIS-TNS certificates."
credit:
  observed_by: "ESA Gaia (DR4)"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "ESA Gaia DR4"
  release: "Gaia DR4 AllSourceAstrometry (2014-2019)"
  usage_rules: "Public ESA Gaia DR4 archive"
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-41-astrometry-only-supernovae/peak_vs_span.csv", "x": "span_days", "y": ["g_peak_vega"], "by": "category"}
    mode: "scatter"
    x_label: "Observed duration (days)"
    y_label: "Peak Gaia G (Vega mag)"
    invert_y: true
    series:
      - label: "PSN"
        style: points
        points:
          [[143.6, 16.78], [99.5, 17.02], [108.6, 17.34], [159.8, 17.59], [77.4, 17.67], [61.3, 17.97], [95.2, 17.98], [96.2, 18.01],
           [56.8, 18.37], [50, 18.38], [68.3, 18.43], [56.6, 18.47], [63.5, 18.48], [53.8, 17.47], [71.7, 17.85], [72.4, 18.02],
           [57.6, 18.21], [50.4, 18.24], [49.2, 18.27], [39.6, 18.39], [94.8, 18.42], [95.3, 18.44], [81.3, 18.48], [67.2, 18.55],
           [100, 18.75], [94.5, 18.8], [65.7, 18.8], [48.6, 18.94], [51.6, 18.96], [95.8, 18.98], [105.4, 19.27], [128.4, 19.28],
           [72.8, 19.49], [57.5, 19.52], [102.5, 19.62]]
      - label: "Other"
        style: points
        points:
          [[106.2, 16.98], [58.3, 17.67], [63.5, 17.89], [78, 18.21], [55.1, 18.72], [107.2, 19.15]]
---

## Summary

A dedicated archival sweep of ESA Gaia DR4 **`AllSourceAstrometry`-only** entries (sources that did not enter standard Gaia photometric science-alert pipelines) reveals **41 previously unreported extragalactic supernovae** (`35` off-nuclear/host-associated `PSN` + `6` `Other`), predominantly from the early 2014-2015 Gaia science epochs before full real-time alert coverage, plus `AT 2019abll` in 2019. All `41` were minted on WIS-TNS on 2027-01-01 UTC (`Bulk #305414` [17] and `Bulk #305472` [24]).

## Highlights

- Includes bright, previously missed `G ~ 16.9-17.3` supernovae such as `AT 2014lh` (`G = 16.885`, 11 detections over `143.6 d`), `AT 2014li` (`G = 16.985`, `106.2 d`), `AT 2015oz` (`G = 17.024`, `99.5 d`), and `AT 2014lj` (`G = 17.336`, `108.6 d`).
- All `41` candidates passed multi-epoch Gaia light-curve verification, optical host-galaxy cutout inspection, and live `30"` WIS-TNS clearance; the complete table is attached in `gaia_dr4_astrometry_only_sne.csv`.
