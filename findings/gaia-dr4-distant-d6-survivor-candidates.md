---
id: gaia-dr4-distant-d6-survivor-candidates
name: "Two distant D⁶ Type Ia supernova survivor candidates in Gaia DR4"
batch_count: 2
short_description: "Two isolated G ~ 20.3 high-proper-motion white-dwarf-gap stars from a whole-sky 2.00B-star Gaia DR4 search"
subtitle: "25 ≤ μ < 80 mas/yr · 5.0–5.8σ above 0.6 M☉ WD track · 0.93–1.07″ DSS2-to-modern motion · pending 8–10 m spectroscopy"
claim: "A whole-sky search of all 2,000,033,276 Gaia DR4 sources in the proper-motion shell 25 <= mu < 80 mas/yr recovers 7 published D^6 survivors, vetoes 5 white-dwarf/blend contaminants, and identifies 2 newly recognized, visually verified distant D^6 Type Ia supernova survivor candidates (D6-Cand1 and D6-Cand2; G = 20.32 and 20.28, PM = 42.8 and 37.4 mas/yr, 0.93–1.07 arcsec multi-decade sky motion). Companion whole-sky searches find 0 new survivors at mu >= 80 mas/yr (9/9 known blind recoveries) and 0 new unbound hot O/B/A 6D RVS stars."
claim_type: "new candidates and whole-sky null"
status: candidate
kind: hypervelocity-wd-d6-candidates
uat:
  - Hypervelocity stars
  - White dwarf stars
  - Type Ia supernovae
  - Proper motions
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-distant-d6-survivor-candidates/figure.webp
  figure_caption: "Left: Reduced proper motion diagram showing D6-Cand1 and D6-Cand2 alongside blindly recovered published D⁶ controls. Right: Calibration gates and 14-source blind breakdown."
  crosshair: false
coords: null
identifiers:
  - "Gaia DR4 137358723484235648"
  - "Gaia DR4 1697453985428832128"
summary_rows:
  - label: candidates
    value: "2 new distant D⁶ candidates (G ≈ 20.3)"
    dim: "D6-Cand1 (42.8 mas/yr, 5.04σ) and D6-Cand2 (37.4 mas/yr, 5.83σ above 0.6 M☉ WD)"
  - label: visual motion
    value: "1.07″ and 0.93″ over ~25 yr"
    dim: "Isolated point sources (0 neighbors within 5″); DSS2-Blue → PS1 / Legacy DR10"
  - label: blind controls
    value: "7 published D⁶ (μ<80) + 9/9 (μ≥80)"
    dim: "100% (3/3) pre-registered controls + 94% (188/200) distance-scaled clones"
  - label: hot 6d hvs arm
    value: "0 new across 1.85M hot RVS stars"
    dim: "Previously published Dec-2026 733.5 km/s B/A star separated & credited"
reproduce:
  command: "python3 findings/code/gaia-dr4-distant-d6-survivor-candidates/verify_finding.py"
  files:
    - path: findings/code/gaia-dr4-distant-d6-survivor-candidates/verify_finding.py
      label: "Verifies CSV integrity, candidate properties, and whole-sky funnel counts (standard library only)"
    - path: findings/code/gaia-dr4-distant-d6-survivor-candidates/gaia_dr4_distant_d6_candidates.csv
      label: "Positions, Gaia DR4 astrometry/photometry, SED temperatures, and motion measurements for D6-Cand1 and D6-Cand2"
    - path: findings/code/gaia-dr4-distant-d6-survivor-candidates/gaia_dr4_d6_hvs_search_funnel.csv
      label: "Whole-sky Gaia DR4 selection funnels across 2.00B astrometric and 84.3M 6D RVS sources"
  repo: null
  data_inputs: "Research note and tables: https://doi.org/10.5281/zenodo.25773430. Public ESA Gaia DR4 GaiaSource, GaiaSourceWithRv, SpuriousSignal, and EpochPhotometry plus DSS2, PS1, LS10, and GALEX."
credit:
  observed_by: "ESA Gaia Mission (DR4), DSS2, Pan-STARRS1, Legacy Surveys, and GALEX"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Gaia DR4"
  release: "ESA Gaia Data Release 4"
  usage_rules: "Public ESA Gaia DR4 and archival optical/UV survey data."
