---
superseded_by: roman-wfi-25-vetted-tns-transients
id: roman-wfi-17-vetted-tns-transients
name: "Roman WFI: 17 Vetted WIS-TNS Transient Discoveries (Dec 2026)"
batch_count: 17
short_description: "Consolidated catalog of 17 vetted Roman WFI NIR transients registered on WIS-TNS (5 PSN, 12 Other; PFAC & HLTDS)"
claim: "We consolidate 17 vetted near-infrared transient candidates from public Nancy Grace Roman Space Telescope WFI commissioning imaging (PFAC and HLTDS fields) registered on WIS-TNS between 2026-12-16 and 2026-12-18 UTC (5 PSN, 12 Other; Report Nos. 337208-337795). This entry replaces 17 individual single-AT PRs and excludes the 12 Roman ATs already published as standalone Skydex findings. All 17 candidates remain unclassified pending spectroscopy."
claim_type: new discovery
status: candidate
kind: transient-candidate
uat:
  - Supernovae
  - Transient sources
  - Infrared astronomy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao, Ayan Mitra"
discovered_date: "2026-12-18"
viewer: data-plot
coords:
  ra_deg: 265.292990
  dec_deg: 73.238120
identifiers:
  - "AT 2026anne"
  - "AT 2026annf"
  - "AT 2026anng"
  - "AT 2026annh"
  - "AT 2026anni"
  - "AT 2026annj"
  - "AT 2026annm"
  - "AT 2026annn"
  - "AT 2026anno"
  - "AT 2026annp"
  - "AT 2026annq"
  - "AT 2026anyf"
  - "AT 2026anyg"
  - "AT 2026anyh"
  - "AT 2026anyl"
  - "AT 2026anyo"
  - "AT 2026aobp"
reported_to: "WIS-TNS (Report Nos. 337208-337795)"
reproduce:
  data: "findings/code/roman-wfi-17-vetted-tns-transients/roman_tns_17_catalog.csv"
  notes: "CSV lists exact WIS-TNS report/certificate URLs, J2000 coords, photometry, and vetting caveats for all 17 entries."
viewer_data:
  plot:
    title: "17 Vetted Roman WFI WIS-TNS Transients: Peak AB Mag vs Baseline Arc"
    x_label: "Observed Arc (days)"
    y_label: "Peak Brightness (AB mag, brighter up)"
    y_invert: true
    series:
      - label: "Other (n=12)"
        mode: markers
        color: "#0570b0"
        points:
          - [30.91, 22.612]
          - [5.87, 24.25]
          - [30.89, 23.553]
          - [30.9, 25.698]
          - [5.86, 24.397]
          - [5.89, 25.814]
          - [5.91, 25.923]
          - [38.47, 24.182]
          - [28.22, 24.301]
          - [30.75, 26.179]
          - [5.89, 24.955]
          - [0.08, 26.473]
      - label: "PSN (n=5, incl. lead AT 2026annm)"
        mode: markers
        color: "#d95f02"
        points:
          - [5.92, 24.59]
          - [5.93, 24.509]
          - [5.9, 25.554]
          - [44.59, 24.167]
          - [5.91, 23.372]
---

## Summary

This consolidated entry replaces 17 individual single-object Roman PRs (closed in line with Skydex batching guidance) and indexes **17 vetted Roman WFI near-infrared transient candidates** registered on WIS-TNS between **2026-12-16 and 2026-12-18 UTC** (Report Nos. `337208`–`337795`): **EDFS/HLTDS** (`1`), **PFAC** (`16`). The catalog comprises **5 `PSN`** (`AT 2026annm, annn, anno, annp, annq`, led by `AT 2026annm` at `0.22"` north of an extended source) and **12 `Other`**, spanning **`22.61–26.47 AB`** at peak and **`0.08–44.59 d`** in observed arc. Twelve other Roman ATs (`AT 2026anyn, anzr, aobl, aobm, aobn, aobq, aobr, aobt, aobx, aoci, aock, aoem`) are intentionally excluded to avoid duplication.

## Vetting & Known-Object Checks

All 17 candidates were vetted in public Roman L2/L3 multi-band imaging (`F087–F184`) using multi-detector / roll-angle checks, predecessor-persistence checks where applicable (e.g., `AT 2026aobp`: `0/96` persistence across two dithered `WFI03` visits), and archival screening against **WIS-TNS** (`15"` live cone prior to filing), **Gaia**, **PS1/Legacy**, and **ZTF**.

## Catalog Table

