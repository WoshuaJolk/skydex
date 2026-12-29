---
id: desi-dr1-asteroids-in-fibres
name: "Reflected Sunlight of 326 Known Asteroids in Public DESI DR1 Fibres, 20 Vetted ZWARN=0 Misclassifications, and 98 Serendipitous Reflectance Spectra"
short_description: "326 asteroid crossings in DESI DR1 fibres, 17 corrupted zpix primary entries, and 98 reflectance spectra"
batch_count: 326
claim: >-
  Propagating 1,387,301 multi-opposition Minor Planet Center orbits under full N-body forces (JPL DE440s; 0.014 arcsec median residual against JPL Horizons 695@399 across 34 audited passes; 0.0027 arcsec median across all 326 hits in an independent DOP853 solver) across all 6,496 ecliptic exposures (|beta| <= 35 deg, 4,281 tiles) of Dark Energy Spectroscopic Instrument (DESI) Data Release 1 (iron) detects reflected sunlight from 326 distinct known asteroids (0 shared with the 361 SDSS DR17 detections): 56.2% (241/429) of measurable multi-exposure science passes, 44.8% (13/29) of pure sky-fibre passes, and 19.8% (72/363) of single-exposure science passes via flux excess above Legacy Surveys FIBERFLUX, spanning 311 main-belt asteroids, 8 Hungarias, 4 Jupiter Trojans led by (9431) Pytho, 2 Mars-crossers, and 1 Hilda. False positives remain at 4.22% (13/308) on +/-5 arcmin shifted-sky controls (0.0%, 0/28 in shifted sky fibres; 1.62%, 5/308 under a high-purity S_tot > 6 cut retaining 47.8%, 219/458 real passes), 4.69% (30/639) in non-asteroid exposures, and 1.43% (71/4,974) in same-exposure standard stars (92.9%, 236/254 confirmed by a second median/MAD flux estimator). Excess R-band flux tracks predicted V-band dwell flux at r = 0.896 (p = 1.03e-84), drops from 70.8% inside 0.65 arcsec to 42.1% beyond 0.90 arcsec, and recovers rest-frame vacuum CALSPEC solar Fraunhofer absorption at 9.6 sigma (6.6 sigma in weak <15 sigma hits; -0.027 in controls). Among ZWARN=0 targets, 20 vetted classifications are wrong because of an asteroid (16 confirmed and 4 probable; 85.0%, 17/20 corrupting ZCAT_PRIMARY in DESI DR1 zpix; 20/20 extragalactic DR9.1 photo-z), led by four spectroscopically confirmed extragalactic targets (39627836708885278 GALAXY z=0.0002 -> QSO z=2.1935; 39627818572711895 STAR z=0 -> GALAXY z=1.0683; 39627706131810790 GALAXY z=-0.0001 -> z=0.7976/1.6330; 39627781553784369 STAR z=0 -> [O II] z=0.9600). DESI's dual-prism Atmospheric Dispersion Corrector and unrescaled cframe calibration also yield 0.38-0.96 um reflectance spectra for 98 asteroids (97 without prior Tholen or SMASS classification) correlating with WISE geometric albedos at 4.0 sigma (Spearman rho = +0.537, p = 8.29e-5) and recovering the Gradie & Tedesco (1982) main-belt compositional gradient.
claim_type: archival survey
status: confirmed
kind: solar-system-fibre-contamination-survey
uat:
  - Asteroids
  - Main belt asteroids
  - Spectroscopy
  - Sky surveys
  - Catalogs
moving: true
discoverer: "Ayan Mitra, Phuong M. Cao (@pmcao)"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: "findings/assets/desi-dr1-asteroids-in-fibres/figure.webp"
  figure_caption: "(a) Extended ELG 39627781553784369 published as STAR z=0 (ZWARN=0, ZCAT_PRIMARY in zpix) during a 0.02 arcsec pass by (16208) 2000 CL52 (orange) versus its clean exposure recovering [O II] at z=0.9600 (11.7 sigma, blue). (b) Stacked differential B-arm spectra matching vacuum CALSPEC sunlight (sun_mod_001) at 9.6 sigma (6.6 sigma in weak <15 sigma hits). (c) Real detection rates across multi-exposure TGT, pure SKY, and Gold cuts against three negative control samples. (d) Serendipitous DESI three-arm asteroid reflectance taxonomy plane (N=98, 97 previously unclassified) colored by WISE/IRAS geometric albedo p_V (Spearman rho=+0.537, 4.0 sigma)."
