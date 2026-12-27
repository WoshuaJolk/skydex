---
id: gaia-dr4-spherex-channel0-cl2-falsification-audit
name: "Gaia DR4 Channel 0 CL2 + 262-Target Audit"
batch_count: 262
short_description: "7-gate Gaia DR4 + SPHEREx DR1 audit: 26/29 CL2 BHs refuted, Gaia-BHOI-059 & J2145+2837 confirmed"
claim: "Independent 7-gate falsification of all 29 Gaia DR4 confidence_level=2 black-hole candidates and 233 Channel A/B promotions refutes 26/29 CL2 targets (16 via SPHEREx+IR luminous excess, 3 eclipsing triples, 1 optical flux-ratio=0.31) while blindly confirming Gaia-BHOI-059 (2232326539342829056, 8.56 Msun) and J2145+2837 (1801110822095134848)."
claim_type: confirmation-and-refutation
kind: compact-object-binary
uat:
  - "Stellar mass black holes"
  - "Astrometric binary stars"
  - "Neutron stars"
moving: false
discoverer: "Naman Dhakad (@namandhakad712)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  cutout: null
coords:
  ra_deg: 355.751805
  dec_deg: 75.250385
  epoch_mjd: 57388.0
identifiers:
  - "Gaia DR4 2232326539342829056"
  - "Gaia DR4 1801110822095134848"
summary_rows:
  - label: "Channel 0 CL2 Refuted"
    value: "26 / 29"
    dim: "16 IR excess, 3 eclipses, 1 fluxratio=0.31"
  - label: "Sole CL2 Dark Survivor"
    value: "Gaia DR4 2232326539342829056"
    dim: "8.56 Msun, P=141.5 d, dBIC_IR=+302.4 (Gaia-BHOI-059)"
  - label: "Channel A (Acc + RUWE)"
    value: "0 / 240 survived"
    dim: "16 promoted -> 16 refuted (partial-orbit / LOTO)"
  - label: "Total Audited (7 Gates)"
    value: "262 / 568"
    dim: "5 dark survivors, 169 SED-unconstrained, 87 refuted"
viewer_data:
  plot:
    mode: scatter
    x_label: "MCMC Companion Mass M2 [Msun]"
    y_label: "SPHEREx+IR Delta BIC_IR (clipped [-150, 400])"
    y_ref: 10.0
    series:
      - label: "Gaia DR4 Channel 0 CL2 BH Candidates (N=29)"
        points: [[0.582, -1.52], [8.564, 302.38], [9.107, -18.41], [35.0, -19.74], [3.365, -11.87], [2.956, 400.0], [8.656, -3.59], [35.0, 1.39], [13.332, -17.65], [9.12, -14.6], [8.582, -26.69], [15.243, -4.35], [5.542, -52.19], [3.903, -1.07], [7.732, -21.65], [8.775, -123.8], [9.323, 15.54], [14.629, -0.04], [10.367, 12.77], [9.012, -12.1], [10.687, -0.8], [8.053, -55.76], [10.726, -8.81], [8.785, -9.63], [35.0, 400.0], [35.0, -25.9], [0.699, 0.04], [13.144, -15.78], [5.826, -29.12]]
reproduce:
  command: "python3 findings/code/gaia-dr4-spherex-channel0-cl2-falsification-audit/analyze.py"
  files:
    - path: findings/code/gaia-dr4-spherex-channel0-cl2-falsification-audit/analyze.py
      label: Standalone verification script for the 262-target audit ledger
    - path: findings/code/gaia-dr4-spherex-channel0-cl2-falsification-audit/catalog.csv
      label: Complete 48-column 7-gate falsification ledger across all 262 targets
    - path: findings/code/gaia-dr4-spherex-channel0-cl2-falsification-audit/summary.json
      label: Machine-readable channel and gate breakdown
  data_inputs: "ESA Gaia DR4 TAP/DataLink EPOCH_ASTROMETRY + EPOCH_PHOTOMETRY + bh/nss/rvs_two_body_orbit + NASA IRSA SPHEREx DR1 SIA2 + 2MASS + AllWISE"
credit:
  observed_by: "ESA Gaia DR4, NASA IRSA SPHEREx DR1, 2MASS, AllWISE"
  measured_by: "nihan-mass-lab Phase 3 7-gate pipeline"
  found_by: "Naman Dhakad (@namandhakad712)"
data:
  survey: "ESA Gaia DR4 + NASA SPHEREx DR1"
  release: "DR4 + DR1"
  usage_rules: "Public archival data; open community analysis"
known_check:
  date: "2026-12-27"
  sources: ["Gaia DR4 bh/nss/rvs_two_body_orbit", "Gaia DR3 nss_two_body_orbit", "HEASARC", "NASA NED TAP", "AAVSO VSX", "arXiv API + Web", "Skydex 2,867 findings", "CDS SIMBAD (HTTP 404 / timeout — pending)"]
  result: "Independent audit of published Gaia DR4 CL2 candidates and Channel A/B selections; independently confirms Gaia-BHOI-059 (arXiv:2612.21116) and J2145+2837 (arXiv:2405.00089) while cataloging 87 systematic refutations."
