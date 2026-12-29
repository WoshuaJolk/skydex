---
id: roman-xmmlss-nir-einstein-ring-j022204
name: "Roman J022204.34-034019.4 + Companion Strong Lens J022230.30-031508.6"
batch_count: 2
short_description: "NIR-only Roman WFI Einstein ring (theta_E=1.53\") and companion double lens around DESI ellipticals in XMM-LSS"
claim: "Five-band NASA Roman Space Telescope WFI deep imaging in XMM-LSS (Program 1400) combined with DESI DR1 spectroscopy discovers a flagship Grade-A near-complete 360-degree NIR-only Einstein ring candidate, J022204.34-034019.4 (skycell 035m03x38y40; theta_E = 1.528 arcsec, q_l = 0.784, gamma = 0.053, rchi2 = 1.97, Delta BIC = +10,633 over a non-lens elliptical ring), invisible in Subaru HSC g, r, i around a quenched giant elliptical at z_l = 0.278785 +/- 0.000012 (DESI TARGETID 39627694748475692, VDISP = 297.6 +/- 4.5 km/s predicting SIS theta_E = 1.51 arcsec at z_s = 1.0). PSF-matched 5-band photometry separates the bright SW compact knot at (-0.62\", -1.40\") as an unrelated resolved blue-white interloper (F087-F213 = +0.91 +/- 0.01, 1.39 mag bluer than the North arc, 1.05 mag/arcsec^2 brighter peak SB), exposing the true South red counter-arc at (-0.01\", -1.18\") matching the North arc F146-F213 color to 0.01 mag (+1.04 vs +1.03) and blindly predicted to 0.14 arcsec (2.5 Roman pixels) from a North-only (dDec > -0.45\") SIE+shear fit. A companion Grade B+/A- double-image candidate, J022230.30-031508.6 (skycell 035m03x36y46; DESI TARGETID 39627706815482623, z_l = 0.370614 +/- 0.000070, VDISP = 278.4 +/- 66.7 km/s), shows a model-free 180-degree asymmetry NNE inner counter-image at (+0.06\", +0.55\") (F146 S/N = +143.4, 167 deg opposite the SW arc, matched red color) reproduced by global SIE+shear (theta_E = 1.055 arcsec, PA within 2.9 deg of light, rchi2 = 2.89), though an unlensed 14-parameter two-component pair achieves lower rchi2 (2.42, Delta BIC = -2,303). Both systems have zero prior strong-lens matches across Skydex, lenscat, Lines et al. (2026), Euclid ECLIPSE/Q1, and VizieR, and remain candidates pending source spectroscopy."
claim_type: new discovery
kind: gravitational-lens
status: candidate
hunt: strong-lenses-roman
uat:
  - "Strong gravitational lensing"
  - "Einstein rings"
  - "Giant elliptical galaxies"
  - "Near infrared astronomy"
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: "findings/assets/roman-xmmlss-nir-einstein-ring-j022204/cutout_j022204_rgb.webp"
  cutout_label: 'J022204.34-034019.4 (Grade A NIR Ring, theta_E=1.53") | Roman WFI F213/F129/F087 RGB'
  cutouts:
    - src: "findings/assets/roman-xmmlss-nir-einstein-ring-j022204/cutout_j022204_rgb.webp"
      label: 'J022204.34-034019.4 (Grade A, z_l=0.2788, theta_E=1.53") | Roman WFI F213/F129/F087 RGB'
    - src: "findings/assets/roman-xmmlss-nir-einstein-ring-j022204/cutout_j022204_resid.webp"
      label: 'J022204.34-034019.4 | Roman F146 galaxy-subtracted Einstein ring and SW blue interloper'
    - src: "findings/assets/roman-xmmlss-nir-einstein-ring-j022204/cutout_j022230_rgb.webp"
      label: 'J022230.30-031508.6 (Grade B+/A-, z_l=0.3706, theta_E=1.05") | Roman WFI F146/F106/F087 RGB'
    - src: "findings/assets/roman-xmmlss-nir-einstein-ring-j022204/cutout_j022230_resid.webp"
      label: 'J022230.30-031508.6 | Roman F146 galaxy-subtracted SW arc and NNE inner counter-image'
  crosshair: false
  fov_arcsec: 6.0
  scale_label: '6.0" field (0.055"/px NASA Roman WFI L3 skycells; N up, E left)'
  survey: auto
  figure: "findings/assets/roman-xmmlss-nir-einstein-ring-j022204/diagnostics.png"
  figure_caption: "NASA Roman WFI XMM-LSS strong-lens audit diagnostics. Top (J022204.34-034019.4): Roman NIR RGB showing the 360-degree red ring and blue SW interloper, Subaru HSC-DR3 i optical non-detection, F146 galaxy-subtracted residual with SW interloper masked, full SIE+shear model (theta_E=1.53\", Delta BIC=+10,633), and blind North-only to South prediction hitting the South red counter-arc to 0.14\". Bottom: 5-band PSF-matched NIR SEDs separating the red ring from the SW interloper and deflector, companion J022230.30-031508.6 Roman RGB, model-free 180-deg asymmetry F146 counter-image (S/N=+143.4), global SIE+shear model (theta_E=1.05\", 2.9 deg from light PA), and DESI DR1 lens spectra with VDISP."
