---
id: wallaby-non5044-peak-centric-3d-dark-hi-audit
name: "Moment-0 Peak-Centric 3D Audit of 820 ASKAP WALLABY Cubes: Isolated Dark-Halo Null & J130810+044441 SW Starless HI Cloud"
short_description: "820-cube WALLABY 3D audit: 0/40 isolated dark halos, 15.1% NaN-plane rate, and J130810+044441 SW starless cloud"
claim: "A moment-0 peak-centric raw 3D CADC FITS cube audit across 100% (818/818) of deduplicated 30-arcsec non-NGC 5044 ASKAP WALLABY cubes plus 2 NGC 5044 controls (820 cubes, 1,386 peaks, 783 passing 3D gates, 0/820 negative-cube inversion false positives) establishes: (1) a 15.1% (124/820) archive-wide NaN-spectral-plane rate and 20.6% (169/820) multi-peak cube rate; (2) a calibrated isolated (>=150 kpc) starless dark-halo null of 0/40 in DESI LS-DR10 (95% CL <7.22% exact binomial, <7.49% Poisson), plus 3 newly characterized uncataloged isolated diffuse LSB hosts (mu_0,g0 = 22.79-23.52) and 1 cautionary Hydra TR1-only lead (J103530-282232); and (3) 3D confirmation of the detached two-lobe starless SW HI cloud of WALLABY J130810+044441 (26.0% of cube flux, log M_HI = 8.939; peak p3 at 197.033887 deg, +4.714861 deg, 57.7 kpc SW of WISEA J130811.80+044505.3, SNR_30 = 8.95, Blue/Red 6.38/5.49 sigma, mirror = 2.551, mu_g0,3sig = 27.87, raw-frame mu_0,50% = 25.50 for r_e = 1.5 kpc, M_HI/L_g0 > 14.7 p3 core / > 21.6 extended SW footprint)."
claim_type: null-result
hunt: hi-dark-galaxies
kind: hi-dark-galaxy-audit
status: confirmed
moving: false
coords:
  ra_deg: 197.033887
  dec_deg: 4.714861
identifiers:
  - "WALLABY J130810+044441_p3"
  - "WALLABY J103530-282232"
  - "WALLABY J104252-252014"
  - "WALLABY J101859-271349"
  - "WALLABY J130739+075909"
discovered_date: "2026-12-30"
discoverer: "@SinatrasC, with Paradigma Discovery Well"
uat:
  - "H I line emission"
  - "Neutral hydrogen clouds"
  - "Galaxy dark matter halos"
  - "Low surface brightness galaxies"
  - "Tidal tails"
reported_to: "not yet"
credit:
  observed_by: "ASKAP WALLABY Pilot DR1 & PDR2 (CADC 3D HI cubes), DESI Legacy Imaging Surveys DR10, Pan-STARRS1 DR2, SDSS DR18, 6dFGS, NVSS, SUMSS, VLASS, FIRST"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
data:
  survey: "ASKAP WALLABY Pilot DR1 & PDR2 (CADC), DESI Legacy Imaging Surveys DR10"
  release: "CADC public WALLABY 3D FITS cubes (Hydra TR1/TR2, NGC 4636 TR1, Norma TR1, NGC 4808 TR1, Vela TR1, NGC 5044 controls), DESI LS-DR10, PS1 DR2, SDSS DR18, NVSS/SUMSS/VLASS/FIRST"
  usage_rules: "Public archival astronomical survey data; compact frozen 820-cube, 75-peak, and injection-calibration tables and pure-stdlib verification script attached."
viewer: figure
images:
  figure: "findings/assets/wallaby-non5044-peak-centric-3d-dark-hi-audit/figure.webp"
  figure_caption: "J130810+044441 SW starless HI cloud (LS-DR10 + spectrum), raw-frame exponential-dwarf injection curves, and 820-cube WALLABY audit funnel."
