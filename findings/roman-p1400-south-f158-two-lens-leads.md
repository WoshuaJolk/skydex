---
id: roman-p1400-south-f158-two-lens-leads
name: Two Single-Band F158 Strong-Lens Follow-Up Leads in NASA Roman P1400 HLWAS-South × DESI DR1
short_description: Two vetted Grade B-/C Roman F158 strong-lens follow-up leads around z=0.50-0.65 DESI LRGs (3/3 L2, 64% calibrated).
claim: A calibrated search of 395 uncataloged massive galaxies (336 DESI DR1 spectroscopic luminous red galaxies at z=0.26-1.00 in HLWAS-South-F158 and 59 bright extended galaxies in HLWAS-South-F129) in NASA Roman Program 1400 imaging (0.055"/px) recovers 2/2 in-footprint benchmark lenses, achieves 34/53 (64.2%) real-host injection completeness with 3/56 automated and 0/56 post-visual negative-control FPR, and yields two honest Grade B-/C single-band strong-lens follow-up leads (DESI J022026.93-173317.9 at z=0.503 and DESI J023354.33-080016.3 at z=0.645), both confirmed in 3/3 clean Level-2 dithers with zero prior-art overlap after rejecting four initial single-band impostors.
claim_type: candidate
kind: strong-lensing-candidate
moving: false
batch_count: 2
hunt: strong-lenses-roman
ra: 35.112200
dec: -17.554970
uat:
- Strong gravitational lensing
- Gravitational lensing shear
- Elliptical galaxies
- Early-type galaxies
- Einstein rings
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-29'
reported_to: not yet
viewer: figure
images:
  figure: findings/assets/roman-p1400-south-f158-two-lens-leads/figure.webp
  figure_caption: "Roman F158/DR10 cutouts, SIE+gamma models, 6 L2 dithers, WG0214 benchmark, and N=53/56 calibration for 2 Grade B-/C lens leads."
summary_rows:
- label: Holding follow-up leads
  value: 2 Grade B-/C leads (z = 0.503, 0.645); 3/3 clean L2 dithers each
  dim: 4 initial single-band F158 finalists rejected during red-team visual & model vetting
- label: Calibrated search anchor
  value: 34/53 real-host injections (64.2%); 0/56 post-visual FPR; 2/2 benchmarks
  dim: 395 virgin deflectors scanned (336 DESI DR1 F158 + 59 F129); 0/2 prior-art hits
reproduce:
  command: python3 findings/code/roman-p1400-south-f158-two-lens-leads/reproduce.py
  files:
  - path: findings/code/roman-p1400-south-f158-two-lens-leads/reproduce.py
    label: Pure-stdlib offline verifier checking sealed digests, flat-LCDM SIE velocity dispersions, 3/3 L2 dithers, prior-art clearances, and exact Clopper-Pearson 95% CIs
  - path: findings/code/roman-p1400-south-f158-two-lens-leads/candidates_two_leads_table.csv
    label: Frozen measurements for the 2 holding Grade B-/C follow-up leads and 2 confirmed in-footprint benchmark lenses
  - path: findings/code/roman-p1400-south-f158-two-lens-leads/calibration_summary.json
    label: Sealed calibration summary for empirical PSFs, N=53 injections, N=56 negative controls, 4 red-team rejections, correlated-noise caveat, and prior-art checks
  data_inputs: STScI/MAST Public NASA Roman WFI Program 1400 Level-2/Level-3 F158 and F129 images (romancal 1.2.0, roman_0105.pmap); DESI DR1 redshifts; Legacy Survey DR10 grz cutouts.
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope WFI (STScI/MAST Program 1400); DESI Collaboration (DR1); Legacy Surveys (DR10)
  measured_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)'
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
data:
  survey: NASA Roman WFI High-Latitude Wide-Area Survey (Program 1400, HLWAS-South)
  release: STScI/MAST Public Release (2026 December 17-28; romancal 1.2.0)
  usage_rules: Public NASA/STScI archival data release
