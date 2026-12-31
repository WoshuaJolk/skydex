---
id: gaia-dr4-spherex-wave2-simbad-lp-refutation-and-ism-control
claim: "Refutation of SIMBAD Long-Period Giant Candidate (LP?) Gaia DR4 5534852134489437952 into a Hot-Disk UXOR/Herbig Dipper in Reflection Nebula BRAN 103 (dBIC = +969.4), plus Vela Warm-Disk Dipper 5525357782860223232 with Foreground ISM PAH Control Subtraction"
kind: circumstellar-dipper-refutation
discoverer: Naman Dhakad (nihan-dipper-lab / Project Eclipse-Ice Wave 2)
short_description: "SIMBAD LP? giant 5534852134489437952 refuted as BRAN 103 UXOR (dBIC=+969.4) + Vela PAH catch"
batch_count: 2
coords:
  ra_deg: 121.340585
  dec_deg: -39.169096
identifiers:
  gaia_dr4_primary: "5534852134489437952"
  gaia_dr4_batch:
    - "5534852134489437952"
    - "5525357782860223232"
viewer: figure
images:
  figure: findings/code/gaia-dr4-spherex-wave2-simbad-lp-refutation-and-ism-control/wave2_proof_05_5534852134489437952_simbad_lp_refutation_bran103.jpg
  cutouts:
    - src: findings/code/gaia-dr4-spherex-wave2-simbad-lp-refutation-and-ism-control/wave2_proof_06_5525357782860223232_vela_disk_ism_pah_control.jpg
      caption: "Gaia DR4 5525357782860223232: Isolated Vela warm-disk dipper (0 Gaia neighbors in 15 arcsec, SPHEREx CCM89 dBIC = +298.0) where dense D4 ISM controls (Z_PAH = +26.59 and +24.91) catch and disqualify its apparent 3.29 um PAH excess as foreground Galactic-plane ISM"
reproduce:
  repo: "https://github.com/namandhakad712/nihan-dipper-lab"
  command: "python3 findings/code/gaia-dr4-spherex-wave2-simbad-lp-refutation-and-ism-control/analyze_wave2_lp_refutation_ism.py"
  files:
    - findings/code/gaia-dr4-spherex-wave2-simbad-lp-refutation-and-ism-control/analyze_wave2_lp_refutation_ism.py
    - findings/code/gaia-dr4-spherex-wave2-simbad-lp-refutation-and-ism-control/wave2_lp_refutation_ism_7gate.json
known_check:
  date: "2026-12-31"
  catalogs_checked:
    - "Frostbyrne (2026-12-07, Zenodo 10.5281/zenodo.24943347), R. Xu (2026, 25037381), R. Pinho / O. Lindh (2026, 25106902), V. Mathur (2026, 25104247), macrogrants/skydex: 0 hits on both sources"
    - "SIMBAD CfA TAP (10 arcsec cone): Gaia DR3 5534852134489437952 listed as LP? (0.12 arcsec) + BRAN 103 RNe (0.53 arcsec); 5525357782860223232 listed as 2MASS J08491277-4134184 (Or*, 0.13 arcsec)"
    - "Web dipper/VSX/ASAS-SN literature search: 0 dipper reports on both sources"
---

# SIMBAD `LP?` Refutation (`5534852134489437952` in Reflection Nebula `BRAN 103`) & Foreground-ISM-Controlled Vela Disk Dipper (`5525357782860223232`)

## Summary

Two Southern Sky ($\delta < -30^\circ$) zero-Dec-2026-hit systems highlight both catalog misclassifications of southern circumstellar dippers and the essential role of dense SPHEREx D4 foreground ISM controls in the Galactic plane:

| Gaia DR4 Source ID | SIMBAD (10″) / Role | $\delta$ / $b$ (deg) | $d$ (pc) / $M_{G,0}$ / $M_{K,0}$ (mag) | Multi-Archive Confirmation | SPHEREx DR1 CCM89 SED (71 ch) | WCS / Blends / Controls |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **5534852134489437952** | **`LP?` (Refuted!)** + `BRAN 103` (`RNe`) | `-39.17` / `-3.97` | `936.7` / `1.91` / **`+0.46`** | Gaia DR4 (`range=0.55, skew=+1.82`) + SkyMapper DR4 (`g=0.31, r=0.34` mag) + NEOWISE-R (`21` vis, `W1-W2=+0.48`) | **$\Delta\mathrm{BIC} = +969.4$**, $T_d = 1800\text{ K}$, $A_V = 5.68$, $f_{3.5}/f_\star = 5.21$, `W1-W3 = +1.44` | `0.24″` / IR-clean / **`0/15`** |
| **5525357782860223232** | `Or*` / **ISM PAH Control Catch** | `-41.57` / `+1.42` | `1001.8` / `3.22` / `+0.51` | Gaia DR4 (`range=0.59, skew=+1.62`) + SkyMapper DR4 (`u=0.52, g=0.37, r=0.29, i=0.23, z=0.17`) + NEOWISE-R (`W1=0.25, W2=0.27`) | **$\Delta\mathrm{BIC} = +298.0$**, $T_d = 1800\text{ K}$, $A_V = 1.73$, `W1-W3 = +2.62`; **apparent $Z_{\mathrm{PAH}} = +4.33$ disqualified by ISM controls (`+26.59`, `+24.91`)** | `0.23″` / **0 Gaia neighbors in `15″`** / **`0/15`** |

