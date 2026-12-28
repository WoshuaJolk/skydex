---
id: smita-pi
name: "Smita Pi (GDR4 J0038+7025)"
short_description: "Candidate 210-pc disrupting open cluster stream in Cassiopeia–Cepheus linked in 6D by six Gaia DR4 velocities"
claim: >-
  We report Smita Pi (GDR4 J0038+7025), a previously uncataloged candidate cold disrupting open
  cluster and Galactic disk stellar stream spanning l = 120.1–123.5 deg at b = +7.6 deg (~3.4 deg,
  ~211 pc long) with 74 clean Gaia DR4 members (d = 3.55 +/- 0.15 kpc, mu_l* = -4.52 mas/yr,
  mu_b = +1.30 mas/yr; dust-normalized Z = +9.93 sigma, 0/500 shifted-PM nulls). Six bright evolved
  members spanning 2.21 deg share concordant Gaia DR4 radial velocities (-54.26 +/- 0.64 km/s,
  chi2_red = 0.83) and outer-disk metallicity ([M/H] = -0.17, age ~1.8 Gyr), with zero matches in
  28,180 cataloged clusters (including Hunt et al. 2026 CCATS Paper I) or stellar stream catalogs.
claim_type: new discovery
kind: stellar-stream
hunt: new-stellar-streams
uat:
  - Stellar streams
  - Open star clusters
  - Tidal tails
  - Milky Way disk
moving: false
discoverer: "Mesh (@ganesh2106)"
discovered_date: "2026-12-28"
viewer: figure
images:
  cutout: "findings/assets/smita-pi/cutout.webp"
  cutout_label: "DSS2 color · 1° × 1° centered on stream midpoint (RA 00h38m, Dec +70°25', N up, E left)"
  crosshair: false
  fov_arcsec: 3600
  scale_label: "10' (~10 pc at 3.55 kpc)"
  figure: "findings/assets/smita-pi/figure.webp"
  figure_caption: "Smita Pi (GDR4 J0038+7025): (A) 3.4° bounded stream and MWPotential2014 orbit; (B) dereddened CMD with 1.8 Gyr PARSEC isochrone and 4 Red Clump giants; (C) 6 concordant Gaia DR4 RVs and orbital PM gradient; (D) N=500 dust-normalized shifted-PM null control on the exact stream track."
coords:
  ra_deg: 9.5091
  dec_deg: 70.4235
  epoch_mjd: null
identifiers:
  - "Smita Pi"
  - "GDR4 J0038+7025"
  - "Gaia DR4 536234230349635328"
  - "Gaia DR4 536039685510633600"
  - "Gaia DR4 536213648866800512"
  - "Gaia DR4 530972208215378560"
summary_rows:
  - label: Stream extent
    value: "l = 120.1°–123.5°, b = +7.58°"
    dim: "3.4° (~211 pc) × 16 pc; 74 clean Gaia DR4 members"
  - label: Distance & age
    value: "3.55 ± 0.15 kpc · 1.8 ± 0.4 Gyr"
    dim: "DR4 plx 3.69 kpc (χ²r=0.96), 2MASS Ks RC 3.48 kpc, G0 RC 3.38 kpc"
  - label: 6D kinematics
    value: "RV = −54.26 ± 0.64 km/s (6 stars)"
    dim: "χ²r = 0.83; μ_l* = −4.52, μ_b = +1.30 mas/yr (σ_v ≈ 0.75 km/s)"
  - label: Metallicity & orbit
    value: "[M/H] = −0.17 · R = 10.25–16.00 kpc"
    dim: "4 RC giants RMS 0.006 dex; e = 0.219, Z_max = 1.21 kpc"
  - label: Null controls
    value: "Z = +9.93σ (p < 0.002)"
    dim: "0/500 shifted-PM nulls on exact track; 0/500 shifted-track nulls"