known_check:
  date: '2026-12-29'
  sources:
  - 12 VizieR strong-lens catalogs (10" cone: Huang+20/21, Stein+22, Storfer+24, Rojas+22, Jacobs+19a/b, Savary+22, Sonnenfeld+20, Shu+22, Li+20, SL2S)
  - lenscat (32,838 entries; 85 in-footprint excluded), DESI DR1 SL VAC v1.0 (2,176; 5 excluded), Euclid Q1 (2,584) and DR1 ECLIPSE (26,662; 0 in-footprint)
  - December 2026 Roman commissioning strong-lens papers (arXiv:2612.29317 Lines et al.; arXiv:2612.33956 Nagam & Kelly; COSMOS/Fornax, 0 overlaps within 60")
  - Live Skydex prior Roman P1400 lens claims (J022010.8-173235, J022723.0-205813, J022151.0-223340; all >60" away, nearest 234.1")
  - NED TAP (15" cone; ordinary WISEA galaxies only, 0 lens notes); SIMBAD TAP unavailable globally on 2026-12-29 (queued for re-check once restored)
  result: Zero prior-art strong-lens hits on both leads across 12 VizieR lens catalogs, lenscat, DESI SL VAC, Euclid catalogs, Dec 2026 Roman papers, live Skydex, and NED TAP; final SIMBAD check pending service recovery.
---

## Evidence

Ground-based imaging (~1.1" seeing) blends galaxy-scale strong gravitational lenses near the peak of the Einstein-radius distribution (theta_E = 0.35"-1.2"). We searched NASA Roman WFI Program 1400 Level-3 mosaics across HLWAS-South (11,058 unique F158 patches and 1,304 F129 patches at 0.055"/px). Excluding 90 known in-footprint lenses and three prior Program 1400 Skydex candidates (>60" away), we modeled 395 uncataloged massive deflectors (336 DESI DR1 spectroscopic luminous red galaxies at z = 0.258-0.998 in F158 plus 59 extended galaxies in F129), alongside confirmed benchmarks (quad quasar WG0214-2105 and DESI SL-VAC J023727-091311), 53 quiet LRG injection hosts, and 26 DESI spirals.

Using empirical PSFs (F158 EE(0.2") = 0.719; F129 EE(0.2") = 0.791), we subtracted elliptical Sersic deflectors and compared ray-traced SIE + external shear models (M1) against deflector-only (M0), unlensed spiral/ring (M2), and 1- or 2-component unlensed companion models (M3a/M3b). Red-team visual and modeling vetting retained two honest Grade B-/C single-band follow-up leads, both confirmed across 3/3 clean constituent Level-2 WFI dithers (0 bad DQ flags at the arc).

![Two Grade B-/C strong-lens follow-up leads and quad benchmark WG0214-2105 in Roman P1400 HLWAS-South F158 with Legacy DR10 grz, SIE+shear models, Level-2 dithers, and calibration](assets/roman-p1400-south-f158-two-lens-leads/figure.webp)

## Measured

| System (Grade) | RA, Dec (deg) | z | theta_E (") | q / gamma | sigma_SIE / FJ (km/s) | M1 vs M3b | L2 Clean (SNR) | Def/Arc g-r |
|---|---|---:|---:|---|---:|---|---:|---:|
| DESI J022026.93-173317.9 (B-/C) | 35.11220, -17.55497 | 0.5027 | 1.29 | 0.726 / 0.139 | 265 / 282 | M1 favored* | 3/3 (6.7-7.9) | 1.45 / -- |
| DESI J023354.33-080016.3 (B-/C) | 38.47638, -8.00452 | 0.6453 | 0.67 | 0.350 / 0.165 | 206 / 292 | M3b favored | 3/3 (34.0-34.7) | 1.89 / 0.15 |
| WG0214-2105 (Benchmark) | 33.56813, -21.09307 | 0.4500 | 0.87 | 0.602 / 0.029 | 213 / -- | M1 favored | 2/3 (24.0-36.6) | 0.47 / 1.51 |
| DESI SL-VAC J023727-091311 (Benchmark) | 39.36390, -9.21970 | 0.8782 | 0.89 | 0.350 / 0.217 | 270 / -- | M1 favored | 2/2 (10.6-12.6) | 0.42 / 2.40 |

* **DESI J022026.93-173317.9 (Lead 1, Grade B-/C):** Faint NE partial ring/shell (dE = +1.14", dN = +1.10", theta_E = 1.29") repeated in 3/3 clean L2 dithers (WFI16/17/18, SNR 6.7-7.9). It is the only virgin candidate where SIE + shear beats two unlensed companions M3b (*raw correlated-pixel dBIC = +1,690; see caveat below) and matches DESI Faber-Jackson velocity dispersion (sigma_SIE = 265 vs sigma_FJ = 282 km/s, q = 0.726, gamma = 0.139). Without optical arc color in Legacy DR10, it remains degenerate with a faint tidal shell or outer S0 ring.
* **DESI J023354.33-080016.3 (Lead 2, Grade B-/C):** Real blue (g-r = 0.15 vs deflector 1.89) two-knot curved tangential NW arc at ~1.3"-1.5" across 3/3 clean L2 dithers (WFI16/17/18, SNR 34.0-34.7). However, the F158 lens fit is singly imaged (opposite_parity = False), hits the q_lens = 0.35 lower bound, and loses to unlensed M3b in single-band F158.

## Inferred

Injecting N = 53 synthetic SIE + shear arcs (theta_E = 0.40"-1.80", F158 = 21.5-24.5 AB) onto real quiet Roman F158 LRGs gives 34/53 = 64.2% completeness (95% Clopper-Pearson CI [49.8%, 76.9%]; 52.9% in 0.40"-0.80", 70.6% in 0.80"-1.20", 68.4% in 1.20"-1.80"; 89.5% at 21.5-22.5 AB) with median |dtheta_E| = 0.018". On N = 56 real negative controls (30 LRGs + 26 spirals), automated scoring yields 3/56 = 5.4% FPR (95% CI [1.1%, 14.9%]), dropping to 0/56 (95% upper limit < 6.4%) post-visual. Both in-footprint benchmark lenses are cleanly recovered.

## Confidence

Both leads are honestly graded B-/C pending second-band Roman imaging. Pixel variance in single-band fits scaled linearly by the empirical correlated-noise factor f_corr (median 1.94) rather than f_corr^2, inflating raw dBIC magnitudes; grading therefore relies on visual morphology, 3/3 L2 dither repeatability, sigma_SIE vs sigma_FJ agreement, and the sign of M1 vs M3b rather than raw dBIC significance. Single-band F158 cannot rule out a faint tidal shell or S0 ring for J022026-173318 or a blue unlensed companion pair for J023354-080016.

## Left out

Red-team visual and modeling vetting explicitly rejected four other initial single-band F158 finalists: DESI J023606.30-091951.2 and DESI J023849.56-074854.0 showed no visible arc in raw F158 or L2 dithers (core-subtraction residuals), while DESI J023053.17-085139.6 and DESI J021728.35-165844.6 were companion/group blends hitting gamma >= 0.22 and beaten by M3b. Twenty-two earlier shortlisted galaxies were rejected as spirals, bars, or red mergers.

## Open questions

- Second-band Roman imaging (F106/F129/F213) to test space-resolution color contrast, counter-images in J023354-080016, and shell versus lensing geometry in J022026-173318.
- Final SIMBAD TAP check on both leads once CDS/Harvard services recover from the 2026-12-29 outage.

## Reproduce

Run `python3 -I findings/code/roman-p1400-south-f158-two-lens-leads/reproduce.py` (pure Python 3 stdlib, offline) to verify sealed file checksums, WebP limits, flat-LCDM SIE velocity dispersions for both leads and benchmarks, L2 dithers, >60" prior-art clearances, and exact Clopper-Pearson 95% CIs.

## Corrections

- **2026-12-29:** Initial submission for Skydex hunt `strong-lenses-roman`.
