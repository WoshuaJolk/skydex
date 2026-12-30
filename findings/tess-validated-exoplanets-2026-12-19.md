---
id: tess-validated-exoplanets-2026-12-19
name: Seven Statistically Validated TESS Exoplanets (TOI-4417 b, TOI-6708 b, TOI-6779 b, TOI-6722 b, TOI-4166 b, TOI-7084 b, TOI-3300 b)
batch_count: 7
short_description: 7 validated TESS planets (2.1–11.5 R⊕, P = 1.35–21.8 d), led by bright K2V TOI-4417 b & TTV system TOI-6708 b
subtitle: Pure unboosted M = 1 TRICERATOPS validations (FPP = 1.3e-6 to 0.0086, NFPP <= 1.1e-5) · Led by bright 57 pc K2V HD 146243 / TOI-4417 b
claim: 'Public NASA TESS SPOC and QLP photometry, archival high-resolution speckle and adaptive-optics imaging, ground-based multi-band transit follow-up, Target Pixel File difference-image localization, reconnaissance spectroscopy, and ESA Gaia DR4 astrometry and RVS statistically validate seven previously unvalidated TESS Objects of Interest under pure unboosted single-planet (M = 1) TRICERATOPS priors (FPP = 1.32e-6 to 0.00856, NFPP <= 1.10e-5): TOI-4417 b (TOI-4417.01 / HD 146243, P = 5.257461 d, 3.06 R⊕ at 56.9 pc), TOI-6708 b (TOI-6708.01, P = 4.229101 d, 2.13 R⊕ nearby M3.5V sub-Neptune at 49.4 pc with a newly uncovered 219.65-day dynamical TTV of semi-amplitude 23.79 min), TOI-6779 b (TOI-6779.01, P = 1.350492 d, 8.31 R⊕ hot sub-Saturn), TOI-6722 b (TOI-6722.01, P = 3.961455 d, 9.41 R⊕ warm Saturn independently recovered in Gaia DR4), TOI-4166 b (TOI-4166.01, P = 5.236052 d, 2.96 R⊕ around a metal-rich G8V star), TOI-7084 b (TOI-7084.01, P = 21.815277 d, 4.67 R⊕ warm sub-Saturn with
  a 3.19 arcsec co-moving DA white dwarf), and TOI-3300 b (TOI-3300.01, P = 6.692651 d, 11.55 R⊕ Jupiter-sized companion validated specifically against >0.10 Msun stellar false positives, with the 13–145/168 MJup substellar/VLMS window explicitly open). All seven archival technical preprints and deterministic reproducibility bundles are live on Zenodo (10.5281/zenodo.25390163, 25395441, 25396056, 25397246, 25399022, 25401028, 25402650). Formal planetary confirmation and official IAU nomenclature are deferred to community peer review and TFOP. Statistical validation does not constitute dynamical mass confirmation.'
claim_type: confirmation
kind: exoplanet
uat:
- Exoplanets
- Transit photometry
- Mini Neptunes
- Transit timing variation method
moving: false
discoverer: Anton Wilhelm Doos (@dlab-anton)
discovered_date: '2026-12-19'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: dss2
  blink_surveys:
  - dss2
  - unwise
coords:
  ra_deg: 244.467102
  dec_deg: -54.166505
identifiers:
- TOI-4417 b
- TOI-6708 b
- TOI-6779 b
- TOI-6722 b
- TOI-4166 b
- TOI-7084 b
- TOI-3300 b
- TOI-4417.01
- TOI-6708.01
- TOI-6779.01
- TOI-6722.01
- TOI-4166.01
- TOI-7084.01
- TOI-3300.01
- HD 146243
- TIC 208297760
- TIC 269849065
- TIC 467931774
- TIC 220524097
- TIC 389777651
- TIC 165337974
- TIC 384299730
- TYC 4636-383-1
- Gaia-TROI-00722
- Gaia DR4 5932195570795892352
- Gaia DR4 4622050053687336448
- Gaia DR4 6414012973398707840
- Gaia DR4 4721402508488386048
- Gaia DR4 1147931783401470336
- Gaia DR4 1871837221095511040
- Gaia DR4 5768776531827915264
- CPD-53 7651
- UCAC4 044-002590
- UCAC4 073-039168
- UCAC4 137-002408
- UCAC4 639-098538
- UCAC4 038-011987
summary_rows:
- label: validated batch
  value: 7 TESS exoplanets
  dim: Pure unboosted M = 1 TRICERATOPS (FPP 1.32e-6 to 0.00856, NFPP <= 1.1e-5)
- label: lead spotlight
  value: TOI-4417 b · HD 146243
  dim: 56.9 pc K2V (T = 9.35, Ks = 7.96) · 5.26 d · 3.06 R⊕ · FPP = 1.32e-6
- label: dynamical TTV
  value: TOI-6708 b · 49.4 pc
  dim: M3.5V · 2.13 R⊕ · P = 4.23 d · 219.65 d TTV (A = 23.79 min) · FPP = 6.06e-6
