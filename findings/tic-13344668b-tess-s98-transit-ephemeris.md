---
id: tic-13344668b-tess-s98-transit-ephemeris
name: "TIC 13344668 b: Unreported TESS Sector 98 Transit and Unique N = 18 Ephemeris"
short_description: "Unreported TESS S98 transit locks TIC 13344668 b to 141.45682 d and predicts a 2027-01-10 transit"
claim: "Recovery of an unreported TESS Sector 98 second transit (2.372 +/- 0.100% joint depth, T14 = 3.385 +/- 0.100 h, Z_rms = 9.42 sigma, 0/40,000 moving-block bootstrap exceedances, p < 7.49e-5 95% UB) of the eccentric companion TIC 13344668 b (Gaia DR4 2954369296952014976 / Gaia-BDASOI-00953; discovered from Sector 5 by Subjak et al. 2026) uniquely selects N = 18 orbital cycles, pinning P = 141.45682 +/- 0.00017 d (~1,260x tighter than Gaia DR4; 4,252x tighter than Subjak et al. arXiv v1) and predicting the next geocentric transit at 2027-01-10 03:14:51 UTC +/- 4.54 min."
claim_type: recovery
kind: brown-dwarf
uat:
  - "Brown dwarfs"
  - "Substellar companion stars"
  - "Transit photometry"
  - "Astrometric binary stars"
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/tic-13344668b-tess-s98-transit-ephemeris/fig2_tic13344668_bd_synthesis.png"
  figure_caption: "TIC 13344668 b unified TESS S5 and S98 Sky-PCA transits, S98 difference image, global scan with 0/40,000 moving-block bootstrap, Gaia DR4 orbit, and consistent mass check."
coords:
  ra_deg: 78.719797
  dec_deg: -29.729624
  epoch_mjd: null
identifiers:
  - "TIC 13344668 b"
  - "TIC 13344668"
  - "Gaia DR4 2954369296952014976"
  - "Gaia-BDASOI-00953"
  - "2MASS J05145274-2943478"
summary_rows:
  - label: "orbital period"
    value: "141.45682 +/- 0.00017 d"
    dim: "N = 18 (~1,260x vs DR4; 4,252x vs v1)"
  - label: "next transit (k=21)"
    value: "2027-01-10 03:14:51 UTC"
    dim: "geocentric +/- 4.54 min (LTT +241.6 s)"
  - label: "S98 transit depth"
    value: "2.372 +/- 0.100%"
    dim: "T14 = 3.385 +/- 0.100 h (0.32 sig vs S5)"
  - label: "S98 significance"
    value: "Z_rms = 9.42 sigma"
    dim: "MBB 0/40,000, p < 7.49e-5 (95% UB)"
  - label: "diff image peak"
    value: "pixel (13, 13), SNR 12.4"
    dim: "0.061 px (1.29\") from Gaia WCS"
  - label: "consistent mass"
    value: "76.5-78.3 M_Jup"
    dim: "matches Hewitt+26 (75.7 +5.4/-5.0 M_Jup)"
reproduce:
  command: "python3 findings/code/tic-13344668b-tess-s98-transit-ephemeris/verify_tic13344668b.py"
  files:
    - path: findings/code/tic-13344668b-tess-s98-transit-ephemeris/verify_tic13344668b.py
      label: "Pure-stdlib verification of N=18 period, S32 alias kill, MBB bound, and LTT UTC ephemeris"
    - path: findings/code/tic-13344668b-tess-s98-transit-ephemeris/tic13344668_s5_s98_folded.csv
      label: "Phase-folded TESS S5 (1800 s) and S98 Sky-PCA (15-min binned) transit photometry"
    - path: findings/code/tic-13344668b-tess-s98-transit-ephemeris/transit_predictions_2027_2028.csv
      label: "Corrected geocentric LTT UTC transit ephemeris for all 6 epochs k = 21..26"
    - path: findings/code/tic-13344668b-tess-s98-transit-ephemeris/tic13344668_s32_cycle_check.csv
      label: "Cycle-count alias elimination table (N = 16..20) including Sector 32 non-transit check"
  repo: "https://github.com/waydelyle/toi5013-tic13344668-gaia-tess-ephemeris/tree/85c30a365010938241e69294336715d008f618a1"
  data_inputs: "MAST/TESScut raw FFI cutouts for TIC 13344668 in TESS Sectors 5, 32, and 98 (strictly max_sector = 98, zero S104-S111 photometry) plus 10 comparison stars; ESA Gaia DR4 nss_two_body_orbit, 102 along-scan FoV astrometry transits, and 51 valid epoch RVs for source 2954369296952014976."
