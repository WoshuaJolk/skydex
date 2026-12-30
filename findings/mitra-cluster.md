---
id: mitra-cluster
name: "Mitra (GDR4 J0815-2840)"
short_description: "Candidate young star cluster embedded inside an opaque dark molecular cloud 13,300 light-years away in Puppis"
claim: >-
  We report Mitra (GDR4 J0815-2840), a candidate previously uncataloged compact deeply embedded
  young (~5-10 Myr) open cluster inside dark molecular cloud PGCC G247.83+3.61 and IRAS 08137-2831
  (l = 247.8394 deg, b = +3.5731 deg, r50 = 0.52'). Inside r <= 0.85', 9 co-moving Gaia DR4 stars
  (0 pairs < 2.0"; physically clean n = 8 excl. 0.431" binary 5692780448486081920) yield
  plx_corr = +0.2449 +/- 0.0277 mas (chi2_red = 0.28, d = 4.08 +/- 0.46 kpc; clean n = 8:
  0.2476 +/- 0.0414 mas, d = 4.04 kpc; reddened-only red_6: 0.2538 +/- 0.0990 mas, d = 3.94 kpc),
  surviving a x79,600 dual-track look-elsewhere penalty (n = 9: p_prop = 6.71e-10, p_LEE = 5.34e-5;
  clean n = 8: p_prop_LEE = 9.24e-4, p_bin_raw_LEE = 3.33e-2) and Gaia DR3 recovery (+4.14-4.25 sigma).
claim_type: new discovery
kind: star-cluster
uat:
  - Open star clusters
  - Young star clusters
  - Dark interstellar clouds
  - Star forming regions
moving: false
discoverer: "@ganesh2106"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: "findings/assets/mitra-cluster/cutout.webp"
  cutout_label: "DECaPS2 g/r/z · 2.0' × 2.0' centered on Mitra (N up, E left)"
  fov_arcsec: 120
  scale_label: "0.5' (~0.59 pc at 4.08 kpc)"
coords:
  ra_deg: 123.963778
  dec_deg: -28.678217
  epoch_mjd: null
identifiers:
  - "Mitra (GDR4 J0815-2840)"
  - "GDR4 J0815-2840"
  - "Gaia DR4 5692780448486042112"
  - "2MASS 08155071-2840333"
  - "IRAS 08137-2831"
  - "WB89 1108"
summary_rows:
  - label: Position & size
    value: "l = 247.839°, b = +3.573° · r50 = 0.52'"
    dim: "9 DR4 stars (r <= 0.85'; clean n = 8; strict <2.5\" n = 7; 11 in r <= 2.10'); 0 pairs < 2.0\""
  - label: Distance & height
    value: "d = 4.08 ± 0.46 kpc · R_GC = 10.39 kpc"
    dim: "ϖ_corr = +0.2449 ± 0.0277 mas (χ²r = 0.28); Z = +251 pc planar (4.03 kpc) / +279 pc tilted (4.08 kpc)"
  - label: Significance (×79,600)
    value: "p_prop = 6.71e−10 (p_LEE = 5.34e−5)"
    dim: "n = 9: p_bin_raw_LEE = 2.41e−3, p_hyp_LEE = 1.47e−4; clean n = 8: p_prop_LEE = 9.24e−4"
  - label: Embedded core & DR3
    value: "red_6 PM χ²r = 0.17/0.90 · DR3 +4.25σ"
    dim: "DECaPS2 r −2.38σ → z −0.06σ wall; PS1 r = +0.926; SkyMapper r = +0.958; 2MASS Q = −0.30"
  - label: Cloud & youth
    value: "MIST 5–10 Myr (red_6) · CO +37.2 km/s"
    dim: "IRAS 08137-2831 / WB89 1108; Sunada+07 Seq 823 H₂O maser NON-DETECTION; 0 core DR4 RVs"
reproduce:
  command: "python3 findings/code/mitra-cluster/analyze.py"
  files:
    - path: findings/code/mitra-cluster/radial_profile.csv
      label: The numbers in the chart
    - path: findings/code/mitra-cluster/analyze.py
      label: Recomputes n=9/8/7/6/11 astrometry, parallax weights, dust vectors, Li-Ma, p_hyp, and p_prop (stdlib only)
    - path: findings/code/mitra-cluster/members.csv
      label: 11 co-moving Gaia DR4 stars (r <= 2.10'; flagged for r<=0.85' n=9, clean n=8, strict n=7, red_6)
    - path: findings/code/mitra-cluster/members_multiband.csv
      label: Cross-matched DR4, DR3, PS1 DR2, SkyMapper DR4, 2MASS, and AllWISE (qph/ccf) for all 11 rows
    - path: findings/code/mitra-cluster/results.json
      label: Audited parameters, x79,600 LEE table, DECaPS2 extinction-wall test, and mandatory disclosures
  repo: null
  data_inputs: "ESA Gaia DR4 (r=16' cone, G<=21.0, 17,841 rows, zero truncation) & Gaia DR3 (r=8', 4,271 rows); DECaPS2 g/r/z cutout (Legacy Survey); Pan-STARRS1 DR2 (MAST); SkyMapper DR4 (II/379/smssdr4); 2MASS PSC (II/246/out); AllWISE (II/328/allwise); Planck PGCC (J/A+A/594/A28); IRAS PSC (II/125/main); AKARI FIS (II/298/fis); Wouterloot+89 (J/A+AS/80/149); Yang+02 (J/ApJS/141/157); Sunada+07 (J/PASJ/59/1185); Avedisova 2002 (V/112A); MIST v1.2 isochrones."
credit:
  observed_by: "ESA Gaia (DPAC, DR4 & DR3); DECaPS2; Pan-STARRS1; SkyMapper; 2MASS; AllWISE"
  measured_by: "@ganesh2106, with AI-assisted blind astrometric search and vetting"
  found_by: "@ganesh2106"
data:
  survey: "Gaia DR4; Gaia DR3; DECaPS2; Pan-STARRS1; SkyMapper DR4; 2MASS; AllWISE; Planck PGCC"
  release: "Gaia DR4 (gaia_source); Gaia DR3; DECaPS2; PS1 DR2; SkyMapper DR4; 2MASS PSC; AllWISE; PGCC"
  usage_rules: "All public archival data; no proprietary observations used."
known_check:
  date: "2026-12-29"
  sources:
    - "67,080-entry unified local cluster catalog (UCC2026, CCATS2026, Hunt & Reffert 2024, Cavallo+24, Bica+19, He+22-26, Castro-Ginard+20-22, WISE HII V3.0, Theia, Camargo+16, FSR07, Skydex)"
    - "17 star-level VizieR cluster/YSO tables, arXiv, Zenodo, and CrossRef"
    - "SIMBAD outage note: global CDS SIMBAD outage following the Dec 7, 2026 CDS Strasbourg cybersecurity incident; VizieR failed over to CFA Harvard/IDIA"
  result: >-
    Zero star-cluster matches across 67,080 unified clusters, 17 star-level VizieR tables (0/11
    overlaps), arXiv, Zenodo, and CrossRef (nearest catalog cluster cwnu2045 at 19.93', dPM=1.049,
    zero bridge: toward=74 vs away=91). Prior cloud/IRAS/CO records are credited: IRAS 08137-2831 /
    WB89 1108 (CO V_LSR=+37.15/+37.32 km/s), Avedisova 247.83+3.57, AKARI FIS 0815491-283959, and
    2MASX J08154918-2840191 (z=NaN; likely compact nebula/YSO). Sunada+07 Seq 823 is a confirmed
    H2O maser NON-DETECTION. SIMBAD was offline during the Dec 2026 CDS outage (recheck post-outage).
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/mitra-cluster/radial_profile.csv", "x": "r_mid_arcmin", "y": ["density_per_arcmin2"], "err": "err_per_arcmin2", "by": "population", "log": "xy"}
    mode: "scatter"
    x_label: "Radius from Mitra center (arcmin)"
    y_label: "Surface density (stars/arcmin²)"
    x_log: true
    y_log: true
    series:
      - label: "Cluster-PM (dPM <= 0.25 mas/yr)"
        style: points
        points:
          [[0.25, 5.093, 2.5465], [0.675, 3.3684, 1.5064], [1.175, 0.2084, 0.2084], [2, 0.3979, 0.1779], [3.25, 0.4244, 0.1177], [5.25, 0.3274, 0.063], [8.25, 0.2976, 0.0405], [13, 0.2632, 0.0232]]
      - label: "Non-PM field (dPM > 1.5 mas/yr)"
        style: points
        points:
          [[0.25, 6.3662, 2.8471], [0.675, 5.3894, 1.9054], [1.175, 9.169, 1.3823], [2, 10.1063, 0.8968], [3.25, 10.9694, 0.5984], [5.25, 11.3258, 0.3706], [8.25, 12.0103, 0.2573], [13, 11.8224, 0.1553]]
---

## Plain-language summary

We report **Mitra**, named after the Vedic solar Aditya of light and celestial covenant, a candidate compact young star cluster glowing dimly in orange-red light deep inside an opaque dark dust cloud roughly 13,300 light-years away in northern Puppis. Nine co-moving stars packed within less than an arcminute pierce the dust wall in near-infrared and red optical imaging, with no prior star-cluster catalog entry.

## Introduction

Deeply embedded outer-disk clusters at `|Z| > 200 pc` escape optical catalogs when parental molecular clouds extinguish blue starlight and leave only far-infrared point sources. Mitra (`GDR4 J0815-2840`) sits `2.15'` southwest of the `PGCC G247.83+3.61` centroid (`9.78' × 4.38'`, `S/N = 16.12`, `T_dust = 15.61 K`), `0.58'` from `IRAS 08137-2831` / `WB89 1108` / `Avedisova 247.83+3.57` (CO `V_LSR = +37.15 ± 0.02` / `+37.32 km/s`, `d_kin = 2.78 kpc` vs flat rotation `+46.37 km/s` at `4.08 kpc`), and `0.87'` from `AKARI FIS 0815491-283959`, isolated from `cwnu2045` (`19.93'`, `dPM = 1.049`, corridor `74` toward vs `91` away).

## Methods

From a zero-truncation `r = 16'` ESA Gaia DR4 cone (`17,841` rows, `G <= 21.0`, `16,271` quality-pass: `RUWE < 1.4`, `vis >= 14`, `astrometric_params >= 31`, `unreliable_astrometry = False`, `unreliable_g_photometry = False`), we selected stars within `dPM <= 0.25 mas/yr` of `(-2.8521, +2.8320) mas/yr`. Against the `4'–16'` annulus (`n_bg = 210` full, `180` strict `< 2.5"`), we evaluated exact Li & Ma (1983), raw binomial, hypergeometric (`p_hyp`), and Gamma-Poisson (`p_prop`) probabilities penalized by `×79,600` trials, checked with Gaia DR3 (`r = 8'`), PS1 DR2, SkyMapper DR4, 2MASS, AllWISE, `DECaPS2 r/z` FITS counts, and MIST v1.2 isochrones.

## Results

Mitra packs `9` DR4 stars in `r <= 0.85'` (`0` pairs `< 2.0"`, `r50 = 0.52' = 0.62 pc`, `b/a = 0.671`; `11` in `r <= 2.10'`), peaking at `5.09 ± 2.55 arcmin⁻²` (`18.3×` background; non-PM `0.46–1.02×`). Full `n = 9` hits `Z_raw/dust = +5.54/+6.56σ`, `p_prop = 6.71×10⁻¹⁰` (`p_LEE = 5.34×10⁻⁵`; auditor `5.01×10⁻⁵`), `p_hyp_LEE = 1.47×10⁻⁴`, and `p_bin_raw_LEE = 2.41×10⁻³` **without `dfac`** (`LOO-1 = 8.60–8.91×10⁻⁴`; `21/30` grid `< 10⁻⁴`, `11/30` `LEE < 0.05`). Removing only `0.431"` binary `5692780448486081920` (`χ_PMa = 3.19`)—keeping `2MASS` anchor `5692780448486042112` (`nn = 2.303"`, `ipd = 0`, `RUWE = 1.005`, `χ_PMa = 0.26`, `2MASS 08155071-2840333`, `AAA, Cflg = 000, Q = −0.30, H−Ks = 0.74`)—gives clean `n = 8`: `p_prop_LEE = 9.24×10⁻⁴`, `p_hyp_LEE = 2.51×10⁻³`, `p_bin_raw_LEE = 3.33×10⁻²`, `LOO-1 = 1.49×10⁻²`. Strict `< 2.5"` `n = 7` gives `p_prop_LEE = 3.37×10⁻³` (`p_hyp_LEE = 8.69×10⁻³`).

| Subset (`members.csv`) | `N` | `ϖ_corr` (mas) | `χ²_red` | `d` (kpc) | `pmra / pmdec χ²_red` |
|---|---:|---:|---:|---:|---|
| Full `r <= 0.85'` (`all_9`) | 9 | +0.2449 ± 0.0277 | 0.28 | 4.08 ± 0.46 | `7.48 / 6.58` |
| Clean (`no_0p43_pair_8`) | 8 | +0.2476 ± 0.0414 | 0.32 | 4.04 ± 0.67 | `1.92 / 3.26` |
| Strict `< 2.5"` (`n = 7`) | 7 | +0.2483 ± 0.0423 | 0.38 | 4.03 ± 0.69 | `2.14 / 3.20` |
| Reddened (`red_6`, `BP−RP > 2`) | 6 | +0.2538 ± 0.0990 | 0.45 | 3.94 ± 1.54 | `0.17 / 0.90` |

DR3 recovers `11/11` stars (`Z_dust = +4.14` at `0.75'` `dPM <= 0.25`; `+4.25σ` at `1.00'` `dPM <= 0.35`). `DECaPS2 g/r/z` shows an orange-red knot inside a dark cloud: `r` drops to `30` vs `46.8 ± 7.0` (`Z = −2.38σ`), recovering in `z` to `59` vs `59.6 ± 10.8` (`Z = −0.06σ`; `BP−RP > 2.0`: `12` vs `6.51`, `1.84×`). Reddening vectors lock in PS1 DR2 (`BP−RP` vs `i−z`: `r = +0.926, p = 4.4×10⁻⁵`) and SkyMapper (`r = +0.958, p = 0.042`). MIST v1.2 `red_6` fits give `~5–10 Myr` (`A_V = 5.25–6.00 mag`, `med χ² = 0.116–0.142`).

## Discussion

Four disclosures apply. (1) **Correction: `Sunada+07` (`J/PASJ/59/1185`) `Seq 823` (`IRAS 08137-2831`) is a confirmed H₂O maser NON-DETECTION** (`n_Seq = ""`, `table2/3` empty, `1σ = 0.40 / 0.20 Jy`); cloud/IRAS/CO sources are credited (`IRAS 08137-2831`, `WB89 1108`, `Avedisova 247.83+3.57`, `AKARI FIS 0815491-283959`, `2MASX J08154918-2840191` [`z = NaN`]; `0` cataloged clusters). (2) **`0` confirmed core DR4 RVs**: foreground `2.3 kpc` SB `5692782033336282624` (`r = 1.71', G = 14.41, ϖ_corr = 0.433, RV = +71.26 ± 12.95 km/s, rv_uwe = 3.88`) is excluded. (3) Full `n = 9` puts `88.9%` of parallax weight on `0.431"` binary `5692780448486081920` (`G = 16.61`, `DSC_gal = 0.981`) + low-reddening rim star `5692779696874081664` (`G = 17.32, A_G = 1.25`), giving `pm χ²_red = 7.48 / 6.58` (`1.92 / 3.26` at `n = 8`); `red_6` confirms `d = 3.94 kpc` (`0.07σ` from `5692779696874081664`) with `pm χ²_red = 0.17 / 0.90`. (4) `0/4` core members pass `AllWISE ccf[:2] == "00"` (`IRAS 08137-2831` halo); strict `n = 7` yields `p_bin_raw_LEE = 0.154` / `LOO-1 = 0.0603` (`p_prop_LEE = 3.37×10⁻³`); `W0.3'` shift `= 0.603`; `CMD MC p_iqr = 0.410`; PS1 `Dec = −28.7°` PSF/Kron scatter (`5/11 < −0.1`, `1 gMeanPSFMagErr = NaN`, Gaia DSC `0` galaxies among all `10` unblended members [only excluded `0.431"` pair `5692780448486081920` carries `DSC_gal = 0.981`], SkyMapper `1`); `DECaPS2` TAP and CDS SIMBAD were offline (recheck post-outage). Deep NIR imaging and spectra are the decisive next test.
