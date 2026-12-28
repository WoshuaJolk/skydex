---
id: kim-cluster
name: "Kim (GDR4 J0433+5513)"
short_description: "Candidate compact reddened outer-disk open cluster hosting twin yellow supergiants at 4.2 kpc in Camelopardalis"
claim: >-
  We report Kim (GDR4 J0433+5513), a previously uncataloged candidate compact outer-disk open
  cluster behind Planck cold clump PGCC G151.08+4.92 (l = 151.064 deg, b = +4.956 deg, r50 = 1.25',
  19 core Gaia DR4 members within 1.5' at plx_corr = +0.2365 +/- 0.0053 mas, d = 4.23 +/- 0.09 kpc,
  chi2_red = 0.79). Two luminous yellow supergiants 25" apart in the core share concordant Gaia DR4
  and DR3 radial velocities (-11.71 +/- 0.38 and -12.50 +/- 0.48 km/s), 2MASS Ks magnitudes (9.240
  and 9.249), and spectroscopic gravities (log g = 2.41 and 2.56) above a tight reddened blue main
  sequence (core MS CMD p = 0.0020; 8-offset PM ring Z = +10.54 sigma).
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
  cutout: "findings/assets/kim-cluster/cutout.webp"
  cutout_label: "Pan-STARRS1 RGB (z/g) · 2.1' × 2.1' centered on Kim (RA 04h33m07s, Dec +55°12'55\", N up, E left)"
  fov_arcsec: 126
  scale_label: "30\" (~0.6 pc at 4.23 kpc)"
  figure: "findings/assets/kim-cluster/figure.webp"
  figure_caption: "Kim (GDR4 J0433+5513): (A) Gaia DR4 vector-point diagram of 19 core members vs local field; (B) Gaia DR4 CMD showing the twin yellow supergiants and reddened young main sequence (p=0.0020); (C) 23x cluster-PM core radial profile vs flat non-PM field; (D) parallax coherence (44.3 sigma, chi2_red=0.79) and adversarial control scorecard."
coords:
  ra_deg: 68.28039
  dec_deg: 55.21534
  epoch_mjd: null
identifiers:
  - "Kim (GDR4 J0433+5513)"
  - "GDR4 J0433+5513"
  - "Gaia DR4 277032404276362624"
  - "Gaia DR4 277032404276365440"
summary_rows:
  - label: Position & size
    value: "l = 151.064°, b = +4.956° · r50 = 1.25'"
    dim: "19 core Gaia DR4 members (r <= 1.5'); 23x core PM overdensity"
  - label: Distance & extinction
    value: "d = 4.23 ± 0.09 kpc · A_V ≈ 3.24 mag"
    dim: "ϖ_corr = +0.2365 ± 0.0053 mas (44.3σ, χ²r = 0.79); behind PGCC G151.08+4.92"
  - label: Twin supergiant RVs
    value: "−11.71 ± 0.38 & −12.50 ± 0.48 km/s"
    dim: "ΔRV = 0.79 km/s (1.29σ); Ks = 9.240 & 9.249; DR3 verified"
  - label: Core CMD & PS1
    value: "MS p = 0.0020 · PS1 r<=1' +3.59σ"
    dim: "−0.58 mag bluer than field in BP−RP (−0.33 in J−Ks); 0/21 extended"
  - label: Null controls
    value: "8-PM ring +10.54σ · Vel-shuf +7.80σ"
    dim: "8 offset PM controls [−0.51, +2.13]σ; non-PM ratio 0.83x (no dust hole)"
