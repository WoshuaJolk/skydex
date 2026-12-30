---
id: gaia-dr4-active-tois-multiplicity-triage
name: "Gaia DR4 Multiplicity Triage of 5,126 Active TESS Objects of Interest"
short_description: "Gaia DR4 flags 30.7% (1,575/5,126) of active TOI hosts, with 18 BD-desert companions and 12 stable triples"
claim: >-
  A deduplicated, magnitude-matched ESA Gaia DR4 audit of all 5,126 unique active TESS Object of Interest (PC and APC) hosts flags 30.7% (1,575/5,126) via 576 two-body orbits, 300 JerkColour accelerations (254 pure), and 745 non-NSS RV/RUWE anomalies, revealing a brightness-controlled T < 11 short-period excess (38.6% vs. 25.8%, Fisher p = 1.16e-5), 18 brown-dwarf-desert companions, and 12 dynamically stable hierarchical triples versus 4 cadence aliases.
claim_type: new discovery
status: confirmed
kind: exoplanet-candidate-triage
uat:
  - Eclipsing binary stars
  - Exoplanet catalogs
  - Brown dwarfs
  - Astrometric binary stars
  - Transit photometry
  - Gaia
moving: false
discoverer: "Ayan Mitra, Phuong M. Cao (@pmcao)"
discovered_date: "2026-12-25"
viewer: figure
images:
  figure: "findings/assets/gaia-dr4-active-tois-multiplicity-triage/fig1_toi_dr4_demographics.webp"
  figure_caption: "Full-catalog Gaia DR4 multiplicity demographics across 5,126 active PC and APC TESS Object of Interest hosts, separating orbital, JerkColour acceleration, and RV/RUWE channels across orbital period, TESS magnitude (T < 11 brightness-controlled excess), and transit radius."
summary_rows:
  - label: Full active TOI census
    value: "1,575 / 5,126 flagged (30.7%)"
    dim: "26.1% PC (1,204/4,620) · 75.9% APC (371/489) · 99.1-99.4% DR4 completeness"
  - label: DR4 channels
    value: "576 NSS | 300 JerkColour | 745 RV/RUWE"
    dim: "252 exact P_TOI locks, 24 rational aliases, 300 outer/null-P orbits; 254 pure JerkColour"
  - label: Brightness control
    value: "38.6% vs. 25.8% (T < 11)"
    dim: "302/782 at P < 10 d vs. 100/388 at P >= 10 d (Fisher p = 1.16e-5)"
  - label: BD desert & cold giants
    value: "18 BD-desert (13-80 M_J) + 4 controls"
    dim: "TOI-5544.01 (72.3 M_J), TOI-6299.01 (19.9 M_J), TOI-7382.01 (7.3 M_J); TOI-852 b control"
  - label: Hierarchical triples
    value: "12 stable vs. 4 cadence aliases"
    dim: "Periastron ratio a_out(1-e_out)/a_in = 4.9-69.2 vs. <= 1.1"
reproduce:
  command: "python3 findings/code/gaia-dr4-active-tois-multiplicity-triage/verify.py"
  files:
    - path: findings/code/gaia-dr4-active-tois-multiplicity-triage/verify.py
      label: Offline verification of 5,126-host demographics, T < 11 Fisher test, and 12 vs 4 triple stability split
    - path: findings/code/gaia-dr4-active-tois-multiplicity-triage/supplement_table1_576_full_toi_dr4_nss.csv
      label: Complete catalog of 576 active TOI hosts with Gaia DR4 nss_two_body_orbit solutions
    - path: findings/code/gaia-dr4-active-tois-multiplicity-triage/supplement_table2_period_bin_demographics.csv
      label: Period-bin multiplicity rates including T < 11 brightness-controlled subsamples
    - path: findings/code/gaia-dr4-active-tois-multiplicity-triage/supplement_table3_radius_bin_demographics.csv
      label: Transit-radius multiplicity demographics across five planet-radius bins
    - path: findings/code/gaia-dr4-active-tois-multiplicity-triage/supplement_table4_16_triples_stability.csv
      label: Periastron-stability separation of 12 hierarchical triples vs. 4 cadence-alias outer fits
    - path: findings/code/gaia-dr4-active-tois-multiplicity-triage/supplement_table5_7_cold_outer_companions.csv
      label: Seven high-significance cold outer substellar/brown-dwarf companions
  repo: null
  data_inputs: "NASA Exoplanet Archive TOI catalog (5,126 unique active PC/APC hosts) cross-matched via magnitude-matched cone searches against ESA Gaia DR4 (gaia_source, nss_two_body_orbit, nss_acceleration_astro, nss_masses)."
