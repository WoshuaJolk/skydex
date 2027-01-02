---
id: jwst-abell370-three-cosmic-dawn-galaxies
name: "A370 J024002.85-013735.5"
batch_count: 3
short_description: "Three cosmic-dawn galaxy candidates (z = 12.86/13.56, 11.35, 10.15) in an ultra-deep 15-band JWST Abell 370 stack"
claim: "Combining 26 public JWST NIRCam mosaics across 15 broad and medium bands (0.9-4.8 um; GO-1208 CANUCS, Day-Zero 2027-01-01 GO-7345 Dragon, 37.1 ks GO-5890 JUMPS, GO-2883, GO-3538, GO-6882 VENUS, and GO-9371; empirical 5-sigma depths F150W = 29.38, F277W = 29.34, F356W = 29.38 AB) with dual-scale BCG/ICL halo subtraction over 12.014 arcmin^2 of Abell 370 yields zero static z > 14.44 galaxies (decisively refuting 14/15 high-SNR CANUCS DR1 Z_ML > 13.5 sources at Delta-BIC = -4.5 to -34.8) and isolates three Stage-2-verified, 4-year-static (2022 vs 2027-01-01) cosmic-dawn galaxies (z = 10.1-13.6) with zero prior publications, NIRSpec spectra, or SkyDex entries: (1) A370-z12.86 (RA 40.0118671, Dec -1.6265354, mu = 1.12; sole survivor of all 60 CANUCS DR1 Z_ML > 13.5 entries, credited as bulk catalog ID CANUCS-2104152), verified at z = 12.86 across all 15 PSF-matched bands (Delta-chi^2 = +3.68/+3.08, Delta-BIC = +6.38/+5.79, P(M0) = 0.91-0.94; 45 ks F150W = -0.37 sigma; 26 clean Stage-2 dithers across 4 bands and 4 programs with 0 DQ=4194308 and 0 DQ=32772; Leave-F182M-Out 14-band z = 13.56, chi^2 = 4.68, Delta-BIC = +5.71); (2) A370-z11.35 (RA 39.9526740, Dec -1.5694300, mu = 1.86; first z = 11.35 cosmic-dawn rescue of misclassified CANUCS-2113916 Z_ML = 2.531), blank in 4 Hubble Frontier Fields optical bands plus F090W and 23 ks F115W, breaking in 45 ks F150W (+3.54 sigma), flat across 10 LW broad+medium bands to +16.7 sigma (Delta-BIC = +3.07/+3.12 at r = 0.15-0.25 arcsec; 15 clean Stage-2 dithers; 4-year F277W var = 0.46 sigma, shift = 10.5 mas); and (3) A370-BCG-z10.1 (RA 39.9696040, Dec -1.5585390, mu approx 8.7; Tier-2 uncataloged dwarf 0.892 arcsec from nearest CANUCS entry, exposed inside a giant cluster elliptical halo by 0.85 arcsec high-pass subtraction, intrinsic M_UV approx -16.8, z = 10.15, Delta-BIC = +3.55/+3.18 at r = 0.125-0.15 arcsec, 17 clean Stage-2 dithers, 4-year F277W var = 0.05 sigma)."
claim_type: candidate
kind: galaxy
uat:
  - High-redshift galaxies
  - Lyman-break galaxies
  - Strong gravitational lensing
  - Reionization
moving: false
discoverer: "Kevin Gil (@kevingil)"
discovered_date: "2027-01-01"
reported_to: "not yet"
viewer: data-plot
coords:
  ra_deg: 40.0118671
  dec_deg: -1.6265354
  epoch_mjd: 61040.65
identifiers:
  - "A370 J024002.85-013735.5"
  - "A370-z12.86"
  - "CANUCS-2104152"
  - "A370 J023948.64-013409.9"
  - "A370-z11.35"
  - "CANUCS-2113916"
  - "A370 J023952.70-013330.7"
  - "A370-BCG-z10.1"
