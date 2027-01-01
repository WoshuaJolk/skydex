---
id: rubin-lsstcam-forced-photometry-2026-sne
name: "Five Forced-Photometry-Verified 2026 Rubin/LSSTCam Supernovae (lead: AT 2026aubp)"
batch_count: 5
short_description: "Five forced-photometry-verified Jun-Dec 2026 Rubin LSSTCam supernovae (AT 2026aubg-aubh, AT 2026aubp-aubr)"
claim: "Epoch-by-epoch Rubin LSSTCam forced-photometry verification paired with 5-panel cutout QA across Jun-Dec 2026 confirms five clean extragalactic supernovae minted on WIS-TNS (AT 2026aubg, AT 2026aubh via Bulk #305404; AT 2026aubp, AT 2026aubq, AT 2026aubr via Bulk #305412), eliminating variable AGN and QSO interlopers via flat pre-explosion baselines."
claim_type: new discovery
kind: supernova
uat:
  - Supernovae
  - Transient sources
  - Time domain astronomy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2026-12-31"
viewer: figure
images:
  cutout: null
  survey: legacy
  cutout_label: "AT 2026aubp field · Legacy DR10 reference"
  fov_arcsec: 24
  figure: findings/assets/rubin-lsstcam-forced-photometry-2026-sne/figure.webp
  figure_caption: "Rubin LSSTCam Science, Template, Difference, Legacy DR10, and forced-photometry montage for Jun-Oct 2026 SNe."
coords:
  ra_deg: 60.74132
  dec_deg: -48.0925
identifiers:
  - AT 2026aubp
  - AT 2026aubq
  - AT 2026aubr
  - AT 2026aubg
  - AT 2026aubh
summary_rows:
  - label: Supernovae verified
    value: "5 forced-photometry SNe"
    dim: "Bulks #305404 (2) & #305412 (3)"
  - label: Discovery window
    value: "2026 Jun - Dec"
    dim: "4 off-nuclear PSNs + 1 faint-host transient"
  - label: Vetting gate
    value: "Full Rubin forced photometry"
    dim: "flat pre-explosion baselines, 0 Gaia DR3"
reproduce:
  files:
    - path: findings/code/rubin-lsstcam-forced-photometry-2026-sne/rubin_fp_verified_5_sne.csv
      label: Coordinates, discovery UTC, photometry, and bulk IDs for all 5 forced-photometry-verified SNe
  data_inputs: "Public Vera C. Rubin Observatory LSSTCam alerts and forced photometry via Fink, Legacy DR10 cutouts, and WIS-TNS."
credit:
  observed_by: "Vera C. Rubin Observatory (LSSTCam)"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "Vera C. Rubin Observatory LSSTCam"
  release: "Public Fink LSST alert & forced-photometry stream (2026)"
  usage_rules: "Public Rubin / Fink data"
---

## Summary

Full epoch-by-epoch Rubin LSSTCam forced-photometry auditing combined with 5-panel Science/Template/Difference/Legacy DR10 cutout inspection confirms **five clean 2026 extragalactic supernovae**, minted on WIS-TNS on 2026-12-31 UTC (`Bulks #305404` and `#305412`):

- **Jun-Oct 2026 forced-photometry sweep (`Bulk #305412`):** `AT 2026aubp`, `AT 2026aubq` (`r = 21.97`, off-nuclear on an edge-on golden disk galaxy), and `AT 2026aubr` (`i = 21.90`, faint-host transient).
- **Nov-Dec 2026 bright/medium SN sweep (`Bulk #305404`):** `AT 2026aubg` and `AT 2026aubh` (both off-nuclear `PSN` with flat pre-explosion forced-photometry baselines and zero prior TNS/Gaia matches).
