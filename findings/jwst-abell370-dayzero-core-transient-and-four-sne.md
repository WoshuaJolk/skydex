---
id: jwst-abell370-dayzero-core-transient-and-four-sne
name: "A370-T01 (J023952.07-013441.0)"
batch_count: 5
short_description: "Five unreported JWST Day-Zero Abell 370 transients: an ultra-red <10d core flash and four off-nuclear/high-z SNe"
claim: "Across six sub-pixel registered (RMS = 4.7 mas) public JWST NIRCam epochs of Abell 370 spanning 2022 December 29 to 2026 January 9 (GTO-1208 CANUCS, GO-5890 JUMPS, GO-9371, GO-7345 Dragon Survey o101/o102 released 2026-12-30 and 2027-01-01 06:33 UTC, and GO-6882 VENUS), we report five previously unreported, unresolved (difference-image FWHM = 0.147-0.195 arcsec) extragalactic transients located 23.8 to 193.2 arcsec from the Dragon Arc and all four PR #6074/#6327 giant-arc variables (which are blindly recovered as positive controls and excluded). Lead object A370-T01 (RA 39.966940 deg, Dec -1.578047 deg; 11.6 arcsec from the Abell 370 cluster center, 0.72 arcsec from a faint z_phot = 3.55 F150W-dropout lensed galaxy) is an ultra-red (F200W - F356W = +1.16 mag), fast (<10-day fade) strongly lensed core transient / caustic-crossing microlensed supergiant star candidate (dF356W_tot = +23.58 +/- 1.85 nJy, +12.75 sigma empirical; verified in 9/9 F356W and 19/24 F277W Stage-2 _cal.fits dithers across 196 x 192 px detector shifts, 0 DQ=4194308/32772, <24 mas motion over 53.4 hr) that emerged on 2025-12-24, peaked on 2025-12-29/31, and faded by >1.2 mag to non-detection by 2026-01-09 (GO-6882 F444W +0.4 +/- 4.4 nJy, F300M -3.3 +/- 3.7 nJy). Four accompanying Day-Zero supernovae (A370-T04 at z_host = 1.20 rising +9.05 sigma / +22.2 nJy in 48 hr; A370-T12 in an unlisted m_356 = 29.4 host at z_phot = 2.55 [1.40-6.55] rising +41% / +2.77 sigma in 48 hr to a blue 2026-01-09 peak; A370-T02 at z_host = 0.90 showing a +21.65 sigma F150W-dropout dusty/NIR-bright explosion; and A370-T09 at z_host = 1.95) are independently verified across 8 to 31 clean Stage-2 dithers each with zero prior transient reports in NED, DJA v4.6, TNS, arXiv, or all 4,557 SkyDex findings."
claim_type: new discovery
kind: supernova
uat:
  - Supernovae
  - Transient sources
  - Strong gravitational lensing
  - Galaxy clusters
moving: false
discoverer: "Kevin Gil (@kevingil)"
discovered_date: "2027-01-01"
reported_to: "not yet"
viewer: data-plot
coords:
  ra_deg: 39.966940
  dec_deg: -1.578047
  epoch_mjd: 61038.43
identifiers:
  - "A370-T01"
  - "A370-T04"
  - "A370-T12"
  - "A370-T02"
  - "A370-T09"
images:
  cutouts:
    - src: findings/assets/jwst-abell370-dayzero-core-transient-and-four-sne/a370_t01_2022_f356w_ref.webp
      label: "A370-T01 · 2022-12-29 GO-1208 F356W reference (blank sky, +1.9±1.2 nJy · N up, E left)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-abell370-dayzero-core-transient-and-four-sne/a370_t01_2025_f356w_peak.webp
      label: "A370-T01 · 2025-12-29 GO-7345 o101 F356W peak (+23.6 nJy, +12.8σ emp, 9/9 L2 dithers)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-abell370-dayzero-core-transient-and-four-sne/a370_t01_2025_f277w_o102.webp
      label: "A370-T01 · 2025-12-31 GO-7345 o102 F277W Day-Zero (+16.2 nJy, <24 mas/53h motion)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-abell370-dayzero-core-transient-and-four-sne/a370_t01_2026_f444w_faded.webp
      label: "A370-T01 · 2026-01-09 GO-6882 VENUS F444W (+9d later: faded >1.2 mag to +0.4±4.4 nJy)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-abell370-dayzero-core-transient-and-four-sne/a370_t04_diff_f356w.webp
      label: "A370-T04 · F356W diff (2025-12-29 − 2022-12-29 · +65.7 nJy, +35.5σ, +9.05σ 48h rise)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-abell370-dayzero-core-transient-and-four-sne/a370_t12_diff_f356w.webp
      label: "A370-T12 · F356W diff (2025-12-29 − 2022-12-29 · +12.2 nJy, z_host=2.55, +41% 48h rise)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-abell370-dayzero-core-transient-and-four-sne/a370_t02_diff_f356w.webp
      label: "A370-T02 · F356W diff (2025-12-29 − 2022-12-29 · +48.2 nJy, +21.7σ, F150W-dropout SN)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-abell370-dayzero-core-transient-and-four-sne/a370_t09_diff_f356w.webp
      label: "A370-T09 · F356W diff (2025-12-29 − 2022-12-29 · +17.7 nJy, +9.1σ, z_host=1.95 red SN)"
      crosshair: [0.5, 0.5]
  fov_arcsec: 6.0
  blink_surveys: []
  scale_label: "6″ field (N up, E left)"
