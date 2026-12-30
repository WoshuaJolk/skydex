---
id: tess-validated-exoplanets-2026-12-17
name: Seven Statistically Validated TESS Exoplanets (TOI-2089 b, TOI-5519 b, TOI-280 b, TOI-790 b, TOI-5701 b, TOI-2101 b, TOI-7910 b)
batch_count: 7
short_description: 7 statistically validated TESS exoplanets (1.45–5.59 R⊕, P = 5.85–77.48 d) across 7 live Zenodo preprints
subtitle: Pure unboosted M = 1 TRICERATOPS validations (FPP = 4.5e-5 to 0.0079, NFPP <= 9.6e-5) · Led by 50 d CVZ sub-Neptune TOI-2089 b
claim: 'Public NASA TESS SPOC photometry (and 14.64-year joint Kepler + TESS photometry for TOI-7910 b / KOI-76.01), archival high-resolution speckle and adaptive-optics contrast curves, reconnaissance spectroscopy, Target Pixel File centroid tests, and ESA Gaia DR4 astrometry and RVS statistically validate seven prior unvalidated TESS Objects of Interest under pure unboosted single-planet (M = 1) TRICERATOPS priors (FPP = 4.48e-5 to 0.007934, NFPP <= 9.6e-5 across cataloged neighbors within 60 arcsec): TOI-2089 b (TOI-2089.01, P = 49.994901 d, 3.13 R⊕, 37 CVZ sectors), TOI-5519 b (TOI-5519.01, P = 5.851145 d, 1.45 R⊕ rocky super-Earth at 37.56 pc), TOI-280 b (TOI-280.01, P = 10.184209 d, 2.58 R⊕ at 100.3 pc), TOI-790 b (strictly TOI-790.02, P = 41.017492 d, 2.44 R⊕; distinct from unvalidated outer PC TOI-790.01 currently aliased as TOI-790b in SIMBAD), TOI-5701 b (TOI-5701.01, P = 15.076256 d, 3.07 R⊕), TOI-2101 b (TOI-2101.01, P = 9.075303 d, 2.47 R⊕, 34 CVZ sectors), and TOI-7910 b (TOI-7910.01
  / KOI-76.01, P = 77.480005 d, 5.59 R⊕ warm sub-Saturn). All seven archival technical preprints and deterministic reproducibility bundles are published on Zenodo (10.5281/zenodo.25309209, 25310748, 25314828, 25320174, 25322312, 25387391, 25387343). Formal planetary confirmation and official IAU nomenclature are explicitly deferred to community peer review and TFOP. Statistical validation does not constitute dynamical mass confirmation.'
claim_type: confirmation
kind: exoplanet
moving: false
discoverer: Anton Wilhelm Doos (@dlab-anton)
discovered_date: '2026-12-17'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  blink_surveys:
  - dss2
  - ps1
  - unwise
coords:
  ra_deg: 267.307163
  dec_deg: 54.41593
identifiers:
- TOI-2089 b
- TOI-5519 b
- TOI-280 b
- TOI-790 b
- TOI-5701 b
- TOI-2101 b
- TOI-7910 b
- TOI-2089.01
- TOI-5519.01
- TOI-280.01
- TOI-790.02
- TOI-5701.01
- TOI-2101.01
- TOI-7910.01
- TIC 341815197
- TIC 443582629
- TIC 42054565
- TIC 308994098
- TIC 43276438
- TIC 165527918
- TIC 270619211
- KOI-76.01
- KIC 9955262
- CD-63 391
- Gaia DR4 1417332679330555008
- Gaia DR4 3790940346805699712
- Gaia DR4 5011437114502355712
- Gaia DR4 5277235112690260864
- Gaia DR4 1353107357589696512
- Gaia DR4 1416938611786587776
- Gaia DR4 2128195327832597120
- UCAC4 434-054886
- CD-37 610
- TYC 3075-58-1
- TYC 3889-1600-1
- TYC 3556-90-1
summary_rows:
- label: validated batch
  value: 7 TESS exoplanets
  dim: Pure unboosted M = 1 TRICERATOPS (FPP 4.5e-5 to 0.0079, NFPP <= 9.6e-5)
- label: lead spotlight
  value: TOI-2089 b · 49.995 d
  dim: 3.13 R⊕ · 445 K (A_B=0) · 37 CVZ sectors · SNR = 25.1 · FPP = 6.7e-4
- label: nearest rocky
  value: TOI-5519 b · 37.56 pc
  dim: M3V dwarf · 1.45 R⊕ · P = 5.851 d · FPP = 4.48e-5 (NFPP = 0.0)
- label: brightest hosts
  value: TOI-790 b & TOI-280 b
  dim: T = 8.99 (CD-63 391, 41.0 d) & T = 10.00 (CD-37 610, 100 pc, 10.2 d)
