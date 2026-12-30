---
id: jwst-cluster-field-transients-rxcj0018c-a2744b
name: "RXCJ0018c, A2744b, and 11 JWST Cluster-Field Transients"
batch_count: 13
short_description: "Thirteen unreported JWST cluster transients, led by active Dec 2026 RXCJ0018c and F200W-dropout A2744b"
claim: "Thirteen unreported multi-dither-verified JWST NIRCam transients across nine lensing galaxy cluster fields (2022 to 2026), headlined by the active 5-band Dec 5, 2026 transient RXCJ0018c (15.3 sigma combined, WCS-aligned) and the 3-epoch confirmed F200W-dropout red transient A2744b (20.9 sigma LW-only, vanished in Nov 2026 LAPIS data). Every source is verified directly on individual calibrated Level-2 exposures with stationary astrometry excluding Solar System bodies and zero matches in TNS, VizieR, Gaia DR3, JPL SBIdent, Skydex, or 2023-2026 JWST transient catalogs."
claim_type: new discovery
kind: transient
uat:
  - Transient sources
  - Supernovae
  - Galaxy clusters
  - James Webb Space Telescope
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/jwst-cluster-field-transients-rxcj0018c-a2744b/rxcj0018c_f150w_2026_07_03_ref.webp"
      label: "RXCJ0018c · JWST F150W 2026-07-03 baseline (PID 6882, absent)"
    - src: "findings/assets/jwst-cluster-field-transients-rxcj0018c-a2744b/rxcj0018c_f150w_2026_12_05_bright.webp"
      label: "RXCJ0018c · JWST F150W 2026-12-05 bright (PID 12782, +72.9 nJy, 8.4s)"
    - src: "findings/assets/jwst-cluster-field-transients-rxcj0018c-a2744b/rxcj0018c_f356w_2026_07_03_ref.webp"
      label: "RXCJ0018c · JWST F356W 2026-07-03 baseline (PID 6882, absent)"
    - src: "findings/assets/jwst-cluster-field-transients-rxcj0018c-a2744b/rxcj0018c_f356w_2026_12_05_bright.webp"
      label: "RXCJ0018c · JWST F356W 2026-12-05 bright (PID 12782, +73.7 nJy, 8.4s)"
    - src: "findings/assets/jwst-cluster-field-transients-rxcj0018c-a2744b/a2744b_f277w_2023_08_ref.webp"
      label: "A2744b · JWST F277W 2023-08 baseline (PID 2561, host only)"
    - src: "findings/assets/jwst-cluster-field-transients-rxcj0018c-a2744b/a2744b_f277w_2024_07_bright.webp"
      label: "A2744b · JWST F277W 2024-07-31 bright (PID 2561, +20.2 nJy, 9.3s)"
    - src: "findings/assets/jwst-cluster-field-transients-rxcj0018c-a2744b/a2744b_f277w_2026_11_post.webp"
      label: "A2744b · JWST F277W 2026-11-14 post (PID 10790 LAPIS, vanished)"
  crosshair: true
  fov_arcsec: 3.0
  scale_label: '3.0" (N up, E left)'
  figure: "findings/assets/jwst-cluster-field-transients-rxcj0018c-a2744b/headline_5_gallery.png"
  figure_caption: "Reference, bright, and difference JWST NIRCam stamps (2.4 x 2.4 arcsec, N up, E left) for five headline transients."
coords:
  ra_deg: 4.638030
  dec_deg: 16.447644
  epoch_mjd: 61379.393
identifiers:
  - "RXCJ0018c"
  - "A2744b"
  - "A370b"
  - "A2744c"
  - "SMACSc"
  - "CLGb"
  - "A2744d"
  - "A1689b"
  - "CLGa"
  - "M0940a"
  - "AS1063a"
  - "A1689c"
  - "AS1063b"