credit:
  observed_by: "NASA TESS; ESA Gaia"
  measured_by: "ESA/Gaia/DPAC (DR4); TESS Science Office / ExoFOP; Mitra & Cao (2026)"
  found_by: "Ayan Mitra and Phuong M. Cao (@pmcao)"
data:
  survey: "TESS TOI Catalog, ESA Gaia DR4"
  release: "Gaia DR4 (2026) and Zenodo v1 (2026-12-25)"
  usage_rules: "CC BY 4.0 (https://doi.org/10.5281/zenodo.25640079). Public NASA/TESS and ESA/Gaia data."
known_check:
  date: "2026-12-25"
  sources:
    - NASA Exoplanet Archive
    - NASA ADS
    - arXiv
    - Zenodo
    - SkyDex catalog & PRs
  result: "No prior full-catalog deduplicated Gaia DR4 multiplicity triage of all 5,126 active PC/APC TOI hosts found in arXiv, ADS, Zenodo, or SkyDex."
reported_to: "Zenodo v1 (2026-12-25) https://doi.org/10.5281/zenodo.25640079; Valency Hub 1.0.0 https://hub.valency.io/works/W_qk2b9d5g"
---

## Plain-language summary
Thousands of TESS planet candidates wait years for ground-based spectroscopy, yet nearly a third of their host stars already carry clear signatures of stellar or substellar companions in Gaia DR4. By matching all 5,126 active TOI hosts directly to Gaia DR4 orbits, accelerations, and radial-velocity scatter, this audit separates eclipsing-binary false positives, 18 brown-dwarf-desert companions, and 12 stable hierarchical triples.

## Introduction
Automated TICv8 cross-matches fail on roughly 61% of older TESS Objects of Interest because Gaia DR2 identifiers changed in DR3 and DR4. Resolving active planet-candidate (PC) and ambiguous planet-candidate (APC) TOI hosts directly via magnitude-matched cone searches against Gaia DR4 achieves 99.1-99.4% completeness from null-period single-transit alerts through periods exceeding 1,000 days.

## Methods
We deduplicated all 5,126 unique active PC and APC TOI hosts in the NASA Exoplanet Archive and queried ESA Gaia DR4 `gaia_source`, `nss_two_body_orbit`, `nss_acceleration_astro` (`JerkColour`), and `nss_masses`. We controlled for faint-host RVS sensitivity using bright (`T < 11`) subsamples, benchmarked orbital mass fidelity against four blind known-companion recoveries, and separated genuine outer companions from cadence aliases using periastron stability `a_out(1 - e_out)/a_in >= 2.5`.

## Results
Gaia DR4 flags 30.7% (1,575/5,126) of active TOI hosts: 26.1% (1,204/4,620) of PC hosts and 75.9% (371/489) of APC hosts, split across 576 `nss_two_body_orbit` hosts (252 matching `P_TOI` within 3%, 24 rational aliases, 300 outer/null-period solutions), 300 `JerkColour` hosts (254 pure, all `blended = 0`), and 745 additional high-RUWE/RV-GOF hosts. At `T < 11`, short-period (`P < 10 d`) hosts remain significantly more contaminated than long-period (`P >= 10 d`) hosts (38.6% [302/782] vs. 25.8% [100/388], Fisher p = 1.16e-5). Four blind controls confirm mass fidelity (including TOI-852 b at 52.8 vs. 53.7 M_Jup published), while 18 companions occupy the 13-80 M_Jup brown-dwarf desert (led by TOI-5544.01 at 72.3 M_Jup, TOI-6299.01 at 19.9 M_Jup, and cold Jupiter TOI-7382.01 at 7.3 M_Jup) and 12 dynamically stable triples cleanly separate from 4 cadence aliases.

## Discussion
SB1 fits provide minimum masses unless transits fix `i ~ 90 deg`, luminous companions can dilute astrometric photocenters, and unassociated background stars within TESS pixels require imaging checks. The full 7-page manuscript and all five machine-readable CSV catalogs are archived at [Zenodo (10.5281/zenodo.25640079)](https://doi.org/10.5281/zenodo.25640079).

## Published Paper (Valency Hub)
The companion paper — *Gaia DR4 Multiplicity Triage of 5,126 Active TESS Objects of Interest: Stratified Period Demographics, Substellar Companion Candidates, and Hierarchical Triple Screening* (Mitra & Cao) — is published at [Valency Hub (`1.0.0`)](https://hub.valency.io/works/W_qk2b9d5g) alongside [Zenodo (10.5281/zenodo.25640079)](https://doi.org/10.5281/zenodo.25640079).
