---
id: chandra-nicer-xmm-fast-xray-microflares
name: "Sub-second globular-cluster UCXB micro-flaring (Chandra + NICER) and eight uncataloged 2023–2025 XMM-Newton flares"
batch_count: 8
short_description: "Chandra/NICER confirm 0.5–10 s UCXB micro-flaring plus 8 uncataloged 2023–2025 triple-camera XMM-Newton flares"
subtitle: "0.5″ Chandra ACIS + 16 µs HRC-S · 33.95 Ms NICER limits · 14.95 Ms XMM-Newton (6 new flare sources, 0 blank-sky FXTs)"
claim: "Archival 0.5 arcsec Chandra ACIS (559.9 ks) and 16 us HRC-S (350.9 ks) imaging localize persistent 0.5–10 s NICER soft X-ray micro-flaring to a known 28.18-min globular-cluster ultracompact X-ray binary (g^2(0.5 s) = 3.39–7.82 vs. 1.00 on the adjacent steady qLMXB), while a 33.95 Ms NICER survey sets pooled 95% CL sub-second micro-burst limits down to < 0.0086 bursts/day and a 14.95 Ms triple-camera XMM-Newton (EPIC-pn x MOS1 x MOS2) survey identifies 8 uncataloged 2023–2025 flares across 6 stellar/compact sources and bounds extragalactic blank-sky FXTs below < 51.4–56.7 deg^-2 yr^-1."
claim_type: "new candidates and calibrated upper limits"
status: candidate
kind: xray-fast-microflare-survey
uat:
  - X-ray transient sources
  - X-ray binary stars
  - Flare stars
  - Globular star clusters
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: findings/assets/chandra-nicer-xmm-fast-xray-microflares/figure.webp
  figure_caption: "Left: 0.5″ Chandra UCXB sub-second bunching vs. steady control. Center: 33.95 Ms NICER micro-burst limits. Right: 8 uncataloged XMM flares."
  crosshair: false
coords: null
identifiers:
  - "XMM 0921280201"
  - "XMM 0921880101"
  - "XMM 0923400201"
  - "XMM 0923640301"
  - "XMM 0943533001"
  - "XMM 0961270601"
summary_rows:
  - label: chandra + nicer
    value: "g²(0.5 s) = 3.39–7.82 · 33.95 Ms NICER"
    dim: "910.8 ks Chandra ACIS+HRC-S confirms sub-second regime on known 28.18-min UCXB"
  - label: nicer rate limit
    value: "< 0.0086 bursts day⁻¹ (pooled 95% CL)"
    dim: "τ = 50 ms, ≥ 60 photons across 14,044 clean observations (27,304 live null slides)"
  - label: xmm new flares
    value: "8 uncataloged 2023–2025 flares (6 sources)"
    dim: "EPIC-pn × MOS1 × MOS2 coincidence across 255 obs (14.95 Ms; 0/510 blank-sky null FPs)"
  - label: extragalactic fxt
    value: "< 51.4–56.7 deg⁻² yr⁻¹ (95% CL)"
    dim: "0 extragalactic blank-sky FXTs across 10.48 Ms (1.922 deg² Ms)"
reproduce:
  command: "python3 findings/code/chandra-nicer-xmm-fast-xray-microflares/verify_finding.py"
  files:
    - path: findings/code/chandra-nicer-xmm-fast-xray-microflares/verify_finding.py
      label: "Checks every table row, count, and rate limit against released CSVs (standard library only)"
    - path: findings/code/chandra-nicer-xmm-fast-xray-microflares/xmm_2023_2025_triple_camera_flares.csv
      label: "All 8 uncataloged 2023–2025 triple-camera XMM-Newton flares (6 unique sources)"
    - path: findings/code/chandra-nicer-xmm-fast-xray-microflares/nicer_33p95ms_microburst_rate_limits.csv
      label: "33.95 Ms NICER 95% CL sub-second micro-burst rate limits across 7 target classes"
    - path: findings/code/chandra-nicer-xmm-fast-xray-microflares/xmm_extragalactic_fxt_rate_limits.csv
      label: "14.95 Ms XMM-Newton 95% CL blank-sky extragalactic FXT rate limits"
  repo: null
  data_inputs: "Research note and tables: https://doi.org/10.5281/zenodo.25773405. Public NASA HEASARC NICER, Chandra CSC/archive, and ESA XMM-Newton EPIC event files."
credit:
  observed_by: "NASA Chandra, NASA NICER, and ESA XMM-Newton"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Chandra, NICER, and XMM-Newton"
  release: "Public HEASARC and XMM-Newton Science Archive observations (through 2025)"
  usage_rules: "Public archival X-ray event data (HEASARC / XSA)."