reproduce:
  command: "python3 findings/code/kim-cluster/analyze.py"
  files:
    - path: findings/code/kim-cluster/analyze.py
      label: Recomputes core astrometry, parallax chi2, supergiant RVs, and control summary
    - path: findings/code/kim-cluster/members.csv
      label: 19 core Gaia DR4 members (r <= 1.5', dPM <= 0.25, G <= 20.8; exact archive values)
    - path: findings/code/kim-cluster/results.json
      label: Full radial profile, 8-offset PM ring, 200-trial nulls, PS1/2MASS, and ap_rvs summary
  repo: null
  data_inputs: "ESA Gaia DR4 gaia_source and ap_rvs (r=6' cone to G<=21.0 plus 2x2 deg tile l=150–152, b=+4–+6); Gaia DR3 via VizieR I/355/gaiadr3; Pan-STARRS1 DR2 (MAST); 2MASS PSC (II/246/out); AllWISE (II/328/allwise); IRSA S&F 2011 dust map."
credit:
  observed_by: "ESA Gaia (DPAC, DR4 & DR3); Pan-STARRS1; 2MASS; AllWISE"
  measured_by: "Mesh (@ganesh2106), with AI-assisted blind astrometric search and vetting"
  found_by: "Mesh (@ganesh2106)"
data:
  survey: "Gaia DR4; Gaia DR3; Pan-STARRS1 DR2; 2MASS; AllWISE"
  release: "Gaia DR4 (gaia_source, ap_rvs); Gaia DR3; PS1 DR2; 2MASS PSC; AllWISE"
  usage_rules: "All public archival data; no proprietary observations used."
known_check:
  date: "2026-12-28"
  sources:
    - "28,180-entry merged cluster catalog including Hunt et al. 2026 CCATS Paper I (arXiv:2612.39517, 12,495 entries), He et al. 2026 (arXiv:2611.29181, 486 entries), Gaia DR4 DPAC, AstroLink 2026, UCC 2026, Hunt & Reffert 2024, Bica et al. 2019, and Theia 2019"
    - "VizieR cluster/embedded-cluster sweep (Bica19, He22a/b, Qin23, Camargo15/16, FSR07, Koposov08, Kronberger, Solin12, Majaess13, WISE HII V3.0), Tycho-2, AAVSO VSX, NED, and arXiv"
  result: >-
    Zero catalog matches within 31.8' across all 28,180 cluster entries (nearest CCATS2026 entry is
    Theia_1086 at 35.6', dPM = 4.2 mas/yr; nearest kinematically similar UCC2026 entry is CWNU 4800
    at 34.8', dPM = 0.26 mas/yr) and zero hits in Bica+19, He+22/26, WISE HII V3.0, NED, or arXiv.
reported_to: "not yet"
---

## Plain-language summary

We report a candidate compact open star cluster about 14,000 light-years away in the outer Milky Way disk, hidden behind a cold interstellar dust cloud in Camelopardalis. Two luminous yellow supergiants sitting just 25 arcseconds apart at the cluster center share nearly identical speeds, distances, and infrared brightnesses above a crisp grouping of young blue stars that went uncataloged in recent Gaia DR4 cluster sweeps.

## Introduction

Reddened compact open clusters (`r50 ~ 1'`, `A_V > 3 mag`) in the outer Galactic disk remain systematically incomplete even in all-sky Gaia DR4 searches because dust extinction pushes their main sequences close to `G = 19–21` and differential reddening broadens optical color–magnitude diagrams. Kim (`GDR4 J0433+5513`) was spotted during a blind Gaia DR4 outer-disk sweep and recovered when differential reddening was accounted for in the cluster core.

## Methods

We searched Gaia DR4 astrometry (`G <= 20.5`, `RUWE < 1.4`) using multi-scale 5D HDBSCAN and followed up Kim with a deeper `r = 6'` Gaia DR4 query to `G <= 21.0`, Gaia DR4 `ap_rvs` spectroscopy, Gaia DR3 verification, Pan-STARRS1 DR2 photometry (`i <= 22.8`), 2MASS `JHKs`, AllWISE, and IRSA S&F 2011 dust maps. To rule out a dust-window artifact, we compared the radial density profile of cluster-PM stars (`dPM <= 0.30`) against non-cluster-PM stars (`dPM > 1.5`), evaluated eight offset-PM control cells `0.6 mas/yr` away inside the exact same `r <= 2.5'` aperture, and ran `N = 200` velocity-shuffled and `N = 200` shifted-aperture tile nulls.

## Results

Inside `r <= 1.5'` (`dPM <= 0.25 mas/yr`), Kim contains `19` clean Gaia DR4 members (`r50 = 1.25'`; `45.8%` of all Gaia stars within `r < 0.75'`, a `23x` core PM overdensity) with `μ_α* = +0.345 ± 0.003 mas/yr`, `μ_δ = -0.336 ± 0.003 mas/yr` (`2D σ_v = 1.19 km/s`), and bias-corrected parallax `ϖ_corr = +0.2365 ± 0.0053 mas` (`44.3σ`, `χ²_red = 0.79`, `d = 4.23 ± 0.09 kpc`, `R_GC = 12.0 kpc`, `Z = +365 pc`). Two luminous yellow core giants `25"` apart share concordant Gaia DR4 radial velocities (`ΔRV = 0.79 km/s = 1.29σ`, independently confirmed in Gaia DR3), 2MASS brightnesses (`M_Ks ≈ -4.1`), and `ap_rvs` spectroscopic parameters consistent with `~150–250 Myr` blue-loop supergiants:

| Core yellow giant (Gaia DR4) | `r` (') | `G` | `Ks` | `J−Ks` | `ϖ_corr` (mas) | `RV_DR4` (km/s) | `T_eff,spec` | `log g_spec` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `277032404276362624` | 0.69 | 12.53 | 9.240 | 0.797 | +0.231 ± 0.007 | −11.71 ± 0.38 | 5288 K | 2.41 |
| `277032404276365440` | 0.28 | 12.71 | 9.249 | 0.807 | +0.240 ± 0.008 | −12.50 ± 0.48 | 5418 K | 2.56 |

Behind Planck cold clump `PGCC G151.08+4.92` (`E(B-V)_S&F = 1.044`, `A_G = 1.8–2.7`), non-PM field stars show zero dust hole (`ratio = 0.83x`), while the 8-offset PM ring yields `+10.54σ` on Kim versus `[-0.51, +2.13]σ` on all controls (`200x` velocity-shuffle `Z = +7.80σ`; shifted-aperture `Z = +5.87σ`). Excluding the two red supergiants and outer field stars, the `16` core main-sequence stars (`G >= 15.5`) form a tight blue sequence (`w = 0.057`, `p = 0.0020` vs both field and kinematically matched stars; `-0.58 mag` bluer in `BP-RP` and `-0.33 mag` bluer in `J-Ks`). Pan-STARRS1 confirms pure point sources (`median i_PSF - i_Kron = -0.084`, `0/21 > 0.15`) and a `+3.59σ` core excess (`70` vs `45.6` within `r <= 1.0'`, `i <= 22.8`).

## Discussion

This outer-disk open cluster candidate (`Kim (GDR4 J0433+5513)`) is completely distinct from the distant Milky Way halo star clusters Kim 1, Kim 2, and Kim 3. Notably, Kim lies only `0.64°` (`~45 pc` projected) northwest of sibling candidate Rachel (`GDR4 J0432+5435`) at compatible distance (`4.2` vs `3.8 kpc`), proper motion (`Δμ = 0.14 mas/yr`), radial velocity, and reddening, suggesting a possible outer-disk binary or sibling cluster pair. The initial extended 29-star HDBSCAN list had higher optical CMD scatter (`p = 0.183`) due to differential extinction and the two bright supergiants; radial velocities of `5–10` core turnoff stars (`G = 15.9–18.5`) will decisively confirm full 6D membership and test whether Kim and Rachel formed together.