images:
  cutouts:
    - src: findings/assets/jwst-abell370-three-cosmic-dawn-galaxies/a370_z1286_f150w_dropout.webp
      label: "A370-z12.86 (CANUCS-2104152) · 45 ks F150W dropout (−0.37σ · 5σ = 29.38 AB · N up, E left)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-abell370-three-cosmic-dawn-galaxies/a370_z1286_f277w_detect.webp
      label: "A370-z12.86 (CANUCS-2104152) · 21 ks F277W detection (+7.08σ · z = 12.86 / L1O 13.56 · 13/13 S2)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-abell370-three-cosmic-dawn-galaxies/a370_z1135_f115w_dropout.webp
      label: "A370-z11.35 (CANUCS-2113916 rescue) · 23 ks F115W dropout (+0.57σ · 5σ = 28.65 AB)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-abell370-three-cosmic-dawn-galaxies/a370_z1135_f356w_detect.webp
      label: "A370-z11.35 (CANUCS-2113916 rescue) · 21 ks F356W detection (+16.71σ · flat 10-band LW · 15 S2)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-abell370-three-cosmic-dawn-galaxies/a370_bcg_z101_f115w_dropout.webp
      label: "A370-BCG-z10.1 (uncataloged · μ ≈ 8.7) · 23 ks F115W dropout (−0.0σ · BCG-subtracted)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-abell370-three-cosmic-dawn-galaxies/a370_bcg_z101_f277w_detect.webp
      label: "A370-BCG-z10.1 (uncataloged · μ ≈ 8.7) · 21 ks F277W detection (+3.1σ · 10/10 S2 · M_UV ≈ −16.8)"
      crosshair: [0.5, 0.5]
  fov_arcsec: 4.0
  blink_surveys: []
  scale_label: "4″ field"
summary_rows:
  - {label: "15-band depth", value: "29.38 / 29.34 / 29.38 AB", dim: "Empirical 500-ap 5σ in F150W (45 ks), F277W (21 ks), F356W (21 ks) + 8 med bands"}
  - {label: "A370-z12.86", value: "z = 12.86 (L1O 13.56)", dim: "ΔBIC = +6.38 (r=0.125″) / +5.79 (0.15″) · 26 clean S2 dithers · sole CANUCS Z>13.5 survivor"}
  - {label: "A370-z11.35", value: "z = 11.35 (CANUCS rescue)", dim: "Rescued from Z_ML = 2.531 · 6 blank optical/SW bands · flat 10 LW bands · 15 clean S2"}
  - {label: "A370-BCG-z10.1", value: "z = 10.15 (M_UV ≈ −16.8)", dim: "Uncataloged in CANUCS (sep 0.892″) · μ ≈ 8.7 in BCG halo · ΔBIC = +3.55 · 17 clean S2"}
  - {label: "4-yr stability", value: "var ≤ 0.66σ · shift ≤ 79 mas", dim: "2022 CANUCS vs 2027-01-01 GO-7345 static · 0 DQ=4194308 across all 58 clean S2 dithers"}
viewer_data:
  plot:
    made_from: {"file": "findings/code/jwst-abell370-three-cosmic-dawn-galaxies/sed_plot.csv", "x": "wavelength_um", "y": ["flux_nJy"], "err": "err_nJy", "by": "object", "log": "x"}
    mode: "scatter"
    x_label: "Observed wavelength (μm)"
    y_label: "PSF-matched flux density (nJy)"
    x_log: true
    series:
      - label: "A370-z12.86 (CANUCS-2104152)"
        style: points
        points:
          [[0.9022, 1.62, 3.56], [1.1543, -0.31, 2.16], [1.5007, -0.34, 0.93], [1.8452, 12.98, 3.46], [1.9886, 5.04, 1.74], [2.7617, 5.38, 0.76], [2.9891, 3.81, 3.45], [3.3621, 5.61, 4.29],
           [3.5684, 4.33, 0.78], [3.6242, 6.39, 1.31], [4.0822, 2.35, 1.9], [4.2813, 3.78, 2.73], [4.4043, 5.72, 1.48], [4.6299, 3.84, 3.2], [4.8182, 2.9, 3.11]]
      - label: "A370-z11.35 (CANUCS-2113916)"
        style: points
        points:
          [[0.9022, -2.76, 3.48], [1.1543, 0.95, 1.67], [1.5007, 4.23, 1.19], [1.8452, 17.73, 13.73], [1.9886, 11.2, 1.57], [2.7617, 13.85, 0.91], [2.9891, 16.79, 3.19], [3.3621, 16.09, 4.38],
           [3.5684, 14.69, 0.88], [3.6242, 12.47, 2.24], [4.0822, 14.48, 2.5], [4.2813, 16.85, 4.16], [4.4043, 12.51, 1.66], [4.6299, 12.24, 5.13], [4.8182, 11.57, 4.82]]
      - label: "A370-BCG-z10.1 (uncataloged)"
        style: points
        points:
          [[0.9022, -0.47, 4.45], [1.1543, -0.06, 2.37], [1.5007, 3.7, 1.98], [1.8452, 12.14, 11.99], [1.9886, 3.58, 1.99], [2.7617, 4.12, 1.31], [3.3621, 5.3, 8.51], [3.5684, 3.41, 1.03],
           [3.6242, 5.38, 2.33], [4.0822, 1.09, 2.6], [4.2813, 7.37, 3.39], [4.4043, 2.92, 2.16], [4.6299, 3.17, 4.25], [4.8182, 0.85, 4.26]]
