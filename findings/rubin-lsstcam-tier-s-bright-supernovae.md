---
id: rubin-lsstcam-tier-s-bright-supernovae
name: "24 Bright Rubin/LSSTCam Tier-S & <22 mag Extragalactic Transients (AT 2026aqzf-aqzt, arbq-arby)"
batch_count: 24
short_description: "24 bright (peak 21.1-22.9 AB) Rubin LSSTCam Tier-S crown-jewel and <22 mag transients registered on WIS-TNS"
claim: "A bright-end Rubin LSSTCam survey across Jun-Nov 2026 identifies 24 high-S/N extragalactic supernovae and hostless transients (15 Tier-S Crown Jewels AT 2026aqzf-aqzt via Bulk #302640 plus 9 bright <22.0 mag Tier-B1 transients AT 2026arbq-arby via Bulk #302654), spanning up to 44 detections and 56-day Type Ia-like baselines."
claim_type: new discovery
kind: supernova
uat:
  - Supernovae
  - Transient sources
  - Time domain astronomy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2026-12-27"
viewer: data-plot
images:
  cutout: null
  survey: auto
coords:
  ra_deg: null
  dec_deg: null
identifiers:
  - AT 2026aqzf
  - AT 2026aqzi
  - AT 2026aqzs
  - AT 2026aqzt
  - AT 2026arbq
  - AT 2026arby
summary_rows:
  - label: Transients minted
    value: "24 bright Rubin SNe"
    dim: "15 Tier-S (#302640) + 9 Tier-B1 (#302654)"
  - label: Peak brightness
    value: "21.12 to 22.18 AB"
    dim: "brightest i = 21.12 AB (AT 2026aqzs)"
  - label: Best sampled
    value: "up to 44 dets / 55.9 d"
    dim: "AT 2026aqzi (26 dets, 55.9 d), AT 2026aqzt (44 dets)"
reproduce:
  files:
    - path: findings/code/rubin-lsstcam-tier-s-bright-supernovae/rubin_tier_s_b1_24_bright_sne.csv
      label: Complete 24-object bright Rubin/LSSTCam Tier-S and Tier-B1 catalog
    - path: findings/code/rubin-lsstcam-tier-s-bright-supernovae/span_vs_peak.csv
      label: Observed duration vs. peak AB magnitude by sample tier
  data_inputs: "Public Vera C. Rubin Observatory LSSTCam alerts via Fink/ANTARES and WIS-TNS certificates (#302640, #302654)."
credit:
  observed_by: "Vera C. Rubin Observatory (LSSTCam)"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "Vera C. Rubin Observatory LSSTCam"
  release: "Public Fink/ANTARES LSST alert stream (2026 Jun-Dec)"
  usage_rules: "Public Rubin / Fink data"
viewer_data:
  plot:
    made_from: {"file": "findings/code/rubin-lsstcam-tier-s-bright-supernovae/span_vs_peak.csv", "x": "span_days", "y": ["peak_ab_mag"], "by": "tier"}
    mode: "scatter"
    x_label: "Observed duration (days)"
    y_label: "Peak Rubin AB magnitude"
    invert_y: true
    series:
      - label: "Tier_S_Crown"
        style: points
        points:
          [[14.98, 21.538], [14.96, 21.927], [17.93, 21.565], [55.93, 21.689], [3.97, 21.91], [3.97, 21.995], [16.01, 21.838], [16.01, 21.852],
           [16.01, 21.65], [16.01, 21.943], [16.01, 21.803], [8.02, 21.954], [8.02, 21.73], [16.01, 21.116], [55.96, 22.185]]
      - label: "Tier_B1_Bright"
        style: points
        points:
          [[12.92, 21.328], [16.01, 21.505], [8.02, 21.583], [16.01, 21.663], [16.01, 21.677], [17.99, 21.735], [14.99, 21.899], [5, 21.918],
           [12.93, 21.968]]
---

## Summary

We catalog **24 bright (`peak = 21.12-22.18 AB`) multi-night Vera C. Rubin Observatory LSSTCam extragalactic transients** vetted across June-November 2026 and registered on WIS-TNS on 2026-12-27 UTC across two bright-sample bulk filings:

- **Tier-S Crown Jewels (`Bulk #302640`, 15 finds, `AT 2026aqzf`–`AT 2026aqzt`):** High-reliability (`rel ~ 1.0`) multi-night hostless and deep-field supernovae, including `AT 2026aqzs` (`i = 21.116`), `AT 2026aqzh` (`i = 21.565`), `AT 2026aqzi` (`26` detections over `55.93 d`, `17` nights, XMM-LSS Type Ia-like evolution), and `AT 2026aqzt` (`44` detections, `ANT2026ycr364tuz381`).
- **Tier-B1 Bright (`< 22.0 mag`) Extragalactic Transients (`Bulk #302654`, 9 finds, `AT 2026arbq`–`AT 2026arby`):** Bright multi-epoch Rubin transients cleared against Gaia DR3, Pan-STARRS, and live `30"` WIS-TNS checks.
