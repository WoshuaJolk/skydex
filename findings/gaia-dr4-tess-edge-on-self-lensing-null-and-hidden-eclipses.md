---
id: gaia-dr4-tess-edge-on-self-lensing-null-and-hidden-eclipses
name: "Targeted TESS Self-Lensing Search Across 91 Edge-On Gaia DR4 Orbits (0/91 Pulses, 25.3% Hidden Eclipses)"
short_description: "Calibrated TESS self-lensing null across 91 edge-on Gaia DR4 orbits with 25.3% hidden eclipses and pixel blend vetoes"
claim: "A targeted Kruse & Agol (2014) matched-filter search across 91 edge-on (|cos i| <= 0.18) high-companion-mass Gaia DR4 binaries with TESS coverage of their predicted superior conjunctions (15 BhTwoBodyOrbit + 76 unflagged NssTwoBodyOrbit) finds 0/91 self-lensing pulses, exposes 23/91 (25.3%) hidden luminous eclipses led by unflagged Gaia DR4 5322402367464749440 (21-25% dips at dt = -0.06 to -0.51 d), refutes 25/91 flare, tidal, and off-target pixel blends including BhTwoBodyOrbit source 5962301023742207104 (93-105 arcsec off-target), and sets 95% CL upper limits of <7.34% per catalog edge-on non-EB star (<28.3% intrinsic transiting b <= 1) for >=10,000 ppm pulses via 200 real-light-curve injections."
claim_type: null-result
status: candidate
hunt: self-lensing-bh-tess
kind: binary/dark-companion
moving: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-29"
reported_to: "not yet"
uat:
  - "Compact objects"
  - "Gravitational microlensing"
  - "Astrometric binary stars"
  - "Stellar-mass black holes"
  - "Eclipsing binary stars"
viewer: figure
images:
  figure: "findings/assets/gaia-dr4-tess-edge-on-self-lensing-null-and-hidden-eclipses/figure.webp"
  figure_caption: "TESS superior-conjunction audit of 91 edge-on Gaia DR4 orbits: 0/91 self-lensing pulses, 23 hidden eclipses, and N=200 UL curves."
coords:
  ra_deg: 127.321070
  dec_deg: -50.780896
  epoch_mjd: 57936.0
identifiers:
  - "Gaia DR4 5322402367464749440"
  - "TIC 89859352"
  - "Gaia DR4 5962301023742207104"
  - "TIC 465603640"
  - "Gaia DR4 241511371175703552"
  - "TIC 456194776"
summary_rows:
  - label: "self-lensing detections"
    value: "0 / 91 covered orbits"
    dim: "15 BhTwoBodyOrbit + 76 unflagged NssTwoBodyOrbit (210 queued)"
  - label: "hidden luminous eclipses"
    value: "23 / 91 (25.3%)"
    dim: "22/76 (28.9%) unflagged NssTwoBodyOrbit + 1/15 BhTwoBodyOrbit"
  - label: "injection completeness"
    value: "60.0% at 10,000 ppm"
    dim: "N=200 real TESS LCs (CP95 43.3-75.1%); 62.5% unbiased edge check"
  - label: "95% CL upper limit (1%)"
    value: "<7.34% catalog / <28.3% b<=1"
    dim: "N=68 non-EB covered; posterior sum P(b<=1) = 17.67"
known_check:
  date: "2026-12-29"
  result: "Gaia DR4 5322402367464749440 (TIC 89859352) has zero prior art across VizieR paper tables, Zenodo, arXiv full text, AAVSO VSX, and existing Skydex entries. Gaia DR4 241511371175703552 (TIC 456194776; VSX VAR) is a known triply-eclipsing triple (Rappaport et al. 2026, arXiv:2605.20080; Shahaf et al. 2026 GAMS) validating our ephemeris (+0.29 sigma). BhTwoBodyOrbit M2 source 2154197991850898048 (TIC 359552389) matches known VSX eclipsing binary SERIV 91 (EA, P=3.439 d). Prior Skydex self-lensing-bh-tess overlap in our 91-star table is explicitly cited: gaia-dr4-tess-cycles57-competing-model-slb-audit (2641405849113242496), gaia-dr4-2325938753170457216-triple-syzygy-refutation (@AlchemistChaos; 2325938753170457216/TIC 77020410, M2), tess-gaia-dr4-double-self-lensing-candidates (@Belzedar94; TIC 52869343/5583084926455785728 classified M2 eclipse and TIC 63082902/668547707285277440 classified M3 artifact here), and gaia-dr4-bright-nss-tess-self-lensing-bh-null (@SinatrasC; 2241281133839154304/TIC 256514937 M2 and 674249224830802432/TIC 293321936 M3). Live SIMBAD TAP mirrors were globally unavailable; live VizieR CfA B/vsx/vsx and AAVSO VSX API confirmed zero EB entries on 5322402367464749440 and non-EB VSX classes on 3/22 NssTwoBodyOrbit M2 stars."
