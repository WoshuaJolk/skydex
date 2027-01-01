---
id: rubin-feb-jun-2026-fink-tag-audit
name: "Early-2026 Rubin/LSSTCam Fink Broker Tag Completeness Audit (16 vs. 0 Discoveries)"
batch_count: 16
short_description: "Completeness audit of four Rubin Fink SN tags (Feb-Jun 2026): 16 TNS discoveries in sn_near_galaxy vs 0 in 3 other tags"
claim: "A systematic completeness audit of all four supernova-relevant Fink Rubin/LSSTCam broker tags across 2026 Feb 1 - Jun 20 finds 16 visually verified, previously unclaimed transients minted on WIS-TNS from sn_near_galaxy_candidate (2,297 OIDs -> 80 clean -> 16 TNS), versus 0 unclaimed clean multi-night survivors across hostless_candidate (670 OIDs), early_snia_candidate (187 OIDs), and most_likely_sn (100 OIDs)."
claim_type: survey completeness benchmark
kind: transient-broker-audit
uat:
  - Supernovae
  - Transient sources
  - Time domain astronomy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2026-12-22"
viewer: data-plot
images:
  cutout: null
  survey: auto
coords:
  ra_deg: null
  dec_deg: null
identifiers:
  - AT 2025anez
  - AT 2025anfa
  - AT 2025anfb
  - AT 2026apmt
  - AT 2026apna
  - AT 2026apnb
summary_rows:
  - label: sn_near_galaxy
    value: "16 verified TNS finds"
    dim: "2,297 OIDs -> 80 Stage-2 clean (7 PSNs)"
  - label: hostless_candidate
    value: "0 clean multi-night finds"
    dim: "670 OIDs (~91% single-alert commissioning)"
  - label: MLSN + early_snia
    value: "0 unclaimed survivors"
    dim: "287 OIDs -> 3 clean -> 0 unclaimed on TNS"
  - label: Time window
    value: "2026 Feb 1 - Jun 20"
    dim: "COSMOS, EDFS, and WFD Rubin fields"
reproduce:
  files:
    - path: findings/code/rubin-feb-jun-2026-fink-tag-audit/fink_tag_completeness.csv
      label: Alert-to-discovery funnel across all four Rubin Fink supernova tags
  data_inputs: "Public Vera C. Rubin Observatory LSSTCam alerts via Fink broker API (2026 Feb 1 - Jun 20) and WIS-TNS."
credit:
  observed_by: "Vera C. Rubin Observatory (LSSTCam), Fink Broker"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "Vera C. Rubin Observatory LSSTCam (Fink Broker)"
  release: "2026 Feb 1 - Jun 20 early operations"
  usage_rules: "Public Rubin / Fink broker data"
viewer_data:
  plot:
    made_from: {"file": "findings/code/rubin-feb-jun-2026-fink-tag-audit/fink_tag_completeness.csv", "x": "tag_index", "y": ["stage2_clean_survivors", "unclaimed_tns_discoveries"]}
    mode: "scatter"
    x_label: "Fink tag (1=sn_near_gal, 2=hostless, 3=early_snia, 4=mlsn)"
    y_label: "Stage-2 clean survivors"
    series:
      - label: "Stage-2 clean survivors"
        style: points
        points:
          [[1, 80], [2, 0], [3, 2], [4, 1]]
      - label: "Verified TNS discoveries"
        style: points
        points:
          [[1, 16], [2, 0], [3, 0], [4, 0]]
---

## Summary

We audited all four supernova-relevant Fink Rubin/LSSTCam alert tags across the early-2026 commissioning/early-operations window (`2026-02-01` to `2026-06-20`) under identical Stage-2 multi-night quality cuts (`>= 5` clean detections, `>= 3` nights, `>= 5 d`, `0.75 <= ap/psf <= 1.30`, `rms <= 0.16"`), Gaia DR3 / ZTF / eRASS1 / Milliquas rejection, visual cutout inspection, and live `30"` WIS-TNS clearance.

## Funnel Results

| Tag Index | Fink Tag | Unique OIDs | Stage-2 Clean | Unclaimed TNS Finds |
|---:|---|---:|---:|---:|
| 1 | `sn_near_galaxy_candidate` | `2,297` | `80` | **`16`** |
| 2 | `hostless_candidate` | `670` | `0` | **`0`** |
| 3 | `early_snia_candidate` | `187` | `2` | **`0`** |
| 4 | `most_likely_sn` | `100` | `1` | **`0`** |

- **`sn_near_galaxy_candidate` (`16` TNS discoveries):** `AT 2025aney`, `AT 2025anez`, `AT 2025anfa`–`anfc`, `AT 2026apms`–`apmz`, and `AT 2026apna`–`apnc` (7 clean off-nuclear `PSN` including barred-spiral `AT 2026apmt` and 2.0-mag riser `AT 2026apna`, plus long-lived nuclear transients).
- **Commissioning alert artifacts in `hostless_candidate`:** `99.6%` of alerts clustered in `2026-02-20` to `03-10` with `~91%` single-alert OIDs, yielding zero stationary multi-night survivors in the top `350` (`<= 23.0 AB`) objects.