coords:
  ra_deg: 35.518064
  dec_deg: -3.672051
identifiers:
  - "Roman J022204.34-034019.4"
  - "WISEA J022204.32-034019.2"
  - "Gaia DR3 2490286531450135168"
  - "DESI 39627694748475692"
  - "Roman J022230.30-031508.6"
  - "WISEA J022230.30-031508.7"
  - "DESI 39627706815482623"
summary_rows:
  - label: "flagship grade A"
    value: 'J022204.34-034019.4 (theta_E=1.53")'
    dim: "360-deg NIR-only ring (HSC gri invisible); Delta BIC=+10,633 vs ring"
  - label: "blind test & knot"
    value: 'Pred S-arc offset 0.14" (2.5 px)'
    dim: "SW blue interloper 1.39 mag bluer; N/S red arcs match F146-F213 to 0.01 mag"
  - label: "DESI kinematics"
    value: "z_l=0.2788, VDISP=297.6+/-4.5 km/s"
    dim: 'logM*=11.67, DN4000=2.00; SIS theta_E=1.51" (z_s=1.0) / 1.69" (z_s=1.5)'
  - label: "companion B+/A-"
    value: 'J022230.30-031508.6 (theta_E=1.05")'
    dim: "z_l=0.3706; 180-deg asym NNE counter S/N=+143.4; SIE PA 2.9 deg from light"
  - label: "honest caveat"
    value: "No z_s; T1588 2-comp dBIC=-2,303"
    dim: "Both require source spectroscopy; T1588 double is B+/A- vs Grade A ring"
  - label: "novelty audit"
    value: "0 lens hits across 10 archives"
    dim: "Skydex, lenscat, Lines+26, ECLIPSE, Q1, 22 VizieR, NED, Gaia DR3, OpenAlex"
reproduce:
  command: "python3 findings/code/roman-xmmlss-nir-einstein-ring-j022204/verify_roman_lenses.py"
  files:
    - path: findings/code/roman-xmmlss-nir-einstein-ring-j022204/verify_roman_lenses.py
      label: "Standalone pure-stdlib verification of photometry, SW interloper separation, DESI VDISP-to-SIS theta_E, BIC, chart CSV, and novelty receipts"
    - path: findings/code/roman-xmmlss-nir-einstein-ring-j022204/lens_candidates_summary.csv
      label: "Complete verified parameters for J022204.34-034019.4 and J022230.30-031508.6 (Roman, DESI DR1, LS-DR10, SIE+shear, blind test, Delta BIC)"
    - path: findings/code/roman-xmmlss-nir-einstein-ring-j022204/roman_photometry_components.csv
      label: "PSF-matched 5-band Roman WFI aperture magnitudes, colors, peak surface brightnesses, and 180-degree asymmetry S/N"
    - path: findings/code/roman-xmmlss-nir-einstein-ring-j022204/roman_sed_chart.csv
      label: "Chart-backing CSV of F146-normalized PSF-matched Roman WFI SEDs for both systems"
    - path: findings/code/roman-xmmlss-nir-einstein-ring-j022204/novelty_receipts.csv
      label: "Gate 1 and Gate 2 archive zero-hit audit receipts and disclosed upstream service outages"
  repo: null
  data_inputs: "Public NASA Roman WFI L3 skycells via STScI MAST (Program 1400, skycells 035m03x38y40 across F087/F106/F129/F146/F213 and 035m03x36y46 across F087/F106/F129/F146), DESI DR1 iron redrock and FastSpecFit v3.0 spectra (healpix 176/17694, sv1/dark and main/bright), Subaru HSC-SSP DR3 optical cutouts, and DESI Legacy Imaging Surveys DR10 Tractor models."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope Wide Field Instrument (High Latitude Wide Area Survey PID 1400, MAST); DESI Collaboration (DESI DR1); Subaru Hyper Suprime-Cam SSP DR3; DESI Legacy Imaging Surveys DR10"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "NASA Roman Space Telescope WFI (PID 1400), DESI DR1, Subaru HSC-SSP DR3, DESI Legacy Imaging Surveys DR10"
  release: "Public MAST Roman PID 1400 L3 skycells, DESI DR1, HSC-DR3, and LS-DR10"
  usage_rules: "All Roman WFI, DESI DR1, HSC-DR3, and LS-DR10 datasets are public archival releases (NASA/STScI MAST CC0; DESI/Legacy Surveys CC BY 4.0) with no proprietary data."
