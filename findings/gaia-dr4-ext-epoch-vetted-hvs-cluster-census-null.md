---
id: gaia-dr4-ext-epoch-vetted-hvs-cluster-census-null
name: Whole-Sky Gaia DR4 × Five-Survey External Spectroscopy Raw-Epoch-Vetted Hypervelocity & Cluster-Escaper Census
short_description: 'Gaia DR4 (84.3M RVS) x 19k 5-survey raw-epoch HVS & cluster-escaper census: 0 confirmed new (2 open leads)'
claim: A whole-sky three-potential (MWPotential2014, McMillan2017, Irrgang2013 Model I plus moving LMC) 6D census combining 59,624,428 clean Gaia DR4 RVS stars (including 22,497,040 at G >= 15.5) with 13,357 Gaia DR4-matched extreme-RV stars from DESI DR1, SDSS DR17, LAMOST DR11, APOGEE DR17, and GALAH DR4—vetted directly on raw Gaia DR4 RvsMeanSpectrum, 66-month RvsEpochParametersSingle, 10-fold EpochAstrometry jackknives, and sub-250 mas EpochImage LSF tests—finds zero confirmed new hypervelocity stars or cluster escapers (95% CL raw N_95 < 3.00; 0/111 real-sky control FPs), zero past-versus-future encounter excess (Sgr A* unbound 0:1, GCs 260:236, OCs 645:684), and two unconfirmed open follow-up leads.
claim_type: null-result
kind: hypervelocity-star-search
moving: false
hunt: galactic-centre-cluster-hvs
uat:
- Hypervelocity stars
- Globular star clusters
- Open star clusters
- Galactic center
- Milky Way dynamics
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-29'
reported_to: not yet
viewer: figure
images:
  figure: findings/assets/gaia-dr4-ext-epoch-vetted-hvs-cluster-census-null/figure.webp
  figure_caption: "Whole-sky Gaia DR4 + 5-survey external HVS & 3,387-OC traceback audit: symmetric -t/+t ratios, 46 vetted finalists, and N=60 CIs."
summary_rows:
- label: Whole-sky census
  value: 59,624,428 clean DR4 RVS (22.5M at G>=15.5) + 13,357 Ext×DR4
  dim: Integrated [-150, +150] Myr across MWPotential2014, McMillan2017, Irrgang2013 + moving LMC against Sgr A*, 165 GCs, 3,387 OCs
- label: Verdict & bounds
  value: Calibrated null (0 confirmed new; 2 open follow-up leads)
  dim: 25/33 DR4 RVS finalists vetoed on raw epochs/spectra/jackknife; 0/111 real-sky FP (<3.27% 95% CP); raw N_95 < 3.00
reproduce:
  command: python3 -I findings/code/gaia-dr4-ext-epoch-vetted-hvs-cluster-census-null/reproduce.py
  files:
  - path: findings/code/gaia-dr4-ext-epoch-vetted-hvs-cluster-census-null/reproduce.py
    label: Pure-stdlib offline verification script checking census funnel, symmetric null ratios, 46 vetted finalists digest, N=60 injections, and N=111 controls
  - path: findings/code/gaia-dr4-ext-epoch-vetted-hvs-cluster-census-null/census_summary.json
    label: Selection counts, symmetric past/future encounter counts, open leads, and finalists file digest
  - path: findings/code/gaia-dr4-ext-epoch-vetted-hvs-cluster-census-null/finalists_vetted.csv
    label: 46-row forensic vetting ledger (33 Gaia DR4 RVS + 13 external-spectroscopy × Gaia DR4 finalists)
  - path: findings/code/gaia-dr4-ext-epoch-vetted-hvs-cluster-census-null/calibration_summary.json
    label: Synthetic N=60 injection-recovery (500-1000 km/s), N=111 real negative controls, and N=40 impostor veto calibration
  data_inputs: Public ESA Gaia DR4 (GaiaSourceWithRv, GaiaSource, AllSourceFlags, SpuriousSignal, ApRvs, ApChem, NSS, RvsMeanSpectrum, RvsEpochParametersSingle, EpochAstrometryGoldenSample, EpochImageGoldenSample), DESI DR1, SDSS DR17, LAMOST DR11, APOGEE DR17, GALAH DR4, Baumgardt & Vasiliev (165 GCs), and Hunt & Reffert (2024; 3,387 OCs).
credit:
  observed_by: ESA Gaia DR4, DESI DR1, SDSS DR17, LAMOST DR11, APOGEE DR17, and GALAH DR4
  measured_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)'
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
data:
  survey: Gaia DR4 × DESI DR1 × SDSS DR17 × LAMOST DR11 × APOGEE DR17 × GALAH DR4
  release: ESA Gaia DR4 (Dec 2026), DESI DR1, SDSS DR17, LAMOST DR11, APOGEE DR17, GALAH DR4
  usage_rules: Public archival data only