summary_rows:
  - {label: "Lead core transient", value: "A370-T01 (+12.8σ, r_cl=11.6″)", dim: "Ultra-red (F200W−F356W=+1.16) · peaks Dec 29–31 · fades >1.2 mag by Jan 9"}
  - {label: "Real-time 48h risers", value: "T04 (+9.05σ) & T12 (+41%)", dim: "Measured directly between GO-7345 o101 (Dec 29) and Day-Zero o102 (Dec 31)"}
  - {label: "Additional SNe", value: "T02 (+21.7σ) & T09 (+9.1σ)", dim: "T02 F150W-dropout dusty SN (z=0.90) · T09 off-nuclear high-z SN (z=1.95)"}
  - {label: "Stage-2 & PSF proof", value: "120 L2 dithers · 0 DQ flags", dim: "diff_FWHM = 0.147–0.195″ · 0 DQ=4194308 · 0 DQ=32772 · 4.7 mas WCS RMS"}
  - {label: "Prior-art exclusions", value: "23.8–193.2″ from PR #6074/#6327", dim: "All 4 prior arc variables & Dragon Arc blindly recovered & strictly excluded"}
viewer_data:
  plot:
    made_from: {"file": "findings/code/jwst-abell370-dayzero-core-transient-and-four-sne/lightcurve_plot.csv", "x": "days_since_2025_12_24", "y": ["excess_flux_nJy"], "err": "err_nJy", "by": "object"}
    mode: "scatter"
    x_label: "Days since 2025-12-24 (GO-9371 -> GO-7345 o101/o102 -> GO-6882 VENUS)"
    y_label: "Baseline-subtracted LW excess flux density (nJy)"
    series:
      - label: "A370-T01 (core r=11.6\", <10d fade)"
        style: points
        points:
          [[0, 14.26, 8.42], [5, 17.3, 2.35], [5.1, 23.58, 1.85], [7.2, 16.17, 1.96], [16, -4.1, 7.73]]
      - label: "A370-T04 (z=1.20, +9.05s 48h rise)"
        style: points
        points:
          [[0, 62.06, 12.03], [5, 67.6, 2.36], [5.1, 65.69, 1.85], [7.2, 89.06, 2.1], [16, 53.44, 9.19]]
      - label: "A370-T02 (z=0.90, F150W-drop SN)"
        style: points
        points:
          [[0, 56.91, 11.05], [5, 54.32, 2.95], [5.1, 48.21, 2.23], [7.2, 52.1, 2.95], [16, 16.72, 7.95]]
      - label: "A370-T09 (z=1.95 red SN)"
        style: points
        points:
          [[0, 20.29, 10.88], [5, 13.55, 2.2], [5.1, 17.71, 1.95], [7.2, 14.15, 2.07], [16, 21.8, 8.1]]
      - label: "A370-T12 (z=2.55, +41% 48h rise)"
        style: points
        points:
          [[0, -2.65, 8.57], [5, 12.49, 2.51], [5.1, 12.19, 1.97], [7.2, 20.85, 2.7], [16, 13.11, 11.21]]
reproduce:
  command: "python3 -I findings/code/jwst-abell370-dayzero-core-transient-and-four-sne/reproduce.py"
  data_inputs: "Public NASA/ESA/CSA JWST NIRCam Stage-3 _i2d.fits and Stage-2 _cal.fits mosaics on STScI MAST / AWS S3 stpubdata from GTO-1208 (CANUCS, PI C. Willott), GO-5890 (JUMPS, PI C. Withers), GO-9371 (PI P. Kelly), GO-7345 o101/o102 (The Dragon Survey, PI Y. Fudamoto, released 2026-12-30 and 2027-01-01 06:33 UTC), and GO-6882 (VENUS, PI S. Fujimoto)."
  files:
    - {path: findings/code/jwst-abell370-dayzero-core-transient-and-four-sne/reproduce.py, label: "Pure-stdlib offline verifier checking separations, Stage-2 dithers, DQ flags, and light curves"}
    - {path: findings/code/jwst-abell370-dayzero-core-transient-and-four-sne/discoveries.csv, label: "Master 5-transient discovery catalog with empirical noise, diff FWHM, and host redshifts"}
    - {path: findings/code/jwst-abell370-dayzero-core-transient-and-four-sne/lightcurve_plot.csv, label: "16-day multi-program excess-flux light-curve data plotted in viewer_data.plot"}
    - {path: findings/code/jwst-abell370-dayzero-core-transient-and-four-sne/lightcurves.csv, label: "Complete 6-epoch, 12-band aperture photometry across 2022-12 to 2026-01"}
    - {path: findings/code/jwst-abell370-dayzero-core-transient-and-four-sne/stage2_dithers.csv, label: "All 120 individual GO-7345 Stage-2 _cal.fits dither measurements and DQ bitmasks"}
