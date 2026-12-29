---
id: agni-cluster
name: "Agni (GDR4 J0226+5244)"
short_description: "Candidate embedded young star cluster with Herbig Be star DN Per and CO outflow gas 8,400 light-years away"
claim: >-
  We report Agni (GDR4 J0226+5244), a candidate previously uncataloged compact embedded Herbig Be
  and Class I/II YSO cluster inside Planck cold clump PGCC G137.18-7.50 (l = 137.159 deg,
  b = -7.481 deg, Z = -310 pc). Merging the 1.586" Class I/II YSO binary (WISEA J022634.52+524442.0 /
  AT 2017afb) into one system yields 10 co-moving Gaia DR4 systems (11 stars) inside r <= 2.0' and
  11 systems (12 stars) inside r <= 2.1' at plx_corr = +0.3875 +/- 0.0124 mas (31.2 sigma,
  chi2_red = 0.71, d = 2.58 +/- 0.08 kpc), linking DN Per, 4/4 Marton+16 YSOs (p = 1.1e-13,
  p_LEE = 4.6e-9), and Yang et al. (2002) CO(1-0) outflow gas at V_LSR = -35.62 km/s (d_kin = 2.82 kpc).
claim_type: new discovery
kind: star-cluster
uat:
  - Open star clusters
  - Young stellar objects
  - Star forming regions
  - Molecular clouds
moving: false
discoverer: "@ganesh2106"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: "findings/assets/agni-cluster/cutout.webp"
  cutout_label: "Pan-STARRS1 DR1 z/zg/g · 4.0' × 4.0' centered on Agni (N up, E left)"
  fov_arcsec: 240
  scale_label: "1' (~0.75 pc at 2.58 kpc)"
coords:
  ra_deg: 36.596674
  dec_deg: 52.747573
  epoch_mjd: null
identifiers:
  - "Agni (GDR4 J0226+5244)"
  - "GDR4 J0226+5244"
  - "DN Per"
  - "IRAS 02230+5231"
  - "AKARI 0226209+524446"
  - "WISEA J022634.52+524442.0"
  - "AT 2017afb"
  - "Gaia DR4 452413957836735872"
summary_rows:
  - label: Position & size
    value: "l = 137.159°, b = −7.481° · r50 = 0.55'"
    dim: "10 systems / 11 stars (r <= 2.0'); 11 / 12 in r <= 2.1'; b/a = 0.405"
  - label: Distance & height
    value: "d = 2.58 ± 0.08 kpc · Z = −310 pc"
    dim: "ϖ_corr = +0.3875 ± 0.0124 mas (31.2σ, χ²r = 0.71); R_GC = 10.20 kpc"
  - label: Dedup LEE (×41,800)
    value: "Z_dust = +6.12σ / +6.38σ"
    dim: "p_LEE = 1.9e−5 (r <= 2.0', 10 sys) / 3.7e−6 (r <= 2.1', 11 sys); Z_prop = +5.90σ / +6.16σ"
  - label: YSO & gas lock
    value: "4/4 Marton+16 · CO −35.62 km/s"
    dim: "p_YSO,kin = 1.1e−13 (p_LEE = 4.6e−9); Yang+02 d_kin = 2.82 kpc vs flat −31.6 km/s"
  - label: Age & anchors
    value: "1–3 Myr PMS · DN Per (Herbig Be)"
    dim: "IRAS 02230+5231, AKARI 0226209+524446, AT 2017afb YSO binary"
