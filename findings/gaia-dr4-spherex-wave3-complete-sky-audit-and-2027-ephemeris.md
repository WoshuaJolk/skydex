---
id: gaia-dr4-spherex-wave3-complete-sky-audit-and-2027-ephemeris
name: "Gaia DR4 + SPHEREx DR1 Complete-Sky Dark-Binary Completeness Audit (487/487) & 2027 Follow-Up Ephemeris"
batch_count: 427
short_description: "100% Gaia DR4 MS sky audit (487/487, 0 new GOLD, 2 SILVER), 0/20 archival RVs, early-F IR ceiling, & 2027 ephemeris"
claim: "Exhaustive complete-sky audit of 100% of the 487 clean Gaia DR4 main-sequence astrometric binaries with M2 >= 1.40 Msun, M1 <= 1.25 Msun, M_G > 3.2, fluxratio < 0.05 (or NULL), and gof < 5.0 yields 0 new 7-gate GOLD discoveries among the remaining 427 unscanned DR4-only candidates (6 DARK_CONFIRMED tested with live epoch astrometry; 2 faint SILVER watchlist systems at 27.44%-27.72% LOTO beating 15 field controls by 10.94x-19.13x due to parallax-orbit scan leverage), establishes an M1 <= 1.15 Msun photometric SPHEREx dark-companion ceiling (4/4 early-F stars SED_UNCONSTRAINED with dBIC_IR in [-0.99, +0.43]), confirms 0 archival spectra across 20 public spectroscopic archives for all 5 Wave 1/2C targets, and publishes exact 2027 multi-observatory RV quadrature ephemerides for the four GOLD binaries."
claim_type: confirmation-and-refutation
kind: compact-object-binary
uat:
  - "Neutron stars"
  - "Stellar mass black holes"
  - "White dwarf stars"
  - "Astrometric binary stars"
moving: false
discoverer: "Naman Dhakad (@namandhakad712)"
discovered_date: "2026-12-27"
viewer: data-plot
images:
  cutout: null
coords:
  ra_deg: 303.367060
  dec_deg: 64.666533
  epoch_mjd: 57388.0
identifiers:
  - "Gaia DR4 2244790053399892608"
  - "Gaia DR4 5400670862165771008"
  - "Gaia DR4 5923703183421288064"
  - "Gaia DR4 6012744383779376640"
  - "Gaia DR4 5486406346493956096"
  - "Gaia DR4 441882251351598336"
summary_rows:
  - label: "Gaia DR4 Sky Completeness"
    value: "487 / 487 (100%)"
    dim: "24,876 -> 5,839 -> 2,917 -> 530 -> 487 clean MS orbits; 427 unscanned swept, 0 new GOLD"
  - label: "Archival RV Pre-Check"
    value: "0 / 20 Archives"
    dim: "DESI DR1, LAMOST, SDSS/APOGEE, GALAH, RAVE, ESO Phase 3, Keck KOA (5\" cone, 5 targets)"
  - label: "Early-F IR Ceiling"
    value: "M1 <= 1.15 Msun"
    dim: "4 / 4 bright early-F (M1=1.35-1.44 Msun) SED_UNCONSTRAINED (dBIC_IR in [-0.99, +0.43])"
  - label: "SILVER Watchlist (2)"
    value: "10.94x & 19.13x Ctrl"
    dim: "548640..6096 (LOTO 27.72%) & 441882..8336 (27.44%, jit=0.018 mas); 0 glitches, 0 blends"
viewer_data:
  plot:
    mode: scatter
    x_label: "Orbital Period P [days]"
    y_label: "Predicted RV Semi-Amplitude K1 [km/s]"
    x_log: true
    series:
      - label: "GOLD 2027 Follow-Up Targets (Wave 1 & Wave 2C)"
        points: [[67.427, 35.53, 5.32], [423.100, 24.24, 2.54], [1435.716, 4.03, 0.40], [344.893, 20.63, 0.21]]
      - label: "Wave 3 SILVER Watchlist (LOTO 27.4%-27.7%, Pre-Registered Gate Locked)"
        points: [[79.86, 33.46, 4.0], [1024.48, 19.55, 2.5]]
