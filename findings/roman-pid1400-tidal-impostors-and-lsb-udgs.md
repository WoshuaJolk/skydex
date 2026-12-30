---
id: roman-pid1400-tidal-impostors-and-lsb-udgs
name: "ROMAN1400-LSB-1 + 5 newly cataloged XMM-LSS stellar tidal features in Roman WFI Program 1400"
short_description: "New NGC 1052-field low-surface-brightness galaxy candidate and 5 newly cataloged XMM-LSS tidal features in Roman WFI"
claim: "Across 18.61 deg^2 deduplicated union area (6.59 deg^2 NGC 1052 F158 + 12.02 deg^2 XMM-LSS 5-band) of NASA Roman WFI Program 1400, an optical-plus-Roman search identifies one detached low-surface-brightness galaxy candidate unlisted in NED, six working VizieR LSB/tidal catalogs, Desmons+25, Huang+22, SGA-2020, arXiv, and Skydex (ROMAN1400-LSB-1, 0.99 deg NW of NGC 1052, DECam g-band Sersic Re = 8.60 +/- 0.57 arcsec, q = 0.50, mu_0,g,0 = 26.01, m_g,0 = 20.68, +5.5 sigma unbiased empirical Roman F158, distance UNDECIDED), five newly cataloged XMM-LSS stellar tidal loops, shells, and plumes around spectroscopic z = 0.044-0.092 hosts (32.8-88.6 kpc projected host separation, visible in >=104 arcsec HSC-DR3 and sharply resolved at 0.055 arcsec/px in Roman F146), and a 0.055 arcsec/px Roman F146 view of the prior Desmons+25 tidal bridge on XMM-04."
claim_type: new discovery
kind: low-surface-brightness-galaxy
hunt: lsb-dwarf-galaxies
uat:
  - Low surface brightness galaxies
  - Dwarf galaxies
  - Galaxy tides
moving: false
discoverer: "Andrew Montague (@montnyc)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/roman-pid1400-tidal-impostors-and-lsb-udgs/cutout_ls_n1.webp"
      label: "Blanco DECam LS-DR10 grz · 90\" (ROMAN1400-LSB-1)"
    - src: "findings/assets/roman-pid1400-tidal-impostors-and-lsb-udgs/cutout_roman_n1.webp"
      label: "NASA Roman WFI F158 · 90\" (0.31\" sigma smoothed)"
  fov_arcsec: 90
  scale_label: "15\" (1.5 kpc at 20 Mpc)"
coords:
  ra_deg: 39.7535
  dec_deg: -7.4087
identifiers:
  - "ROMAN1400-LSB-1"
  - "XMM-07 (PGC 1046045 loop)"
  - "1B-B6 (PGC 1048394 umbrella)"
  - "XMM-06 (WISEA J021803.49-062422.6 loop)"
  - "XMM-08 (PGC 1068430 plume)"
  - "XMM-10 (PGC 1053379 shell)"
  - "XMM-04 (Desmons+25 37488969935508746)"
summary_rows:
  - label: Lead LSB candidate
    value: "ROMAN1400-LSB-1"
    dim: "Re_g = 8.60±0.57\", mu_0,g,0 = 26.01, +5.5σ F158"
  - label: Newly cataloged tidal features
    value: "5 in XMM-LSS (+1 prior)"
    dim: "All 5 around spec-z hosts (sep 32.8-88.6 kpc); XMM-04 in Desmons+25"
  - label: Deduplicated union area
    value: "18.61 deg^2"
    dim: "6.59 NGC 1052 + 12.02 XMM-LSS (16 controls)"
  - label: Roman L3 sky preservation
    value: "out to r = 40.5\""
    dim: "NGC 1052-DF4 unclipped mosaic (sky = 0.227 MJy/sr)"
