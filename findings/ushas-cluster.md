---
id: ushas-cluster
name: "Ushas (GDR4 J0648+1251)"
short_description: "Candidate compact young pre-main-sequence star cluster 7,700 light-years away in Monoceros"
claim: >-
  We report Ushas (GDR4 J0648+1251), a candidate previously uncataloged compact young (~2-5 Myr)
  pre-main-sequence open cluster beside Planck cold clump PGCC G201.21+5.32 (l = 201.180 deg,
  b = +5.276 deg, r50 = 0.84'). Excluding the quality-failed 0.623" blend Gaia DR4
  3351768086684830720 leaves 14 spotless Gaia DR4 members inside r <= 2.00' (12 in r <= 1.50';
  0 pairs < 2.0") at plx_corr = +0.4243 +/- 0.0068 mas (chi2_red = 1.62, d = 2.36 +/- 0.04 kpc,
  R_GC = 10.37 kpc, Z = +238 pc), surviving a x106,400 dual-track look-elsewhere penalty
  (p_prop = 6.18e-10, p_LEE = 6.58e-5; p_hyp = 9.91e-10, p_LEE = 1.05e-4; Z_raw/dust =
  +6.26/+6.43 sigma at r = 1.50') and independent Gaia DR3 recovery (+4.30 sigma).
claim_type: new discovery
kind: star-cluster
uat:
  - Open star clusters
  - Young star clusters
  - Pre-main sequence stars
  - Interstellar reddening
moving: false
discoverer: "@ganesh2106"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: "findings/assets/ushas-cluster/cutout.webp"
  cutout_label: "Pan-STARRS1 DR1 z/zg/g · 4.0' × 4.0' centered on Ushas (N up, E left)"
  fov_arcsec: 240
  scale_label: "1' (~0.69 pc at 2.36 kpc)"
coords:
  ra_deg: 102.234124
  dec_deg: 12.851747
  epoch_mjd: null
identifiers:
  - "Ushas (GDR4 J0648+1251)"
  - "GDR4 J0648+1251"
  - "TYC 755-255-1"
  - "WDS 06489+1251"
  - "Gaia DR4 3351766609214158848"
  - "Gaia DR4 3351768086682904576"
  - "2MASS 06485298+1251323"
summary_rows:
  - label: Position & size
    value: "l = 201.180°, b = +5.276° · r50 = 0.84'"
    dim: "14 spotless DR4 members (r <= 2.00'; 12 in r <= 1.50'); 0 pairs < 2.0\"; b/a = 0.736"
  - label: Distance & height
    value: "d = 2.36 ± 0.04 kpc · R_GC = 10.37 kpc"
    dim: "ϖ_corr = +0.4243 ± 0.0068 mas (χ²r = 1.62); Z = +238 pc (2.04–2.36 kpc DR4/DR3 bracket)"
  - label: Significance (×106,400)
    value: "p_prop = 6.18e−10 (p_LEE = 6.58e−5)"
    dim: "r <= 1.50' (n = 12); p_hyp = 9.91e−10 (LEE 1.05e−4); Z_raw/dust = +6.26/+6.43σ"
  - label: Controls & DR3
    value: "30/30 3D grid < 1e−4 · DR3 +4.30σ"
    dim: "PM ring max +1.86σ; spatial shift max 4 vs 12; excl. 2 PMa: DR3 B/A–FGKM 0.19σ"
  - label: Youth & variables
    value: "MIST 2–5 Myr PMS · 4 VSX/ZTF vars"
    dim: "rms 2.05 vs MS 4.36; dust-vec r = +0.991/+0.960; TYC 755-255-1 B6 SB; no W3 disks claimed"
reproduce:
  command: "python3 findings/code/ushas-cluster/analyze.py"
  files:
    - path: findings/code/ushas-cluster/radial_profile.csv
      label: The numbers in the chart
    - path: findings/code/ushas-cluster/analyze.py
      label: Recomputes 14-star astrometry, DR4/DR3 parallax lock, dust vectors, Li-Ma, p_hyp, and p_prop (stdlib only)
    - path: findings/code/ushas-cluster/members.csv
      label: 14 spotless Gaia DR4 members (r <= 2.00', 12 in r <= 1.50', excl. 0.623" blend 3351768086684830720)
    - path: findings/code/ushas-cluster/members_multiband.csv
      label: Cross-matched DR4, DR3, PS1 DR2, 2MASS, AllWISE (qph/ccf), LAMOST DR7, and VSX/ZTF for all 14 members
    - path: findings/code/ushas-cluster/results.json
      label: Audited parameters, x106,400 LEE table, DR4/DR3 B/A-FGKM checks, PAH caveat, and G201_comp_SE hold note
  repo: null
  data_inputs: "ESA Gaia DR4 (r=16' cone, G<=21.0, 10,046 rows, zero truncation) & Gaia DR3 (r=8', 2,424 rows); Pan-STARRS1 DR1/DR2 (CDS HiPS2FITS & MAST); 2MASS PSC (II/246/out); AllWISE (II/328/allwise); LAMOST DR7/DR5 (V/156/dr7lrs, V/164/dr5); Tycho-2 (I/259/tyc2); WDS (B/wds/wds); VSX (B/vsx/vsx); ZTF (Chen+2020); Planck PGCC (J/A+A/594/A28); IRAS PSC; AKARI FIS; MIST v1.2 isochrones."
credit:
  observed_by: "ESA Gaia (DPAC, DR4 & DR3); Pan-STARRS1; 2MASS; AllWISE; LAMOST; ZTF"
  measured_by: "@ganesh2106, with AI-assisted blind astrometric search and vetting"
  found_by: "@ganesh2106"
data:
  survey: "Gaia DR4; Gaia DR3; Pan-STARRS1; 2MASS; AllWISE; LAMOST; VSX; ZTF; Planck PGCC"
  release: "Gaia DR4 (gaia_source); Gaia DR3; PS1 DR1/DR2; 2MASS PSC; AllWISE; LAMOST DR7/DR5; PGCC"
  usage_rules: "All public archival data; no proprietary observations used."
known_check:
  date: "2026-12-29"
  sources:
    - "60,272-entry unified local cluster catalog (UCC2026, CCATS2026, Hunt & Reffert 2024, Bica+19, He+22-26, Castro-Ginard+20-22, WISE HII V3.0, Theia, Camargo+16, FSR07, Skydex)"
    - "30 VizieR cluster/YSO/SFR member tables (0 errors) + 14 fresh wildcard tables, NED TAP (r=15'), Tycho-2, WDS, arXiv, CrossRef, Zenodo, and Google"
    - "SIMBAD outage note: global CDS SIMBAD outage following the Dec 7, 2026 CDS Strasbourg cybersecurity incident; VizieR failed over to CFA Harvard/IDIA"
  result: >-
    Zero cluster, group, or star-forming aggregate matches across 60,272 unified clusters, 30
    VizieR member tables (nearest catalog cluster cwwdl12773 at 46.21', dPM=0.966 mas/yr, zero
    tidal bridge), NED (8 galaxies only), arXiv, CrossRef, Zenodo, and Google (including retries
    on TYC 755-255-1 and Gaia DR4 3351766609214158848). Prior single-object records are credited:
    TYC 755-255-1 (B6 SB) and 1908 visual double WDS 06489+1251 (J 2594, 5.52"). SIMBAD was
    offline during the Dec 2026 CDS outage and should be rechecked once restored.
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/ushas-cluster/radial_profile.csv", "x": "r_mid_arcmin", "y": ["density_per_arcmin2"], "err": "err_per_arcmin2", "by": "population", "log": "xy"}
    mode: "scatter"
    x_label: "Radius from Ushas center (arcmin)"
    y_label: "Surface density (stars/arcmin²)"
    x_log: true
    y_log: true
    series:
      - label: "Cluster-PM (dPM <= 0.25 mas/yr)"
        style: points
        points:
          [[0.375, 3.3953, 1.3861], [1.125, 1.1318, 0.462], [2, 0.3183, 0.1592], [3.25, 0.2938, 0.0979], [5, 0.1273, 0.045], [8, 0.1144, 0.0239], [13, 0.1285, 0.0162]]
      - label: "Non-PM field (dPM > 1.5 mas/yr)"
        style: points
        points:
          [[0.375, 5.093, 1.6977], [1.125, 5.093, 0.9801], [2, 5.9683, 0.6892], [3.25, 5.8112, 0.4356], [5, 5.4272, 0.2939], [8, 5.6599, 0.1678], [13, 5.6072, 0.107]]
---

## Plain-language summary

We report Ushas, a candidate compact young star cluster about 7,700 light-years away along the western edge of a cold Planck dust cloud in Monoceros. Fourteen cleanly measured blue-white and low-mass stars—including a known B6 spectroscopic binary, twin pulsating A0 stars, and two spotted or eclipsing variables—share matching motions and distances within two arcminutes, with no prior cluster catalog entry.

## Introduction

Compact young open clusters (`r50 < 1'`) near patchy molecular clouds can remain uncataloged when foreground dust spreads their optical sequences and bright members are logged only as isolated stars or visual doubles. Ushas (`GDR4 J0648+1251`) sits `3.45'` west of the `PGCC G201.21+5.32` centroid (`3.65'` from the Wave-1 seed; `7.07' × 5.44'`, `S/N = 13.33`, `T_dust = 15.61 K`), `2.21'` from `IRAS 06462+1253`, and `1.93'` from `AKARI 0649000+124940`, over `46'` from the nearest cataloged cluster (`cwwdl12773`).

## Methods

From a complete, zero-truncation `r = 16'` ESA Gaia DR4 cone (`10,046` rows, `G <= 21.0`, `7,844` quality-pass), we selected spotless sources (`RUWE < 1.4`, `vis >= 14`, `astrometric_params >= 31`, `unreliable_astrometry = False`, `unreliable_g_photometry = False`) within `dPM <= 0.25 mas/yr` of `(-1.1365, -0.6737) mas/yr`. After excluding the quality-failed `0.623"` blend `3351768086684830720` (`vis = 0`, companion of `WDS 06489+1251`), we tested the overdensity against the `4'–16'` annulus using exact Li & Ma (1983), analytical hypergeometric (`p_hyp`), and Rao-Blackwellized Gamma-Poisson (`p_prop`) statistics penalized by `×106,400` dual-track trials (`LEE`), an eight-offset `0.6 mas/yr` PM ring, `266` shifted centers, Gaia DR3 (`r = 8'`), live MAST Pan-STARRS1 DR2, 2MASS/AllWISE, LAMOST DR7/DR5, VSX/ZTF, and MIST v1.2 isochrones.

## Results

Ushas holds `14` spotless Gaia DR4 members inside `r <= 2.00'` (`12` in `r <= 1.50'`; `0` pairs `< 2.0"`, `r50 = 0.84' = 0.58 pc`, `b/a = 0.736`, `RUWE = 0.941–1.235`, `vis = 23–27`). Core density (`r <= 0.75'`) reaches `3.40 ± 1.39 arcmin⁻²` (`27.3×` the `6'–16'` background; non-PM field `0.91–1.06×`). At `r <= 1.50'` (`n = 12`), Ushas yields `Z_raw/dust = +6.26/+6.43σ`, `p_prop = 6.18×10⁻¹⁰` (`p_LEE = 6.58×10⁻⁵`; `6.42×10⁻¹⁰` / `6.83×10⁻⁵` at 20k MC), and `p_hyp = 9.91×10⁻¹⁰` (`p_LEE = 1.05×10⁻⁴`), clearing `p_prop < 10⁻⁴` in `30/30` 3D grid cells (`28/30` `p_LEE < 0.05`). It beats every PM-ring control (`[-1.85, +1.86]σ`), every spatial shift (`max 4` vs `12`), and recovers in Gaia DR3 (`+4.30σ` at `2.00'`). Weighted parallax gives `ϖ_corr = +0.4243 ± 0.0068 mas` (`χ²_red = 1.62`, `d = 2.36 ± 0.04 kpc`, `R_GC = 10.37 kpc`, `Z = +238 pc`; tilted `R_0 = 8.178 kpc`: `10.40 kpc`, `+243 pc`).

| Subset (`members.csv`) | `N` | `ϖ_corr` (mas) | `χ²_red` | `d` (kpc) | Note |
|---|---:|---:|---:|---:|---|
| Clean `r <= 1.50'` (best ap) | 12 | +0.4243 ± 0.0068 | 1.62 | 2.36 ± 0.04 | `p_LEE = 6.58e−5` |
| Clean `r <= 2.00'` (primary) | 14 | +0.4282 ± 0.0066 | 1.80 | 2.34 ± 0.04 | `DR3 +4.30σ` |
| `r <= 2.00'` excl. 2 PMa cands | 12 | +0.4326 ± 0.0069 | 1.11 | 2.31 ± 0.04 | DR3 `B/A`–`FGKM` `0.19σ` |

MIST v1.2 `2–5 Myr` PMS isochrones (`rms = 2.05–2.13`) decisively beat MS-only fits (`4.36`), reinforced by differential `A_G` (`0.60 → 2.44 mag`), tight PS1/Gaia dust vectors (`r = +0.991/+0.960`), and four VSX/ZTF variable members (twin `A0V` `DSCT`, `M0` `P = 0.63408 d` eclipsing binary, `K2` `ZTF P = 6.115 d` spotted star). Non-PM `r <= 1.50'` `A_G`, `E(BP-RP)`, and `ϖ_corr` match the field (`p = 0.29–0.73`), ruling out a dust hole.

## Discussion

Four caveats require disclosure. First, `3351766609214158848` is **`TYC 755-255-1`** (`LAMOST DR7 B6` SB: `RV_DR7 = +50.61 ± 1.06`, `DR5 = +47.15`, `Gaia DR4 = +28.45 ± 5.63 km/s`, `rv_uwe = 35.11`), whose orbital motion inflates raw `pmra χ²_red` from `6.54` to `47.41`; `3351768086682904576` (`B9V`) plus excluded `0.623"` blend `3351768086684830720` (`5.52"` W) form the 1908 visual double **`WDS 06489+1251` (`J 2594`)**, not a cluster. Second, raw DR4 shows a `3.13σ` `B/A` vs `FGKM` parallax offset (`d = 2.04–2.36 kpc` bracket), explained by the fine-binned cone-wide DR4−DR3 zero-point shift (`+0.0065` blue `G < 14` vs `+0.0351` at `G = 15.5–17.5`) plus two DR4−DR3 PMa binary candidates (`3351766609214159104`, `3351766604918082560`); excluding them yields DR3 `0.4276 ± 0.0127 mas` (`χ²_red = 0.58`, `B/A` vs `FGKM = 0.19σ`), while Gaia RVS on `3351767811804992896` (`-18.2 ± 12.7 km/s`) is low-SNR (`SNR = 1.2`). Third, we do **not** claim confirmed AllWISE `W3` circumstellar disks: `AKARI 0649000+124940` diffuse PAH emission creates `24` `W3` sources (vs `11.0` expected), and the brightest is a PS1-extended galaxy (`i_psf_kron = +0.662`). Fourth, SIMBAD was offline during the December 2026 CDS outage (recheck post-outage), and `G201_comp_SE` (`7.98'` SE, `dPM = 1.28`, `dfac = 0.284` extinction wall) is held separately. Multi-epoch optical/NIR radial velocities and high-resolution mid-IR imaging are the decisive next test.
