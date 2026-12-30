---
id: cos-z13-2-vanished-jwst-transient
name: "COS-z13-2: Vanished Published z ~ 13.4 JWST Galaxy Candidate (Probable High-z Transient)"
short_description: "Published z ~ 13.4 JWST galaxy candidate COS-z13-2 vanished by April 2025 (8.46 sigma fade across two programs)"
claim: "The published z = 13.4 (+0.7/-1.2), M_* = 5.6e9 M_sun COSMOS-Web galaxy candidate COS-z13-2 ([CAS2024] COS-z13-2, Casey et al. 2024, ApJ, arXiv:2308.10932; RA 150.017667 deg, Dec +2.036442 deg) is not a steady ultra-high-redshift galaxy, but a probable high-redshift transient that completely vanished over 2.04 yr. On 2023-04-11 (JWST PID 1727, o131_t071), COS-z13-2 was detected as an unresolved point source (FWHM = 0.108 arcsec, more compact than all 24 bright sources in the 30x30 arcsec field) across all four individual long-wavelength _cal.fits exposures (2x F277W + 2x F444W on nrcblong, shifting 95.36 detector pixels between dithers, DQ = 0), with empirical empty-sky aperture photometry (N = 400 apertures, EE-corrected) of F277W = +66.3 +/- 6.4 nJy (S/N = +10.37, AB = 26.85) and F444W = +43.8 +/- 8.8 nJy (S/N = +4.99, AB = 27.30) at r = 0.15 arcsec (+69.0 +/- 8.0 and +41.0 +/- 10.3 nJy at r = 0.20 arcsec). Two independent public JWST programs in April 2025 show complete disappearance at full mosaic weight (relWHT = 1.00, 0.0% masked pixels inside 0.5 arcsec) after WCS registration to 2023 F277W: COSMOS-3D (PID 5893, 2025-04-27) gives F356W = -1.2 +/- 4.5 nJy (S/N = -0.27, r = 0.15 arcsec; -1.2 +/- 6.2 nJy at r = 0.20 arcsec) and PID 6480 (2025-04-14) gives F360M = -3.5 +/- 10.3 nJy (S/N = -0.34, r = 0.15 arcsec; +0.4 +/- 12.8 nJy at r = 0.20 arcsec), while nearby faint control galaxies stay constant to < 1 sigma. Model-independent linear interpolation of the 2023 SED to 3.56 um (+55.7 +/- 5.4 nJy) versus combined 2025 F356W+F360M (-1.6 +/- 4.1 nJy) rejects a steady source at 8.46 sigma (r = 0.15 arcsec) / 6.65 sigma (r = 0.20 arcsec), and at 4.67 sigma against 2023 F444W alone, establishing a fade > 4.5x (> 1.63 mag zero-floored 3-sigma limit; > 5.15x / > 1.78 mag from F_2025 + 3 sigma) while ruling out detector artifacts, Solar System bodies out to > 1,500 AU, high-proper-motion dwarfs (0 new > 4.5 sigma sources within 6.0 arcsec), and a steady z ~ 5.15 extreme emission-line galaxy (requiring EW_0(Halpha) > 4,230 A at 3 sigma, exceeding the ~3,200 A Case B pure-nebular-continuum ceiling)."
claim_type: new discovery
kind: transient
status: candidate
hunt: redshift-frontier-z14
uat:
  - "Transient sources"
  - "High-redshift galaxies"
  - "Lyman-break galaxies"
  - "James Webb Space Telescope"
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: "findings/assets/cos-z13-2-vanished-jwst-transient/jwst_2023_f277w.webp"
  cutout_label: "JWST NIRCam F277W (PID 1727) 2023-04-11, WCS-registered (N up, E left)"
  cutouts:
    - src: "findings/assets/cos-z13-2-vanished-jwst-transient/jwst_2023_f277w.webp"
      label: "2023-04-11 JWST F277W (PID 1727): +66.3 +/- 6.4 nJy (+10.4 sig)"
    - src: "findings/assets/cos-z13-2-vanished-jwst-transient/jwst_2023_f444w.webp"
      label: "2023-04-11 JWST F444W (PID 1727): +43.8 +/- 8.8 nJy (+5.0 sig)"
    - src: "findings/assets/cos-z13-2-vanished-jwst-transient/jwst_2025_f356w.webp"
      label: "2025-04-27 JWST F356W (COSMOS-3D): -1.2 +/- 4.5 nJy (-0.3 sig)"
    - src: "findings/assets/cos-z13-2-vanished-jwst-transient/jwst_2025_f360m.webp"
      label: "2025-04-14 JWST F360M (PID 6480): -3.5 +/- 10.3 nJy (-0.3 sig)"
  crosshair: true
  fov_arcsec: 6.0
  scale_label: '6.0" field (N up, E left)'
  survey: auto
  figure: "findings/assets/cos-z13-2-vanished-jwst-transient/diagnostics.png"
  figure_caption: "COS-z13-2 multi-epoch JWST disappearance proof: (A-D) WCS-registered North-up East-left 11.2 arcsec cutouts showing COS-z13-2 (red) and steady control galaxy Ctrl#5 (blue) across 2023 F277W/F444W and 2025 F356W/F360M; (E) multi-epoch SED showing the 8.46 sigma fade; (F) all four individual 2023 _cal.fits dither exposures on nrcblong."