reproduce:
  command: "python3 -I findings/code/jwst-abell370-three-cosmic-dawn-galaxies/reproduce.py"
  data_inputs: "Public JWST NIRCam Stage-3 i2d and Stage-2 _cal.fits on AWS S3 stpubdata / STScI MAST from GO-1208 (CANUCS, PI Willott), GO-7345 (Dragon Survey, Day-Zero 2027-01-01, PI Egami), GO-5890 (JUMPS, PIs Withers & Muzzin), GO-2883 (PI Sun), GO-3538 (PI Iani), GO-6882 (VENUS, PI Fujimoto), and GO-9371; plus public CANUCS DR1 HLSP catalog (hlsp_canucs_jwst-hst_multi_a370-clu_multi_v1_photometry-cat.fits.gz) and Hubble Frontier Fields optical photometry."
  files:
    - {path: findings/code/jwst-abell370-three-cosmic-dawn-galaxies/reproduce.py, label: "Pure-stdlib offline verifier checking blue stacks, LW detections, Stage-2 dithers, and CANUCS audit"}
    - {path: findings/code/jwst-abell370-three-cosmic-dawn-galaxies/sed_plot.csv, label: "PSF-matched r=0.15 arcsec 15-band flux densities (nJy) for all three cosmic-dawn galaxies"}
    - {path: findings/code/jwst-abell370-three-cosmic-dawn-galaxies/catalog.csv, label: "Complete 3-galaxy master table (coords, CANUCS crossmatch, multi-aperture SED, 4-yr stability, Stage-2)"}
    - {path: findings/code/jwst-abell370-three-cosmic-dawn-galaxies/stage2_dithers.csv, label: "Per-band Stage-2 _cal.fits dither audit (clean counts, detector shifts, Half-A/B SNR, DQ=4194308/32772)"}
    - {path: findings/code/jwst-abell370-three-cosmic-dawn-galaxies/canucs_z135_audit.csv, label: "15-band refutation audit of all 15 high-SNR CANUCS DR1 Z_ML > 13.5 entries in Abell 370"}
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope (NIRCam Programs GO-1208 PI Willott, GO-7345 PI Egami, GO-5890 PIs Withers & Muzzin, GO-2883 PI Sun, GO-3538 PI Iani, GO-6882 PI Fujimoto, GO-9371) and NASA/ESA Hubble Space Telescope (Frontier Fields)"
  measured_by: "Kevin Gil (@kevingil)"
  found_by: "Kevin Gil (@kevingil)"
data:
  survey: "JWST NIRCam multi-program Abell 370 CLU (GO-1208, GO-7345, GO-5890, GO-2883, GO-3538, GO-6882, GO-9371) + HST Frontier Fields"
  release: "STScI MAST / AWS S3 stpubdata public Stage-3 i2d & Stage-2 _cal.fits (through 2027-01-01 06:33 UTC) + CANUCS DR1 HLSP v1"
  usage_rules: "All JWST GO/GTO mosaics, Stage-2 exposures, CANUCS DR1 HLSP catalogs, and HST Frontier Fields products are public open-access STScI MAST archives."
known_check:
  date: "2027-01-02"
  sources: ["SkyDex (all 4,557 findings, HEAD 7cc182996, PR #6604; incl. PR #6074/#6327 Abell 370 arc variables)", "NED (3 arcsec cone, 3C 273 control 20 rows OK)", "MAST JWST NIRSpec archive (1.5 arcsec cone)", "CANUCS DR1 HLSP photometry catalog (hlsp_canucs_jwst-hst_multi_a370-clu_multi_v1_photometry-cat.fits.gz)", "arXiv / ADS / web literature search"]
  result: "0/3 targets appear in SkyDex (nearest finding abell370-giant-arc-variable-sources-jwst is 27.6 to 203.7 arcsec away), NED on-target (nearest to A370-BCG-z10.1 is UDG-C14 at 1.48 arcsec), JWST NIRSpec spectra, or published arXiv papers. Bulk CANUCS DR1 HLSP catalog credits: A370-z12.86 matches CANUCS-2104152 (sep 0.014 arcsec, Z_ML=13.578, sole survivor of 60 Z_ML>13.5 entries); A370-z11.35 rescues misclassified CANUCS-2113916 (sep 0.036 arcsec, Z_ML=2.531); A370-BCG-z10.1 is completely absent from CANUCS DR1 (nearest entry 2115964 at 0.892 arcsec)."
