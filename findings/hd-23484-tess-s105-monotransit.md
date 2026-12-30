---
id: hd-23484-tess-s105-monotransit
name: "HD 23484 (TIC 129887847) Monotransit"
short_description: "Possible Saturn-sized planet grazing bright debris-disk star HD 23484, 53 light-years away, in TESS Sector 105"
claim: "TESS Sector 105 recorded a single symmetric, grazing 6,003 +/- 28 ppm transit (T0 = 4223.88895 +/- 0.00036 BTJD, T14 = 4.64 h, SNR = 317 in 20-s SPOC PDCSAP; 6,025 ppm in PDC-free neighbor-cotrended SAP) on the bright nearby debris-disk K2V star HD 23484 (V = 6.99, d = 16.16 pc). Exact quadratic limb-darkened modeling yields a grazing Saturn/sub-Jupiter candidate (b = 0.950 to 0.970, k = 0.102 to 0.114, Rp = 0.80 to 0.92 R_J, P_circ = 145 to 175 d), while archival AAT/UCLES and CORALIE radial velocities and VLT/SPHERE imaging exclude grazing stellar or brown-dwarf companions (Mp <= 0.60 to 0.75 M_J)."
claim_type: new discovery
kind: exoplanet-candidate
uat:
  - "Exoplanet astronomy"
  - "Transit photometry"
  - "Debris disks"
  - "Exoplanets"
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 90
  survey: auto
  figure: "findings/assets/hd-23484-tess-s105-monotransit/transit_diagnostics.webp"
  figure_caption: "HD 23484 TESS S105 monotransit: 20-s PDCSAP + grazing fit, neighbor-cotrended SAP, TPF pixel-depth map, and period/RV limits."
coords:
  ra_deg: 56.038221
  dec_deg: -38.281770
  epoch_mjd: null
identifiers:
  - "HD 23484"
  - "TIC 129887847"
  - "GJ 152"
  - "HIP 17439"
  - "Gaia DR3 4856592239127350400"