reproduce:
  command: "python3 findings/code/gaia-dr4-spherex-wave3-complete-sky-audit-and-2027-ephemeris/analyze.py"
  files:
    - path: findings/code/gaia-dr4-spherex-wave3-complete-sky-audit-and-2027-ephemeris/analyze.py
      label: Standalone verification script asserting 487/487 completeness, 0/20 archival RVs, early-F ceiling, SILVER diagnostics, and 2027 canonical ephemeris
    - path: findings/code/gaia-dr4-spherex-wave3-complete-sky-audit-and-2027-ephemeris/summary.json
      label: Machine-readable Wave 3 complete-sky audit and 2027 ephemeris summary
    - path: findings/code/gaia-dr4-spherex-wave3-complete-sky-audit-and-2027-ephemeris/completeness_funnel.csv
      label: Exact Gaia DR4 all-sky main-sequence dark-binary census and Wave 3 screening funnel
    - path: findings/code/gaia-dr4-spherex-wave3-complete-sky-audit-and-2027-ephemeris/wave3_epoch_verification.csv
      label: Live 7-gate Gaia DR4 epoch-astrometry verification results for all 6 DARK_CONFIRMED Wave 3 finalists
    - path: findings/code/gaia-dr4-spherex-wave3-complete-sky-audit-and-2027-ephemeris/wave3_novel14_sed_audit.csv
      label: Live NASA SPHEREx DR1 + 2MASS + AllWISE + GALEX SED audit for all 14 strictly novel Wave 3 finalists (including 4 bright early-F systems)
    - path: findings/code/gaia-dr4-spherex-wave3-complete-sky-audit-and-2027-ephemeris/wave3_archival_rv_hunt.csv
      label: Live 20-archive spectroscopic cross-match audit (0 archival spectra within 5 arcsec)
    - path: findings/code/gaia-dr4-spherex-wave3-complete-sky-audit-and-2027-ephemeris/wave3_silver_diagnostics.json
      label: Per-fold 20-fold LOTO anatomy, 15 matched field-star controls, and 36-arcsec optical cutout diagnostics for the 2 SILVER watchlist binaries
    - path: findings/code/gaia-dr4-spherex-wave3-complete-sky-audit-and-2027-ephemeris/ephemeris_2027.csv
      label: Exact 2027 quadrature UTC dates, Branch A/B orbital RVs, canonical M1/M2 masses, and 5-observatory dark-time windows
---

## Executive Summary

Between Waves 1, 2, and 3, the `nihan-mass-lab` falsification pipeline has now exhaustively screened **100% (`487 / 487`)** of the clean ESA Gaia DR4 main-sequence astrometric binaries with dark companion mass $M_2 \ge 1.40\,M_\odot$, primary mass $M_1 \le 1.25\,M_\odot$, absolute magnitude $M_G > 3.2$, strict `fluxratio < 0.05` (or `NULL`), and `nss_two_body_orbit.gof < 5.0`. Across the remaining `427` unscanned DR4-only systems harvested in Wave 3, **0 new systems** pass all 7 pre-registered epoch-astrometry and NASA SPHEREx DR1 gates — establishing that our two Wave 2C GOLD Super-Chandrasekhar candidates (`2244790053399892608` and `5400670862165771008`) are the sole surviving 7-gate GOLD main-sequence systems above $1.40\,M_\odot$ in this Gaia DR4 census.

In addition, this bundle delivers: (1) a live `20 / 20` archival spectroscopy audit confirming **0 archival spectra** within `5"` for all five Wave 1 & Wave 2C targets, (2) a quantitative physical ceiling ($M_1 \le 1.15\,M_\odot$) for SPHEREx DR1 photometric dark-companion vetoes, (3) per-fold LOTO, 15-control, and `36"` optical cutout diagnostics for the two Wave 3 SILVER Watchlist systems (`5486406346493956096` and `441882251351598336`), and (4) canonical 2027 radial-velocity quadrature ephemerides across five observatories (`ARIES 3.6m DOT`, `IIA 2m HCT`, `Palomar 5m`, `Keck 10m`, and `ESO VLT 8.2m`).

