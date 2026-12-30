---
id: wds-21179p2630-gaia-dr4-sextuple
name: WDS 21179+2630 AB
short_description: "Candidate compact 960 AU (3+3) six-star hierarchical system 540 ly away in Gaia DR4"
claim: "WDS 21179+2630 AB (Gaia DR4 1847647484240503808 + 1847647479943626752; 165.7 pc, 5.79 arcsec / 960 AU projected) is a candidate compact (2+1)+(2+1) six-body hierarchical system in Gaia DR4, pairing a corroborated 9.35 d / 686.0 d triple (Subsystem B, 12.83x Mardling-Aarseth stability margin) with a 55.93-sigma accelerating / 16.45-sigma jerking companion (Subsystem A, 991.5x above maximum wide-companion pull from B), while directly excluding visual star DAM 228 AC as a 1,257 pc background star."
claim_type: new discovery
kind: multiple-star
uat:
  - Multiple stars
  - Astrometric binary stars
  - Space astrometry
  - Radial velocity
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 24
  survey: ps1
  blink_surveys:
    - ps1
    - dss2
    - unwise
  scale_label: '5.8" (960 AU at 165.7 pc)'
coords:
  ra_deg: 319.746254
  dec_deg: 26.550862
  epoch_mjd: 57936.0
identifiers:
  - "WDS 21179+2630"
  - "J 3134 AB"
  - "Gaia DR4 1847647484240503808"
  - "Gaia DR4 1847647479943626752"
  - "doi:10.5281/zenodo.25757711"
summary_rows:
  - label: hierarchy
    value: "Candidate (2+1) + (2+1) six-body"
    dim: "sep 5.79\" (960 AU at 165.7 pc / 540 ly)"
  - label: subsystem B triple
    value: "P_in 9.353 d · P_out 686.01 d"
    dim: "SB1 17.63s + astrometric 122s · 12.83x MA01 margin"
  - label: subsystem A curvature
    value: "55.93s accel · 16.45s jerk"
    dim: "991.5x above max pull from B · Ac ~ 0.065-0.091 M_sun"
  - label: null control
    value: "0 / 1,000 shifted-sky matches (<1,500 AU)"
    dim: "<0.003 false pairs/sky (95% CL) · DAM 228 AC at 1,257 pc"
viewer_data:
  plot:
    made_from: {"file": "findings/code/wds-21179p2630-gaia-dr4-sextuple/five_pairs_census.csv", "x": "sep_au", "y": ["ma01_margin"], "by": "status", "log": "xy"}
    mode: "scatter"
    x_label: "Projected separation (AU)"
    y_label: "MA01 stability margin (ratio / crit)"
    x_log: true
    y_log: true
    series:
      - label: "Primary Candidate (3+3)"
        style: points
        points:
          [[960, 12.83]]
      - label: "Known MSC / Prior Listing"
        style: points
        points:
          [[550, 1.82], [6451, 1.7]]
      - label: "Rejected (Unstable)"
        style: points
        points:
          [[8770, 0.96], [391, 0.01]]
reproduce:
  command: "python3 scripts/09_final_audit_builder.py (in external repository)"
  files:
    - path: findings/code/wds-21179p2630-gaia-dr4-sextuple/five_pairs_census.csv
      label: Five-system Gaia DR4 nss_multiple_orbits pair census (stability and acceleration metrics)
    - path: findings/code/wds-21179p2630-gaia-dr4-sextuple/sext3_dr4_two_body.csv
      label: Primary Gaia DR4 nss_two_body_orbit solutions for WDS 21179+2630 AB
    - path: findings/code/wds-21179p2630-gaia-dr4-sextuple/sextuple_full_physics_audit.json
      label: Complete physics audit, DR3/DR4 comparison, DAM 228 AC check, and 1,000-trial null control
  repo: "https://github.com/rpinho/space/tree/main/gaia_dr4_sextuple_wds21179_2026"
  data_inputs: "ESA Gaia DR4 (gaia_source, nss_multiple_orbits, nss_two_body_orbit, nss_masses), Gaia DR3, WDS (B/wds/wds), Tokovinin MSC (J/ApJS/235/6), El-Badry et al. (2021)."
credit:
  observed_by: "ESA Gaia (DR3, DR4); Washington Double Star Catalog observers"
  measured_by: "Ricardo Pinho (@rpinho), with AI-assisted coding and dual blind cross-lab verification"
  found_by: "Ricardo Pinho (@rpinho); prior note on Subsystem B dips by Russell (2026-12-09, AS-047)"
data:
  survey: "ESA Gaia DR4"
  release: "Gaia DR4 + Gaia DR3 + VizieR WDS/MSC"
  usage_rules: "Public ESA Gaia and VizieR archival data"
