---
id: gaia-dr4-nine-przybylski-star-analogs
name: "Five Extreme Przybylski's Star Peers and Four Cool Rare-Earth-Rich Ap Stars in the Gaia DR4 ApChem Blind Spot"
batch_count: 9
short_description: "Five extreme Przybylski's Star peers (84-129 pm) and four cool REE-rich Ap stars uncovered in raw Gaia DR4 RVS"
claim: "A whole-sky Gaia DR4 spectroscopic search uncovers nine previously uncatalogued cool, rare-earth-dominated Ap stars—all inside a 100% blind spot of Gaia DR4 ApChem (0/30 classic roAp benchmarks have non-null ApChem lanthanides)—cleanly tiered into five extreme Przybylski's Star peers (Tier 1, #1-#5: Paschen-free 9-window rare-earth EW = 84.1-129.4 pm, exceeding every non-HD 101065 classic roAp benchmark including HD 965 at 77.7 pm) and four moderate cool REE-rich Ap stars (Tier 2, #6-#9: EW = 54.7-65.6 pm, matching HD 154708 and HD 213637). Led by LAMOST J062403.12+015930.9 (Gaia DR4 3123737346541712128; EW = 129.4 pm, 100.4% of HD 101065's 128.83 pm, independently confirmed in LAMOST DR7 optical spectroscopy), TYC 3333-403-1 (128.3 pm, P_rot = 18.25 d), and bright G = 8.12 Tier-2 star HD 22002 (HIP 16059; P_rot = 5.413 d in Gaia and TESS 20s S94-S96, refuting its 1975 F6+A composite type), all nine match HD 101065's 846-870 nm rare-earth forest (r = 0.636-0.864) and 380-950 nm blanketing against 0/64 LOO controls and 0/290 real plus synthetic impostors."
claim_type: new discovery
status: candidate
kind: chemically-peculiar-star
hunt: atypical-chemical-abundances
moving: false
known_host: true
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-29"
reported_to: "not yet"
label: "gaia-dr4-przybylski-analogs-9"
uat:
  - "Chemically peculiar stars"
  - "Ap stars"
  - "Rapidly oscillating Ap star"
  - "Stellar abundances"
credit:
  observed_by: "ESA Gaia Mission (DR4 RVS/XP/Epoch Photometry/Astrometry), LAMOST DR7, GALAH DR4, and NASA TESS Mission"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
data:
  release: "Gaia DR4 (ApRvs, ApChem, RvsMeanSpectrum, RvsEpochParametersSingle/Double, EpochPhotometry, GaiaSource), Gaia DR3 XP_SAMPLED, LAMOST DR7, GALAH DR4, 2MASS/AllWISE/GALEX, and TESS Sectors 1-109"
  usage_rules: "Public archival data (ESA Gaia Archive, NASA MAST, LAMOST, Data Central, IPAC); all derived verification tables and figures freely redistributable."
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: dss2
  figure: "findings/assets/gaia-dr4-nine-przybylski-star-analogs/figure.webp"
  figure_caption: "Gaia DR4 RVS lanthanide spectra, Tier 1/2 EW_REE9 ladder vs HD 101065, rotation folds, and ApChem artifact proof."
coords:
  ra_deg: 96.012630
  dec_deg: 1.991920
  epoch_mjd: null
identifiers:
  - "Gaia DR4 3123737346541712128"
  - "LAMOST J062403.12+015930.9"
  - "TYC 137-1838-1"
  - "Gaia DR4 257864549352425216"
  - "TYC 3333-403-1"
  - "Gaia DR4 5692693075975732864"
  - "TYC 6568-1590-1"
  - "Gaia DR4 5716782374999497600"
  - "TYC 5988-71-1"
  - "Gaia DR4 173262416694512512"
  - "HD 279911"
  - "Gaia DR4 451662338560090752"
  - "TYC 3307-1083-1"
  - "Gaia DR4 4376095418589661440"
  - "TYC 419-1492-1"
  - "Gaia DR4 4641472445555209984"
  - "HD 22002"
  - "HIP 16059"
  - "TIC 358109985"
  - "Gaia DR4 5881039314775644160"
  - "TYC 8689-785-1"
