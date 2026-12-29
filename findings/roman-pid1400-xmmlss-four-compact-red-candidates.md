---
id: roman-pid1400-xmmlss-four-compact-red-candidates
name: "Roman J022241.69-042918.5"
batch_count: 4
short_description: "Four compact red F213 point-like galaxy/LRD candidates across 5.00 deg² of Roman XMM-LSS"
claim: "Across 1,004 five-band NASA Roman WFI Program 1400 XMM-LSS skycells (5.00 deg² deduplicated union), an explicit 5-step funnel (83->45->17->9->7->4) isolates 4 compact red sources not previously identified as Little Red Dots (F213 = 23.30–24.17 AB, F146−F213 = +1.83 to +2.13, passing |z_F213| <= 3.0σ under both local-skycell and post-hoc pooled MAD, undetected in 5XMM). Broadband photometry does not favor a V-shaped LRD SED over compact quenched galaxies under small-sample AICc for any of the four (matching JWST reference RUBIES-BLAGN-1); all four require near-infrared spectroscopy."
claim_type: new discovery
kind: galaxy
uat:
  - Active galactic nuclei
  - High-redshift galaxies
  - Supermassive black holes
  - Infrared galaxies
moving: false

discoverer: "Andrew Montague (@montnyc)"
discovered_date: "2026-12-29"

viewer: data-plot

images:
  cutout: "findings/assets/roman-pid1400-xmmlss-four-compact-red-candidates/cutout.webp"
  cutout_label: "Roman WFI F213 (11-visit median stack, Dec 2026 · N up, E left)"
  fov_arcsec: 4.5
  survey: auto
  blink_surveys: []
  scale_label: '1"'

coords:
  ra_deg: 35.673690
  dec_deg: -4.488470
  epoch_mjd: 61399.5

identifiers:
  - "Roman J022241.69-042918.5"

summary_rows:
  - label: deduplicated area
    value: "5.00 deg²"
    dim: "1,004 skycells (5.85 deg² sum)"
  - label: lead F146−F213
    value: "+1.83 mag"
    dim: "F213 = 23.30 AB"
  - label: F213 PSF (both <=3σ)
    value: "-2.51 to +1.48σ"
    dim: "pooled MAD (0.0183)"
  - label: 5XMM local proxy
    value: "1.04e-15–1.81e-15"
    dim: "erg/s/cm² (0/4 detected)"
  - label: best SED (AICc)
    value: "quenched (4/4)"
    dim: "same as RUBIES-BLAGN-1"

viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-pid1400-xmmlss-four-compact-red-candidates/sed_plot.csv", "x": "wavelength_um", "y": ["flux_nJy"], "err": "err_nJy", "by": "object", "log": "xy"}
    mode: "scatter"
    x_label: "Observed wavelength (µm)"
    y_label: "Flux density (nJy)"
    x_log: true
    y_log: true
    series:
      - label: "Roman J022241.69-042918.5 (CRD-1)"
        style: points
        points:
          [[0.869, 49.4, 6.6], [1.06, 81.4, 9.6], [1.293, 99.6, 10.9], [1.464, 321, 32.2], [2.125, 1736.6, 174.3], [3.55, 4000, 894.4], [4.493, 5400, 1049.6]]
      - label: "RUBIES-BLAGN-1 (JWST z=3.103 reference)"
        style: points
        points:
          [[0.869, 49.1, 6.6], [1.06, 68.3, 9.5], [1.293, 108.6, 12.6], [1.464, 199.6, 20.2], [2.125, 1320.5, 132.9], [3.55, 4400, 666], [4.493, 5900, 773.4]]

