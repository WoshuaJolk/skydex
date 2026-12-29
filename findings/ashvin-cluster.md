---
id: ashvin-cluster
name: "Ashvin (GDR4 J0413+5442)"
short_description: "Candidate compact reddened open cluster with twin K giants at 5.2 kpc in the outer Milky Way disk"
claim: >-
  We report Ashvin (GDR4 J0413+5442), a previously uncataloged candidate compact outer-disk open
  cluster behind the southern flank of Planck cold clump PGCC G149.39+2.65 (l = 149.443 deg,
  b = +2.591 deg, r50 = 0.49', 25 clean Gaia DR4 members within 2.0' at plx_corr = +0.1937 +/-
  0.0140 mas, 13.8 sigma, chi2_red = 1.40, d = 5.16 +/- 0.37 kpc). Independent main-sequence-only
  parallax (23 stars, +0.1927 +/- 0.0399 mas) locks onto two Ks = 10.17 K giants 1.71' apart
  with concordant radial velocities (-54.50 +/- 1.01 and -55.84 +/- 1.01 km/s, DR3-confirmed)
  inside a 43.7x core proper-motion spike backed by a +6.09 sigma Pan-STARRS1 point-source excess.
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
  cutout: "findings/assets/ashvin-cluster/cutout.webp"
  cutout_label: "Pan-STARRS1 DR1 i/r/g · 4.0' × 4.0' centered on Ashvin (N up, E left)"
  fov_arcsec: 240
  scale_label: "1' (~1.5 pc at 5.16 kpc)"
coords:
  ra_deg: 63.375337
  dec_deg: 54.706444
  epoch_mjd: null
identifiers:
  - "Ashvin (GDR4 J0413+5442)"
  - "GDR4 J0413+5442"
  - "Gaia DR4 276103351315743872"
  - "Gaia DR4 276103213876532864"
  - "2MASS J04134101+5441545"
  - "2MASS J04132923+5442064"
summary_rows:
  - label: Position & size
    value: "l = 149.443°, b = +2.591° · r50 = 0.49'"
    dim: "25 clean Gaia DR4 members (r <= 2.0'); 20 packed in r <= 0.75'"
  - label: Distance & orbit
    value: "d = 5.16 ± 0.37 kpc · R_GC = 12.83 kpc"
    dim: "ϖ_corr = +0.1937 ± 0.0140 mas (13.8σ, χ²r = 1.40); Z = +254 pc"
  - label: Parallax lock
    value: "MS 0.1927 ± 0.0399 vs Giants 0.1938 ± 0.0150"
    dim: "0.0011 mas (0.03σ) agreement; 23 faint MS stars (G > 18) vs 2 K giants"
  - label: Twin K-giant RVs
    value: "−54.50 ± 1.01 & −55.84 ± 1.01 km/s"
    dim: "Ks = 10.174 & 10.170; ΔRV = 1.34 km/s (0.93σ); FAP 4.5e−5 cond / 5.8e−7 LEE"
  - label: Dust & PS1 excess
    value: "43.7× PM spike · PS1 pt +6.09σ"
    dim: "4.73' S of PGCC G149.39+2.65; g−i −1.17 mag bluer than co-spatial field"
viewer_data:
  plot:
    made_from: {"file": "findings/code/ashvin-cluster/radial_profile.csv", "x": "r_mid_arcmin", "y": ["density_per_arcmin2"], "err": "err_per_arcmin2", "by": "population", "log": "xy"}
    mode: "scatter"
    x_label: "Radius from Ashvin center (arcmin)"
    y_label: "Surface density (stars/arcmin²)"
    x_log: true
    y_log: true
    series:
      - label: "Cluster-PM (dPM <= 0.25 mas/yr)"
        style: points
        points:
          [[0.375, 11.3177, 2.5307], [1.125, 0.3773, 0.2668], [2, 0.557, 0.2105], [3.25, 0.2285, 0.0864], [5, 0.2069, 0.0574], [8, 0.2885, 0.0379], [13, 0.2469, 0.0224]]
      - label: "Non-PM field (dPM > 1.5 mas/yr)"
        style: points
        points:
          [[0.375, 4.5271, 1.6006], [1.125, 3.9612, 0.8644], [2, 3.8197, 0.5513], [3.25, 3.983, 0.3606], [5, 4.6792, 0.2729], [8, 4.705, 0.153], [13, 4.5747, 0.0966]]
