---
id: gaia-crf4-m31-m33-massive-stars
name: "Local Group Massive-Star Contamination in Gaia DR4 (Gaia-CRF4) Across M31 and M33"
short_description: "17 confirmed M31/M33 massive stars (incl. M33 Var A) sit in the Gaia-CRF4 spin frame, driving a 55 uas/yr M33 bias"
claim: >-
  Auditing all 632 Gaia DR4 FrameRotatorSource spin calibrators across M31 and M33 identifies 17 spectroscopically confirmed evolved massive stars and compact H II regions (including M33 Var A, warm hypergiants, red supergiants, a WN11 Wolf-Rayet star, and nine cLBVs; 23.5% newly promoted in DR4) plus 3 photometric RSGs carrying used_for_reference_frame_spin = True. Inside M33, those 8 confirmed stars supply 71.5% of the right-ascension weight and induce a 55.4 +/- 12.3 uas/yr (4.8 sigma) local proper-motion zero-point bias that vanishes (p = 0.905) when removed, while M31M33Members inversely assigns P > 0.90 to 19 confirmed background quasars.
claim_type: new discovery
status: confirmed
kind: reference-frame-contamination
uat:
  - Astrometry
  - Andromeda Galaxy
  - Triangulum Galaxy
  - Luminous blue variable stars
  - Supergiant stars
  - Quasars
moving: false
discoverer: "Ayan Mitra, Phuong M. Cao (@pmcao)"
discovered_date: "2026-12-25"
viewer: figure
images:
  figure: "findings/assets/gaia-crf4-m31-m33-massive-stars/gaia_crf4_m31_m33_audit.webp"
  figure_caption: "Confirmed M31 and M33 massive stars bias the local Gaia-CRF4 spin frame and cluster on H-alpha redshift aliases: (a) M33 spin calibrators and proper-motion vectors for the 8 confirmed stars; (b) causal ablation inside r < 0.50 deg collapsing the 4.5-4.8 sigma offset (p = 8.50e-6) to zero (p = 0.905) upon removing only those 8 stars; (c) radial P_star > 0.5 excess across M33 and M31; (d) spurious qso_candidates redshifts for 12 confirmed stars on discrete H-alpha aliases."
summary_rows:
  - label: ICRF4 contaminants
    value: "17 confirmed + 3 phot. RSGs"
    dim: "9 M31, 8 M33 (G = 16.96-19.42); 4/17 (23.5%) newly promoted in DR4"
  - label: M33 causal bias
    value: "55.4 +/- 12.3 uas/yr (4.8 sigma)"
    dim: "8 stars hold 71.5% RA weight; removing them yields p = 0.905"
  - label: Radial excess
    value: "189x M33 | 122x M31 D25"
    dim: "Reproduces in NGC 6822 (5.3x), NGC 300 (15x), NGC 2403 (9x), M81 (6x); 0 in LMC/SMC"
  - label: Triple-fault & H-alpha
    value: "93.3% W1-W2>0.70 | 70.6% z_qsoc"
    dim: "13/13 CRF3 via AllWISE; 11/17 DSC=star; z = 1.34, 2.45, 4.34, 6.38 aliases"
  - label: Reverse QSO leak
    value: "19 spec. QSOs in M31M33Members"
    dim: "P > 0.90 (z = 0.073-2.840); 8/9 confirmed M31 stars get P < 0.002"
reproduce:
  command: "python3 findings/code/gaia-crf4-m31-m33-massive-stars/verify.py"
  files:
    - path: findings/code/gaia-crf4-m31-m33-massive-stars/verify.py
      label: Offline verification of 20-star Gaia-CRF4 catalog, 8-star M33 weighted PM, and 19-QSO reverse catalog
    - path: findings/code/gaia-crf4-m31-m33-massive-stars/m31_m33_20_stars_in_gaia_crf4.csv
      label: Table 1 catalog of 17 confirmed M31/M33 massive stars & H II regions plus 3 photometric RSGs in Gaia-CRF4
    - path: findings/code/gaia-crf4-m31-m33-massive-stars/m31_m33_19_confirmed_qsos_in_members.csv
      label: Table 2 catalog of 19 spectroscopically confirmed background quasars assigned P > 0.90 in M31M33Members
  repo: null
  data_inputs: "ESA Gaia DR4 TAP (frame_rotator_source, gaia_crf4, m31_m33_members, qso_candidates, vari_agn, epoch_photometry), LGGS (Massey et al. 2016), Humphreys et al. (2014), Drout et al. (2012), Massey et al. (2009, 2021), AllWISE, Milliquas v8, SDSS DR16Q."