summary_rows:
  - label: "Cubes audited (raw 3D)"
    value: "820 / 820 (100% non-5044 + 2 ctrls)"
    dim: "124/820 (15.1%) NaN planes · 169/820 (20.6%) multi-peak · 0/820 neg-inv FPs"
  - label: "Isolated dark-halo null"
    value: "0 / 40 in LS-DR10"
    dim: "95% CL < 7.22% exact binomial (< 7.49% Poisson) at >= 150 kpc"
  - label: "J130810+044441 SW cloud"
    value: "8.95σ (26.0% flux, log M_HI = 8.94)"
    dim: "p3: 57.7 kpc SW of WISEA host · B/R 6.38/5.49σ · μ_g0,3σ = 27.87"
  - label: "SW cloud M_HI / L_g0"
    value: "> 14.7 (p3) / > 21.6 (ext. SW)"
    dim: "Raw-frame μ_0,50% = 25.50 (1.5 kpc) / 26.73 (3.0 kpc) · NVSS 0 mJy < 90\""
reproduce:
  command: "python3 -I findings/code/wallaby-non5044-peak-centric-3d-dark-hi-audit/reproduce.py"
  files:
    - path: findings/code/wallaby-non5044-peak-centric-3d-dark-hi-audit/reproduce.py
      label: Pure-stdlib offline verification and metric recomputation script
    - path: findings/code/wallaby-non5044-peak-centric-3d-dark-hi-audit/wallaby_820_cubes_summary.csv
      label: 820-cube raw 3D audit, NaN-plane, multi-peak, and null-control ledger
    - path: findings/code/wallaby-non5044-peak-centric-3d-dark-hi-audit/wallaby_75_vetted_peaks.csv
      label: 75 re-localized peaks vetted on native 0.262 arcsec/px LS-DR10 cutouts
    - path: findings/code/wallaby-non5044-peak-centric-3d-dark-hi-audit/finalists_and_controls_metrics.json
      label: J130810+044441 SW cloud budget, injection recovery curves, 2D LSB fits, and prior-art audit
    - path: findings/code/wallaby-non5044-peak-centric-3d-dark-hi-audit/checksums.json
      label: Sealed artifact integrity manifest
  repo: null
  data_inputs: "Public CADC ASKAP WALLABY Pilot DR1 & PDR2 3D HI FITS cubes (820 cubes), DESI LS-DR10 native 0.262 arcsec/px g/r cutouts, Pan-STARRS1 DR2, SDSS DR18, 6dFGS, HECATE v1.1, 2MRS, HyperLEDA, NED, SIMBAD, NVSS, SUMSS, VLASS, FIRST."
known_check:
  date: "2026-12-30"
  sources:
    - "All 14 prior Skydex hi-dark-galaxies findings and follow-ups (including tyche-2026-wallaby-lsdr10-isolated-hi-dark-galaxies, gas-lies-on-galaxies, wallaby-four-isolated-hi-dark-halos, j132506-channel-validity, wallaby-5044-independent-checks)"
    - "Live Harvard SIMBAD TAP (3' cone on p3, p2, and catalog centroid)"
    - "Live NED TAP (2.5' cone) and live SDSS DR18 SkyServer PhotoObj/Photoz/SpecObj"
    - "SGA-2020, HECATE v1.1, 2MRS, HyperLEDA PGC, 6dFGS, SMUDGes, Tanoglidis+21, ALFALFA, Kwon+25, OpenAlex, arXiv"
  result: "0/40 isolated starless halos confirmed across 5 non-NGC 5044 fields. WALLABY J130810+044441 was previously listed in tyche-2026-wallaby-lsdr10-isolated-hi-dark-galaxies; its gas-lies-on-galaxies follow-up (and ALFALFA AGC 232839 / Perron-Cormier et al. 2025) linked the NE primary peak to WISEA J130811.80+044505.3 (LEDA 1272741, z=0.01945) while leaving a ~23% SW HI patch unexplained. Our 3D decomposition confirms that detached SW cloud (p3 at 197.033887, +4.714861; 111\" SW of catalog centroid, 142.7\" SW of host). Live SIMBAD shows 0 objects within 111\" of p3. Live NED reports an unrelated faint red background galaxy WISEA J130808.77+044303.2 at 13.8\" NE (g=22.00, r=20.88, SDSS DR18 z_phot = 0.482 +/- 0.120, outside the 10\" aperture) and 0 velocity-matched hosts within 2.5'. The 3 isolated diffuse LSB hosts (J104252-252014, J101859-271349, J130739+075909) have 0 hits in SMUDGes, Tanoglidis+21, ALFALFA, Kwon+25, OpenAlex, and arXiv."