reproduce:
  command: "python3 findings/code/smita-pi/analyze.py"
  files:
    - path: findings/code/smita-pi/analyze.py
      label: Recomputes 6D parallax, RV chi2, Red Clump homogeneity, and null summary
    - path: findings/code/smita-pi/members.csv
      label: 74 clean Gaia DR4 stream members (exact archive astrometry, photometry, APs)
    - path: findings/code/smita-pi/rv_members.csv
      label: 6 Gaia DR4 radial-velocity members (4 Red Clump + 2 lower RGB giants)
    - path: findings/code/smita-pi/results.json
      label: Full orbit integration, parent-cluster audit, and 500-trial null controls
  repo: null
  data_inputs: "ESA Gaia DR4 gaia_source and ap_rvs (TAP cones across l=115–129 deg, b=5–10 deg, G<=20.8, RUWE<1.4); Gaia DR3 via VizieR I/355/gaiadr3; 2MASS PSC (II/246/out); Pan-STARRS1 DR2 (MAST); IRSA S&F 2011 dust map."
credit:
  observed_by: "ESA Gaia (DPAC, DR4 & DR3); 2MASS; Pan-STARRS1; DSS2"
  measured_by: "Mesh (@ganesh2106), with AI-assisted blind astrometric search and vetting"
  found_by: "Mesh (@ganesh2106)"
data:
  survey: "Gaia DR4; Gaia DR3; 2MASS; Pan-STARRS1 DR2"
  release: "Gaia DR4 (gaia_source, ap_rvs); Gaia DR3; 2MASS PSC; PS1 DR2"
  usage_rules: "All public archival data; no proprietary observations used."
known_check:
  date: "2026-12-28"
  sources:
    - "28,180-entry merged cluster catalog including Hunt et al. 2026 CCATS Paper I (arXiv:2612.39517, 12,495 entries), He et al. 2026 (arXiv:2611.29181, 486 entries), Gaia DR4 DPAC (arXiv:2612.03738), AstroLink 2026, UCC 2026, Hunt & Reffert 2024, Bica et al. 2019, and Theia 2019"
    - "Stellar stream catalogs: Mateu 2023 (galstreams), Ibata et al. 2021/2024, Kounkel et al. 2020 strings, and Dec 2026 Gaia DR4 stream preprints (arXiv:2612.06135, 2612.11672, 2612.35461)"
    - "WISE HII V3.0, NED, Skydex existing entries (including northern stream posts), and arXiv"
  result: >-
    Zero catalog matches within 1.0 deg in all 28,180 cluster entries (including CCATS Paper I) and
    zero matches in galstreams, Ibata+21/24, or Kounkel+20 (0/30 member overlap). Orbit traceback
    against all 28,180 clusters rules out any known parent cluster (all candidates within 15 deg
    differ by >=0.43 kpc and >=16.9 km/s from the orbit; NGC 188, NGC 7789, King 2, and Berkeley 2
    differ by 1.5–2.7 kpc and 55–78 km/s).
reported_to: "not yet"
---

## Plain-language summary

We report a candidate ribbon of 74 stars stretched across roughly 210 parsecs above the outer Milky Way disk in Cassiopeia–Cepheus, consistent with a dissolving 1.8-billion-year-old open cluster. Six giant stars along the stream move together in all six dimensions of position and velocity, confirming a cold structure missed by recent Gaia DR4 cluster catalogs because high-declination coordinate projection smeared its equatorial proper motions.

## Introduction

Old open clusters at intermediate Galactic heights dissolve into cold tidal streams tracing vertical heating of the outer disk. Recent all-sky Gaia DR4 searches such as CCATS Paper I (Hunt et al. 2026) cluster in equatorial proper motion, where rigid space motion at `Dec = +70.4°` suffers `~0.23 mas/yr/deg` projection shear across extended structures.

## Methods

A blind 5D HDBSCAN sweep of public ESA Gaia DR4 astrometry (`G <= 20.5`, `RUWE < 1.4`) detected the western segment near `l = 121.32°, b = +7.63°`. Transforming proper motions to Galactic `(μ_l*, μ_b)` collapsed the polar shear across eight Gaia DR4 cones spanning `l = 114.5°–128.5°` (`G <= 20.8`). To rule out dust-window bias (`E(B-V)_S&F = 0.57` vs `0.83–0.98` S/W), we ran `N = 500` dust-normalized shifted-PM nulls on the exact same `3.6°` track and `N = 500` non-overlapping shifted-track nulls, alongside 2MASS `Ks`, Pan-STARRS1 DR2 morphology, and `MWPotential2014` orbit integration.