reproduce:
  command: "python3 -I findings/code/roman-pid1400-tidal-impostors-and-lsb-udgs/reproduce.py --offline"
  files:
    - path: "findings/code/roman-pid1400-tidal-impostors-and-lsb-udgs/reproduce.py"
      label: "Live MAST/LS/IRSA/Gaia/Gate-0 mosaic analysis and offline verifier"
    - path: "findings/code/roman-pid1400-tidal-impostors-and-lsb-udgs/build_manifest.py"
      label: "MAST API script to rebuild manifest_all_dec23_28.json and union sky areas"
    - path: "findings/code/roman-pid1400-tidal-impostors-and-lsb-udgs/sweep_optical_wavelet.py"
      label: "Frozen Stage-1 B3-spline wavelet detector"
    - path: "findings/code/roman-pid1400-tidal-impostors-and-lsb-udgs/run_injection_completeness.py"
      label: "240 real-sky synthetic Sersic injection-recovery script"
    - path: "findings/code/roman-pid1400-tidal-impostors-and-lsb-udgs/FREEZE.txt"
      label: "Pre-run frozen selection rules, SHA-256 checksum, and dated Amendment 1"
    - path: "findings/code/roman-pid1400-tidal-impostors-and-lsb-udgs/results.json"
      label: "Complete photometry, Sersic fit, Gaia WCS, live Gate 0 log, and controls"
    - path: "findings/code/roman-pid1400-tidal-impostors-and-lsb-udgs/catalog.csv"
      label: "Machine-readable catalog of ROMAN1400-LSB-1, 6 tidal features, and 5 controls"
    - path: "findings/code/roman-pid1400-tidal-impostors-and-lsb-udgs/chart_data.csv"
      label: "Color-surface-brightness dataset backing the viewer plot"
  data_inputs: "NASA Roman WFI Program 1400 Level-3 ASDF coadds (MAST, Dec 23-28, 2026; F158 and F146, primary + adjacent skycells; manifest rebuildable via build_manifest.py), Subaru HSC-SSP PDR3 and Blanco DECam LS-DR10 FITS cutouts (Legacy Survey Viewer), IRSA SandF11 dust maps, Desmons+25 (Zenodo 15022908), Huang+22 (GitHub), and Gaia DR3 / GLADE+ / SDSS DR16 / SGA-2020 (VizieR CfA)."
credit:
  observed_by: "NASA Roman Space Telescope WFI (Program 1400 HLWAS), CTIO Blanco DECam (DESI Legacy Surveys DR10), Subaru HSC-SSP PDR3"
  measured_by: "Andrew Montague (@montnyc)"
  found_by: "Andrew Montague (@montnyc)"
data:
  survey: "NASA Roman WFI Program 1400, DESI Legacy Surveys DR10, Subaru HSC-SSP PDR3"
  release: "Public MAST PID 1400 Level-3 (Dec 23-28, 2026), LS-DR10, HSC PDR3"
  usage_rules: "Public archive data; credit NASA/STScI Roman PID 1400, DESI Legacy Surveys, and HSC-SSP."
known_check:
  date: "2026-12-29"
  sources:
    - "Live NED cone search (25 arcsec) run inside reproduce.py (2026-12-29T19:13:16Z)"
    - "Live VizieR CfA 6 verified LSB & tidal catalogs (Greco+18, SMUDGes23, Tanoglidis+21, Paudel+23, Atkinson+13, Bilek+20; positive-control verified on DF5, [GGS2018] 314, T1A-02)"
    - "Live Desmons et al. 2025 HSC-SSP Tidal Feature Catalogue (Zenodo 15022908, 34,331 rows)"
    - "Live Huang & Fan 2022 HSC-SSP tidal ETG catalog (2,649 rows)"
    - "Live arXiv API (PGC hosts, Roman PID 1400 topic, and ROMAN1400-LSB-1 coords)"
    - "Live SIMBAD TAP 15 arcsec cone + reference audit via simbad.idia.ac.za (2026-12-29)"
    - "SGA-2020 & live macrogrants/skydex main + open PRs"
  result: "NED returned OK on all 7 targets. Zero target (<=25 arcsec) and zero host (<=90 arcsec) hits across all 6 working VizieR CfA catalogs, Huang+22, arXiv, SGA-2020, and Skydex. SIMBAD TAP via simbad.idia.ac.za returns 0 matches within 15 arcsec on ROMAN1400-LSB-1, 1B-B6, XMM-06, and XMM-08, 0 within 5 arcsec on XMM-04, and only ordinary VIDEO NIR survey galaxy entries on XMM-07 (VIDEO J022554.42-052151.14 @ 2.60 arcsec) and XMM-10 (VIDEO J022357.31-044737.91 @ 2.47 arcsec), each citing only the VIDEO survey paper (2013MNRAS.428.1281J) with zero tidal/LSB reports. Desmons+25 (Zenodo 15022908) matches XMM-04 host (object_id 37488969935508746, sep 3.4 arcsec, tail=1), credited as a prior detection; zero Desmons+25 tidal matches on the other 5 hosts or ROMAN1400-LSB-1. Unavailable/not checked: VizieR CfA mirrors of Kado-Fong+18 and Sola+22 (note: live SDSS DR16 check finds 1/6 hosts with SDSS spectra required by Kado-Fong+18)."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-pid1400-tidal-impostors-and-lsb-udgs/chart_data.csv", "x": "g_minus_r0", "y": ["mu0_g0"], "err": "mu0_g0_err", "by": "roman_class"}
    mode: "scatter"
    x_label: "Optical color (g - r)0 (AB mag)"
    y_label: "Core surface brightness mu_g,0 (mag/arcsec^2)"
    invert_y: true
    series:
      - label: "New LSB galaxy candidate"
        style: points
        points:
          [[0.56, 26.44, 0.08]]
      - label: "Newly cataloged tidal feature"
        style: points
        points:
          [[0.64, 27.29, 0.41], [0.69, 27.08, 0.2], [0.52, 26.43, 0.08], [0.76, 27.82, 0.44], [0.64, 26.75, 0.37]]
      - label: "Prior tidal feature (Desmons+25)"
        style: points
        points:
          [[0.49, 26.68, 0.1]]
      - label: "Known LSB/UDG control"
        style: points
        points:
          [[0.65, 24.7, 0.04], [0.42, 26.14, 0.1], [0.59, 26.26, 0.14], [0.51, 25.46, 0.04], [0.72, 26.37, 0.08]]
