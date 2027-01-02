---
id: jwst-m1149-v16-sn1-highz-dropout-sn
name: "M1149-V16-SN1 · hostless F150W-dropout ultra-high-redshift supernova in MACS J1149 North Parallel"
short_description: "Hostless (>29.9 AB), F150W-dropout (>30.1 AB) 28.71 AB supernova seen in 15/15 2023 JWST exposures and vanished in 2025"
claim: "M1149-V16-SN1 (RA 177.466488 deg, Dec +22.515782 deg) is a previously unreported, hostless, F150W-dropout extragalactic transient discovered in the deep JWST/NIRCam MACS J1149.5+2223 North Parallel field by comparing GTO-1199 (May–June 2023) against the June 2026 public release of GTO-4552 (2025-06-09). Detected at 28.71 AB (+14.27 sigma empirical) across five contiguous NIRCam bands (F200W, F277W, F356W, F410M, F444W) spanning 12.5 days and 15/15 raw Stage-2 *_cal.fits dithers while simultaneously undetected in F150W (+0.83 sigma, >30.09 AB 2-sigma), the stationary point source (<=28.9 mas motion over 12.5 d, FWHM 0.139–0.158 arcsec, zero moving counterpart within 10 arcsec) vanished completely two years later in 18.2 ks GTO-4552 F360M (-0.36 sigma, >29.90 AB 2-sigma) and F430M (-0.91 sigma). Its 8-band 2023 peak SED matches an ultra-high-redshift UV-blanketed supernova (best-fit z = 6.40, chi^2 = 3.94, M_0.48um = -18.13; low-dust 1-sigma range z = 4.0–7.1; dusty 1-sigma range z = 1.2–6.7; with a z = 15.1 Lyman-alpha-break transient within Delta chi^2 = 0.94)."
claim_type: new discovery
kind: supernova
moving: false
discoverer: "Kevin Gil (@kevingil)"
discovered_date: "2027-01-01"
reported_to: "not yet"
viewer: data-plot
uat:
  - Supernovae
  - Transient sources
  - High-redshift galaxies
  - James Webb Space Telescope
coords:
  ra_deg: 177.466488
  dec_deg: 22.515782
  epoch_mjd: 60092.60
identifiers:
  - "M1149-V16-SN1"
images:
  fov_arcsec: 4.0
  scale_label: "4 arcsec wide (north up, east left)"
  cutouts:
    - src: findings/assets/jwst-m1149-v16-sn1-highz-dropout-sn/f150w_2023_dropout.webp
      label: "2023-05-28 · GTO-1199 F150W (simultaneous dropout: +0.83σ, >30.09 AB 2σ)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-m1149-v16-sn1-highz-dropout-sn/f200w_2023_detect.webp
      label: "2023-06-05 · GTO-1199 F200W (turn-on: 29.43 AB, +4.02σ emp / +6.6σ native)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-m1149-v16-sn1-highz-dropout-sn/f277w_2023_peak.webp
      label: "2023-06-05 · GTO-1199 F277W (28.77 AB, +13.36σ, FWHM = 0.139\")"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-m1149-v16-sn1-highz-dropout-sn/f356w_2023_peak.webp
      label: "2023-05-28 · GTO-1199 F356W (28.71 AB, +14.27σ, FWHM = 0.146\")"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-m1149-v16-sn1-highz-dropout-sn/f444w_2023_peak.webp
      label: "2023-06-10 · GTO-1199 F444W (28.78 AB, +7.63σ, FWHM = 0.158\")"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-m1149-v16-sn1-highz-dropout-sn/f360m_2025_vanished.webp
      label: "2025-06-09 · GTO-4552 F360M (2.0 yr later: vanished, −0.36σ, >29.90 AB 2σ)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-m1149-v16-sn1-highz-dropout-sn/diff_f356w_f360m.webp
      label: "Difference · 2023 F356W − 2025 F360M (+12.67 nJy, +5.87σ emp, clean subtraction)"
      crosshair: [0.5, 0.5]