## Scientific Findings

1. **Refutation of SIMBAD `LP?` Candidate `Gaia DR4 5534852134489437952` (`2MASS J08052175-3910087`):**
   - SIMBAD classifies `Gaia DR3 5534852134489437952` as `LP?` (Long-Period Variable AGB/Mira giant candidate) at `0.12″`, coincident with the reflection nebula **`BRAN 103`** (`0.53″`).
   - Gaia DR4 measures a **`39.1σ` parallax** ($\varpi = 1.0676\text{ mas}$, $d = 936.7\text{ pc}$, `RUWE = 1.136`), yielding an extinction-corrected absolute magnitude **$M_{K,0} = +0.46\text{ mag}$** ($M_{G,0} = 1.91\text{ mag}$ at $A_V = 5.68$) — **6 to 9 magnitudes too faint to be an asymptotic giant branch / Mira LPV** ($M_K \approx -6\text{ to }-9$).
   - Instead, its extreme near-IR colors (`J - H = 1.20`, `H - K = 0.90`, `W1 - W2 = +0.481`, `W1 - W3 = +1.443`, `W1 - W4 = +3.481`), 71-channel SPHEREx DR1 hot-dust continuum ($\Delta\mathrm{BIC}_{\mathrm{dust}} = +969.4$, $T_d \approx 1800\text{ K}$, $f_{3.5}/f_\star = 5.21$, `WCS_off = 0.24″`), Gaia $T_{\mathrm{eff}} = 10{,}383\text{ K}$, chromatic SkyMapper DR4 dimming (`MJD 56761 r=+0.28`, `MJD 58120 g=+0.31, r=+0.34`), and association with reflection nebula `BRAN 103` establish it as an **embedded intermediate-mass Herbig Ae/Be / UXOR hot-disk dipper**.

2. **Gaia DR4 `5525357782860223232` (`2MASS J08491277-4134184`) — Intrinsic Vela Hot-Disk Dipper & Mandatory SPHEREx Foreground-ISM PAH Subtraction:**
   - Completely isolated (`0` Gaia neighbors in `15″`, `IR_contam = False`, `WCS_off = 0.23″`) and triple-archive confirmed across Gaia DR4, SkyMapper DR4 (6-band monotonic chromatic dimming `u=0.52 > g=0.37 > r=0.29 > i=0.23 > z=0.17`), and NEOWISE-R (`21` visits, `W1_dmax = 0.249`, `W2_dmax = 0.266`, `W1 - W2 = +0.399`), with a decisive CCM89 SPHEREx warm-dust disk ($\Delta\mathrm{BIC}_{\mathrm{dust}} = +298.0$, $T_d = 1800\text{ K}$, `W1 - W3 = +2.621`, `W1 - W4 = +4.955`).
   - **Critical Methodological Catch:** Raw 71-channel SPHEREx analysis flags an apparent **$4.33\sigma$ $3.29\,\mu\mathrm{m}$ PAH emission feature** ($Z_{\mathrm{PAH}} = +4.33$). However, our mandatory **dense D4 SPHEREx foreground ISM control test** on the 3 closest matched Gaia field stars within `1.63′` (`b = +1.42°` in the Vela Galactic plane) detects **overwhelming $3.29\,\mu\mathrm{m}$ PAH emission on adjacent normal field stars** ($Z_{\mathrm{PAH}} = +26.59$ at `0.52′`, $+1.92$ at `1.40′`, and $+24.91$ at `1.63′`). We therefore **explicitly disqualify the $3.29\,\mu\mathrm{m}$ PAH excess on `5525357782860223232` as diffuse Vela Galactic-plane ISM background**, demonstrating why on-sky SPHEREx ISM control subtraction is indispensable for Galactic-plane claims.
