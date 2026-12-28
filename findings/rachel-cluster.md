---
id: rachel-cluster
name: "Rachel (GDR4 J0432+5435)"
short_description: "Candidate ultra-compact reddened open cluster 0.64 deg from Kim (GDR4 J0433+5513) behind a cold dust clump at 3.8 kpc"
claim: >-
  We report Rachel (GDR4 J0432+5435), a previously uncataloged candidate ultra-compact reddened
  outer-disk open cluster behind Planck cold clump PGCC G151.47+4.40 (l = 151.463 deg, b = +4.451
  deg, r50 = 0.76', 15 core Gaia DR4 members within 1.5' at plx_corr = +0.2614 +/- 0.0167 mas,
  d = 3.83 +/- 0.24 kpc, chi2_red = 1.09). Its core exhibits a 13x proper-motion density spike
  (8-offset PM ring Z = +6.22 sigma, 200x velocity-shuffle Z = +5.57 sigma), a tight reddened B/A
  main sequence (core MS p = 0.0040) paired with a heavily reddened Red Clump giant (G = 16.97,
  A_G = 2.97, RV = -7.4 +/- 7.4 km/s), and lies 0.64 deg southeast of potential sibling Kim
  (GDR4 J0433+5513).
claim_type: new discovery
kind: open-cluster-candidate
uat:
  - Open star clusters
  - Star clusters
  - Milky Way disk
moving: false
discoverer: "Mesh (@ganesh2106)"
discovered_date: "2026-12-28"
viewer: figure
images:
  cutout: "findings/assets/rachel-cluster/cutout.webp"
  cutout_label: "Pan-STARRS1 RGB (z/g) · 2.1' × 2.1' centered on Rachel (RA 04h32m26s, Dec +54°34'53\", N up, E left)"
  fov_arcsec: 126
  scale_label: "30\" (~0.55 pc at 3.83 kpc)"
  figure: "findings/assets/rachel-cluster/figure.webp"
  figure_caption: "Rachel (GDR4 J0432+5435): (A) Gaia DR4 vector-point diagram of 15 core members vs local field; (B) Gaia DR4 CMD showing the tight B/A main sequence (p=0.0080 vs kin-bg) and reddened RC giant; (C) 13x cluster-PM radial profile vs flat non-PM field; (D) parallax coherence (15.7 sigma, chi2_red=1.09) and adversarial control scorecard."
coords:
  ra_deg: 68.10682
  dec_deg: 54.58134
  epoch_mjd: null
identifiers:
  - "Rachel (GDR4 J0432+5435)"
  - "GDR4 J0432+5435"
  - "Gaia DR4 273978785609794560"
  - "Gaia DR4 273978819969529600"
summary_rows:
  - label: Position & size
    value: "l = 151.463°, b = +4.451° · r50 = 0.76'"
    dim: "15 core Gaia DR4 members (r <= 1.5'); 13x core PM overdensity"
  - label: Distance & extinction
    value: "d = 3.83 ± 0.24 kpc · A_V ≈ 3.40 mag"
    dim: "ϖ_corr = +0.2614 ± 0.0167 mas (15.7σ, χ²r = 1.09); behind PGCC G151.47+4.40"
  - label: Kinematics & RV
    value: "μ = (+0.28, −0.47) mas/yr · σ_v = 1.48 km/s"
    dim: "Reddened RC giant RV = −7.4 ± 7.4 km/s (A_G = 2.97, log g = 2.40)"
  - label: Core CMD & 2MASS
    value: "MS p = 0.0040 · 2MASS Ks<16 +2.22σ"
    dim: "p = 0.0080 vs kin-matched field; Δ(J−Ks) = −0.21 mag; PS1 0/18 extended"
  - label: Sibling pair check
    value: "0.64° (~45 pc) SE of Kim (GDR4 J0433+5513)"
    dim: "Δμ = 0.14 mas/yr (~2.7 km/s); matching distance, reddening, and ~200–350 Myr age"