summary_rows:
  - label: "epoch (T0)"
    value: "4223.88895 BTJD"
    dim: "+/- 0.00036 d (2026-07-02 09:19 UTC, TESS S105)"
  - label: "depth & SNR"
    value: "6,003 +/- 28 ppm"
    dim: "SNR 317 (20-s) / 162 (2-m); 6,025 ppm PDC-free SAP"
  - label: "grazing fit"
    value: "Rp = 0.80 to 0.92 R_J"
    dim: "b = 0.950 to 0.970, k = 0.102 to 0.114, T14 = 4.64 h"
  - label: "period (inferred)"
    value: "P_circ = 145 to 175 d"
    dim: "a = 0.52 to 0.58 AU, Teq = 285 to 305 K (P < 67.4 d excl.)"
  - label: "mass limit"
    value: "Mp <= 0.60 to 0.75 M_J"
    dim: "19 AAT/UCLES + 5 CORALIE RVs, Gaia RUWE 1.011, SPHERE null"
  - label: "host star"
    value: "HD 23484 (K2V, V = 6.99)"
    dim: "16.162 pc (52.7 ly), inclined Herschel debris disk (>= 60 deg)"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Hours from mid-transit (BTJD 4223.88895)"
    y_label: "Relative flux"
    y_ref: 1.0
    series:
      - label: "TESS S105 20-s PDCSAP (12-min median)"
        points:
          - [-5.902, 1.000058, 6.1e-05]
          - [-5.702, 0.999967, 6.1e-05]
          - [-5.502, 0.99988, 6.1e-05]
          - [-5.299, 1.000072, 6.2e-05]
          - [-5.103, 0.999881, 6.2e-05]
          - [-4.902, 0.999853, 6.3e-05]
          - [-4.702, 1.00017, 6.1e-05]
          - [-4.502, 0.999986, 6.1e-05]
          - [-4.302, 0.999999, 6.1e-05]
          - [-4.102, 1.000032, 6.1e-05]
          - [-3.899, 1.000103, 6.3e-05]
          - [-3.702, 1.000095, 6.1e-05]
          - [-3.502, 0.999885, 6.1e-05]
          - [-3.302, 0.999982, 6.1e-05]
          - [-3.103, 0.999952, 6.2e-05]
          - [-2.902, 1.0001, 6.2e-05]
          - [-2.702, 1.000085, 6.1e-05]
          - [-2.5, 0.999844, 6.2e-05]
          - [-2.302, 0.999844, 6.1e-05]
          - [-2.102, 0.999635, 6.1e-05]
          - [-1.902, 0.99916, 6.1e-05]
          - [-1.702, 0.998311, 6.1e-05]
          - [-1.503, 0.997549, 6.2e-05]
          - [-1.302, 0.996574, 6.1e-05]
          - [-1.099, 0.995905, 6.2e-05]
          - [-0.903, 0.995222, 6.3e-05]
          - [-0.701, 0.994745, 6.3e-05]
          - [-0.499, 0.994359, 6.2e-05]
          - [-0.3, 0.994029, 6.4e-05]
          - [-0.104, 0.99391, 6.2e-05]
          - [0.098, 0.994029, 6.2e-05]
          - [0.295, 0.994066, 6.2e-05]
          - [0.498, 0.994352, 6.1e-05]
          - [0.698, 0.994684, 6.1e-05]
          - [0.897, 0.995258, 6.2e-05]
          - [1.098, 0.99599, 6.1e-05]
          - [1.298, 0.996561, 6.1e-05]
          - [1.498, 0.997553, 6.1e-05]
          - [1.698, 0.998282, 6.1e-05]
          - [1.898, 0.999018, 6.2e-05]
          - [2.098, 0.999645, 6.1e-05]
          - [2.303, 0.999871, 6.4e-05]
          - [2.498, 1.00001, 6.1e-05]
          - [2.697, 1.000111, 6.7e-05]
          - [2.901, 1.000119, 6.2e-05]
          - [3.101, 1.000012, 6.2e-05]
          - [3.298, 1.000057, 6.1e-05]
          - [3.498, 1.000056, 6.1e-05]
          - [3.699, 1.000153, 6.2e-05]
          - [3.898, 0.999824, 6.1e-05]
          - [4.097, 1.000001, 6.2e-05]
          - [4.296, 0.999727, 6.5e-05]
          - [4.498, 0.999924, 6.1e-05]
          - [4.703, 1.000075, 6.5e-05]
          - [4.901, 0.999917, 6.2e-05]
          - [5.104, 1.00005, 6.4e-05]
          - [5.299, 0.999873, 6.1e-05]
          - [5.499, 0.999936, 6.1e-05]
          - [5.699, 1.000094, 6.1e-05]
          - [5.899, 1.000034, 6.1e-05]
      - label: "PDC-free neighbor-cotrended SAP (20-min)"
        points:
          - [-5.835, 0.999854, 0.000167]
          - [-5.502, 0.999676, 0.000167]
          - [-5.169, 0.999937, 0.000167]
          - [-4.835, 1.000076, 0.000167]
          - [-4.502, 1.000043, 0.000167]
          - [-4.169, 0.999986, 0.000167]
          - [-3.835, 0.999999, 0.000167]
          - [-3.502, 0.999871, 0.000167]
          - [-3.169, 0.999872, 0.000167]
          - [-2.835, 0.999494, 0.000167]
          - [-2.502, 0.999914, 0.000167]
          - [-2.169, 0.999616, 0.000167]
          - [-1.822, 0.998714, 0.000176]
          - [-1.502, 0.99756, 0.000167]
          - [-1.168, 0.996288, 0.000167]
          - [-0.835, 0.994969, 0.000167]
          - [-0.504, 0.993567, 0.000176]
          - [-0.164, 0.993537, 0.000187]
          - [0.165, 0.993918, 0.000167]
          - [0.498, 0.993945, 0.000167]
          - [0.832, 0.994914, 0.000167]
          - [1.159, 0.99598, 0.000176]
          - [1.498, 0.997068, 0.000167]
          - [1.832, 0.998709, 0.000167]
          - [2.165, 0.999275, 0.000167]
          - [2.493, 1.000238, 0.000176]
          - [2.848, 1.000179, 0.000176]
          - [3.16, 0.999741, 0.000176]
          - [3.498, 1.000216, 0.000167]
          - [3.848, 0.999637, 0.000176]
          - [4.167, 1.000146, 0.000176]
          - [4.498, 0.999981, 0.000167]
          - [4.832, 1.000023, 0.000167]
          - [5.178, 1.000084, 0.000176]
          - [5.499, 1.000066, 0.000167]
          - [5.832, 0.999794, 0.000167]
      - label: "Quadratic LD grazing fit (b = 0.95, k = 0.102)"
        points:
          - [-6.0, 1.0]
          - [-5.514, 1.0]
          - [-5.029, 1.0]
          - [-4.543, 1.0]
          - [-4.057, 1.0]
          - [-3.571, 1.0]
          - [-3.086, 1.0]
          - [-2.6, 1.0]
          - [-2.5, 1.0]
          - [-2.4, 1.0]
          - [-2.3, 1.0]
          - [-2.2, 0.999905]
          - [-2.1, 0.999684]
          - [-2.0, 0.99939]
          - [-1.9, 0.999046]
          - [-1.8, 0.998668]
          - [-1.7, 0.998268]
          - [-1.6, 0.997856]
          - [-1.5, 0.997442]
          - [-1.4, 0.997033]
          - [-1.3, 0.996635]
          - [-1.2, 0.996254]
          - [-1.1, 0.995894]
          - [-1.0, 0.995558]
          - [-0.9, 0.99525]
          - [-0.8, 0.994971]
          - [-0.7, 0.994724]
          - [-0.6, 0.994508]
          - [-0.5, 0.994325]
          - [-0.4, 0.994176]
          - [-0.3, 0.994059]
          - [-0.2, 0.993976]
          - [-0.1, 0.993927]
          - [0.0, 0.99391]
          - [0.1, 0.993927]
          - [0.2, 0.993976]
          - [0.3, 0.994059]
          - [0.4, 0.994176]
          - [0.5, 0.994325]
          - [0.6, 0.994508]
          - [0.7, 0.994724]
          - [0.8, 0.994971]
          - [0.9, 0.99525]
          - [1.0, 0.995558]
          - [1.1, 0.995894]
          - [1.2, 0.996254]
          - [1.3, 0.996635]
          - [1.4, 0.997033]
          - [1.5, 0.997442]
          - [1.6, 0.997856]
          - [1.7, 0.998268]
          - [1.8, 0.998668]
          - [1.9, 0.999046]
          - [2.0, 0.99939]
          - [2.1, 0.999684]
          - [2.2, 0.999905]
          - [2.3, 1.0]
          - [2.4, 1.0]
          - [2.5, 1.0]
          - [2.6, 1.0]
          - [3.086, 1.0]
          - [3.571, 1.0]
          - [4.057, 1.0]
          - [4.543, 1.0]
          - [5.029, 1.0]
          - [5.514, 1.0]
          - [6.0, 1.0]