summary_rows:
  - label: "Tiered cool REE Ap yield"
    value: "5 extreme Przybylski peers + 4 cool REE-rich Ap"
    dim: "Tier 1 (#1-#5, 84.1-129.4 pm > HD 965 77.7 pm); Tier 2 (#6-#9, 54.7-65.6 pm); all ApChem NULL"
  - label: "Lead LAMOST J0624+0159"
    value: "EW_REE9 = 129.4 pm (100.4% of HD 101065)"
    dim: "r = 0.815 · 6/6 lines (0.088 nm) · LAMOST optical Sr II/Eu II/5200 A confirmed"
  - label: "Brightest HD 22002 (G=8.12)"
    value: "Tier 2 · EW_REE9 = 63.8 pm (SNR 128.8), P_rot = 5.413 d"
    dim: "Gaia + TESS 20s S94-96 match · noAp 6σ < 0.028 mmag · 1975 F6+A binary refuted"
  - label: "Null & M2 artifact calibration"
    value: "0/64 LOO controls · 0/290 impostors · 11/11 ApChem Ce FP"
    dim: "CP 95% 1-sided <1.03% (impostors) · 0/45 TESS controls (8/10 roAp recall)"
known_check:
  date: "2026-12-29"
  sources:
    - "Live CfA Sesame SIMBAD (8x '*', 1x 'PM*', 0 prior Ap/roAp/Pe*)"
    - "Renson & Manfroid (2009) Ap/Am/HgMn catalog (III/260)"
    - "Holdsworth et al. (2021, 2024) and Balona (2022) TESS roAp catalogs"
    - "Hummerich et al. (2020), Paunzen et al. (2021), Shang et al. (2022), and Bernhard et al. (2020) CP/Ap catalogs"
    - "Skiff (B/mk) spectral types, AAVSO VSX, LAMOST DR7, OpenAlex, arXiv, and Skydex"
  result: "Live CfA Sesame SIMBAD (8x '*', 1x 'PM*'), 14 VizieR CP/roAp catalogs (including III/260, Shang+2022, Hummerich+2020, Holdsworth+2021/2024), AAVSO VSX, OpenAlex, arXiv, and Skydex show zero prior Ap, roAp, lanthanide, or Przybylski-analog classifications for all nine stars. HD 22002 carries only Houk & Cowley's (1975) composite F6 + A type, which we refute; HD 279911 carries only Cannon's (1949) A7 type; LAMOST J062403.12+015930.9 was auto-typed as F0 in LAMOST DR7 (DD-Payne [Fe/H] = -0.56/-2.05) and carries an automated WISEA extragalactic NED entry despite its d = 585 pc Gaia parallax and stellar spectrum. Nearby VSX/Skiff hits at 13.7-14.7 arcsec from TYC 3333-403-1 and TYC 5988-71-1 (including LS 637) are distinct background neighbors."
reproduce:
  command: "python3 -I findings/code/gaia-dr4-nine-przybylski-star-analogs/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-nine-przybylski-star-analogs/reproduce.py"
      label: "Standalone Python 3 stdlib verifier checking SHA-256 receipts, tiered 5+4 analogs, Clopper-Pearson bounds, and M2 audit"
    - path: "findings/code/gaia-dr4-nine-przybylski-star-analogs/przybylski_analogs_nine.csv"
      label: "Frozen Gaia DR4 RVS, XP, astrometry, epoch RV, rotation, and NIR Teff table for the 5 Tier-1 peers + 4 Tier-2 cool REE-rich Ap stars"
    - path: "findings/code/gaia-dr4-nine-przybylski-star-analogs/benchmarks_calibration.csv"
      label: "Calibration table for 16 classic roAp benchmarks with Gaia DR4 RVS and TESS 20s recovery"
    - path: "findings/code/gaia-dr4-nine-przybylski-star-analogs/apchem_m2_artifact_audit.csv"
      label: "Raw Gaia DR4 RVS audit of 11 Path-1 ApChem [Ce/Fe] >= 1.5 stars proving 100% single-line M2 artifact rate"
    - path: "findings/code/gaia-dr4-nine-przybylski-star-analogs/null_and_impostor_calibration.json"
      label: "Frozen null control, impostor stress-test, TESS calibration, and Clopper-Pearson 95% bounds"
    - path: "findings/code/gaia-dr4-nine-przybylski-star-analogs/checksums.json"
      label: "SHA-256 integrity manifest for all frozen proof tables"
  data_inputs: "Public Gaia DR4 RvsMeanSpectrum/ApRvs/ApChem/EpochRV/EpochPhotometry, Gaia DR3 XP_SAMPLED, LAMOST DR7, 2MASS/AllWISE/GALEX, and NASA MAST TESS light curves."
