---
id: roman-p1400-pgc073798-bipolar-tidal-shells
name: "PGC 073798: Uncataloged Bipolar Type-I Tidal Shells in NASA Roman Program 1400 (F129)"
short_description: "Bipolar tidal shells (11.8 & 7.2 kpc) around PGC 073798 (z=0.031) in Roman F129 imaging, confirmed on 3 WFI SCAs."
claim: "Independent 1-Sersic and 2-Sersic modeling of Dec 28 NASA Roman Program 1400 HLWAS-South F129 imaging (0.055\"/px) reveals an uncataloged bipolar Type-I concentric tidal shell system around the nearby S0-a galaxy PGC 073798 (z = 0.0311, 136 Mpc): a northern outer shell at 18.9\" (11.8 kpc, conservative unmasked 2-Sersic mu_F129 = 24.83 mag arcsec^-2, shell-masked peak ~23.8 mag arcsec^-2, 36.3 sigma caustic drop, 3/3 clean L2 dithers across WFI04/05/06) and a southern counter-shell at 11.5\" (7.2 kpc, unmasked 2-Sersic mu_F129 = 24.02, shell-masked peak ~22.6 matching clean L2 dithers at 22.58-22.59, 51.4 sigma drop, 2/2 clean L2 dithers across WFI04/05), alongside empirical Moran's I commissioning calibration across 76 nearby SGA-2020/DESI hosts."
claim_type: candidate
kind: tidal-feature-candidate
moving: false
hunt: extragalactic-tidal-features
ra: 18.019386
dec: -33.804381
uat:
- Tidal tails
- Galaxy mergers
- Low surface brightness galaxies
- Lenticular galaxies
- Galaxy stellar halos
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-29'
reported_to: not yet
viewer: figure
images:
  figure: findings/assets/roman-p1400-pgc073798-bipolar-tidal-shells/figure.webp
  figure_caption: "PGC 073798 bipolar Type-I tidal shells in Legacy DR10, Roman F129, 2-Sersic residuals, radial profile, and multi-SCA L2 dithers."
summary_rows:
- label: Bipolar shells (F129)
  value: 11.8 kpc N (36.3σ) + 7.2 kpc S (51.4σ)
  dim: Unmasked 2-Sersic mu_F129 = 24.83 / 24.02 (shell-masked peak ~23.8 / ~22.6)
- label: L2 dither & sky audit
  value: 3/3 N & 2/2 clean S dithers (WFI04/05/06)
  dim: 76 hosts scanned; Moran's I = 0.219 proves L2 verification is mandatory
reproduce:
  command: python3 findings/code/roman-p1400-pgc073798-bipolar-tidal-shells/reproduce.py
  files:
  - path: findings/code/roman-p1400-pgc073798-bipolar-tidal-shells/reproduce.py
    label: Pure-stdlib offline verifier checking sealed SHA-256 digests, AB SB zero point, physical radii, L2 detector diversity, and exact Clopper-Pearson 95% CIs
  - path: findings/code/roman-p1400-pgc073798-bipolar-tidal-shells/pgc073798_shells_and_l2.csv
    label: Frozen 2-Sersic photometry, caustic drop significances, and constituent L2 dither verification summary for both shells
  - path: findings/code/roman-p1400-pgc073798-bipolar-tidal-shells/calibration_summary.json
    label: Sealed calibration summary covering 76 nearby hosts, Moran's I sky-isotropy audit, N=40 shell injections, and N=64 sign-flip null FPR
  data_inputs: STScI/MAST Public NASA Roman WFI Program 1400 Level-2 and Level-3 F129/F158 imaging (romancal 1.2.0, roman_0105.pmap); SGA-2020; Legacy Survey DR10 grz cutouts.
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
  - NED TAP (15" and 30" cones around host and both shells)
  - VizieR 13 catalogs (Arp-Madore VII/170, Bilek+2020 shells, MATLAS, SMUDGes, DES LSB, HyperLEDA, SGA-2020, 2MASX, RC3, DES DR2, LS DR8)
  - Local claims index, Skydex tables, arXiv full text, and Zenodo
  - SIMBAD TAP (globally offline across CDS/Harvard mirrors during check; pending re-verification when restored)
  result: Zero prior shell, tidal, Arp-Madore, or literature merger reports for PGC 073798 (previously noted only as a normal S0-a galaxy and host of optical transient AT 2022bz). Note that SIMBAD TAP was globally unreachable during verification and should be re-checked prior to archival publication.
---

## Evidence

We searched 76 nearby Siena Galaxy Atlas (SGA-2020) and DESI DR1 galaxies (`z < 0.035`, `D < 150 Mpc`) across newly released NASA Roman Program 1400 `HLWAS-South-F158` (`64` hosts, median `3 sigma` `10" x 10"` depth `26.94 mag arcsec^-2`) and `HLWAS-South-F129` (`12` hosts, median `26.50 mag arcsec^-2`) Level-3 mosaics (`0.055"/px`, `romancal 1.2.0`). Measuring global Moran's I spatial autocorrelation on `1.76"` masked outer sky superpixels revealed pervasive commissioning sky structure (`median I = 0.282` before plane subtraction, `0.219` after 2D plane fitting, `0.176` even on uniform-weight intra-SCA plateaus), driving an `84.4%` (`54/64`) raw sign-flip false-positive rate in naive coadd thresholding. Independent constituent Level-2 (`_cal.asdf`) dither verification and 2D Sersic modeling are therefore mandatory for every Roman low-surface-brightness claim.