known_check:
  date: "2026-12-29"
  sources:
    - "Skydex local index (all findings/*.md) and live GitHub PR search"
    - "lenscat strong-lens compilation (32,838 rows, 423 in XMM-LSS)"
    - "Lines et al. (2026, arXiv:2612.29317 / Zenodo 25235257; 579 early Roman strong-lens candidates)"
    - "Euclid DR1 ECLIPSE (arXiv:2611.15883 / Zenodo 19654904; 26,662 rows) and Euclid Q1 SLDE (2,584 rows)"
    - "22 major VizieR strong-lens tables within 30 arcsec (SuGOHI I-X, SL2S, CFHTLS, DES, DESI Legacy)"
    - "Unfiltered All-VizieR metadata sweep (150 catalogs examined for J022204, 128 for J022230 at 10 arcsec)"
    - "ESA Gaia DR3/DR4 TAP (10-20 arcsec), NED TAP (15 arcsec), OpenAlex, and arXiv coordinate-alias searches"
  result: "Zero prior strong-lens matches for either system: 0 in Skydex, 0 in lenscat (nearest 826.9\" for J022204 and 543.7\" for J022230), 0 in Lines et al. (2026; nearest 36.06 deg), 0 in Euclid DR1 ECLIPSE (nearest 23.43 deg), 0 in Euclid Q1 SLDE (nearest 27.35 deg), 0 rows across 22 VizieR strong-lens tables within 30\", 0 cluster BCG or strong-lens hits in unfiltered VizieR (150/128 catalogs), NED lists only ordinary host entries WISEA J022204.32-034019.2 (G, z=0.279) and WISEA J022230.30-031508.7 with no lens classification, Gaia DR3 lists 2490286531450135168 (G=21.05, non_single_star=0) for J022204 and 0 DR3/DR4 NSS orbits, and 0 hits in OpenAlex/arXiv. SIMBAD TAP (HTTP 404/timeout) and initial upstream NED/Gaia DR4 TAP outages during the audit are disclosed transparently."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-xmmlss-nir-einstein-ring-j022204/roman_sed_chart.csv", "x": "wavelength_um", "y": ["flux_ratio_f146"], "err": "flux_ratio_err", "by": "component"}
    mode: "scatter"
    x_label: "Observed wavelength (um)"
    y_label: "F_nu / F_F146 (PSF-matched)"
    series:
      - label: "J022204 North red arc"
        style: points
        points:
          [[0.869, 0.312, 0.009], [1.06, 0.637, 0.013], [1.293, 0.847, 0.011], [1.464, 1, 0], [2.125, 2.592, 0.027]]
      - label: "J022204 South red counter-arc"
        style: points
        points:
          [[0.869, 0.585, 0.024], [1.06, 1.042, 0.035], [1.293, 0.763, 0.028], [1.464, 1, 0], [2.125, 2.604, 0.065]]
      - label: "J022204 SW blue interloper"
        style: points
        points:
          [[0.869, 0.607, 0.006], [1.06, 0.931, 0.009], [1.293, 1.001, 0.008], [1.464, 1, 0], [2.125, 1.403, 0.013]]
      - label: "J022204 Deflector (z=0.279)"
        style: points
        points:
          [[0.869, 0.505, 0.002], [1.06, 0.795, 0.003], [1.293, 0.984, 0.003], [1.464, 1, 0], [2.125, 1.544, 0.005]]
      - label: "J022230 SW red arc"
        style: points
        points:
          [[0.869, 0.284, 0.004], [1.06, 0.66, 0.008], [1.293, 0.903, 0.009], [1.464, 1, 0]]
      - label: "J022230 NE counter-image"
        style: points
        points:
          [[0.869, 0.318, 0.011], [1.06, 0.596, 0.022], [1.293, 0.979, 0.024], [1.464, 1, 0]]