| Designation | Report | Field | RA (deg) | Dec (deg) | Cat | Filters | N | Arc (d) | Peak AB |
| --- | ---: | --- | ---: | ---: | --- | --- | ---: | ---: | ---: |
| [AT 2026anne](https://www.wis-tns.org/object/2026anne) | [337208](https://www.wis-tns.org/object/2026anne/discovery-cert) | PFAC | 264.49020 | +73.15300 | Other | `F087,F129,F158` | 6 | 30.91 | 22.612 |
| [AT 2026annf](https://www.wis-tns.org/object/2026annf) | [337209](https://www.wis-tns.org/object/2026annf/discovery-cert) | PFAC | 263.42405 | +72.96947 | Other | `F087,F106,F129,F158` | 5 | 5.87 | 24.250 |
| [AT 2026anng](https://www.wis-tns.org/object/2026anng) | [337210](https://www.wis-tns.org/object/2026anng/discovery-cert) | PFAC | 263.94728 | +73.04346 | Other | `F087,F106,F129,F158` | 7 | 30.89 | 23.553 |
| [AT 2026annh](https://www.wis-tns.org/object/2026annh) | [337211](https://www.wis-tns.org/object/2026annh/discovery-cert) | PFAC | 265.25390 | +73.00720 | Other | `F087,F106,F129,F158` | 5 | 30.90 | 25.698 |
| [AT 2026anni](https://www.wis-tns.org/object/2026anni) | [337212](https://www.wis-tns.org/object/2026anni/discovery-cert) | PFAC | 263.49472 | +73.04999 | Other | `F106,F129,F158` | 4 | 5.86 | 24.397 |
| [AT 2026annj](https://www.wis-tns.org/object/2026annj) | [337213](https://www.wis-tns.org/object/2026annj/discovery-cert) | PFAC | 263.96940 | +73.30372 | Other | `F106,F158` | 3 | 5.89 | 25.814 |
| [AT 2026annm](https://www.wis-tns.org/object/2026annm) | [337221](https://www.wis-tns.org/object/2026annm/discovery-cert) | PFAC | 265.29299 | +73.23812 | PSN | `F087,F106,F129,F158` | 5 | 5.92 | 24.590 |
| [AT 2026annn](https://www.wis-tns.org/object/2026annn) | [337222](https://www.wis-tns.org/object/2026annn/discovery-cert) | PFAC | 265.01015 | +73.06952 | PSN | `F087,F106,F158` | 4 | 5.93 | 24.509 |
| [AT 2026anno](https://www.wis-tns.org/object/2026anno) | [337223](https://www.wis-tns.org/object/2026anno/discovery-cert) | PFAC | 264.21876 | +72.97449 | PSN | `F087,F106,F129,F158` | 5 | 5.90 | 25.554 |
| [AT 2026annp](https://www.wis-tns.org/object/2026annp) | [337224](https://www.wis-tns.org/object/2026annp/discovery-cert) | PFAC | 264.49527 | +73.28759 | PSN | `F106,F129` | 4 | 44.59 | 24.167 |
| [AT 2026annq](https://www.wis-tns.org/object/2026annq) | [337225](https://www.wis-tns.org/object/2026annq/discovery-cert) | PFAC | 265.26410 | +73.10703 | PSN | `F087,F106,F129,F158` | 5 | 5.91 | 23.372 |
| [AT 2026anyf](https://www.wis-tns.org/object/2026anyf) | [337593](https://www.wis-tns.org/object/2026anyf/discovery-cert) | PFAC | 265.45138 | +73.12868 | Other | `F087,F106,F158,F184` | 5 | 5.91 | 25.923 |
| [AT 2026anyg](https://www.wis-tns.org/object/2026anyg) | [337594](https://www.wis-tns.org/object/2026anyg/discovery-cert) | PFAC | 263.92649 | +73.22339 | Other | `F087,F106,F129,F158` | 9 | 38.47 | 24.182 |
| [AT 2026anyh](https://www.wis-tns.org/object/2026anyh) | [337595](https://www.wis-tns.org/object/2026anyh/discovery-cert) | PFAC | 264.99753 | +73.26864 | Other | `F087,F106,F158,F184` | 10 | 28.22 | 24.301 |
| [AT 2026anyl](https://www.wis-tns.org/object/2026anyl) | [337599](https://www.wis-tns.org/object/2026anyl/discovery-cert) | PFAC | 264.27240 | +73.42007 | Other | `F158` | 4 | 30.75 | 26.179 |
| [AT 2026anyo](https://www.wis-tns.org/object/2026anyo) | [337602](https://www.wis-tns.org/object/2026anyo/discovery-cert) | PFAC | 263.63565 | +73.29479 | Other | `F087,F106,F129,F158,F184` | 6 | 5.89 | 24.955 |
| [AT 2026aobp](https://www.wis-tns.org/object/2026aobp) | [337795](https://www.wis-tns.org/object/2026aobp/discovery-cert) | EDFS/HLTDS | 58.80825 | -49.31905 | Other | `F087,F129,F158` | 3 | 0.08 | 26.473 |

## Caveats & Limitations

- **No spectroscopy or host redshifts:** None of the 17 candidates have spectroscopic classifications; host offsets of `0.06–0.26"` (`AT 2026annn`, `AT 2026anyo`, `AT 2026anyl`) leave nuclear AGN/variable origins possible.
- **Single-epoch & persistence/subtraction caveats:** `AT 2026aobp` was active on a single date (`2026-10-11`, `WFI03`) after a blank `Sep 29` baseline; `AT 2026annj`, `AT 2026annp`, and `AT 2026annq` note nearby source/background contamination; `AT 2026anyh` lacks a pre-event limit.
- **Team attribution note:** Individual WIS-TNS certificates list `Phuong M. Cao`, `Anna Cao`, and `Alex Cao` (`337208`–`337795`); `Ayan Mitra` is listed on Dec 17 reports (`337593`–`337595`).

## Reproducibility

The full machine-readable catalog (including TNS report/certificate URLs and per-object vetting notes) is committed at `findings/code/roman-wfi-17-vetted-tns-transients/roman_tns_17_catalog.csv`.