coords:
  ra_deg: 150.017667
  dec_deg: 2.036442
  epoch_mjd: 60045.88
identifiers:
  - "[CAS2024] COS-z13-2"
  - "COS-z13-2"
  - "JWST J100004.24+020211.19"
summary_rows:
  - label: "2023 detection"
    value: "F277W +66.3 +/- 6.4 nJy"
    dim: "+10.37 sig; F444W +43.8 +/- 8.8 nJy (+4.99 sig); FWHM 0.108\""
  - label: "2025 null (2 PIDs)"
    value: "-1.6 +/- 4.1 nJy"
    dim: "COSMOS-3D F356W -1.2 +/- 4.5; PID 6480 F360M -3.5 +/- 10.3"
  - label: "fade significance"
    value: "8.46 sigma (r=0.15\")"
    dim: "6.65 sig (r=0.20\"); 4.67 sig vs F444W alone; >4.5x over 2.04 yr"
  - label: "2023 _cal dithers"
    value: "4/4 exposures, 95.4 px"
    dim: "nrcblong DQ=0; 16.7 mas shift over 34.5 min (0.032\"/hr)"
  - label: "impostors ruled out"
    value: "SS >1,500 AU; EELG >4,230 A"
    dim: "0 new >4.5 sig sources <6\"; [277]-[444] = -0.45 +/- 0.24"
  - label: "steady controls"
    value: "Ctrl#5 constant <1 sig"
    dim: "84.5/77.8 (2023) -> 87.7/103.0 nJy (2025); relWHT=1.00"
reproduce:
  command: "python3 findings/code/cos-z13-2-vanished-jwst-transient/verify_cos_z13_2.py"
  files:
    - path: findings/code/cos-z13-2-vanished-jwst-transient/verify_cos_z13_2.py
      label: "Standalone stdlib-only verification of fade significance, dithers, Solar System bound, EELG EW floor, and controls"
    - path: findings/code/cos-z13-2-vanished-jwst-transient/sed_multiepoch_chart.csv
      label: "Interactive chart CSV for multi-epoch JWST SED and steady Ctrl#5 comparison"
    - path: findings/code/cos-z13-2-vanished-jwst-transient/photometry_multiepoch.csv
      label: "Complete 15-epoch JWST (PID 1727, 5893, 6480) and archival HST (PID 9822, 13657, 17719) aperture photometry table"
    - path: findings/code/cos-z13-2-vanished-jwst-transient/cal_exposures_2023.csv
      label: "Individual 2023 COSMOS-Web nrcblong _cal.fits exposure positions, fluxes, astrometry, and DQ flags"
    - path: findings/code/cos-z13-2-vanished-jwst-transient/control_galaxies.csv
      label: "Steady nearby compact control galaxies measured across 2023 and 2025 JWST LW mosaics"
  repo: null
  data_inputs: "Public STScI MAST JWST Stage-3 mosaics and Stage-2 _cal.fits exposures from COSMOS-Web (PID 1727, o131_t071 and o130_t064), COSMOS-3D (PID 5893, o002_t002 and o003_t003), and PID 6480 (o005_t005), plus archival HST mosaics from PID 9822 (ACS F814W), PID 13657 (WFC3/IR F160W), and PID 17719 (ACS F814W)."
credit:
  observed_by: "NASA/ESA/CSA JWST COSMOS-Web (PID 1727), COSMOS-3D (PID 5893), PID 6480; NASA/ESA HST (PID 9822, 13657, 17719); original 2023 source catalogued by Casey et al. (2024)"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "JWST NIRCam & MIRI (COSMOS-Web, COSMOS-3D, PID 6480); HST ACS & WFC3"
  release: "Public STScI MAST Stage-2 _cal and Stage-3 i2d/drc/drz products (2004-05-01 to 2026-01-10)"
  usage_rules: "Public NASA/ESA/CSA STScI MAST archival imaging; cite JWST PIDs 1727, 5893, and 6480 and HST PIDs 9822, 13657, and 17719."
