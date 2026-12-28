---
id: gaia-dr4-rv-vet-24-short-period-orbits
name: HD 9540
batch_count: 24
short_description: '24 short-period Gaia DR4 substellar orbits clash with Gaia RVs; HD 9540 and HIP 14614 are refuted on HIRES/HARPS.'
claim: 'Self-consistency vetting of 346 short-period (P < 200 d) substellar (M2 < 0.08 Msun) Gaia DR4 astrometric orbits (13,456 RVS summary transits; 0/346 gold_sample) flags 31 nominal and 24 surviving an i +/- 3 sigma inclination floor (all rv_used = 3). On 890/893 real RvsEpochParametersSingle epoch RVs (24 flagged stars only), point-estimate discrepancies span 6.2-183.1 sigma; native DR4 correlated-covariance optimization (d_M <= 3.0, r_p >= 2 R_*) keeps 11/24 >= 5 sigma sampled and drops 7/24 < 3 sigma. Archival ground-based RVs refute HD 9540 (Rosenthal+21, 34 Keck/HIRES RVs, max(|K|+3 sigma) = 14.62 m/s OLS / 14.52 m/s jittered WLS vs 7,215.38 m/s) and HIP 14614 / HD 19518 (Trifonov+20, 35 HARPS RVs, 8.12 m/s common-slope vs 1,940.21 m/s, 72/72 post-split recovery; HARPS-03 FWHMDRS confound disclosed); HIP 4801 remains uncorroborated.'
claim_type: null-result
kind: astrometric-companion-refutation
uat:
  - Astrometric binary stars
  - Brown dwarfs
  - Radial velocity
  - Exoplanet detection methods
moving: false
discoverer: 'Kartik Hulmukh (@Kartik24Hulmukh)'
discovered_date: '2026-12-19'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  scale_label: '60" across'
  figure: null
  figure_caption: null
coords:
  ra_deg: 23.317323730196808
  dec_deg: -24.178730910415926
  epoch_mjd: null
identifiers:
  - HD 9540
  - HIP 7235
  - Gaia DR4 5038817840251308288
  - HD 31560 (Gaia DR4 4879850208590379904)
  - HIP 14614 (HD 19518, Gaia DR4 31251045334952960)
  - HIP 4801 (Gaia DR4 2359289449102200192)
  - TOI-1416 (Gaia DR4 1491634483976350720)
summary_rows:
  - label: sample audited
    value: '24 / 346 orbits flagged (31 nominal)'
    dim: 'P < 200 d, M2 < 0.08 Msun, n_rv >= 15; 0/346 gold_sample'
  - label: lead (HD 9540)
    value: 'HIRES <= 14.62 m/s vs 7,215 m/s'
    dim: '34 RVs (22.3 yr, 493x below); DR4 cov <= 83.9 sigma (TI_8D)'
  - label: HD 31560 (prior art)
    value: 'DR4 cov <= 86.2 sigma (TI_8D)'
    dim: 'Independently refuted by Mulay (@thehimalayanleo): HIRES <= 8.75 m/s'
  - label: HIP 14614 (HD 19518)
    value: 'HARPS <= 8.12 m/s vs 1,940 m/s'
    dim: '35 RVs (239x below, 72/72 rec); HARPS-03 FWHMDRS r=+0.947 caveat'
  - label: HIP 4801
    value: 'UNCORROBORATED on ground RVs'
    dim: '1 III/252 RV + 2 DACE HARPS15 (3.89 d); DR4 cov <= 23.0 sigma'
  - label: DR4 cov split
    value: '11/24 >= 5 sigma · 7/24 < 3 sigma'
    dim: 'd_M <= 3.0, r_p >= 2 R_* optimizer upper bounds (10-dp replay)'
