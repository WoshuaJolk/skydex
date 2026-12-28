---
id: j1553-0130-desi-candidate-quasar-triplet
name: "J1553+0130: Candidate Physical Quasar Triplet Spanning 212 Kiloparsecs at z = 1.780 in DESI DR1"
short_description: "Candidate physical quasar triplet J1553+0130 at z=1.780 (212.4 kpc, Mg II span 212.2 km/s) in DESI DR1 (A·E2 [OBJ])"
subtitle: "A·E2 [OBJ] (212.42 kpc triangle, Mg II span 212.2 km/s; adds C to Jing+2025 pair A+B; 0/197 sky controls) · Astra R5 Certified"
claim: "Adding northern DESI DR1 quasar C (DESI 39627824964831254, Legacy DR9 g=23.09) to the previously cataloged inner quasar pair A+B (DESI 39627824964831259 and 39627824964831204; explicitly credited to Jing et al. 2025, arXiv:2505.03103, DR1QP.csv) yields a compact candidate three-quasar spectroscopic association J1553+0130 in HEALPIX 31342 at z = 1.780 spanning 212.42 projected proper kpc (AB = 11.378 arcsec / 96.14 kpc, BC = 21.918 arcsec / 185.20 kpc, AC = 25.138 arcsec / 212.42 kpc; flat LCDM H0=70, Omega_m=0.3). Direct Mg II 2798.75 A Gaussian + linear-continuum fits (+/- 9,000 km/s) on inverse-variance BRZ coadds yield z = 1.78151 +/- 0.00030 (A, flux S/N 51.82, FWHM 5,271 km/s), 1.77958 +/- 0.00094 (B, S/N 6.49, FWHM 1,462 km/s), and 1.78155 +/- 0.00129 (C, S/N 6.58, FWHM 2,194 km/s), giving an Mg II velocity span of 212.2 km/s (68% MC interval 157-397 km/s; DESI Redrock span 355.3 km/s; 212.2-249.5 km/s across 6,500-13,500 km/s windows and 240.3 km/s with quadratic continuum). All three targets were observed on separate nights and spectrographs (z0 exps 128022/128023, z6 exp 128920, z5 exp 89031; single-exposure Mg II S/N 50.60, 56.01, 8.29, 8.55), with 0/197 usable local SKY fibers (max +2.39s) and 0/16 adjacent fiber traces (max +1.38s; 211 unique fiber traces) exceeding B or C, and distinct 1.2 arcsec optical detections in Legacy DR10 grz (S/N 698.8, 41.0, 18.5) and Pan-STARRS1 gri (268.4, 14.5, 11.8). Honest bounds: on C, sealed linear-baseline fixed templates favor z=1.78 (Mg II +8.42s, C III] +2.87s, C IV +2.12s) over QuasarNET rival z_QN=1.829276 (-2.00s, -1.62s, -2.50s), but adding a quadratic continuum keeps Mg II strong (+6.47s, equal-pixel Delta chi^2=+49.17) while dropping C III] to +0.93s, so Mg II carries primary weight and repeat spectroscopy of C is needed. Common-width Mg II rejection (joint Delta chi^2=+57.76, dof=2) and DR9 chromatic flux-ratio swings (F_A/F_C 6.65x, F_A/F_B 4.20x) are dominated by A (pairwise BC=+2.65, dof=1), leaving a two-image lens of B+C plus third quasar A, displaced cluster lensing (SIS sigma_v=753 km/s, 0 DESI SL VAC hits within 3.21 deg), WISE blending, and chance projection open; no velocity record over QQQ J1519+0627 (P_smaller=77.6%), gravitational binding, or survey-wide false-alarm rate is claimed. Audited across 5 rounds and certified by GPT-6.3 Astra (max) R5 (A · E2 · [OBJ], VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
claim_type: characterization
status: candidate
known_host: true
kind: candidate-quasar-triplet
uat:
  - "Quasars"
  - "Active galactic nuclei"
  - "Gravitational lensing"
  - "Spectroscopy"
  - "High-redshift galaxies"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-28"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/j1553-0130-desi-candidate-quasar-triplet"
coords:
  ra_deg: 238.3569
  dec_deg: 1.5045078
identifiers:
  - "J1553+0130"
  - "DESI 39627824964831259 (A)"
  - "DESI 39627824964831204 (B)"
  - "DESI 39627824964831254 (C, NEW)"
  - "Gaia DR3 4411126305723583360 (A)"
  - "DESI 39627824964831187 (FG galaxy z=0.280)"