summary_rows:
  - label: "Sample"
    value: "13 transients across 9 clusters"
    dim: "All verified on raw Level-2 _cal.fits dithers"
  - label: "RXCJ0018c (active)"
    value: "15.3 sigma across 5 bands (Dec 5, 2026)"
    dim: "F150W +72.9 to F444W +55.0 nJy; <48 mas/hr"
  - label: "A2744b (dropout)"
    value: "20.9 sigma LW-only; vanished Nov 2026"
    dim: "F277W +20.2, F356W +35.9, F444W +37.8 nJy; SW null"
  - label: "Multi-program locks"
    value: "A370b (7.11 d), A2744c (128.7 d), CLGb (14.5 d)"
    dim: "Stationary to 4.0 to 13.6 mas across separate epochs"
  - label: "Novelty check"
    value: "0 matches in TNS, VizieR, Gaia, Skydex"
    dim: "Nearest Skydex entry 5,935.7\" (RXCJ0018c), 150.8\" (A2744b)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/jwst-cluster-field-transients-rxcj0018c-a2744b/sed_headline_transients.csv", "x": "wavelength_um", "y": ["excess_flux_njy"], "err": "flux_err_njy", "by": "target"}
    mode: "scatter"
    x_label: "Observed wavelength (um)"
    y_label: "Difference flux (nJy)"
    series:
      - label: "RXCJ0018c (Dec 2026 active)"
        style: points
        points:
          [[1.501, 72.9, 8.7], [1.989, 75, 10.4], [2.762, 50.3, 11.2], [3.568, 73.7, 8.8], [4.421, 55, 11.7]]
      - label: "A2744b (F200W dropout)"
        style: points
        points:
          [[1.501, 0.5, 2.71], [1.989, 3.99, 2.4], [2.762, 20.19, 2.17], [3.568, 35.89, 2.1], [4.421, 37.83, 5.02]]
      - label: "A370b (hostless 2-prog)"
        style: points
        points:
          [[1.501, 28.6, 3.5], [1.989, 30.9, 7.8], [2.762, 28, 5.3], [3.568, 27.7, 4.9]]
      - label: "A2744c (z_phot=3.09 host)"
        style: points
        points:
          [[0.901, 3.1, 8.2], [1.154, -3.4, 7.2], [1.501, 6.9, 7.8], [1.989, 35.6, 9.1], [2.762, 59.2, 7.9], [3.568, 60.9, 7.2], [4.421, 64, 8.1]]
      - label: "SMACSc (ERO 2736)"
        style: points
        points:
          [[1.501, 172.1, 11.6], [4.421, 108.6, 8.6]]
reproduce:
  command: "python3 findings/code/jwst-cluster-field-transients-rxcj0018c-a2744b/verify.py"
  files:
    - path: "findings/code/jwst-cluster-field-transients-rxcj0018c-a2744b/verify.py"
      label: "Pure-stdlib verifier for SNRs, dither counts, stationarity, and novelty"
    - path: "findings/code/jwst-cluster-field-transients-rxcj0018c-a2744b/transients_13_catalog.csv"
      label: "Full verified catalog of all 13 JWST cluster-field transients"
    - path: "findings/code/jwst-cluster-field-transients-rxcj0018c-a2744b/sed_headline_transients.csv"
      label: "Multi-band excess flux SEDs for the five headline transients"
    - path: "findings/code/jwst-cluster-field-transients-rxcj0018c-a2744b/dither_groups_13.csv"
      label: "Per-epoch and per-filter raw Level-2 dither audit measurements"
  repo: null
  data_inputs: "Public STScI MAST JWST NIRCam Level-2 _cal.fits exposures from PIDs 1176, 1208, 2561, 2736, 3073, 3293, 3433, 3516, 5058, 5324, 5782, 5890, 6434, 6882, 10790, and 12782."
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope (NIRCam public programs listed in reproduce.data_inputs)"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "JWST NIRCam multi-epoch public galaxy cluster imaging"
  release: "STScI MAST public Level-2 calibrated _cal.fits exposures (2022 to Dec 2026)"
  usage_rules: "All JWST MAST products used are public with no exclusive access period."
known_check:
  date: "2026-12-29"
  sources: ["IAU TNS (10-arcmin cones across all 9 clusters)", "VizieR", "Gaia DR3", "JPL SBIdent", "Skydex (all 3,392 merged findings and open PRs)", "2023-2026 arXiv/ATel JWST transient catalogs (VENUS, PLATE, PEARLS, JADES, MAGNIF, SecondLook)"]
  result: "Zero prior transient matches across all 13 positions in TNS, VizieR, Gaia DR3, JPL SBIdent, Skydex, and 2023-2026 JWST literature. Nearest Skydex finding is 5,935.7 arcsec from RXCJ0018c and 150.8 arcsec from A2744b."