credit:
  observed_by: "NASA TESS (FFI / TESScut); ESA Gaia (DR4)"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "TESS / Gaia DR4"
  release: "TESS Sectors 5, 32, 98 (strictly <= S98); ESA Gaia DR4"
  usage_rules: "Public MAST/TESScut and ESA Gaia DR4 archive data; zero S104-S111 photometry used."
known_check:
  date: "2026-12-30"
  sources:
    - "Subjak et al. (2026, A&A 709, A130, DOI 10.1051/0004-6361/202558244; arXiv:2602.02836v1)"
    - "Hewitt & Carmichael (2026-12-16, arXiv:2612.27380); Espinoza-Retamal et al. (2026-12-22, arXiv:2612.37751)"
    - "derek/transit-trials PR #832 (TTS-0229, TTS-0320, 2026-12-19); Skydex PR #3515 (2026-12-24)"
    - "ExoFOP-TESS, NASA Exoplanet Archive, SIMBAD, NED, Zenodo transit catalogs (25631878, 25717367, 25266241, 25637048)"
  result: "Object discovery and S5 + FEROS characterization belong to Subjak et al. (2026, A&A 709, A130; note Tables A.1-A.2 of the refereed version returned HTTP 403 and were unread). Hewitt & Carmichael (arXiv:2612.27380) cite 75.70 +5.40/-5.00 M_Jup to Subjak et al.; derek/transit-trials PR #832 (TTS-0229, TTS-0320) matched the S5 transit to the Gaia DR4 orbit; Skydex PR #3515 listed a 70.9 M_Jup DR4 mass row. Zero prior reports of the TESS Sector 98 second transit, the unique N = 18 period 141.45682 d, or the 2027-01-10 geocentric transit ephemeris were found."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/tic-13344668b-tess-s98-transit-ephemeris/tic13344668_s5_s98_folded.csv", "x": "dt_hours", "y": ["flux_norm"], "err": "flux_err", "by": "sector_series"}
    mode: "scatter"
    x_label: "Hours from Mid-Transit"
    y_label: "Normalized Flux"
    series:
      - label: "TESS S5 (1800 s)"
        style: points
        points:
          [[-5.266, 0.9989, 0.00133], [-4.766, 0.99978, 0.00133], [-4.266, 0.99994, 0.00133], [-3.765, 1.00312, 0.00133], [-3.265, 1.00091, 0.00133], [-2.765, 1.00174, 0.00133], [-2.265, 0.99886, 0.00133], [-1.765, 0.99878, 0.00133],
           [-1.265, 0.98628, 0.00133], [-0.765, 0.97614, 0.00132], [-0.265, 0.97759, 0.00132], [0.235, 0.97679, 0.00132], [0.735, 0.97607, 0.00132], [1.235, 0.98483, 0.00133], [1.735, 1.00021, 0.00133], [2.235, 1.00097, 0.00133],
           [2.735, 1.00021, 0.00133], [3.235, 0.99995, 0.00133], [3.735, 0.99797, 0.00133], [4.235, 1.00052, 0.00133], [4.735, 1.00102, 0.00133], [5.235, 1.00022, 0.00133]]
      - label: "TESS S98 Sky-PCA (15-min bin)"
        style: points
        points:
          [[-5.388, 0.99549, 0.00438], [-5.138, 0.9897, 0.0049], [-4.888, 0.99552, 0.00438], [-4.638, 1.01102, 0.0049], [-4.388, 0.99528, 0.00439], [-4.138, 1.00323, 0.0049], [-3.888, 0.99036, 0.00438], [-3.638, 1.00155, 0.0049],
           [-3.388, 0.9986, 0.00438], [-3.138, 0.9861, 0.00489], [-2.888, 1.00687, 0.00438], [-2.638, 0.99758, 0.00489], [-2.388, 0.99971, 0.00437], [-2.138, 1.00005, 0.00488], [-1.888, 0.99818, 0.00435], [-1.638, 1.00018, 0.00486],
           [-1.388, 0.99313, 0.00433], [-1.138, 0.97507, 0.00483], [-0.888, 0.96862, 0.00431], [-0.638, 0.97556, 0.0048], [-0.388, 0.97308, 0.00428], [-0.138, 0.97651, 0.00476], [0.112, 0.98127, 0.00424], [0.362, 0.97574, 0.00472],
           [0.612, 0.98019, 0.0042], [0.862, 0.97739, 0.00467], [1.112, 0.98157, 0.00416], [1.362, 0.98952, 0.00462], [1.612, 0.99945, 0.00411], [1.862, 0.98987, 0.00457], [2.112, 0.99585, 0.00407], [2.362, 0.99839, 0.00452],
           [2.612, 1.01173, 0.00403], [2.862, 1.00893, 0.00449], [3.112, 1.00547, 0.004], [3.362, 1.00777, 0.00447], [3.612, 1.00134, 0.00399], [3.862, 0.99733, 0.00446], [4.112, 0.99606, 0.00399], [4.362, 0.99283, 0.00447],
           [4.612, 1.0072, 0.00401], [4.862, 1.00499, 0.0045], [5.112, 0.99691, 0.00404], [5.362, 1.00616, 0.00454]]