images:
  figure: findings/assets/j1553-0130-desi-candidate-quasar-triplet/fig1_j1553_imaging_and_geometry.webp
  crosshair: false
  scale_label: "J1553+0130 Candidate Quasar Triplet (z = 1.780, 212.42 kpc): Dual-Survey Optical Imaging (Legacy DR10 grz & Pan-STARRS1 gri)"
  cutout_label: "Dual-Survey Imaging, DESI DR1 Multi-Line Spectra, Individual-Exposure & Lens Forensics, and Same-Method Benchmarks"
  cutouts:
    - src: findings/assets/j1553-0130-desi-candidate-quasar-triplet/fig1_j1553_imaging_and_geometry.webp
      label: "Fig 1: Legacy DR10 grz and Pan-STARRS1 gri imaging resolving A, B, and northern companion C (212.42 kpc triangle) plus nearby z=0.280 foreground galaxy"
    - src: findings/assets/j1553-0130-desi-candidate-quasar-triplet/fig2_j1553_desi_spectra_mgii_ciii_civ.webp
      label: "Fig 2: DESI DR1 BRZ spectra of A, B, and C across C IV, C III], and direct Mg II 2798.75 A Gaussian fits (span 212.2 km/s; QuasarNET rival z_QN=1.829 marked)"
    - src: findings/assets/j1553-0130-desi-candidate-quasar-triplet/fig3_forensics_exposures_and_lens_tests.webp
      label: "Fig 3: Individual Z-camera exposure Mg II scores vs 197 local SKY controls & 16 adjacent traces (0 exceeding B or C), common-width Delta chi^2, and DR9 chromatic ratios"
    - src: findings/assets/j1553-0130-desi-candidate-quasar-triplet/fig4_benchmark_triplets_and_mc_spans.webp
      label: "Fig 4: Same-method DESI Mg II velocity-span comparison & 100,000-draw MC posteriors across J1553+0130, QQQ J1519+0627, J1120-0333, and J1013-0148"
summary_rows:
  - label: certified grade
    value: "A · E2 · [OBJ] (Astra R5)"
    dim: "Candidate 3-quasar association adding C to Jing+2025 pair A+B (binding, 3-host proof & B+C lens remain open)"
  - label: triangle & mg ii
    value: "212.42 kpc · 212.2 km/s"
    dim: "AC=25.14 arcsec (z=1.780); Mg II S/N=(51.8, 6.5, 6.6); 68% MC 157-397 km/s (no record vs J1519)"
  - label: controls & imaging
    value: "0/197 sky · 0/16 adj · DR10+PS1"
    dim: "3 separate nights/spectrographs (S/N 8.29-56.01); Legacy DR10 min 18.5s & PS1 min 11.8s"
  - label: astra r5 seal
    value: "CERTIFIED (25/25 · 3,424 trials)"
    dim: "5-round GPT-6.3 Astra (max) audit: 2x cold Win32 jobs (365.3/365.0 MiB, 26/26 identical), 21/21 upstream files"
---

## Executive Summary