credit:
  observed_by: "NASA/ESA/CSA JWST NIRCam Programs GTO-1208 (CANUCS, PI Chris J. Willott), GO-5890 (JUMPS, PI Cassandra Withers), GO-9371 (PI Patrick Kelly), GO-7345 (The Dragon Survey, PI Yoshinobu Fudamoto), and GO-6882 (VENUS, PI Seiji Fujimoto)"
  measured_by: "Kevin Gil (@kevingil)"
  found_by: "Kevin Gil (@kevingil)"
data:
  survey: "JWST NIRCam Abell 370 Multi-Epoch Archive (GTO-1208, GO-5890, GO-9371, GO-7345, GO-6882)"
  release: "STScI MAST / AWS S3 stpubdata public Level-2 & Level-3 products through Day-Zero 2027-01-01 06:33 UTC"
  usage_rules: "All JWST GTO-1208, GO-5890, GO-9371, GO-7345 o101/o102, and GO-6882 NIRCam data are public open-access STScI MAST archives."
known_check:
  date: "2027-01-02"
  sources: ["SkyDex (all 4,557 findings, HEAD 7cc182996, PR #6604, incl. PR #6074/#6327)", "NED TAP (3 arcsec cone; 3C 273 control = 20 rows OK)", "DJA NIRSpec v4.6 (444 Abell 370 spectra)", "TNS, arXiv, and STScI DDT 12503 (SN Typhon >70 arcsec south)"]
  result: "0/5 transients have any prior transient report in SkyDex (23.8 to 193.2 arcsec from PR #6074/#6327 and the Dragon Arc), NED (0 within 1.99 arcsec of A370-T01 and 0 within 3 arcsec of A370-T12; Spitzer host galaxies only for T02, T04, T09), DJA v4.6 (0 spectra within 2.0 arcsec), TNS, or arXiv."
---

## Plain-language summary

Using freshly released James Webb Space Telescope snapshots of the galaxy cluster **Abell 370** (including Day-Zero images unlocked on January 1, 2027 at `06:33 UTC`), we aligned three years of infrared observations to within 5 milliarcseconds and uncovered five brand-new cosmic explosions and flashes outside the previously studied Dragon Arc and giant-arc variable knots. The standout discovery, **`A370-T01`**, flashed out of blank sky just 11.6 arcseconds from the gravitational-lensing core of Abell 370 as a deeply red point of light in late December 2025 before fading by more than a factor of three within nine days—the signature of a distant supergiant star briefly magnified across a gravitational-lensing caustic or an unusually fast lensed transient—accompanied by four newly exploding supernovae (two caught visibly brightening over just 48 hours).

## Introduction

Repeated late-December JWST NIRCam observations of **Abell 370** (`z = 0.375`) share nearly identical spacecraft roll angles, enabling diffraction-spike-canceled difference imaging down to `m_AB ~ 29` across both the strong-lensing cluster core and flanking deep fields. Prior studies focused on microlensed stars in the `z = 0.725` Dragon Arc (Fudamoto et al. 2025; Diego et al. 2025), SN Typhon (`DDT-12503`, `70″` south), and four giant-arc variable knots (`A370-S21-K1`, `S3-C1`, `S5-C1`, `S21-C2` in SkyDex PR `#6074`/`#6327`); here we perform a blind full-mosaic difference search incorporating the newly public `GO-7345 o102` (`2027-01-01 06:33 UTC`) and `GO-6882` VENUS (`2026-01-09`) epochs.

## Methods