reproduce:
  command: "python3 findings/code/agni-cluster/analyze.py"
  files:
    - path: findings/code/agni-cluster/radial_profile.csv
      label: The numbers in the chart
    - path: findings/code/agni-cluster/analyze.py
      label: Recomputes raw & deduplicated astrometry, Galactocentric height, CO rotation check, and Li-Ma/YSO statistics (stdlib only)
    - path: findings/code/agni-cluster/members.csv
      label: 12 Gaia DR4 rows (11 in r <= 2.0' = 10 systems; plus 4th Marton+16 YSO at 2.032') with system/component annotations
    - path: findings/code/agni-cluster/members_multiband.csv
      label: Cross-matched Gaia DR4, PS1 DR2, 2MASS, AllWISE (incl. qph/ccf flags), and YSO annotations
    - path: findings/code/agni-cluster/results.json
      label: Unified parameters, deduplicated ×41,800 LEE stats, prior-art citations, and audit caveats
  repo: null
  data_inputs: "ESA Gaia DR4 (r=16' cone, G<=21.0, 9,048 rows, zero truncation) & Gaia DR3; Pan-STARRS1 DR1/DR2 (CDS HiPS2FITS & MAST); 2MASS PSC (II/246/out); AllWISE (II/328/allwise); Planck PGCC (J/A+A/594/A28); Yang et al. (2002, J/ApJS/141/157); Sunada et al. (2007, J/PASJ/59/1185); Marton et al. (2016); IRAS PSC; AKARI FIS/IRC; ASAS-SN; GCVS; TNS."
credit:
  observed_by: "ESA Gaia (DPAC, DR4 & DR3); Pan-STARRS1; 2MASS; AllWISE; IRAS; AKARI"
  measured_by: "@ganesh2106, with AI-assisted blind astrometric search and vetting"
  found_by: "@ganesh2106"
data:
  survey: "Gaia DR4; Gaia DR3; Pan-STARRS1; 2MASS; AllWISE; IRAS; AKARI; Planck PGCC"
  release: "Gaia DR4 (gaia_source); Gaia DR3; PS1 DR1/DR2; 2MASS PSC; AllWISE; PGCC"
  usage_rules: "All public archival data; no proprietary observations used."
