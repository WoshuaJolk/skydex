---
id: toi-797-c-d
name: TOI-797 c & d (TIC 271596225 c & d)
short_description: 'Statistically validated Earth-sized pair completing a 3:2 chain around 56.2 pc M1V dwarf TOI-797: 1.35 and 1.06 R⊕'
subtitle: 56.23 pc M1V dwarf (T = 11.71, G = 12.81, K_s = 9.56, Volans) · 43-sector TESS SPOC + Gemini-S Zorro & SOAR HRCam · P = 4.14 & 2.73 d · 1.35 & 1.06 R⊕ · FPP = 0.0065 & 0.00062 (M=1)
claim: 'Forty-three sectors of 120-s TESS SPOC photometry spanning 7.45 yr (692,270 cadences; 215 clean transits of TOI-797.02 and 333 of TOI-797.03 with mutual transits masked; core odd-even 1.06 / 2.17 sigma in PDCSAP and 1.26 sigma in raw SAP, modulo-4 p = 0.568 / 0.147, out-of-transit harmonics <= 0.97 / <= 2.08 sigma, full-phase [0.05, 0.95] eccentric secondary-eclipse empirical nulls p = 0.842 / 0.484 over 1,000 draws, and 4-cycle TTV likelihood-ratio nulls p = 0.557 / 0.470), 12-sector non-truncated TESS Target Pixel File pixel-PRF (7.10-10.45 sigma), physical rival injection (5.91-2,524 sigma), and direct outside-aperture rival photometry (3.6-2,208 sigma, remaining >= 5.97 sigma PRF and >= 3.0 sigma direct after a 1.19x baseline variance deflation) ruling out all 7 aperture-eligible background stars (>= 14.22 arcsec), archival Gemini-South 8 m Zorro (832 nm Delta m = 6.41/7.21 mag and 562 nm 4.68/4.93 mag at 0.5/1.0 arcsec) and SOAR 4.1 m HRCam I-band (6.5 mag at 1.0 arcsec) speckle
  imaging (zero companions), and live ESA Gaia DR4 astrometry (d = 56.229 +/- 0.016 pc, RUWE = 1.0342, 0/4 non-single-star entries, 600-star G < 13.0 DR4-DR3 PMa SNR = 0.654 / p = 0.807 / 3 sigma < 0.0840 mas/yr, and 39-transit RVS RV = +1.878 +/- 0.400 km/s matching APOGEE DR17 HRV = +2.577 +/- 0.047 km/s at 1.7 sigma; 95.11% mean 2D completeness for companions >= 0.10 M_Sun) statistically validate both unvalidated TESS planet candidates around the nearby M1V dwarf TOI-797 (TIC 271596225, 2MASS J07141480-7436089, UCAC4 077-007262, Gaia DR4 5262540590756812032) alongside previously validated inner planet TOI-797 b (TOI-797.01, P = 1.8008 d, 1.21 R_Earth; Collier et al. 2026): outer Earth-sized planet TOI-797 c (TOI-797.02, P = 4.1400067 +0.0000033/-0.0000036 d, R_p = 1.3514 +0.0865/-0.0822 Earth radii, T_eq(A_B=0) = 610 K) and middle Earth-sized planet TOI-797 d (TOI-797.03, P = 2.7309701 +0.0000043/-0.0000033 d, R_p = 1.0566 +0.0704/-0.0683 Earth radii, T_eq(A_B=0) = 701 K), completing
  a symmetric compact near-resonant 3:2 chain (P_d/P_b = 1.51654, P_c/P_d = 1.51595). Across 68 independent TRICERATOPS v1.1.0 trials (12 configurations), both planets clear Stock and exact Jacobian cutoffs under pure single-planet (M = 1.0) priors without any multiplicity boost (TOI-797 c: FPP = 0.006541 +/- 0.001394, 10/10 < 0.015, NFPP = NFPP_jac = 0.0; TOI-797 d: FPP = 0.000619 +/- 0.000089, 10/10 < 0.015, NFPP = 6.10e-16, NFPP_jac <= 1.45e-12 retaining unresolved 6.63 arcsec TIC 764720413, remaining 0.00068-0.00512 even under Bayesian 2P odd-even conditioning), passing Zorro 562 nm, 1.25x red-noise stress, Gaia-1x TRILEGAL, and all 7/7 eccentric-STP priors (mean <= 0.0107 / <= 0.00070), while informational M = 3 multiplicity priors reach FPP = 1.32-2.63e-4 and 1.24-2.48e-5. Exact Laskar & Petit (2017) AMD (beta = 0.0710 at e = 0.02) and 50,000-orbit REBOUND WHFast + 1PN GR integration (MEGNO = 1.9998) confirm regular stability (Zenodo 10.5281/zenodo.25479244). Formal planetary confirmation
  and official IAU nomenclature are deferred to community peer review. Statistical validation does not constitute dynamical mass confirmation.'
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
  ra_deg: 108.5632604
  dec_deg: -74.603166