viewer_data:
  export_pill: 'HD 9540 · 34 Keck/HIRES RVs vs Gaia DR4 +/-7,215 m/s bound'
  plot:
    mode: timeseries
    title: 'HD 9540 barely moves over 22.3 yr vs Gaia DR4 +/-7,215 m/s floor'
    x_label: Year
    y_label: 'Keck/HIRES RV minus instrument offset (m/s)'
    y_ref: 0
    series:
      - label: 'HD 9540, HIRES pre-2004 (k, 11 RVs)'
        color: '#0891b2'
        style: points
        points:
          - [1996.7734, 7.05, 1.44]
          - [2001.7618, 4.34, 1.81]
          - [2001.767, 1.02, 1.65]
          - [2001.8493, -10.65, 1.97]
          - [2001.8956, 0.01, 1.66]
          - [2002.5834, 9.49, 1.88]
          - [2002.657, 1.0, 1.77]
          - [2002.6598, 1.31, 1.67]
          - [2002.8182, -2.98, 1.66]
          - [2003.528, -2.71, 1.72]
          - [2003.7825, -7.91, 1.71]
      - label: 'HD 9540, HIRES post-2004 (j, 23 RVs)'
        color: '#2563eb'
        style: points
        points:
          - [2004.6368, 8.73, 1.2]
          - [2004.817, 1.54, 1.15]
          - [2004.817, 1.27, 1.24]
          - [2004.9152, 6.72, 1.18]
          - [2005.0767, 7.53, 1.03]
          - [2006.6763, 16.11, 1.1]
          - [2008.563, -3.15, 1.18]
          - [2008.6504, 15.02, 1.2]
          - [2010.5888, 4.8, 1.2]
          - [2012.6067, 9.96, 1.53]
          - [2014.6191, -4.47, 1.56]
          - [2016.0691, -2.48, 1.52]
          - [2016.5794, -7.6, 1.33]
          - [2017.0217, -7.79, 1.26]
          - [2017.5486, -5.12, 1.4]
          - [2017.576, -2.87, 1.43]
          - [2017.576, -2.82, 1.39]
          - [2017.6308, -5.01, 1.3]
          - [2017.6742, -7.88, 1.39]
          - [2017.98, -8.83, 1.49]
          - [2018.578, -5.19, 1.52]
          - [2018.7585, -3.0, 1.49]
          - [2019.0699, -5.58, 1.58]
      - label: 'Gaia DR4 K1,3sigma lower bound (+7,215.4 m/s)'
        color: '#dc2626'
        style: line
        points:
          - [1996.5, 7215.38]
          - [2019.5, 7215.38]
      - label: 'Gaia DR4 K1,3sigma lower bound (-7,215.4 m/s)'
        color: '#dc2626'
        style: line
        points:
          - [1996.5, -7215.38]
          - [2019.5, -7215.38]
reproduce:
  command: 'python3 findings/code/gaia-dr4-rv-vet-24-short-period-orbits/verify_archival_ground_rvs.py'
  files:
    - path: findings/code/gaia-dr4-rv-vet-24-short-period-orbits/verify_archival_ground_rvs.py
      label: 'Reproduces archival ground-RV and activity-decorrelation analyses from bundled hd9540_hires_34.csv and hip14614_harps_35.csv only (full Gaia DR4 census & covariance replay lives in pinned gaia-dr4-rv-vet v0.1.8)'
    - path: findings/code/gaia-dr4-rv-vet-24-short-period-orbits/archival_ground_rv_results.json
      label: 'Derived HD 9540 and HIP 14614 ground-RV and activity-decorrelation metrics'
    - path: findings/code/gaia-dr4-rv-vet-24-short-period-orbits/hd9540_hires_34.csv
      label: 'HD 9540 Keck/HIRES RVs (Rosenthal+21, VizieR J/ApJS/255/8/table6, CPS=9540a)'
    - path: findings/code/gaia-dr4-rv-vet-24-short-period-orbits/hip14614_harps_35.csv
      label: 'HIP 14614 / HD 19518 HARPS RVs (Trifonov+20, VizieR J/A+A/636/A74/rvbank)'
    - path: findings/code/gaia-dr4-rv-vet-24-short-period-orbits/dr4_31_flagged.csv
      label: '31 nominal / 24 3-sigma flagged Gaia DR4 short-period substellar orbits'
    - path: findings/code/gaia-dr4-rv-vet-24-short-period-orbits/dr4_24_cov_stress.json
      label: 'Native DR4 correlated-covariance stress test (10-dp best_u_std)'
    - path: findings/code/gaia-dr4-rv-vet-24-short-period-orbits/dr4_24_epochs.json
      label: '890/893 Gaia DR4 RvsEpochParametersSingle epoch RVs for the 24 flagged stars'
    - path: findings/code/gaia-dr4-rv-vet-24-short-period-orbits/summary.json
      label: 'Census counts and summary statistics (gaia-dr4-rv-vet v0.1.8)'
  repo: 'https://github.com/Kartik24Hulmukh/gaia-dr4-rv-vet/tree/v0.1.8'
  data_inputs: 'Scope of reproduce.command: archival ground-RV and activity-decorrelation analyses from bundled hd9540_hires_34.csv and hip14614_harps_35.csv only (requires numpy). Full Gaia DR4 346-orbit census and 24-star 10-dp correlated-covariance forward replay live in the pinned gaia-dr4-rv-vet v0.1.8 release. Sources: ESA Gaia DR4 TAP (nss_two_body_orbit, nss_masses, all_source_rvs) and CDN RvsEpochParametersSingle Parquet shards (lengths 3-7); VizieR J/ApJS/255/8/table6 (Rosenthal+21) and J/A+A/636/A74/rvbank (Trifonov+20).'