reproduce:
  command: "python3 -I findings/code/roman-pid1400-xmmlss-four-compact-red-candidates/reproduce.py"
  files:
    - path: "findings/code/roman-pid1400-xmmlss-four-compact-red-candidates/reproduce.py"
      label: "End-to-end live Roman/HSC/Spitzer/Hatfield22/5XMM/Gaia pipeline, union area, local+pooled PSF, and AICc SED fits"
    - path: "findings/code/roman-pid1400-xmmlss-four-compact-red-candidates/selection_funnel.csv"
      label: "Complete 83-row audit logging every source through all 5 ordered cuts (0 unaccounted)"
    - path: "findings/code/roman-pid1400-xmmlss-four-compact-red-candidates/skycell_bboxes.json"
      label: "Exact bounding boxes of all 1,004 5-band core skycells for deduplicated union area"
    - path: "findings/code/roman-pid1400-xmmlss-four-compact-red-candidates/skycell_visits.json"
      label: "Exact MAST Program 1400 fileSetNames for all 7 stacked targets"
    - path: "findings/code/roman-pid1400-xmmlss-four-compact-red-candidates/sweep_metadata.json"
      label: "Selection parameters, prior-art counts, and dropped-source audit"
    - path: "findings/code/roman-pid1400-xmmlss-four-compact-red-candidates/catalog.csv"
      label: "Photometry, local/pooled F213 PSF Z-scores, deepdrillphot/Hatfield22 optical, 5XMM proxies, and AICc fits"
    - path: "findings/code/roman-pid1400-xmmlss-four-compact-red-candidates/results.json"
      label: "Full machine-readable measurements, Gaia WCS checks, and SED AIC/AICc/BIC grids"
    - path: "findings/code/roman-pid1400-xmmlss-four-compact-red-candidates/sed_plot.csv"
      label: "Stacked 7-band NIR+IRAC SED for flagship CRD-1 and JWST locus reference RUBIES-BLAGN-1"
  repo: null
  data_inputs: "STScI MAST NASA Roman WFI Program 1400 (XMM-LSS, Dec 23–28, 2026); Legacy Survey Subaru HSC DR3 cutouts; IRSA Spitzer DeepDrill (deepdrillxmmi12, deepdrillphot) & Gaia DR3; ESA XSA 5XMM EPIC catalog; VizieR Hatfield+2022 (J/MNRAS/513/3719/xmmphotz); IOPscience Ma+2026 Table 3."

credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope (WFI Program 1400, PI Thomas Barclay); Subaru HSC SSP DR3; VISTA VIDEO; Spitzer DeepDrill; ESA XMM-Newton; ESA Gaia DR3"
  measured_by: "Andrew Montague (@montnyc)"
  found_by: "Andrew Montague (@montnyc)"

data:
  survey: "NASA Roman WFI HLWAS (PID 1400) + Subaru HSC DR3 + VISTA VIDEO + Spitzer DeepDrill + XMM-Newton"
  release: "Roman PID 1400 (Dec 2026, romancal 1.2.0), HSC DR3, IRSA DeepDrill, ESA 5XMM, Gaia DR3"
  usage_rules: "Public archival STScI MAST, IRSA, NOIRLab/Legacy Survey, VizieR, and ESA XSA data"

known_check:
  date: "2026-12-29"
  sources:
    - "Ma et al. 2026 (ApJ 1000, 59 / arXiv:2504.08032, full 182-row Table 3, 108 in XMM-LSS)"
    - "Skydex PR #5276 (roman-p1400-f213-obscured-agn-and-lrds, merged 2026-12-29)"
    - "Zenodo 10.5281/zenodo.25755605 (Pinho 2026, 60 skycells / 0.32 deg²)"
    - "Dec 2026 Roman LRD arXiv preprints: 2612.31550, 2612.27363 (other fields); 2612.29260 (no candidate coordinates listed in text; overlap untested)"
    - "Hatfield et al. 2022 (VizieR J/MNRAS/513/3719/xmmphotz via Harvard mirror)"
    - "NED TAP (3 arcsec), MAST CAOM JWST/HST (3.6 arcsec), ESA 5XMM (4 arcsec)"
    - "SIMBAD TAP via simbad.idia.ac.za (15 arcsec cone on all 4 finalists + 2 undecided + RUBIES-BLAGN-1 positive control, 2026-12-29)"
  result: "0/4 candidates appear in Ma et al. (2026) Table 3 (nearest 352.8 arcsec), Skydex PR #5276, Pinho (2026) Zenodo 25755605, JWST/HST archives, 5XMM, or SIMBAD via simbad.idia.ac.za (0 matches within 5 arcsec on all 4 finalists and both undecided sources; positive control RUBIES-BLAGN-1 recovered at 0.06 arcsec, AGN, z = 3.1034). All four have flagged, uncertain generic photo-z (2.64–3.53) in Hatfield et al. (2022) and CRD-1 matches redshift-less Spitzer entry SSTSL2 J022241.67-042918.3 (0.3 arcsec); none was previously identified as a Little Red Dot. arXiv:2612.29260 coordinate overlap remains NOT TESTED."