known_check:
  date: "2026-12-29"
  sources:
    - "Washington Double Star Catalog (B/wds/wds)"
    - "Tokovinin Multiple Star Catalog (J/ApJS/235/6, verified with live Mizar positive control)"
    - "El-Badry et al. (2021, J/MNRAS/506/2269)"
    - "Russell (2026-12-09, AS-047) Gaia DR4 nss_multiple_orbits census"
    - "Skydex internal catalog"
  result: "Cataloged in WDS since 1897 purely as a visual double (J 3134 AB) and in El-Badry+21 as a wide binary (R = 5.10e-6); 0 rows in Tokovinin MSC (verified against Mizar). Russell (AS-047) previously noted photometric dips in B; this entry reports the candidate (3+3) six-body architecture, DAM 228 AC exclusion, and 1,000-trial null control."
reported_to: "Zenodo, DOI 10.5281/zenodo.25757711"
---

## Plain-language summary
A pair of stars in Vulpecula cataloged since 1897 as an ordinary visual double (`WDS 21179+2630 AB`, 540 light-years away) actually hosts multi-body orbital motion inside both resolved components in Gaia DR4, making it a candidate compact six-body system separated by only 960 AU. We also show directly from Gaia DR4 parallax that the nearby third visual star (`DAM 228 AC`) is an unrelated background star eight times farther away.

## Introduction
Compact high-order multiples test how star formation builds nested hierarchies without dynamical ejection. While Gaia DR4 `nss_multiple_orbits` reveals thousands of individual hierarchical triples, resolved co-moving pairs in which both components show multi-body orbits are rare.

## Methods
We queried all 12,422 nearby (`parallax > 2.5 mas`, `parallax_over_error > 8`, proper motion `> 15 mas/yr`) Gaia DR4 `nss_multiple_orbits` sources and ran a 3D KD-tree search within 50,000 AU, finding 21 co-moving pairs and 5 pairs combining a two-period `OrbitalAlternativeMultiple` triple with an `OrbitalAlternativeAcceleration` or `OrbitalAlternativeJerk` companion. Each pair was vetted using Mardling & Aarseth (2001) stability, wide-companion gravitational acceleration upper bounds, 3D velocity checks, Tokovinin MSC queries (verified with Mizar as a positive control), and a 1,000-trial shifted-sky Monte Carlo null control.

## Results
`WDS 21179+2630 AB` (`SEXT-3`, `plx = 6.047 +/- 0.018` and `6.021 +/- 0.018 mas`, agreeing to `1.04 sigma`; `sep = 5.79"` = `960 AU`) is the sole uncataloged compact survivor (`0` directed matches across 1,000 shifted-sky trials below 1,500 AU; `< 0.003` false pairs/sky at 95% CL):

| Component | Gaia DR4 Source ID | Key Orbital / Curvature Signal | Stability / Exclusion |
|---|---|---|---|
| Subsystem B | `1847647479943626752` | `SB1` `9.364 d` (`17.63s`) + `Orbital` `682.5 d` (`75.95s`) + joint `9.353 d` / `686.01 d` (`122s`, `m = 0.765 + 0.123 + 0.145 M_sun`) | `P_out/P_in = 73.34` (`12.83x` MA01 margin) |
| Subsystem A | `1847647484240503808` | `55.93s` accel (`0.769 mas/yr^2`) + `16.45s` jerk (`0.512 mas/yr^3`); `Ac ~ 0.065-0.091 M_sun` | `991.5x` above max pull from B |
| `DAM 228 AC` | `1847647484240504448` | `plx = 0.795 +/- 0.027 mas` (`1,257 pc`), `G = 15.10` | Excluded background star |

Among the other four pairs, `SEXT-1` (`0.01x` MA01, 2:1 alias) and `SEXT-5` (`0.96x` MA01) are rejected as unstable, `SEXT-2` is a known MSC triple failing `|Delta RV| < 5 km/s`, and `SEXT-4` (`TYC 7188-1606-1`) was previously listed in community notes.

## Discussion
We classify `WDS 21179+2630 AB` strictly as a **candidate** `(3+3)` six-body system because Subsystem A shows an unresolved inner-period conflict between Gaia DR4 (`41.12 d` astrometric, `7.5 sigma`, predicting `K1 ~ 7.06 km/s` yet lacking a DR4 `SB1`) and Gaia DR3 (`4.36 d` `SB1`, `10.54 sigma`, potentially affected by RVS blending with B at `5.79"`). If neither inner period on A holds, the system is a `(2+3)` quintuple rather than a `(3+3)` sextuple. Spatially resolved high-resolution ground-based epoch spectroscopy of A and B is the decisive next test.