---

## Evidence

Przybylski's Star (`HD 101065`) is the archetype of cool magnetic chemically peculiar stars combining extreme rare-earth (REE) overabundances with apparent iron-peak depletion. Benchmarking `HD 101065` (`5372587514128271232`) and `30` classic `Ap`/`roAp` stars reveals a **100% Gaia DR4 `ApChem` blind spot** (`0/30` non-null `[Nd/Fe]`, `[Ce/Fe]`, `[Sm/Fe]`) because lanthanide blanketing (`ΔT_eff = +1,103 K`) and metal weakness (`[M/H]_RVS = −1.59`) trigger `GSP-Spec` flags. Conversely, raw `RvsMeanSpectrum` checks of warm A/F `ApChem` `[Ce/Fe] ≥ 1.5` outliers expose a **`100%` (`11/11`) single-line `M2` artifact rate** (`667/667` stars have `cefe_gspspec_nlines = 1` at `+2.0 dex`, median raw `Ce II 851.3 nm` `EW = 0.46 pm` vs `+14.22 pm` in `HD 101065`).

Against `K = 10` matched `6800 K` controls, `HD 101065`'s raw Gaia DR4 `RvsMeanSpectrum` (`846–870 nm`, `SNR = 685`) shows a **9-window Paschen-14-free REE forest** (`EW_REE9 = 128.83 pm`, `FWHM = 0.085 nm`) plus depleted Ca II IRT (`+0.292`) and Fe I (`+0.081`). Whole-sky Gaia DR4 `ApRvs × GaiaSourceWithRv` screening (`147` novel + `15` GALAH + `27` `ApChem` stars) yields **nine uncatalogued cool REE-rich Ap stars**, tiered against 16 classic `roAp` benchmarks:

- **Tier 1 — Five Extreme Przybylski Peers (`#1–#5`, `EW_REE9 = 84.1–129.4 pm`, Gold):** Each beats all 15 non-`HD 101065` benchmarks (`HD 965` = `77.72 pm`, `HD 190290` = `66.41 pm`) while matching `HD 101065`'s cool color (`BP−RP = 0.63–0.86`) and `[M/H]_RVS = −0.99 to −1.61` (vs `+0.93` for `HD 965`).
- **Tier 2 — Four Moderate Cool REE-Rich Ap Stars (`#6–#9`, `EW_REE9 = 54.7–65.6 pm`, 2 Gold / 2 Silver):** Below `HD 965`/`HD 190290`, matching cool `roAp` stars `HD 154708` (`62.6 pm`) and `HD 213637` (`55.2 pm`), retaining `[M/H]_RVS = −0.95 to −1.52` and XP blanketing (`r_XP = 0.916–0.969`).

All nine pass `lag = 0 px`, constant single-star RVs (`15–60` epochs, `χ²_r = 0.60–1.39`, `0` SB2), `RUWE = 0.955–1.072`, `0` `4″` blends, `0` IR/UV excess, and XP blanketing (`r_XP = 0.776–0.969`).

## Measured