- **For astronomers:** Adding northern DESI DR1 quasar **`C` (`DESI 39627824964831254`, Legacy DR9 `g = 23.09`)** to the previously cataloged inner quasar pair `A+B` (**`DESI 39627824964831259`** + **`DESI 39627824964831204`**, explicitly credited to **Jing et al. 2025, `arXiv:2505.03103`, `DR1QP.csv`**) produces a compact candidate three-quasar association **`J1553+0130`** in `HEALPIX 31342` at `z = 1.780` spanning **`212.42` projected proper kpc** (`AB = 11.378"` / `96.14 kpc`, `BC = 21.918"` / `185.20 kpc`, `AC = 25.138"` / `212.42 kpc`; flat LCDM `H_0 = 70 km/s/Mpc`, `Omega_m = 0.3`). Direct `Mg II 2798.75 A` Gaussian + linear-continuum fits (`+/- 9,000 km/s`) on inverse-variance `0.8 A` `BRZ` coadds give `z_MgII = 1.78151 +/- 0.00030` (`A`, flux S/N `51.82`, `FWHM 5,271 km/s`), `1.77958 +/- 0.00094` (`B`, S/N `6.49`, `FWHM 1,462 km/s`), and `1.78155 +/- 0.00129` (`C`, S/N `6.58`, `FWHM 2,194 km/s`), yielding a **`212.2 km/s`** `Mg II` velocity span (`68%` MC `157-397 km/s`; DESI Redrock span `355.3 km/s`; `212.2-249.5 km/s` across `6,500-13,500 km/s` half-windows and `240.3 km/s` with a quadratic baseline). All three members were observed on separate nights and spectrographs (`128022/128023` on `z0`, `128920` on `z6`, `89031` on `z5`; single-exposure fixed-profile `Mg II` S/N = `50.60, 56.01, 8.29, 8.55`), with **`0/197` usable local SKY fibers** (`max = +2.39s`) and **`0/16` adjacent fiber traces** (`max = +1.38s`; `211` unique traces) exceeding `B` or `C`, and distinct `1.2"` optical detections in both **Legacy DR10 `grz`** (`S/N = 698.8, 41.0, 18.5`) and **Pan-STARRS1 `gri`** (`268.4, 14.5, 11.8`). Honest bounds: on `C`, linear fixed templates favor `z = 1.78` (`Mg II +8.42s`, `C III] +2.87s`, `C IV +2.12s`) over rival QuasarNET `z_QN,C = 1.829276` (`-2.00s, -1.62s, -2.50s`), whereas a quadratic baseline keeps `Mg II` strong (`+6.47s`, equal-pixel `Delta chi^2 = +49.17`) while lowering `C III]` to `+0.93s` (Astra R5-02); joint common-width `Mg II` rejection (`+57.76`, `dof = 2`) and DR9 chromatic swings (`F_A/F_C = 6.65x`, `F_A/F_B = 4.20x`) are driven by `A` (pairwise `BC = +2.65`, `dof = 1`), keeping a two-image lens of `B+C` plus third quasar `A`, displaced cluster lensing (SIS `sigma_v = 753 km/s`), WISE blending, and chance projection explicitly open. No velocity record over `QQQ J1519+0627` (`P_smaller = 77.6%`), gravitational binding, or survey-wide false-alarm rate is claimed. Audited across 5 rounds and certified by **`GPT-6.3 Astra (max)` R5 (`A · E2 · [OBJ]`, `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** Looking back roughly 10 billion years to redshift `1.78`, astronomers already knew of a close pair of active supermassive black holes (quasars `A` and `B`) in the DESI sky survey. Checking the surrounding field reveals a third faint quasar (`C`) just `25` arcseconds to the north at nearly the exact same redshift, forming a tight triangle `212` kiloparsecs across with `Mg II` emission-line velocities separated by only `212 km/s`. All three appear independently on separate observing nights and in two optical sky surveys, ruling out a detector glitch, though deeper follow-up spectra and imaging are still needed to confirm `C`'s fainter ultraviolet lines and prove whether `B` and `C` are separate galaxies or twin gravitationally lensed images of one quasar.

## Key Certified Measurements (`GPT-6.3 Astra max` R5)

| Diagnostic | A (`39627824964831259`) | B (`39627824964831204`) | C NEW (`39627824964831254`) | System / Control Result |
|---|---:|---:|---:|---|
| **RA, Dec (ICRS, deg)** | `238.357907, +1.501693` | `238.355106, +1.503158` | `238.357687, +1.508672` | `AB 11.38"`, `BC 21.92"`, `AC 25.14"` (`212.42 kpc`) |
| **Direct `Mg II` `z` / S/N** | `1.78151` (`51.82s`) | `1.77958` (`6.49s`) | `1.78155` (`6.58s`) | Span `212.2 km/s` (`68%` MC `157-397`; Redrock `355.3`) |
| **`Mg II` `FWHM` / `EW_rest`** | `5,271 km/s` / `30.3 A` | `1,462 km/s` / `12.7 A` | `2,194 km/s` / `27.7 A` | Joint common-width `Delta chi^2 = +57.76` (`BC = +2.65`) |
| **Single-Exp `Mg II` S/N** | `50.60` / `56.01` (`z0`) | `8.29` (`z6`, `128920`) | `8.55` (`z5`, `89031`) | `0/197` sky (`max +2.39s`) & `0/16` adj (`max +1.38s`) |
| **Optical `1.2"` S/N (DR10 / PS1)** | `698.8` / `268.4` | `41.0` / `14.5` | `18.5` / `11.8` | Distinct counterparts; DR9 `g = 19.00, 22.10, 23.09` |
| **Lensing & Benchmarks** | `F_A/F_C`: `6.65x` (`g/W2`) | `F_A/F_B`: `4.20x` (`g/W1`) | `z_QN,C = 1.829` rival | `B+C` lens open; `P(J1553 < J1519) = 77.6%` (no record) |

## Prior Work, Provenance & Offline Reproducibility

- **Prior-Art Credits:** Inner pair `A+B` explicitly credited to **Jing et al. (2025, `arXiv:2505.03103`, `DR1QP.csv`)**; benchmarked with identical code against `QQQ J1519+0627` (Farina et al. 2013, `10.1093/mnras/stt209`), `J1013-0148` (Alhwyn Geonzon, 2026), and `J1120-0333`, with credits to `QQQ J1432-0106` (Djorgovski et al. 2007, `10.1086/519162`), Hennawi et al. (2015, `10.1126/science.aaa5397`), Wu & Shen (2026, `arXiv:2610.31416`), and `arXiv:2611.34350`.
- **Audit Notes (R5-01 & R5-02):** Astra R5 documented that stock `T4` LF-to-CRLF restoration masks 3 of 18 built-in CLI cases on Windows (all `18/18` verified independently on clean copies plus a `76`-call suite), and that a quadratic continuum lowers `C`'s `C III]` score from `+2.87s` to `+0.93s` while preserving `Mg II +6.47s`.
- **Permanent Zenodo Archive (`v1.0.0`, `25`-payload sealed `bundle_p2_j1553_quasar_triplet_v5/` + verbatim `ASTRA_AUDIT_R1-R5.md`):** [10.5281/zenodo.25703701](https://doi.org/10.5281/zenodo.25703701)
- **Reproducible GitHub Release (`v1.0.0`, manifest SHA-256 `1236e5abeba1b58ff1dc2a964f1790bc471b13f42002f5e78b649daee79d1b46`):** [https://github.com/Belzedar94/j1553-0130-desi-candidate-quasar-triplet/releases/tag/v1.0.0](https://github.com/Belzedar94/j1553-0130-desi-candidate-quasar-triplet/releases/tag/v1.0.0)