known_check:
  date: "2026-12-26"
  sources:
    - "Live Zenodo, DataCite, arXiv, and Skydex (2,292 findings + companion CSVs)"
    - "OpenAlex (verified on D6-Cand1/D6-Cand2 prior to IP rate-limit reset)"
    - "VizieR CfA (El-Badry+23, Gentile Fusillo+21, SDSS DR16, LAMOST, APOGEE, GALAH, VSX)"
  result: "Zero prior matches for D6-Cand1 or D6-Cand2 across all online services. A separate 733.5 km/s reddened B/A star flagged during exploratory RVS inspection was excluded here because live checks found prior Dec-2026 Zenodo records (10.5281/zenodo.24853266, 25243620, 25418831) and Skydex entry gaia-dr4-desi-j1700-hvs-and-allsky-census. CDS SIMBAD was offline (HTTP 404)."
reported_to: "Zenodo (doi:10.5281/zenodo.25773430). Not peer reviewed."
---

## Plain-language summary

When a white dwarf explodes in a double-detonation Type Ia supernova, its surviving companion star can be flung across the Milky Way at over a thousand kilometers per second. Searching all two billion stars in Gaia Data Release 4 for fainter, more distant survivors yields two new isolated blue candidates whose real motion across the sky is confirmed in 25-year-old survey photographs.

## Introduction

Previously known dynamically driven double-degenerate double-detonation (D⁶) supernova survivors sit mostly at high proper motions (mu >= 80 mas/yr) or bright magnitudes. Extending a clean whole-sky search into the 25 <= mu < 80 mas/yr proper-motion shell probes more distant survivors out to several kiloparsecs.

## Methods

Across all 2,813 Gaia DR4 `GaiaSource` shards (2,000,033,276 sources), we selected blue-to-warm (`BP - RP < 1.30`), uncrowded (`0` neighbors within `5"`), single-star (`RUWE < 1.25`, `SpuriousSignal f2 < 3.0`) sources in the subluminous white-dwarf gap. Pre-unblinding gates recovered 3/3 published controls (`J0546+0836`, `J0927-6335`, `J1637+3631`), 188/200 (94.0%) distance-scaled clones, rejected 22/22 published Gaia DR2/DR3 traps and 998/1,000 synthetic impostors, and triggered 0 false positives across 10.6M live null rows. Every survivor underwent broadband UV–optical–IR SED fitting, Gaia DR4 `EpochPhotometry` checks, and multi-decade DSS2 vs. PS1/Legacy Surveys DR10 visual inspection.

## Results

Fourteen uncrowded sources survived in 25 <= mu < 80 mas/yr: 7 are blind recoveries of published El-Badry et al. (2023/2026) D⁶ stars, 5 are broadband-SED/catalog vetoes (3 hot 26k–34k K normal white dwarfs, 1 WISE IR-excess blend, 1 cataloged ELM WD), and 2 are newly identified distant D⁶ candidates:

| Candidate | Gaia DR4 Source ID | G (mag) | BP−RP | PM (mas/yr) | Parallax (mas) | H_G | Above WD | T_BB (K) | Motion (") |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D6-Cand1 | 137358723484235648 | 20.32 | +0.24 | 42.8 | +0.236 ± 0.432 | 18.47 | 5.04σ | 10,222 | 1.07 |
| D6-Cand2 | 1697453985428832128 | 20.28 | -0.02 | 37.4 | -0.143 ± 0.301 | 18.15 | 5.83σ | 16,113 | 0.93 |

Companion whole-sky sweeps returned 9/9 pure blind recoveries of known D⁶/LP 40-365 survivors at mu >= 80 mas/yr (0 new) and 0 new frozen unbound stars across 1,845,111 hot (`Teff > 7,500 K`) 6D RVS stars.

## Discussion

Neither D6-Cand1 nor D6-Cand2 has a >= 3 sigma parallax detection, so both remain unconfirmed candidates until 8–10 m optical spectroscopy measures radial velocities and atmospheric composition (GALEX NUV rules out a 30k–40k K white dwarf for D6-Cand1; D6-Cand2 lacks GALEX coverage). A 733.5 km/s reddened Galactic-plane B/A star flagged in exploratory RVS work is intentionally omitted from this discovery catalog to credit prior December-2026 Zenodo and Skydex reports (full details at https://doi.org/10.5281/zenodo.25773430).
