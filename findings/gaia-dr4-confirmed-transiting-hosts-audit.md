---
id: gaia-dr4-confirmed-transiting-hosts-audit
name: "Empirical Gaia DR4 Non-Single-Star Audit of All 3,640 Confirmed Transiting Exoplanet Hosts"
short_description: "Calibrates a sharp SB1 gof=-2.0 cliff (p=4.1e-4), flags a 19.8 sigma binary in TIC 437041147 b, and maps 48 accelerators"
claim: >-
  A lossless 64-bit ESA Gaia DR4 non-single-star audit across all 3,640 confirmed transiting exoplanet hosts (4,749 planets) in the NASA Exoplanet Archive shows 66.7% (46/69) of raw orbital hosts are spurious, establishes a sharp SB1 overfit cliff at gof = -2.0 (0/9 real below vs. 7/8 real above, Fisher p = 4.11e-4), uncovers a hidden 19.8 sigma, 0.328 Msun AstroSpectroSB1 binary inside the 2026 validated host TIC 437041147 b alongside spot-rotation mimicry in TIC 150070085, and catalogs 48 blended=0 JerkColour accelerators with a 2.53x giant-planet excess inside 500 pc (p = 5.58e-3).
claim_type: new discovery
status: confirmed
kind: exoplanet-host-purity-audit
uat:
  - Exoplanets
  - Astrometric binary stars
  - Spectroscopic binary stars
  - Transit photometry
  - Gaia
moving: false
discoverer: "Ayan Mitra, Phuong M. Cao (@pmcao)"
discovered_date: "2026-12-25"
viewer: figure
images:
  figure: "findings/assets/gaia-dr4-confirmed-transiting-hosts-audit/fig1_dr4_purity_diagnostic.webp"
  figure_caption: "Empirical Gaia DR4 non-single-star purity diagnostics across all 3,640 confirmed transiting exoplanet hosts, showing the SB1 gof = -2.0 overfitting cliff separating 9/9 sparse-RVS cadence aliases from 7/8 physical recoveries (p = 4.11e-4), alongside astrometric scanning-law artifacts and blind 1:1 mass benchmarks."
summary_rows:
  - label: Lossless DR4 census
    value: "3,640 / 3,640 hosts (100%)"
    dim: "7.80% raw (284/3,640) vs. 30.7% active TOIs -> 1.92% clean after purity cuts"
  - label: SB1 gof=-2.0 cliff
    value: "0/9 real below vs. 7/8 above"
    dim: "Fisher p = 4.11e-4 · removes 100% of sparse-RVS aliases despite conf = 0.97-1.00"
  - label: Case studies
    value: "TIC 437041147 b (19.8 sigma)"
    dim: "0.328 Msun 34.23 d binary in 2026 validated host · TIC 150070085 2*P_rot spot mimic"
  - label: JerkColour census
    value: "48 blended=0 accelerators"
    dim: "6 known RV + 34 new single-star hosts · 2.53x giant-planet excess <500 pc (p=5.58e-3)"
  - label: Blind controls
    value: "4/4 exact 1:1 SB1 recoveries"
    dim: "WASP-18 b, HIP 65 A b, KELT-1 b, and TOI-5882 b masses reproduced"
reproduce:
  command: "python3 findings/code/gaia-dr4-confirmed-transiting-hosts-audit/verify.py"
  files:
    - path: findings/code/gaia-dr4-confirmed-transiting-hosts-audit/verify.py
      label: Offline verification of 81 NSS solutions, SB1 gof=-2.0 Fisher test, case studies, and 48 JerkColour hosts
    - path: findings/code/gaia-dr4-confirmed-transiting-hosts-audit/supp_17_sb1_sb2_overfit_audit.csv
      label: Complete audit of all 17 Gaia DR4 SB1/SB2 spectroscopic orbits on confirmed transiting hosts
    - path: findings/code/gaia-dr4-confirmed-transiting-hosts-audit/supp_48_jerkcolour_confirmed_hosts.csv
      label: Catalog of all 48 blended=0 Gaia DR4 JerkColour astrometric accelerators among confirmed hosts
    - path: findings/code/gaia-dr4-confirmed-transiting-hosts-audit/supp_81_nss_solutions_69_hosts_purity.csv
      label: Purity classification of all 81 Gaia DR4 nss_two_body_orbit solutions across 69 unique hosts
  repo: null
  data_inputs: "NASA Exoplanet Archive pscomppars (3,640 confirmed transiting hosts with exact 64-bit gaia_dr4_id) joined to ESA Gaia DR4 TAP (gaia_source, nss_two_body_orbit, nss_acceleration_astro, nss_masses) and MAST TESS light curves."
credit:
  observed_by: "ESA Gaia; NASA TESS; NASA Exoplanet Archive surveys"
  measured_by: "ESA/Gaia/DPAC (DR4); NASA Exoplanet Archive; Mitra & Cao (2026)"
  found_by: "Ayan Mitra and Phuong M. Cao (@pmcao)"
