---
id: tess-683-toi-disintegrating-usp-census
name: "Calibrated Multi-Sector TESS Occurrence Upper Bounds on Disintegrating Rocky Planets Across 683 Short-Period Dwarf TOIs"
short_description: "0/683 TESS dwarf TOIs show dust tails (UL95 4.37% / 0.97% / 0.81%); OOT stencil fix lifts twin recall 8.3% to 52.8%"
claim: "An injection-calibrated, multi-sector TESS 2-minute SPOC census (Sectors 1 to 109; 3,141 unique TIC-sector light curves) across 683 blind short-period dwarf TOIs (0 < P < 2.0 d, 2800 <= Teff <= 6500 K, R_star < 1.6 R_sun; 566 non-FP plus 117 retained FP/FA, holding out Kepler-1520 b = TOI-7856.01) finds 0/683 forward Tier-A disintegrating-planet detections in both pre-registered Pass 1 and post-hoc corrected Pass 2 (CALIBRATED_NULL_VERIFIED; 0 novel astronomical objects claimed). Calibrated with 1,044 original and 936 corrected non-null synthetic injections across 72 real TOI hosts (0/72 null false alarms), the conditional 95% effective-sample occurrence upper bounds on BD+05 4868 Ab physical twins per catalogued 2-minute TOI (not per field star) are 4.373% pre-registered Pass 1 (N_eff = 67.00; product likelihood 4.432%), 0.971% post-hoc Pass 2 non-FP (N = 566, N_eff = 307.00; preferred planet-candidate bound), and 0.812% post-hoc Pass 2 all-683 (N_eff = 367.33). We also identify an OOT-stencil calibration effect in which broad catalog duration hints inflate effective asymmetry noise sig_eff with signal depth (137.4 to 398.75 ppm median on T < 10.5 hosts), suppressing BD+05 twin recall to 3/36 (8.3%) veto-free until removing dur_h_hint restores recall to 19/36 (52.8%) on the corrected chain (21/36 = 58.3% unrefined)."
claim_type: archival survey
kind: exoplanet-dust-tail-survey-null
status: confirmed
uat:
  - "Extrasolar rocky planets"
  - "Transit photometry"
  - "Light curves"
  - "Exoplanet catalogs"
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  figure: "findings/assets/tess-683-toi-disintegrating-usp-census/completeness_and_upper_limits.png"
  figure_caption: "Left: blind Tier-A injection recovery across 36 veto-free TOI hosts showing the OOT-stencil calibration jump from 3/36 (8.3%) in pre-registered Pass 1 to 19/36 (52.8%) in corrected Pass 2 (21/36 = 58.3% unrefined). Right: conditional 95% upper bounds per catalogued TOI compared against external proxies and observed Kepler KOI fractions."
  crosshair: false
  scale_label: "683 blind short-period dwarf TOIs (TESS Sectors 1 to 109, 3,141 FITS)"
coords: null
identifiers: []
summary_rows:
  - label: outcome & sample
    value: "CALIBRATED_NULL_VERIFIED (0 / 683)"
    dim: "566 non-FP + 117 retained FP/FA; S1-S109; TOI-7856.01 (Kepler-1520 b) held out; 0 new objects"
  - label: pre-reg Pass 1 UL95
    value: "4.373% (N_eff = 67.00)"
    dim: "Catalog P and durations; 0 fwd / 2 rev / 0 inv Tier-A; 44/44 vetted refuted; p5 11.084%"
  - label: Pass 2 non-FP UL95
    value: "0.971% (N = 566, N_eff = 307.00)"
    dim: "Post-hoc preferred planet-candidate bound; exact prod. 0.972%; bootstrap p5 1.206%"
  - label: Pass 2 all-683 UL95
    value: "0.812% (N = 683, N_eff = 367.33)"
    dim: "Post-hoc full blind census; 0 fwd / 0 rev / 2 inv Tier-A; 0 dust-tail survivors; p5 0.997%"
  - label: OOT stencil finding
    value: "8.3% -> 52.8% twin recall"
    dim: "3/36 -> 19/36 veto-free (38/72 pooled) after removing dur_h_hint; sig_eff 137.4 -> 398.75 ppm"
  - label: permanent archive
    value: "Zenodo 10.5281/zenodo.25832946"
    dim: "Concept DOI 10.5281/zenodo.25832945; GitHub v1.0.0 (5e17e9be); ORCID 0009-0002-3379-4540"