---

## What is claimed

We audit **100% (`818/818`)** of deduplicated `30"` ASKAP WALLABY public 3D HI cubes outside NGC 5044 (`Hydra_TR2`: 272; unique `Hydra_TR1`: 29; `NGC_4636_TR1`: 147; `Norma_TR1`: 144; `NGC_4808_TR1`: 117; `Vela_TR1`: 109) plus two NGC 5044 controls (`J132506-212109`, `J131854-183512`; **820 cubes**) on raw unmasked CADC FITS cubes. Rather than vetting catalog centroids—which can fall in empty sky between merged pairs—we decompose every cube into distinct `30"` moment-0 peaks (`>=36"` separation) after dropping `<50%`-finite NaN spectral planes.

1. **Zero confirmed isolated (`>=150 kpc`) starless dark halos (`0/40` in LS-DR10, 95% CL `<7.22%` exact binomial / `<7.49%` Poisson):** Across `1,386` peaks (`783` passing 3D gates; `0/820` negative-cube inversion FPs), all `40/40` isolated, optically-uncataloged LS-DR10 peaks host real galaxies (including `WALLABY J103858-300500`, visually a close interacting pair matching Westmeier's comment).
2. **Confirmation of the detached starless SW HI cloud of `WALLABY J130810+044441` (`NGC_4808_TR1`):** Prior work (`tyche-2026-wallaby-lsdr10-isolated-hi-dark-galaxies`, `gas-lies-on-galaxies`; ALFALFA `AGC 232839`; Perron-Cormier et al. 2025) linked the primary NE peak to `WISEA J130811.80+044505.3` (`LEDA 1272741`, `z = 0.01945`) while leaving a weaker SW patch unexplained. Our 3D decomposition resolves **`26.0%`** (`0.531/2.037 Jy km/s`, `log M_HI = 8.939` at `83.4 Mpc`) into a two-lobe starless SW cloud peaking at `p3` (`197.033887 deg, +4.714861 deg`, `142.7"` = `57.7 kpc` SW, `dv = -26.0 km/s`), verified at `8.95 sigma` (`Blue 6.38`, `Red 5.49`, mirror `2.551`, `W50 = 20.3 km/s`, `FWHM = 33.9"` vs `30.1"` beam) with zero LS-DR10 light (`SNR_g10 = -0.84`, `SNR_r10 = +0.68`, `mu_g0,3sig(10") = 27.87`; raw-frame `mu_0,50% = 25.50` / `26.73` for `r_e = 1.5 / 3.0 kpc`). Aperture-matched `M_HI/L_g0` lower limits are **`> 14.7`** (`3 sigma`) / **`> 13.2`** (`50%`, `1.5 kpc`) for `p3` (`log M_HI = 8.293`), **`> 21.6`** across the `8,316 arcsec^2` (`r_eq = 51.4"`) SW footprint (`SNR_g = -0.57`, `g_0 > 20.71`), and `> 65.1` for a compact (`r <= 10"`) host of the full SW cloud.
3. **Archive-wide rates:** **`124/820` (`15.1%`)** cubes have `<50%`-finite NaN spectral planes (generalizing `j132506-channel-validity`), and **`169/820` (`20.6%`)** have `>=2` HI peaks (`202` detached secondary peaks).

## Data and method

Channels with `<50%` finite pixels are dropped before computing off-line MAD RMS, unmasked moment-0 `SNR_mom0_30`, blue/red velocity half-split (`min_split`), and positive/negative mirror ratio (`SNR_mom0_30 >= 6.0`, `min_split >= 3.0`, `mirror > 1.3`). Passing `-cube.fits` yields **`0/820` (`0.00%`)** FPs; displaced off-line slabs trigger **`2/820` (`0.24%`)** cubes (`J103124-295706`; `J103539-284606`, an unmasked host wing inside its SoFiA mask).

Blind controls confirm sensitivity and rejection: `J132506-212109` recovers `8/22` NaN planes, `rms_3D = 1.80 mJy`, `0.583 Jy km/s` (`box_SNR = 9.17`), and `mu_g,3sig = 27.91`; merged-pair `J123905-022950` (`cat_frac = 0.184`) and partial-disk `J131854-183512` are rejected; and detached-peak decomposition blindly recovers both starless polar-ring HI lobes of `NGC 4632` (`J124232-000459`, `22.18` and `13.76 sigma`, `mu_g0 > 27.57`; Deg et al. 2023). All `75` dark, compact-group, detached, and control peaks (`72/72` LS-DR10-covered) were vetted on native `0.262"/px` LS-DR10 `g, r` cutouts with 36-aperture sky noise, Schlafly & Finkbeiner (2011) extinction, PS1, `5.5'` NVSS/SUMSS/VLASS/FIRST vetoes, live SIMBAD/NED/SDSS/6dFGS queries, and 24-trial raw-frame exponential-dwarf injections (`mu_0,g = 24.5-28.5`, `r_e = 1.5, 3.0 kpc`).

## Measurements and key targets

| Target | Field | `SNR_30` | `B/R` | `v` (`W50`) | `log M_HI` | `mu_g0,3s` (`mu_50%`) | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| `J130810+044441_p3` | NGC 4808 | 8.95 | 6.38/5.49 | 5822 (20.3) | 8.29 (8.94 SW) | 27.87 (25.50) | **Starless SW cloud** (`57.7 kpc` SW; `M_HI/L_g0 > 14.7` / `> 21.6` ext.) |
| `J103530-282232_p1` | Hydra TR1 | 6.25 | 3.37/5.12 | 3547 (8.0) | 7.65 | 27.95 (26.39) | **Cautionary TR1-only** (no TR2; 2 ch; `+4.74s` r-rim; `168.8 mJy` NVSS) |
| `J103858-300500_p1` | Hydra TR2 | 6.15 | 4.20/4.72 | 3767 (28.1) | 8.04 | 27.33 (25.17) | **Refuted pair** (`~12"` NE galaxy; matches Westmeier comment) |
| `J104252-252014_p1` | Hydra TR2 | 8.67 | 8.48/6.48 | 6359 (77.4) | 8.82 | 28.01 (25.00) | **Isolated LSB disk** (`r_e=4.33 kpc`, `mu_0,g0=23.52`, `M_HI/L_g0=1.15`) |
| `J101859-271349_p1` | Hydra TR2 | 17.81 | 14.39/14.27 | 2592 (35.8) | 8.30 | 27.68 (25.96) | **Isolated LSB dwarf** (`r_e=1.79 kpc`, `mu_0,g0=23.35`, `M_HI/L_g0=1.33`) |
| `J130739+075909_p1` | NGC 4808 | 7.36 | 4.74/8.08 | 6038 (81.3) | 8.78 | 27.98 (25.57) | **Isolated LSB disk** (`r_e=2.71 kpc`, `mu_0,g0=22.79`, `M_HI/L_g0=1.08`) |

## Confidence and limitations

(1) `J130810+044441_p3` lies `57.7 kpc` (`dv = -26 km/s`) from `WISEA J130811.80+044505.3`, favoring starless tidal/accretion debris or a dark satellite over an isolated RELHIC; lobe `p2` is also starless (`SNR_g10 = -1.45`). Continuum is radio-quiet (`0.0 mJy` NVSS `<90"`; `13.5 mJy` `NVSS 130756+044000` at `4.12'`; `7.19 mJy` VLASS; `11.84 mJy` FIRST). Live SIMBAD (`0` hits `<111"`), NED (`2.5'`), and SDSS DR18 (`3'`) find `0` velocity-matched hosts; nearest NED object `WISEA J130808.77+044303.2` (`13.8"` NE, outside the `10"` aperture) is a background red galaxy (`g = 22.00`, `r = 20.88`, SDSS `z_phot = 0.482 +/- 0.120`). NOIRLab DESI DR1 TAP timed out. (2) `Norma_TR1` and `Vela_TR1` (`2` detached peaks) lie outside LS-DR10, and `1` detached Hydra peak hits a chip gap. (3) The three isolated LSB hosts fall brighter than classical UDG (`mu_0,g0 < 24.0`).

## Reproduce

```bash
python3 -I findings/code/wallaby-non5044-peak-centric-3d-dark-hi-audit/reproduce.py
```

Offline pure-stdlib verifier checking sealed digests, figure hygiene, and all 820-cube, 75-peak, null-control, and `J130810+044441` SW cloud numbers.

## Corrections

Initial submission (2026-12-30).
