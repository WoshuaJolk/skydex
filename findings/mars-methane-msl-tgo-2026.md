---
id: mars-methane-msl-tgo-2026
name: "Mars Atmospheric Methane: Pre-Registered Bayesian & Systematic Audit of MSL SAM-TLS L2 and ExoMars TGO"
short_description: "Audit of 22 MSL SAM-TLS L2 runs + TGO limits: no single model fits; 100% daytime Delta-FOP collinearity found"
claim: "A pre-registered Bayesian model comparison and instrumental systematic audit of all 22 Level-2 enriched MSL Curiosity SAM-TLS methane runs (Sol 573-4101, Webster Zenodo 21431241) and ExoMars TGO upper limits finds that no single physical model explains all observations. Across all 22 sols, episodic plumes beat seasonal+diurnal microseepage by ln B = +5921.9, while continuous Gale microseepage (0.401 ppbv) overpredicts TGO's 0.020 ppbv limit by 3.9-22.8x under standard photolysis (tau = 160 MY). Two concrete instrumental red flags emerge: 100% of daytime enriched runs carry strongly negative foreoptics pressure mismatch (Delta-FOP in [-0.145, -0.106] mbar vs nighttime mean +0.017 mbar), and the highest-weighted spectral line 2g shows no significant diurnal drop (0.45 sigma), with the daytime drop driven by line e swinging negative (-0.381 +/- 0.241 ppbv)."
claim_type: audit
kind: planetary-spectroscopy-audit
uat:
  - "Mars"
  - "Planetary atmospheres"
  - "Astrobiology"
  - "Biosignatures"
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-13"
identifiers:
  - "doi:10.5281/zenodo.25158957"
  - "doi:10.5281/zenodo.25158956"
summary_rows:
  - label: sample & controls
    value: "22 MSL L2 enriched sols · 4,500 synthetic trials (8/8 pass)"
    dim: "Sol 573-4101 (~5.5 Mars Years) + ExoMars TGO ACS/NOMAD upper limits"
  - label: MSL vs TGO photolytic tension
    value: "3.9-22.8x above TGO 0.020 ppbv limit"
    dim: "Requires fast sink (tau <= 7-41 MY Gale-only / <= 3.5 sols global) or f_emit <= 3.28e-5"
  - label: daytime Delta-FOP collinearity
    value: "3/3 daytime runs in [-0.145, -0.106] mbar"
    dim: "All 19 nighttime runs in [-0.036, +0.152] mbar (mean +0.017 mbar)"
  - label: spectral line 2g vs e
    value: "Line 2g: 0.45 sigma diurnal change; line e: -0.381 +/- 0.241 ppbv day"
    dim: "50%-weighted line 2g shows no significant diurnal drop (+0.488 night vs +0.406 day)"
reproduce:
  command: "pytest -v && python -m src.unblind_analysis"
  files: []
  repo: "https://github.com/rpinho/mars-methane-msl-tgo-2026"
  data_inputs: "Webster MSL SAM-TLS L2 workbook (Zenodo 10.5281/zenodo.21431241) and published TGO tables (Korablev+19, Montmessin+21, Knutsen+21)"
credit:
  observed_by: "NASA MSL Curiosity SAM-TLS Team; ESA/Roscosmos ExoMars TGO ACS/NOMAD Teams"
  measured_by: "Ricardo Pinho (@rpinho), with AI agents and 2-round blind CLEAN_ROOM refereeing (R2 VERDICT: ACCEPT)"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "MSL Curiosity SAM-TLS, ExoMars TGO"
  release: "L2 Enrichment Workbook (Nov 2026) & published TGO limits"
  usage_rules: "CC-BY-4.0 (results/docs), MIT (code)"
known_check:
  date: "2026-12-13"
  sources:
    - "Webster et al. (2015, 2018, 2021); Korablev et al. (2019); Montmessin et al. (2021); Knutsen et al. (2021)"
    - "Skydex findings index"
  result: "First pre-registered Bayesian comparison and line-by-line / Delta-FOP systematic audit of the 22-sol Nov 2026 SAM-TLS L2 dataset."
reported_to: "Zenodo, DOI 10.5281/zenodo.25158957"
---

## Evidence
- Models, priors, likelihoods, and 8 control gates were frozen in `FREEZE.md` and validated on 4,500 synthetic trials (2,500 injections + 2,000 nulls; 8/8 gates passed) before touching real abundances.
- Two rounds of blind CLEAN_ROOM AI refereeing returned R2 `VERDICT: ACCEPT`; all 15 unit/assumption tests pass and `results/unblinded_results.json` reproduces bit-for-bit from a fresh clone.

## Measured
- **Episodic vs continuous:** Including Sol 2442.16 (+20.592 +/- 0.181 ppbv), episodic plumes beat seasonal+diurnal microseepage by ln B = +5921.9; Sol 2446.08 returns to +0.029 +/- 0.094 ppbv, ruling out slow Herriott-cell carryover (z = -3.74). Excluding Sol 2442.16 (18 night + 3 day), pure nighttime seasonality is weak-to-moderate (ln B = +1.754).
- **MSL vs TGO:** Under standard 160 MY photolysis, 0.401 ppbv Gale microseepage implies 0.0785-0.455 ppbv globally (3.9-22.8x TGO's 0.020 ppbv limit), whereas post-spike TGO orbit 7067 (0.013 ppbv at 2,000 km) allows a localized plume <= 39.3 tonnes.
- **Instrumental diagnostics:** All 3 daytime enriched runs have Delta-FOP in [-0.145, -0.106] mbar (completely disjoint from all 19 nighttime runs). In `Wefg = (e + f + 2g)/4`, line `2g` shows Night +0.488 +/- 0.078 vs Day +0.406 +/- 0.165 ppbv (0.45 sigma), while line `e` swings to -0.381 +/- 0.241 ppbv in daytime.

## Limitations
- With only 3 daytime enriched runs, no statistical model can separate daytime PBL dilution from a nonlinear foreoptics pressure transient without new daytime runs held at |Delta-FOP| < 0.02 mbar. Not externally peer-reviewed.

## Reproduce
Clone `https://github.com/rpinho/mars-methane-msl-tgo-2026`, install `requirements.txt`, and run `pytest -v && python -m src.unblind_analysis`. Zenodo DOI: `10.5281/zenodo.25158957` (concept `10.5281/zenodo.25158956`).
