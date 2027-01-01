---
id: gaia-dr4-photometric-archival-supernovae
name: "Gaia DR4 Photometric Archival Extragalactic Supernovae (69 TNS Discoveries)"
batch_count: 69
short_description: "69 unreported 2014-2019 extragalactic supernovae and transients recovered from Gaia DR4 EpochPhotometry"
claim: "Mining ESA Gaia DR4 EpochPhotometry (2014-2019) with multi-epoch light-curve vetting, Legacy DR10/PS1 host inspection, and live 30 arcsec WIS-TNS exclusion recovers 69 previously unreported archival extragalactic supernovae and transients (52 PSN, 17 Other; G_peak = 17.0-20.5 Vega), all minted on WIS-TNS across Bulks #303968 to #305402."
claim_type: new discovery
kind: supernova
uat:
  - Supernovae
  - Transient sources
  - Time domain astronomy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: null
  survey: auto
coords:
  ra_deg: null
  dec_deg: null
identifiers:
  - AT 2014kh
  - AT 2015nx
  - AT 2016jqe
  - AT 2016jqf
  - AT 2017kmz
  - AT 2015ot
summary_rows:
  - label: Transients registered
    value: "69 Gaia DR4 archival SNe"
    dim: "52 PSN + 17 Other (2014-2019)"
  - label: Brightness range
    value: "G_peak = 16.82 to 19.77"
    dim: "Gaia DR4 Vega magnitudes"
  - label: Archive checks
    value: "0 prior TNS, GSA, VSX hits"
    dim: "Bulks #303968 through #305402"
reproduce:
  files:
    - path: findings/code/gaia-dr4-photometric-archival-supernovae/gaia_dr4_photometric_archival_sne.csv
      label: Complete 69-object Gaia DR4 photometric archival supernova catalog
    - path: findings/code/gaia-dr4-photometric-archival-supernovae/peak_vs_span.csv
      label: Peak Gaia G magnitude vs. observed duration plotted by category
  data_inputs: "ESA Gaia DR4 EpochPhotometry, Legacy Survey DR10 / Pan-STARRS1 host cutouts, and WIS-TNS certificates."
credit:
  observed_by: "ESA Gaia (DR4)"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "ESA Gaia DR4"
  release: "Gaia DR4 EpochPhotometry (2014-2019)"
  usage_rules: "Public ESA Gaia DR4 archive"
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-photometric-archival-supernovae/peak_vs_span.csv", "x": "span_days", "y": ["g_peak_vega"], "by": "category"}
    mode: "scatter"
    x_label: "Observed duration (days)"
    y_label: "Peak Gaia G (Vega mag)"
    invert_y: true
    series:
      - label: "PSN"
        style: points
        points:
          [[193, 18.053], [284.8, 19.191], [179.1, 17.764], [48.5, 18.878], [180.5, 17.338], [56, 17.738], [373.1, 19.267], [183, 19.567],
           [43.2, 18.211], [191, 18.58], [69.8, 17.681], [49.5, 18.198], [393.9, 18.507], [115.6, 19.168], [56.5, 18.117], [95.8, 19.199],
           [100.4, 18.309], [99.5, 18.395], [102.3, 17.873], [52.8, 18.277], [146.5, 19.233], [94.5, 17.279], [104, 19.231], [75.4, 17.42],
           [175.8, 16.823], [208, 17.852], [103.4, 18.007], [50.2, 17.825], [75.7, 18.651], [51.5, 18.296], [60.1, 17.962], [65.3, 18.684],
           [87.3, 19.667], [69.3, 17.815], [190.3, 18.724], [71, 18.259], [280.3, 19.187], [347.9, 19.281], [95.2, 19.739], [21.3, 18.424],
           [47.5, 18.357], [107.7, 18.005], [51.5, 18.258], [87.3, 17.529], [292.3, 19.186], [99.2, 19.088], [100.7, 19.075], [71.9, 19.126],
           [62.1, 18.336], [54.7, 17.99], [96, 19.092], [95.7, 19.192]]
      - label: "Other"
        style: points
        points:
          [[401.8, 18.066], [103, 18.624], [56.5, 18.823], [170.5, 18.253], [36.4, 18.737], [407.1, 19.765], [46.8, 18.845], [126.9, 18.519],
           [218.6, 18.762], [76.2, 19.704], [209.1, 18.969], [250.5, 19.366], [137.5, 18.976], [100.9, 18.264], [176.1, 19.638], [72.3, 19.379],
           [135.6, 19.171]]
---

## Summary

We present **69 previously unreported archival extragalactic supernovae and transients** (`52` galaxy-hosted `PSN` + `17` `Other`) discovered in ESA Gaia DR4 `EpochPhotometry` spanning 2014-2019, visually vetted against Legacy DR10 / Pan-STARRS1 / DES cutouts, cleared against live `30"` WIS-TNS, Gaia Science Alerts, and AAVSO VSX catalogs, and officially minted on WIS-TNS (`Bulks #303968, #304439, #304469, #304476-#304478, #304504-#304505, #304653, #305389, #305402`).

## Method & Sample Properties

- Candidates require multi-epoch Gaia DR4 `G`-band transient behavior (`P_SN >= 0.9999` or monotonic post-peak fade with `Delta G >= 1.2 mag`), visual host-galaxy / blank-sky verification, and zero pre-existing Gaia Science Alerts or WIS-TNS reports.
- Peak magnitudes span `G = 16.82` to `19.77` Vega (e.g., bright off-nuclear spiral-host supernovae `AT 2015ot` at `G = 17.53`, `AT 2014kh` at `G = 17.76`, `AT 2015or` at `G = 18.01`).
- The full `69`-row catalog with Gaia DR4 source IDs, WIS-TNS designations, first-detection UTC timestamps, peak magnitudes, durations, and bulk report numbers is attached in `gaia_dr4_photometric_archival_sne.csv`.
