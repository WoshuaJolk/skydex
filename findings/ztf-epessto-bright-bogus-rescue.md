---
id: ztf-epessto-bright-bogus-rescue
name: "AT 2026arbo & AT 2026arbp (Bright ZTF Transients Rescued from Bogus Scores)"
batch_count: 2
short_description: "Two bright (<19.5 mag) active ZTF transients rescued from high bogus scores; AT 2026arbp confirmed by 4 surveys"
claim: "Auditing bright (<19.5 mag) ZTF alerts suppressed by automated stamp_classifier bogus scores recovers two genuine active extragalactic transients minted on WIS-TNS (Bulk #302653): blue hostless AT 2026arbo (g = 18.65, rescued from bogus = 0.94 near an r = 14.1 star) and off-nuclear spiral-host supernova AT 2026arbp (r = 19.46, rescued from bogus = 0.65 within 4 hours of first detection and subsequently confirmed by WFST, PS2, and ATLAS)."
claim_type: new discovery
kind: supernova
uat:
  - Supernovae
  - Transient sources
  - Time domain astronomy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2026-12-27"
viewer: figure
images:
  cutout: null
  survey: ps1
  cutout_label: "AT 2026arbo field · PS1 reference"
  fov_arcsec: 30
  figure: findings/assets/ztf-epessto-bright-bogus-rescue/figure.webp
  figure_caption: "ZTF Science, Template, Difference, and PS1 cutouts for rescued bright transients AT 2026arbo and AT 2026arbp."
coords:
  ra_deg: 123.424351
  dec_deg: -12.179509
identifiers:
  - AT 2026arbo
  - AT 2026arbp
  - ZTF26acobpja
  - ZTF26acowhbi
summary_rows:
  - label: Rescued targets
    value: "AT 2026arbo & AT 2026arbp"
    dim: "WIS-TNS Bulk #302653 (2026-12-27)"
  - label: AT 2026arbo
    value: "g = 18.65 (bogus = 0.94)"
    dim: "drb = 0.9996-1.000; ePESSTO+ Dec -12.2 deg"
  - label: AT 2026arbp
    value: "r = 19.46 (bogus = 0.65)"
    dim: "4-survey confirmed: ZTF, WFST, PS2, ATLAS"
  - label: Host offset
    value: "2.74 arcsec (~5.4 kpc)"
    dim: "AT 2026arbp on z_phot = 0.108 spiral"
reproduce:
  files:
    - path: findings/code/ztf-epessto-bright-bogus-rescue/ztf_bright_bogus_rescue.csv
      label: Photometry, bogus/drb scores, and multi-survey verification for AT 2026arbo and AT 2026arbp
  data_inputs: "Public ZTF alerts via ALeRCE, Pan-STARRS1 / Legacy Survey DR10 cutouts, and WIS-TNS multi-survey internal names."
credit:
  observed_by: "Zwicky Transient Facility (P48), WFST, Pan-STARRS2, ATLAS"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "Zwicky Transient Facility (ZTF)"
  release: "Public ALeRCE ZTF alert stream (Dec 2026)"
  usage_rules: "Public ZTF / ALeRCE data"
---

## Summary

Sweeping `255` bright (`< 19.5 mag`) active late-December 2026 ZTF alerts specifically for real transients suppressed by high automated `stamp_classifier` `bogus` scores near bright field stars or spiral disks rescued **two genuine bright discoveries**, minted on WIS-TNS (`Bulk #302653`, 2026-12-27):

- **AT 2026arbo** (`ZTF26acobpja`, `123.424351, -12.179509`): Active blue hostless transient (`g = 18.653`, `+1.7 mag` rise after `r > 20.08` non-detection, 4 alerts with `drb = 0.9996-1.0000`, `0` Gaia/PS1/VSX/SNAD matches within `6"`), suppressed at `bogus = 0.94` by an `r = 14.10` star `11.84"` away.
- **AT 2026arbp** (`ZTF26acowhbi`, `104.449866, +32.280805`): Caught 4 hours after first detection (`r = 19.461, g = 19.465`, `0.028"` stationary over `2.12 hr`, `drb = 0.9996`) at `2.74"` (`~5.4 kpc`) off-nuclear on a blue spiral galaxy (`z_phot = 0.108 +/- 0.024`, `M_g ~ -19.0`), rescued from `bogus = 0.65`. By 2026-12-29 it was independently cross-detected by **three additional surveys** (`WFST261216aspiu`, `PS26mkg`, `ATLAS26prl`).