reported_to: "not yet"
---

## Plain-language summary
Multi-epoch JWST NIRCam differencing across nine public galaxy cluster fields reveals 13 unreported extragalactic transients, all verified directly on individual calibrated detector dithers. The sample is led by RXCJ0018c, an active 5-band transient imaged on Dec 5, 2026 on the tip of a faint lensed arclet, and A2744b, a 3-epoch confirmed F200W-dropout red transient that appeared in July 2024 and vanished completely by November 2026.

## Introduction
Repeated JWST NIRCam observations of strong-lensing galaxy clusters enable sensitive searches for distant supernovae and rare infrared transients down to AB ~ 27-28 mag. While several landmark cluster transients have been published, systematic cross-program differencing including newly released 2026 visits uncovers 13 additional unreported multi-dither-verified candidates suitable for rapid follow-up and archival characterization.

## Methods
We compared overlapping public MAST JWST NIRCam Level-2 `_cal.fits` exposures across 16 programs covering nine clusters. Every candidate was audited on individual raw dither frames for data-quality flags, sub-pixel WCS registration, PSF compactness, empirical empty-sky aperture noise (100 off-target control apertures), and intra-visit or multi-visit astrometric stationarity to exclude asteroids and Kuiper Belt objects. Live novelty checks queried IAU TNS (10-arcmin cones across all nine clusters), VizieR, Gaia DR3, JPL SBIdent, all 3,392 Skydex findings and open PRs, and 2023-2026 arXiv/ATel JWST transient lists (VENUS, PLATE, PEARLS, JADES, MAGNIF, SecondLook), returning zero prior hits across all 13 coordinates.

## Results

