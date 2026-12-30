---
id: aruna-cluster
name: "Aruna (GDR4 J0534+3837)"
short_description: "Candidate compact reddened young open cluster 14,000 light-years away in the outer Auriga disk"
claim: >-
  We report Aruna (GDR4 J0534+3837), a candidate previously uncataloged compact reddened young
  (30-100 Myr) open cluster behind Planck cold clump PGCC G170.58+3.22 (l = 170.544 deg,
  b = +3.161 deg, r50 = 0.76'). Excluding one 2.288" neighbor-blended star (Gaia DR4
  190499292980339584) leaves 14 spotless Gaia DR4 members inside r <= 2.0' (12 in r <= 1.5') at
  plx_corr = +0.2330 +/- 0.0139 mas (16.8 sigma, chi2_red = 0.64, d = 4.29 +/- 0.26 kpc,
  R_GC = 12.42 kpc, Z = +268 pc), surviving a x41,800 look-elsewhere penalty (Z_raw = +6.26 sigma,
  p_LEE = 8.1e-6 at r = 1.5'), independent Gaia DR3 (+4.84 sigma), and a +3.74 sigma Pan-STARRS1
  point-source excess.
claim_type: new discovery
kind: star-cluster
uat:
  - Open star clusters
  - Star clusters
  - Milky Way disk
  - Interstellar reddening
moving: false
discoverer: "@ganesh2106"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: "findings/assets/aruna-cluster/cutout.webp"
  cutout_label: "Pan-STARRS1 DR1 z/zg/g · 4.0' × 4.0' centered on Aruna (N up, E left)"
  fov_arcsec: 240
  scale_label: "1' (~1.25 pc at 4.29 kpc)"
coords:
  ra_deg: 83.586566
  dec_deg: 38.624610
  epoch_mjd: null
identifiers:
  - "Aruna (GDR4 J0534+3837)"
  - "GDR4 J0534+3837"
  - "Gaia DR4 190499292982945792"
  - "Gaia DR4 190499323044627584"
  - "2MASS J05342095+3837368"
summary_rows:
  - label: Position & size
    value: "l = 170.544°, b = +3.161° · r50 = 0.76'"
    dim: "14 spotless DR4 members (r <= 2.0'; 12 in r <= 1.5'); round b/a = 0.686"
  - label: Distance & orbit
    value: "d = 4.29 ± 0.26 kpc · R_GC = 12.42 kpc"
    dim: "ϖ_corr = +0.2330 ± 0.0139 mas (16.8σ, χ²r = 0.64); Z = +268 pc"
  - label: Parallax lock
    value: "MS 0.2176 ± 0.0531 vs B/A 0.2341 ± 0.0144"
    dim: "0.0165 mas (0.30σ) agreement; 9 faint MS (G > 17.5) vs 5 bright B/A stars"
  - label: Significance (×41,800)
    value: "Z_raw = +6.26σ (p_LEE = 8.1e−6)"
    dim: "r <= 1.5' clean (n = 12); Z_dust = +6.03σ; DR3 +4.84σ; 30/30 grid >= 5σ"
  - label: Photometry & age
    value: "30–100 Myr · PS1 pt +3.74σ (ext −2.20σ)"
    dim: "A_V ≈ 3.1–3.2 mag; dust-vec r = +0.964 (MS) / +0.985 (all 14); n_rv = 0"
reproduce:
  command: "python3 findings/code/aruna-cluster/analyze.py"
  files:
    - path: findings/code/aruna-cluster/radial_profile.csv
      label: The numbers in the chart
    - path: findings/code/aruna-cluster/analyze.py
      label: Recomputes spotless 14-star astrometry, parallax lock, Galactocentric orbit, and Li-Ma/hypergeometric checks (stdlib only)
    - path: findings/code/aruna-cluster/members.csv
      label: 14 spotless Gaia DR4 members (r <= 2.0', dPM <= 0.25, excl. 2.288" blend 190499292980339584)
    - path: findings/code/aruna-cluster/members_multiband.csv
      label: Cross-matched Gaia DR4, PS1 DR2, 2MASS, and AllWISE (incl. qph/ccf flags) for all 14 clean members
    - path: findings/code/aruna-cluster/results.json
      label: Unified parameters, excluded blend metadata, ×41,800 LEE stats, neighbor bridges, and audit caveats
  repo: null
  data_inputs: "ESA Gaia DR4 (r=16' cone, G<=21.0, 9,288 rows, zero truncation) & Gaia DR3; Pan-STARRS1 DR1/DR2 (CDS HiPS2FITS & MAST); 2MASS PSC (II/246/out); AllWISE (II/328/allwise); Planck PGCC (J/A+A/594/A28); MIST v1.2 isochrones."
credit:
  observed_by: "ESA Gaia (DPAC, DR4 & DR3); Pan-STARRS1; 2MASS; AllWISE"
  measured_by: "@ganesh2106, with AI-assisted blind astrometric search and vetting"
  found_by: "@ganesh2106"
data:
  survey: "Gaia DR4; Gaia DR3; Pan-STARRS1; 2MASS; AllWISE; Planck PGCC"
  release: "Gaia DR4 (gaia_source); Gaia DR3; PS1 DR1/DR2; 2MASS PSC; AllWISE; PGCC"
  usage_rules: "All public archival data; no proprietary observations used."
known_check:
  date: "2026-12-29"
  sources:
    - "54,681-entry unified local cluster catalog (UCC2026, CCATS2026, Hunt & Reffert 2024, Bica et al. 2019, He et al. 2022–2026, Castro-Ginard 2020–2022, WISE HII V3.0, Theia, Camargo 2016, FSR07, Skydex)"
    - "85+ VizieR cluster/YSO/SFR/spectroscopy tables + fixed wildcard Open_Clusters/Infrared_clusters/Star_Forming_Regions/Associations/YSOs (M37 positive control: 151 tables), 0 query errors"
    - "NED TAP (prefphytype), arXiv, CrossRef, Zenodo, and Skydex findings; VizieR failed over to CFA Harvard/IDIA"
    - "SIMBAD outage note: all CDS SIMBAD nodes offline following the Dec 7, 2026 CDS Strasbourg cybersecurity incident; OpenAlex returned HTTP 429"
  result: >-
    Zero cluster, group, or star-forming aggregate matches across 54,681 unified clusters, 85+ VizieR
    catalogs, fixed wildcard VizieR (all Open_Clusters hits >= 5.19' are halo stars of unrelated
    Stock 10, Theia 415, and UBC 1279), NED (only distant galaxy WISEA J053505.71+383322.5 at
    9.69', z = 0.075), arXiv, CrossRef, Zenodo, and Skydex. All DR4-verified neighbor clusters within
    45' are distinct (nearest cwnu2287 at 21.17', dPM = 1.343, 3D sep 2,276 pc; CWNU_2969 at 24.23',
    dPM = 0.742, 422 pc; hsc1328 at 42.05', 657 pc 3D, flat bridge Z = +0.93 sigma). One YSO
    (J053411.04+383555.4) and IRAS 05311+3835 sit 2.45'-2.59' SW near the cloud margin. SIMBAD was
    globally unavailable during the Dec 2026 CDS outage and should be rechecked once restored.
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/aruna-cluster/radial_profile.csv", "x": "r_mid_arcmin", "y": ["density_per_arcmin2"], "err": "err_per_arcmin2", "by": "population", "log": "xy"}
    mode: "scatter"
    x_label: "Radius from Aruna center (arcmin)"
    y_label: "Surface density (stars/arcmin²)"
    x_log: true
    y_log: true
    series:
      - label: "Cluster-PM (dPM <= 0.25 mas/yr)"
        style: points
        points:
          [[0.375, 3.9612, 1.4972], [1.125, 0.9431, 0.4218], [2, 0.4775, 0.1949], [3.25, 0.1959, 0.08], [5, 0.1432, 0.0477], [8, 0.1243, 0.0249], [13, 0.1224, 0.0158]]
      - label: "Non-PM field (dPM > 1.5 mas/yr)"
        style: points
        points:
          [[0.375, 6.2247, 1.8768], [1.125, 5.8475, 1.0502], [2, 4.8542, 0.6215], [3.25, 4.7991, 0.3958], [5, 4.9975, 0.282], [8, 5.1924, 0.1607], [13, 5.2521, 0.1035]]
---

## Plain-language summary

We report Aruna, a candidate compact young open star cluster about 14,000 light-years away in the outer Auriga disk, shining through the western flank of a cold Planck dust cloud. Fourteen cleanly measured blue-white and main-sequence stars pack tightly into two arcminutes with matching motions and distances, forming an apparent 30–100 million-year-old group with no prior cluster catalog entry.

## Introduction

Compact young open clusters in the reddened outer Milky Way disk (`A_V ≈ 3 mag`, `r50 < 1'`) are easily overlooked when patchy foreground extinction dims their lower main sequences below optical completeness thresholds. Aruna (`GDR4 J0534+3837`) lies `3.87'` west of the centroid of `PGCC G170.58+3.22` (`17.40' × 5.27'` envelope, `S/N = 5.92`, `T_dust = 12.7 K`, `N(H2) = 3.7×10²⁰ cm⁻²`), well separated from every cataloged cluster within `45'`.

## Methods

From a complete, zero-truncation `r = 16'` ESA Gaia DR4 cone (`9,288` rows, `G <= 21.0`), we selected clean astrometric sources (`RUWE < 1.4`, `visibility_periods_used >= 14`, `astrometric_params >= 31`, `unreliable_astrometry = False`, `unreliable_g_photometry = False`) within `r <= 2.0'` and `dPM <= 0.25 mas/yr`. After removing one visual-neighbor-blended star (`Gaia DR4 190499292980339584`, `2.288"` from `G = 14.81` field star `190499292982946304`), we validated the cluster using exact Li & Ma (1983), propagated Gamma-Poisson dust-plus-background, and analytical hypergeometric tests penalized by `×41,800` trials (`LEE`), an eight-cell `0.6 mas/yr` offset-PM ring, independent Gaia DR3 astrometry, live MAST Pan-STARRS1 DR2 PSF/Kron photometry, 2MASS/AllWISE, and MIST v1.2 isochrones.

## Results

Aruna contains `14` spotless Gaia DR4 members inside `r <= 2.0'` (`12` inside `r <= 1.5'`, `7` inside `r <= 0.75'`; `r50 = 0.76'`, round morphology `b/a = 0.686`, quadrants `NE:3, NW:4, SE:4, SW:3`, `RUWE = 0.940–1.124`, `vis = 21–26`). Core density reaches `3.96 ± 1.50 arcmin⁻²` (`32.2×` wide `6'–16'` background; non-PM field `0.92–1.19×`). At `r <= 1.5'` (`n = 12`), it gives `Z_raw = +6.26σ` (`p_LEE = 8.1×10⁻⁶`), `Z_dust = +6.03σ` (`p_LEE = 3.5×10⁻⁵`), `Z_prop = +5.70σ` (`p_LEE = 2.5×10⁻⁴`), and `Z_hyp = +5.72σ` (`p_LEE = 2.2×10⁻⁴`), clearing `>= 5σ` in `30/30` sensitivity-grid cells (`19/30` at `p_LEE < 10⁻⁴`), beating all eight offset-PM ring controls (`[-1.53, +2.10]σ`), and recovering cleanly in Gaia DR3 (`+4.84σ` at `1.5'`).

| Subset (`members.csv`) | `N` | `μ_α*` (mas/yr) | `μ_δ` (mas/yr) | `ϖ_corr` (mas) | `χ²_red` | `d` (kpc) |
|---|---:|---:|---:|---:|---:|---:|
| Clean `r <= 2.0'` (primary) | 14 | −0.1487 ± 0.0084 | −0.7427 ± 0.0069 | +0.2330 ± 0.0139 | 0.64 | 4.29 ± 0.26 |
| Clean `r <= 1.5'` | 12 | −0.1470 ± 0.0085 | −0.7435 ± 0.0070 | +0.2333 ± 0.0140 | 0.75 | 4.29 ± 0.26 |
| Bright B/A (`G <= 17.5`) | 5 | −0.1475 ± 0.0087 | −0.7472 ± 0.0072 | +0.2341 ± 0.0144 | 0.70 | 4.27 ± 0.26 |
| Faint MS (`G > 17.5`) | 9 | −0.1650 ± 0.0321 | −0.6765 ± 0.0275 | +0.2176 ± 0.0531 | 0.68 | 4.59 ± 1.12 |

Faint main-sequence stars match the bright B/A sequence (`18,100 K` B2/B3V star `190499292982945792` plus three B9V and A stars) to `0.30σ` (`R_GC = 12.42 kpc`, `Z = +268 pc`), and both magnitude halves agree (`+0.2328 ± 0.0141` vs `+0.2379 ± 0.0780 mas`). Live MAST Pan-STARRS1 DR2 shows a `+3.74σ` point-source excess at `r <= 1.0'` while extended sources are negative (`-2.20σ`; `0/14` members extended, `max P_gal = 0.0000`). MIST v1.2 isochrones at `d = 4.29 kpc` fit a `30–100 Myr` population at `A_V ≈ 3.1–3.2 mag` (`1.1–5.9 M_sun`), with clean IR excess on `190499323044627584` (`W1 − W2 = +0.69`, `W2 − W3 = +3.83`, `ccf = 0000`).

## Discussion

Three caveats merit transparency. First, `Gaia DR4 190499292980339584` (`r = 0.33'`, `G = 19.21`, `C* = +1.158`, blended `AllWISE W1 = 12.33`) was excluded because it lies `2.288"` from bright field star `190499292982946304` (`G = 14.81`); retaining it only raises `r <= 1.5'` significance to `+6.65σ` (`p_LEE = 6.0×10⁻⁷`). Second, sub-arcminute `r <= 0.75'` non-PM colors (`n = 7`) are flat (`g − i = +0.009`, `p = 0.69`), while `r <= 1.0'` reddens across all four PS1 colors (`p = 0.010–0.057`), reflecting patchy extinction (`ΔA_V ≈ 0.85 mag` IQR, `(r − i)` vs `(i − z)` dust vector `r = +0.964` for MS / `+0.985` all `14`) that broadens raw optical CMD tightness (mag-matched `p_std = 0.063`). Third, SIMBAD was offline during the December 2026 CDS outage, and zero members have radial velocities (`n_rv = 0`); optical or near-IR spectroscopy of the `G = 14.6–17.1` B/A stars is the decisive next test to confirm 6D membership.