credit:
  observed_by: 'ESA Gaia (DPAC); W. M. Keck Observatory HIRES (California Legacy Survey); ESO HARPS'
  measured_by: 'Gaia Collaboration (DR4); Rosenthal et al. (2021); Trifonov et al. (2020); Kartik Hulmukh (gaia-dr4-rv-vet v0.1.8)'
  found_by: 'Kartik Hulmukh (@Kartik24Hulmukh); prior independent refutations credited to Ajinkya Mulay (@thehimalayanleo, HD 31560) and Richard Atkinson (@RichardAtCT, TOI-1416)'
data:
  survey: 'Gaia DR4, Keck/HIRES (CLS), ESO HARPS (RVBank)'
  release: 'Gaia DR4 (2026-12-02); Rosenthal+21 (ApJS 255, 8); Trifonov+20 (A&A 636, A74)'
  usage_rules: 'Public archival data. Content licensed CC BY 4.0; code licensed MIT. No proprietary ESO Prog 117.2A94.002 frames are included.'
known_check:
  date: '2026-12-23'
  sources:
    - 'ESA Gaia DR4 dr4-known-issues page (0 entries for this internal RV check on 2026-12-23; 37 entries; cf. Sahlmann+26 arXiv:2612.02820 [A&A accepted] and OpenOrbit El-Badry+26 arXiv:2612.30798)'
    - 'Segransan et al. (2026, arXiv:2612.06171): confirms gold_sample requires 300 <= P < 3000 d and OrbitalAlternative-only (0/346 overlap)'
    - 'Sozzetti et al. (2026, arXiv:2612.15775, p. 14): independently flags TOI-1416 as spurious'
    - 'Skydex prior entries: Ajinkya Mulay (@thehimalayanleo, gaia-dr4-bdasoi-00278-00101-refuted, commit 314d71c, HD 31560); Richard Atkinson (@RichardAtCT, gaia-dr4-known-planet-hosts-census, commit 2164fae, TOI-1416 dlnL=7.7)'
    - 'Skydex concurrent sweeps (checked 2026-12-28): Wentao Li (#3515, merge e29ab5ec68d61944c49072211b639d24a0b98573, 2026-12-24, no Zenodo DOI), Mitra & Cao (#3766, 10.5281/zenodo.25640099, 2026-12-25, TOI-1416), and Wentao Li (#4512, merge 8441ee9f12d4b1bd96180cba712842a34db3bbc5, 2026-12-27T21:54:54Z, 10,572-row refuted.csv covering all 7 benchmark stars; omits NssTwoBodyOrbitSupp at pipeline.py:31). Prior deposit: gaia-dr4-rv-vet Concept DOI 10.5281/zenodo.25400847 (initial v0.1.0: 10.5281/zenodo.25400848, pub_date 2026-12-19; v0.1.9 prep pending tag/PyPI).'
    - 'VizieR/DACE/ESO ObsCore archival queries (2026-12-19 to 2026-12-20): HD 9540 (Rosenthal+21 34 HIRES; ESO 17 CORALIE, 3 FEROS [2 HD9540 + 1 Gl59A], 2 UVES obs 2026-09-10 rel 2027-09-10 Prog 117.2AZW.001, 1 PIONIER visibility 2019-12-13 [1 arcmin cone]; DACE: 4 CORAVEL RVs [3,514 d, err 280-310 m/s]); HIP 14614 (Trifonov+20 35 HARPS; DACE: 40 RVs [28 HARPS03, 7 HARPS15, 4 SOPHIE 23.0 d, 1 ELODIE]; ESO 35 public HARPS + 4 proprietary HARPS/NIRPS obs 2026-11-05 rel 2027-11-05 Prog 117.2A94.002); HIP 4801 (1 III/252 RV + 2 public ESO HARPS 2016-09-16/20, 3.89 d; J/A+A/683/A125/table4)'
  result: 'HD 31560 and TOI-1416 have prior independent refutations (credited); no prior ground-RV refutation of HD 9540 or HIP 14614 was found, and HIP 4801 remains uncorroborated.'
