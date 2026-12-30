---
id: toi-714-b-c
name: TOI-714 b & c (TIC 219195044 b & c)
short_description: 'Statistically validated super-Earth pair around 54.0 pc M1V dwarf TOI-714: 1.52 R⊕ (4.32 d) & 1.58 R⊕ (10.18 d)'
subtitle: 53.98 pc thick-disk M1V dwarf (T = 11.54, G = 12.58, K_s = 9.47, Pictor) · 26-sector TESS SPOC + SOAR HRCam & LCO SG1 · P = 4.32 & 10.18 d · 1.52 & 1.58 R⊕ · FPP = 4.31e-4 & 1.71e-3 (M=1)
claim: 'Twenty-six sectors of 120-s TESS SPOC photometry spanning 6.9 yr (Sectors 4-96, 2018-2025; 115 clean transits of TOI-714 b at SNR = 27.7 and 49 of TOI-714 c at SNR = 21.0 with mutual transits masked; PDCSAP vs. raw SAP <= 1.49 sigma, odd-even <= 1.36 sigma, modulo-4 p = 0.568 / 0.471, four-cycle depth coherence p = 0.650 / 0.942, full-phase [0.05, 0.95] eccentric secondary-eclipse empirical nulls p = 0.022 / 0.110 across 1,000 draws, and a strict 7:3 super-period timing null p = 0.136 / 0.385), ephemeris-verified uncontaminated 4.7-6.2 arcsec LCO 1.0 m SG1 on-target transit detections and NEB checks corroborated by 26-sector TESS Target Pixel File Host-vs-Rival PRF tests (Delta chi2 = +34.8 to +43.6; empirical bootstrap/Wilcoxon p = 0.003-0.034) formally clearing all three capable distant neighbors (TIC 219195046 at 14.6 arcsec, TIC 219195041 at 41.7 arcsec plus its 0.21 arcsec Gaia DR4 blend 5500471264876433027, and TIC 219195040 at 54.5 arcsec), archival SOAR 4.1 m HRCam I-band
  (879 nm) speckle imaging (UT 2019 Nov 9; strictly adopting the vector-extracted 5-sigma curve Delta I = 4.90 / 6.56 mag at 1.00 / 3.15 arcsec, IWA = 0.064 arcsec, zero companions), and live ESA Gaia DR4 astrometry and RVS spectroscopy (d = 53.976 +/- 0.015 pc, RUWE = 1.066, 0/4 non-single-star entries, NON_VARIABLE, 29-epoch RVS RV = 116.77 +/- 0.40 km/s with p_chi2 = 0.216, and a mild 2.09 sigma 600-star DR4-DR3 PMa at 0.0460 mas/yr, p = 0.113, conservatively bounded at 0.1099 mas/yr = 28.1 m/s; excluding 98.06% of simulated bound stellar companions >= 0.075 M_Sun in 0.05-500 AU and 98.14% overall) statistically validate both compact super-Earths orbiting the nearby thick-disk M1V dwarf TOI-714 (TIC 219195044, 2MASS J06093401-5349245, GALAH 171206005101305, UCAC4 181-007319, Gaia DR4 5500474185452572032): TOI-714 b (TOI-714.01, P = 4.3239285 +0.0000020/-0.0000024 d, R_p = 1.520 +/- 0.085 Earth radii, T_eq(A_B=0) = 607.3 K) and TOI-714 c (TOI-714.02, P = 10.1775683 +0.0000111/-0.0000119
  d, R_p = 1.575 +0.092/-0.089 Earth radii, T_eq(A_B=0) = 456.8 K; P_c/P_b = 2.35378). Across 120 pure single-planet-prior (M = 1.0) TRICERATOPS v1.1.0 realizations spanning 12 configurations without invoking any multiplicity boost, both planets validate decisively under both Stock and exact Jacobian cutoffs (TOI-714 b: FPP = 4.31e-4, 20/20 < 0.015, NFPP = 0.0; TOI-714 c: FPP = 1.71e-3, 20/20 < 0.015, NFPP = 0.0), resolving an exact Jacobian NFPP exceedance on TOI-714 c when TIC 219195041 is retained (6.40e-3) while demonstrating that SOAR imaging is indispensable (imaging-blind FPP = 0.0563 / 0.0888). Exact Laskar & Petit (2017) AMD (beta_AMD <= 0.289 up to e = 0.15), mutual Hill spacing Delta_H = 20.55, and decoupled 50,000-orbit pure-Newtonian variational MEGNO = 1.9999-2.0005 alongside a separate non-variational 1PN GR integration confirm regular stability (Zenodo 10.5281/zenodo.25489286). Formal planetary confirmation and official IAU nomenclature are deferred to community peer review.
  Statistical validation does not constitute dynamical mass confirmation.'
claim_type: confirmation
kind: exoplanet
uat:
- Exoplanets
- Transit photometry
- M dwarf stars
- Exoplanet systems
moving: false
discoverer: Anton Wilhelm Doos (@dlab-anton)
discovered_date: '2026-12-21'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 45
  survey: dss2
  blink_surveys:
  - dss2
  - unwise
coords:
  ra_deg: 92.3925039
  dec_deg: -53.8229238
identifiers:
- TOI-714 b
- TOI-714 c
- TOI-714.01
- TOI-714.02
- TOI-714
- TIC 219195044
- 2MASS J06093401-5349245
- GALAH 171206005101305
- UCAC4 181-007319
- WISE J060934.12-534923.4
- Gaia DR4 5500474185452572032
- Gaia DR3 5500474185452572032
- Gaia DR2 5500474185452572032
summary_rows:
- label: TOI-714 b (.01)
  value: 4.3239 d · 1.52 R⊕
  dim: ±0.085 R⊕ · T_eq = 607 K · FPP = 4.31e−4 (M=1) · NFPP = 0
- label: TOI-714 c (.02)
  value: 10.1776 d · 1.58 R⊕
  dim: +0.092/−0.089 R⊕ · T_eq = 457 K · FPP = 1.71e−3 (M=1) · NFPP = 0