known_check:
  date: '2026-12-29'
  sources:
  - 1,981 unique Gaia source_ids (3,159 entries) from all 27 prior Skydex HVS submissions plus classic/VizieR HVS catalogs (Brown+, Koposov+, Shen+, El-Badry+, Marchetti+, Li+, Huang+)
  - Live online VizieR, Zenodo, arXiv full-text, OpenAlex, and Skydex prior-art gate across all surviving leads
  result: Extends five prior Skydex HVS/RVS audits — gaia-dr4-sgra-ejection-asymmetry-null (2026-12-17), galah-dr4-gaia-dr4-multipotential-cluster-hvs-null (2026-12-18), gaia-dr4-bright-gc-sgra-escaper-census-null (2026-12-19, restricted to G < 15.5 with 0 OCs), gaia-dr4-high-rv-signal-audit (2026-12-24, Wentao Li), and apogee-brackett-velocity-tail (2026-12-25, Wentao Li) — into the faint G >= 15.5 DR4 RVS sky (22.5M stars), 19,009 five-survey external spectra, all 3,387 open clusters, and raw RvsMeanSpectrum/EpochAstrometry-jackknife/EpochImage vetting. Zero prior HVS/GC discovery overlap on surviving open leads Gaia DR4 1156797184311417856 (appears only in Zhang+2023 LAMOST DR8 K-giant distance catalog J/AJ/165/224/table1; 0 live CfA VizieR VSX hits) and 6667180198617444992 (0 catalog/VSX/paper hits); three rejected bound stars matched Caffau+2024 or Liao+2024 HiVels. Live CDS/CfA SIMBAD and Sesame mirrors remained globally unreachable during verification (disclosed).
---

## Evidence

Extending prior Skydex HVS and RV-artifact audits (`gaia-dr4-sgra-ejection-asymmetry-null`, `galah-dr4-gaia-dr4-multipotential-cluster-hvs-null`, our bright `G < 15.5` `gaia-dr4-bright-gc-sgra-escaper-census-null`, `gaia-dr4-high-rv-signal-audit`, and `apogee-brackett-velocity-tail`), we open the entire **84,325,724**-star Gaia DR4 radial-velocity sky (`59,624,428` clean 6D stars with `parallax/sigma >= 4`, `RUWE < 1.4`, `astrometric_excess_noise < 1.0`, `ipd_frac_multi_peak <= 2`, including `22,497,040` previously unscanned faint `G >= 15.5` stars) plus **19,009** extreme-RV (`|v_GSR| > 350` or `|RV| > 400 km/s`) external spectra from `DESI DR1` (`11,364`), `SDSS/BOSS DR17` (`5,320`), `LAMOST DR11` (`1,722`), `APOGEE DR17` (`470`), and `GALAH DR4` (`133`), yielding **13,357** DR4 matches (`4,440` novel clean 6D). After excluding **1,981** known HVSs and prior Skydex entries, we integrated `3,196` clean DR4 high-velocity / OB-runaway stars and `4,440` novel external × DR4 stars across `[-150, +150] Myr` against `Sgr A*`, the moving LMC, `165` Baumgardt GCs, and all `3,387` Hunt & Reffert (2024) OCs in `MWPotential2014`, `McMillan2017`, and `Irrgang2013` Model I (raw and `tentative_parallax_bias`-corrected). Forty-six finalists (`33` DR4 RVS, `13` external × DR4) underwent raw archival `RvsMeanSpectrum` (`846–870 nm`), 66-month `RvsEpochParametersSingle`, 10-fold `EpochAstrometry` jackknife, sub-250 mas `EpochImage` `2ψ` LSF, and `2MASS Ks` spectrophotometric-distance vetting, followed by an adversarial audit. Zero (`0`) confirmed new discoveries survive.

![Three-panel Gaia DR4 × five-survey 3D traceback figure showing (X, Y) and (R, Z) backward trajectories, parallax-bias shifts, and symmetric past-versus-future null counts](assets/gaia-dr4-ext-epoch-vetted-hvs-cluster-census-null/figure.webp)

## Measured

Symmetric past (`-150 Myr`) versus future (`+150 Myr`) encounter counts across the `3,196` clean Gaia DR4 6D high-velocity stars show zero statistically significant past-ejection excess: `Sgr A*` (`< 1 kpc`) yields **458** past versus **441** future (`1.04:1`, `p = 0.594`; unbound `Sgr A*` is **0** past vs **1** future), `165` GCs (`< 3 r_t`) yield **260** vs **236** (`1.10:1`, `p = 0.302`), and `3,387` OCs (`< 3 r_t`, `< 40 Myr`) yield **645** vs **684** (`0.94:1`).