known_check:
  date: "2026-12-29"
  sources:
    - "54,681-entry unified local cluster catalog (UCC2026, CCATS2026, Hunt & Reffert 2024, Bica et al. 2019, He et al. 2022–2026, Castro-Ginard 2020–2022, WISE HII V3.0, Theia, Camargo 2016, FSR07, Skydex)"
    - "120+ VizieR catalogs (85+ general cluster/YSO/SFR/spectroscopy tables + 35 outflow/Herbig/IRAS-cluster tables incl. Yang+02, Testi+98/99, Kumar+06, Porras+03, Avedisova02, Vioque18–23, Kuhn21, Kounkel19–23) + fixed wildcard Open_Clusters/Infrared_clusters/Star_Forming_Regions/Associations/YSOs (M37 positive control: 151 tables), 0 query errors"
    - "NED TAP (prefphytype), TNS (AT 2017afb), arXiv, CrossRef, Zenodo, and Skydex findings; VizieR failed over to CFA Harvard/IDIA"
    - "SIMBAD outage note: all CDS SIMBAD nodes offline following the Dec 7, 2026 CDS Strasbourg cybersecurity incident; OpenAlex returned HTTP 429"
  result: >-
    Zero prior cluster, group, or star-forming aggregate entries across 54,681 unified clusters,
    120+ VizieR tables, fixed wildcard VizieR (nearest unrelated catalog cluster cwnu4025 at 29.85',
    dPM = 1.833 mas/yr), arXiv, CrossRef, Zenodo, and Skydex. Prior single-object records are
    explicitly credited: DN Per (GCVS ISA Herbig Be; ASASSN-V J022620.50+524429.2 Type=YSO),
    IRAS 02230+5231 (Yang et al. 2002 CO(1-0) outflow wing V_LSR = -35.62 km/s, d_kin = 2.82 kpc;
    Sunada et al. 2007 H2O maser limit < 0.21 Jy), AKARI 0226209+524446, four unlinked Marton et al.
    (2016) YSO candidates, and TNS AT 2017afb (unclassified automated PS1_Bot1 alert on the 1.586"
    YSO binary WISEA J022634.52+524442.0, refuting NED's SN/QSO tags). SIMBAD was globally
    unavailable during the Dec 2026 CDS outage and should be rechecked once restored.
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/agni-cluster/radial_profile.csv", "x": "r_mid_arcmin", "y": ["density_per_arcmin2"], "err": "err_per_arcmin2", "by": "population", "log": "xy"}
    mode: "scatter"
    x_label: "Radius from Agni center (arcmin)"
    y_label: "Surface density (systems/arcmin²)"
    x_log: true
    y_log: true
    series:
      - label: "Cluster-PM (dPM <= 0.25 mas/yr, dedup)"
        style: points
        points:
          [[0.375, 3.3953, 1.3861], [1.125, 0.3773, 0.2668], [2, 0.2387, 0.1378], [3.25, 0.1306, 0.0653], [5, 0.0955, 0.039], [8, 0.0846, 0.0205], [13, 0.049, 0.01]]
      - label: "Non-PM field (dPM > 1.5 mas/yr)"
        style: points
        points:
          [[0.375, 7.3565, 2.0403], [1.125, 6.0361, 1.067], [2, 5.3317, 0.6514], [3.25, 7.4109, 0.4919], [5, 7.162, 0.3376], [8, 7.6892, 0.1956], [13, 7.7129, 0.1255]]
---

## Plain-language summary

We link a known variable star, a faint gas outflow, and four previously unconnected infrared young-star candidates into a single candidate star-forming cluster roughly 8,400 light-years away and 1,000 light-years below the Milky Way plane. Inside a dense cold dust cloud in Perseus, at least ten co-moving young stellar systems born 1–3 million years ago are emerging together around the Herbig Be star DN Per.

## Introduction

Isolated young stellar clusters far below the Galactic midplane (`|Z| > 250 pc`) escape optical cluster searches when their parental molecular cloud heavily extinguishes low-mass pre-main-sequence (PMS) stars. Agni (`GDR4 J0226+5244`) lies `1.73'` north of the centroid of `PGCC G137.18-7.50` (`9.70' × 6.08'` envelope, `S/N = 61.7`, `T_dust = 12.9 K`), uniting previously isolated literature sources—`DN Per` (GCVS `ISA`; `ASASSN-V J022620.50+524429.2`), `IRAS 02230+5231`, `AKARI 0226209+524446`, four unlinked `Marton et al. (2016)` YSOs, and `TNS AT 2017afb`—into a coherent Gaia DR4 stellar system.

## Methods

From a complete, zero-truncation `r = 16'` ESA Gaia DR4 cone (`9,048` rows, `G <= 21.0`), we selected clean astrometric sources (`RUWE < 1.4`, `visibility_periods_used >= 14`, `astrometric_params >= 31`, `unreliable_astrometry = False`, `unreliable_g_photometry = False`) within `dPM <= 0.25 mas/yr`. To avoid double-counting, the resolved `1.586"` Class I/II YSO binary (`Gaia DR4 452411445277662208` + `452411449571717888`, projected separation `4,090 AU`) was merged into one physical system (`S09`) for all overdensity, radial-profile, and `×41,800` look-elsewhere (`LEE`) tests using exact Li & Ma (1983), propagated Gamma-Poisson dust-plus-background, and analytical hypergeometric statistics.

## Results

Agni comprises `10` deduplicated physical systems (`11` Gaia DR4 stars, `r50 = 0.55'`) inside `r <= 2.0'`, or `11` systems (`12` stars) inside `r <= 2.1'` including the fourth `Marton et al. (2016)` YSO (`452413923477012992`, `r = 2.03'`, `W4 = 4.09`). Core density reaches `3.40 ± 1.39 arcmin⁻²` (`57.2×` wide `6'–16'` background; non-PM field `0.69–1.00×`), yielding deduplicated `Z_dust = +6.12σ` (`p_LEE = 1.9×10⁻⁵`, `Z_prop = +5.90σ`) at `r <= 2.0'` and `+6.38σ` (`p_LEE = 3.7×10⁻⁶`, `Z_prop = +6.16σ`, `Z_hyp = +5.87σ`) at `r <= 2.1'`, confirmed independently in Gaia DR3 (`+4.33σ` at `0.75'`). Weighted parallax gives `ϖ_corr = +0.3875 ± 0.0124 mas` (`31.2σ`, `χ²_red = 0.71`, `d = 2.58 ± 0.08 kpc`, `R_GC = 10.20 kpc`, `Z = -310 pc`), with faint PMS stars matching `DN Per` to `0.56σ`.

| Key member (`Gaia DR4` / ID) | `r` (') | `G` | `J−Ks` | `W1−W2` | `W4` | `ϖ_corr` (mas) | Note |
|---|---:|---:|---:|---:|---:|---:|---|
| `452413957836735872` / `DN Per` | 0.55 | 14.28 | 2.10 | +0.62 | 4.42 | +0.386 ± 0.013 | Herbig Be, Marton+16, `ccf=0000` |
| `452414022258051456` | 0.84 | 18.77 | 1.73 | +1.29 | 5.50 | +0.234 ± 0.139 | Class I YSO, Marton+16, `ccf=0000` |
| `452411445277662208` + `...717888` | 1.72 | 18.31/18.73 | 1.58 | +0.82 | 5.78 | +0.476/+0.408 | `1.59"` binary (`S09`), `AT 2017afb` |
| `452413923477012992` | 2.03 | 17.47 | 2.79 | +0.82 | 4.09 | +0.415 ± 0.057 | 4th Marton+16 YSO, `ccf=0000` |

All `4/4` `Marton et al. (2016)` YSOs inside `10'` lie within `2.03'` and share `DN Per`'s proper motion within `0.13 mas/yr` (independent `p = 1.1×10⁻¹³`, `p_LEE = 4.6×10⁻⁹`), matching a `1–3 Myr` MIST v1.2 PMS isochrone (`A_V = 1.9–2.2 mag`) and `2MASS` excess (`+2.86σ` at `1.0'`). Crucially, `Yang et al. (2002, ApJS 141, 157)` detected `IRAS 02230+5231` (`0.38'`, associated with `DN Per`) in CO(1–0) with a molecular outflow wing at `V_LSR = -35.62 km/s` (`d_kin = 2.82 kpc`; companion knot `IRAS 02227+5225` at `-35.39 km/s`), matching flat Galactic rotation (`-31.6 km/s`) at `2.58 kpc`. `Sunada et al. (2007)` found no 22 GHz H₂O maser (`1σ = 0.21 Jy`), and `TNS AT 2017afb` is an unclassified automated `PS1_Bot1` alert (`i = 19.2`, `2017-01-05`) on the `S09` YSO binary—refuting NED's `SN`/`QSO` labels.

## Discussion

Four caveats apply. First, two inner stars at `r = 0.09'` (`452413987898305920`, `452414056617786112`) carry AllWISE halo/diffraction flags (`ccf = hh00`, `dh00`) near `DN Per` (their 2MASS photometry is clean), and `452413884819054720` carries `ccf = 0h00`. Second, the core is elongated (`b/a = 0.405`, `PA = 77.3°` E of N), consistent with filamentary star formation, and cloud extinction hides fainter members optically (non-PM `g-i` reddened `+0.70 mag`, `p = 0.0036`; circumstellar dust/binarity raises median `C*` to `+0.276` while `max P_gal = 1.0×10⁻⁵`). Third, no member has a Gaia DR4 radial velocity (the nearby `r = 0.83'` `RV = -36.94 km/s` star `452414060915944064` sits in the foreground at `ϖ = 0.481 mas`). Fourth, SIMBAD was offline during the December 2026 CDS Strasbourg outage (VizieR ran via CFA Harvard/IDIA). Deep near-IR imaging and Hα/RV spectroscopy will census the embedded low-mass population.
