---
id: gaia-dr4-rvs-bit23-hidden-binaries-and-compact-null
name: "Whole-Sky Gaia DR4 rv_invalid_reason Bit-23 (8388608) Sweep: Two Hidden Non-Compact Binaries and a Calibrated Compact-Companion Null"
batch_count: 2
short_description: "Gaia DR4 bit-23 sweep finds a 2.9768 d eclipsing triple/quad, a 2500-3500 d giant binary, and zero compact companions"
claim: "A whole-sky audit of all 10,895 bright (G < 14.2) Gaia DR4 stars with rv_invalid_reason bit-23 (8388608, excessive epoch-to-epoch RV scatter) streams 847 uncatalogued targets plus 35 raw GoldenSample RVS flag-bypass stars (calibrated at 0/60 negative-control FPR, 95% Clopper-Pearson CI [0, 0.060], and 70/80 = 87.5% exact Keplerian recovery). Zero proven dark/compact companions survive multi-mission vetting, while two genuinely novel non-compact systems are uncovered: Gaia DR4 4521370660165991808 (refitted P = 2.976849 d equal-depth luminous eclipsing binary across TESS QLP S14/40/54/80 with S14-S80 primary O-C RMS = 2.9 min, aligning 20/27 faint Gaia DR4 G eclipses and locking 83 Gaia epoch RVs with zero free timing parameters at |K_tr| = 55.26 km/s, F = 118.18, p = 1.70e-17, plus RUWE = 3.14 and 6 high-SNR achromatic +0.07-0.08 mag out-of-eclipse Gaia dips indicating an outer tertiary or 2+2 quadruple) and Gaia DR4 4054396557024651392 (long-period P = 2500-3500 d astrometric+RV bright-giant binary with blind EpochAstrometry F = 455.9, p = 4.7e-27)."
claim_type: new discovery
status: candidate
kind: binary-star
hunt: ellipsoidal-compact-companions
moving: false
known_host: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-29"
reported_to: "not yet"
uat:
  - "Spectroscopic binary stars"
  - "Eclipsing binary stars"
  - "Astrometric binary stars"
  - "Trinary stars"
credit:
  observed_by: "ESA Gaia Mission (DR4 GaiaSource, RvsEpochParametersSingle, RvsEpochSpectrumGoldenSample, EpochPhotometry, EpochAstrometry) and NASA TESS Mission (QLP/FFI)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and automated verification; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and automated verification; not human peer-reviewed)"
data:
  survey: "ESA Gaia DR4, NASA TESS, and ZTF"
  release: "Gaia DR4 all-sky & GoldenSample epoch tables, TESS QLP/FFI Sectors 6–92, and ZTF DR22–24"
  usage_rules: "Public archival data (ESA Gaia Archive, NASA MAST, IPAC IRSA); all derived proof tables and figures freely redistributable."
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: dss2
  figure: "findings/assets/gaia-dr4-rvs-bit23-hidden-binaries-and-compact-null/figure.webp"
  figure_caption: "Joint TESS+Gaia ephemeris (P=2.97685 d) & RV lock for TIC 1812822184, 6 out-of-eclipse dips, and bit-23 compact-companion null."
coords:
  ra_deg: 286.694355
  dec_deg: 23.156734
  epoch_mjd: null
identifiers:
  - "Gaia DR4 4521370660165991808"
  - "TIC 1812822184"
  - "Gaia DR4 4054396557024651392"
  - "TIC 163984603"
summary_rows:
  - label: "Whole-sky bit-23 census"
    value: "10,895 stars (G < 14.2) · 5,815 clean · 847 + 35 streamed"
    dim: "10,356 exact = 8388608 · 539 composite · 0 proven compact companions survive"
  - label: "Novel eclipsing multiple"
    value: "Gaia DR4 4521370660165991808 · P = 2.976849 d"
    dim: "TESS→RV 0-param |K_tr| = 55.26 km/s, F = 118.18 (p = 1.7e-17) · 6 OOT Gaia dips · RUWE = 3.14"
  - label: "Novel 3D giant binary"
    value: "Gaia DR4 4054396557024651392 · P = 2500–3500 d (<0.75 cyc)"
    dim: "Blind EpochAstrometry F = 455.9 (p = 4.7e-27) · a0 = 1.06–1.46 mas · non-compact"
  - label: "Calibration"
    value: "FPR = 0/60 (95% CI [0, 0.060]) · 70/80 (87.5%) exact recovery"
    dim: "OBMT bit-12 dropped = 0 on all leads · dual parallax-bias masses reported"