Applying independent 1-Sersic and 2-Sersic host subtraction (eliminating radial-median ringing) plus 3-SCA Level-2 dither vetting uncovers an uncataloged bipolar Type-I concentric tidal shell system around the `z = 0.0311` (`136 Mpc`, `M_r = -20.92`) S0-a galaxy **PGC 073798**, observed on 2026 December 28 in `F129`.

![Bipolar Type-I tidal shells around PGC 073798 in Dec 28 NASA Roman Program 1400 F129 imaging](assets/roman-p1400-pgc073798-bipolar-tidal-shells/figure.webp)

## Measured

| Component | RA, Dec (deg) | Radius | Arc Span | mu_F129 (unmasked / masked 2S) | Caustic Drop (1S / 2S) | DR10 g-r | Clean L2 Dithers |
|---|---|---:|---:|---:|---:|---:|---|
| North Outer Shell | 18.021831, -33.799530 | 18.9" (11.8 kpc) | 81 deg | 24.83 / ~23.8 mag arcsec^-2 | 25.9 / 36.3 sigma | 0.86 | 3/3 (WFI04/05/06; 31.7-34.2 sigma) |
| South Counter-Shell | 18.020208, -33.807507 | 11.5" (7.2 kpc) | 112 deg | 24.02 / ~22.6 mag arcsec^-2 | 53.2 / 51.4 sigma | 0.79 | 2/2 clean (WFI04/05; 66.3-69.5 sigma) |

In the conservative unmasked-shell 2-Sersic L3 fit (where the outer Sersic component partially absorbs ~50-70% of shell flux), the median residual surface brightness is `24.83 mag arcsec^-2` (`0.0181 MJy/sr`) for the North shell and `24.02 mag arcsec^-2` (`0.0381 MJy/sr`) for the South counter-shell. Masking the shell sectors prior to the 2-Sersic host fit (panels c and d) eliminates this `1.0-1.4 mag` oversubtraction and recovers peak caustic intensities of `~0.048 MJy/sr` (`~23.8 mag arcsec^-2`, matching L2 dithers at `23.62-23.76`) in the North and `~0.144 MJy/sr` (`~22.6 mag arcsec^-2`, matching clean L2 dithers at `22.58-22.59`) in the South.

The northern shell lies `15.4"` from the nearest chip gap (`2.87"` from a minor low-weight seam, `w/w_med = 0.69-2.55` across the shell footprint) and appears identically across three shifted detectors (`WFI05 (135,3145)`, `WFI06 (970,3795)`, `WFI04 (2429,1088)` with `< 2.1%` bad DQ pixels). For the southern counter-shell, `WFI06` falls at detector edge `y = 4072/4088`, introducing a coadd weight step `1.8"` south of the shell crest; however, measuring strictly outside the weight seam gives an identical unmasked surface brightness (`24.017` vs `24.021 mag arcsec^-2`), and both clean dithers (`WFI05 (111,3417)` and `WFI04 (2404,1357)`, `< 1.9%` bad DQ) independently confirm identical shell-masked 2-Sersic light (`mu = 22.58-22.59`, `66.3-69.5 sigma`).

## Inferred

Injecting `N = 40` synthetic concentric sharp-edged shells (`R = 16"-34"`, `span = 50-95 deg`) onto 16 quiet real Roman hosts yields `60.0%` completeness (`6/10`, 95% Clopper-Pearson CI `[26.2%, 87.8%]`) in both `23.5-24.5` and `24.5-25.5 mag arcsec^-2`, `30.0%` (`3/10`, `[6.7%, 65.3%]`) in `25.5-26.5`, and `0%` fainter than `26.5` (`50%` limit `~25.4 mag arcsec^-2`). The interleaved alternating radii (`7.2` and `11.8 kpc`, aligned along the host major axis) and red stellar colors (`g - r = 0.79-0.86`, matching an evolved stellar population) are hallmarks of a radial minor merger (`Type-I` shell galaxy).

## Confidence

High confidence in the physical reality of both shells (`> 36 sigma` independent 2-Sersic caustic drops and multi-SCA Level-2 repeatability). Two caveats apply: (1) SIMBAD TAP mirrors were offline during automated prior-art verification (NED, 13 VizieR catalogs, arXiv, Zenodo, and local claims all returned zero prior shell reports); (2) single-band Roman `F129` imaging cannot yet resolve individual shell red-giant stars at `136 Mpc`.

## Left out

Three initially shortlisted hosts from the same 76-galaxy scan were excluded after independent audit: `ESO 352-016` (internal barred resonance ring at `r = 8.6"` inside the bright optical disk, zero outer shell beyond `15"`), `PGC 175226` (symmetric grand-design barred spiral arms), and the northwest companion of `PGC 895838` (already-cataloged spiral `2MASX J02185902-1636595` with zero decoupled outer tidal loop).

## Open questions

- Deeper multi-band Roman HLWAS passes (`F158`/`F213`) to measure shell color gradients and search for fainter outer caustics beyond `25 kpc`.
- Integral-field spectroscopy of PGC 073798 to constrain the progenitor mass ratio and merger epoch.

## Reproduce

Run `python3 -I findings/code/roman-p1400-pgc073798-bipolar-tidal-shells/reproduce.py` (Python 3 stdlib, offline) to verify sealed file checksums, the `MJy/sr` AB surface-brightness zero point, shell physical separations, 3-SCA Level-2 detector diversity, and exact Clopper-Pearson 95% confidence intervals.

## Corrections

- **2026-12-29:** Initial submission for Skydex hunt `extragalactic-tidal-features`.
