---
id: rubin-lsstcam-blank-template-live-transients
name: "Ten Blank-Template Rubin/LSSTCam Transients (lead: AT 2026auem)"
batch_count: 10
short_description: "Ten visually verified blank-template Rubin LSSTCam transients (Dec 2026-Jan 2027, Bulks #305408, #305419, #305506)"
claim: "Blank-template multi-night filtering (templateFlux <= 0.35 * psfFlux, 0 negative 5-sigma epochs, 0 Gaia DR3 counterparts) paired with 5-panel Science/Template/Difference/Legacy DR10 cutout QA discovers 10 active Rubin LSSTCam supernovae and transients minted on WIS-TNS (AT 2026aubm-aubo, AT 2026aubw, AT 2026auem-auer; Bulks #305408, #305419, #305506)."
claim_type: new discovery
kind: supernova
uat:
  - Supernovae
  - Transient sources
  - Time domain astronomy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2027-01-01"
viewer: figure
images:
  cutout: null
  survey: legacy
  cutout_label: "AT 2026auem field · Legacy DR10 reference"
  fov_arcsec: 24
  figure: findings/assets/rubin-lsstcam-blank-template-live-transients/figure.webp
  figure_caption: "5-panel Rubin Science, Template, Difference, Legacy DR10, and light-curve QA montage for live blank-template discoveries."
coords:
  ra_deg: 64.55732
  dec_deg: -47.23028
identifiers:
  - AT 2026auem
  - AT 2026auen
  - AT 2026aueo
  - AT 2026auep
  - AT 2026aueq
  - AT 2026auer
  - AT 2026aubm
  - AT 2026aubn
  - AT 2026aubo
  - AT 2026aubw
summary_rows:
  - label: Transients minted
    value: "10 blank-template Rubin finds"
    dim: "Bulks #305408, #305419, #305506"
  - label: Selection cuts
    value: "tplFlux <= 0.35 * psfFlux"
    dim: "neg5 = 0, 0 Gaia DR3, rms <= 0.136 arcsec"
  - label: Live Jan 1 catch
    value: "6 Dec 2026-Jan 2027 risers"
    dim: "incl. 2 ELAIS-S1 blank-template risers"
  - label: Negative controls
    value: "23/24 QSOs/vars vetoed in #305419"
    dim: "positive-controlled live 30 arcsec TNS check"
reproduce:
  files:
    - path: findings/code/rubin-lsstcam-blank-template-live-transients/rubin_blank_template_10_transients.csv
      label: Coordinates, discovery UTC, photometry, and bulk IDs for all 10 blank-template transients
  data_inputs: "Public Vera C. Rubin Observatory LSSTCam alerts via Fink, Legacy Survey DR10 cutouts, and WIS-TNS certificates."
credit:
  observed_by: "Vera C. Rubin Observatory (LSSTCam)"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "Vera C. Rubin Observatory LSSTCam"
  release: "Public Fink LSST alert stream (Dec 2026 - Jan 2027)"
  usage_rules: "Public Rubin / Fink data"
---

## Summary

Applying strict blank-template multi-night selection (`r:templateFlux <= 0.35 * r:psfFlux`, `>= 3` detections across `>= 3` nights, `neg5 = 0`, `0` Gaia DR3 counterparts, `rms <= 0.136"`), 5-panel Science/Template/Difference/Legacy DR10 visual inspection, and positive-controlled live `30"` WIS-TNS pre-flight checks yields **10 verified Rubin/LSSTCam transients** registered across three bulk submissions on 2026-12-31 and 2027-01-01 UTC:

- **Live Dec 2026-Jan 2027 sniper (`Bulk #305506`, 6 finds):** `AT 2026auem` (`PSN`, `~2"` W of golden galaxy, `S/N = 17.5`), `AT 2026auen` and `AT 2026auep` (blank-template ELAIS-S1 multi-band risers), `AT 2026aueo` (`+0.6 mag` rise), `AT 2026aueq` (`PSN`, `~3"` SW of galaxy), and `AT 2026auer` (`PSN`, `~1"` NE of faint host).
- **Dec 31 blank-template sweep (`Bulk #305408`, 3 finds):** `AT 2026aubm`, `AT 2026aubn`, and `AT 2026aubo`.
- **22.0-22.8 mag forced-photometry deep audit (`Bulk #305419`, 1 survivor out of 24):** `AT 2026aubw` (`i = 22.035`, `TMP = 25.22 AB`), passing after epoch-by-epoch forced-photometry vetting rejected 23 QSOs and multi-month variables.