reported_to: "not yet"
---

## Plain-language summary

Searching `5.00 deg²` of NASA's first Roman Space Telescope infrared images of XMM-LSS alongside Subaru, VISTA, Spitzer, and XMM-Newton archives, we isolated four compact, sharply red `2.13 μm` point-like galaxy/AGN candidates not previously identified as Little Red Dots. Broadband colors alone cannot distinguish Little Red Dots from compact quiescent galaxies for any of the four—matching the same broadband ambiguity seen in the known JWST Little Red Dot `RUBIES-BLAGN-1`—so near-infrared spectroscopy is needed to determine their nature.

## Introduction

JWST uncovered compact, red, broad-line "Little Red Dots" (LRDs) at z ~ 3–8 such as `RUBIES-BLAGN-1` (z_spec = 3.103; Wang et al. 2024), while ground-based searches (Ma et al. 2026, ApJ 1000, 59) and December 2026 Roman studies (`arXiv:2612.31550`, `2612.29260`, `2612.27363`; Pinho 2026, Zenodo `25755605`, `0.32 deg²`; Skydex PR `#5276`, `90` skycells, `F213 = 19.98–22.83`) targeted complementary regimes. Here we search `1,004` five-band Roman Program 1400 skycells (`5.00 deg²` deduplicated polygon union computed live from `skycell_bboxes.json`; `5.85 deg²` nominal sum) for fainter (`F213 = 23.3–24.2`) compact red candidates cross-checked against Spitzer, VISTA-VIDEO, Subaru HSC, Hatfield et al. (2022), and ESA `5XMM`.

## Methods