reported_to:
  - 'ESA GAIASD-1346 (closed 2026-12-21; classed under documented GDR4 caveats—triples, twins, or spurious/aliased orbits, Ch. 11.2.5/11.3.1/11.3.5; non-Gaia observational evidence noted as outside DPAC remit)'
---

## Plain-language summary
Short-period astrometric companions in Gaia DR4 should swing their host stars back and forth by several kilometres per second, yet 24 of 346 catalogued orbits show nearly flat Gaia radial velocities (RVs) and 11 stay strongly discrepant even across Gaia's own correlated orbit uncertainties. Archival Keck/HIRES and HARPS spectra independently rule out the Gaia orbits around HD 9540 and HIP 14614 by factors of 493x and 239x, while HIP 4801 remains uncorroborated from the ground.

## Introduction
Purely astrometric `Orbital` (`3,411,353` rows) and `OrbitalAlternative` (`132,616` rows) solutions in Gaia DR4 carry null `semi_amplitude_primary`. This batch audit screens the `346` unique `P < 200 d`, `M2 < 0.08 Msun`, `n_rv >= 15` orbits (`13,456` RVS summary transits; `0/346` enter `gold_sample`) to isolate spurious short-period candidates from solutions allowed by inclination or eccentricity covariance.

## Methods
Each orbit is vetted against `gaiadr4.all_source_rvs` using `m2_lower` (ESA's 16th percentile, 1 sigma) and a worst-case `i +/- 3 sigma_i` floor, then checked against `890/893` real `RvsEpochParametersSingle` epoch RVs (24 flagged stars only; all `rv_used = 3`, `0` SB2) and native DR4 correlation-scaled covariance optimization (`TI_8D` / `Campbell_7D` / `5D`, `d_M <= 3.0`, `r_p >= 2 R_*`, 10-dp `best_u_std` forward replay). Independent ground-RV checks run 72-phase eccentric Keplerian scans with `k`/`j` or May-2015 HARPS fiber-split offsets and 72-phase signal injection-recovery, plus simultaneous and two-step linear `FWHMDRS`/`dLW` decorrelation on `HD 19518` (`HIP 14614`).

## Results
Thirty-one of 346 orbits flag nominally and 24 survive `i +/- 3 sigma_i` (`6` `Orbital`, `18` `OrbitalAlternative`, `3` EC, `5` `strict_sample`). Under native DR4 covariance (`optimizer upper bounds`), `11/24` remain `Delta chi^2 >= 25` (`>= 5 sigma`) across sampled points and `7/24` drop below `Delta chi^2 = 9` (`< 3 sigma`), including `TOI-1416` (`<= 8.72`, `2.95 sigma`).

| Star (`Gaia DR4 source_id`) | `P` (d) | DR4 `min Delta chi^2` (`<=`) | Ground RV test (`max(|K|+3 sigma)`) | Status |
|---|---|---|---|---|
| HD 9540 (`5038817840251308288`) | 4.55 | `<= 7,047` (`83.9 sigma`) | HIRES 34 RVs: `14.62 m/s` OLS / `14.52` jittered WLS vs `7,215.38` (`72/72` rec) | Refuted (`493x–497x` below) |
| HD 31560 (`4879850208590379904`) | 1.58 | `<= 7,436` (`86.2 sigma`) | HIRES `<= 8.75`, HARPS `<= 137.71 m/s` (Mulay `@thehimalayanleo`) | Refuted (prior art) |
| HIP 14614 (`31251045334952960`) | 29.22 | `<= 255.5` (`16.0 sigma`) | HARPS 35 RVs: `8.12 m/s` common-slope vs `1,940.21` (`72/72` post-split) | Refuted (`239x`; caveat below) |
| HIP 4801 (`2359289449102200192`) | 51.32 | `<= 531.3` (`23.0 sigma`) | 1 `III/252` RV + 2 `HARPS15` frames (`3.89 d` apart, `wrms = 3.23 m/s`) | `UNCORROBORATED` |
| TOI-1416 (`1491634483976350720`) | 12.50 | `<= 8.72` (`2.95 sigma`) | Spurious (Sozzetti+26 p. 14; `@RichardAtCT` `dlnL=7.7`); see follow-up PR | Refuted (prior art) |

## Discussion
Gaia summary selection and epoch checks share the same underlying RVS measurements, so only ground-based RVs provide independent confirmation. On `HIP 14614` (`HD 19518`), `HARPS-03` (`n=28`, `9.10 yr`) exhibits a `+4.242 +/- 0.199 m/s/yr` (`+21.3 sigma`) drift strongly correlated with `FWHMDRS` (`r=+0.9465`) and `dLW` (`r=+0.7184`, or `+0.9089` dropping one `dLW=+36.88` outlier): simultaneous OLS retains `+2.794 +/- 0.356 m/s/yr` (`+7.85 sigma`, `time+FWHMDRS`), `+3.861 +/- 0.246 m/s/yr` (`+15.70 sigma`, `time+dLW`), and `+2.741 +/- 0.385 m/s/yr` (`+7.12 sigma`, joint), whereas sequential two-step regression drops to `+0.504 +/- 0.258 m/s/yr` (`+1.96 sigma`, collinearity `r(FWHMDRS,t)=+0.905`). Meanwhile `HARPS-15` (`n=7`, `2.24 yr`) climbs `+6.496 +/- 0.762 m/s/yr` (`+8.53 sigma`) while `FWHMDRS` (`r=-0.562`) and `dLW` (`r=-0.690`) decline, so a long-period (`>>29 d`) outer trend remains open pending the 4 embargoed ESO HARPS/NIRPS frames (observed `2026-11-05`, release `2027-11-05`, `Prog 117.2A94.002`). Public `HD 9540` `j`-epoch `S`-values (`n=23`, `r=+0.8315` vs RV) explain its mild drift (`-0.994 +/- 0.193` to `-0.379 +/- 0.234 m/s/yr`, `-1.62 sigma`, after linear `S`-value decorrelation). Shifted-period checks at covariance-perturbed `(P_cov, e_cov, omega_cov)` still rule out both stars: `HD 9540` `cov_v015` `149.12 m/s` (`80.8x` below OLS / `107.7x` w/ `j` `S`), `DE_fixed_m1` `143.58 m/s` (`80.2x` / `103.5x`; unarchived-`u` DE `min <= 6,164.84 / 78.5 sigma`, replayable `<= 7,047.10` retained), and `HIP 14614` (`DRVmlcnzp`) `112.1x-112.9x` below joint-activity. Frontier 1 extensions (`200-300 d`: `120` unique / `103` evaluable; `gold_sample`: `1,800` unique) yield `0` `3 sigma` flags, and a `12/12` stratified control leaves `0/3` `rv_const_unflagged` above covariance while both `nominal_only` stars hold under 5-restart DE (`1408047170490549888 <= 78.45 / 8.86 sigma`; `2467805714845323904 <= 19.85 / 4.46 sigma`). `HIP 4801` needs multi-epoch ground RVs, and `dr4_346_census.json` (`653 KB`) lives in the pinned `v0.1.8` release rather than this PR. *(Separate follow-up lead, no ground RVs yet: `ORBITAL_M1` main-sequence `4452725881486785280` / `TIC 461409667`, `OrbitalAlternative TI_8D` `52.92 / 7.28 sigma`, `strict_sample=true`, `flags=0`.)* Split by `solution_type`, `AstroSpectroSBx` F2-rejected `flags` bits `49,54,55` hit `99/115` (`86.1%`) `Orbital` (`5/6` flagged vs `94/109` unflagged; `HIP 15255` adds bit `0`) and `0/231` (`0.0%`) `OrbitalAlternative` (`Gaia-ASOI-07053`: bit `40`). Among `OrbitalAlternative` at `SNR_3sigma >= 5`, `9/15` `P < 10 d` orbits flag vs `9/110` at `10-200 d` (Fisher `p = 1.02e-5`; `rv_p > 0.05`: `9/10` vs `9/18`, `p = 0.048`; `sig <= 7 & rv_p > 0.05`: `9/10` vs `8/16`, `p = 0.087`; cf. `Sahlmann+26`, `arXiv:2612.02820`, *A&A* accepted). Archival `HD 9540` `PIONIER` (`MJD 58830.13`, `theta_each = 0.283 mas`) disfavors a `q = 1` twin in `96.9%` (`Delta chi^2 > 9`) of DR4 draws (`3.9%` `< 0.30 mas`; cf. `OpenOrbit`, `El-Badry+26`, `arXiv:2612.30798`). ESA Helpdesk `GAIASD-1346` closed `2026-12-21` under documented GDR4 caveats (`Ch. 11.2.5, 11.3.1, 11.3.5`), with non-Gaia observational evidence noted as outside DPAC remit.

Independent cross-checks confirm that Skydex PR #4512 (`macrogrants/skydex`, merge commit `8441ee9f12d4b1bd96180cba712842a34db3bbc5`, merged `2026-12-27T21:54:54Z`; extending PR #3515, `e29ab5ec68d61944c49072211b639d24a0b98573`, merged `2026-12-24T19:04:15Z`, no Zenodo DOI) recovers all seven benchmark Gaia DR4 short-period refutations (`HD 9540`, `HD 31560`, `HIP 14614`, `HIP 4801`, `BD+16 3391`, `HD 204426`, and `HIP 108930`) inside its `10,572`-row `refuted.csv`, while omitting `NssTwoBodyOrbitSupp` (`pipeline.py:31`), refuting `0 / 1,800` `gold_sample=true` orbits, and missing high-`K1` `SB1` impostors (`u >> K10`) such as `Gaia-BDASOI-00622` and `Gaia-BDASOI-01517`, as well as borderline-`s0` main-table null `Gaia-BDASOI-00218` (`s0 = 0.1205`). Separately, Mitra & Cao (Skydex PR #3766, `2026-12-25`, `10.5281/zenodo.25640099`) independently corroborate the `TOI-1416` refutation. Initial priority for this audit rests with `gaia-dr4-rv-vet` `v0.1.0` (`10.5281/zenodo.25400848`, `2026-12-19`, Concept DOI `10.5281/zenodo.25400847`; `GAIASD-1346` closed `2026-12-21`; `v0.1.9` release prep pending tag/PyPI while bundled census files remain pinned to `v0.1.8`).

*(AI disclosure: Generative AI coding and writing assistants were used under direct author supervision for script drafting, copy-editing, and automated adversarial auditing; all ESA/VizieR/ESO retrievals, Keplerian fits, and verification scripts ran deterministically on public data, and the author takes full responsibility for this finding.)*

*(Content: CC BY 4.0; code: MIT. Scope: `reproduce.command` runs `verify_archival_ground_rvs.py` to reproduce the archival ground-RV and activity-decorrelation analyses from `hd9540_hires_34.csv` and `hip14614_harps_35.csv`; full Gaia DR4 census and 10-dp covariance forward replay live in pinned `gaia-dr4-rv-vet` `v0.1.8`. Full erratum changelog — incl. removing a misattributed `HD 9540` AAT `10.4 m/s` note belonging to `HD 17051` and `v0.1.5`–`v0.1.8` fixes for `252 / 2,160` length-7 ESA Parquet shards, Danby high-`e` Kepler convergence, SPDX packaging, upfront CORS/503 UI hint, `clearSelectedStar()` stale-chart/receipt reset, exact-bisection test replay, and `HD 9540` `DACE` `CORAVEL`/`PIONIER` metadata — is archived in `gaia-dr4-rv-vet`.)*
