---
id: dyson-100pc-gaia-allwise-2026
name: "Blind 100 pc FGK Partial Dyson-Sphere Search (Gaia DR3 + AllWISE + 2MASS)"
short_description: "0/19,804 clean 100-pc FGK stars survive partial Dyson-sphere vetoes; 95% UL < 1.51-1.54e-4 (gamma >= 0.01)"
claim: "A pre-registered, strictly blind clean-room search for waste-heat mid-infrared excesses from partial Dyson spheres around FGK main-sequence stars within 100 pc combining 10-band Gaia DR3, AllWISE, and 2MASS photometry finds 0 unvetoed survivors out of 19,804 searchable clean FGK stars. The sole joint-model survivor before SIMBAD vetting (Gaia DR3 4045698423617983488, d = 71.48 pc) is the known pre-main-sequence spectroscopic binary HD 319139 (V4046 Sgr) with a circumbinary disk. Calibrated via 8,000 real-star injections, the completeness-corrected 95% Poisson occurrence upper limit is f_Dyson < 1.51-1.54e-4 for covering fraction gamma >= 0.01 and T_shell in [150, 600] K (and < 2.95-4.69e-4 at gamma = 0.005)."
claim_type: null-result
kind: technosignature-search
uat:
  - "Technosignatures"
  - "Infrared excess"
  - "Debris disks"
  - "Search for extraterrestrial intelligence"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-13"
identifiers:
  - "doi:10.5281/zenodo.25159814"
  - "doi:10.5281/zenodo.25159813"
summary_rows:
  - label: clean denominator
    value: "19,804 FGK stars (<= 100 pc)"
    dim: "From 44,080 FGK main-sequence stars after astrometric, photometric, and IRSA PSF/blend vetoes"
  - label: unvetoed survivors
    value: "0 / 19,804"
    dim: "Sole pre-SIMBAD survivor is HD 319139 (V4046 Sgr), known pre-main-sequence binary with disk"
  - label: 95% Poisson UL (gamma >= 0.01)
    value: "< 1.51-1.54e-4 (T_shell 150-600 K)"
    dim: "Joint completeness 98.5%-100.0% across 8,000 real-star injections (N_eff = 19,507-19,804)"
  - label: 95% Poisson UL (gamma = 0.005)
    value: "< 2.95-4.69e-4 (T_shell 150-600 K)"
    dim: "Threshold-boundary completeness 32.3%-51.3% (N_eff = 6,387-10,150)"
reproduce:
  command: "pytest -v && python -m src.swarm_sim && python -m src.fetch_data && python -m src.run_unblind"
  files: []
  repo: "https://github.com/rpinho/dyson-100pc-gaia-allwise-2026"
  data_inputs: "ESA Gaia DR3 TAP, NASA IRSA AllWISE and 2MASS catalogs, SIMBAD TAP"
credit:
  observed_by: "ESA Gaia, NASA WISE/AllWISE, 2MASS"
  measured_by: "Ricardo Pinho (@rpinho), with AI agents and 2-round blind CLEAN_ROOM refereeing (R2 VERDICT: ACCEPT)"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "Gaia DR3, AllWISE, 2MASS"
  release: "Public archival releases"
  usage_rules: "CC-BY-4.0 (results/docs), MIT (code)"
known_check:
  date: "2026-12-13"
  sources:
    - "Suazo et al. (2024, Project Hephaistos); Contardo & Hogg (2024)"
    - "Skydex allwise-fully-enclosed-dyson-sphere-null and spherex-hephaistos"
  result: "Pre-registered 100-pc FGK partial Dyson-sphere upper limit with 8,000 real-star injections and explicit warm debris-disk degeneracy audit."
reported_to: "Zenodo, DOI 10.5281/zenodo.25159814"
---

## Evidence
- Protocol frozen in `FREEZE.md` prior to data download, combining empirical color-locus excess (Model A), 10-band physical SED fitting requiring Delta-BIC >= 30 and gamma >= 0.005 (Model B), and astrometric/photometric/IRSA/SIMBAD contamination vetoes (Models C1-C3).
- Pre-unblinding controls (2,500 synthetic injections and 3,000 adversarial nulls) achieved 100.0% recovery for gamma >= 0.03, T_shell in [200, 500] K, and 0.0% false positives on clean single FGK stars, unresolved FGK+M binaries, and W3/W4 upper-limit artifacts (0.2% on scrambled photometry).
- Two rounds of independent blind CLEAN_ROOM AI refereeing returned R2 `VERDICT: ACCEPT`; all 9 unit/regression tests pass and numbers reproduce bit-for-bit from a fresh clone.

## Measured
- Starting from 53,850 Gaia DR3 + AllWISE FGK matches within 100 pc, 44,080 pass main-sequence cuts and 19,804 pass all clean-denominator vetoes (C1, C2, and IRSA C3).
- 150 stars pass Model A, 19 pass Model B, 18 pass Joint A & B, and 1 star passes Joint A & B & C1-C3 before SIMBAD: `Gaia DR3 4045698423617983488` (d = 71.48 pc, gamma = 0.0481, T_shell = 168.9 K, Delta-BIC = 6816.1), cleanly vetoed as `HD 319139` (V4046 Sgr).
- Injecting synthetic partial Dyson shells onto 400 real clean stars per grid cell (8,000 total) yields joint completeness 98.50%-100.00% for gamma >= 0.01 (95% Poisson UL < 1.51-1.54e-4) and 32.25%-51.25% at gamma = 0.005 (95% UL < 2.95-4.69e-4).

## Limitations
- Broadband 0.5-22 micron photometry cannot distinguish partial Dyson spheres from bright optically thin warm debris disks (200/200 simulated warm debris disks pass Joint A & B & C); the upper limits constrain their combined occurrence.
- Not externally peer-reviewed.

## Reproduce
Clone `https://github.com/rpinho/dyson-100pc-gaia-allwise-2026` and run `pytest -v`, `python -m src.swarm_sim`, `python -m src.fetch_data`, and `python -m src.run_unblind`. Zenodo DOI: `10.5281/zenodo.25159814` (concept `10.5281/zenodo.25159813`).
