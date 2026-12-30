---
id: roman-p1400-south-three-halo-lsb-dwarfs
name: "Roman J021859.6-163739 + 2: Three Uncataloged Halo Low-Surface-Brightness Dwarfs in NASA Roman Program 1400"
short_description: "Three uncataloged halo LSB dwarfs in Roman P1400 (76 hosts), led by UDG candidate Roman J021859.6-163739."
claim: "Host-subtracted 2D elliptical Sersic modeling of 76 nearby SGA-2020/DESI galaxies (z < 0.035) in NASA Roman Program 1400 HLWAS-South (F158 and F129, 0.055\"/px) and Legacy Survey DR10 identifies three uncataloged halo low-surface-brightness dwarf satellite candidates verified across 2-3 independent Level-2 dithers on distinct WFI detectors: Tier-1 red-sequence exponential LSB dwarf / mean-SB UDG candidate Roman J021859.6-163739 (18.1 kpc from PGC 895838, r_eff = 1.53 kpc in F158 / 1.87 kpc in g, n = 1.01, <mu>_{e,g} = 24.93, mu_{0,g} = 23.42, g-r = 0.66) plus two Tier-2 supporting halo dwarfs around ESO 352-016 and ESO 545-017."
claim_type: candidate
kind: lsb-dwarf-candidate
moving: false
hunt: lsb-dwarf-galaxies
ra: 34.748244
dec: -16.627625
uat:
- Low surface brightness galaxies
- Ultra-diffuse galaxies
- Dwarf galaxies
- Dwarf elliptical galaxies
- Galaxy stellar halos
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-29'
reported_to: not yet
viewer: figure
images:
  figure: findings/assets/roman-p1400-south-three-halo-lsb-dwarfs/figure.webp
  figure_caption: "Three uncataloged halo LSB dwarfs (incl. red-sequence UDG J021859) across Legacy DR10, Roman F158/F129, and multi-SCA L2 dithers."
summary_rows:
- label: Tier-1 UDG candidate
  value: Roman J021859.6-163739 (18.1 kpc, n=1.01)
  dim: r_eff = 1.53 kpc (F158) / 1.87 kpc (g); <mu>e,g = 24.93; mu0,g = 23.42; 2/2 L2
- label: Calibration (76 hosts)
  value: 50% UDG limit mu0,F158 ~ 24.8 (N=40)
  dim: Two Tier-2 halo dwarfs also confirmed (3/3 L2 each); zero SMUDGes/DES LSB hits
reproduce:
  command: python3 findings/code/roman-p1400-south-three-halo-lsb-dwarfs/reproduce.py
  files:
  - path: findings/code/roman-p1400-south-three-halo-lsb-dwarfs/reproduce.py
    label: Pure-stdlib offline verifier checking sealed digests, angular-diameter physical radii, UDG criteria, L2 dither counts, and Clopper-Pearson 95% CIs
  - path: findings/code/roman-p1400-south-three-halo-lsb-dwarfs/three_halo_lsb_dwarfs.csv
    label: Frozen host-subtracted 2D Sersic measurements in Roman F158/F129 and Legacy DR10 g/r plus L2 verification for all three dwarfs
  - path: findings/code/roman-p1400-south-three-halo-lsb-dwarfs/calibration_summary.json
    label: Sealed calibration summary for empirical depth, Moran's I sky audit, and N=40 synthetic UDG injection-recovery
  data_inputs: STScI/MAST Public NASA Roman WFI Program 1400 Level-2 and Level-3 F158/F129 imaging (romancal 1.2.0, roman_0105.pmap); SGA-2020; Legacy Survey DR10 grz cutouts.
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope WFI (STScI/MAST Program 1400); Legacy Surveys (DR10); Siena Galaxy Atlas (SGA-2020)
  measured_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)'
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
data:
  survey: NASA Roman WFI High-Latitude Wide-Area Survey (Program 1400, HLWAS-South)
  release: STScI/MAST Public Release (2026 December 17-28; romancal 1.2.0)
  usage_rules: Public NASA/STScI archival data release