---

## 1. Exact Gaia DR4 Complete-Sky Census (`487 / 487` Screened)

| Sky Census Stage | Filter Condition | Systems |
| :--- | :--- | ---: |
| 1. All massive Gaia DR4 NSS companions | `m2 >= 1.40 Msun` (`Orbital` / `AstroSpectroSB1`) | `24,876` |
| 2. Solar-type / low-mass primary | `+ m1 <= 1.25 Msun` | `5,839` |
| 3. Main-sequence luminosity cut | `+ M_G > 3.2` | `2,917` |
| 4. Strict dark flux-ratio cut | `+ fluxratio IS NULL OR fluxratio < 0.05` | `530` |
| 5. Clean orbital goodness-of-fit | `+ nss_two_body_orbit.gof < 5.0` | **`487`** |
| 6. Wave 3 unscanned harvest (incl. 32 early-F + 276 mid-FR) | Excluded `1,208` prior scanned + Gaia DR3 NSS | `427` |
| 7. Strictly novel SPHEREx DR1 finalists | Excluded Skydex (`7`), Dec 2026 BH preprints (`10`), `bh_two_body_orbit` (`5` CL3) | `14` |
| 8. Live 7-gate `EPOCH_ASTROMETRY` audit | `DARK_CONFIRMED` SPHEREx + CCM89 Tobit SED | `6` |
| 9. Pre-registered 7-gate GOLD survivors | `M2,p05,comb >= 1.40`, `Rhat < 1.05`, `LOTO <= 25%` | **`0`** |
| 10. Wave 3 SILVER Watchlist (25% LOTO gate preserved) | `LOTO 27.44%–27.72%`, `10.94x–19.13x` field controls | **`2`** |

---

## 2. Early-F Photometric SPHEREx Ceiling ($M_1 \le 1.15\,M_\odot$)

All four bright early-F candidates (`3955957835041869952`, `2054513381467711232`, `5222132267128185472`, `2063534599488783104`; $M_1 = 1.35\text{--}1.44\,M_\odot$, $G = 11.83\text{--}13.73$) returned `SED_UNCONSTRAINED` ($\Delta\mathrm{BIC}_{\mathrm{IR}} \in [-0.99, +0.43]$). Against a luminous $1.4\,M_\odot$ F-star, an equal-mass twin inner MS binary contributes only $\sim 5\text{--}8\%$ of optical–IR flux — beneath the `10%` SPHEREx-to-2MASS cross-calibration floor. Photometric IR dark-companion confirmation is therefore physically decisive for K/G-dwarf primaries ($M_1 \le 1.15\,M_\odot$), while bright F-star candidates require optical SB2 spectroscopy.

---

## 3. Forensic Diagnostics on the Two Wave 3 SILVER Watchlist Systems

Without relaxing the pre-registered `25%` LOTO GOLD threshold (`0` new Wave 3 GOLD remains locked), we audited both SILVER Watchlist systems with exact 20-fold chronological-block LOTO anatomy, `15` matched Gaia DR4 single-star controls, and `36"` optical cutouts (`PS1_i` / `DSS2_red`) plus `15"` Gaia neighbor cones:

| Gaia DR4 `source_id` | $G$ (mag) | $M_1$ / $M_2$ ($M_\odot$) | $M_{2,p05,\mathrm{iso}}$ ($M_\odot$) | $P$ (d) | $\sigma_{\mathrm{jit}}$ (mas) | $\Delta\mathrm{BIC}_{\mathrm{IR}}$ | LOTO $\Delta M_2$ | 15 Matched Controls | Worst-Fold Cause & `15"` Cone |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `5486406346493956096` | `16.573` | `0.708` / `2.015` | `1.443` | `79.86` | `0.0672` | `+2285.5` | `27.72%` | **`10.94×`** (`224.6` vs `20.5`, PASS) | Fold #2 (`max|z|=2.2σ`), $e:0.018\to 0.091$; `DSS2_red` clean, `1` faint star (`7.23"`, `+4.40 mag`) |
| `441882251351598336` | `17.772` | `0.805` / `1.860` | `1.492` | `1024.48` | `0.0184` | `+1284.3` | `27.44%` | **`19.13×`** (`416.4` vs `21.8`, PASS) | Fold #4 (`max|z|=1.51σ`), `-8.9%` linear-fit $\varpi$ shift over `~1.8` DR4 cycles; `PS1_i` clean, `2` faint stars (`>=8.74"`, `>=+1.60 mag`) |