---

## Plain-language summary

In deep near-infrared images from NASA's Nancy Grace Roman Space Telescope (XMM-LSS), we discovered a nearly complete 360-degree Einstein ring around a massive dead elliptical galaxy that is invisible in deep optical Subaru imaging, plus a companion double-image lens candidate nearby. Independent DESI spectroscopy confirms both foreground ellipticals and measures a stellar velocity dispersion for the flagship deflector matching the observed 1.53 arcsec ring radius.

## Introduction

Dusty or high-redshift lensed galaxies can vanish in optical surveys like Subaru HSC while glowing brightly in diffraction-limited space near-infrared imaging. NASA Roman WFI deep-tier skycells in XMM-LSS (Program 1400, 0.055 arcsec/px, F087 to F213) overlap DESI DR1 spectroscopy, enabling joint morphological, photometric, and kinematic strong-lens verification.

## Methods

Raw MAST Roman WFI L3 cutouts were extracted directly from LZ4-compressed ASDF skycells (`0.000 px` WCS registration residual across all 14 visits of `035m03x38y40` for `J022204.34-034019.4` in F087/F106/F129/F146/F213 and 7 visits of `035m03x36y46` for `J022230.30-031508.6` in F087/F106/F129/F146, with both lensed features confirmed across 3/3 independent F146 visits). Deflectors were subtracted with PSF-convolved two-component Sersic fits cross-checked against elliptical isophotes and model-free 180-degree asymmetry `I(x,y) - I(-x,-y)`. We measured PSF-matched multi-band colors, compared PSF-convolved `SIE+shear` (`k=14`) fits against competing non-lens models (an 11-parameter elliptical ring for `J022204`; a 14-parameter two-component pair for `J022230`), ran a blind North-only (`dDec > -0.45"`) counter-arc prediction test on `J022204`, and extracted DESI DR1 iron redrock and FastSpecFit v3.0 spectra (healpix `176/17694`).

## Results

![NASA Roman WFI XMM-LSS strong-lens diagnostics](findings/assets/roman-xmmlss-nir-einstein-ring-j022204/diagnostics.png)

| System | RA, Dec (deg) | Skycell / Bands | DESI `z_l` (`VDISP`) | `SIE+shear` (`rchi2`) | Competing Model (`Delta BIC`) | Blind / Asym Test | Grade |
|---|---|---|---|---|---|---|---|
| **J022204.34-034019.4** (`T142`) | `35.518064, -3.672051` | `035m03x38y40` (5 bands) | `0.278785` (`297.6 +/- 4.5 km/s`) | `theta_E=1.528"`, `q=0.784`, `gamma=0.053` (`1.97`) | Ellip. ring (`3.93`, `+10,633`) | N-only hits S-arc to `0.14"` (`2.5 px`) | **Grade A** |
| **J022230.30-031508.6** (`T1588`) | `35.626270, -3.252390` | `035m03x36y46` (4 bands) | `0.370614` (`278.4 +/- 66.7 km/s`) | `theta_E=1.055"`, `q=0.625`, `PA=-73.3 deg` (`2.89`) | 2-comp pair (`2.42`, `-2,303`) | 180-deg asym NNE `S/N=+143.4` | **Grade B+/A-** |