credit:
  observed_by: "ESA Gaia Mission (DR4 BhTwoBodyOrbit, NssTwoBodyOrbit, GaiaSource) and NASA TESS Mission (SPOC, TESS-SPOC, QLP)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
reproduce:
  command: "python3 -I findings/code/gaia-dr4-tess-edge-on-self-lensing-null-and-hidden-eclipses/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-tess-edge-on-self-lensing-null-and-hidden-eclipses/reproduce.py"
    - path: "findings/code/gaia-dr4-tess-edge-on-self-lensing-null-and-hidden-eclipses/data/edge_on_tess_audit.csv"
    - path: "findings/code/gaia-dr4-tess-edge-on-self-lensing-null-and-hidden-eclipses/data/injection_recovery_summary.json"
    - path: "findings/code/gaia-dr4-tess-edge-on-self-lensing-null-and-hidden-eclipses/data/checksums.json"
---

## Summary

We execute a targeted TESS (`SPOC`, `TESS-SPOC`, `QLP`) search for finite-source gravitational self-lensing pulses at the exact superior-conjunction epochs predicted by Gaia DR4 edge-on (`|cos i| <= 0.18`) compact-companion orbits. From the whole-sky Gaia DR4 archive (`126` `BhTwoBodyOrbit` systems and `18,171` bright `G < 14.5`, `P in [5, 1200] d`, `M2 >= 0.8 Msun` edge-on `NssTwoBodyOrbit` systems), we queued `210` prioritized orbits (`40` edge-on `BhTwoBodyOrbit` + `170` unflagged high-`M2` `NssTwoBodyOrbit`) and obtained verified TESS light curves covering predicted superior conjunction `t_SL +/- min(3 sigma_t, 5 d)` for `91` unique binaries (`15` `BhTwoBodyOrbit`, `76` unflagged `NssTwoBodyOrbit`). We find **zero** genuine self-lensing pulses (`0/91`), uncover **23/91 (25.3%)** hidden luminous eclipses, refute **25/91 (27.5%)** flare, tidal, and off-target pixel blends, and derive calibrated injection-recovery upper limits across both catalog-star and posterior-weighted transiting (`b <= 1`) denominators.

## Ephemeris Verification & Hidden Luminous Eclipses (`M2`)

We verified the Gaia DR4 orbital convention directly against raw `RvsEpochParametersSingle` transits of `Gaia-BH12` and `Gaia-BH2`: `t_periastron` is referenced to `J2017.5` (`BTJD 936.875`), and `arg_periastron` is the primary's `omega_1`, placing superior conjunction (dark companion in front of the luminous star) at true anomaly `nu_SL = pi/2 - omega_1`.

Across the `76` bright edge-on `NssTwoBodyOrbit` binaries absent from Gaia `VariEclipsingBinary` and AAVSO VSX eclipsing-binary (`EA/EB/EW`) classes, **22/76 (28.9%)** exhibit clear luminous stellar eclipses in TESS (`depth = 1,866-140,423 ppm` matched-filter, `SNR = 6.1-183.8`); three of these `22` appear in live VSX only under non-EB variability classes (`241511371175703552` `VAR`, `4073169274960338816` `ROT`, `3016970846175496064` `VAR:`), while `19/22` are completely absent from VSX. The sharpest unflagged discovery, `Gaia DR4 5322402367464749440` (`TIC 89859352`, `AstroSpectroSB1`, `G = 13.82`, `P = 53.752 d`, `M2 = 1.29 Msun`), produces `21-25%` eclipses (`SNR = 183.8`) across all three TESS-covered superior conjunctions (`k = 25, 38, 52`) at `dt = -0.511, -0.226, -0.060 d` (`-0.10` to `-0.012 sigma`), validating our ephemeris convention directly in TESS. We also recover the known triple `Gaia DR4 241511371175703552` (`TIC 456194776`, Rappaport et al. 2026) at `dt = +2.432 d` (`+0.29 sigma`). Among pure astrometric `Orbital` solutions, correcting `tentative_parallax_bias` shifts companion masses downward by a median `-0.276 Msun` across the `18,171`-star parent edge-on sample (`-0.088 Msun` across the `42` TESS-covered `Orbital` stars).

## Pixel-Level Refutations of Positive Triggers & Blend Traps (`M3`)