identifiers:
- TOI-797 c
- TOI-797 d
- TOI-797.02
- TOI-797.03
- TOI-797
- TIC 271596225
- 2MASS J07141480-7436089
- UCAC4 077-007262
- APASS 33638726
- WISEA J071415.03-743610.4
- GALAH 170107004801054
- Gaia DR4 5262540590756812032
- Gaia DR3 5262540590756812032
summary_rows:
- label: TOI-797 c (.02)
  value: 4.1400 d · 1.35 R⊕
  dim: +0.09/−0.08 R⊕ · T_eq = 610 K · FPP = 0.00654 (M=1) · NFPP = 0
- label: TOI-797 d (.03)
  value: 2.7310 d · 1.06 R⊕
  dim: +0.07/−0.07 R⊕ · T_eq = 701 K · FPP = 0.000619 (M=1) · NFPP = 6.1e−16
- label: architecture
  value: 3:2 chain (b–d–c)
  dim: P_d/P_b = 1.5165, P_c/P_d = 1.5160 with TOI-797 b (1.801 d) · β_AMD = 0.071 · MEGNO = 1.9998
- label: host star
  value: TOI-797 (TIC 271596225)
  dim: M1V dwarf (0.474 R☉, 0.472 M☉, 3646 K, log g = 4.76) · T = 11.71 · K_s = 9.56 · 56.23 pc