---

## Plain-language summary
We recovered a previously unreported TESS Sector 98 transit of the eccentric brown-dwarf/low-mass-star boundary companion TIC 13344668 b, which standard pipelines missed solely because of high Earth-shine background flags. Linking this transit to the original 2018 Sector 5 discovery locks its orbital period to 141.45682 days and narrows the next transit window on 2027 January 10 to +/- 4.54 minutes.

## Introduction
Subjak et al. (2026, `A&A 709, A130`, DOI `10.1051/0004-6361/202558244`; `arXiv:2602.02836v1`) discovered TIC 13344668 b from a single TESS Sector 5 transit and 19 FEROS radial velocities (`P = 141.77 +0.72/-0.63 d` in v1). Gaia DR4 subsequently provided a 102-epoch astrometric orbit (`P = 141.671 +/- 0.200 d`), which `derek/transit-trials` PR `#832` (`TTS-0229`, `TTS-0320`, 2026-12-19) matched to the Sector 5 transit and Skydex PR `#3515` tabulated with a `70.9 M_Jup` mass, while Hewitt & Carmichael (`arXiv:2612.27380`) cited `75.70 +5.40/-5.00 M_Jup` to Subjak et al. However, no second transit had been reported, leaving 2027 transit predictions uncertain by days.

## Methods
We extracted raw 25x25 and independent unmasked 15x15 MAST/TESScut FFI cubes across TESS Sectors 5, 32, and 98 (strictly `max_sector = 98`, zero Sectors 104-111 photometry). In Sector 98, official QLP light curves flagged 129/129 in-transit cadences with high-background bitmask `0x60000000` (`1,150 e-/s/px` scattered light vs `74 e-/s/px` quiet sky), whereas raw FFI frames have `QUALITY == 0` on 129/129 cadences. We detrended S98 using off-target sky-pixel PCA (429 sky pixels, `k = 15`) plus a non-PCA local sky-annulus control (`2.413%`, `Delta BIC = 201.4`), validated on-target localization via per-pixel out-minus-in difference imaging and 10 comparison stars, and assessed empirical false-alarm bounds via 40,000-draw moving-block sector-maximum bootstraps at 93, 187, and 373 min block lengths.