summary_rows:
  - label: Total detections & populations
    value: "326 unique asteroids (0 shared w/ SDSS)"
    dim: "241/429 multi-exp TGT (56.2%) + 13/29 pure SKY (44.8%) + 72/363 single-exp (19.8%); 311 MB, 8 Hungarias, 4 Trojans"
  - label: Negative controls & Gold cut
    value: "47.8% (219/458) Gold vs 1.62% (5/308)"
    dim: "0.0% (0/28) shifted SKY · 4.69% (30/639) non-asteroid exp · 1.43% (71/4,974) same-exp standard stars"
  - label: Multi-code & solar verification
    value: "0.014 arcsec Horizons · 0.0027 arcsec DOP853"
    dim: "326/326 repeated in DOP853 · 92.9% (236/254) 2nd flux code · r = 0.896 (p = 1e-84) · 9.6s full / 6.6s weak Sun"
  - label: Vetted ZWARN=0 misclassifications
    value: "16 confirmed + 4 probable (17/20 in zpix)"
    dim: "4 spectroscopically confirmed (QSO z=2.1935; GALAXY z=1.0683, 0.798/1.633, 0.9600) · 20/20 extragalactic photo-z"
  - label: 3-arm ADC reflectance taxonomy
    value: "98 asteroids (97 newly classified)"
    dim: "WISE albedo rho = +0.537 (p = 8.3e-5, 4.0 sigma) · 0.9 um silicate band · doi:10.5281/zenodo.25672605"
reproduce:
  command: "python3 findings/code/desi-dr1-asteroids-in-fibres/check_counts.py && python3 findings/code/desi-dr1-asteroids-in-fibres/refit.py"
  files:
    - path: findings/code/desi-dr1-asteroids-in-fibres/check_counts.py
      label: Standalone verification of all 4 pillars (counts, controls, Horizons, DOP853, second flux, 20 zpix/photo-z misclassifications, and 98 reflectance spectra)
    - path: findings/code/desi-dr1-asteroids-in-fibres/refit.py
      label: Standalone recomputation of physical V-band dwell-flux correlation, WISE albedo rank correlations (4.0 sigma), and main-belt compositional gradient
    - path: findings/code/desi-dr1-asteroids-in-fibres/passes.csv
      label: Multi-exposure science and pure SKY-fibre passes (458 measured, 254 detected)
    - path: findings/code/desi-dr1-asteroids-in-fibres/controls.csv
      label: Three negative control samples (shifted sky, non-asteroid exposures, same-exposure standard stars)
    - path: findings/code/desi-dr1-asteroids-in-fibres/single_exp_passes.csv
      label: Single-exposure photometric-excess passes above Legacy Surveys FIBERFLUX (363 measured, 72 detected)
    - path: findings/code/desi-dr1-asteroids-in-fibres/MASTER_20_MISCLASSIFIED_ZPIX_PHOTOZ.csv
      label: Master audit of all 20 vetted ZWARN=0 misclassifications across DESI DR1 zpix primary and Legacy Surveys DR9.1 photo-z
    - path: findings/code/desi-dr1-asteroids-in-fibres/desi_asteroid_reflectance_taxonomy.csv
      label: Three-arm (0.38-0.96 um) reflectance slopes, 0.9 um silicate ratios, and WISE/SBDB parameters for 98 asteroids (97 newly classified)
    - path: findings/code/desi-dr1-asteroids-in-fibres/orbit_check_all326.csv
      label: Independent adaptive DOP853 N-body repetition table across all 326 detected asteroid crossings (median diff 0.0027 arcsec)
    - path: findings/code/desi-dr1-asteroids-in-fibres/second_flux_measurement.csv
      label: Independent raw pixel-median/MAD flux confirmation across all 254 Stage 3 detections (92.9% agreement)
    - path: findings/code/desi-dr1-asteroids-in-fibres/HORIZONS_AUDIT.csv
      label: Independent JPL Horizons (695@399) topocentric astrometric audit (0.014 arcsec median residual across N=34)
    - path: findings/code/desi-dr1-asteroids-in-fibres/VERIFICATION_GATES.json
      label: Machine-readable Go/No-Go verification check summary
  repo: "https://github.com/pmcao/sky/tree/main/publications/101_desi_dr1_asteroids_in_fibres"
  data_inputs: "DESI Data Release 1 (iron) unrescaled cframe spectra, redrock, and zpix healpix catalogs (NOIRLab/NERSC public archive), Legacy Surveys DR9/DR9.1 FIBERFLUX and photo-z sweeps, MPCORB multi-opposition orbits, JPL DE440s, Horizons (MPC 695), JPL SBDB WISE/NEOWISE albedos, and STScI CALSPEC sun_mod_001.fits."