|ID|Cluster|RA (deg)|Dec (deg)|Bright Epoch (PID)|Ref/Post PIDs|Peak Band (nJy)|SNR / dBIC|Exps (Span)|Motion Limit|Host Offset|
|---|---|---:|---:|---|---|---|---:|---|---|---|
|**RXCJ0018c**|RXC J0018.5+1626|4.638030|+16.447644|2026-12-05 (12782)|6882, 12782|F356W +73.7+/-8.8|15.3s / 86|12 (8.4")|6.8 mas/0.77h (<48/h)|0.18" SE tip of arclet|
|**A2744b**|Abell 2744|3.611695|-30.457625|2024-07-31 (2561)|2561, 10790|F356W +35.9+/-2.1|20.9s / 266|18 (1.1")|15.6 mas/3.56h (<13/h)|0.101" NE compact gal|
|**A370b**|Abell 370|39.997579|-1.613555|2024-12-17..24 (5324, 5890)|1208, 5324, 6882|F150W +28.6+/-3.5|12.0s / 133|28 (32.0")|4.0 mas / 7.11 d|Hostless (AB > 29.5)|
|**A2744c**|Abell 2744|3.562177|-30.400199|2023-08..12 (1176, 3516)|2561, 3073, 6434|F356W +60.9+/-7.2|14.4s / 185|14 (24.3")|13.6 mas / 128.7 d|0.036" UNCOVER 14645|
|**SMACSc**|SMACS J0723|110.772456|-73.453622|2022-06-07 (2736)|6882|F150W +172.1+/-11.6|19.5s / 378|12 (17.3")|1.8 mas/2.06h (<15/h)|Beside elongated gal|
|**CLGb**|CLG 0451-03|73.532375|-3.002914|2025-01..02 (5058)|6882|F200W +78.4+/-9.6|16.8s / 259|24 (8.6")|7.3 mas / 14.5 d|Tip of arc-like gal|
|**A2744d**|Abell 2744|3.606440|-30.503409|2023-08-01..02 (2561)|2561, 10790|F150W +50.8+/-4.1|30.1s / 889|36 (2.1")|1.8 mas/7.09h (<4.5/h)|Edge of elongated gal|
|**A1689b**|Abell 1689|197.869339|-1.366860|2025-07-04 (5782)|6882|F150W +589.7+/-32.8|24.0s / 575|12 (24.7")|3.3 mas/2.11h (<16/h)|Hostless; 40 nJy 2026|
|**CLGa**|CLG 0451-03|73.532958|-3.017882|2025-09-12 (6882)|5058|F200W +118.0+/-10.0|25.0s / 605|12 (8.8")|7.9 mas/0.64h (<59/h)|Hostless|
|**M0940a**|MACS J0940.9+0744|145.236051|+7.738380|2024-05-11 (3433)|6882|F444W +81.8+/-8.3|14.8s / 211|9 (61.7")|9.3 mas/0.63h (<62/h)|0.55" edge-on gal|
|**AS1063a**|Abell S1063|342.226845|-44.568392|2025-09-22 (6882)|3293|F150W +2016+/-115|23.7s / 557|6 (8.7")|6.1 mas/0.34h (<107/h)|On gal core (nuclear)|
|**A1689c**|Abell 1689|197.850700|-1.367915|2026-06-11..12 (6882)|5782|F150W +46.1+/-11.0|7.2s / 49|12 (8.9")|3.7 mas/0.34h (<99/h)|Faint ~16 nJy host|
|**AS1063b**|Abell S1063|342.231109|-44.544855|2025-09-22 (6882)|3293|F150W +83.3+/-10.9|10.5s / 108|8 (8.7")|6.7 mas/0.34h (<109/h)|Compact gal (nuclear)|

### Headline Targets
- **RXCJ0018c (Active Dec 5, 2026 transient, 24 days old):** Detected in PID 12782 after sub-pixel WCS alignment (dx=+10 mas, dy=+71 mas vs 2026-07-03) at **15.3 sigma combined** across all five bands: F150W +72.9+/-8.7 (8.4s), F200W +75.0+/-10.4 (7.2s), F277W +50.3+/-11.2 (4.5s), F356W +73.7+/-8.8 (8.4s), and F444W +55.0+/-11.7 nJy (4.7s). Absent on 2026-07-03 (PID 6882) and 2026-08-17 (PID 12782), stationary to 6.8 mas over 0.77 hr (<48 mas/hr), on the SE tip (~0.18 arcsec) of a faint tangential lensed arclet.
- **A2744b (3-epoch F200W-dropout red transient):** Bright on 2024-07-31 (PID 2561), absent in 2023-08 baseline data, and 100% vanished in 24 public Level-2 exposures from PID 10790 LAPIS on Nov 5-14, 2026 (matching 2023 to <1 nJy). Combined **20.9 sigma LW-only** detection: F277W +20.2+/-2.2 (9.3s), F356W +35.9+/-2.1 (17.1s), F444W +37.8+/-5.0 nJy (7.5s), with null SW excess in F150W (+0.5+/-2.7 nJy, 0.2s) and F200W (+4.0+/-2.4 nJy, 1.7s). Offset 0.101 arcsec NE of a compact galaxy, stationary to 15.6 mas over 3.56 hr (<13 mas/hr).
- **A370b:** 4-program hostless SN candidate (PIDs 1208, 5324, 5890, 6882), stationary to 4.0 mas over 7.11 days, AB > 29.5 host limit.
- **A2744c:** 5-program light curve stationary to 13.6 mas over 128.7 days, 0.036 arcsec from UNCOVER Seq 14645 (z_phot = 3.09, mu = 1.711).
- **SMACSc:** Unreported AB = 25.7 SN in SMACS J0723 ERO 2736 (2022-06-07), gone by 2026-06-05 (PID 6882), 17.3 arcsec dither span, 1.8 mas drift over 2.06 hr.

![RXCJ0018c WCS-aligned 5-band verification](findings/assets/jwst-cluster-field-transients-rxcj0018c-a2744b/rxcj0018c_5band_aligned.png)

![A2744b 3-epoch 5-band verification](findings/assets/jwst-cluster-field-transients-rxcj0018c-a2744b/a2744b_3epoch_5band.png)

## Discussion
Four caveats apply. First, the VENUS (GO 6882) and SN Helios (GO 12782) teams hold the same public MAST images and may maintain unpublished internal transient catalogs. Second, none of the 13 objects has a spectroscopic classification yet. Third, A2744c (0.036 arcsec host offset), AS1063a, and AS1063b lie near host centers, so AGN or TDE variability is not excluded versus nuclear supernovae. Fourth, A2744b has a 1.06 arcsec LW-only dither span in its bright visit, leaving a small residual optical-ghost risk despite clean 3-epoch disappearance and off-nuclear host offset. Rapid JWST NIRSpec follow-up of active target RXCJ0018c and host spectroscopy of A2744b are the decisive next steps.