## Results
The Sector 98 transit (`Tc = BJD_TDB 2460991.26843 +/- 0.00269`) matches Sector 5 (`2458445.04560 +/- 0.00134`) to `0.32 sigma` in depth (`2.372 +/- 0.100%` joint; `2.406%` Sky-PCA) and `0.00 sigma` in duration (`T14 = 3.385 +/- 0.100 h`; `Delta BIC = 235.56`, `Delta ln Z = 114.73`), localizes to exact pixel `(13, 13)` (`SNR = 12.4`, `0.061 px` / `1.29"` from Gaia WCS; 10/10 comparison stars flat), and achieves `Z_rms = 9.42 sigma` with **`0/40,000` moving-block bootstrap exceedances (`p < 7.49e-5`, 95% upper bound)** per block length. Combining S5 and S98 uniquely selects **`N = 18`** and **`P = 141.45682 +/- 0.00017 d`** (`~1,260x` uncertainty collapse vs Gaia DR4; `4,252x` vs Subjak v1), while triple-rejecting `N = 17` (`149.778 d`) via flat Sector 32 FFI photometry (`-0.111 +/- 0.065%`, killing a `2.4%` transit at `38.8 sigma`), Gaia DR4 (`+40.5 sigma`), and Subjak v1 (`+11.1 sigma`). Subtracting barycentric light-travel time (`LTT = +241.61 s` at `k = 21`) and `TDB - UTC` (`+69.184 s`) yields the corrected geocentric ephemeris below.

| Epoch `k` | `BJD_TDB` Mid-Transit | `+/- 1-sig` (min) | LTT (s) | Corrected Geocentric UTC | Ingress (`T1`) to Egress (`T4`) UTC |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **21** | `2461415.638905` | `4.54` | `+241.61` | **`2027-01-10 03:14:51 UTC`** | `01:33:17` to `04:56:24 UTC` |
| 22 | `2461557.095729` | `4.76` | `-308.19` | `2027-05-31 14:21:50 UTC` | `12:40:17` to `16:03:23 UTC` |
| 23 | `2461698.552553` | `4.99` | `+202.24` | `2027-10-20 01:11:09 UTC` | `23:29:36` (`10-19`) to `02:52:42 UTC` |

## Discussion
Independent joint modeling of the 102 Gaia DR4 along-scan transits, 51 Gaia epoch RVs, and both transits without external FEROS priors yields `m2 = 76.50 +5.24/-4.95 M_Jup` to `78.28 +5.26/-5.53 M_Jup` (`76.93 M_Jup` at Gaia `M1 = 0.676 M_sun`, `R2 = 0.978 +/- 0.044 R_Jup`), which we present strictly as a consistent cross-check against the `75.70 +5.40/-5.00 M_Jup` value cited in Hewitt & Carmichael (`arXiv:2612.27380`) straddling the `[Fe/H] = -0.20` hydrogen-burning boundary (`BD-VLMS` transition companion). We explicitly disclose that Tables A.1-A.2 of the refereed `A&A 709, A130` paper returned HTTP 403 and were unread; additionally, our broader edge-on Gaia DR4 transit search (`significance >= 15`, `G <= 13.5`, `P <= 1,200 d`) did not include the two brown dwarfs in Espinoza-Retamal et al. (`arXiv:2612.37751`). Ground-based photometry of the `2.4%`, `3.4 h` transit on **`2027-01-10 03:14:51 UTC +/- 4.54 min`** (`Dec = -29.73 deg`, `Tmag = 12.67`) provides an immediate, decisive test of the `N = 18` ephemeris.