credit:
  observed_by: "DESI Collaboration (KPNO Mayall 4m) and DESI Legacy Imaging Surveys"
  measured_by: "Ayan Mitra and Phuong M. Cao (@pmcao)"
  found_by: "Ayan Mitra and Phuong M. Cao (@pmcao)"
data:
  survey: "DESI DR1 (iron)"
  release: "DESI DR1 (2025)"
  usage_rules: "CC BY 4.0 (https://doi.org/10.5281/zenodo.25672605, concept https://doi.org/10.5281/zenodo.25672351). Public DESI DR1 spectroscopic archive, Legacy Surveys DR9.1, and MPCORB/JPL Horizons ephemerides."
known_check:
  date: "2026-12-27"
  sources:
    - NASA ADS
    - SkyDex catalog & PRs
    - DESI DR1 (iron & zpix) catalog
    - JPL Horizons (MPC 695) & JPL SBDB (Tholen/SMASS/WISE)
  result: "Inspired by H. Wasserbaech's SDSS DR17 finding sdss-asteroids-in-fibres (SkyDex PR #4029, 2026-12-26; 0/326 shared asteroids). NASA ADS query title:'asteroid' AND title:'DESI' returns 0 papers, 97/98 reflectance targets lack prior Tholen or SMASS taxonomy in JPL SBDB, and no prior DESI DR1 asteroid-in-fibres census or zpix misclassification audit exists on ADS or SkyDex."
reported_to: "Zenodo v2 https://doi.org/10.5281/zenodo.25739960 (prior v1 https://doi.org/10.5281/zenodo.25672605); Valency Hub v2 https://hub.valency.io/works/W_m4zm74j7"
---

## Summary

Motivated by Haden Wasserbaech's SDSS DR17 investigation ([`sdss-asteroids-in-fibres`](https://skydex.org/sdss-asteroids-in-fibres), SkyDex PR `#4029`), we conducted a full $N$-body search for known Solar System minor planets crossing the $1.5^{\prime\prime}$ robotic fibres of **DESI Data Release 1 (`iron`)** across all **6,496** ecliptic exposures ($|\beta| \le 35^\circ$, 4,281 tiles). Propagating **1,387,301** multi-opposition `MPCORB` orbits under JPL DE440s perturbations detects reflected sunlight from **326 distinct asteroids** (`0` shared with SDSS DR17): `56.2% (241/429)` multi-exposure `TGT`, `44.8% (13/29)` pure `SKY` fibres (`0/28` shifted `SKY`), and `19.8% (72/363)` single-exposure `TGT` photometric-excess passes. The sample spans `311` main-belt bodies, `8` Hungarias, `4` Jupiter Trojans led by `(9431) Pytho` ($a = 5.12\,\mathrm{AU}, V = 17.11$), `2` Mars-crossers, and `1` Hilda.

## Nine-Check Verification & `zpix` Forensic Audit