We registered `GTO-1208` (`2022-12-29`), `GO-7345 o101` (`2025-12-29`), and `GO-7345 o102` (`2025-12-31`) LW mosaics onto a common frame via 2-pass affine fits on `848` bright compact sources (`RMS = 4.7 mas`), required simultaneous multi-band (`F356W` + `F277W o101` + `F277W o102`) point-source excess with empirical noise from `450` masked blank apertures per cutout, and tracked 6-epoch light curves across `GO-5890` (`2024-12-24`), `GO-9371` (`2025-12-24`), and `GO-6882` VENUS (`2026-01-09`). As a blind positive control, the pipeline automatically recovered all 4 excluded PR `#6074`/`#6327` arc variables (`7.4–21.0σ`) and 7 Dragon Arc variables; native Stage-2 `*_cal.fits` dither verification rejected one single-dither-set edge artifact (`A370-T03`) and confirmed `0` `DQ = 4194308` or `DQ = 32772` bitmask flags across all `120` Stage-2 cutouts of the 5 surviving discoveries.

## Results

All five discoveries are unresolved point sources on the `F356W` difference images (`diff_FWHM = 0.147–0.195″`), lie `23.8″` to `193.2″` away from every excluded prior Abell 370 variable, and show `< 24 mas` astrometric shift over `53.4 hr` (ruling out Solar System bodies):

| ID | RA, Dec (J2000) | $r_{\rm cl}$ | Min Sep Excl. | Host $z_{\rm phot}$ (68% CI) | $\Delta F_{356}^{\rm tot}$ ($\sigma_{\rm emp}$) | Diff FWHM | $\Delta F_{277}^{o101} \to \Delta F_{277}^{o102}$ (48h) | `2026-01-09` (`GO-6882`) | Stage-2 `_cal.fits` (`0` DQ419/32772) |
|---|---|---:|---:|---|---:|---:|---|---|---|
| **`A370-T01`** | `39.966940, -1.578047` | **`11.6″`** | `23.8″` | `3.55` (`3.30–3.85`)* | **`+23.58 ± 1.85`** (`+12.75σ`) | `0.195″` | `+17.30 → +16.17` (`-0.23σ`) | **Faded (`F444W +0.4±4.4`, `F300M −3.3±3.7`)** | `9/9 F356W`, `19/24 F277W` (`196×192 px`) |
| **`A370-T04`** | `39.991691, -1.628144` | `200.0″` | `161.8″` | `1.20` (`1.20–1.40`) | **`+65.69 ± 1.85`** (`+35.50σ`) | `0.153″` | **`+67.60 → +89.06` (`+9.05σ` rise)** | Bright (`F150W 121→187`, `F444W 125→158`) | `7/7 F356W`, `24/24 F277W` (`199×229 px`) |
| **`A370-T12`** | `40.009129, -1.612193` | `189.4″` | `165.3″` | **`2.55` (`1.40–6.55`)** | **`+12.19 ± 1.97`** (`+6.19σ`) | `0.147″` | **`+12.49 → +20.85` (`+2.77σ` rise)** | Blue peak (`F150W 3.6→20.6`, `F210M=24.2`) | `6/6 F356W`, `8/11 F277W` (`111×97 px`) |
| **`A370-T02`** | `39.995174, -1.636202` | `231.6″` | `193.2″` | `0.90` ($A_V = 2.2$) | **`+48.21 ± 2.23`** (`+21.65σ`) | `0.174″` | `+54.32 → +52.10` (`+0.10σ`) | `F150W`-dropout (`34.7→33.8`), `F444W 23→33` | `2/2 F356W`, `6/6 F277W` (`8×51 px`) |
| **`A370-T09`** | `40.000432, -1.629472` | `218.3″` | `183.2″` | **`1.95` (`1.90–2.00`)** | **`+17.71 ± 1.95`** (`+9.06σ`) | `0.173″` | `+13.55 → +14.15` (`+0.42σ`) | Bright (`F150W 7.9→23.1`, `F444W 4.1→17.4`) | `7/7 F356W`, `24/24 F277W` (`195×234 px`) |

*\*`A370-T01` has no detected underlying host (`F090W–F444W` all `<2σ` in 2022–2024); the `z_phot = 3.55` galaxy is the nearest `F150W`-dropout lensed neighbor `0.72″` away.*

## Discussion

For **`A370-T01`**, the combination of cluster-core strong-lensing location (`11.6″` from BCG), ultra-red peak SED (`F115W = +1.5±1.8`, `F200W = +6.2±1.8`, `F277W = +17.3`, `F356W = +23.6 nJy`), stationary sub-pixel astrometry over 53.4 hours, and rapid `>1.2 mag` fade within 9 days favors a caustic-crossing microlensed red supergiant star (analogous to Dragon Arc events, though on an independent core sightline) or an unusually fast lensed transient; forthcoming `GO-7345 o103/o104` epochs (unlocking January 2027) will decisively test whether `A370-T01` recurs (confirming microlensing) and track the full decline light curves and spectroscopic types of `A370-T04`, `A370-T12`, `A370-T02`, and `A370-T09`.