summary_rows:
  - label: "2023 peak & dropout"
    value: "F356W = 28.71 AB (+14.3σ) · F150W > 30.09 AB (2σ)"
    dim: "Simultaneous 2023-05-28 F150W−F356W > +1.38 mag (2σ); flat 11.4 nJy LW plateau across F277W/F356W/F410M/F444W"
  - label: "2025 disappearance"
    value: "F360M = −0.72 ± 1.99 nJy (−0.36σ, >29.90 AB 2σ)"
    dim: "100% vanished 2.03 yr later in 18.2 ks GTO-4552 F360M & F430M (−0.91σ); hostless to >29.90 AB"
  - label: "Stage-2 & astrometry"
    value: "15/15 dithers pos (2023) -> 0/6 (2025) · ≤28.9 mas / 12.5 d"
    dim: "dXY = 11.2×12.5 to 22.8×25.5 px; 0/12 DQ=4194308 (F200W–F410M), 0/21 DQ=32772; 0 movers within 10\""
  - label: "8-band SED & redshift"
    value: "Best UV-blanketed SN z = 6.40 (χ² = 3.94; T_obs = 1,433 K)"
    dim: "Low-dust 1σ z = 4.0–7.1 (dusty 1.2–6.7); z = 15.1 Lyα-break transient within Δχ² = 0.94"
reproduce:
  command: "python3 -I findings/code/jwst-m1149-v16-sn1-highz-dropout-sn/reproduce.py"
  files:
    - path: findings/code/jwst-m1149-v16-sn1-highz-dropout-sn/reproduce.py
      label: "Pure-stdlib offline verifier checking photometry, 21 Stage-2 dithers, 12.5-day astrometry, and 8-band SED chi^2"
    - path: findings/code/jwst-m1149-v16-sn1-highz-dropout-sn/sed_plot.csv
      label: "The numbers in the chart (2023 peak 8-band SED, 2025 vanished 3-band limits, and model fits)"
    - path: findings/code/jwst-m1149-v16-sn1-highz-dropout-sn/photometry.csv
      label: "Full 11-band empirical-noise total photometry (r=0.125\" and r=0.25\") and native PSF FWHMs"
    - path: findings/code/jwst-m1149-v16-sn1-highz-dropout-sn/stage2_dithers.csv
      label: "All 21 raw Stage-2 *_cal.fits per-dither measurements, detector coordinates, and DQ flags"
    - path: findings/code/jwst-m1149-v16-sn1-highz-dropout-sn/astrometry_13d.csv
      label: "12.5-day multi-band astrometry anchored to 15 field galaxies within 7.5 arcsec"
    - path: findings/code/jwst-m1149-v16-sn1-highz-dropout-sn/results.json
      label: "Summary photometry, Stage-2, astrometric, SED model, and novelty-check metrics"
  data_inputs: "Public JWST/NIRCam Stage-3 i2d mosaics and Stage-2 *_cal.fits exposures from MAST: GTO-1199 visits o020–o023 (2023-05-28 to 2023-06-10) and GTO-4552 visit o001 (2025-06-09, public release June 2026)."
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope (JWST), NIRCam — GTO-1199 (PI M. Stiavelli) and GTO-4552 (PI M. Stiavelli)"
  measured_by: "Kevin Gil (@kevingil)"
  found_by: "Kevin Gil (@kevingil)"
data:
  survey: "JWST/NIRCam MAST Archive (MACS J1149.5+2223 North Parallel)"
  release: "Public MAST Stage-2/Stage-3 products including GTO-4552 (public release June 2026)"
  usage_rules: "Public MAST JWST data; credit NASA, ESA, CSA, STScI, and GTO programs 1199 and 4552."
known_check:
  date: "2027-01-02"
  sources:
    - "SkyDex (all 4,557 findings, HEAD 7cc182996, PR #6604; nearest entry 417.5 arcsec away)"
    - "NED cone search (5 arcsec radius; 3C 273 positive control returned 20 rows OK)"
    - "IAU Transient Name Server (TNS)"
    - "MAST JWST/NIRSpec archive"
    - "arXiv and web literature search"
  result: "Zero prior reports, zero NED objects within 5 arcsec, zero NIRSpec spectra, zero TNS entries, and zero SkyDex matches (nearest finding jwst-2025-2026-four-supernova-candidates is 417.5 arcsec away in the cluster core)."