reproduce:
  command: "python3 -B -O findings/code/tess-683-toi-disintegrating-usp-census/verify.py"
  files:
    - path: findings/code/tess-683-toi-disintegrating-usp-census/verify.py
      label: Pure-stdlib zero-assertion verifier (passes python3 -B, -O, and -OO)
    - path: findings/code/tess-683-toi-disintegrating-usp-census/injection_recovery_curve.csv
      label: Injection recovery vs depth across Pass 1, no_dur_hint, and corrected Pass 2 (drives interactive plot)
    - path: findings/code/tess-683-toi-disintegrating-usp-census/completeness_and_upper_limits_51.csv
      label: Full 51-cell completeness and conditional 95% upper-bound matrix across depth, tau, and pipeline chain
    - path: findings/code/tess-683-toi-disintegrating-usp-census/headline_subset_upper_limits.csv
      label: Headline and subset BD+05 4868 Ab twin upper bounds (UL95, product likelihood, p5 bracket, UL90)
    - path: findings/code/tess-683-toi-disintegrating-usp-census/census_and_addendum_summary.csv
      label: Blind census counts, strictly separated secondary addendum checks, and Kepler rate comparison
  repo: "https://github.com/waydelyle/tess-683-toi-disintegrating-usp-census/releases/tag/v1.0.0"
  data_inputs: "Public MAST / AWS TESS 2-minute SPOC light curves (Sectors 1 to 109, 3,141 unique FITS streamed in memory), TESS-SPOC and QLP FFI benchmarks, NASA Exoplanet Archive TOI/KOI tables, ExoFOP-TESS, and IRSA Gaia DR3 / ZTF. Full archived release at https://doi.org/10.5281/zenodo.25832946 (concept DOI https://doi.org/10.5281/zenodo.25832945, GitHub commit 5e17e9beb9e0364fc2e5079b105e7999824f0d43)."
credit:
  observed_by: "NASA TESS mission (SPOC 2-minute, TESS-SPOC FFI, and QLP public light curves)"
  measured_by: "Wayde Lyle (@waydelyle), Independent (Isle of Man), ORCID 0009-0002-3379-4540"
  found_by: "Wayde Lyle (@waydelyle). Prior discoveries, catalogs, and Skydex analyses credited to Hon et al. (2025, BD+05 4868 Ab), Rappaport et al. (2012, Kepler-1520 b; 2014, KOI-2700 b), TFOP SG1 (2020 file 55536), Hedges (2021 file 206553), Cacciapuoti et al. (2022), Montalto (2022), Prsa et al. (2022), Garai et al. (2014), Wang & Espinoza (2023), Umetani et al. (2025), Brian Jordan (2026-12-22), Naelis (2026-12-27), Avi Agola (2026-12-27), and Josh Ludan (2026-12-29)."
data:
  survey: "NASA TESS 2-minute SPOC photometry (Sectors 1 to 109)"
  release: "Public MAST / AWS TESS archive and ExoFOP-TESS / NASA Exoplanet Archive (v1.0.0 release 2026-12-31, Zenodo 10.5281/zenodo.25832946)"
  usage_rules: "All TESS, Kepler, Gaia, and ExoFOP inputs are public archive products; code and summary tables released under open license in v1.0.0."
known_check:
  date: "2026-12-31"
  sources:
    - "NASA Exoplanet Archive (6,488 confirmed planets; 8,183 TOIs) and ExoFOP-TESS (8,198 TOIs)"
    - "dexes-org/skydex (tic-432012467-changing-dips by Naelis 2026-12-27; follow-up by Avi Agola 2026-12-27; kepler-nonperiodic-exocomet-dust-tail-survey by Brian Jordan 2026-12-22; toi-3908-eclipses-tilting-into-view by Josh Ludan 2026-12-29)"
    - "Hon et al. (2025, doi:10.3847/2041-8213/adbf21), Rappaport et al. (2012, 2014), Montalto (2022, arXiv:2210.14559), Cacciapuoti et al. (2022, doi:10.1093/mnras/stac652), TFOP SG1 (2020 file 55536), Hedges (2021 file 206553), Prsa et al. (2022, doi:10.3847/1538-4365/ac324a)"
    - "Garai et al. (2014), Wang & Espinoza (2023), Umetani et al. (2025), Antimatter543/oddball-worlds, Exizal/astra"
  result: "Zero novel astronomical objects claimed. Known disintegrating-planet targets (Kepler-1520 b = TOI-7856.01, BD+05 4868 Ab, KOI-2700 b, K2-22 b, TIC 410355638, TIC 432012467) are excluded from blind novelty claims; TOI-1733.01 independently confirms the published nearby-source FP. This is not the first TESS disintegrating-planet search, but to our knowledge provides the first injection-calibrated TESS conditional occurrence upper bounds on BD+05 4868 Ab analogs per catalogued TOI."