known_check:
  date: "2026-12-26"
  sources:
    - "4XMM-DR14 and 5XMM catalogs (positive-control verified)"
    - "Gaia DR3, Pan-STARRS1 DR2, Legacy Surveys DR10, and HEASARC TAP"
    - "Live Zenodo, DataCite, arXiv, and Skydex (2,292 findings)"
  result: "The Chandra-localized globular-cluster source is a known published 28.18-min UCXB candidate; its sub-second aperiodic flaring regime is newly characterized here. None of the 8 XMM-Newton flares (6 sources) appears in 4XMM/5XMM, arXiv, Zenodo, DataCite, or Skydex flare reports. CDS SIMBAD and unauthenticated OpenAlex were unavailable on 2026-12-26."
reported_to: "Zenodo (doi:10.5281/zenodo.25773405). Not peer reviewed."
---

## Plain-language summary

Using three space X-ray observatories together, we pinpoint rapid sub-second X-ray micro-flaring inside a globular cluster to a known ultracompact binary star and report eight previously uncataloged fast X-ray flares from six stars in recent XMM-Newton data. Across millions of seconds of clean archival monitoring, we find zero unidentified extragalactic fast X-ray flashes and place tight upper limits on how often they occur.

## Introduction

Fast sub-second to hundred-second X-ray flashes probe magnetars, compact-object accretion instabilities, stellar superflares, and extragalactic fast X-ray transients (FXTs). Separating true astrophysical impulses from particle background and detector glitches requires hardware-independent coincidence across multiple detectors or telescopes.

## Methods

In NICER (14,044 clean observations, 33.95 Ms combined live exposure from a 45.72 Ms production manifest), we ran a 25-vs-25 Focal Plane Module cross-bank coincidence and imaginary-bispectrum search paired with 27,304 inline time-shifted null slides. To localize the resulting globular-cluster rapid-flaring detection inside NICER's 5 arcmin collimator, we analyzed 21 archival Chandra ACIS (559.9 ks) and 6 Chandra HRC-S (350.9 ks, 16 us timing) observations resolving 120 core point sources. Independently, across 255 clean XMM-Newton observations (14.95 Ms, 510 inline +/-500 s null slides), we required simultaneous spatial (<= 8 arcsec) and temporal coincidence across EPIC-pn and MOS1/MOS2 with a 10–12 keV soft-proton veto.

## Results

Chandra resolves the 0.5–10 s flaring unambiguously to a single known 28.18-min globular-cluster UCXB (6.48 arcsec from boresight), independently confirmed in 16 us HRC-S with g²(0.5 s) = 3.39–7.82 (Bonferroni p = 8.0e-8) while the adjacent steady qLMXB sits at g²(0.5 s) = 1.00. Pooled NICER limits reach < 0.0086 bursts day⁻¹ (tau = 50 ms, >= 60 photons). In XMM-Newton, 8 uncataloged 2023–2025 flares (6 unique sources: 2 faint late-M dwarf superflares at G ~ 19.3, 3 foreground M/K-dwarf flares, and 1 reddened Galactic-plane source) survived visual inspection, with 0 extragalactic blank-sky FXTs (< 51.4–56.7 deg⁻² yr⁻¹):

| Flare | Date (UTC) | Duration (s) | Counts (pn / MOS) | Score S | pn–MOS sep (") | Median E (keV) | Gaia G (mag) |
|---|---|---:|---:|---:|---:|---:|---:|
| XMM-F01 | 2025-06-20 | 200 | 15 / 7 | 33.21 | 2.23 | 0.97 | 19.3 |
| XMM-F02 | 2023-10-17 | 200 | 22 / 17 | 28.40 | 1.79 | 1.20 | 19.28 |
| XMM-F03 | 2024-03-14 | 200 | 25 / 11 | 21.99 | 0.70 | 1.03 | 15.21 |
| XMM-F04 | 2025-01-12 | 200 | 41 / 22 | 19.22 | 1.85 | 0.79 | 11.23 |
| XMM-F05 | 2024-03-31 | 200 | 15 / 6 | 19.15 | 0.57 | 1.04 | 20.75 |
| XMM-F06 | 2024-03-31 | 200 | 14 / 7 | 18.67 | 1.83 | 1.31 | 20.75 |
| XMM-F07 | 2024-01-31 | 200 | 35 / 18 | 16.11 | 0.74 | 0.97 | 13.52 |
| XMM-F08 | 2025-01-12 | 200 | 37 / 20 | 15.34 | 1.33 | 0.83 | 11.23 |

## Discussion

No X-ray spectral fits beyond median photon energy are claimed for the 6 uncataloged XMM-Newton sources, and CDS SIMBAD and unauthenticated OpenAlex were unavailable on the verification date (to be re-checked on release day; full record at https://doi.org/10.5281/zenodo.25773405). High-cadence multi-epoch X-ray/optical follow-up can measure flare recurrence and test accretion-disk instability models for the UCXB sub-second flaring regime.