**Flagship `J022204.34-034019.4` (Grade A):** Roman shows a near-complete 360-degree NIR-only Einstein ring invisible in Subaru HSC `g, r, i`. The North arc (`F087-F213 = +2.30 +/- 0.03`) is `1.09 mag` redder than the deflector (`+1.21`), ruling out a foreground stellar ring or spiral arm at `z = 0.279`. PSF-matched 5-band photometry proves the bright SW knot at `(-0.62", -1.40")` is an unrelated resolved blue-white interloper (`F087-F213 = +0.91 +/- 0.01`, `1.39 mag` bluer than the North arc, `FWHM = 0.22-0.24"`, peak `SB_F146 = 19.51` vs `20.56 mag/arcsec^2`, violating surface-brightness conservation by `1.05 mag/arcsec^2`). Separating it exposes the true South red counter-arc at `(-0.01", -1.18")`, matching the North arc `F146-F213` color to `0.01 mag` (`+1.04 +/- 0.03` vs `+1.03 +/- 0.01`, `SB_F146 = 21.19`). Masking the SW interloper (`r < 0.38"`), full-ring `SIE+shear` (`theta_E = 1.528"`, `rchi2 = 1.97`) beats a non-lens elliptical ring (`rchi2 = 3.93`) by `Delta BIC = +10,633`, and fitting strictly `dDec > -0.45"` blindly predicts the hidden South red counter-arc at `(+0.11", -1.11")` (`0.14"` = `2.5` Roman pixels from observed). DESI DR1 (`TARGETID 39627694748475692`) confirms a dead giant elliptical (`z_l = 0.278785 +/- 0.000012`, `DN4000 = 1.995`, `AGE = 12.6 Gyr`, `log(M_*/Msun) = 11.670 +/- 0.002`, LS-DR10 Sersic `n = 5.60`, `r_e = 15.0 kpc`) whose aperture-corrected `sigma_e2 = 281.2 km/s` predicts SIS `theta_E = 1.51"` at `z_s = 1.0` (`1.69"` at `z_s = 1.5`), matching observed `1.53"`.

**Companion `J022230.30-031508.6` (Grade B+/A-):** Model-free 180-degree asymmetry detects an opposite NNE inner counter-image at `(+0.06", +0.55")` (`167 deg` opposite the SW arc at `(-0.61", -1.38")`) at `S/N = +143.4` (`F146`), `+42.5` (`F129`), `+28.8` (`F106`), and `+32.4` (`F087`), matching the SW arc's red color (`F087-F146 = +1.24 +/- 0.04` vs `+1.37 +/- 0.01`, `+0.34-0.47 mag` redder than deflector `+0.90`). DESI DR1 (`TARGETID 39627706815482623`) confirms a quenched elliptical (`z_l = 0.370614 +/- 0.000070`, `log(M_*/Msun) = 11.288`, `VDISP = 278.4 +/- 66.7 km/s`), and global `SIE+shear` (`theta_E = 1.055"`, `q_l = 0.625`, `PA = -73.3 deg`, `rchi2 = 2.89`) aligns with deflector light (`q = 0.67`, `PA = -76.2 deg`) to `2.9 deg` with no prior while reproducing the NNE image to `< 0.01"`.

## Discussion

Both objects remain candidates until NIR spectroscopy confirms `z_s > z_l` for the arcs (no background lines appear above `5 sigma` in the optical DESI fibers). For `J022230.30-031508.6`, because it is a double rather than a closed ring, an unlensed 14-parameter two-component red pair achieves lower `rchi2` (`2.42` vs `2.89`, `Delta BIC = -2,303`), so it is honestly graded B+/A- alongside flagship Grade-A `J022204.34-034019.4`. SIMBAD TAP (HTTP 404/timeout) and initial upstream NED/Gaia DR4 TAP outages are disclosed transparently; all 10 reachable strong-lens and all-sky archives (Skydex, `lenscat`, Lines et al. 2026, Euclid DR1 ECLIPSE, Euclid Q1 SLDE, 22 VizieR lens tables, unfiltered VizieR metadata, NED, Gaia DR3, OpenAlex/arXiv) confirm zero prior lens reports. NIR spectroscopy (JWST/NIRSpec or VLT/ERIS) is the decisive next step to confirm `z_s` and total Einstein mass (`M_E ~ 3.5-3.9e11 Msun` for `J022204`).