reported_to: "Archived on GitHub v1.0.0 and Zenodo (10.5281/zenodo.25832946)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/tess-683-toi-disintegrating-usp-census/injection_recovery_curve.csv", "x": "injected_depth_ppm", "y": ["vetofree_recovery_pct"], "by": "chain_label"}
    mode: "scatter"
    x_label: "Injected mean depth (ppm)"
    y_label: "Blind Tier-A recovery on 36 veto-free hosts (%)"
    series:
      - label: "Pass 1 pre-registered (census_hint)"
        style: points
        points:
          [[1500, 0], [3000, 0], [6000, 0], [12000, 2.78], [14000, 8.33]]
      - label: "Pass 2 no_dur_hint (unrefined)"
        style: points
        points:
          [[1500, 0], [3000, 8.33], [6000, 25], [12000, 44.44], [14000, 58.33]]
      - label: "Pass 2 corrected chain"
        style: points
        points:
          [[1500, 0], [3000, 8.33], [6000, 25], [12000, 41.67], [14000, 52.78]]
---

## Plain-language summary
Evaporating rocky planets on ultra-short orbits trail comet-like dust clouds that produce asymmetric transits with sharp ingresses, long post-egress tails, and strongly variable depths (`BD+05 4868 A b`, `Kepler-1520 b`). Across 683 short-period dwarf-star TESS TOIs through Sector 109, we find zero new disintegrating planets, set injection-calibrated conditional occurrence upper bounds per catalogued TOI, and identify an OOT-stencil calibration pitfall that suppressed initial tail recall sixfold.

