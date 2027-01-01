---
id: gaia-dr4-3-eruptive-yso-outbursts
name: "Three Uncataloged Gaia DR4 Eruptive YSO Outbursts (lead: AT 2016jop)"
batch_count: 3
short_description: "Three uncataloged pre-2020 (2015-2018) Gaia DR4 EXor/FUor young stellar object outbursts (Delta G = 2.4-2.8 mag)"
claim: "Three previously uncataloged pre-2020 (2015-2018) eruptive young stellar object outbursts from ESA Gaia DR4 VariYso and EpochPhotometry (AT 2016jop, AT 2015kd, AT 2016jor; Delta G = 2.44-2.81 mag at 1.1-1.8 kpc) passed visual cutout inspection and zero-hit WIS-TNS, Gaia Science Alerts, VSX, and eRASS1 checks (WIS-TNS Bulk #302315)."
claim_type: new discovery
kind: eruptive-yso
uat:
  - Young stellar objects
  - Eruptive variable stars
  - Time domain astronomy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  survey: ps1
  cutout_label: "AT 2016jop star-forming field · PS1 reference"
  fov_arcsec: 24
  figure: findings/assets/gaia-dr4-3-eruptive-yso-outbursts/figure.webp
  figure_caption: "Gaia DR4 G/BP/RP outburst light curves and optical cutouts of the uncataloged eruptive YSO outbursts."
coords:
  ra_deg: 261.723021
  dec_deg: -33.575481
identifiers:
  - AT 2016jop
  - AT 2015kd
  - AT 2016jor
summary_rows:
  - label: YSO outbursts
    value: "3 uncataloged EXor/FUor"
    dim: "AT 2016jop, AT 2015kd, AT 2016jor"
  - label: Outburst amplitude
    value: "Delta G = 2.44 to 2.81 mag"
    dim: "G_peak = 15.15 to 18.54 Vega"
  - label: Distances
    value: "1.08 to 1.79 kpc"
    dim: "Gaia DR4 astrometric parallaxes"
  - label: Prior catalogs
    value: "0 TNS, GSA, VSX, eRASS1"
    dim: "WIS-TNS Bulk #302315 (Reports 339685/86/89)"
reproduce:
  files:
    - path: findings/code/gaia-dr4-3-eruptive-yso-outbursts/gaia_dr4_3_eruptive_ysos.csv
      label: Catalog of all 3 uncataloged Gaia DR4 eruptive YSO outbursts
  data_inputs: "ESA Gaia DR4 VariYso and EpochPhotometry tables, DECaPS2/PS1 cutouts, and WIS-TNS certificates."
credit:
  observed_by: "ESA Gaia (DR4), DECaPS2, Pan-STARRS1"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "ESA Gaia DR4"
  release: "Gaia DR4 VariYso + EpochPhotometry"
  usage_rules: "Public ESA Gaia DR4 archive"
---

## Summary

We identify **three previously uncataloged pre-2020 eruptive young stellar object (EXor/FUor-type) outbursts** in ESA Gaia DR4 `VariYso` and `EpochPhotometry` (`AT 2016jop`, `AT 2015kd`, and `AT 2016jor`), all passing visual cutout vetting and zero-hit WIS-TNS (`30"`), Gaia Science Alerts, AAVSO VSX, and eRASS1 checks (`Bulk #302315`, 2026-12-24). A fourth eruptive YSO included in Bulk `#302315` (`AT 2018mxw`) is excluded from this entry and credited to Jacob West-Roberts (`@jwestrob`, `j0748-2546-fuor-mid-ir-outburst`, 2026-12-13).

## Targets

- **AT 2016jop** (`Gaia DR4 5976190462578348288`, `d ~ 1,083 pc`, `#339685`): `Delta G = 2.44 mag` multi-year eruptive YSO rise from `2016-03-08` (`G = 16.896`) to peak `G = 15.146` (`2018-03-29`).
- **AT 2015kd** (`Gaia DR4 2071180328481167488`, `d ~ 1,790 pc`, `#339686`): `Delta G = 2.81 mag` FUor/EXor outburst rising from `G = 18.169` (`2015-04-15`) to `G = 16.295` (`2015-09-21`).
- **AT 2016jor** (`Gaia DR4 427198406706007680`, `#339689`): Pre-2020 eruptive YSO outburst starting `2016-12-19` (`G = 18.536`, 10 photometric points).