| Tier | Star (`Gaia DR4`) | `G`/`T_NIR` | `r_noP14` | `EW_REE9` | Core6/FWHM | `XP_r` | Rotation & Notes |
|---|---|---:|---:|---:|---|---:|---|
| T1 (G) | `#1 LAMOST J0624+0159` (`3123737346541712128`) | `10.89`/`7510K` | `0.815` | `129.4 pm` | `6/6`/`0.088nm` | `+0.941` | `100.4%` HD 101065; LAMOST `Sr II/Eu II/5200Å` |
| T1 (G) | `#2 TYC 3333-403-1` (`257864549352425216`) | `10.97`/`6711K` | `0.818` | `128.3 pm` | `6/6`/`0.200nm` | `+0.927` | `18.25 d` (Gaia; `P/2` TESS); Zeeman cand |
| T1 (G) | `#3 TYC 6568-1590-1` (`5692693075975732864`) | `11.29`/`7470K` | `0.854` | `107.2 pm` | `6/6`/`0.111nm` | `+0.776` | `RUWE=1.030`, `50` constant RVs |
| T1 (G) | `#4 TYC 5988-71-1` (`5716782374999497600`) | `11.39`/`6791K` | `0.864` | `106.8 pm` | `6/6`/`0.099nm` | `+0.964` | `16.00 d` (Gaia); TESS blended w/ `LS 637` |
| T1 (G) | `#5 HD 279911` (`173262416694512512`) | `10.47`/`6945K` | `0.772` | `84.1 pm` | `6/6`/`0.159nm` | `+0.946` | `21.71 d` dipole (Gaia+TESS; `P/2=10.86 d`) |
| T2 (S) | `#6 TYC 3307-1083-1` (`451662338560090752`) | `10.94`/`7292K` | `0.636` | `65.6 pm` | `6/6`/`0.295nm` | `+0.969` | `25.17 d` (Gaia); Zeeman cand + `5.38″` CPM |
| T2 (G) | `#7 TYC 419-1492-1` (`4376095418589661440`) | `11.28`/`6920K` | `0.704` | `65.4 pm` | `5/6`/`0.114nm` | `+0.935` | `RUWE=0.994`, `27` constant RVs, UV-quiet |
| T2 (G) | `#8 HD 22002` (`4641472445555209984`) | `8.12`/`6388K` | `0.840` | `63.8 pm` | `6/6`/`0.123nm` | `+0.954` | `5.413 d` Gaia+TESS 20s; `noAp <0.028 mmag`; `F6+A` refuted |
| T2 (S) | `#9 TYC 8689-785-1` (`5881039314775644160`) | `10.50`/`6599K` | `0.673` | `54.7 pm` | `5/6`/`0.099nm` | `+0.916` | `RUWE=0.990`, `19` constant RVs; `noAp <0.10 mmag` |

## Inferred

All nine show strong optical-UV lanthanide blanketing (`T_eff,NIR − T_eff,GSPPhot = +360 to +1,446 K`), weak Ca II/Fe I, and narrow REE forests incompatible with normal A/F, `Am`, `Ba`-binary, or rapid-rotator stars. On `#5 HD 279911`, Gaia DR4 (`N = 48`, 1f-over-2f `F = 267.0, p = 5.7×10⁻²⁵`) and TESS S59+S86 confirm `P_rot = 21.71 d` as the double-wave fundamental (`10.86 d` is `P/2`). On `#8 HD 22002`, `44` constant RVs (`0.77 km/s`), `RUWE = 0.985`, `NUV−G = 4.97`, and synthetic `F6+A` spectra (`r ≤ +0.11, EW_REE9 ≤ 0 pm`) refute Houk & Cowley's (1975) `F6+A` composite type. Broadened REE lines (`0.200–0.295 nm`) in slow rotators `#2` (`18.25 d`) and `#6` (`25.17 d`) mirror `24.5 kG` `HD 154708` (`0.453 nm`), flagging `~10–20 kG` Zeeman candidates.

## Confidence

High. **`0/64`** LOO controls (`max r = 0.273`, `max EW = 9.2 pm`; CP 95% `< 4.57%`) and **`0/290`** real (`267`, incl. `58` rapid rotators) plus synthetic (`23`) impostors pass (`< 1.03%`); `12/16` classic `roAp` benchmarks pass `EW_REE9 ≥ 20 pm`. TESS recovers `8/10` classic `roAp` benchmarks (`HD 101065` `SNR = 277.3`) with `0/45` control FPs (`< 6.44%`). Direct optical `[REE/Fe]` abundances await high-resolution follow-up.

## Left out

`TYC 3700-715-1` (`453935647574474624`) was downgraded as an `8116 K` Ap/δ Sct star (`r_XP = −0.814`). Eleven standard magnetic Ap candidates (`Δa ≥ +10 mmag`, no cool REE forest) and unconfirmed periods on three stars are withheld.

## Open questions

High-resolution optical spectroscopy (`R ≥ 40,000`) will measure `[Nd/Fe]`, `[Pr/Fe]`, `[Ce/Fe]`, `[Eu/Fe]`, and `⟨B⟩` (`~10–20 kG` predicted for `#2`, `#6`); TESS 20s GI observations of the six FFI-only stars will test for `roAp` pulsations.

## Reproduce

Run `python3 -I findings/code/gaia-dr4-nine-przybylski-star-analogs/reproduce.py` (Python 3 stdlib, offline) to verify the 5 Tier-1 peers, 4 Tier-2 cool REE-rich Ap stars, `HD 101065 = 128.83 pm` reconciliation, Clopper-Pearson bounds, and `ApChem` `M2` audit.

## Corrections

Initial submission (`2026-12-29`).