reproduce:
  command: "python3 findings/code/hd-23484-tess-s105-monotransit/verify_hd23484_monotransit.py"
  files:
    - path: findings/code/hd-23484-tess-s105-monotransit/verify_hd23484_monotransit.py
      label: "Exact quadratic LD grazing transit fitter, profile-likelihood scan, and RV mass limits"
    - path: findings/code/hd-23484-tess-s105-monotransit/s105_20s_window.csv
      label: "TESS Sector 105 20-second SPOC PDCSAP and SAP light curve around T0 (+/- 8.4 h)"
    - path: findings/code/hd-23484-tess-s105-monotransit/s105_2min_cotrended.csv
      label: "TESS Sector 105 2-minute raw SAP cotrended against neighbor TIC 165199850"
    - path: findings/code/hd-23484-tess-s105-monotransit/s105_neighbors_and_tpf.json
      label: "Cam 4 CCD 3 comparison stars, TPF pixel-depth summary, and 5-sector period windows"
  repo: null
  data_inputs: "Public NASA TESS SPOC 20-s and 2-min light curves and Target Pixel Files from MAST (TIC 129887847 Sectors 31, 97, 105, 106, 107; S105 Cam 4 CCD 3 neighbor stars incl. TIC 165199850); Gaia DR3; archival AAT/UCLES (Wittenmyer & Marshall 2015), CORALIE (Soubiran et al. 2018), VLT/SPHERE (Bonavita et al. 2022), and HGCA (Brandt 2021)."
credit:
  observed_by: "NASA TESS mission (SPOC Sectors 31, 97, 105, 106, 107); ESA Gaia; AAT/UCLES; ESO CORALIE and VLT/SPHERE"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "TESS"
  release: "Public MAST SPOC Sectors 31, 97, 105, 106, and 107"
  usage_rules: "Public NASA MAST and ESA Gaia archive data."
known_check:
  date: "2026-12-29"
  sources:
    - "ExoFOP-TESS (TOI and CTOI tables for TIC 129887847)"
    - "NASA Exoplanet Archive (pscomppars and TOI catalogs)"
    - "SIMBAD, VizieR, and Gaia DR3 / DR4 NSS and exoplanet tables"
    - "Archival RV and imaging studies (Wittenmyer & Marshall 2015; Soubiran et al. 2018; Bonavita et al. 2022; Brandt 2021)"
    - "arXiv, OpenAlex, and Skydex existing findings and open PRs"
  result: "HD 23484 is a known nearby K2V debris-disk host (Ertel et al. 2014) with no previously reported transiting planet, TOI, CTOI, or radial-velocity planet."
reported_to: "emailed Rob Wittenmyer (MINERVA-Australis / AAT), Hugh Osborn, and Sam Gill on 2026-12-29; ExoFOP CTOI pending"
---

## Plain-language summary
The bright nearby star HD 23484, located 52.7 light-years away and known to host a tilted belt of dusty debris, dimmed smoothly by 0.60% for 4.6 hours on 2 July 2026 in TESS Sector 105. The symmetric, grazing drop matches a temperate Saturn-sized planet candidate orbiting roughly every 5 to 6 months, and if confirmed it would be one of the brightest known temperate transiting gas-giant hosts.