reproduce:
  command: "python3 findings/code/rachel-cluster/analyze.py"
  files:
    - path: findings/code/rachel-cluster/analyze.py
      label: Recomputes core astrometry, parallax chi2, RC giant RV, and control summary
    - path: findings/code/rachel-cluster/members.csv
      label: 15 core Gaia DR4 members (r <= 1.5', dPM <= 0.25, G <= 20.8; exact archive values)
    - path: findings/code/rachel-cluster/results.json
      label: Full radial profile, 8-offset PM ring, 200-trial nulls, and PS1/2MASS summary
  repo: null
  data_inputs: "ESA Gaia DR4 gaia_source (r=6' cone to G<=21.0 plus 2x2 deg tile l=150–152, b=+4–+6); Pan-STARRS1 DR2 (MAST); 2MASS PSC (II/246/out); AllWISE (II/328/allwise); IRSA S&F 2011 dust map."
credit:
  observed_by: "ESA Gaia (DPAC, DR4); Pan-STARRS1; 2MASS; AllWISE"
  measured_by: "Mesh (@ganesh2106), with AI-assisted blind astrometric search and vetting"
  found_by: "Mesh (@ganesh2106)"
data:
  survey: "Gaia DR4; Pan-STARRS1 DR2; 2MASS; AllWISE"
  release: "Gaia DR4 (gaia_source); PS1 DR2; 2MASS PSC; AllWISE"
  usage_rules: "All public archival data; no proprietary observations used."
known_check:
  date: "2026-12-28"
  sources:
    - "28,180-entry merged cluster catalog including Hunt et al. 2026 CCATS Paper I (arXiv:2612.39517, 12,495 entries), He et al. 2026 (arXiv:2611.29181, 486 entries), Gaia DR4 DPAC, AstroLink 2026, UCC 2026, Hunt & Reffert 2024, Bica et al. 2019, and Theia 2019"
    - "VizieR cluster/embedded-cluster sweep (Bica19, He22a/b, Qin23, Camargo15/16, FSR07, Koposov08, Kronberger, Solin12, Majaess13, WISE HII V3.0), Tycho-2, AAVSO VSX, NED, and arXiv"
  result: >-
    Zero catalog matches within 35.3' across all 28,180 cluster entries (nearest entries are
    Juchert_J0430.6+5402 at 35.3', dPM = 0.59 mas/yr and camargo849 at 35.8', dPM = 0.11 mas/yr)
    and zero hits in Bica+19, He+22/26, WISE HII V3.0, NED, or arXiv.
reported_to: "not yet"
---

## Plain-language summary

We report a candidate ultra-compact open star cluster less than two arcminutes across, tucked behind a dense cold dust cloud roughly 12,500 light-years away in Camelopardalis. It sits just 0.64 degrees from our companion candidate cluster Kim (`GDR4 J0433+5513`) at nearly the same distance, motion, and extinction, making the pair a promising outer-disk sibling cluster system missed by recent Gaia DR4 catalogs.

## Introduction

Small (`r50 < 1'`), heavily reddened (`A_V > 3 mag`) open clusters beyond `3.5 kpc` frequently fall below automated all-sky cluster detection thresholds when foreground extinction pushes their faint main sequences near Gaia's `G ~ 20` limit. Rachel (`GDR4 J0432+5435`) was discovered in a blind Gaia DR4 outer-disk search only `0.64°` southeast of Kim (`GDR4 J0433+5513`).

## Methods

Following initial 5D HDBSCAN detection (`18` members at `G <= 20.5`), we queried Gaia DR4 down to `G <= 21.0` within `r = 6'`, cross-matched Pan-STARRS1 DR2 (`i <= 22.8`), 2MASS `JHKs`, AllWISE, and IRSA S&F 2011 dust maps, and ran radial dust-hole diagnostics (`dPM > 1.5` field density), eight `0.6 mas/yr` offset-PM controls inside the exact same `r <= 2.0'` aperture, and `N = 200` velocity-shuffled and shifted-aperture tile nulls.