reproduce:
  command: "python3 findings/code/ashvin-cluster/analyze.py"
  files:
    - path: findings/code/ashvin-cluster/radial_profile.csv
      label: The numbers in the chart
    - path: findings/code/ashvin-cluster/analyze.py
      label: Recomputes 25-star astrometry, parallax lock, twin-giant RVs, and Li-Ma controls (stdlib only)
    - path: findings/code/ashvin-cluster/members.csv
      label: 25 spotless Gaia DR4 members (r <= 2.0', dPM <= 0.25, unreliable_astrometry = False)
    - path: findings/code/ashvin-cluster/members_multiband.csv
      label: Cross-matched Gaia DR4, PS1 DR2, 2MASS, AllWISE, and ap_rvs flags for all 25 members
    - path: findings/code/ashvin-cluster/results.json
      label: Unified parameters, PGCC geometry, null controls, PS1/dust tests, and audit caveats
  repo: null
  data_inputs: "ESA Gaia DR4 gaia_source & ap_rvs (r=16' cone, G<=21.0, plus 7.07 deg^2 giant control cone); Gaia DR3 (I/355/gaiadr3); Pan-STARRS1 DR2 (MAST); 2MASS PSC (II/246/out); AllWISE (II/328/allwise); Planck PGCC (J/A+A/594/A28); IRSA S&F 2011; MIST v1.2 isochrones."
credit:
  observed_by: "ESA Gaia (DPAC, DR4 & DR3); Pan-STARRS1; 2MASS; AllWISE"
  measured_by: "@ganesh2106, with AI-assisted blind astrometric search and vetting"
  found_by: "@ganesh2106"
data:
  survey: "Gaia DR4; Gaia DR3; Pan-STARRS1 DR2; 2MASS; AllWISE; Planck PGCC"
  release: "Gaia DR4 (gaia_source, ap_rvs); Gaia DR3; PS1 DR2; 2MASS PSC; AllWISE; PGCC"
  usage_rules: "All public archival data; no proprietary observations used."
known_check:
  date: "2026-12-29"
  sources:
    - "54,576-entry unified local cluster catalog (UCC2026, CCATS2026, Hunt & Reffert 2024, Bica et al. 2019, He et al. 2022–2026, Castro-Ginard 2020–2022, WISE HII V3.0, Theia, Camargo 2016, FSR07, Skydex)"
    - "74+ VizieR cluster/IR/embedded tables plus wildcard Open_Clusters/Associations/Infrared_clusters (r=10'), GAVO mwsce14a (r=30'), NED, OpenAlex/arXiv/Zenodo/web (including twin-giant 2MASS & Gaia IDs), and all Skydex findings/PRs"
    - "SIMBAD outage note: all 3 official CDS SIMBAD nodes offline/timing out globally following the Dec 7, 2026 CDS Strasbourg cybersecurity incident"
  result: >-
    Zero matches within 20' across all 54,576 unified cluster entries, 74+ VizieR tables, wildcard
    Open_Clusters, GAVO mwsce14a, literature IDs, and Skydex (nearest catalog cluster is
    HSC_1190 at 27.69', dPM = 0.59 mas/yr, dRV = 17.0 km/s). Zero classified galaxy/AGN/cluster
    hits in NED (only two unclassified 2013 AllWISE point sources within 15": J041330.22+544224.9
    at 2.2", 1.3" from stellar member 276103591834556160, and J041329.51+544235.2 at 13.0", both
    lacking ObjType/redshift). SIMBAD was globally unavailable due to the Dec 7, 2026 CDS
    Strasbourg cybersecurity outage and should be rechecked once CDS returns.
reported_to: "not yet"
---

## Plain-language summary

We report Ashvin, a candidate compact open star cluster about 16,800 light-years away in the outer Milky Way disk, hidden behind a patchy dust filament on the southern flank of a cold Planck cloud. Two twin K-type giant stars shining with nearly identical brightnesses, distances, and motions anchor twenty-three fainter blue-shifted stars packed tightly into less than two arcminutes.

## Introduction

Heavily reddened, compact outer-disk open clusters (`r50 < 1'`, `A_V ≈ 4–5 mag`) easily evade automated all-sky searches when foreground dust dims their main sequences to `G = 18–21` and differential reddening smears optical color–magnitude diagrams. Ashvin (`GDR4 J0413+5442`, named for the celestial twins of legend) emerged in a blind Gaia DR4 search behind the southern edge of `PGCC G149.39+2.65` (`4.73'` south of its `63.3865°, +54.7850°` centroid; `10.7' × 6.0'` envelope, `d_clump ≈ 0.44 kpc`).

## Methods

From a complete `r = 16'` Gaia DR4 cone (`G <= 21.0`, `8,681` rows), we selected clean astrometric sources (`unreliable_astrometry = False`, `RUWE < 1.1`, `visibility_periods_used >= 22`, `astrometric_params >= 31`) within `r <= 2.0'` and `dPM <= 0.25 mas/yr`, excluding one close blend. We validated the signal against exact Li & Ma (1983) likelihood-ratio statistics, an eight-cell `0.6 mas/yr` offset-PM ring, `×31,000` look-elsewhere-penalized velocity-shuffle nulls, independent Gaia DR3 astrometry, Pan-STARRS1 DR2 PSF photometry, 2MASS/AllWISE, a `7.07 deg²` giant control cone, and MIST v1.2 isochrones.

## Results

Ashvin comprises `25` spotless Gaia DR4 members inside `r <= 2.0'` (`22` within `1.5'`, `20` packed inside `0.75'`; `r50 = 0.49'`; all `vis = 28–33`, `RUWE = 0.950–1.036`, `~3.0` expected field interlopers at `2.0'` and `~0.4–0.6` at `0.75'`). The core reaches `11.32 ± 2.53 arcmin⁻²` (`43.7×` background; Li-Ma `+10.56σ` strict / `+10.39σ` audit grid at `0.75'`, `+7.79σ` strict / `+7.51σ` unadjusted at `2.0'`, `p_LEE = 2.2×10⁻⁸` across `×31,000` trials, and `+5.97σ` in Gaia DR3 alone), with `μ_α* = +0.2218 ± 0.0070`, `μ_δ = +0.2842 ± 0.0060 mas/yr`, and `ϖ_corr = +0.1937 ± 0.0140 mas` (`13.8σ`, `χ²_red = 1.40`, `d = 5.16 ± 0.37 kpc`, `R_GC = 12.83 kpc`, `Z = +254 pc`). Faint MS stars alone (`23` stars, `G > 18`: `+0.1927 ± 0.0399 mas`) match the twin K giants (`+0.1938 ± 0.0150 mas`) to **`0.0011 mas` (`0.03σ`)**.

| Twin K giant (`Gaia DR4` / `2MASS`) | `r` (') | `G` | `Ks` | `J−Ks` | `ϖ_corr` (mas) | `RV_DR4` (km/s) | `RV_DR3` (km/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `276103351315743872` / `J04134101+5441545` | 1.65 | 15.063 | 10.174 | 1.373 | +0.196 ± 0.021 | −54.50 ± 1.01 | −55.97 ± 1.89 |
| `276103213876532864` / `J04132923+5442064` | 0.31 | 15.160 | 10.170 | 1.387 | +0.192 ± 0.021 | −55.84 ± 1.01 | −57.02 ± 1.79 |

The twin giants (`1.71'` apart, `RV_wmean = -55.17 ± 0.72 km/s`, `χ²_red = 0.87`) carry empirical false-alarm probabilities of `4.5×10⁻⁵` conditional and `5.8×10⁻⁷` unconditional LEE-corrected (`×310`). Inside `r <= 0.75'`, non-PM field density stays flat (`0.83–1.02×`) while non-PM colors redden by `+1.21 mag` in PS1 `g-i` (`p = 2.9×10⁻⁵`), ruling out a dust hole. Simultaneously, cluster-PM stars are `-1.17 mag` bluer in `g-i` (`p = 2.5×10⁻⁴`) and `-0.24 mag` bluer in `i-z` (`p = 7.5×10⁻⁵`), with a `+6.09σ` Li-Ma point-source-only PS1 excess (`71` vs `30.8`, `0` AllWISE AGN), matching a `~250–350 Myr` MIST v1.2 isochrone at `A_V ≈ 4.6–5.2 mag` (`[Fe/H] = -0.25` to `0.00`).

## Discussion

Five caveats merit transparency. First, one blended member (`Gaia DR4 276103007719004928`, `unreliable_astrometry = True`, `ipd_frac_multi_peak = 18`, `vis = 18`, `C* = 2.903`, `0.62"` neighbor) was excluded from all tables and fits. Second, raw optical MS scatter is broad (`p = 0.17–0.50`; PS1 `g-i p_IQR = 0.026` at `r <= 1.5'`) owing to strong localized differential extinction (`ΔA_V ≈ 1.5–2.0 mag`, `(r-i)` vs `(i-z)` dust-vector `r = 0.796, p = 1.3×10⁻⁴`), and faint `GSP-Phot` fits suffer `Teff–A_G` degeneracy at `G > 19.3`. Third, the `G = 15.1–18.05` upper MS is empty, consistent with Kroupa IMF sampling (`~1.5–2.2` stars expected). Fourth, Giant 2's DR4 `ap_rvs` spectrum carries `fluxNoise = 3, extrapol = 2` (`1.2σ` `[M/H]` agreement with Giant 1, not a conflict). Fifth, SIMBAD was offline during the December 2026 CDS outage and warrants a recheck once restored; medium-resolution RVs of `5–10` `G = 18.05–19.4` MS members will decisively confirm 6D membership.