## Introduction
HD 23484 (TIC 129887847, GJ 152, HIP 17439; V = 6.99, Tmag = 6.192, K = 4.934) is a nearby K2V star at 16.162 +/- 0.006 pc with a Herschel-resolved debris disk inclined by at least 60 deg (up to 82 deg at 3 sigma; Ertel et al. 2014). Discovering a transiting long-period giant planet around such a bright debris-disk host enables direct mass measurement, transmission spectroscopy, and planet-disk architecture tests.

## Methods
We analyzed public TESS SPOC 20-second and 2-minute light curves across five sectors (S31, S97, S105, S106, S107) and the Sector 105 Target Pixel File (Camera 4, CCD 3). We modeled the Sector 105 dip using an exact (<1e-12) quadratic limb-darkened integrator (Claret u1 = 0.415, u2 = 0.255) over linear and quadratic local baselines and ran profile-likelihood scans across radius ratio k = Rp/R*. To rule out instrumental, background, and blend systematics, we cotrended raw SAP against bright Camera 4 CCD 3 neighbor TIC 165199850 (0.55 deg away), inspected six same-CCD comparison stars, audited un-background-subtracted TPF apertures and outer-halo pixels, and checked Gaia DR3 plus archival precision radial velocities and high-contrast imaging.

## Results
| Quantity | Verified Value | Notes |
|---|---|---|
| Mid-transit T0 (BTJD) | 4223.88895 +/- 0.00036 | BJD_TDB 2461223.88895 (2026-07-02 09:19 UTC) |
| Transit depth | 6,003 +/- 28 ppm | 20-s PDCSAP (6,123 raw SAP; 6,025 neighbor-cotrended SAP) |
| Total duration T14 & SNR | 4.64 h; SNR 317 (20-s) | SNR 162 (2-min); mirror symmetry chi2 = 7.97 / 12 dof (p = 0.787) |
| Grazing geometry | b = 0.950 to 0.970, k = 0.102 to 0.114 | Rp = 0.80 to 0.92 R_J, chi2_red = 0.997 (no flat bottom) |
| Circular period & Teq | P_circ = 145 to 175 d; Teq = 285 to 305 K | M* = 0.87 M_sun, R* = 0.80 to 0.84 R_sun; P < 67.4 d excluded |
| Companion mass upper bound | Mp <= 0.60 to 0.75 M_J | 19 AAT/UCLES (14.0 m/s RMS) + 5 CORALIE (17.8 m/s) RVs |

The dip is absent in all six S105 Camera 4 CCD 3 comparison stars (the four bright T < 7 stars show -49 to -219 ppm in PDCSAP) and persists cleanly in PDC-free neighbor-cotrended SAP (6,025 ppm) after removing a shared ~200 to 450 ppm Camera-4 focus-breathing ripple. Un-background-subtracted TPF photometry yields 6,459 ppm in the optimal aperture and 6,201 ppm across the full 15x11 TPF; SAP_BKG shifts by -18 ppm of stellar flux (wrong sign for an asteroid or background dip), and all 132 pixels outside the optimal aperture drop coherently (3,752 ppm raw at 14.9 sigma; 4,393 ppm at 16.9 sigma after pointing detrending). Gaia DR3 shows RUWE = 1.011, NSS = 0, 23 RVS epochs (rv_chisq_pvalue = 0.464), and zero neighbors within 33.7" (brightest within 95" is 65x too faint). Profile-likelihood fits prefer a Saturn-sized planet over a grazing M-dwarf by 3.3 to 4.2 sigma on light-curve shape alone, while archival AAT/UCLES (Wittenmyer & Marshall 2015), CORALIE (Soubiran et al. 2018), VLT/SPHERE (Bonavita et al. 2022), and HGCA (Brandt 2021; chi2 = 3.92) independently reject M-dwarf and brown-dwarf companions.

![HD 23484 TESS Sector 105 monotransit diagnostics](findings/assets/hd-23484-tess-s105-monotransit/transit_diagnostics.webp)

## Discussion
Five SPOC sectors show no second transit or secondary eclipse, excluding P < 67.4 d (apart from narrow data-gap cracks) and leaving open period windows at 67 to 118 d, 144 to 236 d, and > 289 d; the subtle Camera-4 focus-breathing baseline ripple is accounted for in the neighbor-cotrended and quadratic-baseline fits. As a single monochrome event around a known debris-disk star, a rare, unusually symmetric dust-clump occultation cannot be ruled out with 100% certainty, although the mirror symmetry (p = 0.787) and spherical grazing fit (chi2_red = 0.997) strongly favor a solid planet. Because HD 23484 is V = 6.99, a modest southern precision radial-velocity campaign (such as MINERVA-Australis, HARPS, or CORALIE) over 6 to 12 months can decisively detect the expected ~15 to 30 m/s Keplerian orbit and predict the next transit epoch.