## Results

Rachel appears as a distinct compact stellar concentration in both 2.1' Pan-STARRS1 RGB and 6' 2MASS `JHKs` cutouts, containing `15` clean Gaia DR4 core members (`r <= 1.5'`, `dPM <= 0.25 mas/yr`; `r50 = 0.76'`; `29.6%` of all stars within `r < 0.75'`, a `13x` core PM overdensity). Core kinematics and parallax are highly coherent: `μ_α* = +0.278 ± 0.010 mas/yr`, `μ_δ = -0.466 ± 0.009 mas/yr` (`μ_δ χ²_red = 1.47`, `2D σ_v = 1.48 km/s`), and `ϖ_corr = +0.2614 ± 0.0167 mas` (`15.7σ`, `χ²_red = 1.09`, `σ_int = 0.000 mas`, `d = 3.83 ± 0.24 kpc`, `R_GC = 11.6 kpc`, `Z = +297 pc`).

| Property | Rachel (`GDR4 J0432+5435`) | Sibling Kim (`GDR4 J0433+5513`) |
|---|---|---|
| Galactic `(l, b)` | `151.463°, +4.451°` | `151.064°, +4.956°` |
| Core radius `r50` & `N_core` | `0.76'` (`15` stars) | `1.25'` (`19` stars) |
| Proper motion `(μ_α*, μ_δ)` | `(+0.278, −0.466)` mas/yr | `(+0.345, −0.336)` mas/yr |
| Distance `d_plx` | `3.83 ± 0.24 kpc` | `4.23 ± 0.09 kpc` |
| Extinction `E(B-V)_S&F` | `1.098 mag` (`PGCC G151.47+4.40`) | `1.044 mag` (`PGCC G151.08+4.92`) |

Non-PM stars inside `r <= 2.0'` show zero dust hole (`ratio = 0.970x`), while the 8-offset PM ring gives `+6.22σ` on Rachel versus `[-1.43, +1.06]σ` on all eight controls (`200x` velocity-shuffle `Z = +5.57σ`; shifted-aperture `Z = +4.91σ`). Excluding one heavily reddened Red Clump giant (`273978785609794560`, `G = 16.97`, `BP-RP = 2.62`, `Ks = 12.54`, `A_G = 2.97`, `log g = 2.40`, `RV = -7.4 ± 7.4 km/s`), the `14` core main-sequence stars (`T_eff` up to `11,700 K`, ~`200–400 Myr`) form a razor-sharp sequence (`w = 0.047`, `p = 0.0040` vs field, `p = 0.0080` vs kinematically matched stars). Pan-STARRS1 confirms pure point sources (`median i_PSF - i_Kron = -0.085`, `0/18 > 0.15`), and 2MASS `Ks < 16` confirms a `+2.22σ` near-infrared excess (`49` vs `35.5`, `Δ(J-Ks) = -0.21 mag` bluer than field).

## Discussion

Because `A_V ≈ 3.4 mag` foreground dust from `PGCC G151.47+4.40` extinguishes lower-mass dwarfs below Pan-STARRS1's `i = 22.8` limit (yielding a flat `+0.31σ` faint optical count at `i = 20–22.8`), near-infrared imaging (`JHKs` down to `Ks ~ 19`) and multi-star spectroscopy are required to probe the lower main sequence and test full 6D velocity coherence. The initial 18-star HDBSCAN list had optical `cmd_p = 0.130` solely because the single `A_G = 2.97` Red Clump giant sits `+1.2 mag` redder than the B/A turnoff; measuring radial velocities for the five brightest core stars (`G = 15.9–17.9`) will decisively confirm Rachel and test a shared origin with Kim (`GDR4 J0433+5513`).