data:
  survey: "NASA Exoplanet Archive, ESA Gaia DR4, TESS"
  release: "Gaia DR4 (2026) and Zenodo v1 (2026-12-25)"
  usage_rules: "CC BY 4.0 (https://doi.org/10.5281/zenodo.25640099). Public NASA/Exoplanet Archive and ESA/Gaia data."
known_check:
  date: "2026-12-25"
  sources:
    - NASA Exoplanet Archive
    - NASA ADS
    - arXiv
    - Zenodo
    - SkyDex catalog & PRs
  result: "Individual outer companions in TOI-3362 and TOI-5027 appear in SkyDex (gaia-dr4-toi2158d-toi5027c-toi3362c-3d-orbits); no prior lossless 3,640-host Gaia DR4 NSS purity audit, SB1 gof=-2.0 cliff calibration, TIC 150070085 spot-mimic diagnosis, or TIC 437041147 b binary discovery found."
reported_to: "Zenodo v1 (2026-12-25) https://doi.org/10.5281/zenodo.25640099; Valency Hub 2.0.0 https://hub.valency.io/works/W_qv5drr76"
---

## Plain-language summary
Gaia DR4 flags hundreds of stars already known to host confirmed transiting exoplanets as potential binaries, but two-thirds of those raw orbital solutions are pipeline artifacts. Auditing all 3,640 confirmed hosts yields an empirical quality cut that strips out 100% of sparse spectroscopic aliases while exposing a hidden M-dwarf companion in the 2026 validated system TIC 437041147 b and mapping 48 genuine long-period astrometric accelerators.

## Introduction
Applying Gaia DR4 non-single-star (NSS) catalogs blindly to planet vetting risks rejecting real planets due to sparse radial-velocity overfitting or scanning-law artifacts. Confirmed transiting exoplanet hosts with established masses and TESS light curves provide an empirical ground-truth benchmark to calibrate Gaia DR4 NSS purity.

## Methods
We parsed exact 64-bit `gaia_dr4_id` strings for all 3,640 confirmed transiting hosts (4,749 planets) in the NASA Exoplanet Archive (`pscomppars`) and retrieved 100.0% matches across `gaia_source`, `nss_two_body_orbit` (81 solutions across 69 hosts), `nss_acceleration_astro` (48 `JerkColour` hosts), and `nss_masses` (55 rows). Each orbital solution was audited against published RV masses, TESS rotation periods, and astrometric goodness-of-fit diagnostics.

## Results
Raw DR4 indicators flag 7.80% (284/3,640) of confirmed hosts, roughly four times below active TOIs (30.7%), dropping to 1.92% clean after purity calibration. Among the 17 `SB1`/`SB2` solutions, a sharp cliff at `gof = -2.0` removes 100% (9/9, including WASP-14 and K2-368) of sparse-RVS aliases despite `conf_spectro_period = 0.97-1.00`, while retaining 7/8 physical recoveries (Fisher p = 4.11e-4, including 4 blind 1:1 mass matches: WASP-18 b, HIP 65 A b, KELT-1 b, TOI-5882 b). The sole false positive above `gof = -2.0`, 135 Myr star TIC 150070085 (6.32 sigma, P = 6.16 d), tracks twice its TESS spot-rotation period (`P_rot = 2.89 d`). Conversely, 2026 statistically validated host TIC 437041147 b harbors a real 19.8 sigma `AstroSpectroSB1` companion (`m2 = 0.328 +/- 0.010 Msun`, P = 34.23 d, e = 0.228). All 48 `JerkColour` hosts have `blended = 0`, revealing 34 single-star accelerators without archive outer planets and a 2.53x giant-planet excess inside 500 pc (3.41% vs. 1.37%, Fisher p = 5.58e-3; Neptunes 0/193).

## Discussion
Combining `gof >= -2.0` with TESS rotation checks eliminates 66.7% of raw orbital false positives while preserving physical binaries and outer perturbers. Full 9-page manuscript and all three machine-readable catalogs are archived at [Zenodo (10.5281/zenodo.25640099)](https://doi.org/10.5281/zenodo.25640099).

## Published Paper (Valency Hub)
The companion paper — *An Empirical Gaia DR4 Non-Single-Star Audit of 3,640 Confirmed Transiting Exoplanet Hosts: Pipeline False-Positive Diagnostics, 48 Astrometric Accelerators, and Hidden Companions in 2026 Validated Systems* (Mitra & Cao) — is published at [Valency Hub (`2.0.0`, 0 weaknesses / 3 strengths)](https://hub.valency.io/works/W_qv5drr76) alongside [Zenodo (10.5281/zenodo.25640099)](https://doi.org/10.5281/zenodo.25640099).