---

## Plain-language summary

Searching 18.6 square degrees of ground-based optical sky overlapped by NASA's newly released Roman Space Telescope infrared survey turns up one detached, previously unlisted low-surface-brightness galaxy candidate near NGC 1052 (`ROMAN1400-LSB-1`) verified independently in DECam and Roman `F158`. In the XMM-LSS patch, the same search also catalogs five previously unlisted stellar tidal loops, shells, and plumes around spectroscopic hosts—plus a sharp `0.055"/px` Roman `F146` view of a sixth tidal bridge previously flagged by Desmons et al. (2025).

## Introduction

Deep optical searches routinely discover faint low-surface-brightness (LSB) dwarf candidates down to $\mu_{0,g} \approx 26.5\text{--}27.8\,\mathrm{mag\,arcsec}^{-2}$, where faint outer tidal loops and shells can mimic isolated dwarfs in narrow `<60"` triage cutouts. Fresh December 23-28, 2026 NASA Roman WFI Program 1400 Level-3 coadds preserve the full zodiacal sky (`0.227 MJy/sr` in `F158`, verified monotonically positive out to $r = 40.5''$ on an unclipped mosaic of `NGC 1052-DF4`), pairing space-resolution NIR morphology with deep ground optical imaging.

## Methods

We froze a B3-spline à trous wavelet detector (`FREEZE.txt`, with dated Amendment 1) across `18.61 deg^2` deduplicated union area (`882/882` tiles, `0` failed; areas from `build_manifest.py`): `6.59 deg^2` in NGC 1052 (`307` Blanco DECam LS-DR10 tiles) and `12.02 deg^2` in XMM-LSS (`575` Subaru HSC-DR3 tiles with forced LS-DR10 checks). Stage-1 sensitivity used 240 real-sky synthetic Sérsic injections (`results.json`, `80%-100%` recovery at `Re = 8"-12"`, `$\mu_{0,g} \le 26.8$`); live Gaia DR3 verified Roman WCS across all 11 primary skycells (`0.4-30.3 mas`, total radial offset `<= 0.55 px`). Survivors were mosaicked across adjacent skycells into sky-matched `130"` Roman `F158`/`F146` frames (`100%` covered at `104"`), measured with unbiased symmetric `3σ`-clipped sky apertures, and checked against IRSA dust (`E(B-V) = 0.0195-0.0250`, `I100 = 1.14-1.50 MJy/sr`) and 4-quadrant star-halo symmetry.

## Results

Our pipeline blindly recovered `16` known LSB/UDG benchmarks (`11` in NGC 1052 including `DF4, DF5, DF7, DF1, RCP 14, RCP 28`; `5` in XMM-LSS including `HSC-UDG J022120` and `[GGS2018] 241/314/327`). In NGC 1052 (`0.99°` NW of NGC 1052), **`ROMAN1400-LSB-1`** (`RA = 39.7535°`, `Dec = -7.4087°`) is independently detected in DECam LS-DR10 and an unclipped `130"` Roman `F158` mosaic (`363.9 s`, `+5.5σ` unbiased empirical SNR, `$\mu_{F158,r<6"} = 25.85 \pm 0.20$`). Star- and neighbor-masked native `0.262"/px` DECam 2D Sérsic fitting yields `$R_{e,g} = 8.60 \pm 0.57''$`, `$n_g = 0.67 \pm 0.07$`, `$q_g = 0.50 \pm 0.03$`, `$\mu_{0,g,0} = 26.01$`, `$m_{g,0} = 20.68$` (`$R_{e,g+r} = 9.34 \pm 0.47''$`, `$m_{r,0} = 19.94$`), and it passes the 4-quadrant star-symmetry test around its `19.1"` neighbor star (`37,369-37,385` px/aperture: `+0.00622` vs `+0.00024 / +0.00076 / +0.00021 MJy/sr`). In XMM-LSS, five newly cataloged diffuse detections (`XMM-07, 1B-B6, XMM-06, XMM-08, XMM-10`) prove to be stellar tidal loops, umbrella/concentric shells, and a broad tidal plume around spectroscopic `z = 0.044-0.092` hosts at `32.8-88.6 kpc` projected host separation (links already visible in `104"` HSC-DR3, resolved sharply at `0.055"/px` in Roman `F146` at `+3.5σ` to `+10.7σ`), while `XMM-04` provides a `0.055"/px` Roman `F146` view (`+18.6σ`) of a tidal bridge previously flagged in Desmons et al. (2025, Zenodo `15022908`).