reported_to: "not yet"
---

## Plain-language summary
We conducted an independent 7-gate falsification audit of all 29 Gaia DR4 `confidence_level=2` ("uncertain") black-hole candidates alongside 233 promoted Channel A and Channel B astrometric binaries using NASA SPHEREx DR1 spectrophotometry, live Gaia DR4 epoch photometry, orbital radial velocities, 200-draw bootstrap and LOTO jackknife resampling, and 15-star field controls. Of the 29 Channel 0 CL2 candidates, **26 are refuted** (16 via infrared luminous excess, 3 via eclipsing-triple light curves, 1 via Gaia optical flux ratio `0.308`, plus LOTO/blend failures), while the **sole dark-confirmed CL2 survivor is Gaia DR4 2232326539342829056** ($M_2 = 8.56^{+0.48}_{-0.45}\ (\mathrm{stat})\ ^{+0.23}_{-0.23}\ (\mathrm{sys})\,M_\odot$, $P = 141.50\text{ d}$, $i = 27.5^\circ$, $\Delta\mathrm{BIC}_{\mathrm{IR}} = +302.4$), independently matching Gaia-BHOI-059 (`arXiv:2612.21116`).

## Introduction
Publishing verified refutations alongside independent confirmations prevents wasted telescope follow-up on luminous triples, eclipsing contaminants, and scan-angle aliases in Gaia DR4. This ledger preserves all 262 audited targets with exact gate-by-gate diagnostics.

## Methods
Each of the 568 enriched targets was screened by our dual-solver architecture (`v1_cand332` and `v2_physics_clean`, achieving $S = 0.8664$ on the 60% optimization split and $S = 0.9851$ with $0\%$ impostor FPR on the locked 40% sealed holdout). All 262 promoted targets underwent parallel 4-chain Campbell MCMC, 200-draw multinomial transit-block bootstrap, 20-fold LOTO jackknife, Split-Half testing, 5-template SPHEREx+2MASS+AllWISE SED modeling, live Gaia DR4 `rvs_two_body_orbit`/`nss_two_body_orbit` cross-matching, live `EPOCH_PHOTOMETRY` eclipse scanning, $15''$ Gaia blend cones, and 15-star local scanning-law controls on finalists.

## Results
- **Channel 0 (29 Gaia DR4 CL2 BH candidates)**: 26 refuted, 2 astrometric survivors with unconstrained SEDs (`4104288482014341760`, `5865791558052015872`), and **1 independently confirmed dark BH**: `2232326539342829056` (Gaia-BHOI-059, $M_2 = 8.56^{+0.48}_{-0.45}\ (\mathrm{stat})\ ^{+0.23}_{-0.23}\ (\mathrm{sys})\,M_\odot$, $\Delta\mathrm{BIC}_{\mathrm{IR}} = +302.4$, 85 clean $G$-band epochs recovering the $0.927\text{ d}$ g-mode pulsation without eclipses, 15/15 field controls). Note that our astrometric-only 4-chain Campbell MCMC for Gaia-BHOI-059 reports $\hat{R}_{\max} = 1.124$ solely due to the standard $180^\circ$ $(\omega, \Omega)$ orientation degeneracy in the absence of Gaia RVS radial velocities, while the physical mass and orbital parameters ($M_2$, $P$, $e$, $i$) are well-constrained and agree closely with the published astrometry+HERMES RV solution ($M_2 = 8.4^{+0.6}_{-0.5}\,M_\odot$).
- **Channel A (240 accelerating / high-RUWE non-orbit targets)**: 16 promoted, **16/16 refuted** as partial-orbit accelerating degeneracies or LOTO-unstable solutions.
- **Channel B Blind Independent Recoveries & Caveats**: Blindly recovers `1801110822095134848` (J2145+2837, El-Badry et al. 2024 `arXiv:2405.00089`, $M_2 = 1.373\,M_\odot$, `GOLD_JOINT_ASTRO_RV_CONFIRMED`, $\Delta\mathrm{BIC}_{\mathrm{IR}} = +96.3$) and `1581117310088807552` (`arXiv:2608.06453`, $M_2 = 1.278\,M_\odot$, $\Delta\mathrm{BIC}_{\mathrm{IR}} = +3557.2$), flags `5446310318525312768` (`arXiv:2608.06453` "No RV follow-up") for severe Gaia RVS scatter tension ($0.66\text{ km/s}$ over 36 transits vs. $11.30\text{ km/s}$ predicted), and catalogs 49 `channel_b_bh` astrometric survivors (including joint astro+RV confirmed $4\text{--}6.6\,M_\odot$ evolved-giant candidates) whose IR SEDs are unconstrained due to bright giant primaries.

## Discussion
Fusing SPHEREx DR1 spectrophotometry with Gaia DR4 epoch astrometry and photometry provides a decisive, low-cost filter against luminous triples and optical blends across solar-type and hot main-sequence primaries, while explicitly separating evolved-giant systems (`SED_UNCONSTRAINED`) that require UV/high-resolution optical spectroscopy rather than overclaiming dark confirmation.