| Gaia DR4 `source_id` | Channel | `G` | `v_GC,corr` (km/s) | `P_unb` (`MW14/McM/Irr`) | Target | Forensic / Adversarial Verdict |
|---|---|---:|---:|---|---|---|
| `4039259756654637440` | DR4 RVS | `12.74` | `687.6` | `0.84 / 0.64 / 0.46` | Unbound | Vetoed: 10-fold `EpochAstrometry` jackknife `3.39σ` |
| `4264667749172648448` | DR4 RVS | `8.23` | `321.3` | `0.00 / 0.00 / 0.00` | `HSC_759` | Vetoed: hot-star Paschen RV bias (`ΔRV = +125.1` vs APOGEE) |
| `6616630181594180224` | DR4 RVS | `14.00` | `564.2` | `0.83 / 0.53 / 0.24` | Halo | Rejected: bound in `McM17`; collapses at `+1σ` (`505`), `rpgeo` (`398`) |
| `6667180198617444992` | DR4 RVS | `13.97` | `583.8` | `0.75 / 0.50 / 0.30` | Halo | Low-priority open lead: bound (`<589`), `tpb = 122%` of raw `ϖ` |
| `4107777919690189824` | DR4 RVS | `14.09` | `465.6` | `0.00 / 0.00 / 0.00` | `NGC 6441` | Rejected: bound bulge plunger (`e=0.95`), `P_raw=0.002`, `8` nbrs |
| `4052560510049395840` | DR4 RVS | `13.03` | `531.2` | `0.00 / 0.00 / 0.00` | `Sgr A*` | Rejected: bound (`v/v_esc=0.78`), `rv_renormalised_gof=156.2` |
| `1156797184311417856` | `LAMOST`×DR4 | `15.01` | `459.7` | `0.03 / 0.00 / 0.00` | `M5` | Open lead: `t=3.5 Myr`, `[Fe/H]=-1.34`, `P_3rt=0.37` (`P_1rt=0`, `P_raw=0.006`) |

Raw epoch/spectral vetting eliminated **25/33** Gaia DR4 RVS finalists (epoch-RV scatter/mismatch, missing rest-frame Ca II lines, hot-star Paschen bias, and two `EpochAstrometry` jackknife failures at `3.39σ` and `2.68σ`), four faint `DESI DR1` leads turned out to be `80–160 pc` white dwarfs hitting Redrock's template wall, and an `APOGEE` lead (`4637557084649178112`) was an A0/BHB Brackett-line artifact. All six remaining bulge/GC/Sgr A* Gaia RVS finalists are bound periodic bulge plungers (`e = 0.87–0.98`, `P_unb <= 0.03`, `6–8` DR3 neighbors `< 5″`, `NULL` `ApChem` 2P abundances). Only **`Gaia DR4 1156797184311417856`** (`G = 15.01`, `LAMOST RV = +378.0`, `Gaia = +387.4 km/s`, `7.2σ` Ca II, `t = 3.5 Myr` to `M5`, `[Fe/H] = -1.34` vs `-1.29`, potential-invariant `P_3rt = 0.37`, but `P_1rt = 0`, `P_raw = 0.006`, `0/36` valid epoch RVs) and **`Gaia DR4 6667180198617444992`** remain unconfirmed open follow-up leads.

## Inferred

On `N = 60` synthetic `500–1,000 km/s` HVS/cluster injections (`20` per bin across `500–650`, `650–800`, `800–1,000 km/s`), Gaia-only detection completeness is `75.0%`, `80.0%`, and `70.0%` (`origin` recovery `45–60%`), while `N = 111` matched real-sky controls yield **0/111 FP** (`95% CP < 3.27%`) and `N = 40` impostor stress tests achieve `80–100%` veto rates. Zero confirmed discoveries set a raw 95% CL Poisson bound of **`N_95 < 3.00`** across the searched clean 6D sky.

## Confidence

High confidence in the calibrated null, raw epoch/spectral vetoes, and symmetric past-versus-future equality. Live CDS/CfA SIMBAD and Sesame mirrors remained globally unreachable during verification; prior-art checks on both open leads relied on our `1,981`-ID ledger plus live CfA VizieR (`0` VSX hits; `1156797184311417856` appears only in Zhang+2023 LAMOST DR8 K-giant table `J/AJ/165/224/table1`), Zenodo, arXiv, OpenAlex, and Skydex queries.

## Open questions

- High-resolution multi-epoch optical spectroscopy (`[Al/Fe]`, `[Na/Fe]`, `[Mg/Fe]`, SB1 check) of **`Gaia DR4 1156797184311417856`** to test `M5` 2P ejection versus chance halo crossing, plus live SIMBAD confirmation once mirrors recover.
- Gaia DR5 parallaxes to resolve `tentative_parallax_bias` sensitivity on `1156797184311417856` and `6667180198617444992`.

## Reproduce

Run `python3 -I findings/code/gaia-dr4-ext-epoch-vetted-hvs-cluster-census-null/reproduce.py` (pure Python 3 stdlib, offline) to verify all counts, `finalists_vetted.csv` integrity, symmetric past-versus-future ratios, `N = 60` injection bounds, and `0/111` control FPR.

## Corrections

- **2026-12-29:** Initial submission for Skydex hunt `galactic-centre-cluster-hvs`.