![Unclipped 104-arcsec Roman WFI mosaics (N up, E left; 20-arcsec bars) of ROMAN1400-LSB-1 (F158, 0.31-arcsec Gaussian sigma smoothed), five newly cataloged XMM-LSS tidal features and prior Desmons+25 bridge XMM-04 (F146, labeled with projected host separation), and L3 sky benchmark NGC 1052-DF4 (F158).](findings/assets/roman-pid1400-tidal-impostors-and-lsb-udgs/gallery_roman_audit.webp)

| Target | RA, Dec (J2000) | Optical $\mu_{g,0}$, $(g-r)_0$ | Roman $\mu_{r<6"}$ (SNR) | Morphology & Host Separation |
| :--- | :--- | :--- | :--- | :--- |
| **ROMAN1400-LSB-1** | `39.7535, -7.4087` | `26.44±0.08`, `+0.56±0.11` | `F158` `25.85±0.20` (`+5.5σ`) | Detached LSB candidate (`Re_g=8.60±0.57"`, `q=0.50`; `0.99°` NW of NGC 1052; dist `UNDECIDED`) |
| **XMM-07** | `36.4769, -5.3635` | `27.29±0.41`, `+0.64±0.60` | `F146` `25.01±0.31` (`+3.5σ`) | Double-walled stellar tidal loop apex (`PGC 1046045`, `z=0.0542`, host sep `88.6` kpc) |
| **1B-B6** | `35.9414, -5.1801` | `27.08±0.20`, `+0.69±0.28` | `F146` `25.58±0.22` (`+4.9σ`) | Stellar tidal umbrella shell (`PGC 1048394`, `z=0.0440`, host sep `54.5` kpc) |
| **XMM-06** | `34.5185, -6.4096` | `26.43±0.08`, `+0.52±0.11` | `F146` `25.57±0.10` (`+10.7σ`) | Curved stellar tidal loop (`WISEA J021803.49-062422.6`, `z=0.0921`, host sep `32.8` kpc) |
| **XMM-08** | `36.5105, -3.6661` | `27.82±0.44`, `+0.76±0.54` | `F146` `25.36±0.11` (`+10.2σ`) | Broad stellar tidal plume / loop (`PGC 1068430`, `z=0.0533`, host sep `32.6` kpc) |
| **XMM-10** | `35.9883, -4.7934` | `26.75±0.37`, `+0.64±0.54` | `F146` `25.12±0.16` (`+6.8σ`) | Concentric stellar tidal shell (`PGC 1053379`, `z=0.0445`, host sep `33.1` kpc) |
| **XMM-04** *(Desmons+25)* | `36.4328, -5.0353` | `26.68±0.10`, `+0.49±0.16` | `F146` `25.40±0.06` (`+18.6σ`) | Linear tidal bridge (prior tail in Desmons+25, Zenodo 15022908; `z_phot≈0.095–0.261`, sep `~40` kpc at `z=0.095`) |

## Discussion

Without a redshift or calibrated distance (`UNDECIDED`), `ROMAN1400-LSB-1` is classified strictly as an LSB galaxy candidate rather than a confirmed UDG: at the `D = 20.0 Mpc` NGC 1052 group distance its effective radius is `$R_e \approx 0.83\,\mathrm{kpc}$` (a nearby LSB dwarf), exceeding the `$1.5\,\mathrm{kpc}$` UDG threshold only for `$D \ge 36\,\mathrm{Mpc}$`. Three fainter candidates failed negative controls (`results.json`): `T1A-25` failed star-halo symmetry around a `17.4"` star (`+0.00217` vs `+0.00359 MJy/sr`), while `XMM-11` (`+1.02σ`) and `XMM-20` (`+1.74σ`) dropped below `2σ` after per-visit Roman sky matching. In XMM-LSS, `XMM-04` has uncertain photometric host redshift (`0.095` GLADE+ vs `0.261` Desmons+25), while all five newly cataloged features orbit spectroscopic hosts and illustrate why LSB dwarf triage requires wide (`>=100"`) cutouts. Deep spectroscopy or PSF-modeled Roman `F158` SBF on `ROMAN1400-LSB-1` are the decisive next steps.