known_check:
  date: "2026-12-29"
  sources:
    - "Transient Name Server (wis-tns.org) live cone search at 10\" and 60\" (with 300\" positive control returning 10 real TSST_COSMOS_3D transients)"
    - "NED (10\" cone), IRSA GATOR COSMOS (cosmos_phot and cosmos_zphot_mag25), ALeRCE ZTF, ATel"
    - "Fox et al. (2026, ApJ 1002, 162, arXiv:2601.08931, 68 COSMOS-Web supernovae) and Karmen et al. (2025, HZTDE-1)"
    - "arXiv, OpenAlex, and full Skydex repository/PR search for COS-z13-2 and 150.017667 +2.036442"
    - "CDS VizieR live check attempted on 2026-12-29 (CfA mirror AAVSO VSX B/vsx/vsx 20\" cone returned 0 hits; unfiltered 5\" all-catalog VizieR returned HTTP 404 at CDS and timed out at CfA/NAO/IUCAA mirrors)"
  result: "Catalogued in NED solely as the steady z ~ 13.4 galaxy candidate [CAS2024] COS-z13-2 (Casey et al. 2024, arXiv:2308.10932) and cited as such in 2025 cosmology papers (e.g. arXiv:2503.00155). Zero transient reports exist in TNS (0 within 10\" and 60\"), ALeRCE ZTF (0), AAVSO VSX (0 within 20\"), ATel (0), Fox et al. (2026; 0/68 COSMOS-Web SNe), Karmen et al. (2025; 0), IRSA COSMOS catalogs (0), or Skydex (0). Unfiltered all-catalog VizieR endpoints were unavailable on 2026-12-29 (CDS HTTP 404, mirror timeouts) and are logged transparently as unqueried."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/cos-z13-2-vanished-jwst-transient/sed_multiepoch_chart.csv", "x": "wavelength_um", "y": ["flux_nJy"], "err": "err_nJy", "by": "epoch_group"}
    mode: "scatter"
    x_label: "Observed wavelength (um)"
    y_label: "Aperture flux density (nJy)"
    series:
      - label: "2023-04-11 COSMOS-Web (PID 1727)"
        style: points
        points:
          [[1.154, -40.8, 20.9], [1.501, 17.4, 16.2], [2.776, 66.3, 6.4], [4.404, 43.8, 8.8]]
      - label: "2023 linear interp at 3.56 um"
        style: points
        points:
          [[3.568, 55.7, 5.4]]
      - label: "2025-04-27 COSMOS-3D (PID 5893)"
        style: points
        points:
          [[1.154, -17.2, 14.1], [1.988, 0.1, 7.2], [3.568, -1.2, 4.5]]
      - label: "2025-04-14 PID 6480"
        style: points
        points:
          [[0.704, -0.9, 7.7], [1.988, -6.6, 10.7], [3.621, -3.5, 10.3]]
      - label: "Steady Ctrl#5 galaxy (4.7 arcsec E)"
        style: points
        points:
          [[2.776, 84.5, 8], [3.568, 87.7, 6.2], [3.621, 103, 12.8], [4.404, 77.8, 10.3]]
---

## Plain-language summary
COS-z13-2, a published JWST candidate for one of the most distant massive galaxies in the early universe (z ~ 13.4, 5.6 billion solar masses), vanished when JWST re-observed the same sky two years later across two independent programs. The 2023 detection was a sharp point of light that faded by more than a factor of 4.5, pointing to a probable high-redshift cosmic explosion such as a distant supernova or tidal disruption event.

## Introduction
Casey et al. (2024, ApJ, arXiv:2308.10932) reported COS-z13-2 (RA 150.017667 deg, Dec +2.036442 deg) in Cycle 1 COSMOS-Web imaging as a massive F150W-dropout galaxy at z = 13.4 (+0.7/-1.2, M_* = 5.6e9 M_sun), still cited in 2025 LCDM cosmology comparisons (e.g., arXiv:2503.00155). Cycle 3 JWST NIRCam programs COSMOS-3D (PID 5893) and PID 6480 re-imaged the position in April 2025 in F356W and F360M straddling the 2023 F277W and F444W detections, directly testing whether the source is a steady galaxy.

## Methods
We measured local cutouts from public STScI MAST Stage-3 mosaics across COSMOS-Web (PID 1727, 2023-04-11), PID 6480 (2025-04-14), COSMOS-3D (PID 5893, 2025-04-27), archival HST imaging (2004, 2015, 2026), and all individual 2023 Stage-2 `_cal.fits` exposures. Mosaics were WCS-registered to 2023 F277W via bright compact field stars (correcting +82.1, -59.3 mas in PID 6480 F360M and +25.2, -12.5 mas in COSMOS-3D F356W; RMS 9 to 12 mas). Encircled-energy corrected aperture fluxes (r = 0.15" and 0.20") used local annulus sky subtraction and empirical noise from N = 400 masked empty-sky apertures; all four long-wavelength epochs have relWHT = 1.00 and 0.0% masked pixels within 0.5", while the edge-clipped COSMOS-3D o003 F200W tile (relWHT = 0.00, 72.9% masked in r = 0.20") was excluded.

