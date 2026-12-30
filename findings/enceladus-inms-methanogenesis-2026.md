---
id: enceladus-inms-methanogenesis-2026
name: "Cassini INMS Enceladus Plume Refit: H2, CH4, CO2 & Methanogenesis Degeneracies"
short_description: "Refit of Cassini INMS Enceladus plume counts: methanogenesis energy inconclusive, H2 uncertain by ~10x"
claim: "A pre-registered refit of raw public Cassini INMS counts (PDS CO-S-INMS-3-L1A-U-V2.0, flybys E14, E17, E18 closed-source and E21 open-source) propagating fragmentation-pattern, sensitivity, transmission, and counter-gain uncertainties finds that the pre-registered methanogenesis energy verdict is inconclusive over 273-363 K (Delta-G = -74 kJ/mol, 95% interval -129 to +7 kJ/mol, P(Delta-G < -20) = 0.88). Open-source H2/H2O = 1.6% (0.45-5.8%) is uncertain by ~10x and rests on the unmeasured open-source H2O->H2+ fragmentation fraction (dropping to 0.06%, 0-2.1%, under the closed-source lab value). Affholder et al. (2021) abiotic simulations reach CH4/H2 ~300-440 at the 99th percentile with no abiotic ceiling exceeded by the data; minor-species detection rules fire 23-87% spuriously under library omission, and NH3 is not identifiable (< 1.0% at 95% with INMS patterns)."
claim_type: null-result
kind: planetary-mass-spectrometry-audit
uat:
  - "Enceladus"
  - "Astrobiology"
  - "Biosignatures"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-14"
identifiers:
  - "doi:10.5281/zenodo.25191905"
  - "CO-S-INMS-3-L1A-U-V2.0"
summary_rows:
  - label: methanogenesis Delta-G (273-363 K)
    value: "-74 kJ/mol (95%: -129 to +7)"
    dim: "P(Delta-G < -20 kJ/mol) = 0.88; pre-registered energy verdict inconclusive"
  - label: H2/H2O & CH4/H2 (E21 open-source)
    value: "H2/H2O = 1.6% (0.45-5.8%) · CH4/H2 = 0.084 (0.020-0.35)"
    dim: "Uncertain by ~10x; drops to 0.06% (0-2.1%) under closed-source H2O->H2+ lab value"
  - label: CH4/H2O & CO2/H2O
    value: "0.13% (0.06-0.23%) · 0.31% (0.16-0.57%)"
    dim: "Fixing fragmentation patterns would artificially narrow CH4/H2 by 9.6x"
  - label: minor species & NH3
    value: "0 claimed · NH3 < 1.0% (95%, INMS patterns)"
    dim: "Detection rule fires 23-87% spuriously under unmodeled species and on 3/4 background windows"
reproduce:
  command: "./run_all.sh"
  files: []
  repo: "https://github.com/rpinho/enceladus-inms-methanogenesis-2026"
  data_inputs: "NASA PDS Cassini INMS dataset CO-S-INMS-3-L1A-U-V2.0 (~0.9 GB), Affholder et al. (2021) public MIT code"
credit:
  observed_by: "Cassini INMS Team / NASA PDS Planetary Plasma Interactions Node"
  measured_by: "Ricardo Pinho (@rpinho), with Claude AI agents and 2-round blind clean-room AI refereeing"
  found_by: "Builds on Waite et al. (2017), Affholder et al. (2021), Peter et al. (2024); uncertainty-propagated refit by Ricardo Pinho (@rpinho)"
data:
  survey: "Cassini INMS"
  release: "CO-S-INMS-3-L1A-U-V2.0"
  usage_rules: "CC-BY-4.0"
known_check:
  date: "2026-12-14"
  sources:
    - "Waite et al. (2017); Affholder et al. (2021); Peter et al. (2024); Postberg et al. (2018, 2023)"
    - "Skydex alma-venus-titan-enceladus-bvoc (ALMA BVOC search; distinct from Cassini INMS)"
  result: "First pre-registered refit of raw Cassini INMS L1A counts propagating fragmentation, sensitivity, transmission, and counter-gain degeneracies."
reported_to: "Zenodo, DOI 10.5281/zenodo.25191905"
---

## Evidence
- `FREEZE.md` locked estimands, controls, and thresholds before opening raw PDS counts; amendments A1-A9 are documented with timing in `FREEZE_AMENDMENTS.md`.
- Two rounds of independent blind clean-room AI refereeing concluded with MINOR REVISION and zero fatal issues; a fresh clone starting from raw PDS files reproduces the posterior files byte-for-byte.

## Measured
- **Methanogenesis thermodynamics:** Over 273-363 K, Delta-G = -74 kJ/mol (95% CI -129 to +7 kJ/mol, P < -20 kJ/mol = 0.88). At 273 K with Waite-like activity mapping, Delta-G = -104 (-142 to -51) kJ/mol; with Henry-law partitioning, the upper bound rises to -19.5 kJ/mol.
- **Major volatiles:** H2/H2O = 1.6% (0.45-5.8%) from E21 open-source assuming physical H2O->H2+ = 0.054% (Song 2021), or 0.06% (0-2.1%) under the archive closed-source lab value (0.94%). CH4/H2O = 0.13% (0.06-0.23%), CO2/H2O = 0.31% (0.16-0.57%), CH4/H2 = 0.084 (0.020-0.35).
- **Abiotic ceiling & minor species:** Re-running Affholder et al. (2021) shows abiotic CH4/H2 reaches ~300-440 at the 99th percentile. Contamination controls fire spuriously 23-87% of the time on HCN, C2H2, C3H6, C3H8, CH3OH, H2CO, and Ar, and on background windows in 3 of 4 flybys.

## Limitations
- The instrument team's open-source ray tracing is not public and was not reproduced.
- This analysis is neither evidence for nor against life at Enceladus; it quantifies what the public INMS counts alone constrain. Not externally peer-reviewed.

## Reproduce
Clone `https://github.com/rpinho/enceladus-inms-methanogenesis-2026` and run `./run_all.sh` (fetches verified PDS L1A files via `fetch_data.sh`). Zenodo DOI: `10.5281/zenodo.25191905`.