All `24` non-eclipsing positive pulse triggers (`SNR >= 5.0`) underwent `TESScut` 9x9 pixel difference-image localization, multi-epoch conjunction repeatability, symmetric Kruse & Agol (2014) vs asymmetric FRED `Delta BIC`, and raw Gaia DR4 `EpochPhotometry` (OBMT `2228-2243` bit-12 masked) and RVS checks. Every trigger failed:

- `Gaia DR4 2641405849113242496` (`BhTwoBodyOrbit`, `confidence_level=3`): symmetric `2,253 ppm`, `2.0 hr` bump (`SNR = 9.0`) is `2.24 px (47")` off-target in Sector 42 raw pixels (`+41 ppm` in target 3x3 aperture) and absent at `k = 23` and in flat Gaia `EpochPhotometry` (`0.79 mmag` MAD).
- `Gaia DR4 197509195004931968` (`AstroSpectroSB1`, `M2 = 0.95 Msun`): on-target `+16,104 ppm` pre-downlink spike (`SNR = 15.3`) exceeds its physical `2 R_E^2 / R_*^2` ceiling (`1,491 ppm`) by `10.8x` and fails to repeat at `k = 63` and `k = 74`.
- `Gaia-BH4` (`6081751760764752640`): `SNR = 27.3` trigger arises from continuous tidal ellipsoidal modulation (`71.6 mmag` peak-to-peak in Gaia `EpochPhotometry`).
- **Critical pixel-blend reclassification:** `Gaia DR4 5962301023742207104` (`BhTwoBodyOrbit`, `confidence_level=3`, `M2 = 5.19 Msun`) initially showed an `~8%` QLP dip near `t_SL`, but `TESScut` 9x9 difference imaging across Sectors 12, 39, and 93 proves the dipping source sits `4.44-5.02 px (93-105")` off-target at border pixel `(4, 0)` while the target pixel brightened (`+8.3 e-/s`, `SNR = -9.31`). Reclassifying it from `M2` to `M3` reduces `BhTwoBodyOrbit` luminous eclipses to `1/15` (`2154197991850898048` / known VSX EB `SERIV 91`).

## Calibrated Injection-Recovery Bounds (`M4`)

We injected `N = 200` exact Kruse & Agol (2014) pulses across `100-10,000 ppm` and `2-24 hr` into real pre-detrended TESS light curves (`median amp_rec / amp_inj = 0.945-0.964`, confirming no detrending self-subtraction), plus an `N = 80` stress test with uniform segment-edge placement and realistic `sigma_t = 2.0 d`:

| Injected Amplitude | Main `N=200` Completeness (CP95%) | Edge+`sigma_t` Check (`N=80`) | 95% CL UL / Catalog Star (`N=68` non-EB) | 95% CL Intrinsic `b <= 1` UL (`sum P = 17.67`) |
|---:|---:|---:|---:|---:|
| `1,000 ppm` | `2.5% [0.1-13.2%]` | — | — | — |
| `3,000 ppm` | `25.0% [12.7-41.2%]` | `20.0% [9.1-35.6%]` | `< 17.6%` (`N_eff = 17.0`) | `< 67.8%` |
| `10,000 ppm` | `60.0% [43.3-75.1%]` | `62.5% [45.8-77.3%]` | **`< 7.34%`** (`N_eff = 40.8`) | **`< 28.3%`** (`< 44.0%` quiet `M4`) |

## Confidence & Limitations

Integrating Gaia DR4 inclination posteriors (`i +/- sigma_i`) over `5,000-50,000` Monte Carlo draws reveals that only `sum P(b <= 1) = 17.67` of the `68` non-EB covered orbits (`10.59` of `43` quiet `M4`) genuinely cross `b <= 1`, so the catalog-level `< 7.34%` limit weakens to `< 28.3%` for intrinsically transiting binaries. Furthermore, Monte Carlo propagation of both inclination and conjunction timing kills all four apparent single-star `UL_5sig < pred_central` exclusions (including `Gaia DR4 6472776922099990272`, whose `t_SL = 1652.60 +/- 2.85 BTJD` precedes Sector 13 by `4.77 d`, yielding `P_joint = 2.49%`). Extending TESS baseline coverage into Cycles 8-10 and narrowing Gaia DR4 inclination uncertainties with RV/astrometric follow-up will push intrinsic transiting limits below `10%`.

## Reproduce

Run `python3 -I findings/code/gaia-dr4-tess-edge-on-self-lensing-null-and-hidden-eclipses/reproduce.py` (pure Python 3 stdlib, offline) to verify frozen checksums, `91`-orbit verdict counts, `N = 200` injection completeness, and catalog-star and intrinsic `b <= 1` 95% CL upper limits.

## Corrections

- 2026-12-29: Initial submission.