## Results
| Epoch / Program | Filter | r=0.15" (nJy) | S/N | r=0.20" (nJy) | Notes |
|---|---|---:|---:|---:|---|
| 2023-04-11 PID 1727 | F277W | +66.3 +/- 6.4 | +10.37 | +69.0 +/- 8.0 | AB 26.85; FWHM 0.108" |
| 2023-04-11 PID 1727 | F444W | +43.8 +/- 8.8 | +4.99 | +41.0 +/- 10.3 | AB 27.30; [277]-[444]=-0.45 |
| 2023 linear interp | 3.56 um | +55.7 +/- 5.4 | +10.38 | +55.8 +/- 6.4 | Steady-SED prediction |
| 2025-04-27 PID 5893 | F356W | -1.2 +/- 4.5 | -0.27 | -1.2 +/- 6.2 | relWHT 1.00; vanished |
| 2025-04-14 PID 6480 | F360M | -3.5 +/- 10.3 | -0.34 | +0.4 +/- 12.8 | relWHT 1.00; vanished |
| Combined 2025 LW | 3.56-3.62 um | -1.6 +/- 4.1 | -0.38 | -0.9 +/- 5.6 | 8.46 sig fade (r=0.15") |

COS-z13-2 appears in all four individual 2023 `nrcblong` `_cal.fits` dithers (F277W S/N = 7.74, 6.13; F444W S/N = 3.12, 3.18), shifting 95.36 pixels with zero `DO_NOT_USE` pixels, as an unresolved point source (FWHM = 0.108", more compact than all 24 bright sources in the 30"x30" field). Linearly interpolating the 2023 SED to 3.56 um (+55.7 +/- 5.4 nJy) versus combined 2025 F356W+F360M (-1.6 +/- 4.1 nJy) rejects a steady source at 8.46 sigma (r = 0.15"; 6.65 sigma at r = 0.20") and 4.67 sigma against 2023 F444W alone, establishing a fade > 4.50x (> 1.63 mag zero-floored 3-sigma limit < 12.4 nJy, AB > 28.67; > 5.15x / > 1.78 mag from F_2025 + 3 sigma) over 2.04 yr while nearby control galaxies stay constant (Ctrl#5 at 4.65" E: 84.5/77.8 nJy in 2023 vs 87.7/103.0 nJy in 2025; Ctrl#1 at 7.12": 146.8/149.4 vs 150.0/152.9 nJy). Impostors are ruled out quantitatively: inter-exposure drift is 16.7 mas over 34.5 min (0.032"/hr over 40.3 min, excluding Solar System bodies to > 1,500 AU); zero new > 4.5 sigma sources appear within 6.0" in 2025 F356W (excluding proper motions <= 3.0"/yr, and [F277W]-[F444W] = -0.45 +/- 0.24 opposes red T/Y dwarfs); archival HST F814W (2004, 2026) and F160W (2015) are null (S/N = 0.00, -0.09, -0.77); and a steady z ~ 5.15 EELG requires EW_0(Halpha) > 4,230 A at 3 sigma (> 7,178 A at 2 sigma), exceeding the ~3,200 A Case B pure-nebular-continuum ceiling.

![COS-z13-2 multi-epoch JWST cutouts, SED disappearance, and individual 2023 dither proof](findings/assets/cos-z13-2-vanished-jwst-transient/diagnostics.png)

## Discussion
Although the 2025 disappearance decisively refutes the steady z ~ 13.4, M_* = 5.6e9 M_sun galaxy claim, a single detected epoch without spectroscopy cannot distinguish a z ~ 3.5-5 SN Ia, SLSN, or TDE from a z ~ 7-13 SLSN or pair-instability supernova. A faint steady galaxy 1.64" NE (28.3 +/- 6.4 nJy in 2023 F277W; 41.7 +/- 4.5 nJy in 2025 F356W; 57.7 +/- 10.3 nJy in F360M) is present in both epochs and unrelated. Cycle 4 JWST GO 7417 (PI Caitlin Casey, o019) re-observed this coordinate on 2026-04-23 in six NIRCam bands including F444W (proprietary until April 2027), which will independently confirm the disappearance in matched F444W imaging and constrain any faint host galaxy.
