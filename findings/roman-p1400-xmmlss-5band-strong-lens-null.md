---
id: roman-p1400-xmmlss-5band-strong-lens-null
name: Calibrated Null Bound on Uncataloged Strong Lenses and Einstein Spirals in NASA Roman P1400 5-Band XMM-LSS
short_description: '5-band Roman XMM-LSS audit of 283 virgin DESI deflectors: 0 Grade-A/B+ new lenses (<2.59% ellipticals, 95% CL)'
claim: A calibrated five-band (F087/F106/F129/F146/F213, 0.055"/px) search of 283 uncataloged DESI DR1 spectroscopic deflectors (231 top lensing-cross-section massive ellipticals and 52 bright resolved spirals; >15" from 324 known in-footprint SL2S/SuGOHI/HSC/DESI lenses) across all 2,336 five-band NASA Roman Program 1400 XMM-LSS skycells finds zero new Grade-A or Grade-B+ strong gravitational lenses, Einstein spirals, or double-source-plane lenses (one marginal Grade-B watchlist object, DESI J022036.45-031219.1, is held unconfirmed due to host-matched five-band color). Calibrated with N=54 real-host synthetic SIE+shear injections (50.0% completeness, 95% Clopper-Pearson CI [36.1%, 63.9%]; 66.7% for theta_E=1.25"-1.85"; theta_E MAD=0.040"), this places 95% CL completeness-corrected upper limits of <2.59% on uncataloged Grade-A/B+ strong lenses among massive virgin XMM-LSS ellipticals (<1.95% for theta_E=1.25"-1.85"), <11.52% among virgin bright spirals, and <2.12% combined.
claim_type: null-result
kind: strong-lensing-null
moving: false
hunt: strong-lenses-roman
ra: 35.6465
dec: -4.8155
uat:
- Strong gravitational lensing
- Gravitational lensing shear
- Einstein rings
- Elliptical galaxies
- Spiral galaxies
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-29'
reported_to: not yet
viewer: figure
images:
  figure: findings/assets/roman-p1400-xmmlss-5band-strong-lens-null/figure.webp
  figure_caption: "Roman P1400 XMM-LSS 5-band strong-lens null (<2.12% CL), 3/3 SL2S recoveries, 6/7 impostor kills, and normalized F_nu/F_max SEDs."
summary_rows:
- label: Virgin 5-band sample
  value: 283 DESI deflectors (231 ellipticals + 52 spirals) across 2,336 XMM-LSS skycells
  dim: 0 Grade-A/B+ new lenses (1 Grade-B watchlist held); 324 known lenses excluded (>15")
- label: Calibrated 95% CL bounds
  value: <2.59% virgin ellipticals (<1.95% at 1.25"-1.85"); <11.52% virgin spirals
  dim: N=54 real-host completeness 50.0% (95% CI [36.1%, 63.9%]); theta_E MAD 0.040"
reproduce:
  command: python3 -I findings/code/roman-p1400-xmmlss-5band-strong-lens-null/reproduce.py
  files:
  - path: findings/code/roman-p1400-xmmlss-5band-strong-lens-null/reproduce.py
    label: Pure-stdlib offline verifier checking sealed digests, flat-LCDM SIE velocity dispersions, exact Clopper-Pearson 95% CIs, and Poisson 95% CL upper limits
  - path: findings/code/roman-p1400-xmmlss-5band-strong-lens-null/benchmarks_and_impostors.csv
    label: Frozen five-band ray-tracing measurements and vetting verdicts for three confirmed SL2S benchmarks and seven deeply audited virgin finalists
  - path: findings/code/roman-p1400-xmmlss-5band-strong-lens-null/null_calibration_sealed.json
    label: Sealed calibration summary for empirical Gaia-confirmed 5-band PSFs, N=54 real-host injections, N=60 negative controls, and upper limits
  data_inputs: STScI/MAST Public NASA Roman WFI Program 1400 Level-2/Level-3 F087, F106, F129, F146, and F213 images (romancal 1.2.0, roman_0105.pmap); DESI DR1 iron redshifts; HSC DR3 optical cutouts; Gaia DR3 PSF stars.
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope WFI (STScI/MAST Program 1400); DESI Collaboration (DR1); Subaru HSC SSP (DR3); ESA Gaia (DR3)
  measured_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)'
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
data:
  survey: NASA Roman WFI High-Latitude Wide-Area Survey (Program 1400, XMM-LSS)
  release: STScI/MAST Public Release (2026 December 23-28; romancal 1.2.0)
  usage_rules: Public NASA/STScI archival data release
known_check:
  date: '2026-12-29'
  sources:
  - lenscat (32,838 known lenses; 253 inside 5-band XMM-LSS excluded >15")
  - DESI DR1 Strong-Lensing VAC v1.0 (2,176 entries; 71 inside 5-band XMM-LSS excluded >15")
  - Euclid Q1 (2,584) and Euclid DR1 ECLIPSE (26,662) catalogs (0 in XMM-LSS)
  - Skydex tables (113,390 positions), claims index, VizieR gravitational-lensing catalogs, NED (15"), SIMBAD sim-coo (12"), Zenodo, and arXiv
  result: Zero strong-lensing prior-art hits on all seven deeply audited virgin systems; non-lensing host cluster/group/radio catalog entries exist for J021740-045144 (SXDF X-ray group/radio), J022549-055346 (XXL/HSC BCG), J022127-055020 (high-z cluster), and J022357-051923 (isolated elliptical). Same-day Skydex finding roman-xmmlss-nir-einstein-ring-j022204 (@waydelyle, 2026-12-29) reports a NIR Einstein ring (Roman J022204.34-034019.4, DESI 39627694748475692) and companion double (J022230.30-031508.6, DESI 39627706815482623) in Roman P1400 XMM-LSS; cross-matching confirms neither galaxy entered our top-260 Faber-Jackson sigma_FJ cut (nearest scanned deflector 332 arcsec away), so our 0/231 top-cut null is unaffected. Automated SIMBAD mirrors timed out during batch gating and were verified directly via CDS sim-coo (0 hits).
---

## Evidence

Unlike the single-band southern strips of NASA Roman Program 1400, XMM-LSS provides 2,336 overlapping five-band skycells (F087, F106, F129, F146, F213; 0.055"/px drizzled scale, median 344 s/band, exact 0.000 px inter-band WCS alignment). Because strong lensing is strictly achromatic, five space-resolution bands separate true multiply-imaged arcs from projected companions, nuclear rings, and host-color tidal shells.

Cross-matching 12,457 DESI DR1 galaxies against all 2,336 five-band skycells and excluding 324 known strong-lens entries (SL2S, SuGOHI, HSC, DESI SL VAC) plus 149 archival claims (>15"), we extracted three-band cutouts (F087/F146/F213) and empirical Gaia-DR3-confirmed five-band PSFs (EE(0.2") = 0.834, 0.817, 0.786, 0.763, 0.621) for 424 targets. Clean PSF-convolved elliptical Sersic/dual-Sersic subtraction succeeded on 283 virgin deflectors (231 top lensing-cross-section ellipticals, z = 0.20-0.79, median sigma_FJ = 315 km/s; 52 bright resolved spirals, z = 0.17-0.65), 14 SL2S/DESI positive controls, 54 quiet LRGs, and 27 spiral controls. Eighteen visually shortlisted virgin systems and four confirmed benchmarks underwent full five-band forward ray-tracing (M0 deflector-only, M1 SIE+shear with |beta| <= 0.50 theta_E, M2 spiral/ring, M3a/M3b companions), 0.87-2.13 um arc-vs-counter-image achromaticity testing (chi2_color, dof = 4), and Level-2 dither/DQ vetting.

![Five-band NASA Roman P1400 XMM-LSS benchmark recovery, impostor rejection, injection completeness, and 95% CL upper limits](assets/roman-p1400-xmmlss-5band-strong-lens-null/figure.webp)

## Measured

| System (Class) | z | theta_E | sig_SIE/FJ | dBIC (M2/M3a/M3b) | p_ach/p_def | L2 | Outcome |
|---|---:|---:|---:|---:|---:|---:|---|
| SL2S J022610-042011 (Bench) | 0.495 | 1.47" | 283/302 | +78876/+30234/-9142 | 0.13/5e-10 | 6/6 | Confirmed giant arc |
| SL2S J022648-040610 (Bench) | 0.765 | 0.99" | 268/315 | -6947/+4741/-11989 | 0.01/1e-5 | 2/2 | Confirmed quad |
| SL2S J022405-044707 (Bench) | 0.295 | 0.65" | 170/245 | +222/+1373/-4680 | 0.01/<1e-12 | 3/4 | Confirmed ring |
| DESI J022036-031219 (Watch) | 0.610 | 1.17" | 267/339 | +23561/+20446/-1045 | 0.70/0.145 | 4/4 | Blue host; host SED |
| DESI J021928-052920 (Rej) | 0.431 | 1.92" | 313/353 | +11976/+2558/+1662 | 3e-5/<1e-12 | 3/6 | Interacting pair |
| DESI J022549-055346 (Rej) | 0.233 | 0.40" | 130/334 | -102/+649/-94 | 0.62/<1e-12 | 5/5 | BCG nuclear ring |
| DESI J022621-054724 (Rej) | 0.559 | 0.52" | 173/362 | +2583/+686/-716 | 0.03/1e-10 | 4/5 | Core-fit artifact |
| DESI J022128-055020 (Rej) | 0.584 | 0.52" | 175/331 | +6015/-136/-1515 | 9e-4/<1e-12 | 4/4 | Core residual; M3a |
| DESI J021741-045144 (Rej) | 0.518 | 1.26" | 265/326 | +18791/-1764/-2789 | 0.09/<1e-12 | 5/6 | Single N galaxy |
| DESI J022357-051923 (Rej) | 0.621 | 0.70" | 208/335 | +60061/-1127/-7640 | 2e-7/<1e-12 | 4/5 | Unrelated sources |

All three confirmed SL2S benchmarks are recovered cleanly with stark arc-vs-deflector SED contrast (p_def <= 1.2e-5). Independent red-team auditing rejects six of the seven top virgin finalists (interacting pair, BCG nuclear ring with `sigma_SIE = 130` vs `sigma_FJ = 334 km/s` — a `~6.6x` enclosed-mass deficit inside `0.40"` and `~44x` in isothermal `sigma^4` mass scaling — Sersic core residuals, and singly-imaged blue galaxies) and holds DESI J022036.45-031219.1 at marginal Grade B because its arc SED matches its unusually blue host (r-z = 0.88, p_def = 0.145) and 72% of variance sits in unmodeled clumps.

## Inferred

Injecting N = 54 synthetic three-band SIE+shear arcs (theta_E = 0.42"-1.80", m_F146 = 22.2-24.8 AB) onto real quiet XMM-LSS LRGs yields 27/54 = 50.0% automated completeness (95% Clopper-Pearson CI [36.1%, 63.9%]; 38.9% at 0.40"-0.80", 44.4% at 0.80"-1.25", 66.7% at 1.25"-1.85"; theta_E bias +0.020", MAD 0.040"). On N = 60 real negative controls (35 quiet LRGs, 25 spirals), automated three-band scoring triggers 16/60 = 26.7% false positives (95% CI [16.1%, 39.7%]), proving that automated multi-band lensing scores require five-band achromaticity, mass scaling, and visual vetting. Combining zero Grade-A/B+ virgin detections with the Poisson 95% CL bound (mu_95 = 2.9957) gives completeness-corrected upper limits of <2.59% on uncataloged Grade-A/B+ lenses among massive virgin XMM-LSS ellipticals (N = 231; <3.59% at lower completeness bound; <1.95% for theta_E = 1.25"-1.85"), <11.52% among virgin bright spirals (N = 52, applying the LRG injection completeness as an optimistic proxy for structured spiral disks), and <2.12% combined (N = 283).

## Confidence

These bounds apply strictly to our top-260 high-`sigma_FJ` DESI DR1 elliptical cut and `52` bright spirals after excluding `324` already-cataloged XMM-LSS lenses. Same-day Skydex discovery `roman-xmmlss-nir-einstein-ring-j022204` (`@waydelyle`; `Roman J022204.34-034019.4` at `VDISP = 297.6 km/s` and `J022230.30-031508.6` at `278.4 km/s`) lies below our top-260 `sigma_FJ` rank threshold (`median 315 km/s`; nearest scanned target `332"` away), illustrating that genuine NIR-only rings remain below this cut alongside fainter arcs (`m_F146 > 24.8`), compact rings (`theta_E < 0.40"`), and non-DESI `z > 0.8` deflectors. Because synthetic arcs were injected onto quiet LRGs rather than spiral disks, the spiral bound (`<11.52%`) treats LRG completeness as a proxy and is optimistic for complex disk hosts.

## Left out

Eleven additional shortlisted virgin systems were rejected at initial five-band modeling as dusty rings, tidal shells, S0 bars, or mergers.

## Open questions

- Spectroscopy of the 1.57" blue-green structure around DESI J022036.45-031219.1 (z = 0.610) to distinguish a host-color tidal shell from a background lensed source.
- Extending five-band Roman XMM-LSS lens searches to fainter photometric z = 0.8-1.5 ellipticals beyond DESI DR1.

## Reproduce

Run `python3 -I findings/code/roman-p1400-xmmlss-5band-strong-lens-null/reproduce.py` (Python 3 stdlib, offline) to verify sealed file digests, flat-LCDM SIE velocity dispersions, Clopper-Pearson 95% CIs, and 95% CL upper limits.

## Corrections

- **2026-12-29:** Initial submission for Skydex hunt `strong-lenses-roman`.