known_check:
  date: '2026-12-29'
  sources:
  - SMUDGes (Zaritsky+ 2023, J/ApJS/267/27) and DES LSB/UDG catalog (Tanoglidis+ 2021, J/ApJS/252/18)
  - MATLAS, SGA-2020, DESI LSB, HyperLEDA, NED TAP (15" cone), DES DR2, and LS DR8 photo-z
  - Local claims index, Skydex tables, arXiv full text, and Zenodo
  - SIMBAD TAP (globally offline across CDS/Harvard mirrors during check; pending re-verification when restored)
  result: Zero hits across SMUDGes, DES LSB/UDG, MATLAS, SGA-2020, NED, Skydex, claims index, arXiv, and Zenodo (only anonymous survey detections exist in DES DR2 and LS DR8 photo-z). SIMBAD TAP was offline during verification and should be re-checked when restored.
---

## Evidence

Wide-field space-resolution near-infrared imaging separates genuine low-surface-brightness (`LSB`) dwarf satellites from blended background galaxies and compact-source knots. Scanning 76 nearby `SGA-2020` and `DESI DR1` hosts (`z < 0.035`, `D < 150 Mpc`) in NASA Roman Program 1400 `HLWAS-South-F158` (`64` hosts, median `3 sigma` `10" x 10"` depth `26.94 mag arcsec^-2`) and `HLWAS-South-F129` (`12` hosts, `26.50 mag arcsec^-2`), we performed host-subtracted 2D elliptical Sersic modeling in both Roman (`0.055"/px` native and `0.11"/px` binned) and Legacy Survey DR10 (`g, r`) alongside mandatory constituent Level-2 (`_cal.asdf`) multi-SCA dither verification to guard against persistent `romancal 1.2.0` sky autocorrelation (`median Moran's I = 0.219`). Three uncataloged halo LSB dwarf satellite candidates survive full multi-SCA Level-2 and prior-art vetting.

![Three uncataloged halo low-surface-brightness dwarfs in NASA Roman Program 1400 HLWAS-South](assets/roman-p1400-south-three-halo-lsb-dwarfs/figure.webp)

## Measured

| Candidate (Tier) | Host (sep) | RA, Dec (deg) | Roman r_eff, n, b/a | DR10 mu_0,g / <mu>_e,g | g-r | Clean L2 Dithers (Local SNR) |
|---|---|---|---:|---:|---:|---|
| Roman J021859.6-163739 (T1) | PGC 895838 (18.1 kpc) | 34.748244, -16.627625 | 1.53 kpc (1.87 g), 1.01, 0.62 | 23.42 / 24.93 | 0.66 | 2/2 WFI04/06 (16.2-25.3 sigma) |
| Roman J011058.8-333308 (T2) | ESO 352-016 (16.0 kpc) | 17.744843, -33.552097 | 1.57 kpc (1.65 g), 1.08, 0.63 | 23.09 / 23.78 | 0.37 | 3/3 WFI10/12 (42.8-51.1 sigma) |
| Roman J022702.7-191549 (T2) | ESO 545-017 (22.9 kpc) | 36.761110, -19.263600 | 1.53 kpc (1.49 g), 1.49, 0.79 | 23.06 / 24.77 | 0.85 | 3/3 WFI07/08 (3.9-5.0 sigma) |

**Roman J021859.6-163739** (`Tier 1`) is a smooth exponential (`n = 1.01`, `rchi2 = 1.15` in Roman `F158`; `n_g = 1.22` in Legacy DR10 `g`, accounting for `<mu>_{e,g} - mu_{0,g} = 1.51 mag` vs `1.14 mag` in `F158`) red-sequence (`g - r = 0.66`) extended LSB dwarf sitting `27.0"` (`18.1 kpc`) south-southwest of S0-a host `PGC 895838` (`z = 0.0337`, `148 Mpc`). At the host distance it satisfies mean-surface-brightness UDG criteria (`r_eff = 1.53 kpc` in `F158` and `1.87 kpc` in `g`, `<mu>_{e,g} = 24.93 >= 24.0`), while its central surface brightness (`mu_{0,g} = 23.42`) is `0.58 mag` brighter than the strictest van Dokkum et al. (2015) cut (`24.0`). **Roman J011058.8-333308** (`Tier 2`) is an uncataloged blue star-forming diffuse dwarf (`g - r = 0.37`, `n = 1.08`, zero central point-source nucleus at `0.055"/px`, too bright for a UDG at `<mu>_{e,g} = 23.78`). **Roman J022702.7-191549** (`Tier 2`) is a red-sequence dwarf elliptical (`n = 1.49`, `<mu>_{e,g} = 24.77`, `g - r = 0.85`) embedded in the bright sloping halo of `ESO 545-017`.

## Inferred

Injecting `N = 40` synthetic exponential UDGs (`r_eff = 1.8-4.4 kpc`) onto 16 quiet real Roman `F158` hosts yields `70.0%` completeness (`7/10`, 95% Clopper-Pearson CI `[34.8%, 93.3%]`) in `mu_0,F158 = 23.0-24.2`, `50.0%` (`5/10`, `[18.7%, 81.3%]`) in `24.2-25.3`, and `0%` fainter than `25.3` (`50%` limit `~24.8 mag arcsec^-2`), matching our detected regime.

## Confidence

All three galaxies are high-confidence real extragalactic systems confirmed across shifted WFI detectors. None yet has a spectroscopic redshift: Legacy DR8 photometric redshifts are consistent with host association for `J021859.6-163739` (`z_phot = 0.099 +/- 0.075`, `0.9 sigma`) and `J011058.8-333308` (`0.072 +/- 0.058`, `0.7 sigma`), whereas `J022702.7-191549` shows `2.4 sigma` tension (`0.149 +/- 0.049`, `fqual = 0` inside the host halo) and must be treated as a candidate pending spectroscopy.

## Left out

A fourth initially flagged ultra-faint Roman-only blob near `PGC 009291` (`mu_0 ~ 25.4`) was rejected after masking off-center compact point sources removed `70%` of its L3 flux (`SNR 7.9 -> 2.6 sigma`) and reduced both constituent Level-2 dithers to null (`0.74` and `1.12 sigma`). Two bright-star halos and two NED-confirmed background spirals (`z = 0.174, 0.191`) were likewise rejected.

## Open questions

- Optical/NIR spectroscopy of `Roman J021859.6-163739`, `J011058.8-333308`, and `J022702.7-191549` to confirm physical association with their `z ~ 0.033` hosts.
- Deeper multi-band Roman visits to census globular clusters around `J021859.6-163739`.

## Reproduce

Run `python3 -I findings/code/roman-p1400-south-three-halo-lsb-dwarfs/reproduce.py` (Python 3 stdlib, offline) to verify sealed file checksums, angular-diameter physical scale conversions, UDG criterion checks, Level-2 dither counts, and exact Clopper-Pearson 95% confidence intervals.

## Corrections

- **2026-12-29:** Initial submission for Skydex hunt `lsb-dwarf-galaxies`.