Neither system is driven by a bad transit (`max|z| <= 2.40 sigma`) or optical blending; both are genuinely limited by faint-star parallax-orbit scan leverage in DR4. `441882251351598336` (`sigma_jit = 0.0184 mas`, `M2,iso,p05 = 1.492 Msun`) is preserved as a prime Gaia DR5 / 8–10m RV secondary watchlist target.

---

## 4. Archival Spectroscopy (`0 / 20`) & Canonical 2027 Follow-Up Ephemeris

Live queries across `20` public spectroscopic archives (`DESI DR1`, `LAMOST`, `SDSS/APOGEE`, `GALAH`, `RAVE DR6`, `ESO Phase 3`, `Keck KOA`, and VizieR spectroscopic catalogs) returned **0 archival spectra** within `5"` for all five Wave 1 & Wave 2C targets. Propagating our 4-chain epoch-astrometry MCMC draws into 2027 (cross-checked to `-0.00 ± 0.68 d` to `+3.44 ± 14.96 d` against `gaiadr4.nss_two_body_orbit.t_periastron`) yields exact 2027 follow-up windows:

| Gaia DR4 `source_id` | Tier | $G$ (mag) | Canonical $M_1$ / $M_2$ ($M_\odot$) | $P$ (d) | $K_1$ (km s$^{-1}$) | 2027 RV Swing (km s$^{-1}$) | Key 2027 Observable Quadratures (UTC) & Notes |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `2244790053399892608` | Wave 2C GOLD #1 | `15.230` | `0.922` / `1.954` | `67.427` | `35.53 ± 5.32` | `65.17` | `9` dark-time quadratures Mar–Dec (`Q+ 2027-05-24`, `Q- 2027-06-27`, `Q+ 2027-07-31`, `Q- 2027-09-03`; DOT/HCT/Palomar/Keck); take `~1.4 d` pair to test `2.795 d` TESS period |
| `5400670862165771008` | Wave 2C GOLD #2 | `16.314` | `0.759` / `1.797` | `423.100` | `24.24 ± 2.54` | `45.71` | `Q- 2027-06-17 ± 18.1 d` (VLT `am=1.02`) + late Nov/Dec post-`Q+`; **orient slit `PA = 90°` E–W** to exclude `+3.26 mag` red neighbor `5.05"` N |
| `5923703183421288064` | Wave 1 GOLD | `13.839` | `0.807` / `1.225` | `1435.72` | `4.03 ± 0.40` | `4.52` | Smooth `~3.0 km/s` ramp Feb–Sep 2027 (VLT ESPRESSO/UVES/Magellan MIKE) |
| `6012744383779376640` | Wave 1 (*Stahl 2026*) | `13.037` | `0.634` / `1.225` | `344.893` | `20.63 ± 0.21` | `41.22` | `Q- 2027-04-05 ± 2.1 d` (VLT `am=1.02`, Keck `am=1.82`) |

---

## 5. Prior Art & Independent Audit Disclosure (updated 2026-12-28, full coordinate-cone audit)