- label: longest baseline
  value: TOI-7910 b · 14.64 yr
  dim: KOI-76.01 · 16 Kepler + 4 TESS transits · 77.48 d · 5.59 R⊕ sub-Saturn
- label: warm sub-Neptunes
  value: TOI-5701 b & TOI-2101 b
  dim: 15.08 d (3.07 R⊕, FPP 0.0018) & 9.08 d (2.47 R⊕, 34 CVZ sectors, FPP 0.0033)
- label: Zenodo archives
  value: 7 live DOIs (HTTP 200)
  dim: Individual preprints, MCMC chains, contrast curves, & ephemerides in catalog.csv
viewer_data:
  plot:
    mode: phase
    title: TOI-2089 b (lead spotlight) — TESS-SPOC 17-transit phase-folded light curve (P = 49.994901 d)
    x_label: Time from mid-transit (hours)
    y_label: Relative flux (ppm)
    y_ref: 0
    series:
    - label: TOI-2089 b SPOC PDCSAP (binned)
      points:
      - - -8.71
        - 70.9
        - 160.8
      - - -8.129
        - 68.0
        - 161.6
      - - -7.548
        - 55.1
        - 159.5
      - - -6.968
        - 30.4
        - 161.1
      - - -6.387
        - -46.2
        - 160.4
      - - -5.806
        - -107.7
        - 160.1
      - - -5.226
        - 91.7
        - 160.0
      - - -4.645
        - 60.0
        - 162.1
      - - -4.065
        - -228.8
        - 160.7
      - - -3.484
        - -299.6
        - 158.9
      - - -2.903
        - -187.4
        - 160.4
      - - -2.323
        - -1143.7
        - 160.2
      - - -1.742
        - -1435.9
        - 160.4
      - - -1.161
        - -1674.6
        - 159.5
      - - -0.581
        - -1759.4
        - 159.9
      - - 0.0
        - -1497.9
        - 159.8
      - - 0.581
        - -1225.3
        - 158.9
      - - 1.161
        - -1594.2
        - 159.9
      - - 1.742
        - -1296.0
        - 159.6
      - - 2.323
        - -1149.9
        - 160.1
      - - 2.903
        - 111.0
        - 160.5
      - - 3.484
        - 23.2
        - 160.3
      - - 4.065
        - -54.9
        - 160.4
      - - 4.645
        - -62.9
        - 159.5
      - - 5.226
        - -226.7
        - 159.9
      - - 5.806
        - -322.9
        - 160.1
      - - 6.387
        - 90.2
        - 160.5
      - - 6.968
        - 8.4
        - 160.6
      - - 7.548
        - -99.1
        - 159.3
      - - 8.129
        - -49.5
        - 161.1
      - - 8.71
        - 90.9
        - 160.0
    - label: TOI-2089 b SPOC SAP (binned)
      points:
      - - -8.71
        - 138.4
        - 166.1
      - - -8.129
        - 76.4
        - 166.9
      - - -7.548
        - 83.1
        - 164.7
      - - -6.968
        - 4.9
        - 166.4
      - - -6.387
        - -10.1
        - 165.7
      - - -5.806
        - -79.6
        - 165.4
      - - -5.226
        - 128.6
        - 165.3
      - - -4.645
        - 133.1
        - 167.4
      - - -4.065
        - -212.7
        - 166.0
      - - -3.484
        - -228.9
        - 164.2
      - - -2.903
        - -67.0
        - 165.6
      - - -2.323
        - -1024.3
        - 165.5
      - - -1.742
        - -1292.4
        - 165.7
      - - -1.161
        - -1562.6
        - 164.7
      - - -0.581
        - -1660.9
        - 165.2
      - - 0.0
        - -1395.4
        - 165.1
      - - 0.581
        - -1261.4
        - 164.1
      - - 1.161
        - -1619.3
        - 165.2
      - - 1.742
        - -1300.7
        - 164.8
      - - 2.323
        - -1140.2
        - 165.4
      - - 2.903
        - 56.7
        - 165.8
      - - 3.484
        - -18.8
        - 165.6
      - - 4.065
        - -53.0
        - 165.6
      - - 4.645
        - -102.6
        - 164.8
      - - 5.226
        - -223.6
        - 165.2
      - - 5.806
        - -384.3
        - 165.4
      - - 6.387
        - 59.7
        - 165.8
      - - 6.968
        - -26.4
        - 165.9
      - - 7.548
        - -164.0
        - 164.5
      - - 8.129
        - -104.1
        - 166.4
      - - 8.71
        - 95.7
        - 165.2