credit:
  observed_by: "ESA Gaia; WISE; KPNO/CTIO/MMT/LGGS"
  measured_by: "ESA/Gaia/DPAC (DR4); Massey et al. (2009, 2016, 2021); Humphreys et al. (2014); Drout et al. (2012); Flesch (2023); Lyke et al. (2020)"
  found_by: "Ayan Mitra and Phuong M. Cao (@pmcao)"
data:
  survey: "Gaia DR4, AllWISE, LGGS, SDSS DR16Q, Milliquas v8"
  release: "Gaia DR4 (2026) and Zenodo v1 (2026-12-25)"
  usage_rules: "CC BY 4.0 for preprint and catalogs (https://doi.org/10.5281/zenodo.25639991). Public ESA/Gaia/DPAC and VizieR data."
known_check:
  date: "2026-12-25"
  sources:
    - NASA ADS
    - arXiv
    - Zenodo
    - VizieR
    - SkyDex catalog & PRs
  result: "No prior audit of Gaia-CRF4 Local Group massive-star spin-frame contamination or M31M33Members reverse quasar leakage found in arXiv, ADS, Zenodo, or SkyDex."
reported_to: "arXiv:2612.42364 (astro-ph.GA) https://arxiv.org/abs/2612.42364; Zenodo v1 (2026-12-25) https://doi.org/10.5281/zenodo.25639991 (all versions: https://doi.org/10.5281/zenodo.25639990)"
---

## Plain-language summary
Distant quasars anchor Gaia's celestial reference frame, but dusty evolved massive stars in nearby galaxies beyond 400 kpc move so slowly across the sky that they fool both optical and mid-infrared quasar filters. Seventeen confirmed supergiants, hypergiants, and luminous blue variables in M31 and M33 sit inside the official Gaia-CRF4 spin frame, biasing M33's local proper-motion zero-point until removed.

## Introduction
Extragalactic proper-motion measurements for M31 and M33 rely on background quasars in Gaia-CRF4 to define an inertial zero-point. Earlier validations screened Milky Way foreground stars and the Magellanic Clouds, where proper motions exceed 1.4 mas/yr. Beyond 400 kpc, systemic proper motions fall below 0.1 mas/yr and parallaxes approach 0.001 mas, creating an astrometric blind spot where dusty massive stars mimic active galactic nuclei.

## Methods
We joined all 147,252 rows of Gaia DR4 `m31_m33_members` against all 1,883,052 rows of `frame_rotator_source`, pulled wide-field spin-calibrator cones around M31, M33, and eight comparison galaxies out to 6.4 Mpc, and cross-matched all 632 M31/M33 spin calibrators against published spectroscopic catalogs (LGGS, Humphreys et al. 2014, Drout et al. 2012, Massey et al. 2009, 2021), AllWISE, Milliquas v8, and SDSS DR16Q.

## Results
Seventeen spectroscopically confirmed massive stars and compact H II regions (9 M31, 8 M33; G = 16.96-19.42, including Hubble-Sandage variable M33 Var A, WN11 387318948162718720, and a 145.53 d pulsating M33 RSG 303274443998994304 newly promoted via DR3 AGN variability) plus 3 photometric RSGs carry `used_for_reference_frame_spin = True`, with 23.5% (4/17) newly promoted in DR4. Inside M33 (r < 0.50 deg, N = 48), bright (G < 19) `P_star > 0.5` calibrators are 189x overdense (p = 1.84e-14), and the 8 confirmed stars carry 71.5% of the right-ascension weight, pulling the local zero-point to (+48.3 +/- 11.7, +27.9 +/- 11.0) uas/yr (55.4 +/- 12.3 uas/yr, 4.8 sigma vs. outer ring); removing only those 8 stars restores (-6.3 +/- 22.0, +7.3 +/- 21.4) uas/yr (p = 0.905). The excess reproduces in M31 (122x), NGC 6822 (5.3x), NGC 300 (15.0x), NGC 2403 (9.0x), and M81 (6.0x), with zero bright LMC/SMC contaminants. Conversely, `M31M33Members` assigns P > 0.90 to 19 confirmed background quasars (z = 0.073-2.840).

## Discussion
While the global ICRF4 perturbation is negligible (< 0.01 uas/yr), M33's 55 uas/yr local bias equals roughly 100% of its systemic proper motion and half its internal rotation. Masking optical D25 disks within 5 Mpc, enforcing cross-module `classlabel_dsc = star` and LPV vetoes, and flagging discrete H-alpha redshift aliases (z = 1.34, 2.45, 4.34) will secure uncontaminated extragalactic reference frames in Gaia DR5. Full manuscript and machine-readable tables are published on [arXiv:2612.42364](https://arxiv.org/abs/2612.42364) (`astro-ph.GA`) and archived at [Zenodo (10.5281/zenodo.25639991)](https://doi.org/10.5281/zenodo.25639991).