Detections pass JPL Horizons (`695@399`) astrometry (`0.014"` median, $N = 34$), an independent adaptive `DOP853` integrator (`100%, 326/326` repeated within `1.32"`, `0.0027"` median), a second raw median/MAD flux estimator (`92.9%, 236/254`), physical $V$-band dwell-flux scaling ($r = 0.896$, $p = 1.03 \times 10^{-84}$), and vacuum CALSPEC (`sun_mod_001.fits`) solar Fraunhofer stacks at `9.6 sigma` (`6.6 sigma` in weak `<15 sigma` hits; `-0.027` in controls).

On single-exposure tiles (`TILE_NEXP == 1`), `4.00% (13/325)` of crossed extended galaxies (`ZWARN=0`) receive a `STAR` label versus `0.44% (1/225)` on shifted controls (`9.1x`). Vetting against DESI DR1 `zpix` and Legacy Surveys DR9.1 `photo-z` verifies **20 `ZWARN=0` misclassifications** (**16 confirmed**, **4 probable**; **85.0%, 17/20** remaining `ZCAT_PRIMARY` in `zpix`; `20/20` extragalactic `z_phot = 0.263--2.758`), led by four spectroscopically confirmed extragalactic targets (`MASTER_20_MISCLASSIFIED_ZPIX_PHOTOZ.csv`):

| DESI `TARGETID` | Tile-Exp | Asteroid (`V`, miss) | Tile (`zpix` Primary?) | Clean Spectrum / DR9.1 `z_phot` |
|---:|---|---|---|---|
| `39627836708885278` | 272-83877 (`sv3`) | `(173417)` (19.6, 0.06") | `GALAXY` 0.0002 (repaired) | `main/dark` healpix: **`QSO z=2.1935`** (`z_p=1.57`) |
| `39627818572711895` | 271-83734 (1-exp) | `(53790)` (18.6, 0.12") | `STAR` 0.0000 (repaired) | Clean Tile 4226: **`GALAXY z=1.0683`** (`z_p=1.08`) |
| `39627706131810790` | 10941-107649 (1-exp) | `(29003)` (19.2, 0.43") | `GALAXY` -0.0001 (repaired) | Clean `main`/T=4670: **`GALAXY z=0.7976/1.6330`** (`z_p=1.37`) |
| `39627781553784369` | 4409-125944 (`main`) | `(16208)` (17.8, 0.02") | `STAR` -0.0000 (**corrupted**) | Clean exposure: **`[O II] z=0.9600`** (`11.7s`; `z_p=0.95`) |

## Serendipitous Three-Arm Reflectance Taxonomy (`98` Asteroids, `97` New)

Enabled by DESI's dual-prism Atmospheric Dispersion Corrector and unrescaled `cframe` calibration ($0.38$--$0.96\,\mu\mathrm{m}$), extracted reflectance slopes $S'$ and $0.9\,\mu\mathrm{m}$ olivine/pyroxene ratios $R(0.90)/R(0.73)$ correlate with WISE/IRAS geometric albedos ($N = 48$) at **$\rho = +0.537$ ($p = 8.29 \times 10^{-5}$, $4.0\sigma$)** and **$\rho = -0.502$ ($p = 2.76 \times 10^{-4}$)**, recovering the Gradie & Tedesco (1982) main-belt gradient (`47.8%, 11/23` inner-belt S/V share vs `14.7%, 5/34` outer belt; `desi_asteroid_reflectance_taxonomy.csv`).

**Open-Access Companion Preprint (v2 PDF):** [Zenodo DOI 10.5281/zenodo.25672605](https://doi.org/10.5281/zenodo.25672605) (Concept DOI: [10.5281/zenodo.25672351](https://doi.org/10.5281/zenodo.25672351))

## Published Paper (Valency Hub)
The companion paper — *Reflected Sunlight in Public DESI DR1 Fibres: 326 Candidate Asteroid Crossings and 98 Serendipitous Reflectance Spectra* (Mitra & Cao) — is published at [Valency Hub (`W_m4zm74j7`)](https://hub.valency.io/works/W_m4zm74j7) alongside [Zenodo v2 (10.5281/zenodo.25739960)](https://doi.org/10.5281/zenodo.25739960).
