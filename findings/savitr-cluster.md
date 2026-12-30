---
id: savitr-cluster
name: "Savitr (GDR4 J0753-3305)"
short_description: "Candidate newborn star cluster emerging beside a dark Bok globule 5,500 light-years away in Puppis"
claim: >-
  We report Savitr (GDR4 J0753-3305), a candidate previously uncataloged compact newborn (~1.4-2.8 Myr)
  pre-main-sequence open cluster emerging beside Planck cold clump PGCC G248.95-2.87 and IRAS 07514-3257
  (l = 248.99 deg, b = -2.88 deg, r50 = 0.97'). All 13 core Gaia DR4 members inside r <= 2.10'
  (12 in r <= 1.50'; 0 pairs < 2.0", 0 raw-DR4 neighbors < 2.5", RUWE = 0.97-1.05) yield
  plx_corr = +0.5913 +/- 0.0181 mas (chi2_red = 1.10, d = 1.69 +/- 0.05 kpc, R_GC = 8.92 kpc),
  surviving a x79,600 dual-track look-elsewhere penalty (r <= 1.50': p_prop = 3.68e-16,
  p_LEE = 2.93e-11; p_bin_raw_LEE = 1.40e-9 no-blend without dfac; Z_raw/dust = +7.62/+8.31 sigma)
  and independent Gaia DR3 recovery (+4.30/+4.76 sigma).
claim_type: new discovery
kind: star-cluster
uat:
  - Open star clusters
  - Young star clusters
  - Pre-main sequence stars
  - Bok globules
moving: false
discoverer: "@ganesh2106"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: "findings/assets/savitr-cluster/cutout.webp"
  cutout_label: "DECaPS2 g/r/z · 4.0' × 4.0' centered on Savitr (N up, E left)"
  fov_arcsec: 240
  scale_label: "1' (~0.49 pc at 1.69 kpc)"
coords:
  ra_deg: 118.32197
  dec_deg: -33.09731
  epoch_mjd: null
identifiers:
  - "Savitr (GDR4 J0753-3305)"
  - "GDR4 J0753-3305"
  - "Gaia DR4 5594014278200086016"
  - "Gaia DR4 5594014342616409216"
  - "Gaia DR4 5594014346919550848"
  - "IRAS 07514-3257"
  - "WB89 1072"
summary_rows:
  - label: Position & size
    value: "l = 248.99°, b = −2.88° · r50 = 0.97'"
    dim: "13 spotless core DR4 members (r <= 2.10'; 12 in r <= 1.50'); 0 pairs < 2.0\"; 0 raw-DR4 nn < 2.5\""
  - label: Distance & height
    value: "d = 1.69 ± 0.05 kpc · R_GC = 8.92 kpc"
    dim: "ϖ_corr = +0.5913 ± 0.0181 mas (χ²r = 1.10); Z = −62.6 pc tilted / −85.0 pc planar (1.57–1.73 kpc)"
  - label: Significance (×79,600)
    value: "p_prop = 3.68e−16 (p_LEE = 2.93e−11)"
    dim: "r <= 1.50' (n = 12); p_bin_raw_LEE = 1.40e−9 no-blend; p_hyp_LEE = 7.49e−11; Z = +7.62/+8.31σ"
  - label: Controls & DR3
    value: "30/30 3D grid < 1e−4 · DR3 +4.76σ"
    dim: "PM ring Z_dust ∈ [−1.28, +0.32]σ; 8/8 shifts <= 1.06e−8; 2MASS H−Ks > 0.3 Z = +3.15σ"
  - label: Youth & variables
    value: "MIST 1.4–2.8 Myr PMS · 3 VSX vars"
    dim: "med χ² = 1.27–1.33 vs MS 3.39; dust-vec r = +0.947/+0.880; core E P=6.7145d & RS RV=+13.4 km/s"
reproduce:
  command: "python3 findings/code/savitr-cluster/analyze.py"
  files:
    - path: findings/code/savitr-cluster/radial_profile.csv
      label: The numbers in the chart
    - path: findings/code/savitr-cluster/analyze.py
      label: Recomputes core/halo astrometry, PMa checks, DR4/DR3 splits, dust vectors, Li-Ma, p_hyp, and p_prop (stdlib only)
    - path: findings/code/savitr-cluster/members.csv
      label: 18 kinematic Gaia DR4 rows (13 spotless core r <= 2.10', 12 in r <= 1.50', 5 halo r <= 3.50'; excl. 1 plx outlier)
    - path: findings/code/savitr-cluster/members_multiband.csv
      label: Cross-matched DR4, DR3, SkyMapper DR4, 2MASS, AllWISE (qph/ccf), and VSX for all 18 rows
    - path: findings/code/savitr-cluster/results.json
      label: Audited parameters, x79,600 LEE table, prior-art checks, and mandatory disclosures
  repo: null
  data_inputs: "ESA Gaia DR4 (r=16' cone, G<=21.0, 13,092 rows, zero truncation) & Gaia DR3 (r=8', 2,981 rows); DECaPS2 g/r/z cutout (Legacy Survey); SkyMapper DR4 (II/379/smssdr4); 2MASS PSC (II/246/out); AllWISE (II/328/allwise); VSX (B/vsx/vsx); Marton+16 (J/MNRAS/458/3479); Planck PGCC (J/A+A/594/A28); IRAS PSC (II/125/main); Yang+02 (J/ApJS/141/157); Wouterloot+89 (J/A+AS/80/149); Sunada+07 (J/PASJ/59/1185); AKARI YSOC (II/327/ysoc); Zhang+25 (J/ApJS/281/64); Avedisova 2002 (V/112A); MIST v1.2 isochrones."
credit:
  observed_by: "ESA Gaia (DPAC, DR4 & DR3); DECaPS2; SkyMapper; 2MASS; AllWISE"
  measured_by: "@ganesh2106, with AI-assisted blind astrometric search and vetting"
  found_by: "@ganesh2106"
data:
  survey: "Gaia DR4; Gaia DR3; DECaPS2; SkyMapper DR4; 2MASS; AllWISE; VSX; Planck PGCC"
  release: "Gaia DR4 (gaia_source); Gaia DR3; DECaPS2; SkyMapper DR4; 2MASS PSC; AllWISE; PGCC"
  usage_rules: "All public archival data; no proprietary observations used."
known_check:
  date: "2026-12-29"
  sources:
    - "67,080-entry unified local cluster catalog (UCC2026, CCATS2026, Hunt & Reffert 2024, Cavallo+24, Bica+19, He+22-26, Castro-Ginard+20-22, WISE HII V3.0, Theia, Camargo+16, FSR07, Skydex)"
    - "17 star-level VizieR cluster/YSO tables + 38 wildcard & 20 explicit live r <= 5' catalogs, arXiv, Zenodo, and CrossRef"
    - "SIMBAD outage note: global CDS SIMBAD outage following the Dec 7, 2026 CDS Strasbourg cybersecurity incident; VizieR failed over to CFA Harvard/IDIA"
  result: >-
    Zero star-cluster matches across 67,080 unified clusters, 17 star-level VizieR tables (0/19
    overlaps), live r <= 5' checks (nearest cluster member NGC_2354 at 158.89", dPM=1.19 mas/yr),
    arXiv (0/6 terms), Zenodo (0/5 terms), and exact-ID CrossRef. Prior non-cluster cloud and YSO
    records are credited: IRAS 07514-3257 / WB89 1072 / Avedisova 2092 (CO V_LSR=+18.65 km/s,
    d_kin=1.37-2.16 kpc), AKARI 0753213-330504 (min_sep=44.41"), and Zhang+25 single unTimely YSO
    WISEA J075312.08-330427.3 (non-member 5594014411338733696, min_sep=56.71"). SAI 82 (13.22',
    3.13 kpc, 447 Myr) is isolated with 0 bridge stars across +6' to +15'. SIMBAD was offline during
    the Dec 2026 CDS outage and should be rechecked once restored.
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/savitr-cluster/radial_profile.csv", "x": "r_mid_arcmin", "y": ["density_per_arcmin2"], "err": "err_per_arcmin2", "by": "population", "log": "xy"}
    mode: "scatter"
    x_label: "Radius from Savitr center (arcmin)"
    y_label: "Surface density (stars/arcmin²)"
    x_log: true
    y_log: true
    series:
      - label: "Cluster-PM (dPM <= 0.25 mas/yr)"
        style: points
        points:
          [[0.375, 2.8294, 1.2654], [1.125, 1.3204, 0.4991], [2, 0.3183, 0.1592], [3.25, 0.0979, 0.0565], [5, 0.1592, 0.0503], [8, 0.0199, 0.0099], [12.5, 0.0458, 0.0108]]
      - label: "Non-PM field (dPM > 1.5 mas/yr)"
        style: points
        points:
          [[0.375, 9.62, 2.3332], [1.125, 7.7338, 1.2078], [2, 10.8225, 0.928], [3.25, 11.6224, 0.616], [5, 11.6024, 0.4297], [8, 12.7274, 0.2516], [12.5, 13.5651, 0.1859]]
---

## Plain-language summary

We report **Savitr**, named after the Vedic solar deity of golden pre-sunrise quickening who awakens newborn life out of darkness, a candidate newborn star cluster about 5,500 light-years away in Puppis. Thirteen cleanly measured, co-moving stars—including an eclipsing binary and a spotted young star—cluster tightly beside a pitch-black Bok globule and reflection nebula, with no prior star-cluster catalog entry.

## Introduction

Compact newborn clusters emerging beside dark Bok globules often escape optical searches because differential cloud extinction reddens and scatters their sequences while historical catalogs log only the surrounding far-infrared cloud. Savitr (`GDR4 J0753-3305`) sits `2.34'` south of the `PGCC G248.95-2.87` centroid (`10.37' × 6.74'`, `S/N = 8.51`, `T_dust = 13.92 K`) and `1.11'` from `IRAS 07514-3257` / `WB89 1072` / `Avedisova 2092` (CO `V_LSR = +18.65 km/s`, `d_kin = 1.37–2.16 kpc`), completely isolated from `SAI 82` (`13.22'`, `3.13 kpc`, `447 Myr`, `0` bridge stars across `+6' → +15'`).

## Methods

From a zero-truncation `r = 16'` ESA Gaia DR4 cone (`13,092` rows, `G <= 21.0`, `11,897` quality-pass: `RUWE < 1.4`, `vis >= 14`, `astrometric_params >= 31`, `unreliable_astrometry = False`, `unreliable_g_photometry = False`), we selected stars within `dPM <= 0.25 mas/yr` of `(-4.0375, +4.0339) mas/yr`. Against the `4'–15'` annulus, we computed exact Li & Ma (1983), raw binomial, hypergeometric (`p_hyp`), and Gamma-Poisson (`p_prop`) significances penalized by `×79,600` dual-track trials (`398 × 100 × 2`), verified with an `8`-offset `1.5 mas/yr` PM ring, `8` center shifts, Gaia DR3 (`r = 8'`), SkyMapper DR4, 2MASS, AllWISE, VSX, DECaPS2, and MIST v1.2 isochrones.

## Results

Savitr holds `13` spotless core DR4 members in `r <= 2.10'` (`12` in `r <= 1.50'`; `18` total with the `r <= 3.50'` halo excl. parallax outlier `5594014273898836992` at `ϖ_corr = 0.136 mas`): `0` pairs `< 2.0"` (`min = 18.21"`), `0` raw-DR4 neighbors `< 2.5"` (`min = 3.513"`), `0` `ipd > 0`, `RUWE = 0.968–1.052`, `vis = 49–56`, `r50 = 0.97'` (`0.48 pc`). Core density reaches `2.83 ± 1.27 arcmin⁻²` (`58.1×` background; non-PM `0.59–1.03×`). At `r <= 1.50'` (`n = 12`), `Z_raw/dust = +7.62/+8.31σ`, `p_prop = 3.68×10⁻¹⁶` (`p_LEE = 2.93×10⁻¹¹`; `2.97×10⁻¹¹` at `n_bg = 34`), `p_hyp = 9.41×10⁻¹⁶` (`p_LEE = 7.49×10⁻¹¹`), and no-blend `p_bin_raw_LEE = 1.40×10⁻⁹` **without `dfac`** (`LOO-1 <= 1.70×10⁻⁹`, `30/30` 3D grid `< 10⁻⁴`, `27/30` `p_LEE < 0.05`, `8/8` shifts `<= 1.06×10⁻⁸`, PM ring `Z_dust ∈ [-1.28, +0.32]σ`).

| Subset (`members.csv`) | `N` | `ϖ_corr` (mas) | `χ²_red` | `d` (kpc) | `pmra / pmdec χ²_red` |
|---|---:|---:|---:|---:|---|
| Best `r <= 1.50'` | 12 | +0.6352 ± 0.0296 | 0.88 | 1.57 ± 0.07 | `2.23 / 6.16` |
| Core `r <= 2.10'` | 13 | +0.5913 ± 0.0181 | 1.10 | 1.69 ± 0.05 | `2.66 / 6.16` |
| Core excl. `PMa χ=3.14` | 12 | +0.5882 ± 0.0189 | 1.17 | 1.70 ± 0.06 | `2.58 / 0.89` |
| Halo `r <= 3.50'` | 18 | +0.5768 ± 0.0102 | 0.93 | 1.73 ± 0.03 | `1.91 / 4.83` |

DR3 recovers `13/13` core stars (`Z_raw/dust = +4.30/+4.76σ`, `ϖ_DR3 = +0.5589 ± 0.0249 mas`, `χ²_red = 0.74`, `d = 1.79 kpc`), with bright (`G < 18.5`) vs faint (`G >= 18.5`) consistency at `1.18σ` (DR4) and `1.41σ` (DR3). Non-PM core stars (`dfac = 0.625`) are `+0.417 mag` redder (`p = 1.11×10⁻⁸`), ruling out a dust hole. Dust vectors align across Gaia (`r = +0.947`), Gaia–2MASS (`r = +0.880`), and SkyMapper (`r = +0.926/+0.862`), with `2MASS H−Ks > 0.3` excess (`Z = +3.15σ` at `2.5'`). MIST v1.2 `1.4–2.8 Myr` PMS fits (`med χ² = 1.27–1.33`) beat old MS (`>= 100 Myr`, `3.39`), backed by 3 VSX variables (core `E`, `P = 6.7145 d`; core `RS`, `RV = +13.44 ± 12.61 km/s`, `1.66σ` from `Yang+02` CO `V_helio = +34.40 km/s`; halo `RS`).

## Discussion

Four disclosures apply. (1) Cloud/YSO prior art is credited (`IRAS 07514-3257` / `WB89 1072` / `Avedisova 2092`, `AKARI 0753213-330504` at `44.41"`, `Zhang+2025` `J/ApJS/281/64` `WISEA J075312.08-330427.3` matching non-member `5594014411338733696` at `56.71"`), with `0` cataloged clusters and `SAI 82` (`13.22'`) isolated. (2) **`Sunada+07` (`J/PASJ/59/1185`) `Seq 815` is a confirmed H₂O maser NON-DETECTION** (`table2/3` empty; `1σ = 0.36 / 0.20 Jy`). (3) Unfiltered AllWISE `Z = +5.47` is **not** claimed: `ccf[:2] == "00"` gives `W1−W2 > 0.35: n = 2 (Z = +0.67)` and `KL14: n = 3 (Z = +1.58)`, while spotless `ccf = 0000` `Marton+16` Class I YSO `J075320.68-330507.8` lies `1.10"` / `1.9σ` PM from `5594014514415297536` (`dPM = 0.55`). (4) `PMa χ = 3.14` (`5594014346919550848`) drives `pmdec χ²_red` `6.16 → 0.89`; `pmra χ²_red = 2.54` (`dPM <= 0.20, r <= 1.50'`, `MLE σ_int ≈ 0.45 km/s`) drops to `1.07` excl. `5594014033378750464`; `GSP-Phot` shows `T_eff–A_G` degeneracy (`raw CMD MC p_iqr = 0.9998`, `ΔA_V ~ 2–3 mag`); halo A/B star `5594010979665196416` (`r = 2.45', G = 14.83, RV = +169.63 ± 6.89 km/s, [M/H] = −1.47`, excl. from core) is likely a hot-star template/SB1 artifact; CDS SIMBAD was offline (Dec 2026 outage; recheck post-outage). Deep NIR imaging and `Li I`/`Hα`/RV spectra are the decisive next test.