known_check:
  date: "2026-12-29"
  sources:
    - "Live CfA Sesame SIMBAD (0 entries for both targets)"
    - "Gaia DR3 NSS (I/357), Gaia DR4 NSS, VariEclipsingBinary, VariShortTimescale, Marquart+2026"
    - "AAVSO VSX, Prsa+2022 TESS EBs, ASAS-SN, SB9, APOGEE/GALAH/LAMOST/RAVE"
    - "Live CfA VizieR, Zenodo, arXiv, OpenAlex, and live Skydex"
  result: "Live CfA Sesame SIMBAD, VizieR, AAVSO VSX, Prsa+2022, SB9, Gaia DR3/DR4 NSS, Gaia DR4 VariEclipsingBinary, Zenodo, arXiv, and Skydex contain zero prior orbital or eclipsing-binary solutions for either target. In Gaia DR4 variability tables, 4521370660165991808 carries an automated VariClassifierResult ECL flag (prob = 0.992) and a VariShortTimescale harmonic alias at f = 2.01556 d^-1 (P/6 = 0.4961 d, amp = 0.083 mag), with no orbital period or eclipsing-binary solution; 4054396557024651392 has zero prior entries. Two other strong recoveries—4058919643007277696 (Gaia DR3 I/357/tbosb1 SB1) and 5968460483517236736 (Gaia DR4 VariEclipsingBinary)—were excluded as prior art."
reproduce:
  command: "python3 -I findings/code/gaia-dr4-rvs-bit23-hidden-binaries-and-compact-null/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-rvs-bit23-hidden-binaries-and-compact-null/reproduce.py"
      label: "Offline Python 3 stdlib verifier (SHA-256 checks, TESS→Gaia RV F-test, Clopper-Pearson bound, dual parallax check)"
    - path: "findings/code/gaia-dr4-rvs-bit23-hidden-binaries-and-compact-null/novel_bit23_binaries.csv"
      label: "Frozen orbital, astrometric, eclipse, and dual-parallax summary table for the two novel binaries"
    - path: "findings/code/gaia-dr4-rvs-bit23-hidden-binaries-and-compact-null/gaia_dr4_epoch_rv_c2.csv"
      label: "Frozen Gaia DR4 RvsEpochParametersSingle measurements (N = 83 and N = 16)"
    - path: "findings/code/gaia-dr4-rvs-bit23-hidden-binaries-and-compact-null/manifest.json"
      label: "SHA-256 digests, whole-sky bit-23 census, and null/injection calibration metrics"
---

## What was found

Gaia DR4 discards the combined radial velocity (`rv_invalid_reason & 8388608 != 0`, bit-23) for `10,895` bright stars (`G < 14.2`: `10,356` exact `8388608`, `539` composite including `256` bit-20+23 combinations) where epoch-to-epoch RV scatter is excessive, leaving `rv_nb_transits = NULL` in `GaiaSource` even though `100%` retain per-epoch products (`5,642` with GoldenSample raw epoch spectra). After excluding `NssTwoBodyOrbit`, `NssNonLinearSpectro`, VSX, SIMBAD binaries/pulsators, and published lists, `5,815` clean targets remain.

Streaming `847` stratified targets (`24,427` epoch RVs) plus `35` raw-RVS flag-bypass stars through a calibrated Keplerian pipeline (`0/60` matched negative-control FPR, `95%` Clopper-Pearson CI `[0, 0.060]`; `74/80` detected and `70/80 = 87.5%` exact recovery on synthetic orbits) and auditing every surviving lead against `EpochPhotometry` (OBMT bit-12 masked), `EpochAstrometry`, TESS, ZTF, scan-angle correlation, and `15″` crowding yields **zero proven dark/compact companions** and **two genuinely novel non-compact stellar binaries**:

1. **`Gaia DR4 4521370660165991808` (`TIC 1812822184`)** — An uncatalogued detached equal-depth eclipsing binary (`G = 13.25`, `T_eff = 6,219 K`) inside a hierarchical triple or possible `2+2` quadruple. Refitting TESS QLP Sectors `14/40/54/80` (`N = 19,866`) primary eclipse mid-times yields a clean linear ephemeris **`P = 2.976849 d`, `T_pri = 2460485.393950 BJD_TDB`** with S14–S80 primary `O − C` `RMS = 2.9 min` (no large non-linear TESS ETVs; joint Gaia+TESS primary+secondary fits span `2.97685–2.97689 d`). Transferred blindly to Gaia DR4 (`2014–2019`) with zero free timing parameters, `20/27` faint (`ΔG > 0.045 mag`) OBMT-masked Gaia DR4 `G` epochs (`N = 200`, `bit12 = 0`) snap directly into primary (`13`) and secondary (`7`) eclipses, and the `83` Gaia DR4 epoch RVs lock at **`|K_tr| = 55.26 km/s`, `F = 118.18`, `p = 1.70×10⁻¹⁷`** (`Δφ = −0.010 cyc`). Elevated `RUWE = 3.14` (`EpochAstrometry` 5-param `χ²_ν = 95.2`, accel `p = 0.008`) confirms an outer companion. Moreover, **six high-SNR (`486–3,116`) achromatic `+0.070 to +0.084 mag` out-of-eclipse dips** occur simultaneously in Gaia `G`, `BP`, and `RP` (`JD 2457014.85/93, 2457304.01, 2457770.20, 2457931.70, 2458306.73`), plus a double-depth **`+0.168 mag` (`G/BP/RP`) eclipse at `JD 2457767.53` (`φ ≈ 0.00`)**—evidence for either tertiary eclipses or a second eclipsing pair (`2+2` quadruple).
2. **`Gaia DR4 4054396557024651392` (`TIC 163984603`)** — An uncatalogued long-period coupled astrometric + spectroscopic binary around a reddened Galactic-plane yellow bright giant/supergiant (`G = 13.38`, `A_G = 5.16`, `T_eff = 6,181 K`, `log g = 1.91`, `M_G = −3.92` raw / `−3.62` parallax-bias-corrected at `bias = −0.0549 mas`). Blind `EpochAstrometry` (`N = 40`) peaks #1 at `P = 2,545.9 d` (`F = 455.93`, `p = 4.66×10⁻²⁷`, L1O min `F = 196.6`, DR3→DR4 `RUWE 1.04 → 2.56`). Coupled 3D RV+astrometry fits favor `P = 2,500–3,500 d` (`<0.75` cycles observed; `a_0 = 1.06–1.46 mas`, `i = 33–42°`, `M_2 = 1.4–2.3 M_☉`). Because a normal `1.5–3.0 M_☉` A/B star contributes `<3%` flux beside an `L ~ 2,500 L_☉` primary, a compact companion is not established.

## Measured

| Gaia DR4 ID | `G` / `RUWE` | `P` (`d`) | `K_1` (`km/s`) | `ϖ` raw / corr (`mas`) | Key Verification Metric | Companion Nature |
|---|---:|---:|---:|---:|---|---|
| `4521370660165991808` | `13.25` / `3.14` | `2.976849` | `56.9` (`55.26` 0-param) | `0.441` / `0.495` | `TESS→RV F = 118.18 (p = 1.7e-17)` · `20/27` Gaia ecl. | Luminous EB + outer tertiary / `2+2` quad? |
| `4054396557024651392` | `13.38` / `2.56` | `2500–3500` | `5.9–7.2` | `0.374` / `0.429` | Blind `EpochAstrometry F = 455.9 (p = 4.7e-27)` | Unproven (normal A/B MS allowed) |

## Confidence & Left out

**Confidence:** High for the binarity of both systems and for the calibrated `0`-compact-companion null across the `882` streamed bit-23 stars (`bit12 = 0` on all leads, clean scan-angle tests). High-cadence multi-season photometry of `4521370660165991808` is warranted to determine whether its six achromatic out-of-eclipse Gaia dips belong to a second eclipsing pair (`2+2` quadruple) or outer-orbit tertiary eclipses; orbit closure for `4054396557024651392` requires continued RV/astrometric monitoring beyond `2,500 d`.

**Left out:** Five additional bit-23 recoveries were excluded after vetting: `4058919643007277696` (known Gaia DR3 NSS SB1 `I/357/tbosb1`, `P = 163.2 d`, independently recovered from `0` valid DR4 RVs via raw Ca II CCF plus a new blind DR4 astrometric detection `F = 12.82, p = 1.6e-6`), `5968460483517236736` (known Gaia DR4 `VariEclipsingBinary`, `P = 8.598 d`), `1869596313321086336` (`7.96 d` inner binary inside a known Marquart `71.9 mas` pair), `2938185825825651200` (vetoed `0.74″` comoving RVS blend `ipd_frac_multi_peak = 61`), and `5545165416116158592` (luminous SB2 `Δχ² = 69.6`).

## Reproduce

Run `python3 -I findings/code/gaia-dr4-rvs-bit23-hidden-binaries-and-compact-null/reproduce.py` (Python 3 stdlib only, offline) to verify the frozen proof tables, recompute the refitted zero-free-timing TESS→Gaia RV F-test (`|K_tr| = 55.26 km/s, F = 118.18`) for `4521370660165991808`, and assert calibration bounds.

## Corrections

None yet (initial submission `2026-12-29`).
