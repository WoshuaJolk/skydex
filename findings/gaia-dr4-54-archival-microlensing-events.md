---
id: gaia-dr4-54-archival-microlensing-events
name: "54 Pre-2020 Archival Gaia DR4 Microlensing Events (lead: AT 2017kky)"
batch_count: 54
short_description: "54 visually vetted pre-2020 (2015-2019) Gaia DR4 gravitational microlensing events registered on WIS-TNS"
claim: "A systematic audit of ESA Gaia DR4 VariMicrolensing and EpochPhotometry combined with visual DECaPS2/PS1 cutout inspection and zero-hit WIS-TNS, Gaia Science Alerts, VSX, and OGLE-IV EWS checks recovers 54 previously unreported pre-2020 (2015-2019) Galactic gravitational microlensing events minted on WIS-TNS (Bulks #302311, #302315, #302319-302320, #302323-302325)."
claim_type: new discovery
kind: gravitational-microlensing
uat:
  - Gravitational microlensing
  - Galactic bulge
  - Time domain astronomy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  survey: ps1
  cutout_label: "AT 2017kky bulge field · PS1 reference"
  fov_arcsec: 24
  figure: findings/assets/gaia-dr4-54-archival-microlensing-events/figure.webp
  figure_caption: "DECaPS2 optical cutouts and Gaia DR4 G/BP/RP light curves for lead archival microlensing events AT 2017kky-2015kc."
coords:
  ra_deg: 268.528375
  dec_deg: -30.178206
identifiers:
  - AT 2017kky
  - AT 2017kkz
  - AT 2015kb
  - AT 2015kc
  - AT 2017kla
  - AT 2017klr
summary_rows:
  - label: Events registered
    value: "54 archival microlenses"
    dim: "2015-2019 Gaia DR4 VariMicrolensing"
  - label: Amplitude & baseline
    value: "Delta G = 0.71 to 2.96 mag"
    dim: "flat baselines MAD = 0.003-0.062 mag"
  - label: Einstein timescales
    value: "t_E = 24.2 to 248.5 d"
    dim: "notable double-peak AT 2017klr (248.5 d)"
  - label: Archive clearance
    value: "0 prior TNS, GSA, VSX, OGLE"
    dim: "WIS-TNS Bulks #302311 to #302325"
reproduce:
  files:
    - path: findings/code/gaia-dr4-54-archival-microlensing-events/gaia_dr4_54_microlensing.csv
      label: Complete 54-event catalog with Gaia DR4 source IDs, ICRS coords, epochs, and TNS reports
  data_inputs: "ESA Gaia DR4 VariMicrolensing and EpochPhotometry tables, DECaPS2 and Pan-STARRS1 cutouts, and WIS-TNS discovery certificates."
credit:
  observed_by: "ESA Gaia (DR4), DECaPS2, Pan-STARRS1"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "ESA Gaia DR4"
  release: "Gaia DR4 VariMicrolensing + EpochPhotometry"
  usage_rules: "Public ESA Gaia DR4 archive"
---

## Summary

Mining ESA Gaia DR4 `VariMicrolensing` and `EpochPhotometry` across 2015-2019 with flat-baseline (`MAD = 0.003-0.062 mag`) quality cuts, visual DECaPS2/PS1 cutout verification, and live `30"` WIS-TNS, Gaia Science Alerts, AAVSO VSX, and OGLE-IV EWS exclusion yields **54 previously unreported pre-2020 Galactic microlensing events**, all minted on WIS-TNS on 2026-12-24 (`Bulks #302311, #302315, #302319-302320, #302323-302325`).

## Sample Highlights

- **High-amplitude lead quartet (`#302311`):** `AT 2017kky` (`Delta G = 2.86 mag`, `t_E = 57.3 d`, `u_0 = 0.050`), `AT 2017kkz` (`Delta G = 2.96 mag`, `t_E = 94.4 d`, `u_0 = 0.055`), `AT 2015kb` (`Delta G = 2.64 mag`, `t_E = 56.1 d`), and `AT 2015kc` (`Delta G = 2.29 mag`, `t_E = 73.6 d`).
- **Long-timescale & high-latitude outliers:** `AT 2017kla` (`t_E = 175.9 d`, `Delta G = 2.55 mag`), `AT 2017klr` (`t_E = 248.5 d`, double-peaked light curve suggestive of caustic crossing or annual parallax), and `AT 2017klv` at high Galactic latitude (`b = +36.6 deg`).
- **Two held-out controls:** Two additional candidates from the parent pool (`Gaia DR4 5864043300204348416` and `5963748840026276224`) were excluded after web checks flagged possible prior literature mentions.