reproduce:
  command: python3 findings/code/tess-validated-exoplanets-2026-12-17/verify.py --offline
  files:
  - path: findings/code/tess-validated-exoplanets-2026-12-17/catalog.csv
    label: Machine-readable catalog of all 7 planets (coordinates, host/transit parameters, FPP/NFPP, credits, & Zenodo DOIs)
  - path: findings/code/tess-validated-exoplanets-2026-12-17/folds.json
    label: Real red-noise-scaled binned phase-folded transit light curves for all 7 planets
  - path: findings/code/tess-validated-exoplanets-2026-12-17/verify.py
    label: Standalone offline & live MAST SPOC transit verification script
  repo: null
  data_inputs: Public NASA MAST TESS SPOC 120-s and FFI light curves & Target Pixel Files (plus Kepler PDCSAP/TPFs for KIC 9955262), archival ExoFOP-TESS speckle/AO contrast curves (Gemini-N 'Alopeke, Gemini-S Zorro, Palomar PHARO, WIYN NESSI/DSSI, MMT ARIES, SOAR HRCam, Lick ShARCS, SAI-2.5m), archival reconnaissance spectra (FLWO TRES, Keck HIRES, SMARTS CHIRON, Shane Kast, NOT FIES), and ESA Gaia DR4/DR3 astrometry and RVS.
credit:
  observed_by: NASA TESS & Kepler Missions (SPOC, QLP), Gemini-N 'Alopeke / Gemini-S Zorro (S. Howell, E. Furlan, C. Clark), Palomar PHARO (D. Ciardi et al.), WIYN NESSI/DSSI (S. Howell, M. Everett), SOAR HRCam (C. Ziegler), MMT ARIES, Lick ShARCS (C. Dressing, S. Giacalone), SAI-2.5m (B. Safonov), FLWO TRES (D. Latham, A. Bieryla), Shane Kast (A. Burgasser), SMARTS CHIRON, NOT FIES (L. Buchhave), Keck HIRES (H. Isaacson, A. Howard), LCO-CTIO (R. Schwarz), and ESA Gaia
  measured_by: Anton Wilhelm Doos (@dlab-anton)
  found_by: TESS Science Office / SPOC and NASA Kepler (prior TOI/KOI Planet Candidates); statistically validated by Anton Wilhelm Doos (@dlab-anton)
data:
  survey: NASA TESS (SPOC & QLP), NASA Kepler (TOI-7910 b), ExoFOP-TESS archival high-resolution imaging & recon spectroscopy, ESA Gaia DR4/DR3
  release: TESS Sectors 1–107, Kepler Q1–Q17 (KIC 9955262), ExoFOP-TESS (2026), Gaia DR4/DR3
  usage_rules: Public NASA MAST, ExoFOP-TESS, and ESA Gaia archive data
known_check:
  date: '2026-12-17'
  sources:
  - NASA Exoplanet Archive (ps, pscomppars, toi, and keplernames/cumulative for KOI-76.01)
  - ExoFOP-TESS (TOIs, CTOIs, planet parameters, stellar companions, imaging, spectroscopy, SG4/SG1 records, observing notes)
  - SIMBAD (Harvard CfA TAP & catalog identifiers/bibliography, incl. explicit TOI-790b alias disambiguation)
  - ESA Gaia DR4 & DR3 (astrometry, RVS, and NSS & variability tables)
  - VizieR archival catalogs (Brandt 2021 HGCA, Kervella et al. 2022 PMa, Morton et al. 2016, Valizadegan et al. 2023)
  - ESO Science Archive TAP (all 7 targets)
  - 'TNG/IA2 HARPS-N TAP (6 targets: TOI-5519, TOI-2089, TOI-5701, TOI-2101, TOI-7910, TOI-280)'
  - 'Keck Observatory Archive TAP koa_hires & koa_kpf (5 targets: TOI-2089, TOI-5701, TOI-2101, TOI-7910, TOI-280)'
  - WIYN NEID Archive TAP neidl0 & neidl2_all (TOI-2101, TOI-280)
  - 2026 validation catalogs & automated portals (RAVEN / Lafarga et al. 2026, Piccinini et al. 2026, Escolà-Rodrigo et al. 2026, Sharma 2026, and auto-fpp.com for TOI-2101 & TOI-280)
  - Eumemic public TESS transit catalogs
  - arXiv API, Crossref REST API, DataCite API, OpenAlex full-text & metadata search, Zenodo API
  - Skydex published findings, code CSVs, live endpoints, & open pull requests; global GitHub code & repository search
  result: All 7 targets are confirmed unvalidated prior TESS/Kepler Planet Candidates (NASA EA ps = 0, pscomppars = 0; ExoFOP TFOPWG disp = PC) with 0 prior peer-reviewed statistical validations or dynamical confirmations across all queried archives, literature catalogs, and repositories; 0 Skydex collisions across existing findings. SIMBAD TOI-790b disambiguation documented explicitly.
reported_to: '7 live Zenodo archival preprints & reproducibility bundles: 10.5281/zenodo.25309209 (TOI-790 b), 10.5281/zenodo.25310748 (TOI-5519 b), 10.5281/zenodo.25314828 (TOI-2089 b), 10.5281/zenodo.25320174 (TOI-5701 b), 10.5281/zenodo.25322312 (TOI-2101 b), 10.5281/zenodo.25387391 (TOI-7910 b v1.0.1), 10.5281/zenodo.25387343 (TOI-280 b v1.1.0)'
---

## Summary

I present a unified batch release of **seven independent, pure unboosted ($M = 1$) statistical validations** of previously unvalidated TESS Objects of Interest — spanning one nearby M-dwarf rocky super-Earth (`TOI-5519 b`), five temperate-to-warm sub-Neptunes (`TOI-2089 b`, `TOI-280 b`, `TOI-790 b`, `TOI-5701 b`, `TOI-2101 b`), and one 14.64-year joint *Kepler*–TESS warm sub-Saturn (`TOI-7910 b` / `KOI-76.01`) — each backed by its own live archival technical preprint and deterministic reproducibility bundle on Zenodo. Every planet clears both the unboosted single-planet false-positive threshold ($\mathrm{FPP}_{M=1} < 0.015$) and the cataloged-neighbor threshold ($\mathrm{NFPP}_{<60''} < 0.001$) using public NASA TESS SPOC photometry (plus *Kepler* Q1–Q17 for `TOI-7910 b`), archival high-resolution speckle/AO contrast curves, Target Pixel File (TPF) difference-image centroids, reconnaissance spectroscopy, and ESA Gaia DR4 astrometry and RVS.

I explicitly credit the TESS Science Office / SPOC and NASA *Kepler* teams for alerting all seven prior Planet Candidates, together with the community observers whose public ExoFOP-TESS high-resolution imaging, reconnaissance spectra, and ground-based time-series records enabled these validations (detailed per system in `catalog.csv` and each Zenodo preprint).

**Author:** Anton Wilhelm Doos (`@dlab-anton`, ORCID `0009-0003-5639-9452`).

## Validated Batch Catalog

Full coordinates, host parameters, ephemerides, uncertainties, imaging summaries, credits, and concept DOIs are archived in [`catalog.csv`](code/tess-validated-exoplanets-2026-12-17/catalog.csv). All equilibrium temperatures below are reported at zero Bond albedo ($A_B = 0$; $A_B = 0.3$ values are also listed in `catalog.csv`):

| Planet | TOI / Alias | TIC | Host ($T$ mag, $d$) | $P$ (d) | $R_p$ ($R_\oplus$) | $T_{\mathrm{eq}}$ (K) | $\mathrm{SNR}_\beta$ ($N_{\mathrm{tr}}$) | $\mathrm{FPP}_{M=1}$ / $\mathrm{NFPP}_{<60''}$ | Zenodo Preprint |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| **TOI-2089 b** *(lead)* | TOI-2089.01 | `341815197` | G7/K ($11.55$, $188.9\,\mathrm{pc}$) | `49.994901` | `3.13` | `444.5` | `25.1` (`17`) | `6.70e-4` / `5.04e-8` | [10.5281/zenodo.25314828](https://doi.org/10.5281/zenodo.25314828) |
| **TOI-5519 b** | TOI-5519.01 | `443582629` | M3V ($11.71$, $37.6\,\mathrm{pc}$) | `5.851145` | `1.45` | `472.2` | `7.9` (`14`) | `4.48e-5` / `0.0` | [10.5281/zenodo.25310748](https://doi.org/10.5281/zenodo.25310748) |
| **TOI-280 b** | TOI-280.01 | `42054565` | G8V/K0V ($10.00$, $100.3\,\mathrm{pc}$) | `10.184209` | `2.58` | `784.1` | `16.4` (`16`) | `6.40e-4` / `0.0` | [10.5281/zenodo.25387343](https://doi.org/10.5281/zenodo.25387343) |
| **TOI-790 b** | TOI-790.02 | `308994098` | F3–F4V ($8.99$, $167.7\,\mathrm{pc}$) | `41.017492` | `2.44` | `777.3` | `10.5` (`14`) | `2.58e-3` / `9.60e-5` | [10.5281/zenodo.25309209](https://doi.org/10.5281/zenodo.25309209) |
| **TOI-5701 b** | TOI-5701.01 | `43276438` | F8V/F9V ($10.36$, $198.4\,\mathrm{pc}$) | `15.076256` | `3.07` | `875.7` | `12.2` (`10`) | `1.77e-3` / `0.0` | [10.5281/zenodo.25320174](https://doi.org/10.5281/zenodo.25320174) |
| **TOI-2101 b** | TOI-2101.01 | `165527918` | G5V ($10.64$, $178.8\,\mathrm{pc}$) | `9.075303` | `2.47` | `920.1` | `19.8` (`30`) | `3.29e-3` / `0.0` | [10.5281/zenodo.25322312](https://doi.org/10.5281/zenodo.25322312) |
| **TOI-7910 b** | TOI-7910.01 / KOI-76.01 | `270619211` | F6V/F7V ($9.75$, $238.8\,\mathrm{pc}$) | `77.480005` | `5.59` | `621.2` | `45.3` (`20`) | `7.93e-3` / `1.00e-6` | [10.5281/zenodo.25387391](https://doi.org/10.5281/zenodo.25387391) |

## Target Highlights & SIMBAD `TOI-790b` Disambiguation

- **Lead spotlight — TOI-2089 b (`TIC 341815197`, shown in sky plate and phase plot):** A `50.0`-day temperate sub-Neptune ($R_p = 3.133^{+0.243}_{-0.240}\,R_\oplus$, $S_{\mathrm{inc}} = 6.50\,S_\oplus$, $T_{\mathrm{eq}} = 444.5\,\mathrm{K}$ at $A_B = 0$) observed across `37` Northern TESS Continuous Viewing Zone (CVZ) SPOC 2-min sectors (`17` transits; `PDCSAP` depth $1476.8 \pm 52.9\,\mathrm{ppm}$, $\mathrm{SNR}_\beta = 25.14$; `SAP` $1423.0 \pm 52.2\,\mathrm{ppm}$). TPF difference-image centroids across `6` sectors place the transit within $0.162''$ ($0.21\sigma$, $3\sigma < 5.09''$) of the host, clearing the nearest Gaia DR4 neighbor at $30.37''$. Gemini-N `'Alopeke` 832 nm speckle yields unboosted $\mathrm{FPP} = 0.000670 \pm 0.000407$ and $\mathrm{NFPP} = 5.04 \times 10^{-8}$.
- **Explicit SIMBAD `TOI-790b` disambiguation (`TIC 308994098` / `CD-63 391`):** SIMBAD currently lists the string `TOI-790b` as an alias for the **unvalidated outer ExoFOP Planet Candidate `TOI-790.01`** ($P = 199.58\,\mathrm{d}$, $R_p \approx 6.99\,R_\oplus$). In contrast, my Zenodo preprint [`10.5281/zenodo.25309209`](https://doi.org/10.5281/zenodo.25309209) statistically validates **strictly the inner candidate `TOI-790.02` ($P = 41.017492\,\mathrm{d}$, $R_p = 2.441^{+0.139}_{-0.131}\,R_\oplus$)**, designated **TOI-790 b** as the first validated planet in a system with zero confirmed planets on the NASA Exoplanet Archive (`ps = 0`, `pscomppars = 0`). The outer candidates `TOI-790.01` ($P = 199.58\,\mathrm{d}$) and `TOI-790.03` ($P \approx 726.94\,\mathrm{d}$) lie outside `TRICERATOPS`'s $P \le 50\,\mathrm{d}$ domain, are strictly masked during detrending, and are **excluded** from validation.
- **Nearby M3V super-Earth `TOI-5519 b` (`37.56 pc`):** Radius-inferred rocky super-Earth ($1.449^{+0.106}_{-0.098}\,R_\oplus$, $P = 5.851145\,\mathrm{d}$, $14$ canonical SPOC transits across `5` sectors) validated at $\mathrm{FPP} = 4.48 \times 10^{-5}$ ($\mathrm{NFPP} = 0.0$) with Gemini-N `'Alopeke` 832 nm speckle (`964×` suppression over no-speckle baseline), `4` FLWO `TRES` reconnaissance spectra, and Shane 3 m `Kast` M3V classification.
- **Bright `100.3 pc` sub-Neptune `TOI-280 b` (`T = 10.00`, `V = 10.62`):** `16` complete SPOC 2-min transits over a `2,905`-day baseline (`7` sectors: `3, 30, 97, 104–107`), validated at $\mathrm{FPP} = 0.000640 \pm 0.000241$ ($\mathrm{NFPP} = 0.0$, after removing confirmed MAST TIC v8.2 `ARTIFACT` `TIC 42054566` from the star field) with Gemini-N `'Alopeke` 832 nm speckle, `3` SMARTS `CHIRON` reconnaissance spectra, and `49` Gaia DR4 RVS transits ($\mathrm{TSM} = 36.7\text{–}55.2$, $K_{\mathrm{RV}} \approx 2.1\text{–}3.2\,\mathrm{m\,s}^{-1}$).
- **Warm sub-Neptunes `TOI-5701 b` & `TOI-2101 b`:** `TOI-5701 b` (`F8V/F9V`, $P_{\mathrm{rot}} = 4.02\,\mathrm{d}$, $v\sin i = 16.0\,\mathrm{km\,s}^{-1}$, `6` TESS sectors, `10` transits) reaches $\mathrm{FPP} = 0.00177 \pm 0.00025$ with Palomar `PHARO` Br-$\gamma$ AO + WIYN `NESSI` speckle; `TOI-2101 b` (`G5V`, `34` Northern CVZ sectors, `30` quiet-sky / `70` total edge-guarded transits) reaches $\mathrm{FPP} = 0.00329 \pm 0.00076$ with Gemini-N `'Alopeke` 832 nm speckle and `5` additional contrast curves.
- **14.64-year *Kepler* + TESS warm sub-Saturn `TOI-7910 b` (`KOI-76.01` / `KIC 9955262`):** Combines `16` *Kepler* transits and `4` TESS transits across `8` TESS sectors ($P = 77.480005\,\mathrm{d}$, $R_p = 5.590 \pm 0.330\,R_\oplus$, $a = 0.382\,\mathrm{AU}$, `8` archival AO/speckle curves including Palomar `PHARO`, MMT `ARIES`, and WIYN `DSSI`), yielding $\mathrm{FPP} = 0.00793 \pm 0.00146$ MC SE (median `0.00450`; WIYN 562 nm `0.00668`), resolving a legacy SIMBAD `EB*` tag and saturation-induced *Kepler* DR25 odd/even flag while fully excluding a bound $14.74''$ comoving M-dwarf (`3.71 px` outside the *Kepler* aperture).

## Prior-art & Novelty Check

On **2026-12-16 and 2026-12-17 UTC**, I audited all primary stellar, TOI, KOI/KIC, TIC, 2MASS, Tycho, UCAC4, CD/CPD, and Gaia DR2/DR3/DR4 aliases for every target across the external databases, precision-RV archives, and literature catalogs actually queried for each system, confirming **zero prior statistical validations or dynamical confirmations**:

1. **NASA Exoplanet Archive (`ps`, `pscomppars`, `toi`, plus `keplernames` & `cumulative` for `TOI-7910 b`):** `0` confirmed or validated planets across all `7` hosts; all `7` appear strictly as unvalidated Planet Candidates (`TFOPWG = PC`; `KOI-76.01` listed as `CANDIDATE` with null `kepler_name`).
2. **Live ExoFOP-TESS (TOIs, CTOIs, planet parameters, stellar companions, imaging, spectroscopy, ground follow-up, and observing notes):** All `7` targets hold `PC/PC` dispositions with `0` detected close stellar companions. Archival reconnaissance spectra and non-competing records are transparently disclosed per system: `TOI-2089` (`2` FLWO `TRES`, `1` proprietary `2026-03-25` Keck `HIRES` recon spectrum, `0` SG4 campaigns); `TOI-5519` (`4` FLWO `TRES`, `1` Shane `Kast`, `0` SG4); `TOI-280` (`3` SMARTS `CHIRON` recon, `1` `2023-11-08` CHEOPS GTO filler observation, `0` SG4); `TOI-790` (`2` unpublished MINERVA-Australis recon spectra; ExoFOP TTF comments note active SG4 monitoring across the multi-candidate system); `TOI-5701` (`2` FLWO `TRES`, `0` SG4); `TOI-2101` (`2` FLWO `TRES`, `1` archival `2020-08-11` Keck `HIRES` template, `0` SG4); `TOI-7910` (`5` archival `2009–2012` NOT `FIES` / FLWO `TRES` / Keck `HIRES` recon spectra, `0` SG4).
3. **SIMBAD (Harvard CfA TAP / ASCII):** Checked for all `7` hosts — `0` exoplanet validation or confirmation papers. For `TOI-790`, SIMBAD's `TOI-790b` alias points strictly to unvalidated outer candidate `TOI-790.01`, not validated `TOI-790.02`; for `TOI-7910` (`KIC 9955262`), the legacy `EB*` tag traces to early single-eclipse *Kepler* EB lists (Slawson et al. 2011; Kirk et al. 2016; flagged `"Noisy. Exoplanet?"` by Gaulme & Guzik 2019).
4. **ESA Gaia DR4 & DR3 (astrometry, RVS, and NSS/variability tables) & VizieR (`Brandt 2021 HGCA`, `Kervella et al. 2022 PMa`, `Morton et al. 2016`, `Valizadegan et al. 2023`):** `0` Gaia DR4 NSS two-body orbits across all `7` stars. For `TOI-7910 b` (`KOI-76.01`), Morton et al. (2016, `J/ApJ/822/86/table6`) explicitly did **not** validate the candidate (`Disp = CA`, no Kepler number, `sos = 0.01 < 0.10`), Valizadegan et al. (2023, `J/AJ/166/28/table11`) retained it as unvalidated (`validated = False`), and Battley et al. (2021) reported TESS ephemeris refinement only. For `TOI-280.01`, Giacalone et al. (2021) Table 6 listed it strictly as an unvalidated Sector 3 candidate without contrast curves (`FPP = 0.06`, `NFPP = 1.39e-3`).
5. **Live public precision-RV archive cone queries (`0` active PI science RV campaigns found):**
   - **ESO Science Archive TAP** (all `7` targets): `0` spectra across all `7` targets.
   - **TNG / IA2 HARPS-N TAP** (`6` targets queried: `TOI-5519`, `TOI-2089`, `TOI-5701`, `TOI-2101`, `TOI-7910`, `TOI-280`): `0` science spectra.
   - **Keck Observatory Archive TAP (`koa_hires` & `koa_kpf`, `60"` cone)** (`5` targets queried: `TOI-2089`, `TOI-5701`, `TOI-2101`, `TOI-7910`, `TOI-280`): `0` KPF science visits (`TOI-2101` has `3` consecutive `154 s` frames from a single `16.6 min` `kpfeng` engineering test on `2025-07-09` plus `1` archival `2020-08-11` `48 s` HIRES template; `TOI-7910` has `1` archival `2012-05-26` `31 s` non-iodine HIRES exposure; `TOI-2089` has `0` public HIRES / `1` proprietary `2026-03-25` HIRES recon record; `TOI-5701` and `TOI-280` have `0` HIRES and `0` KPF).
   - **WIYN NEID Archive TAP (`neidl0` & `neidl2_all`, `60"` cone)** (queried for `TOI-2101` and `TOI-280`): `0` frames.
6. **Recent 2026 validation catalogs, automated FPP portals, literature APIs, & code repositories:**
   - **RAVEN (Lafarga et al. 2026, all 4 tables):** `0` validated entries across all `7` planets (`TOI-5519.01` appears only as vetted-not-validated with `prob_raven = 0.9468 < 0.99`; `TOI-2101.01` appears only in `vet_table.csv` with `prob_positional = 0.9783 < 0.99`).
   - **Piccinini et al. (2026), Escolà-Rodrigo et al. (2026), Sharma (2026, where queried), & Eumemic catalogs:** `0` prior validations across all `7` targets.
   - **`auto-fpp.com` live API** (queried for `TOI-2101` and `TOI-280`): `0` hits for `TOI-2101`; `TOI-280.01` classified strictly as `Inconclusive` (`NFPP = 1.31e-3 > 1e-3`, unvalidated).
   - **arXiv, Crossref, DataCite, OpenAlex, Zenodo, Skydex (`macrogrants/skydex` `main`, `findings/code/`, and open PRs), & global GitHub search:** `0` competing validations or confirmations across all `7` targets (all non-blocking catalog mentions — such as Dzygunenko et al. 2026 recording the `4.07 d` rotational modulation of `TIC 43276438`, Nabbie et al. 2026 TTV catalog, and survey/metallicity tables — were individually triaged).

## Confidence & Caveats

**Formal planetary confirmation and official IAU nomenclature for all seven planets are explicitly deferred to community peer review and TFOP. Statistical validation does not constitute dynamical mass confirmation.**

- **System-specific scoping & follow-up notes:**
  - **`TOI-790 b` (`TOI-790.02`):** Validation applies strictly to `TOI-790.02`; outer siblings `TOI-790.01` (currently aliased as `TOI-790b` in SIMBAD) and `TOI-790.03` remain unvalidated candidates outside `TRICERATOPS`'s $P \le 50\,\mathrm{d}$ domain.
  - **`TOI-2089 b`:** Nominal `17`-epoch TTV scatter is driven solely by ingress-distorted Epoch `-2` (Sector 50); excluding Epoch `-2` yields a null linear ephemeris (`p = 0.636` `PDCSAP`, `p = 0.833` `SAP`).
  - **`TOI-280 b`:** High impact parameter ($b = 0.836 \pm 0.016$) remains strictly non-grazing ($P[b + R_p/R_\star \ge 1] = 0.0$) under both fixed and free stellar-density fits, with flat-bottomed trapezoid morphology ($T_{23}/T_{14} = 0.821$ MCMC).
  - **`TOI-5701 b` & `TOI-7910 b`:** Both orbit rapidly rotating F-type hosts (`TOI-5701`: $v\sin i = 16.0\,\mathrm{km\,s}^{-1}$, $P_{\mathrm{rot}} = 4.02\,\mathrm{d}$; `TOI-7910`: $v_{\mathrm{broad}} = 37.1\,\mathrm{km\,s}^{-1}$, $P_{\mathrm{rot}} \approx 2.1\text{–}2.3\,\mathrm{d}$), making precision-RV mass measurement challenging compared with the quieter hosts `TOI-280`, `TOI-5519`, `TOI-2101`, and `TOI-2089`. For `TOI-7910 b`, the photoeccentric duration ratio ($\xi_{\mathrm{obs}} = 0.877$) favors mild non-zero eccentricity across all five realistic eccentricity priors ($\mathrm{FPP} \le 0.00624$), whereas an unphysical $e \equiv 0$ delta-function prior at $P = 77.5\,\mathrm{d}$ yields $\mathrm{FPP} = 0.0355$.
  - **Independent diagnostics:** Gaia DR4–DR3 2D proper-motion-anomaly likelihood ratios and companion-injection completeness analyses are reported strictly as orthogonal diagnostics in each preprint and are never multiplied into the canonical unboosted ($M = 1$) `TRICERATOPS` FPP values.

## Reproducibility

Run `python3 findings/code/tess-validated-exoplanets-2026-12-17/verify.py --offline` to verify the bundled red-noise-scaled binned transit curves for all `7` planets in [`folds.json`](code/tess-validated-exoplanets-2026-12-17/folds.json) and the [`catalog.csv`](code/tess-validated-exoplanets-2026-12-17/catalog.csv) table, or omit `--offline` (`--tic <ID>` or `--all`) to download and verify public NASA MAST TESS SPOC 120-s light curves directly. Full archival technical preprints, MCMC posterior chains, contrast curves, and strictly future `2027–2028` transit ephemerides are permanently archived under the seven live Zenodo DOIs linked above.
## Corrections

- 2026-12-18: Updated `TOI-280 b` to Zenodo `v1.1.0` ([`10.5281/zenodo.25387343`](https://doi.org/10.5281/zenodo.25387343), Concept DOI `10.5281/zenodo.25328540`) after removing confirmed MAST TIC v8.2 catalog `ARTIFACT` `TIC 42054566` (`4.67"`, zero Gaia DR3/DR4 counterparts) from the `TRICERATOPS` star field and rerunning all 70 realizations (`FPP = 6.723e-4 -> 6.395e-4`, `NFPP = 3.28e-5 -> 0.0`; all adopted planetary parameters unchanged). Updated `TOI-7910 b` to Zenodo `v1.0.1` ([`10.5281/zenodo.25387391`](https://doi.org/10.5281/zenodo.25387391), Concept DOI `10.5281/zenodo.25322613`) with a corrected Figure 4b title and caption distinguishing adopted `NFPP <= 10^-6` from the `10`-minute red-noise stress-test `NFPP = 1.83e-3` (all adopted parameters and validation verdicts unchanged).
- 2026-12-30: **TOI-2089.01** measured again with one program, batch 8 of the catalogue, https://doi.org/10.5281/zenodo.25786379 (first published 2026-12-17, 10.5281/zenodo.25314828). Period 49.99490 d then, 49.99490 d now; radius 3.13 Earth radii then, 3.07 Earth radii now; FPP 0.12 %, NFPP below 0.0001 %. Record: https://github.com/dlab-anton/validated-exoplanets/tree/5b4c7600e0f1d062e127dd79556ffa7068f363d9/stars/TOI-2089_TIC-341815197
- 2026-12-30: **TOI-2101.01** measured again with one program, batch 8 of the catalogue, https://doi.org/10.5281/zenodo.25786379 (first published 2026-12-17, 10.5281/zenodo.25322312). Period 9.07530 d then, 9.07530 d now; radius 2.47 Earth radii then, 2.45 Earth radii now; FPP 0.35 %, NFPP below 0.0001 %. Record: https://github.com/dlab-anton/validated-exoplanets/tree/5b4c7600e0f1d062e127dd79556ffa7068f363d9/stars/TOI-2101_TIC-165527918
- 2026-12-30: **TOI-5701.01** measured again with one program, batch 8 of the catalogue, https://doi.org/10.5281/zenodo.25786379 (first published 2026-12-17, 10.5281/zenodo.25320174). Period 15.07626 d then, 15.07626 d now; radius 3.07 Earth radii then, 3.09 Earth radii now; FPP 0.28 %, NFPP below 0.0001 %. Record: https://github.com/dlab-anton/validated-exoplanets/tree/5b4c7600e0f1d062e127dd79556ffa7068f363d9/stars/TOI-5701_TIC-43276438
- 2026-12-30: **TOI-790.02** measured again with one program, batch 8 of the catalogue, https://doi.org/10.5281/zenodo.25786379 (first published 2026-12-16, 10.5281/zenodo.25309209). Period 41.01749 d then, 41.01752 d now; radius 2.44 Earth radii then, 2.47 Earth radii now; FPP 0.18 %, NFPP below 0.0001 %. Record: https://github.com/dlab-anton/validated-exoplanets/tree/5b4c7600e0f1d062e127dd79556ffa7068f363d9/stars/TOI-790_TIC-308994098