Multi-visit Roman L4 clustering (`>= 3` visits) plus a sharp locus filter calibrated to `RUBIES-BLAGN-1` (`r50_F146 <= 0.145"`, `r50_F213 <= 0.178"`, `ext_frac <= 0.20`, `F146 - F213 >= 1.35`, `F213 = 21.0–24.4`, `>= 4` visits; `CTRL-1` is a locus reference, not an independent test) yields `83` unique sources (`selection_funnel.csv`). Ordered cuts retain: `45` matched in `deepdrillxmmi12` (`< 1.2"`); `17` with `deepdrillxmmi12` `[3.6] - [4.5] >= +0.15` (a catalog selection cut, not a statistically proven rising slope); `9` optically faint in `deepdrillphot` (`g < 5σ`, `r < 8σ`, `i < 8σ`, or no row; note this cut rejects our own reference `CTRL-1` at `r = 8.6σ, i = 11.9σ` alongside Skydex PR `#5276`'s lead and `6` brighter optical sources); `7` undetected in `5XMM` (`< 4"`; removing Ma+2026 AGN `5XMM J021911.4-051508` and `5XMM J021736.7-052920`); and `4` passing interior skycell coverage, Gaia DR3 WCS (`<= 1.73 px` per axis), and stacked `F213` compactness `|z| <= 3.0σ` under **both** our original per-skycell MAD and post-hoc pooled 7-skycell RMS MAD (`0.0183`), removing edge-clipped `35.38758, -5.49852` and classifying `REJ-1` and `REJ-2` (which split across the two `3.0σ` metrics) as `UNDECIDED`.

## Results

Four candidates (`CRD-1`–`CRD-4`, `F213 = 23.30–24.17` AB, `F146 - F213 = +1.83` to `+2.13`) pass `|z_F213| <= 3.0σ` under both local (`-2.71σ` to `+1.78σ`) and post-hoc pooled (`-2.51σ` to `+1.48σ`) MAD tests plus Gaia WCS verification. None is detected in `5XMM` within `4"`; the local 10-arcmin catalog 5th-percentile `ep_flux` across `124–151` unique `5XMM` sources is `1.04e-15`–`1.81e-15 erg/s/cm²` (a field sensitivity proxy, not a per-pixel upper limit, allowing `L_X ~ 1e44 erg/s` AGN at z ~ 3). Under small-sample `AICc`, broadband photometry does **not** favor a V-shaped LRD SED over compact quenched galaxies for any of the four (`ΔAICc(v_lrd − quenched) = +19.8` to `+30.7`, similar to `CTRL-1` at `+25.4`; only `CRD-4` marginally favors `v_lrd` under uncorrected `AIC`, `19.04` vs `19.23`), while rejecting empirical M8–Y0 brown dwarfs by `ΔAICc = +79.5` to `+171.2` (`raw` VIDEO separations `53.9–230.6 mas`; `128.3–172.5 mas` after the `+75, -55 mas` pilot shift).

| ID | Designation | Verdict | F146 / F213 | F146−F213 | [3.6]−[4.5] (IRAC / DD) | F213 z (local / pool) | Optical r, i SNR | 5XMM p5 (N_uniq) | Best AICc (Hat22 z) |
|---|---|---|---|---|---|---|---|---|---|
| CRD-1 | Roman J022241.69-042918.5 | SURVIVES | 25.13 / 23.30 | +1.83 | +0.32 / +0.28 | -2.24σ / -2.51σ | DD r=6.9σ, i=0.6σ | 1.81e-15 (151) | quenched (2.64) |
| CRD-2 | Roman J022211.06-045408.0 | SURVIVES | 25.76 / 23.83 | +1.93 | +0.31 / +0.20 | +1.78σ / +1.48σ | DD r=7.7σ, i=4.3σ | 1.04e-15 (124) | quenched (3.52) |
| CRD-3 | Roman J022112.52-050955.3 | SURVIVES | 26.31 / 24.17 | +2.13 | +0.17 / -0.33 | -2.71σ / -1.81σ | DD r=2.8σ | 1.52e-15 (126) | quenched (3.37) |
| CRD-4 | Roman J021753.76-041512.2 | SURVIVES | 26.07 / 24.10 | +1.97 | +0.58 / — | -1.86σ / -2.07σ | H22 r=4.6σ, i=4.7σ | 1.16e-15 (140) | quenched (3.53) |
| CTRL-1 | RUBIES-BLAGN-1 | SURVIVES | 25.65 / 23.60 | +2.05 | +0.32 / +0.26 | -1.15σ / -1.13σ | DD r=8.6σ, i=11.9σ | 1.55e-15 (131) | quenched (2.84) |
| REJ-1 | Roman J021837.37-040724.7 | UNDECIDED | 25.49 / 23.90 | +1.59 | +0.33 / — | -2.43σ / -3.30σ | HSC r=-1.5σ | 1.66e-15 (131) | dusty_sb (—) |
| REJ-2 | Roman J022523.71-052347.5 | UNDECIDED | 26.05 / 24.10 | +1.94 | +0.31 / — | -3.63σ / -2.72σ | H22 r=1.2σ, i=-1.1σ | 7.64e-16 (132) | quenched (2.92) |

## Discussion

Key limitations: Cut 1 (`deepdrillxmmi12`) drops `38/83` sources, `19` of which have `deepdrillphot` rows including one (`36.53447, -4.41336`) passing optical and color cuts in `deepdrillphot`; `deepdrillphot` detects `CRD-1` (`r = 6.9σ`) and `CRD-2` (`r = 7.7σ`, just under the `8σ` cut that rejects `CTRL-1`), and Hatfield et al. (2022) detect `CRD-4` at `r = 4.56σ, i = 4.74σ` (`z_ph = 2.64–3.53`, all `Flag = 1`); individual `deepdrillxmmi12` `[3.6] - [4.5]` rises are `0.4–1.6σ` and `CRD-3` conflicts at `-0.33 mag` in `deepdrillphot`; and `arXiv:2612.29260` coordinate overlap remains `NOT TESTED` (SIMBAD TAP via `simbad.idia.ac.za` returns `0` matches within `5"` on all four finalists and both undecided sources while recovering `RUBIES-BLAGN-1` at `0.06"`). All `83` sharp sources and `9` stacked-pixel-rejected z = 9–11 dropout leads are logged in `selection_funnel.csv` and `sweep_metadata.json`. Near-infrared spectroscopy testing for broad Balmer lines (`Hα`/`Hβ`) is the decisive confirmation test.