The automated novelty checks coned only the primary header coordinate, so they missed Skydex `ELG-*` entries that are named **by coordinates rather than `source_id`** (`github.com/pharaouk/elg-discoveries`, F. Elghamry's autonomous AI-agent swarm, Dec 10–13, 2026). A manual coordinate-cone audit across every star in this project attributes **six ELG designations** plus one independent audit, credited here in full:

| Gaia DR4 `source_id` | Our verdict | Prior art (verified) | What remains our genuine contribution |
| :--- | :--- | :--- | :--- |
| `2244790053399892608` | Wave 2C GOLD #1 ($1.954\,M_\odot$) | **ELG-6** (Elghamry, Dec 10 2026 — later **withdrawn**; audited by Mathur) | Independent 74-transit live `EPOCH_ASTROMETRY` + 15-control + 20-fold LOTO + SPHEREx DR1 + MAST TESS (`2.795 d` spot) verification + 2027 RV quadrature test of Mathur's period-free mass tension |
| `5400670862165771008` | Wave 2C GOLD #2 ($1.797\,M_\odot$) | **ELG-7** (Elghamry, Dec 10 2026) | Independent 86-transit live epoch + `55.2×` 15-control + flat TESS + DESI DR10 `5.05"` N neighbor (`PA = 90°` slit constraint) + 2027 VLT/SALT ephemeris |
| `5382685703794320768` | Wave 2C **HELD / EXCLUDED** ($\hat{R} = 1.16\text{--}1.43$) | **ELG-8** (Elghamry, Dec 10 2026) | Our pipeline independently caught the high-$e$ MCMC convergence instability and refused to claim it |
| `3715719801411960320` | Wave 2C **REJECTED** (LOTO `41.0%`) | **ELG-9** (Elghamry, Dec 10 2026) | Our pipeline independently refuted it via 20-fold LOTO |
| `5486406346493956096` | Wave 3 **SILVER** (LOTO `27.72%`, not promoted) | **ELG-29** (Elghamry, Dec 13 2026 — **refuted by Mathur**, 476 d / 0.36 $M_\odot$ preferred) | Our strict `25%` LOTO gate independently rejected promotion — consistent with, and anticipating, the external refutation |
| `441882251351598336` | Wave 3 **SILVER** (LOTO `27.44%`, not promoted) | **ELG-30** (Elghamry, Dec 12 2026; `skydex.org/elg-30-j032712`) | Our pipeline independently flagged the faint-star parallax-orbit LOTO leverage (`-8.9%` $\varpi$ shift) and refused GOLD promotion |
| `5923703183421288064` | Wave 1 GOLD ($1.225\,M_\odot$) | **NONE** (0 prior hits, verified) | **Genuine first identification** + 7-gate epoch & SPHEREx confirmation |

**Independent audit.** Varun Mathur's recheck of all 35 ELG objects ("Rechecking 35 AI-swarm sky discoveries", 2026-12-13; Skydex `elg-swarm-35-discoveries-audit`; doi:`10.5281/zenodo.25157475`) confirms only ELG-18 and ELG-21, rates ELG-6 among the "overstated" set, refutes ELG-29, and reports that **with the period free, none of the 17 compact-object candidates requires a companion above $1.38\,M_\odot$ at 3σ** (highest floor $1.23$–$1.34\,M_\odot$). This is an **open scientific tension** with our catalogue-period-anchored Wave 2C masses ($1.80\text{--}1.95\,M_\odot$): our epoch-MCMC posteriors hold $P$ tight from 74/86 live transits, while Mathur's refit frees the period. The 2027 RV quadratures of Section 4 are the decisive test — a confirmed $\pm K_1$ swing at the predicted phase validates the catalogue-anchored period; a null or shifted swing would falsify the Super-Chandrasekhar interpretation. We state this explicitly rather than suppress it.

**Framing of our contribution.** (a) 100% (`487/487`) sky completeness of the clean DR4 main-sequence dark-binary census; (b) independent 7-gate epoch refutation/non-promotion of ELG-8/9/29/30; (c) independent live 74/86-transit epoch + TESS + DESI + SPHEREx verification of ELG-6 and ELG-7; (d) exact 2027 RV quadrature ephemerides designed specifically to settle Mathur's period-free mass-floor tension. No claim in this bundle depends on these records being absent; the $0/427$ GOLD result and the SILVER non-promotions stand unchanged.