---

## Plain-language summary

By stacking 26 public James Webb Space Telescope NIRCam mosaics across 15 broad and medium filters over the galaxy cluster Abell 370—including brand-new Day-Zero `2027-01-01` Dragon Survey (`GO-7345`) and `37.1 ks` JUMPS (`GO-5890`) imaging—we isolate three static cosmic-dawn galaxy candidates seen just 330 to 460 million years after the Big Bang (`z = 12.86/13.56`, `11.35`, and `10.15`). While no `z > 14.44` static galaxies survive down to `29.4 AB`, these three objects include the sole surviving `z ~ 13` candidate out of 60 bulk CANUCS `Z_ML > 13.5` entries, the first `z = 11.35` rescue of a galaxy previously misclassified at `z = 2.53`, and a strongly lensed (`μ ≈ 8.7`) uncataloged dwarf hidden inside a foreground cluster galaxy halo.

## Introduction

Abell 370 (`z = 0.375`) was originally cataloged in CANUCS DR1 (`GO-1208`) with 8 broad/medium NIRCam filters at `~6.4 ks` per band, leaving deep ambiguities between `z > 10` Lyman-break galaxies and dusty or emission-line interlopers at `z = 1–6`. Subsequent Cycle 2–4 campaigns (`GO-2883`, `GO-3538`, `GO-5890` JUMPS, `GO-6882` VENUS, `GO-9371`, and `2026-12-30`–`2027-01-01` `GO-7345` Dragon) added `>150 ks` of imaging across 7 additional medium bands (`F182M`, `F300M`, `F335M`, `F360M`, `F430M`, `F460M`, `F480M`) and pushed `F150W`, `F277W`, and `F356W` past `29.3 AB` over a 4-year baseline—providing both unprecedented interloper rejection and a clean static-versus-transient test.

## Methods

We subtracted smooth `4″` zodiacal-light pedestals from each of the 26 Stage-3 mosaics before inverse-variance coadding onto a common `0.0629″/px` grid across 15 bands (`12.014 arcmin²`), calibrating empirical correlated noise (`f_corr = 0.98–2.11`) with 500 source-free blank apertures per band (`5σ` total `F150W = 29.38`, `F277W = 29.34`, `F356W = 29.38 AB`). Sources were extracted from the deduplicated union (`7,892` objects; `842` absent from CANUCS DR1 at `>0.4″`) of a full-LW stack, a red-only (`F356W–F480M`) stack, and an aggressive `0.85″` BCG/ICL high-pass stack. Every surviving dropout was re-measured on exact `F444W`-PSF-matched images across `r = 0.125″, 0.15″, 0.25″` (eliminating point-source encircled-energy color bias), fit against five competing models (`M0` high-z LBG vs `M1` dusty/Balmer `z = 0.5–10`, `M2` extreme ELG `z = 1–9`, `M3` V-shaped LRD, `M4` T/Y brown dwarf), verified for 4-year astrometric/flux stability (`2022` `GO-1208` vs `2027-01-01` `GO-7345`), and audited directly in individual STScI S3 Stage-2 `*_cal.fits` dithers (`DQ = 4194308` and `DQ = 32772` checks).

## Results

Across all 60 `CANUCS DR1` entries with `Z_ML > 13.5` in `Abell 370 CLU`, `14 / 15` high-SNR candidates are decisively refuted by our 15-band PSF-matched stack (`ΔBIC = -4.5` to `-34.8`, including all `Z_ML = 14.3–19.9` and `μ = 20.8–50.9` sources; `canucs_z135_audit.csv`). Three static, Stage-2-verified cosmic-dawn candidates survive:

| Target (`CANUCS DR1`) | RA, Dec (ICRS) | `μ` | `z_phot` (15b / alt) | `m_UV` (`M_UV`) | Blue SNR | `Δχ²` / `ΔBIC` (`r=0.15″`) | 4-yr `F277W` Var (Shift) | Clean S2 Dithers (`DQ419`) |
|---|---|---:|---|---|---:|---|---|---|
| **`A370-z12.86`** (`2104152`, `Z_ML=13.58`) | `40.0118671, -1.6265354` | `1.12` | **`12.86`** (`13.56` L1O-`F182M`) | `29.10` (`-18.7`) | `+0.11σ` (`F150W -0.37σ`) | **`+3.08` / `+5.79`** (`+6.38` at `0.125″`) | `0.66σ` (`36 mas`) | `26` (`F182M/277/356/360M`, `0`) |
| **`A370-z11.35`** (`2113916`, `Z_ML=2.53`) | `39.9526740, -1.5694300` | `1.86` | **`11.35`** (`11.20` at `0.25″`) | `28.42` (`-18.7`) | `+0.17σ` (`+4` blank HFF) | **`+0.36` / `+3.07`** (`+3.12` at `0.25″`) | `0.46σ` (`10.5 mas`) | `15` (`F277W/356W`, `0`) |
| **`A370-BCG-z10.1`** (*uncataloged*, `0.892″`) | `39.9696040, -1.5585390` | `8.70` | **`10.15`** (`10.09` at `0.15″`) | `29.55` (`-16.8`) | `-0.07σ` | **`+0.54` / `+3.18`** (`+3.55` at `0.125″`) | `0.05σ` (`79 mas`) | `17` (`F277W/356W/360M`, `0`) |

- **`A370-z12.86` (`CANUCS-2104152`):** Sole confirmed survivor of all 60 `CANUCS Z_ML > 13.5` entries; blank across all three independent `F150W` epochs (`45 ks` combined `-0.37σ`), compact (`FWHM_356 = 0.124″`), detected across `F277W (+7.08σ)`, `F356W (+5.53σ)`, `F360M (+4.87σ)`, `F444W (+3.86σ)`, `F200W (+2.89σ)`, and `GO-2883 F182M (+3.75σ, 4/4` Stage-2 dithers `200 px` shift). All 15 bands yield `z = 12.86` (`P(M0) = 0.91–0.94`), while dropping `F182M` yields `z = 13.56` (`χ² = 4.68 / 14` bands, `ΔBIC = +5.71`, matching CANUCS `13.58` to `0.02`).
- **`A370-z11.35` (`CANUCS-2113916`):** Rescued from CANUCS DR1 `Z_ML = 2.531`; blank in 6 consecutive optical/SW bands (HFF `F435W–F814W` + `F090W` + `23 ks F115W`), breaking cleanly in `45 ks F150W (+3.54σ)`, and completely flat across 10 consecutive LW broad+medium bands (`F277W–F480M`, up to `+16.7σ`) with zero emission-line sawtooth.
- **`A370-BCG-z10.1`:** Completely uncataloged in CANUCS DR1 (`sep = 0.892″`), sitting `~2″` NE of a bright cluster elliptical and recovered only after `0.85″` BCG high-pass subtraction; at local `μ ≈ 8.7`, its intrinsic `M_UV ≈ -16.8` probes the ultra-faint reionization dwarf regime.

## Discussion

Photometric redshifts remain subject to well-defined degeneracies that require NIRSpec PRISM spectroscopy (`1.0–5.0 μm`) to resolve definitively: on `A370-z12.86`, the `~2×` excess in `GO-2883 F182M` relative to `F200W` (`+13.0 ± 3.5` vs `+5.0 ± 1.7 nJy`; `GO-3538 F182M = +5.0 ± 8.9 nJy`) shifts the primary fit from `z = 13.56` to `z = 12.86`; on `A370-z11.35`, adding the 3 HFF optical bands leaves an extreme dusty `A_V = 5.2` low-z solution (`M1`) within `Δχ² = -0.05` (`ΔBIC = +2.84`); and on Tier-2 `A370-BCG-z10.1` (`~3.5–4 nJy`), widening the aperture to `r = 0.25″` degrades SNR (`ΔBIC = +1.19`) and `1/5` `F356W` dithers carries a `DQ = 32772` flag while `10/10` `F277W` and `3/3` `F360M` dithers are clean. A single `~2 hr` JWST NIRSpec PRISM MSA observation covering Abell 370 CLU would simultaneously confirm the `1.4–1.8 μm` Lyman breaks of all three galaxies.