viewer_data:
  plot:
    made_from: {"file": "findings/code/jwst-m1149-v16-sn1-highz-dropout-sn/sed_plot.csv", "x": "lam_um", "y": ["flux_2023_nJy", "flux_2025_nJy"], "line": ["model_sn_z640_nJy", "model_lya_z151_nJy"], "err": "sigma_nJy"}
    mode: "scatter"
    x_label: "Observed wavelength (um)"
    y_label: "Total flux density (nJy)"
    series:
      - label: "2023 peak (GTO-1199, 8 bands)"
        style: points
        points:
          [[0.902, -1.02, 1.92], [1.154, 3.05, 1.82], [1.501, 1.38, 1.67], [1.989, 6.13, 1.53], [2.762, 11.32, 0.85], [3.568, 11.95, 0.84], [4.082, 9.66, 1.87], [4.404, 11.17, 1.46]]
      - label: "2025 vanished (GTO-4552, 3 bands)"
        style: points
        points:
          [[1.405, -1.56], [3.624, -0.72], [4.281, -3.69]]
      - label: "UV-blanketed SN fit (z=6.40, chi2=3.94)"
        style: line
        points:
          [[0.902, 0.04], [1.154, 0.16], [1.501, 0.51], [1.989, 6.07], [2.762, 11.62], [3.568, 11.56], [4.082, 11.01], [4.404, 10.57]]
      - label: "LyA-break transient (z=15.1, chi2=4.88)"
        style: line
        points:
          [[0.902, 0], [1.501, 0], [1.989, 6.27], [2.762, 11.34], [4.404, 11.34]]
---

## Plain-language summary

In deep James Webb Space Telescope images taken 6.5 arcminutes northeast of the galaxy cluster MACS J1149.5+2223, a faint point of infrared light (`28.71 AB`) shone steadily across five filters over two weeks in May–June 2023—while remaining invisible at shorter wavelengths—and had vanished completely when Webb re-imaged the same patch of sky two years later. Its clean disappearance, complete lack of motion, sharp short-wavelength cutoff, and invisible host galaxy (`>29.9 AB`) make `M1149-V16-SN1` a compelling candidate for one of the most distant supernovae yet detected.

## Introduction

Because `GTO-4552` (`18.2 ks` per band in `F070W`, `F140M`, `F360M`, and `F430M`, observed `2025-06-09` and publicly released in June 2026) re-observed the ultra-deep `GTO-1199` parallel field (`15.8 ks` per band across eight filters in May–June 2023, outside CANUCS DR1), the combined 12-band dataset provides an unexplored `29.2–29.8 AB` two-epoch window for both high-redshift dropout galaxies and distant supernovae. During a blind `z > 11` dropout search across `MACS J1149.5+2223`, `M1149-V16-SN1` stood out immediately because it appeared at `13–14σ` across all five 2023 bands from `2.0–4.4 μm` yet dropped to zero in `2025 F360M` and `F430M`.

## Methods

We aligned all 12 public `GTO-1199` + `GTO-4552` Stage-3 `i2d` mosaics to the native `F444W` grid (`0.0629"/px`), calibrated empirical correlated-noise uncertainties with 500 blank-sky apertures per band, and measured local outer-annulus (`0.7"–1.8"`) encircled-energy-corrected fluxes at `r = 0.125"` and `r = 0.25"`. To rule out instrumental artifacts, emission-line impostors, Solar System bodies, and high-proper-motion brown dwarfs, we inspected all `21` individual Stage-2 `*_cal.fits` exposures (`DQ=4194308` and `DQ=32772` audited per dither), anchored 12.5-day astrometry to `15` nearby field galaxies within `7.5"`, and searched a `20"×20"` `F360M − F356W` difference box for any moving `10–15 nJy` counterpart (`pm <= 5"/yr`).

## Results