- label: imaging & Gaia DR4
  value: Zorro + HRCam + DR4
  dim: Zorro 832 nm (Δm = 6.41/7.21 @ 0.5/1.0") · RUWE = 1.034 · 600-star PMa p = 0.807 · 95.1% 2D excl.
- label: archival preprint
  value: Zenodo 25479244
  dim: doi:10.5281/zenodo.25479244 (Concept DOI 10.5281/zenodo.25479243)
viewer_data:
  plot:
    mode: phase
    title: TOI-797 c (4.14 d) & d (2.73 d) — 43-sector TESS SPOC 5-min phase-folded transits
    x_label: Time from mid-transit (hours)
    y_label: Relative flux (ppm)
    y_ref: 0
    series:
    - label: TOI-797 c (P = 4.14 d, 215 transits, 5-min binned)
      points:
      - - -2.838
        - -221.4
        - 113.4
      - - -2.755
        - -119.3
        - 113.4
      - - -2.671
        - 32.1
        - 113.4
      - - -2.588
        - -4.1
        - 113.4
      - - -2.504
        - -72.1
        - 113.4
      - - -2.421
        - 56.9
        - 113.4
      - - -2.338
        - 84.5
        - 113.4
      - - -2.255
        - 89.5
        - 113.4
      - - -2.171
        - -130.8
        - 113.4
      - - -2.088
        - 31.3
        - 113.4
      - - -2.004
        - -21.0
        - 113.4
      - - -1.921
        - 170.2
        - 113.4
      - - -1.838
        - 99.3
        - 113.4
      - - -1.755
        - 147.0
        - 113.4
      - - -1.671
        - -65.0
        - 113.4
      - - -1.588
        - -44.1
        - 113.4
      - - -1.505
        - -91.4
        - 113.4
      - - -1.421
        - -145.4
        - 113.4
      - - -1.338
        - 19.9
        - 113.4
      - - -1.255
        - -106.8
        - 113.4
      - - -1.171
        - -20.0
        - 113.4
      - - -1.088
        - -49.7
        - 113.4
      - - -1.005
        - -103.2
        - 113.4
      - - -0.921
        - 91.5
        - 113.4
      - - -0.838
        - 90.1
        - 113.4
      - - -0.755
        - 42.3
        - 113.4
      - - -0.671
        - 126.4
        - 113.4
      - - -0.588
        - 121.5
        - 113.4
      - - -0.504
        - -302.0
        - 113.4
      - - -0.421
        - -507.1
        - 113.4
      - - -0.338
        - -668.4
        - 113.4
      - - -0.255
        - -583.7
        - 113.4
      - - -0.171
        - -630.3
        - 113.4
      - - -0.088
        - -574.0
        - 113.4
      - - -0.005
        - -640.4
        - 113.4
      - - 0.079
        - -684.7
        - 113.4
      - - 0.162
        - -747.2
        - 113.4
      - - 0.245
        - -641.5
        - 113.4
      - - 0.329
        - -595.7
        - 113.4
      - - 0.412
        - -664.7
        - 113.4
      - - 0.495
        - -306.7
        - 113.4
      - - 0.579
        - 42.0
        - 113.4
      - - 0.662
        - 155.2
        - 113.4
      - - 0.745
        - -56.5
        - 113.4
      - - 0.829
        - -77.5
        - 113.4
      - - 0.912
        - 65.7
        - 113.4
      - - 0.995
        - 159.5
        - 113.4
      - - 1.079
        - -67.5
        - 113.4
      - - 1.162
        - -55.5
        - 113.4
      - - 1.245
        - -34.6
        - 113.4
      - - 1.329
        - 222.0
        - 113.4
      - - 1.412
        - 367.3
        - 113.4
      - - 1.495
        - 22.7
        - 113.4
      - - 1.579
        - -110.9
        - 113.4
      - - 1.662
        - -15.7
        - 113.4
      - - 1.745
        - -6.5
        - 113.4
      - - 1.829
        - 32.9
        - 113.4
      - - 1.912
        - 108.9
        - 113.4
      - - 1.995
        - -23.2
        - 113.4
      - - 2.079
        - 66.0
        - 113.4
      - - 2.162
        - 6.9
        - 113.4
      - - 2.245
        - -45.5
        - 113.4
      - - 2.329
        - -0.4
        - 113.4
      - - 2.412
        - -49.6
        - 113.4
      - - 2.495
        - 7.8
        - 113.4
      - - 2.579
        - -147.8
        - 113.4
      - - 2.662
        - -235.7
        - 113.4
      - - 2.745
        - -222.7
        - 113.4
      - - 2.829
        - 54.9
        - 113.4
    - label: TOI-797 d (P = 2.73 d, 333 transits, 5-min binned)
      points:
      - - -2.839
        - -110.1
        - 114.1
      - - -2.755
        - 80.7
        - 114.1
      - - -2.672
        - -18.2
        - 114.1
      - - -2.589
        - 94.2
        - 114.1
      - - -2.505
        - 103.5
        - 114.1
      - - -2.422
        - -95.3
        - 114.1
      - - -2.339
        - -11.9
        - 114.1
      - - -2.255
        - -232.1
        - 114.1
      - - -2.172
        - 51.9
        - 114.1
      - - -2.089
        - -216.1
        - 114.1
      - - -2.005
        - 58.6
        - 114.1
      - - -1.922
        - -23.8
        - 114.1
      - - -1.838
        - -169.2
        - 114.1
      - - -1.755
        - -199.4
        - 114.1
      - - -1.672
        - 17.2
        - 114.1
      - - -1.589
        - 25.7
        - 114.1
      - - -1.505
        - -126.5
        - 114.1
      - - -1.422
        - 134.3
        - 114.1
      - - -1.338
        - 113.4
        - 114.1
      - - -1.255
        - -32.7
        - 114.1
      - - -1.172
        - 37.6
        - 114.1
      - - -1.088
        - -22.0
        - 114.1
      - - -1.005
        - -140.0
        - 114.1
      - - -0.922
        - 99.1
        - 114.1
      - - -0.838
        - 82.5
        - 114.1
      - - -0.755
        - 171.2
        - 114.1
      - - -0.672
        - -44.8
        - 114.1
      - - -0.588
        - -262.3
        - 114.1
      - - -0.505
        - -263.8
        - 114.1
      - - -0.422
        - -485.5
        - 114.1
      - - -0.338
        - -387.8
        - 114.1
      - - -0.255
        - -460.4
        - 114.1
      - - -0.172
        - -532.8
        - 114.1
      - - -0.088
        - -802.5
        - 114.1
      - - -0.005
        - -332.6
        - 114.1
      - - 0.078
        - -521.7
        - 114.1
      - - 0.162
        - -514.9
        - 114.1
      - - 0.245
        - -307.0
        - 114.1
      - - 0.328
        - -406.2
        - 114.1
      - - 0.412
        - -510.5
        - 114.1
      - - 0.495
        - -299.0
        - 114.1
      - - 0.578
        - -206.3
        - 114.1
      - - 0.662
        - -236.9
        - 114.1
      - - 0.745
        - 13.0
        - 114.1
      - - 0.828
        - -33.5
        - 114.1
      - - 0.912
        - -78.5
        - 114.1
      - - 0.995
        - -24.3
        - 114.1
      - - 1.078
        - 16.8
        - 114.1
      - - 1.162
        - 177.8
        - 114.1
      - - 1.245
        - -110.4
        - 114.1
      - - 1.328
        - -107.7
        - 114.1
      - - 1.412
        - 216.0
        - 114.1
      - - 1.495
        - 111.3
        - 114.1
      - - 1.578
        - 27.4
        - 114.1
      - - 1.662
        - -8.9
        - 114.1
      - - 1.745
        - -76.7
        - 114.1
      - - 1.828
        - -5.2
        - 114.1
      - - 1.912
        - -125.7
        - 114.1
      - - 1.995
        - 105.9
        - 114.1
      - - 2.078
        - -14.8
        - 114.1
      - - 2.162
        - -153.5
        - 114.1
      - - 2.245
        - 68.1
        - 114.1
      - - 2.328
        - -51.1
        - 114.1
      - - 2.412
        - 29.2
        - 114.1
      - - 2.495
        - -7.5
        - 114.1
      - - 2.578
        - 60.5
        - 114.1
      - - 2.662
        - 158.4
        - 114.1
      - - 2.745
        - -24.6
        - 114.1
      - - 2.828
        - -39.2
        - 114.1
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: Public NASA MAST TESS 120-s SPOC light curves (43 sectors, Sectors 1-98; DOI 10.17909/t9-nmc8-f686) and 12 multi-cycle SPOC Target Pixel Files (DOI 10.17909/t9-yk4w-zc73), archival ExoFOP-TESS Gemini-South 8 m Zorro 832/562 nm (2020-03-12) and SOAR 4.1 m HRCam I-band (2020-02-10) speckle products (DOI 10.26134/ExoFOP5), ESA Gaia DR4/DR3 astrometry, RVS, and 600-star field control catalog, APOGEE DR17 spectrum (2M07141480-7436089), and the archival Zenodo reproducibility bundle (doi:10.5281/zenodo.25479244).
credit:
  observed_by: NASA TESS Mission (43 SPOC sectors), Gemini-South 8 m Zorro (PI S. Howell), SOAR 4.1 m HRCam (A. Tokovinin), SDSS/APOGEE DR17, ESA Gaia
  measured_by: Anton Wilhelm Doos (@dlab-anton)
  found_by: TESS Science Office / SPOC TOI alerts (TOI-797.02 on 2019-06-14 & TOI-797.03 on 2021-07-08; inner planet TOI-797 b previously validated by Collier et al. 2026); statistically validated and dynamically characterized by Anton Wilhelm Doos (@dlab-anton)
data:
  survey: NASA TESS SPOC (43 sectors, Cycles 1-7), Gemini-South 8 m Zorro, SOAR 4.1 m HRCam, APOGEE DR17, ESA Gaia DR4/DR3
  release: TESS Sectors 1-98 (2018-2025), ExoFOP Speckle (2020), APOGEE DR17, Gaia DR4/DR3
  usage_rules: Public NASA MAST, ExoFOP-TESS, ESA Gaia, SDSS/APOGEE, IRSA, and VizieR archive data
known_check:
  date: '2026-12-21'
  sources:
  - NASA Exoplanet Archive (ps, pscomppars, toi)
  - ExoFOP-TESS (TOIs, CTOIs, planet_parameters, high-resolution imaging, spectroscopy, SG1 time-series inventory)
  - Harvard SIMBAD (sim-id, oid 16601297; note CDS/CfA Sesame and SIMBAD TAP timed out/404 and are not claimed as independent null queries)
  - VizieR CfA 30 arcsec queries across 16 RV, multiplicity, and cross-ID catalogs (HIP, Tycho-2, CD, CPD, HD, ELODIE, WDS, El-Badry 2021, APOGEE DR17, SB9, Kervella 2022, Ziegler 2021 Table 2, RAVE DR6, GALAH DR3/DR4, Prsa 2022 TESS EB)
  - ESA Gaia DR4 & DR3 (astrometry, 4/4 non-single-star tables, ap_rvs, vari_rad_vel_statistics, vari_classifier_result, 120 arcsec sky cone, 600-star G < 13.0 DR4-DR3 PMa calibration; note gaiadr4.vari_summary experienced an upstream outage and is not claimed as null)
  - 'RAVEN validation catalog (Lafarga et al. 2026 all 4 tables: val, val_rp8, vet, nsfp09)'
  - Live auto-fpp.com catalog & validated target map
  - Seven 2026 exoplanet and companion compendia (Collier et al. 2026 arXiv:2608.21560v3, Piccinini et al. 2026, Escolà-Rodrigo et al. 2026, Pagés Navarrete et al. 2026 + ancillary Table 2, Sharma 2026, Mathur et al. 2026, Zenodo 25210788)
  - Bibliographic & preprint indices (arXiv, Crossref, key-backed OpenAlex 9/9 HTTP 200 queries, Zenodo)
  - Skydex published findings & open GitHub PRs, and public GitHub code/repository searches
  - Five live coordinate-queried precision-RV archives (ESO Science Archive 180 arcsec ObsCore + raw HARPS/ESPRESSO/NIRPS/FEROS/UVES/XSHOOTER/CRIRES/CORALIE + alias sweeps, TNG/IA2 180 arcsec HARPS-N, Keck Observatory Archive 180 arcsec HIRES/KPF, WIYN/NEID 180 arcsec L0/L2, spectrum-filtered CADC IVOA ObsCore 120 arcsec) plus static target-alias lookup in the lfinnerty/RVfitting OHP SOPHIE RV-systems index
  result: Inner planet TOI-797 b (TOI-797.01, P = 1.8008 d) is a confirmed planet (Collier et al. 2026, arXiv:2608.21560v3), whereas TOI-797.02 and TOI-797.03 remain unvalidated TFOPWG Planet Candidates (PC) on NEA and ExoFOP-TESS (0 CTOIs). Collier et al. (2026, Sec. 5, p. 13) explicitly withheld TOI-797.02 from validation due to ephemeris inconsistency (leaving a pre-withholding automated map entry on auto-fpp.com) and omitted TOI-797.03; Tschudi (2026, arXiv:2607.23781 anc/tabB1.txt) left both unvalidated as 'likely planet with NFPP flag' (FPP = 0.2297/0.0917, NFPP = 0.0024/0.0199). Zero prior validations across all remaining catalogs, literature indices, Skydex, and GitHub, and 0 precision-RV spectra across all five live coordinate RV archives (CADC returns 2 Gemini-S GMOS-S optical spectra only; ExoFOP lists 1 Magellan MIKE recon spectrum; APOGEE DR17 provides 1 NIR visit).
reported_to: 'Archival Technical Preprint & reproducibility bundle published live on Zenodo (DOI: https://doi.org/10.5281/zenodo.25479244; Concept DOI: https://doi.org/10.5281/zenodo.25479243)'
---
## Summary

I present the statistical validation and multi-archive characterization of **TOI-797 c** (`TOI-797.02`, $P = 4.1400067^{+0.0000033}_{-0.0000036}\,\mathrm{d}$, $R_p = 1.3514^{+0.0865}_{-0.0822}\,R_\oplus$) and **TOI-797 d** (`TOI-797.03`, $P = 2.7309701^{+0.0000043}_{-0.0000033}\,\mathrm{d}$, $R_p = 1.0566^{+0.0704}_{-0.0683}\,R_\oplus$), two Earth-sized planets orbiting the nearby **M1V dwarf TOI-797** (`TIC 271596225`, `2MASS J07141480-7436089`, `UCAC4 077-007262`, `Gaia DR4 5262540590756812032`; $d = 56.229 \pm 0.016\,\mathrm{pc}$, $T = 11.714$, $G = 12.814$, $K_s = 9.557$, in Volans) alongside previously validated inner planet **TOI-797 b** (`TOI-797.01`, $P = 1.800795\,\mathrm{d}$, $R_p = 1.21\,R_\oplus$; Collier et al. 2026). Following TOI alert ordering, the three planets are arranged radially as b ($1.801\,\mathrm{d}$), d ($2.731\,\mathrm{d}$), and c ($4.140\,\mathrm{d}$), forming a symmetric compact near-resonant `3:2` Earth-sized chain ($P_d/P_b = 1.51654$, $P_c/P_d = 1.51595$, situated `1.10%` and `1.06%` wide of exact `3:2` commensurabilities). Combining `43` sectors of 120-s TESS SPOC photometry (`7.45 yr`), `12`-sector non-truncated Target Pixel File rival exclusions, archival Gemini-South `8 m` Zorro and SOAR `4.1 m` HRCam speckle imaging, APOGEE DR17 spectroscopy, and live ESA Gaia DR4 astrometry, both planets clear Stock and exact Jacobian `TRICERATOPS v1.1.0` cutoffs under pure single-planet ($M = 1.0$) priors without any multiplicity boost (`FPP_c = 0.006541 ± 0.001394`, `NFPP = NFPP_jac = 0.0`; `FPP_d = 0.000619 ± 0.000089`, `NFPP = 6.10 × 10⁻¹⁶`, `NFPP_jac ≤ 1.45 × 10⁻¹²`), strengthening under informational $M = 3$ multiplicity priors to `1.32–2.63 × 10⁻⁴` and `1.24–2.48 × 10⁻⁵`.

The full archival technical preprint and self-contained cryptographic reproducibility archive are published live on Zenodo at [doi:10.5281/zenodo.25479244](https://doi.org/10.5281/zenodo.25479244) (Concept DOI: [10.5281/zenodo.25479243](https://doi.org/10.5281/zenodo.25479243)).

## Prior-art & Novelty Check

On **2026-12-20–21 UTC**, I audited all `18` verified stellar and candidate designations (`TOI-797`, `TOI-797.01`, `TOI-797.02`, `TOI-797.03`, `TIC 271596225`, `2MASS J07141480-7436089`, `AP J07141480-7436089`, `UCAC4 077-007262`, `APASS 33638726`, `GALAH 170107004801054`, `WISE/WISEA J071415.03-743610.4`, and `Gaia DR2/DR3/DR4 5262540590756812032`) across every queried public archive:

- **Exoplanet, Stellar, & Astrometric Archives:** NASA Exoplanet Archive (`ps`, `pscomppars`, `toi`: confirms only inner planet `TOI-797 b` from Collier et al. 2026, while both `TOI-797.02` and `TOI-797.03` remain unvalidated `PC` rows), live ExoFOP-TESS (`3` TOIs, `0` CTOIs, `4` populated `planet_parameters` rows solely from NEA and official TESS project releases, `3` archival speckle records, `1` Magellan `6.5 m` MIKE reconnaissance spectrum from `2022-01-04`, and `25` LCO `1.0 m` SG1 time-series entries — `13` for `.01`, `12` for `.02`, `0` for `.03`), Harvard SIMBAD (`sim-id`, `oid = 16601297`: `PM*`, `10` aliases, `21` catalog bibcodes, zero validations of `.02` or `.03`; note CDS/CfA Sesame and SIMBAD TAP experienced timeouts/HTTP 404 and are not claimed as separate null queries), live VizieR CfA `30"` queries across `16` catalogs (`HIP`, `Tycho-2`, `CD`, `CPD`, `HD`, `ELODIE`, `WDS`, El-Badry 2021, `APOGEE DR17`, `SB9`, Kervella 2022, Ziegler 2021 Table 2, `RAVE DR6`, `GALAH DR3`, `GALAH DR4`, and Prša et al. 2022 TESS EB: sole match is one `APOGEE DR17` NIR spectrum `2M07141480-7436089`, `0` binary/EB entries), and live ESA Gaia DR4 & DR3 (`0/4` non-single-star tables, `120"` cone with `61` non-host stars; note `gaiadr4.vari_summary` experienced an upstream HTTP outage and is not claimed as null).
- **2026 Validation Compendia & Prior-Work Reconciliation:** All four public RAVEN tables (Lafarga et al. 2026: `val`, `val_rp8`, `vet`, `nsfp09` — `0` hits), live `auto-fpp.com`, and seven 2026 exoplanet and companion catalogs inspected in full text — Collier et al. (2026, `arXiv:2608.21560v3`), Piccinini et al. (2026, `arXiv:2611.20785`), Escolà-Rodrigo et al. (2026, `arXiv:2611.25079`), Pagés Navarrete et al. (2026, `arXiv:2611.03019` + ancillary Table 2), Sharma (2026, `zenodo.25241596`), Mathur et al. (2026, `zenodo.25344573`), and Zenodo `25210788` — confirm zero prior validations of `.02` or `.03`. Specifically, Collier et al. (2026, Sec. 5, p. 13) validated `TOI-797 b` (`FPP = 3.7 × 10⁻⁵`) but explicitly withheld `TOI-797.02` from their 80-planet validated catalog owing to ephemeris inconsistency (although `auto-fpp.com` still shows a pre-withholding automated map entry at `FPP = 0.002678`, `NFPP = 0.000657`) and omitted `TOI-797.03` (`auto-fpp.com` unvalidated at `FPP = 0.0223`, `NFPP = 0.0219`).
- **Literature Indices, Skydex, GitHub, & Precision-RV Archives:** Live arXiv (`0` hits for `TOI-797`), Crossref (`0` astronomy hits for `"TOI-797"`), Zenodo (`0` validation hits), and key-backed OpenAlex (`9/9` HTTP 200 queries, `47` astronomy hits) identified Tschudi (2026, `arXiv:2607.23781` ancillary `tabB1.txt`), which left both `TOI-797.02` (`FPP = 0.2297`, `NFPP = 0.0024`) and `TOI-797.03` (`FPP = 0.0917`, `NFPP = 0.0199`) unvalidated as *"likely planet with NFPP flag"*, alongside Kopparapu et al. (2026) ML prioritization and `45` comparative M-dwarf/TESS catalog mentions with zero validation of `.02` or `.03`. Skydex (`6` target slugs HTTP 404; `0` open PRs; `3` host/target CSV mentions referencing confirmed host `TOI-797` / `TOI-797 b` or general TESS lists) and public GitHub code/repo searches (`41` mirrored TOI/ML/DYNAMITE code hits + `1` unrelated 2013 web-design repository) were individually triaged and confirmed free of prior validation conflicts. Five live coordinate-queried precision-RV archives — ESO Science Archive (`180"` ObsCore + raw HARPS, ESPRESSO, NIRPS, FEROS, UVES, XSHOOTER, CRIRES, CORALIE + exact-alias sweeps: `0` spectra), TNG/IA2 (`180"` HARPS-N: `0`), Keck Observatory Archive (`180"` HIRES/KPF: `0`), WIYN/NEID (`180"` L0/L2: `0`), and spectrum-filtered CADC IVOA ObsCore (`120"`: `2` Gemini-South GMOS-S optical spectra, `0` precision-RV spectra) — plus target-alias lookup against the static `lfinnerty/RVfitting` OHP SOPHIE RV-systems index (`11,099` entries, `0` hits; note `atlas.obs-hp.fr/sophie/` returned HTTP 403 and Decl. `-74.6°` is inaccessible from OHP) confirm `0` precision radial-velocity spectra.

## Evidence

| Parameter | TOI-797 c (`TOI-797.02`) | TOI-797 d (`TOI-797.03`) |
| --- | --- | --- |
| Orbital Period $P$ (d) | $4.1400067^{+0.0000033}_{-0.0000036}$ | $2.7309701^{+0.0000043}_{-0.0000033}$ |
| Mid-Transit Epoch $T_0$ ($\mathrm{BJD}_{\mathrm{TDB}}$) | $2459283.75867^{+0.00062}_{-0.00060}$ | $2459296.95673^{+0.00101}_{-0.00095}$ |
| Radius Ratio $R_p/R_\star$ & Depth | $0.02617^{+0.00092}_{-0.00088}$ ($684.8^{+48.9}_{-45.2}$ ppm) | $0.02047^{+0.00078}_{-0.00077}$ ($419.1^{+32.6}_{-30.9}$ ppm) |
| Planetary Radius $R_p$ ($R_\oplus$) | $1.3514^{+0.0865}_{-0.0822}$ | $1.0566^{+0.0704}_{-0.0683}$ |
| Impact Parameter $b$; Duration $T_{14}$ (hr) | $0.812^{+0.027}_{-0.028}$; $1.111^{+0.031}_{-0.032}$ | $0.551^{+0.085}_{-0.113}$; $1.321 \pm 0.060$ |
| Semi-major Axis $a$ (AU); $S_{\mathrm{inc}}$ ($S_\oplus$) | $0.03926 \pm 0.00071$; $23.14^{+3.72}_{-3.26}$ | $0.02975^{+0.00053}_{-0.00055}$; $40.23^{+6.43}_{-5.65}$ |
| Equilibrium Temp. $T_{\mathrm{eq}}$ ($A_B = 0 / 0.3$, K) | $610.4^{+23.2}_{-22.7}$ / $558.4^{+21.2}_{-20.8}$ | $701.0^{+26.5}_{-26.0}$ / $641.2^{+24.2}_{-23.8}$ |
| Forecast Rocky Mass (Parc et al. 2024) & $K_{\mathrm{RV}}$ | $2.88\,M_\oplus$ ($1.89\,\mathrm{m\,s^{-1}}$) | $1.20\,M_\oplus$ ($0.90\,\mathrm{m\,s^{-1}}$) |
| Primary `TRICERATOPS` FPP ($M = 1.0$, 10 trials) | $0.006541 \pm 0.001394$ ($10/10 < 0.015$) | $0.000619 \pm 0.000089$ ($10/10 < 0.015$) |
| Primary Stock / Exact Jacobian NFPP | $0.0$ / $0.0$ | $6.10 \times 10^{-16}$ / $[3.14 \times 10^{-13}, 1.45 \times 10^{-12}]$ |
| Informational $M = 3$ Multiplicity FPP ($X_2 = 25 / X_3 = 50$) | $2.63 \times 10^{-4}$ / $1.32 \times 10^{-4}$ | $2.48 \times 10^{-5}$ / $1.24 \times 10^{-5}$ |

- **Adopted M1V Host Star, Gaia DR4 Multiplicity, & Speckle Imaging:** Applying Mann et al. (2015, 2019) $M_{K_s} = 5.8053 \pm 0.0211$ calibrations (at Lindegren et al. 2021 zero-point-corrected Gaia DR4 $d = 56.229 \pm 0.016\,\mathrm{pc}$) with Tayar et al. (2022) systematic floors gives $T_{\mathrm{eff}} = 3645.5 \pm 94.3\,\mathrm{K}$, $R_\star = 0.4737 \pm 0.0245\,R_\odot$, $M_\star = 0.4718 \pm 0.0257\,M_\odot$, $\rho_\star = 6.242 \pm 1.050\,\mathrm{g\,cm^{-3}}$, $\log g = 4.761 \pm 0.051$, and $L_{\mathrm{bol}} = 0.03428 \pm 0.00134\,L_\odot$ ($BC_{K_s} = 2.597 \pm 0.036\,\mathrm{mag}$). Live Gaia DR4 shows $\mathrm{RUWE} = 1.0342$, `0/4` non-single-star entries, `SOLARLIKE` variability ($p = 0.9982$, eclipsing-binary probability $3.1 \times 10^{-4}$), a null `600`-star $G < 13.0$ 2D-window-class DR4–DR3 proper-motion anomaly ($\mathrm{SNR} = 0.654$, $p = 0.807$, $3\sigma < 0.0840\,\mathrm{mas\,yr^{-1}} = 22.4\,\mathrm{m\,s^{-1}}$), and `39`-transit RVS $\mathrm{RV} = +1.878 \pm 0.400\,\mathrm{km\,s^{-1}}$ (`71.3`rd percentile epoch scatter among `150` matched M-dwarf controls, matching APOGEE DR17 $\mathrm{HRV} = +2.577 \pm 0.047\,\mathrm{km\,s^{-1}}$ at `1.7σ`). Archival Gemini-South `8 m` Zorro (`832 nm` $\Delta m = 6.41 / 7.21\,\mathrm{mag}$ and `562 nm` `4.68 / 4.93 mag` at `0.5" / 1.0"`, `2020-03-12`) and SOAR `4.1 m` HRCam `I`-band (`6.5 mag` at `1.0"`, `0.15"–3.00"`, `2020-02-10`) speckle imaging detect zero companions, achieving `95.11%` mean 2D Nyquist-safe Keplerian completeness (`0.0%` PMa at $a \le 0.3\,\mathrm{AU}$) for companions $\ge 0.10\,M_\odot$ across `0.1–300 AU`.
- **43-Sector TESS Photometry, 12-Sector TPF Rival Exclusions, & Dynamical Stability:** Across `43` TESS 120-s SPOC sectors (`7.45 yr`, `692,270` cadences, $\beta_{\mathrm{eff}} = 1.0048$; `215` clean transits of c and `333` of d), core odd–even (`1.06σ / 2.17σ` PDCSAP; `1.26σ` raw SAP), modulo-4 (`p = 0.568 / 0.147`), cluster-sandwich out-of-transit harmonics (`≤ 0.97σ / ≤ 2.08σ`), circular $\phi = 0.50$ eclipse limits (`< 116 / < 78 ppm`), full-phase `[0.05, 0.95]` eccentric secondary-eclipse nulls (`p = 0.842 / 0.484`, $N = 1{,}000$), and `4`-cycle TTV LRTs (`p = 0.557 / 0.470`) pass. Across `12` non-truncated SPOC TPFs, all `7` aperture-eligible background rivals (`14.22"–73.50"`) are excluded across all `14` planet–rival pairs via pixel-PRF (`7.10–10.45σ`), physical rival injection (`5.91–2,524σ`), and direct outside-aperture rival photometry (`3.6–2,208σ`, remaining `≥ 5.97σ` PRF and `≥ 3.0σ` direct after deflating by the `1.19×` out-of-transit baseline median variance factor), while unresolved `6.63"` `TIC 764720413` ($\Delta G = 8.05$) is retained in planet d's model. All six `PyTransit`/`emcee` MCMC arms converge ($\hat{R}_{\max} \le 1.0094$, $\mathrm{ESS}_{\min} \ge 3{,}795$). Exact Laskar & Petit (2017) AMD ($\beta_{\mathrm{AMD}} = 0.0710$ at $e = 0.02$; $0.3295$ at $e = 0.05$; $\Delta_H = 14.63$ and $13.43$), Petit et al. (2017) MMR overlap, and `50,000`-orbit `REBOUND` `WHFast` + 1PN GR integration ($\mathrm{MEGNO} = 1.9998$, $dE/E = 3.05 \times 10^{-11}$) confirm regular stability. All `445` strictly future 2027–2028 transits (`177` for c, `120` JWST-visible; `268` for d, `180` JWST-visible; `2.68–5.43 min` timing precision) are archived in the Zenodo bundle.

## Confidence

**Formal planetary confirmation and official IAU nomenclature for TOI-797 c and d (`TOI-797.02` & `.03` / `TIC 271596225 c & d`) are deferred to community peer review. Statistical validation does not constitute dynamical mass confirmation.**

- **Load-Bearing Imaging/TPF Dependencies, TOI-797 d Odd–Even & TTV Disclosures, and Eccentric-STP Audit:** Both planets pass Zorro `562 nm` (`FPP = 0.00759 / 0.000988`), `1.25×` red-noise stress (`0.00665 / 0.000542`), Gaia-`1×` TRILEGAL (`0.00655 / 0.000662`), and all `7/7` coordinate-invariant eccentric-STP priors (mean `≤ 0.0107` / `≤ 0.00070`; TOI-797 c clears `10/10` primary trials under Van Eylen & Albrecht 2015 and `9/10` under the limiting circular `e = 0` prior with max trial `0.01616`). Omitting speckle contrast curves raises FPP to `0.2056` / `0.0936`, and retaining all `146` catalog neighbors raises `TOI-797.03` to `NFPP = 0.0201` (Jacobian `0.361–0.979`) and `TOI-797.02` to Jacobian `NFPP ≤ 0.234`, demonstrating that both Gemini Zorro speckle imaging and the `12`-sector pixel-level rival exclusions are load-bearing. On `TOI-797 d`, a full-profile ($T_{14} = 1.321\,\mathrm{hr}$) PDCSAP odd–even offset (`3.25σ` 1-dof Mandel–Agol, `2-dof Δχ² = 16.11`, `p_perm = 0.0016`) weakens to `2.40–2.50σ` (`p_perm = 0.0159`; `1.43σ` free trapezoid; Cycle 5 sign reversal; `+1.01σ` omitting Cycle 3) in raw SPOC SAP because of a `+53.5 ppm` (`2.32σ`) PDC cotrending offset and localized Cycle 3 scatter; even conditioning `TRICERATOPS`'s $2P$ eclipsing-binary prior on those full-profile likelihoods keeps pure $M = 1.0$ `FPP_d` at `0.00068–0.00118` (SAP) and `0.00132–0.00512` (PDCSAP), well below `0.015`. Marginal non-significant `8`-group TTV scatter (`p = 0.0460`) and `4`-cycle depth scatter (`p = 0.0155`) on middle planet `TOI-797 d`, plus the photocenter-null equal-mass twin blind spot at `a ≈ 3 AU` (disfavored by APOGEE DR17 spectroscopic $\log g = 4.673 \pm 0.019$ at `3.5σ` and the $M_{K_s}$–$T_{\mathrm{eff}}$ offset), motivate future Southern-hemisphere precision-RV follow-up (ESPRESSO, NIRPS, or HARPS; forecast $K_{\mathrm{RV}} \approx 1.70, 0.90, 1.89\,\mathrm{m\,s^{-1}}$ for b, d, and c) and continued transit timing monitoring.

## Corrections


- 2026-12-30: **TOI-797.02** measured again with one program, batch 8 of the catalogue, https://doi.org/10.5281/zenodo.25786379 (first published 2026-12-21, 10.5281/zenodo.25479244). Period 4.14001 d then, 4.14001 d now; radius 1.35 Earth radii then, 1.37 Earth radii now; FPP 0.088 %, NFPP below 0.0001 %. Record: https://github.com/dlab-anton/validated-exoplanets/tree/5b4c7600e0f1d062e127dd79556ffa7068f363d9/stars/TOI-797_TIC-271596225
- 2026-12-30: **TOI-797.03** measured again with one program, batch 8 of the catalogue, https://doi.org/10.5281/zenodo.25786379 (first published 2026-12-21, 10.5281/zenodo.25479244). Period 2.73097 d then, 2.73097 d now; radius 1.06 Earth radii then, 1.06 Earth radii now; FPP 1.2 %, NFPP below 0.0001 %. Record: https://github.com/dlab-anton/validated-exoplanets/tree/5b4c7600e0f1d062e127dd79556ffa7068f363d9/stars/TOI-797_TIC-271596225