- label: architecture
  value: P_c / P_b = 2.3538
  dim: Coplanar super-Earth pair (ξ_dur = 1.072) · Δ_H = 20.55 · β_AMD ≤ 0.289 · MEGNO = 2.00
- label: host star
  value: TOI-714 (TIC 219195044)
  dim: Thick-disk M1V (0.474 R☉, 0.472 M☉, 3680 K, log g = 4.76) · T = 11.54 · K_s = 9.47 · 53.98 pc
- label: imaging, SG1 & DR4
  value: SOAR HRCam + LCO + DR4
  dim: SOAR I (ΔI = 4.90/6.56 @ 1.0/3.15") · LCO 4.7–6.2" · RUWE = 1.066 · 98.1% 2D excl.
- label: archival preprint
  value: Zenodo 25489286
  dim: doi:10.5281/zenodo.25489286 (Concept DOI 10.5281/zenodo.25489285)
viewer_data:
  plot:
    mode: phase
    title: TOI-714 b (4.32 d) & c (10.18 d) — 26-sector TESS SPOC 5-min phase-folded transits
    x_label: Time from mid-transit (hours)
    y_label: Relative flux (ppm)
    y_ref: 0
    series:
    - label: TOI-714 b (P = 4.324 d, 115 transits, 5-min binned)
      points:
      - - -3.798
        - -119.8
        - 145.7
      - - -3.715
        - 141.7
        - 146.1
      - - -3.631
        - -87.1
        - 144.8
      - - -3.548
        - -0.0
        - 145.5
      - - -3.465
        - 48.7
        - 144.9
      - - -3.382
        - 99.8
        - 145.4
      - - -3.298
        - 147.8
        - 143.7
      - - -3.215
        - 141.9
        - 145.5
      - - -3.131
        - -229.9
        - 144.2
      - - -3.048
        - -35.2
        - 145.3
      - - -2.964
        - -258.9
        - 144.5
      - - -2.882
        - -123.7
        - 144.7
      - - -2.798
        - 79.6
        - 143.6
      - - -2.715
        - -148.9
        - 144.9
      - - -2.631
        - -21.1
        - 143.5
      - - -2.548
        - -127.6
        - 145.1
      - - -2.465
        - -224.1
        - 143.0
      - - -2.381
        - -21.2
        - 144.9
      - - -2.298
        - -84.3
        - 143.9
      - - -2.215
        - -75.6
        - 145.6
      - - -2.131
        - 127.0
        - 143.9
      - - -2.048
        - -100.5
        - 145.2
      - - -1.965
        - 12.4
        - 143.3
      - - -1.881
        - 6.2
        - 144.4
      - - -1.798
        - -63.8
        - 143.3
      - - -1.715
        - 51.2
        - 145.3
      - - -1.631
        - -143.3
        - 144.1
      - - -1.548
        - -30.8
        - 145.2
      - - -1.465
        - -247.7
        - 143.9
      - - -1.382
        - 71.5
        - 144.6
      - - -1.298
        - 252.0
        - 143.6
      - - -1.215
        - -6.2
        - 144.0
      - - -1.131
        - -48.4
        - 142.6
      - - -1.048
        - -54.8
        - 143.5
      - - -0.964
        - -25.1
        - 142.9
      - - -0.881
        - 102.7
        - 143.5
      - - -0.798
        - -269.4
        - 143.0
      - - -0.715
        - -874.2
        - 143.4
      - - -0.631
        - -988.2
        - 142.6
      - - -0.548
        - -1012.4
        - 143.7
      - - -0.464
        - -817.9
        - 142.3
      - - -0.382
        - -945.6
        - 143.7
      - - -0.298
        - -1086.9
        - 143.6
      - - -0.215
        - -1001.6
        - 144.4
      - - -0.131
        - -1057.7
        - 142.7
      - - -0.048
        - -938.3
        - 143.5
      - - 0.036
        - -1135.2
        - 142.4
      - - 0.119
        - -824.9
        - 143.1
      - - 0.202
        - -787.7
        - 141.8
      - - 0.285
        - -940.4
        - 142.9
      - - 0.369
        - -1080.3
        - 142.0
      - - 0.452
        - -1119.4
        - 142.6
      - - 0.536
        - -783.8
        - 141.8
      - - 0.618
        - -414.0
        - 143.1
      - - 0.702
        - -582.0
        - 141.6
      - - 0.785
        - -542.5
        - 142.6
      - - 0.869
        - 33.6
        - 142.6
      - - 0.952
        - -33.4
        - 142.9
      - - 1.036
        - 130.3
        - 141.6
      - - 1.118
        - -310.6
        - 143.4
      - - 1.202
        - -109.3
        - 141.4
      - - 1.285
        - -63.9
        - 143.2
      - - 1.369
        - 220.8
        - 141.8
      - - 1.452
        - -108.8
        - 143.4
      - - 1.535
        - -94.1
        - 141.8
      - - 1.619
        - 214.0
        - 143.2
      - - 1.702
        - -208.6
        - 141.6
      - - 1.785
        - -100.5
        - 142.4
      - - 1.869
        - -61.5
        - 141.9
      - - 1.952
        - 123.6
        - 144.0
      - - 2.035
        - 62.4
        - 141.6
      - - 2.119
        - -94.7
        - 142.6
      - - 2.202
        - 144.0
        - 141.6
      - - 2.285
        - 149.9
        - 142.4
      - - 2.369
        - -448.7
        - 141.4
      - - 2.452
        - 92.3
        - 143.0
      - - 2.535
        - -10.9
        - 141.6
      - - 2.619
        - -162.4
        - 142.4
      - - 2.702
        - 36.6
        - 141.6
      - - 2.785
        - -180.5
        - 143.2
      - - 2.869
        - -270.4
        - 141.4
      - - 2.952
        - -20.9
        - 143.2
      - - 3.035
        - 86.9
        - 142.1
      - - 3.119
        - -58.3
        - 143.2
      - - 3.202
        - 214.4
        - 143.4
      - - 3.285
        - 190.0
        - 143.5
      - - 3.369
        - 89.3
        - 142.6
      - - 3.452
        - 49.9
        - 144.2
      - - 3.535
        - -147.8
        - 142.6
      - - 3.619
        - -11.4
        - 144.0
      - - 3.702
        - -204.1
        - 143.2
      - - 3.785
        - 8.3
        - 144.0
      - - 3.834
        - -141.4
        - 372.8
    - label: TOI-714 c (P = 10.178 d, 49 transits, 5-min binned)
      points:
      - - -4.758
        - 125.9
        - 222.6
      - - -4.675
        - -48.9
        - 222.8
      - - -4.592
        - 282.7
        - 222.6
      - - -4.508
        - -458.5
        - 222.7
      - - -4.425
        - 180.0
        - 223.6
      - - -4.342
        - 147.2
        - 222.7
      - - -4.258
        - 205.7
        - 222.6
      - - -4.175
        - 167.6
        - 222.7
      - - -4.092
        - -229.4
        - 222.6
      - - -4.008
        - 39.8
        - 222.8
      - - -3.925
        - -129.0
        - 223.6
      - - -3.841
        - 73.9
        - 221.7
      - - -3.758
        - 51.6
        - 220.7
      - - -3.675
        - -366.0
        - 221.8
      - - -3.592
        - -293.6
        - 219.6
      - - -3.508
        - -279.7
        - 220.7
      - - -3.425
        - 251.5
        - 220.6
      - - -3.342
        - 392.3
        - 220.8
      - - -3.258
        - -154.5
        - 218.7
      - - -3.175
        - 65.3
        - 218.1
      - - -3.092
        - -304.5
        - 217.9
      - - -3.009
        - 390.2
        - 218.1
      - - -2.925
        - -140.4
        - 217.8
      - - -2.842
        - -413.8
        - 218.0
      - - -2.758
        - -189.7
        - 218.9
      - - -2.676
        - -161.4
        - 219.1
      - - -2.592
        - -233.3
        - 217.8
      - - -2.509
        - 119.9
        - 218.1
      - - -2.425
        - -248.7
        - 217.8
      - - -2.342
        - -393.0
        - 218.9
      - - -2.258
        - -103.8
        - 217.9
      - - -2.175
        - -325.3
        - 218.0
      - - -2.092
        - -41.2
        - 218.6
      - - -2.009
        - -66.4
        - 218.1
      - - -1.925
        - -26.3
        - 218.7
      - - -1.842
        - 82.5
        - 218.9
      - - -1.759
        - 477.2
        - 219.7
      - - -1.675
        - 261.7
        - 219.0
      - - -1.592
        - 200.1
        - 217.9
      - - -1.508
        - 15.1
        - 218.8
      - - -1.425
        - -27.3
        - 217.8
      - - -1.342
        - 186.1
        - 219.0
      - - -1.258
        - 45.4
        - 217.8
      - - -1.175
        - 95.6
        - 218.1
      - - -1.092
        - 304.4
        - 217.9
      - - -1.009
        - -228.8
        - 218.0
      - - -0.925
        - -569.9
        - 217.8
      - - -0.842
        - -862.4
        - 218.8
      - - -0.758
        - -898.7
        - 217.8
      - - -0.675
        - -789.2
        - 218.9
      - - -0.592
        - -1182.0
        - 217.8
      - - -0.509
        - -1044.7
        - 218.0
      - - -0.425
        - -1048.1
        - 217.8
      - - -0.342
        - -1074.8
        - 219.8
      - - -0.258
        - -836.9
        - 217.0
      - - -0.175
        - -1098.8
        - 218.8
      - - -0.092
        - -818.4
        - 217.0
      - - -0.009
        - -776.9
        - 219.6
      - - 0.075
        - -1066.0
        - 217.0
      - - 0.158
        - -899.9
        - 218.8
      - - 0.242
        - -1085.4
        - 217.9
      - - 0.325
        - -1105.3
        - 221.5
      - - 0.408
        - -903.6
        - 217.0
      - - 0.492
        - -1353.2
        - 218.7
      - - 0.575
        - -1171.4
        - 217.8
      - - 0.658
        - -957.4
        - 218.8
      - - 0.742
        - -841.8
        - 217.0
      - - 0.825
        - -508.7
        - 218.8
      - - 0.908
        - -745.1
        - 216.9
      - - 0.992
        - -326.7
        - 218.8
      - - 1.075
        - -226.4
        - 217.9
      - - 1.158
        - 172.3
        - 218.9
      - - 1.242
        - -40.4
        - 217.8
      - - 1.325
        - -211.4
        - 218.8
      - - 1.408
        - -215.9
        - 217.0
      - - 1.492
        - -88.7
        - 218.8
      - - 1.575
        - -19.8
        - 217.9
      - - 1.658
        - -118.4
        - 218.9
      - - 1.742
        - -47.9
        - 217.1
      - - 1.825
        - -142.2
        - 218.9
      - - 1.908
        - 264.9
        - 218.0
      - - 1.992
        - -245.5
        - 218.9
      - - 2.075
        - -108.5
        - 217.9
      - - 2.158
        - -453.4
        - 218.9
      - - 2.242
        - 142.9
        - 217.9
      - - 2.325
        - -97.7
        - 218.9
      - - 2.408
        - -247.2
        - 217.2
      - - 2.492
        - -47.5
        - 219.0
      - - 2.575
        - 168.0
        - 217.2
      - - 2.658
        - -117.7
        - 219.0
      - - 2.742
        - 49.6
        - 217.3
      - - 2.824
        - -96.1
        - 221.0
      - - 2.908
        - 139.7
        - 217.4
      - - 2.991
        - 148.0
        - 220.0
      - - 3.075
        - 31.8
        - 216.5
      - - 3.158
        - 372.4
        - 220.0
      - - 3.241
        - 108.7
        - 218.6
      - - 3.325
        - -221.6
        - 222.3
      - - 3.408
        - 262.0
        - 218.6
      - - 3.491
        - 249.7
        - 221.5
      - - 3.575
        - -102.3
        - 218.5
      - - 3.658
        - -20.1
        - 221.5
      - - 3.742
        - 70.5
        - 219.4
      - - 3.825
        - 305.6
        - 222.4
      - - 3.908
        - -158.2
        - 221.3
      - - 3.991
        - -165.9
        - 223.3
      - - 4.075
        - -245.3
        - 222.3
      - - 4.158
        - 277.1
        - 223.4
      - - 4.242
        - -277.5
        - 221.2
      - - 4.325
        - -118.6
        - 223.4
      - - 4.408
        - 114.3
        - 221.3
      - - 4.491
        - 99.2
        - 224.2
      - - 4.575
        - -294.5
        - 221.3
      - - 4.658
        - -214.8
        - 223.3
      - - 4.741
        - 287.5
        - 222.4
      - - 4.791
        - 34.1
        - 509.2
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: Public NASA MAST TESS SPOC 120-s light curves (26 sectors, Sectors 4-96; DOI 10.17909/t9-nmc8-f686) and 26 SPOC Target Pixel Files (DOI 10.17909/t9-yk4w-zc73), archival ExoFOP-TESS SOAR 4.1 m HRCam I-band speckle imaging (2019-11-09, Ziegler & Tokovinin), 15 TFOP SG1 ground-based transit and NEB-clearing datasets (14 LCO 1.0 m and 1 ExTrA 0.6 m), and two SMARTS 1.5 m CHIRON reconnaissance spectra (2023-03-29 & 2023-04-19; DOI 10.26134/ExoFOP5), ESA Gaia DR4/DR3 astrometry, RVS, GSP-Spec, and 600-star field control catalog, GALAH DR3, 2MASS, and the archival Zenodo reproducibility bundle (doi:10.5281/zenodo.25489286).
credit:
  observed_by: NASA TESS Mission (26 SPOC sectors), SOAR 4.1 m HRCam (C. Ziegler & A. Tokovinin), TFOP SG1 LCO 1.0 m & ExTrA 0.6 m observers, SMARTS 1.5 m CHIRON (S. Quinn), GALAH, ESA Gaia
  measured_by: Anton Wilhelm Doos (@dlab-anton)
  found_by: Original TESS Prime Mission SPOC alerts TOI-714.01 & TOI-714.02 (Guerrero et al. 2021) credited explicitly; statistically validated and multi-archive characterized by Anton Wilhelm Doos (@dlab-anton)
data:
  survey: NASA TESS (26 SPOC 120-s sectors), SOAR 4.1 m HRCam, TFOP SG1 LCO 1.0 m, SMARTS 1.5 m CHIRON, GALAH DR3, ESA Gaia DR4/DR3
  release: TESS Sectors 4-96 (2018-2025), ExoFOP SOAR/SG1/CHIRON (2019-2023), GALAH DR3, Gaia DR4/DR3
  usage_rules: Public NASA MAST, ExoFOP-TESS, ESA Gaia, 2MASS, GALAH, and VizieR archive data
known_check:
  date: '2026-12-21'
  sources:
  - NASA Exoplanet Archive (ps, pscomppars, toi)
  - ExoFOP-TESS (TOIs, CTOIs, planet_parameters, observing notes, SOAR 4.1 m HRCam speckle imaging, SMARTS 1.5 m CHIRON spectroscopy, 15 SG1 ground-based time-series datasets)
  - Harvard CfA SIMBAD Sesame name resolver and live SIMBAD TAP (oid 17843084, 8 aliases, 13 bibliographic references)
  - VizieR CfA queries across 11 catalogs (HARPS RVBank Trifonov 2020, TKS XX Polanski 2024, Brandt 2021 HGCA, Kervella 2022 PMa, ELODIE III/251, GALAH DR3, Ziegler 2021 SOAR, WDS, El-Badry 2021 wide binaries, Tokovinin MSC, Gaia DR3 NSS)
  - ESA Gaia DR4 & DR3 (astrometry, 4/4 non-single-star tables, variability tables [vari_summary TAP timed out externally while gaia_source reports phot_variable_flag = NON_VARIABLE], RVS, GSP-Spec, 150 arcsec cone, 600-star 11.20 <= G <= 12.95 DR4-DR3 PMa calibration)
  - 'RAVEN validation catalog (Lafarga et al. 2026 all 4 tables: val, val_rp8, vet, nsfp09)'
  - Live auto-fpp.com catalog
  - Seven 2026 exoplanet and companion compendia (Piccinini et al. 2026, Escolà-Rodrigo et al. 2026, Pagés Navarrete et al. 2026, Sharma 2026, Mathur et al. 2026, Daniel 2026, Claybrook 2026)
  - Bibliographic & preprint indices (arXiv, Crossref, live OpenAlex full-text 13/13 HTTP 200 queries across 50 raw hits, Zenodo quoted aliases)
  - Skydex published findings & open GitHub PRs, and public GitHub code/repository searches (44 raw matches triaged)
  - Five live coordinate-queried precision-RV archives (ESO Science Archive 180 arcsec raw + IVOA ObsCore + alias sweep across HARPS, ESPRESSO, NIRPS, CORALIE, FEROS, UVES; TNG/IA2 180 arcsec HARPS-N; Keck Observatory Archive 180 arcsec HIRES/KPF; WIYN/NEID 180 arcsec L0/L2; spectrum-filtered CADC IVOA ObsCore) plus the lfinnerty/RVfitting OHP SOPHIE RV-systems index
  result: Zero confirmed or statistically validated planets on NASA Exoplanet Archive (0 ps/pscomppars; 2 unvalidated PCs in toi), ExoFOP-TESS (TOI-714.01 & TOI-714.02 listed as PC, 0 CTOIs), SIMBAD TAP (13 non-blocking host/demographic/unvalidated-PC references), 11 VizieR catalogs (GALAH DR3, Ziegler 2021 SOAR null companion entry, and Kervella 2022 non-Hipparcos N=0 CPM entry only), all 4 RAVEN tables, seven 2026 compendia, arXiv, Crossref, Zenodo, Skydex (0 finding pages or open PRs; only an unrelated Sector 96 known-TOI recovery CSV row), and GitHub (44 benign substring or known-TOI table matches). OpenAlex full-text search and live auto-fpp.com confirm both signals remained unvalidated without contrast curves (Tschudi 2026 FPP = 0.0714 / 0.1733; auto-fpp.com FPP = 0.0664 / 0.0773). Zero public precision-RV spectra across all five coordinate-queried RV archives and the OHP SOPHIE index (ExoFOP archives 2 SMARTS 1.5 m CHIRON reconnaissance spectra only).
reported_to: 'Archival Technical Preprint & reproducibility bundle published live on Zenodo (DOI: https://doi.org/10.5281/zenodo.25489286; Concept DOI: https://doi.org/10.5281/zenodo.25489285)'
---
## Summary

I present the pure single-planet-prior ($M = 1.0$) statistical validation and multi-archive characterization of the compact two-planet super-Earth system **TOI-714 b** (`TOI-714.01`, $P = 4.3239285^{+0.0000020}_{-0.0000024}\,\mathrm{d}$, $R_p = 1.520 \pm 0.085\,R_\oplus$, $T_{\mathrm{eq}}(A_B=0) = 607.3^{+23.4}_{-22.8}\,\mathrm{K}$) and **TOI-714 c** (`TOI-714.02`, $P = 10.1775683^{+0.0000111}_{-0.0000119}\,\mathrm{d}$, $R_p = 1.575^{+0.092}_{-0.089}\,R_\oplus$, $T_{\mathrm{eq}}(A_B=0) = 456.8^{+17.4}_{-17.3}\,\mathrm{K}$) orbiting the nearby, high-velocity thick-disk **M1V dwarf TOI-714** (`TIC 219195044`, `2MASS J06093401-5349245`, `GALAH 171206005101305`, `UCAC4 181-007319`, `Gaia DR4 5500474185452572032`; $d = 53.976 \pm 0.015\,\mathrm{pc}$, $T = 11.5436$, $V = 13.344$, $G = 12.5819$, $J = 10.241$, $K_s = 9.468$, in Pictor). Combining `26` TESS SPOC `120 s` sectors (`6.9 yr`, Sectors `4–96`), ephemeris-verified uncontaminated `4.7"`–`6.2"` LCO `1.0 m` SG1 ground-based transit detections and NEB checks corroborated by `26`-sector TESS Target Pixel File Host-vs-Rival PRF tests, archival SOAR `4.1 m` HRCam $I$-band speckle imaging, and live ESA Gaia DR4 astrometry and RVS spectroscopy, both super-Earths validate decisively across `120` `TRICERATOPS v1.1.0` realizations at unboosted $M = 1.0$ (`FPP_b = 4.31 × 10⁻⁴`, `FPP_c = 1.71 × 10⁻³`, exact `NFPP = 0.0` under both Stock and per-star Jacobian verification).

The full archival technical preprint and self-contained cryptographic reproducibility archive are published live on Zenodo at [doi:10.5281/zenodo.25489286](https://doi.org/10.5281/zenodo.25489286) (Concept DOI: [10.5281/zenodo.25489285](https://doi.org/10.5281/zenodo.25489285)).

## Prior-art & Novelty Check

On **2026-12-20–21 UTC**, I audited all verified stellar and candidate designations (`TOI-714`, `TOI-714.01`, `TOI-714.02`, `TIC 219195044`, `2MASS J06093401-5349245`, `GALAH 171206005101305`, `UCAC4 181-007319`, `WISE J060934.12-534923.4`, and `Gaia DR2/DR3/DR4 5500474185452572032`) together with sky-coordinate cone searches across every queried public archive:

- **Exoplanet, Stellar, Multiplicity, & Astrometric Archives:** NASA Exoplanet Archive (`ps`, `pscomppars`, `toi`: `0` confirmed/validated planets and strictly the two unvalidated `PC` rows `TOI-714.01` and `TOI-714.02` in `toi`), live ExoFOP-TESS (both `TOI-714.01` and `TOI-714.02` listed as `PC` as of `2024-09-19`, `0` CTOIs, `1` SOAR `4.1 m` HRCam $I$-band speckle record on `2019-11-09`, `2` moderate-resolution SMARTS `1.5 m` CHIRON reconnaissance spectra on `2023-03-29` and `2023-04-19`, and `15` TFOP SG1 ground-based time-series datasets comprising `14` LCO `1.0 m` and `1` ExTrA `0.6 m` series), Harvard CfA SIMBAD Sesame resolver and live SIMBAD TAP (`oid = 17843084`, `8` aliases, `13` bibliographic references — all individually triaged as non-blocking host-characterization, demographic, or unvalidated-PC vetting papers), live VizieR CfA queries across `11` catalogs (`HARPS RVBank` Trifonov et al. 2020, `TKS XX` Polanski et al. 2024, Brandt 2021 HGCA, Kervella et al. 2022 PMa [non-Hipparcos entry with `N = 0` common-proper-motion companions], `ELODIE III/251`, `GALAH DR3` [host spectrum `171206005101305`], Ziegler et al. 2021 SOAR [null companion detection], `WDS`, El-Badry et al. 2021 wide binaries, Tokovinin `MSC`, and `Gaia DR3 NSS`), and live ESA Gaia DR4 & DR3 (`0/4` non-single-star tables, `0` matches in `vari_rotation_modulation`, `vari_classifier_result`, and `vari_rad_vel_statistics`, primary `gaia_source` flag `NON_VARIABLE`, `150"` cone cataloging `54` neighbors; *external timeout disclosure:* the auxiliary `gaiadr4.vari_summary` TAP query timed out externally during collection and is not claimed as an independent null response).
- **2026 Validation Compendia, Preprints, OpenAlex Full-Text, & Community Repositories:** All four public RAVEN tables (Lafarga et al. 2026: `val`, `val_rp8`, `vet`, `nsfp09` — `0` hits) and seven 2026 exoplanet and companion compendia — Piccinini et al. (2026, `arXiv:2611.20785`), Escolà-Rodrigo et al. (2026, `arXiv:2611.25079`), Pagés Navarrete et al. (2026, `arXiv:2611.03019`), Sharma (2026, `zenodo.25241596`), Mathur et al. (2026, `zenodo.25344573`), Daniel (2026, `zenodo.25210788`), and Claybrook (2026, `zenodo.25143369`) — return `0` matches. Live arXiv (`0` hits), Crossref (`0` astronomy hits), Zenodo (`0` hits across quoted `TIC 219195044`, `TOI-714`, `TOI 714`, and `GALAH 171206005101305`), Skydex (`0` finding pages or open PRs; only an unrelated Sector 96 known-TOI recovery CSV row in `tic-201816114-transit-candidate/recovery_s96.csv`), and public GitHub code/repository searches (`44` raw matches, all verified as benign `TOI-7142`/`TOI-7149` substring collisions, known-TOI recovery/ML-training tables, or unvalidated-PC target lists) return zero blocking conflicts. Live OpenAlex full-text search (`13/13` HTTP 200 queries, `50` raw hits) and live `auto-fpp.com` confirm **zero prior statistical validations or dynamical confirmations** around `TIC 219195044`, while documenting prior unvalidated-PC or host-characterization mentions: Guerrero et al. (2021, TESS Prime Mission TOI alerts), Giacalone et al. (2021, 384-TOI vetting sample where TOI-714 remained unvalidated), Ziegler et al. (2021, SOAR speckle survey), Rains et al. (2021, southern host characterization), Buder et al. (2021, GALAH DR3), Gan et al. (2023, M-dwarf sample), Turtelboom et al. (2025, DYNAMITE unvalidated-PC list), Sagear et al. (2026, M-dwarf eccentricity–radius sample), Kopparapu et al. (2026, ML prioritization table), Tschudi (2026, `arXiv:2607.23781`, unvalidated `FPP = 0.0714 / 0.1733`), and `auto-fpp.com` (unvalidated without contrast curves, `FPP = 0.0664 / 0.0773`).
- **Precision Radial-Velocity Archives (`0` PRV Spectra):** Live coordinate-queried (`180"`) and alias sweeps across five public precision-RV archives — ESO Science Archive (`180"` raw + IVOA ObsCore + alias sweep covering HARPS, ESPRESSO, NIRPS, CORALIE, FEROS, and UVES: `0` spectra), TNG/IA2 (`180"` HARPS-N: `0`), Keck Observatory Archive (`180"` HIRES and KPF: `0`), WIYN/NEID (`180"` L0 and L2: `0`), and spectrum-filtered CADC IVOA ObsCore (`0` spectra) — together with the `lfinnerty/RVfitting` OHP SOPHIE RV-systems index (`0` hits) and ExoFOP-TESS (`2` SMARTS `1.5 m` CHIRON reconnaissance spectra only) confirm **zero archival precision radial-velocity spectra**.

## Evidence

| Parameter | TOI-714 b (`TOI-714.01`, Validated) | TOI-714 c (`TOI-714.02`, Validated) |
| --- | --- | --- |
| Orbital Period $P$ (d) | $4.3239285^{+0.0000020}_{-0.0000024}$ | $10.1775683^{+0.0000111}_{-0.0000119}$ |
| Mid-Transit Epoch $T_0$ ($\mathrm{BJD}_{\mathrm{TDB}}$) | $2459260.317973^{+0.000466}_{-0.000406}$ | $2459274.021303^{+0.001157}_{-0.000937}$ |
| Radius Ratio $R_p/R_\star$ & $(R_p/R_\star)^2$ | $0.02936^{+0.00062}_{-0.00061}$ ($862.1^{+36.8}_{-35.7}$ ppm) | $0.03045^{+0.00084}_{-0.00081}$ ($927.1^{+51.8}_{-48.7}$ ppm) |
| Planetary Radius $R_p$ ($R_\oplus$) | **$1.520 \pm 0.085$** (super-Earth) | **$1.575^{+0.092}_{-0.089}$** (super-Earth) |
| Impact Parameter $b$; Duration $T_{14}$ (hr) | $0.421^{+0.101}_{-0.138}$; $1.671 \pm 0.022$ | $0.555^{+0.068}_{-0.085}$; $2.075 \pm 0.051$ |
| Inclination $i$ (deg); Scaled $a/R_\star$ | $88.70^{+0.47}_{-0.41}$; $18.59^{+1.00}_{-1.07}$ | $89.03^{+0.19}_{-0.18}$; $32.65^{+1.67}_{-1.86}$ |
| Semi-major Axis $a$ (AU); Insolation $S_{\mathrm{inc}}$ ($S_\oplus$) | $0.04045^{+0.00073}_{-0.00078}$; $22.66^{+3.70}_{-3.22}$ | $0.07155^{+0.00132}_{-0.00137}$; $7.26^{+1.17}_{-1.04}$ |
| Equilibrium Temp. $T_{\mathrm{eq}}$ ($A_B = 0$, K) | $607.3^{+23.4}_{-22.8}$ | $456.8^{+17.4}_{-17.3}$ |
| Empirical Rocky Mass (Parc+24 / Müller+24) & $K_{\mathrm{RV}}$ | $4.37 / 4.38\,M_\oplus$ ($2.83\,\mathrm{m\,s^{-1}}$) | $4.96 / 4.99\,M_\oplus$ ($2.41\,\mathrm{m\,s^{-1}}$) |
| Coupled JWST TSM ($16$–$84$th pct.; point) & $7.5\,\mu\mathrm{m}$ ESM | $21.2^{+2.9}_{-17.2}$ ($24.5$); $\mathrm{ESM} = 1.94$ | $17.0^{+1.8}_{-13.7}$ ($18.1$); $\mathrm{ESM} = 0.78$ |
| Primary `TRICERATOPS` FPP ($M = 1.0$, 20 trials) | **$4.31 \times 10^{-4}$** (max $1.17 \times 10^{-3}$, $0/20 > 0.015$) | **$1.71 \times 10^{-3}$** (max $2.81 \times 10^{-3}$, $0/20 > 0.015$) |
| Primary Stock & Exact Jacobian NFPP | **$0.0$** / **$0.0$** | **$0.0$** / **$0.0$** |

- **Adopted Thick-Disk M1V Host Star, Gaia DR4 Single-Star Forensics, & SOAR HRCam Speckle:** Anchoring 2MASS $K_s = 9.468 \pm 0.023\,\mathrm{mag}$ ($A_{K_s} = 0.001\,\mathrm{mag}$, $M_{K_s} = 5.806 \pm 0.023\,\mathrm{mag}$) to the `3,659σ` live ESA Gaia DR4 parallax ($\varpi = 18.5267 \pm 0.0051\,\mathrm{mas}$, $d = 53.9762 \pm 0.0148\,\mathrm{pc}$) via empirical Mann et al. (2015, 2019) M-dwarf relations inflated in quadrature with Tayar et al. (2022) systematic floors yields $M_\star = 0.4719 \pm 0.0266\,M_\odot$, $R_\star = 0.4741 \pm 0.0244\,R_\odot$, $\rho_\star = 6.234 \pm 1.026\,\mathrm{g\,cm^{-3}}$, $\log g = 4.760$, $T_{\mathrm{eff}} = 3680 \pm 95\,\mathrm{K}$, and $L_\star = 0.0371 \pm 0.0054\,L_\odot$ (transparently disclosing the `0.036 mag` scatter of the $(V-J)$-only $BC_{K_s}$ check giving $L_{\mathrm{bol}} = 0.0352\,L_\odot$, and confirming that metallicity-inclusive relations at GALAH DR3 $[\mathrm{Fe}/\mathrm{H}] = -0.22\,\mathrm{dex}$ or Gaia DR4 GSP-Spec calibrated $[\mathrm{M}/\mathrm{H}] = -0.63\,\mathrm{dex}$, $[\alpha/\mathrm{Fe}] = +0.16\,\mathrm{dex}$ shift $M_\star$ by $\le 0.11\sigma$ and $R_\star$ by $\le 0.58\sigma$). Live Gaia DR4 confirms a clean single star ($\mathrm{RUWE} = 1.0656$, `ipd_frac_multi_peak = 0`, `0/4` non-single-star tables, `NON_VARIABLE`, `29`-epoch RVS $\mathrm{RV} = 116.77 \pm 0.40\,\mathrm{km\,s^{-1}}$ with $p_{\chi^2} = 0.216$, $\mathrm{rv\_uwe} = 1.15$, conservatively bounded at `2.5 km/s` given the faint M-dwarf RVS template boundary, and a mild non-significant `2.09σ` field-calibrated DR4–DR3 proper-motion anomaly across `600` controls in $11.20 \le G \le 12.95$ at `0.0460 mas/yr`, $p = 0.113$, conservatively inflated to an honest exclusion threshold of `0.1099 mas/yr = 28.1 m/s`). Archival SOAR `4.1 m` HRCam $I$-band (`879 nm`) speckle imaging (`2019-11-09`, Ziegler & Tokovinin, `IWA = 0.064"`, `OWA = 3.15"`, zero companions) — strictly adopting the vector-extracted `5σ` curve (`ΔI = 1.00, 2.08, 2.37, 4.06, 4.90, 6.56 mag` at `0.064", 0.10", 0.15", 0.20", 1.00", 3.15"` rather than ExoFOP's overstated `6.6 mag @ 1"` text string) — combines with Gaia astrometry and RVS across `40,000` synthetic Keplerian stellar binaries ($M_{\mathrm{comp}} \ge 0.075\,M_\odot$) to exclude **`98.06%`** of simulated bound stellar companions in `0.05–500 AU` (`98.14%` overall; `95.4%` conditional non-imaging exclusion inside `2"`).
- **26-Sector TESS Photometry, Spatial Vetting, & Triple-Arm MCMC:** Across `26` TESS SPOC `120 s` sectors (`2018–2025`, `2,522.2 d`; `115` clean transits of b at `SNR = 27.7` and `49` of c at `SNR = 21.0`; $\beta_{\mathrm{eff}} = 1.000$), both planets pass PDCSAP vs. raw SAP (`1.49 / 1.09σ`), odd–even (`1.36 / 0.90σ`), modulo-4 (`p = 0.568 / 0.471`), four-cycle depth coherence (`p = 0.650 / 0.942`), and full-phase `[0.05, 0.95]` eccentric secondary-eclipse empirical nulls (`p = 0.022 / 0.110`, $N = 1{,}000$; circular $\phi = 0.50$ $3\sigma$ upper limits `< 91.9 / < 161.3 ppm`). Although naive sector timing likelihood-ratio tests show broad low-SNR single-sector profile-likelihood scatter with isolated few-transit outliers (e.g., TOI-714 c Sector 4 $n = 1$ at `+45.7 min` and TOI-714 b Sector 88 at `-14.0 min`), the nearest `7:3` super-period (`166.0 d`) is completely null (`p = 0.136 / 0.385`), ruling out a coherent planetary TTV claim. All three aperture-capable distant neighbors within `150"` — `TIC 219195046` (`14.6"`, $\Delta G = +5.41\,\mathrm{mag}$), `TIC 219195041` (`41.7"`, $\Delta G = +4.07\,\mathrm{mag}$) plus its newly resolved `0.21"` Gaia DR4 faint blend `5500471264876433027` ($\Delta G = +5.32\,\mathrm{mag}$), and `TIC 219195040` (`54.5"`, $\Delta G = +3.97\,\mathrm{mag}$) — are formally excluded by ephemeris-verified uncontaminated `4.68"`–`6.2"` LCO `1.0 m` SG1 on-target transit detections and NEB checks (explicitly rejecting an early, out-of-transit `2020-03-18` SAAO window on b) corroborated by `26`-sector TPF pixel-level Host-vs-Rival PRF tests ($\Delta\chi^2 = +34.8$ to $+43.6$, empirical bootstrap/Wilcoxon `p = 0.003–0.034`, synthetic rival injection–recovery $\Delta\chi^2 = +1{,}063$ to $+1{,}961$). Six independent `emcee` Mandel–Agol transit MCMC arms (Run A adopted, Run A-FreeLD, and prior-free Run B) converge cleanly ($\hat{R} \le 1.0099$, $\mathrm{ESS} \ge 4{,}801$), yielding low-eccentricity photo-eccentric ratios ($g = 1.016 / 1.027$) and a flat coplanar duration ratio ($\xi_{\mathrm{dur}} = 1.072 \pm 0.030$).
- **Dynamics, Interior Context, & Future 2027–2028 Ephemeris:** Well separated at $\Delta_H = 20.55$ mutual Hill radii and $\alpha = 0.5651 \ll \alpha_{\mathrm{ov}} = 0.9095$, the pair satisfies exact Laskar & Petit (2017) AMD stability ($\beta_{\mathrm{AMD}} = 0.0014$–$0.2891 < 1$ up to $e = 0.15$) and fluid Roche stability ($a/a_{\mathrm{Roche}} = 7.75 / 13.80$). Decoupled `50,000`-orbit (`591.9 yr`) N-body integrations confirm regular quasi-periodic motion (pure-Newtonian variational `WHFast` $\mathrm{MEGNO} = 1.9999$–$2.0005$; separate non-variational `WHFast`+`REBOUNDx` 1PN GR integration confirming bounded eccentricities $e_{\max} = 0.0445 / 0.0300$ and 1PN precession periods `34.2 / 142.6 kyr`). Exact iterative geocentric Roemer light-travel-time ephemerides for `2027–2028` (`169` transits of b with `105` [`62.1%`] JWST-visible, $1\sigma_{T_c} = 1.59$–$2.10\,\mathrm{min}$; `72` transits of c with `46` [`63.9%`] JWST-visible, $1\sigma_{T_c} = 3.45$–$4.54\,\mathrm{min}$) are archived in the Zenodo bundle.

## Confidence

**Formal planetary confirmation and official IAU nomenclature for TOI-714 b and c (`TIC 219195044 b & c`) are deferred to community peer review. Statistical validation does not constitute dynamical mass confirmation.**

- **Dual Stock/Jacobian Validation Robustness & Imaging Dependence:** Across `120` independent `TRICERATOPS v1.1.0` realizations spanning `12` configurations evaluated strictly at unboosted single-planet priors ($M = 1.0$; no multiplicity boost invoked), both planets validate decisively: **TOI-714 b** reaches `FPP = 4.31 × 10⁻⁴` (median `4.42 × 10⁻⁴`, max `1.17 × 10⁻³`, `20/20 < 0.015`, exact `NFPP = 0.0`) and **TOI-714 c** reaches `FPP = 1.71 × 10⁻³` (median `1.79 × 10⁻³`, max `2.81 × 10⁻³`, `20/20 < 0.015`, exact `NFPP = 0.0`). Both pass red-noise stress (`6.02 × 10⁻⁴` / `1.34 × 10⁻³`), exact Gaia-$1\times$ TRILEGAL density scaling (`3.75 × 10⁻⁴` / `1.57 × 10⁻³`), and a conservative `2×` eccentric-STP stress test (`8.62 × 10⁻⁴` / `3.42 × 10⁻³`; secondary informational $M = 20$ joint FPP $= 2.2 \times 10^{-5} / 8.6 \times 10^{-5}$). Two dependencies are transparently disclosed: (1) formal LCO `1.0 m` SG1 + `26`-sector TPF PRF clearance of `TIC 219195041` (`41.7"`) is essential because retaining it raises exact per-star Jacobian $\mathrm{NFPP}_c$ by `181×` from stock `3.53 × 10⁻⁵` to `6.40 × 10⁻³ > 10⁻³` (resolved cleanly to `0.0` upon clearance), and (2) archival SOAR `4.1 m` HRCam speckle imaging is strictly indispensable (imaging-blind ablations fail at `FPP = 0.0563` and `0.0888`, `5/5 > 0.015` each).
- **Atmospheric Metric Discontinuity & Precision-RV Priority:** Both planets' `1σ` radii straddle the Kempton et al. (2018) `1.50 R⊕` TSM scale-factor discontinuity (`6.63×` jump from `0.190` to `1.26`), producing strongly asymmetric coupled TSM distributions (`21.2 +2.9/-17.2` for b with `41.2%` of draws `< 1.50 R⊕`, collapsing to median `4.5` under the metal-poor Gaia DR4 GSP-Spec host radius `0.460 R☉`; `17.0 +1.8/-13.7` for c with `20.4% < 1.50 R⊕`). Southern precision-RV follow-up with VLT/ESPRESSO or ESO `3.6 m`/NIRPS (`V = 13.34`, `J = 10.24`, `K_s = 9.47`; forecast rocky $K_{\mathrm{RV}} \approx 2.83$ and $2.41\,\mathrm{m\,s^{-1}}$, or `~1.6–2.0 m/s` if water-rich) is the critical next step to measure dynamical masses and distinguish rocky versus volatile-rich interiors across the M-dwarf radius transition.

## Corrections


- 2026-12-30: **TOI-714.01** measured again with one program, batch 8 of the catalogue, https://doi.org/10.5281/zenodo.25786379 (first published 2026-12-21, 10.5281/zenodo.25489286). Period 4.32393 d then, 4.32393 d now; radius 1.52 Earth radii then, 1.46 Earth radii now; FPP 0.51 %, NFPP below 0.0001 %. Record: https://github.com/dlab-anton/validated-exoplanets/tree/5b4c7600e0f1d062e127dd79556ffa7068f363d9/stars/TOI-714_TIC-219195044
- 2026-12-30: **TOI-714.02** measured again with one program, batch 8 of the catalogue, https://doi.org/10.5281/zenodo.25786379 (first published 2026-12-21, 10.5281/zenodo.25489286). Period 10.17757 d then, 10.17757 d now; radius 1.57 Earth radii then, 1.54 Earth radii now; FPP 0.72 %, NFPP below 0.0001 %. Record: https://github.com/dlab-anton/validated-exoplanets/tree/5b4c7600e0f1d062e127dd79556ffa7068f363d9/stars/TOI-714_TIC-219195044
