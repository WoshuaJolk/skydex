---
id: roman-prism-type-ia-depth
name: "Roman WFI PRISM Type Ia Supernova Classification Depth (4,195 s Benchmark)"
short_description: "320 injected supernovae in Roman PRISM frames give 79% SN Ia recovery at F129 < 24.0 with 0/160 false positives"
claim: "Across 24 variable transients in six 4,195-second Roman WFI PRISM exposures (Programs 1084 and 1088, 2026 December 6) and 320 artificial supernovae injected directly into the real dispersed frames, Type Ia supernovae are recovered at 79% for F129 < 24.0 AB, 55% (11/20) for F129 = 24.0-24.5 AB, and 11% (6/54) fainter than 24.5 AB, with 0/160 core-collapse supernovae misclassified as secure Type Ia."
claim_type: survey completeness benchmark
kind: supernova-spectroscopy-limits
uat:
  - Type Ia supernovae
  - Spectroscopy
  - Near infrared astronomy
moving: false
discoverer: "Ayan Mitra, Phuong M. Cao (@pmcao)"
discovered_date: "2026-12-27"
viewer: data-plot
images:
  cutout: null
  survey: auto
coords:
  ra_deg: null
  dec_deg: null
identifiers:
  - Roman PID 1084
  - Roman PID 1088
  - Valency W_5hdre4pu
summary_rows:
  - label: Real PRISM sample
    value: "24 variable transients"
    dim: "4,195 s (6 exposures, 2026 Dec 6)"
  - label: Recovery (F129 < 24.0)
    value: "79% of injected SN Ia"
    dim: "11/20 at 24.0-24.5; 6/54 at >24.5"
  - label: False-positive rate
    value: "0 / 160 non-Ia SNe"
    dim: "0% CC-SN contamination"
  - label: Real classifications
    value: "1 firm + 1 likely SN Ia"
    dim: "z = 0.565 +/- 0.013 and z = 0.490 +/- 0.013"
reproduce:
  files:
    - path: findings/code/roman-prism-type-ia-depth/completeness_by_mag.csv
      label: Binned SN Ia recovery and CC-SN false-positive rate vs. F129 magnitude
    - path: findings/code/roman-prism-type-ia-depth/artificial_supernovae.csv
      label: All 320 artificial supernova injections (160 SN Ia + 160 non-Ia)
    - path: findings/code/roman-prism-type-ia-depth/table2_prism_results.csv
      label: PRISM spectroscopic classification results for all 24 deep-field transients
    - path: findings/code/roman-prism-type-ia-depth/leave_one_out.csv
      label: Leave-one-exposure-out and wavelength-split stability tests
  data_inputs: "Public NASA Roman WFI Programs 1084 and 1088 Level-2 PRISM exposures from MAST; companion preprint at https://hub.valency.io/works/W_5hdre4pu."
credit:
  observed_by: "NASA Roman Space Telescope (WFI Commissioning Programs 1084 and 1088)"
  measured_by: "Ayan Mitra, Phuong M. Cao (@pmcao)"
  found_by: "Ayan Mitra, Phuong M. Cao (@pmcao)"
data:
  survey: "NASA Roman Space Telescope WFI"
  release: "Programs 1084 and 1088 public Level-2 MAST archive"
  usage_rules: "Public NASA/STScI MAST data"
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-prism-type-ia-depth/completeness_by_mag.csv", "x": "f129_mag_center", "y": ["ia_recovery_pct", "cc_false_pos_pct"], "err": "ia_err_pct"}
    mode: "scatter"
    x_label: "F129 magnitude (AB)"
    y_label: "SN Ia recovery (%)"
    series:
      - label: "SN Ia recovery (%)"
        style: points
        points:
          [[22.5, 77.8, 8], [23.25, 87.5, 6.8], [23.75, 74.3, 7.4], [24.25, 55, 11.1], [24.75, 16.7, 8.8], [25.5, 8.3, 4.6]]
      - label: "CC-SN false positive (%)"
        style: points
        points:
          [[22.5, 0], [23.25, 0], [23.75, 0], [24.25, 0], [24.75, 0], [25.5, 0]]
---

## Summary

We benchmark the spectroscopic Type Ia supernova classification depth of NASA Roman Space Telescope WFI PRISM using six public 2026 December 6 exposures (`4,195 s` total) covering 24 confirmed variable transients in Programs `1084` and `1088`, paired with 320 artificial supernovae (160 Type Ia, 160 core-collapse) injected directly into the real dispersed frames (companion public preprint: [Valency Hub W_5hdre4pu](https://hub.valency.io/works/W_5hdre4pu)).

## Key Results

- **Empirical sample (`24` transients):** One firm Type Ia supernova (`SN 2026anng`, `z = 0.565 +/- 0.013` on our scale, matching R. Tata independent `z = 0.577` TNS classification within `1 sigma`), one likely Type Ia (`SN 2026anne`, `z = 0.490 +/- 0.013`, sensitive to single-exposure and blue/red-half splits in `leave_one_out.csv`), and 22 transients too faint or blended to classify at `4,195 s`.
- **Injection-recovery depth (`320` artificial SNe):**
  - `F129 < 24.0 AB`: **79%** Type Ia recovery.
  - `F129 = 24.0-24.5 AB`: **55%** (`11 / 20`) Type Ia recovery.
  - `F129 > 24.5 AB`: **11%** (`6 / 54`) Type Ia recovery.
  - **Purity:** **`0 / 160`** injected core-collapse supernovae passed as secure Type Ia under the same criteria.

## Caveats

- The deep-field scope was restricted to Programs 1084 and 1088 after inspecting all 41 initial public reports; the full protocol and leave-one-out diagnostics are recorded in the attached tables and public preprint.
- Field-star spectra show a detector-dependent wavelength zero-point scatter of `1.5 +/- 0.6 px`, carried as a `+/- 0.013` systematic uncertainty in PRISM redshifts.