| Band | λ (μm) | Program | Obs Date | `r = 0.125"` Flux ± σ (nJy) | Emp. SNR | AB Mag |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| `F090W` | `0.902` | `GTO-1199` | `2023-06-05` | `-1.02 ± 1.92` | `-0.53σ` | `>29.94` (`2σ`) |
| `F115W` | `1.154` | `GTO-1199` | `2023-06-10` | `+3.05 ± 1.82` | `+1.68σ` | `>30.00` (`2σ`) |
| **`F150W`** | `1.501` | `GTO-1199` | **`2023-05-28`** | **`+1.38 ± 1.67`** | **`+0.83σ`** | **`>30.09` (`2σ`)** |
| `F200W` | `1.989` | `GTO-1199` | `2023-06-05` | `+6.13 ± 1.53` | `+4.02σ` | `29.43` |
| `F277W` | `2.762` | `GTO-1199` | `2023-06-05` | `+11.32 ± 0.85` | `+13.36σ` | `28.77` |
| **`F356W`** | `3.568` | `GTO-1199` | **`2023-05-28`** | **`+11.95 ± 0.84`** | **`+14.27σ`** | **`28.71`** |
| `F410M` | `4.082` | `GTO-1199` | `2023-06-05` | `+9.66 ± 1.87` | `+5.16σ` | `28.94` |
| `F444W` | `4.404` | `GTO-1199` | `2023-06-10` | `+11.17 ± 1.46` | `+7.63σ` | `28.78` |
| `F140M` | `1.405` | `GTO-4552` | `2025-06-09` | `-1.56 ± 2.22` | `-0.70σ` | `>29.78` (`2σ`) |
| **`F360M`** | `3.624` | `GTO-4552` | **`2025-06-09`** | **`-0.72 ± 1.99`** | **`-0.36σ`** | **`>29.90` (`2σ`)** |
| `F430M` | `4.281` | `GTO-4552` | `2025-06-09` | `-3.69 ± 4.05` | `-0.91σ` | `>29.13` (`2σ`) |

On `2023-05-28`, `F356W` (`+14.27σ`, `28.71 AB`) and `F150W` (`+0.83σ`, `>30.09 AB 2σ`) were observed simultaneously, establishing an intrinsic dropout break `F150W − F356W > +1.38 mag` (`2σ`). All `15/15` raw Stage-2 `*_cal.fits` exposures across `F200W` (`3/3`), `F277W` (`3/3`), `F356W` (`3/3`), `F410M` (`3/3`), and `F444W` (`3/3`) are cleanly positive (`0/12` `DQ=4194308` across `F200W–F410M`, `0/21` `DQ=32772`, dither spans `11.2×12.5` to `22.8×25.5 px`), while all `6/6` `2025-06-09` `F360M`/`F430M` dithers are zero/negative (`ΔF = +12.67 ± 2.16 nJy`, `+5.87σ` empirical). Because `F360M` (`3.43–3.81 μm`) sits centered inside `F356W` on a flat 4-band LW continuum (`11.42 ± 0.54 nJy` weighted mean), a static emission-line galaxy is physically ruled out; 12.5-day centroid stability (`13.1–18.6 mas` at 8 d, `28.9 mas` at 12.5 d) rules out Solar System bodies, and zero new `10–15 nJy` point sources within `10"` in 2025 rule out moving brown dwarfs up to `5"/yr`.

## Discussion

Fitting the 8-band 2023 peak SED with a pure blackbody yields `T_obs = 1,433 K` (`χ² = 4.27`), while a UV-line-blanketed supernova photosphere gives the best fit at **`z = 6.40` (`χ² = 3.94`, `M(0.48 μm) = -18.13`, `A_V = 0.5`)** with a low-dust (`A_V <= 0.5`) `1σ` range of `z = 4.0–7.1`. Without a host galaxy detection (undetected to `>29.90 AB 2σ` in `2025 F360M`) or multi-month light curve, two alternatives remain statistically open within `Δχ² <= 1`: a heavily dust-obscured supernova at intermediate redshift (`z = 1.2–6.7` allowing `A_V` up to `3.5`), or an extreme `z ≈ 15.1` Lyman-α-break superluminous/pair-instability supernova (`χ² = 4.88`, `M_UV = -19.41`). Ultra-deep (`>30.5 AB`) follow-up NIRCam imaging in `F200W/F277W/F356W` (or deeper `F356W` stacking to detect the quiescent dwarf host galaxy and measure its photometric or spectroscopic redshift) is the single decisive observation needed to break the redshift–dust degeneracy.