## Introduction
Only a few disintegrating rocky planets are known, including `Kepler-1520 b` (Rappaport et al. 2012) and the bright TESS benchmark `BD+05 4868 A b` (Hon et al. 2025, `doi:10.3847/2041-8213/adbf21`). Prior TESS searches (including Naelis's 2026-12-27 Skydex report `tic-432012467-changing-dips` across ~243,500 stars and `Antimatter543/oddball-worlds`) and Kepler candidate checks (Garai et al. 2014) did not publish injection-calibrated TESS upper bounds for periodic disintegrating planets. We report a calibrated null census (`CALIBRATED_NULL_VERIFIED`) claiming zero new astronomical objects.

## Methods
We selected 683 blind short-period dwarf TOIs (`0 < P < 2.0 d`, `2800 <= Teff <= 6500 K`, `R_star < 1.6 R_sun`; 566 non-FP plus 117 retained FP/FA) with public TESS 2-minute SPOC light curves through Sector 109 (3,141 unique FITS streamed in memory; `TOI-7856.01` = `Kepler-1520 b` held out). Each target was scored on signed trailing-tail asymmetry (`Z_asym_emp`, normalized by effective asymmetry noise `sig_eff = max(sig_emp, sig_white)` from 120 phase-shifted OOT stencils), asymmetric vs symmetric BIC (`delta_bic_asym >= 10`), depth overdispersion (`v_depth >= 1.6`, `excess_frac >= 0.12`), and six automated vetoes (S/N, SAP/PDCSAP, centroid, odd-even/secondary, background stencil, RMS), paired with time-reversed and flux-inverted controls. Completeness was calibrated via 1,044 original and 936 corrected non-null pre-detrending injections across 72 real TOI hosts (24 strata x 3 hosts; `0/72` null false alarms). All 18 verifier controls pass, including blind Tier-A recovery of `BD+05 4868 A b` (`Z_asym_emp = +10.28`, `delta_bic_asym = +513.21`, `v_depth = 94.83`, `z_cent = 0.36`).

## Results
Both complete passes yield **`0 / 683`** forward Tier-A detections (Pass 1 pre-registered: 0 fwd / 2 rev / 0 inv, 44/44 vetted targets refuted; Pass 2 post-hoc corrected with `dur_h_hint=None`, local linear period refinement, and epoch re-anchoring: 0 fwd / 0 rev / 2 inv, 0/683 passing the shape gate even before vetoes, 0 dust-tail survivors among 22 vetted targets, with `TOI-5367.01` remaining inconclusive on S71 variability at joint `Z = 0.00` and `TOI-3908.01` matching Josh Ludan's 2026-12-29 Skydex report as a symmetric chromatic blend).

| Pipeline Chain & TOI Subset (BD+05 4868 Ab Twin) | Disclosure Status | Blind TOIs (`N`) | `N_eff` | Conditional UL95 (eff. sample) | Exact Product UL95 | Bootstrap `p5` Bracket |
|---|---|---:|---:|---:|---:|---:|
| Pass 1 (`census_hint`, `all_683`) | Pre-registered | 683 | `67.00` | **`4.373%`** | `4.432%` | `11.084%` |
| Pass 2 corrected (`non_FP`, preferred) | Post-hoc | 566 | `307.00` | **`0.971%`** | `0.972%` | `1.206%` |
| Pass 2 corrected (`all_683`) | Post-hoc | 683 | `367.33` | **`0.812%`** | `0.813%` | `0.997%` |
| Pass 2 corrected (`FP_FA`) | Post-hoc | 117 | `60.33` | `4.844%` | `4.867%` | `5.816%` |
| Pass 2 corrected (`bright_T<=12.5_snr>=20`) | Post-hoc | 183 | `140.33` | `2.112%` | `2.115%` | `2.359%` |

**OOT Stencil Calibration Finding:** Under Pass 1's broad catalog-duration hint, effective asymmetry noise `sig_eff` (stored in `sig_emp_ppm` after applying the formal white-noise floor) inflates with injected depth (median `137.4 ppm` at `1,500 ppm` to `398.75 ppm` at `12,000 ppm` across `T < 10.5` hosts), suppressing BD+05 twin recovery to `3/36` (`8.3%`) veto-free / `7/72` (`9.7%`) pooled. Removing `dur_h_hint` restores recovery to `21/36` (`58.3%`) veto-free unrefined and `19/36` (`52.8%`) veto-free / `38/72` (`52.8%`) pooled on the corrected chain (`8.3% -> 52.8%`).

**Strictly Separated Secondary Addendum:** (1) `TOI-1733.01` (`TIC 53427308`, `P = 5.803 d`) independently confirms the published nearby-source false positive established by TFOP SG1 (2020-02-23, J. Kielkopf, ExoFOP file `55536`), Hedges (2021-04-08, ExoFOP file `206553`, `p = 1.50e-3`), and Cacciapuoti et al. (2022, `doi:10.1093/mnras/stac652`, `Disp = FP`, `Com = NS`), adding `Z_asym_emp = +0.29`, `delta_bic_asym = -1.13`, and persistent centroid offsets (`z_cent = 5.2` to `6.0`). (2) External non-TOI candidate `TIC 432012467` (Montalto 2022, `arXiv:2210.14559`; 2026-12-27 Skydex posts by Naelis and Avi Agola) reproduces depth scatter (`v_depth = 4.35` 4-sector; `7.40` in S34) with no trailing dust tail (`Z_asym_emp = -0.56`) and clean SPOC-only S7+S34 centroids (`z_cent = 1.57`, `v_depth = 5.88`).

![Completeness recovery jump and conditional 95% upper limits per catalogued TOI](findings/assets/tess-683-toi-disintegrating-usp-census/completeness_and_upper_limits.png)

## Discussion
All limits are **conditional rates per catalogued 2-minute TOI**, not per field dwarf star: upstream SPOC/QLP detection and TOI promotion are unmodeled (five of six known or candidate disintegrating planets are not TOIs, and held-out `TOI-7856.01` is unrecovered near `Tmag = 15`). Only Pass 1 (`4.373%`) was pre-registered; Pass 2 (`0.971%` non-FP, `0.812%` all-683) is post-hoc and calibrated on the same 72 hosts. Zero detections does not exclude the Kepler rate: our count of `277` non-FP Kepler dwarf KOIs (`P < 2 d`) gives `1/277` (`0.36%`, `> 1,500 ppm`) and `2/277` (`0.72%`, all), yielding zero-detection probabilities `32.9%` / `10.8%` at non-FP `N_eff = 307.00` (`26.5%` / `7.0%` at all-683 `N_eff = 367.33`). Full data receipts, frozen verifier, and figures are permanently archived in [GitHub v1.0.0](https://github.com/waydelyle/tess-683-toi-disintegrating-usp-census/releases/tag/v1.0.0) (commit `5e17e9beb9e0364fc2e5079b105e7999824f0d43`), [Zenodo Version DOI 10.5281/zenodo.25832946](https://doi.org/10.5281/zenodo.25832946), and [Zenodo Concept DOI 10.5281/zenodo.25832945](https://doi.org/10.5281/zenodo.25832945).