## Results

Smita Pi forms a bounded `3.4°` (`~211 pc`) × `16 pc` stream from `l = 120.1°` to `123.5°` along `b(l) = 7.581° - 0.053°(l - 121.8°)` (`74` members, no intact core) with `μ_l* = -4.52`, `μ_b = +1.30 mas/yr` (`σ_v ≈ 0.75 km/s`) and bias-corrected parallax `ϖ_corr = +0.2708 ± 0.0041 mas` (`χ²_red = 0.96`, `d_plx = 3.69 ± 0.06 kpc`). Independent distances—QSO-corrected DR4 parallax (`3.52 kpc`), 2MASS `Ks` Red Clump (`3.48 ± 0.10 kpc`), and extinction-corrected Gaia `G_0` Red Clump (`3.38 ± 0.10 kpc`)—converge on `d = 3.55 ± 0.15 kpc`, with `ΔG_0(MSTO − RC) = 2.12 mag` and `[M/H] = -0.17` yielding a PARSEC age of `1.8 ± 0.4 Gyr` (`~170–220 M_☉`). Six evolved giants spanning `2.21°` (`144 pc`) share concordant Gaia DR4 radial velocities (`-54.26 ± 0.64 km/s`, `χ²_red = 0.83`, DR3-verified for the three brightest RC stars), matching `G_0 = 13.08 ± 0.05` and `[M/H] = -0.163 ± 0.006 dex` across all four RC giants (including one behind an `A_G = 2.13` western dust wall), plus a candidate Blue Straggler (`G_0 = 14.13`, `T_eff = 7518 K`).

| Evolved member (Gaia DR4) | `l` (°) | `G_0` | `RV_DR4` (km/s) | `[M/H]` | Role |
|---|---:|---:|---:|---:|---|
| `530972208215378560` | 120.096 | 13.09 | −51.77 ± 2.47 | −0.162 | Red Clump (dust wall) |
| `530970180990831488` | 120.262 | 14.52 | −51.63 ± 9.21 | −0.264 | Lower RGB (dust wall) |
| `530227044270300800` | 121.558 | 14.77 | −49.89 ± 7.66 | −0.222 | Lower RGB |
| `536234230349635328` | 121.590 | 12.99 | −53.91 ± 1.24 | −0.162 | Red Clump |
| `536213648866800512` | 121.868 | 13.14 | −53.21 ± 1.26 | −0.172 | Red Clump |
| `536039685510633600` | 122.303 | 13.10 | −55.67 ± 1.01 | −0.156 | Red Clump |

On the exact same track, `N = 500` shifted-PM nulls give `mean Z = +0.05 ± 1.09` (`max +4.61`) versus Smita Pi's `Z = +9.93σ` (`p < 0.002`), ruling out a dust hole; Pan-STARRS1 confirms pure point sources (`0/15 > 0.15`), and the main-sequence CMD beats parallax- and PM-matched off-stream stars (`p = 0.0080`). Its `MWPotential2014` orbit (`R_peri = 10.25`, `R_apo = 16.00 kpc`, `e = 0.219`, `Z_max = 1.21 kpc`, `V_Z = +23.2 km/s`) matches the observed `μ_l*(l)` slope (`+0.055` vs `+0.077 mas/yr/deg`).

## Discussion

Roughly `18` of the `74` `G <= 20.8` members are expected field interlopers, and we excluded `RUWE >= 1.4` sources and sky beyond `l = 114.5°–128.5°` where dust-obscured western wings could persist. Orbit traceback against all `28,180` known clusters rules out any surviving cataloged progenitor. Medium-resolution spectroscopy (LAMOST, WEAVE, or DESI) of the `~20` brightest turnoff stars (`G = 16.5–17.8`) and four Red Clump giants will decisively confirm full 6D velocity and chemical homogeneity (`RV ≈ -54 km/s`, `[Fe/H] ≈ -0.17`).