- label: desert & Saturns
  value: TOI-6779 b & TOI-6722 b
  dim: 1.35 d 8.31 R⊕ (SNR 140.7) & 3.96 d 9.41 R⊕ (Gaia DR4 transit recovery)
- label: northern targets
  value: TOI-4166 b & TOI-7084 b
  dim: 5.24 d 2.96 R⊕ (Keck AO) & 21.82 d 4.67 R⊕ (Palomar AO + 3.19" DA WD)
- label: giant companion
  value: TOI-3300 b · 11.55 R⊕
  dim: G0IV-V · 6.69 d · >0.10 Msun stellar-FP validation only (BD/VLMS open)
- label: Zenodo archives
  value: 7 live DOIs (HTTP 200)
  dim: Individual preprints, MCMC chains, contrast curves, & 2027–2028 ephemerides
viewer_data:
  plot:
    mode: phase
    title: TOI-4417 b / HD 146243 (lead spotlight) — TESS SPOC 25-transit phase-folded light curve (P = 5.257461 d)
    x_label: Time from mid-transit (hours)
    y_label: Relative flux (ppm)
    y_ref: 0
    series:
    - label: TOI-4417 b SPOC PDCSAP (binned)
      points:
      - - -4.065
        - 34.1
        - 112.4
      - - -3.794
        - 34.2
        - 107.1
      - - -3.523
        - -14.4
        - 112.4
      - - -3.252
        - -6.1
        - 107.9
      - - -2.981
        - -30.5
        - 111.9
      - - -2.71
        - -72.1
        - 109.0
      - - -2.439
        - 51.4
        - 113.5
      - - -2.168
        - -69.1
        - 110.1
      - - -1.897
        - 5.6
        - 108.7
      - - -1.626
        - -14.3
        - 116.7
      - - -1.355
        - -32.6
        - 104.3
      - - -1.084
        - -929.3
        - 113.3
      - - -0.813
        - -1368.1
        - 102.5
      - - -0.542
        - -1517.9
        - 114.5
      - - -0.271
        - -1630.9
        - 102.7
      - - 0.0
        - -1674.1
        - 108.4
      - - 0.271
        - -1617.1
        - 106.4
      - - 0.542
        - -1543.1
        - 112.5
      - - 0.813
        - -1340.0
        - 106.1
      - - 1.084
        - -934.3
        - 109.8
      - - 1.355
        - -140.6
        - 111.6
      - - 1.626
        - 123.1
        - 108.8
      - - 1.897
        - 96.2
        - 110.2
      - - 2.168
        - 45.3
        - 105.2
      - - 2.439
        - 4.8
        - 109.5
      - - 2.71
        - 146.8
        - 104.8
      - - 2.981
        - 25.1
        - 110.0
      - - 3.252
        - -110.2
        - 105.0
      - - 3.523
        - -60.8
        - 109.9
      - - 3.794
        - 101.8
        - 105.8
      - - 4.065
        - -102.9
        - 110.4
    - label: TOI-4417 b SPOC SAP (binned)
      points:
      - - -4.065
        - 278.1
        - 91.3
      - - -3.794
        - 57.1
        - 87.0
      - - -3.523
        - -184.2
        - 91.3
      - - -3.252
        - 39.3
        - 87.5
      - - -2.981
        - -41.6
        - 91.0
      - - -2.71
        - 23.5
        - 88.4
      - - -2.439
        - -133.8
        - 92.5
      - - -2.168
        - -76.1
        - 89.3
      - - -1.897
        - 66.2
        - 88.1
      - - -1.626
        - -86.1
        - 94.9
      - - -1.355
        - -271.9
        - 84.5
      - - -1.084
        - -699.6
        - 92.4
      - - -0.813
        - -1384.5
        - 83.4
      - - -0.542
        - -1386.8
        - 93.4
      - - -0.271
        - -1462.0
        - 83.6
      - - 0.0
        - -1488.3
        - 88.4
      - - 0.271
        - -1476.0
        - 86.5
      - - 0.542
        - -1419.6
        - 92.0
      - - 0.813
        - -1239.6
        - 86.3
      - - 1.084
        - -797.6
        - 89.6
      - - 1.355
        - -65.6
        - 91.1
      - - 1.626
        - -39.0
        - 88.6
      - - 1.897
        - 165.9
        - 90.0
      - - 2.168
        - -32.0
        - 85.6
      - - 2.439
        - -48.5
        - 89.2
      - - 2.71
        - 78.9
        - 85.5
      - - 2.981
        - 199.6
        - 89.6
      - - 3.252
        - -32.5
        - 85.5
      - - 3.523
        - 39.3
        - 89.6
      - - 3.794
        - 255.7
        - 86.1
      - - 4.065
        - -246.7
        - 90.1
reproduce:
  command: python3 findings/code/tess-validated-exoplanets-2026-12-19/verify.py --offline
  files:
  - path: findings/code/tess-validated-exoplanets-2026-12-19/catalog.csv
    label: Machine-readable catalog of all 7 planets (coordinates, host/transit parameters, FPP/NFPP, credits, & Zenodo DOIs)
  - path: findings/code/tess-validated-exoplanets-2026-12-19/folds.json
    label: Real phase-folded binned TESS transit light curves for all 7 planets
  - path: findings/code/tess-validated-exoplanets-2026-12-19/verify.py
    label: Standalone offline & live MAST SPOC transit verification script
  repo: null
  data_inputs: Public NASA MAST TESS SPOC 120-s, TESS-SPOC FFI, and MIT QLP FFI light curves & Target Pixel Files, archival ExoFOP-TESS speckle/AO contrast curves (Gemini-S Zorro, SOAR HRCam, Keck II NIRC2, Palomar PHARO, WIYN NESSI, SAI-2.5m), archival ground-based transit photometry (LCO-SSO 2.0 m MuSCAT4, SPECULOOS-South, LCO 1 m, CHEOPS, Brierfield 0.36 m), archival reconnaissance spectra (FLWO TRES, SMARTS CHIRON, Magellan MIKE, SOAR TripleSpec4.1), and ESA Gaia DR4/DR3 astrometry, variability, & RVS.
credit:
  observed_by: NASA TESS Mission (SPOC, MIT QLP), Gemini-S Zorro (S. Howell, E. Furlan, C. Clark), SOAR HRCam (C. Ziegler), Keck II NIRC2 (A. Polanski, E. Gilbert, D. Ciardi), Palomar PHARO (D. Ciardi et al.), WIYN NESSI (M. Everett, S. Howell), SAI-2.5m (B. Safonov), FLWO TRES (A. Bieryla, D. Latham), SMARTS CHIRON, Magellan MIKE, SOAR TripleSpec4.1, LCO-SSO 2.0 m MuSCAT4 & LCO 1 m (R. Schwarz, K. Barkaoui), SPECULOOS-South (K. Barkaoui), Brierfield 0.36 m (D. Radford), ESA CHEOPS, and ESA Gaia
  measured_by: Anton Wilhelm Doos (@dlab-anton)
  found_by: TESS Science Office / SPOC, MIT QLP, and Olmschenk et al. (2021) (prior TOI/CTOI Planet Candidates); statistically validated (with 219.65-day dynamical TTV discovery on TOI-6708 b) by Anton Wilhelm Doos (@dlab-anton)
data:
  survey: NASA TESS (SPOC & MIT QLP), ExoFOP-TESS archival high-resolution imaging, ground transit photometry & recon spectroscopy, ESA Gaia DR4/DR3
  release: TESS Sectors 1–103, ExoFOP-TESS (2026), ESA Gaia DR4 & DR3
  usage_rules: Public NASA MAST, ExoFOP-TESS, and ESA Gaia archive data
known_check:
  date: '2026-12-18'
  sources:
  - NASA Exoplanet Archive (ps, pscomppars, toi — all 7 targets)
  - ExoFOP-TESS (TOIs, CTOIs, planet parameters, stellar companions, imaging, spectroscopy, ground time-series, observing notes — all 7 targets)
  - SIMBAD (all primary & catalog aliases — all 7 targets)
  - ESA Gaia DR4 & DR3 (astrometry, RVS, non-single-star, & variability tables — all 7 targets)
  - 'VizieR archival catalogs (5 targets: TOI-7084, TOI-6708, TOI-6779, TOI-4166, TOI-4417)'
  - ESO Science Archive TAP dbo.raw & ivoa.ObsCore (60–90 arcsec cone — all 7 targets)
  - 'TNG/IA2 HARPS-N TAP, Keck Observatory Archive TAP (koa_hires & koa_kpf), & WIYN NEID Archive TAP (6 targets: TOI-7084, TOI-6708, TOI-6779, TOI-4166, TOI-4417, TOI-6722; TOI-3300 at Dec = -82.55 deg is geometrically unobservable from northern sites)'
  - RAVEN (Lafarga et al. 2026 — all 7 targets)
  - 'Piccinini et al. (2026) & Escolà-Rodrigo et al. (2026) (4 targets: TOI-4166, TOI-4417, TOI-6722, TOI-3300); Sharma (2026) (TOI-4417)'
  - 'auto-fpp.com live API (5 targets: TOI-7084, TOI-6708, TOI-6779, TOI-4166, TOI-4417)'
  - arXiv API, Crossref REST API, OpenAlex full-text & metadata search, Zenodo API (all 7 targets; DataCite also queried for TOI-6708 & TOI-6779)
  - Skydex published findings, code CSVs, live endpoints, & open pull requests; global GitHub code & repository search (all 7 targets)
  result: All 7 targets are confirmed unvalidated prior TESS Planet Candidates (NASA EA ps = 0, pscomppars = 0; ExoFOP TFOPWG disp = PC) with 0 prior peer-reviewed statistical validations, dynamical confirmations, or archival precision RV campaigns across all queried archives, literature catalogs, and repositories; 0 Skydex finding collisions (TIC 467931774 appears solely as a non-target triage row inside two unrelated Skydex companion-search code folders).
reported_to: '7 live Zenodo archival preprints & reproducibility bundles: 10.5281/zenodo.25390163 (TOI-7084 b), 10.5281/zenodo.25395441 (TOI-6708 b), 10.5281/zenodo.25396056 (TOI-6779 b), 10.5281/zenodo.25397246 (TOI-4166 b), 10.5281/zenodo.25399022 (TOI-4417 b), 10.5281/zenodo.25401028 (TOI-6722 b), 10.5281/zenodo.25402650 (TOI-3300 b)'
---

## Plain-language summary

I present a seven-planet batch of independent statistical validations of previously unvalidated NASA TESS planet candidates, each supported by its own live archival technical preprint and deterministic reproducibility archive on Zenodo. The sample is led by the bright, nearby K-dwarf warm sub-Neptune **TOI-4417 b** (`HD 146243`, `56.9 pc`) and the nearby M-dwarf sub-Neptune **TOI-6708 b** (`49.4 pc`), where I also uncover a coherent `219.65`-day transit timing variation (`23.79 min` semi-amplitude) pointing to an unseen planetary sibling.

## Summary & Validated Batch Catalog

All seven planets clear the unboosted single-planet false-positive threshold ($\mathrm{FPP}_{M=1} < 0.015$) and the cataloged-neighbor threshold ($\mathrm{NFPP}_{<60''} < 0.001$) under pure `TRICERATOPS` ($M = 1.0$, zero dropped scenarios) using public NASA TESS photometry, Target Pixel File difference-image localization, ESA Gaia DR4 astrometry and radial-velocity diagnostics, archival high-resolution imaging (where available), archival reconnaissance spectra, and ground-based transit follow-up. For the three giant companions exceeding `8 R⊕` (`TOI-6779 b`, `TOI-6722 b`, and especially `11.55 R⊕` `TOI-3300 b`), each preprint explicitly bounds the remaining substellar brown-dwarf and very-low-mass-star dynamical regime pending southern precision radial velocities.

I explicitly credit the TESS Science Office / SPOC, MIT QLP, and Olmschenk et al. (2021) for alerting these prior Planet Candidates, together with the community observers whose public ExoFOP-TESS imaging, spectroscopy, and ground-based transit datasets made these analyses possible (itemized in [`catalog.csv`](code/tess-validated-exoplanets-2026-12-19/catalog.csv) and each Zenodo preprint).

**Author:** Anton Wilhelm Doos (`@dlab-anton`, ORCID `0009-0003-5639-9452`).

Full coordinates, host parameters, uncertainties, imaging inventories, credits, and Concept DOIs are archived in [`catalog.csv`](code/tess-validated-exoplanets-2026-12-19/catalog.csv). Equilibrium temperatures below adopt zero Bond albedo ($A_B = 0$; $A_B = 0.3$ values are tabulated in `catalog.csv`):

| Planet | TOI / Alias | TIC | Host ($T$ mag, $d$) | $P$ (d) | $R_p$ ($R_\oplus$) | $T_{\mathrm{eq}}$ (K) | $\mathrm{SNR}$ ($N_{\mathrm{tr}}$) | $\mathrm{FPP}_{M=1}$ / $\mathrm{NFPP}_{<60''}$ | Zenodo Preprint |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| **TOI-4417 b** *(lead)* | TOI-4417.01 / HD 146243 | `208297760` | K2V ($9.35$, $56.9\,\mathrm{pc}$) | `5.257461` | `3.06` | `885.6` | `56.5` (`25`) | `1.32e-6` / `1.30e-33` | [10.5281/zenodo.25399022](https://doi.org/10.5281/zenodo.25399022) |
| **TOI-6708 b** | TOI-6708.01 | `269849065` | M3.5V ($12.87$, $49.4\,\mathrm{pc}$) | `4.229101` | `2.13` | `481.7` | `22.0` (`51`) | `6.06e-6` / `0.0` | [10.5281/zenodo.25395441](https://doi.org/10.5281/zenodo.25395441) |
| **TOI-6779 b** | TOI-6779.01 | `467931774` | K2V ($12.73$, $280.8\,\mathrm{pc}$) | `1.350492` | `8.31` | `1412.6` | `140.7` (`97`) | `4.28e-5` / `0.0` | [10.5281/zenodo.25396056](https://doi.org/10.5281/zenodo.25396056) |
| **TOI-6722 b** | TOI-6722.01 / Gaia-TROI-00722 | `220524097` | early-K ($13.62$, $451.7\,\mathrm{pc}$) | `3.961455` | `9.41` | `1017.3` | `59.7` (`34`) | `4.78e-4` / `0.0` | [10.5281/zenodo.25401028](https://doi.org/10.5281/zenodo.25401028) |
| **TOI-4166 b** | TOI-4166.01 / TYC 4636-383-1 | `389777651` | G8V ($11.64$, $261.0\,\mathrm{pc}$) | `5.236052` | `2.96` | `1059.5` | `13.9` (`48`) | `3.48e-3` / `1.10e-5` | [10.5281/zenodo.25397246](https://doi.org/10.5281/zenodo.25397246) |
| **TOI-7084 b** | TOI-7084.01 | `165337974` | G9V ($11.57$, $216.3\,\mathrm{pc}$) | `21.815277` | `4.67` | `631.1` | `18.6` (`10`) | `8.56e-3` / `0.0` | [10.5281/zenodo.25390163](https://doi.org/10.5281/zenodo.25390163) |
| **TOI-3300 b** | TOI-3300.01 | `384299730` | G0IV-V ($12.66$, $829.9\,\mathrm{pc}$) | `6.692651` | `11.55` | `1411.7` | `36.9` (`15`) | `1.76e-3` / `5.45e-6` | [10.5281/zenodo.25402650](https://doi.org/10.5281/zenodo.25402650) |

## Target Highlights

- **Lead spotlight — TOI-4417 b (`HD 146243`, `TIC 208297760`, shown in DSS2 sky plate and phase plot):** A warm sub-Neptune ($R_p = 3.055^{+0.141}_{-0.148}\,R_\oplus$, $P = 5.257461\,\mathrm{d}$, $T_{\mathrm{eq}} = 885.6\,\mathrm{K}$ at $A_B = 0$) transiting a bright ($V = 10.26$, $T = 9.35$, $K_s = 7.96$), nearby ($56.91\,\mathrm{pc}$) active K2V dwarf across `6` TESS sectors (`25` clean transits; red-noise calibrated $\beta_{\mathrm{red}} = 1.588$). Fifteen-transit difference-image localization ($0.27''$, $z = 0.31$), Gaia DR4 astrometry ($\mathrm{RUWE} = 1.031$, $0/16$ non-single-star hits), and Gemini-S 8.1 m Zorro `832 nm` speckle (all `25` eligible aperture stars retained out to `65.63''`) yield $\mathrm{FPP}_{\mathrm{mean}} = 1.32 \times 10^{-6}$ ($\mathrm{NFPP}_{\mathrm{mean}} = 1.30 \times 10^{-33}$), with $\mathrm{TSM} = 88.3\text{--}128.3$ and $\mathrm{ESM} = 11.52$.
- **Dynamical TTV discovery — TOI-6708 b (`TIC 269849065`, `49.38 pc`):** A temperate sub-Neptune ($R_p = 2.129^{+0.083}_{-0.084}\,R_\oplus$, $T_{\mathrm{eq}} = 481.7\,\mathrm{K}$) orbiting a nearby M3.5V dwarf across `10` SPOC 120 s sectors (`51` transits), `3` MIT QLP sectors, `2` LCO-SSO 2.0 m MuSCAT4 transits, and `3` blind out-of-sample SPECULOOS-South $z'$ transits. I uncover a coherent sinusoidal TTV with super-period $P_{\mathrm{super}} = 219.65 \pm 0.89\,\mathrm{d}$ and semi-amplitude $A = 23.79 \pm 1.76\,\mathrm{min}$ ($\Delta\chi^2 = 1{,}006.3$, confirmed blindly by the three held-out SPECULOOS-South transits at $\mathrm{RMS} = 3.33\,\mathrm{min}$), establishing an unseen near-resonant planetary perturber and removing TTV smearing that otherwise biases the apparent radius down to `1.73 R⊕`. Gemini-S Zorro `832 nm` speckle yields $\mathrm{FPP}_{\mathrm{mean}} = 6.06 \times 10^{-6}$ ($\mathrm{NFPP} = 0.0$, $\mathrm{TSM} = 62.9$).
- **Hot Neptune Desert sub-Saturn — TOI-6779 b (`TIC 467931774`):** A `1.35`-day hot sub-Saturn ($R_p = 8.314^{+0.507}_{-0.502}\,R_\oplus$, $T_{\mathrm{eq}} = 1412.6\,\mathrm{K}$) orbiting a metal-rich K2V dwarf (`6` SPOC sectors, `97` transits, corroborated by `4` earlier QLP sectors for `169` transits over `6.90 yr`; achromatic four-band LCO-SSO MuSCAT4 transit). Gemini-S Zorro `832 nm` speckle yields $\mathrm{FPP}_{\mathrm{mean}} = 4.28 \times 10^{-5}$ ($\mathrm{NFPP} = 4.65 \times 10^{-174}$), with $\mathrm{TSM} = 115.0\text{--}167.6$, $\mathrm{ESM} = 44.22$, and predicted $K_{\mathrm{RV}} = 24.4\text{--}35.6\,\mathrm{m\,s}^{-1}$.
- **Gaia DR4-recovered warm Saturn — TOI-6722 b (`TIC 220524097` / `Gaia-TROI-00722`):** A `3.96`-day warm Saturn ($R_p = 9.405^{+0.450}_{-0.445}\,R_\oplus$, $0.839\,R_J$) orbiting an isolated early-K dwarf (`5` SPOC sectors, `34` transits; three-band LCO-SSO MuSCAT4 transit confirming $O - C = -1.80\,\mathrm{min}$; independently recovered in Gaia DR4 `vari_planetary_transit` at `16.58 mmag` and `P = 3.96150 d`, matching TESS to `3.8 s`). Pure TESS `TRICERATOPS` with zero archival AO/speckle and zero neighbor exclusions yields $\mathrm{FPP}_{\mathrm{mean}} = 4.78 \times 10^{-4}$ ($\mathrm{NFPP} = 0.0$, `70/70` trials passing across all robustness suites).
- **Northern solar-type validations — TOI-4166 b (`TYC 4636-383-1`) & TOI-7084 b (`TIC 165337974`):** `TOI-4166 b` (`11` TESS sectors, `48` transits, $R_p = 2.958\,R_\oplus$, $P = 5.24\,\mathrm{d}$, metal-rich G8V at $+84.75^\circ$) passes across Keck II NIRC2 $K_{\mathrm{cont}}$ ($\mathrm{FPP} = 0.00348$, $\mathrm{NFPP} = 1.10 \times 10^{-5}$), $H_{\mathrm{cont}}$ ($0.00312$), and WIYN NESSI `832 nm` ($0.0108$) after $14.26\sigma$ Bryson TPF exclusion of the $19.78''$ background neighbor `TIC 389777648`. `TOI-7084 b` (`7` FFI sectors, `10` transits, $P = 21.82\,\mathrm{d}$, $R_p = 4.667\,R_\oplus$, $T_{\mathrm{eq}} = 631\,\mathrm{K}$) reaches $\mathrm{FPP}_{\mathrm{mean}} = 0.00856$ ($\mathrm{NFPP} = 0.0$) with Palomar 5 m PHARO $H_{\mathrm{cont}}$ AO (corroborated in $K_{\mathrm{cont}}$ at $0.00980$), while direct WCS-calibrated PHARO FITS photometry confirms that the wide `3.190''` (`~690 AU`) co-moving companion `TIC 1960403169` is a cool DA white dwarf unable to cause the transit.
- **Scoped stellar-false-positive validation — TOI-3300 b (`TIC 384299730`):** A `6.69`-day Jupiter-sized transiting companion ($R_p = 11.546^{+0.592}_{-0.607}\,R_\oplus$, $1.030 \pm 0.053\,R_J$) orbiting a slightly evolved southern G0IV-V star (`4` SPOC sectors, `15` transits; confirmed on-target in archival Brierfield `0.36 m` $R_c$ photometry with $O - C = +4.09\,\mathrm{min}$). Pure TESS `TRICERATOPS` yields $\mathrm{FPP}_{\mathrm{mean}} = 1.755 \times 10^{-3}$ ($\mathrm{NFPP}_{\mathrm{mean}} = 5.45 \times 10^{-6}$, `70/70` primary/robustness trials passing) strictly against $> 0.10\,M_\odot$ stellar false positives (see explicit substellar scope below).

## Prior-art & Novelty Check

On **2026-12-17 and 2026-12-18 UTC**, I audited all primary stellar, TOI, CTOI, TIC, HD, TYC, CPD, UCAC4, 2MASS, WISE, APASS, and Gaia DR2/DR3/DR4 aliases across every external database, precision radial-velocity archive, and literature catalog actually queried for each target, confirming **zero prior statistical validations, dynamical confirmations, or competing precision-RV campaigns**:

1. **NASA Exoplanet Archive (`ps`, `pscomppars`, `toi` — all 7 targets):** `0` confirmed or validated planets across all `7` hosts; all `7` appear strictly as unvalidated Planet Candidates (`TFOPWG = PC`).
2. **Live ExoFOP-TESS (TOIs, CTOIs, planet parameters, stellar companions, imaging, spectroscopy, time-series, and observing notes — all 7 targets):** All `7` hold `PC` dispositions with `0` active SG4 precision-RV campaigns and `0` detected close stellar companions. Archival reconnaissance spectra and SG1 ground transits are transparently disclosed: `TOI-4417` (`SMARTS/CHIRON`, `Magellan/MIKE`, `CHEOPS`, `LCO 1 m`), `TOI-6708` (`1` SOAR `TripleSpec4.1` spectrum, `7` SG1 ground transits including `LCO-SSO MuSCAT4` and `SPECULOOS-South`), `TOI-6779` (`1` `LCO-SSO MuSCAT4` full transit, `0` spectra), `TOI-6722` (`1` `LCO-SSO MuSCAT4` full transit, `0` spectra; originally flagged as CTOI `TIC 220524097.01` by Olmschenk et al. 2021), `TOI-4166` (`2` FLWO `TRES` recon spectra, `66 m/s` offset), `TOI-7084` (`3` FLWO `TRES` recon spectra), and `TOI-3300` (`1` Brierfield `0.36 m` $R_c$ full transit, `0` spectra).
3. **SIMBAD & ESA Gaia DR4/DR3 (astrometry, RVS, non-single-star, and variability tables — all 7 targets) + VizieR (`5` targets: `TOI-7084`, `TOI-6708`, `TOI-6779`, `TOI-4166`, `TOI-4417`):** `0` validation or confirmation references and `0` Gaia DR4 non-single-star orbital solutions across all `7` stars. For `TOI-6722` (`Gaia-TROI-00722`), Gaia DR4 `vari_planetary_transit` independently recovers the transit depth and period without prior peer-reviewed validation; for `TOI-4417` (`HD 146243`), SIMBAD's newest reference (`2025A&A...703A...8M`) is a population-level TESS radius-valley demographic study only.
4. **Live public precision-RV archive cone queries (`60''`–`90''` cones; `0` target science spectra found):**
   - **ESO Science Archive TAP (`dbo.raw` & `ivoa.ObsCore` — all 7 targets):** `0` precision RV spectra across all `7` targets (non-spectroscopic `ObsCore` rows — `GScat` catalog measurement on `TOI-6708` and `VIRCAM` image on `TOI-6779` — were verified non-RV).
   - **TNG / IA2 HARPS-N TAP, Keck Observatory Archive TAP (`koa_hires` & `koa_kpf`), and WIYN NEID Archive TAP (`neidl0` & `neidl2_all`) (`6` targets queried: `TOI-7084`, `TOI-6708`, `TOI-6779`, `TOI-4166`, `TOI-4417`, `TOI-6722`):** `0` spectra across all `6` targets. `TOI-3300` (`Dec = -82.55°`) lies geometrically below the horizons of La Palma, Mauna Kea, and Kitt Peak.
5. **Recent 2026 validation catalogs, automated FPP portals, bibliographic APIs, & community repositories:**
   - **RAVEN (Lafarga et al. 2026 — all 7 targets):** `0` validated entries across all `7` targets.
   - **Piccinini et al. (2026) & Escolà-Rodrigo et al. (2026) (`4` targets checked: `TOI-4166`, `TOI-4417`, `TOI-6722`, `TOI-3300`) and Sharma (2026) (`TOI-4417`):** `0` matches.
   - **`auto-fpp.com` live API (`5` targets queried: `TOI-7084`, `TOI-6708`, `TOI-6779`, `TOI-4166`, `TOI-4417`):** `0` validated entries (`TOI-4417.01` appears strictly as `status = "prepared"` with null FPP/NFPP; the other four return not-found).
   - **arXiv, Crossref, OpenAlex full-text & metadata, Zenodo (all 7 targets; DataCite also queried for `TOI-6708` & `TOI-6779`), Skydex (`macrogrants/skydex` `main`, `findings/code/`, and open PRs), & global GitHub code/repo search:** `0` competing validations, confirmations, or Skydex finding collisions. Non-blocking survey/demographic mentions (e.g., `TOI-7084` appearing in `eumemic/exoplanets` unvalidated candidate tables and broad TESS demographic lists; `TIC 467931774` appearing solely as an ancillary triage row in two unrelated Skydex eclipsing-companion code tables) were individually verified non-competing.

## Confidence & Caveats

**Formal planetary confirmation and official IAU nomenclature for all seven planets are explicitly deferred to community peer review and TFOP. Statistical validation does not constitute dynamical mass confirmation.**

- **Scoped substellar/VLMS boundaries on the three giant companions ($R_p > 8\,R_\oplus$):**
  - **`TOI-3300 b` ($11.55 \pm 0.60\,R_\oplus$, $1.030 \pm 0.053\,R_J$):** Exceeds Giacalone et al. (2021)'s $R_p < 8\,R_\oplus$ statistical-validation boundary. Validation applies **strictly against $> 0.10\,M_\odot$ stellar false positives**: because `TRICERATOPS` enforces $M_2 \ge 0.10\,M_\odot$ (`~105 MJup`) and assigns zero prior probability to `13–105 MJup` substellar/VLMS companions, archival AO/speckle and precision RVs are absent, Gaia DR4 RVS (Method 2 combined-CCF) is qualitative only, and the correlated-noise TESS ellipsoidal `95%` limit is `144.6 MJup` (`167.9 MJup` Keplerian), the full **`13–145 MJup` (`13–168 MJup` Keplerian) brown-dwarf and very-low-mass late-M-star dynamical window**—alongside a **`19.6%` `PTP` unresolved-companion dilution tail**—remains open pending southern echelle RVs and high-resolution imaging. In addition, an empirical compound stress test combining TIC v8.2 host parameters ($M_\star = 1.08\,M_\odot$) with full $\beta_{\mathrm{red}} = 1.552$ noise inflation reaches the `0.015` boundary ($\mathrm{FPP}_{\mathrm{mean}} = 0.01505$, median `0.01384`, `3/10` trials $> 0.015$).
  - **`TOI-6722 b` ($9.41 \pm 0.45\,R_\oplus$, $0.839 \pm 0.040\,R_J$):** Also exceeds `8 R⊕` with zero archival AO/speckle curves; Gaia DR4 RVS Method 2 is qualitative only and the correlated-noise TESS ellipsoidal `95%` ceiling is `240.1 MJup` (`384.7 MJup` at $3\sigma$), leaving the **`13–240 MJup` brown-dwarf and `80–105 MJup` VLMS dynamical window** open pending southern echelle RVs ($K_{\mathrm{pred}} = 31.6\,\mathrm{m\,s}^{-1}$).
  - **`TOI-6779 b` ($8.31 \pm 0.51\,R_\oplus$, $0.742 \pm 0.045\,R_J$):** Un-detrended TESS ellipsoidal modulation and Bayesian `49`-epoch Gaia DR4 RVS limits dynamically exclude $\ge 80\,M_J$ VLMS at `11.9–13.3σ` ($< 19.30\,M_J$ at `95%` RVS; $< 14.96\text{--}21.13\,M_J$ $3\sigma$ ellipsoidal), leaving **low-mass brown dwarfs (`~13–21 MJup`)** unexcluded pending precision RVs.
- **Imaging, activity, & neighbor-exclusion dependencies on the four sub-Saturn/sub-Neptune targets:**
  - **`TOI-4417 b`:** Omitting Gemini-S Zorro speckle raises $\mathrm{FPP}_{\mathrm{mean}}$ to `0.01366` (`4/10 > 0.015`), and the active K2V host ($P_{\mathrm{rot}} = 8.50\,\mathrm{d}$) requires activity modeling in future RV campaigns.
  - **`TOI-6708 b`:** Omitting Gemini-S Zorro speckle raises $\mathrm{FPP}_{\mathrm{mean}}$ to `0.109`; the unseen near-resonant perturber driving the `219.65`-day TTV requires joint RV and multi-epoch transit timing to constrain its period and mass.
  - **`TOI-4166 b`:** Validation requires both archival high-resolution imaging (no-contrast baseline $\mathrm{FPP} = 0.0252$) and the $14.26\sigma$ Bryson / $>13\sigma$ WCS TPF exclusion of `TIC 389777648` (`19.78''` SW; retaining it yields $\mathrm{NFPP} = 0.0196$).
  - **`TOI-7084 b`:** Validation requires Palomar PHARO AO (no-AO baseline $\mathrm{FPP} = 0.0240$); `2.0x` TRILEGAL scaling gives $\mathrm{FPP}_{\mathrm{mean}} = 0.00960$ (`2/10 > 0.015`), and residual $P(\mathrm{PTP}) = 8.05\%$ and $P(\mathrm{DTP}) = 7.77\%$ unresolved dilution branches motivate RV confirmation.

## Reproducibility

Run `python3 findings/code/tess-validated-exoplanets-2026-12-19/verify.py --offline` to verify the bundled phase-folded transit curves for all `7` planets in [`folds.json`](code/tess-validated-exoplanets-2026-12-19/folds.json) and the [`catalog.csv`](code/tess-validated-exoplanets-2026-12-19/catalog.csv) table, or omit `--offline` (`--tic <ID>` or `--all`) to download and verify public NASA MAST TESS SPOC 120-s light curves directly. Full archival technical preprints, MCMC posterior chains, contrast curves, provenance manifests, and strictly future `2026–2028` transit ephemerides are permanently archived under the seven live Zenodo DOIs linked above.

## Corrections


- 2026-12-30: **TOI-4166.01** measured again with one program, batch 8 of the catalogue, https://doi.org/10.5281/zenodo.25786379 (first published 2026-12-18, 10.5281/zenodo.25397246). Period 5.23605 d then, 5.23605 d now; radius 2.96 Earth radii then, 2.93 Earth radii now; FPP 0.53 %, NFPP below 0.0001 %. Record: https://github.com/dlab-anton/validated-exoplanets/tree/5b4c7600e0f1d062e127dd79556ffa7068f363d9/stars/TOI-4166_TIC-389777651
- 2026-12-30: **TOI-4417.01** measured again with one program, batch 8 of the catalogue, https://doi.org/10.5281/zenodo.25786379 (first published 2026-12-18, 10.5281/zenodo.25399022). Period 5.25746 d then, 5.25746 d now; radius 3.06 Earth radii then, 2.95 Earth radii now; FPP 0.04 %, NFPP below 0.0001 %. Record: https://github.com/dlab-anton/validated-exoplanets/tree/5b4c7600e0f1d062e127dd79556ffa7068f363d9/stars/TOI-4417_TIC-208297760
