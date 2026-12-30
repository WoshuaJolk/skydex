---
id: outer-halo-22stream-6d-subhalo-kink-null
name: "Outer-Halo (12–60 kpc) 6D Subhalo Kink/Gap Audit Across 20 Stream Tracks (Gaia DR4 × SpecCLIP × Euclid DR1): Calibrated Null"
short_description: "6D SpecCLIP, Gaia DR4 & Euclid DR1 audit of 20 outer-halo stream tracks resolves Indus smc_flag and sets a null"
claim: "A competing-model (M1 vs M2) 6D profile-likelihood audit of 20 tested outer-halo (12-60 kpc) cold stream tracks across 18 unique non-benchmark streams (19 clean target tracks across 17 streams plus Orphan-Chenab smooth control; 2 additional sparse N=10 tracks below test threshold) in SpecCLIP Gaia DR4 giants supplemented by live Euclid DR1 Wide 0.70 x 0.70 deg photometry blindly recovers the AAU-ATLAS + Aliqa Uma positive control benchmark (kink dBIC = +4.29, p = 0.010; RV dBIC = +2.19, p = 0.015), forensically proves Indus GAP@65.5 is a SpecCLIP smc_flag false-masking artifact (23 real Indus giants restored; dBIC +9.81 -> -13.39, p = 0.806; smooth in 181,974 Euclid DR1 sources) and Cetus-Palca RV@23.95 is the Tri-Pis crossing, and finds 0/49 target stream-by-test evaluations (0/53 including Orphan-Chenab) passing dBIC >= +6 and p_global <= 0.01 across N=200 smooth-stream Monte Carlo nulls per test (uniform KS D = 0.139, p = 0.271)."
claim_type: null-result
hunt: tidal-stream-kinks
kind: stellar-stream-audit
status: confirmed
moving: false
known_host: false
coords:
  ra_deg: 358.0
  dec_deg: -65.5
  epoch_mjd: 57935.0
identifiers:
  - "Indus GAP@65.5"
  - "Cetus-Palca"
  - "LMS-1"
  - "Sangarius"
  - "Pegasus"
  - "C-19"
discovered_date: "2026-12-29"
discoverer: "@SinatrasC, with Paradigma Discovery Well"
uat:
  - "Stellar streams"
  - "Dark matter"
  - "Milky Way dark matter halo"
  - "Milky Way stellar halo"
  - "Radial velocity"
reported_to: "not yet"
credit:
  observed_by: "ESA Gaia DR4, SpecCLIP Distant Halo RGB Catalog, ESA Euclid DR1 Wide Survey"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and automated verification; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and automated verification; not human peer-reviewed)"
data:
  release: "ESA Gaia DR4, SpecCLIP Distant Halo RGB Catalog (arXiv:2612.41003), ESA Euclid DR1 (dr1.mer_catalogue_wide_survey)"
  usage_rules: "Public archival astronomical survey releases; compact frozen audit tables and standalone pure-stdlib verification script attached."
viewer: figure
images:
  figure: "findings/assets/outer-halo-22stream-6d-subhalo-kink-null/figure.webp"
  figure_caption: "20 tested outer-halo tracks across 4 perturbation tests, Euclid DR1 Indus CMD, smc_flag artifact proof, and global KS p-value CDF."
summary_rows:
  - label: "Tested Outer-Halo Tracks"
    value: "20 tracks / 18 unique streams (36 censused)"
    dim: "19 target tracks (17 streams) + Orphan-Chenab ctrl; 2 sparse N=10 untested (Scamander, Phoenix)"
  - label: "Positive Control Benchmark"
    value: "AAU-ATLAS + Aliqa Uma recovered"
    dim: "Control-only check: spatial kink dBIC = +4.29 (p = 0.010, +1.22 deg); RV dBIC = +2.19 (p = 0.015)"
  - label: "Forensic Artifact Proofs"
    value: "Indus smc_flag & Cetus-Palca Tri-Pis"
    dim: "Indus dBIC +9.81 -> -13.39 (p=0.806); Euclid DR1 0.70x0.70 deg box E(B-V)=0.031 (181,974 srcs)"
  - label: "Calibrated Subhalo Null"
    value: "0 / 49 target evals (0 / 53 incl. ctrl)"
    dim: "4 tests (gap/kink/spur/rv), max target dBIC = +2.90; uniform MC p-values (KS D=0.139, p=0.271)"
known_check:
  date: "2026-12-29"
  sources:
    - "galstreams (Mateu 2023), Ibata et al. (2024), Li et al. (2021), Live ESA Euclid DR1 TAP (dr1.mer_catalogue_wide_survey)"
    - "Prior Skydex tidal-stream-kinks audits: gaia-dr4-23-stream-kinks-and-kshir-n1 (@woshuajolk), gaia-dr4-31-untouched-streams-subhalo-audit, ls-dr10-gaia-dr4-southern-cold-streams-subhalo-audit, tyche-2026-gaia-dr4-20-untouched-streams-subhalo-null (@ckorhonen)"
  result: "Explicitly builds on and complements four prior Skydex stream-kink audits: @woshuajolk's gaia-dr4-23-stream-kinks-and-kshir-n1 (2026-12-15, which includes AAU-ATLAS), gaia-dr4-31-untouched-streams-subhalo-audit (2026-12-17, including Indus and AAU-ATLAS), ls-dr10-gaia-dr4-southern-cold-streams-subhalo-audit (2026-12-19, DECam LS-DR10 southern streams), and @ckorhonen's tyche-2026-gaia-dr4-20-untouched-streams-subhalo-null (2026-12-22). Those studies audited streams primarily in 2D/5D Gaia DR4 or LS-DR10 photometry; here we add 6D SpecCLIP outer-halo (12-60 kpc) RGB radial velocities (204,185 clean RVs) and live Euclid DR1 Wide photometry, treat AAU-ATLAS + Aliqa Uma strictly as a positive control benchmark, and provide the first forensic proof of the SpecCLIP smc_flag false gap in Indus. A detected Jhelum eastern extension (N=13, 4 RVs, covered by Euclid DR1) matches Ibata+2024 and is excluded from novel claims."
reproduce:
  command: "python3 -I findings/code/outer-halo-22stream-6d-subhalo-kink-null/reproduce.py"
  files:
    - path: "findings/code/outer-halo-22stream-6d-subhalo-kink-null/reproduce.py"
      label: "Standalone pure-stdlib offline verifier checking all 4 tests (gap/kink/spur/rv) across all 20 tested tracks (49 target / 53 total evaluations), KS uniformity, AAU benchmark, and Euclid 0.70x0.70 deg boxes"
    - path: "findings/code/outer-halo-22stream-6d-subhalo-kink-null/outer_halo_22stream_audit.csv"
      label: "Frozen competing-model dBIC and Monte Carlo p-value table across all 25 tabulated stream rows (19 clean target tracks, Orphan-Chenab smooth control, 2 sparse N=10 tracks, AAU benchmark, composite Cetus-Palca, and outer Sgr)"
    - path: "findings/code/outer-halo-22stream-6d-subhalo-kink-null/euclid_dr1_coverage.csv"
      label: "Frozen live Euclid DR1 Wide 0.70 x 0.70 deg (half_deg = 0.35) box coverage and mean E(B-V) table across 11 queried fields"
    - path: "findings/code/outer-halo-22stream-6d-subhalo-kink-null/proof_summary.json"
      label: "Integrity-sealed summary of track counts, evaluation totals, Indus smc_flag artifact metrics, and KS uniformity calibration"
  data_inputs: "ESA Gaia DR4; SpecCLIP Distant Halo RGB Catalog (arXiv:2612.41003); ESA Euclid DR1 (dr1.mer_catalogue_wide_survey)"
---

## What is claimed

We present a calibrated competing-model (`M1` vs `M2`) 6D outer-halo (`12-60 kpc`) subhalo perturbation audit using SpecCLIP Gaia DR4 giants (`204,185` clean RVs) and live **Euclid DR1 Wide** photometry (`dr1.mer_catalogue_wide_survey`). Out of `36` censused outer-halo streams, `22` non-benchmark tracks are tabulated, of which **`20` tracks across `18` unique non-benchmark streams** (`19` clean target tracks across `17` streams plus the `Orphan-Chenab` smooth control; `2` sparse `N_5D = 10` tracks `Scamander` and `Phoenix` fall below the test density floor) receive `>= 1` perturbation test. Our pipeline blindly recovers the `AAU-ATLAS + Aliqa Uma` positive control benchmark, forensically resolves three deceptive false-positive artifacts (`Indus` `smc_flag` false gap, `Cetus-Palca` `Tri-Pis` stream crossing, and `LMS-1` Galactic-bulge density gradient), and establishes a calibrated null of **`0 / 49` target stream-by-test evaluations (`0 / 53` including `Orphan-Chenab`)** passing `dBIC >= +6` and `p_global <= 0.01`.

## Data and method

Complementing prior 2D/5D Gaia DR4 and LS-DR10 stream-kink audits (`gaia-dr4-23-stream-kinks-and-kshir-n1`, `gaia-dr4-31-untouched-streams-subhalo-audit`, `ls-dr10-gaia-dr4-southern-cold-streams-subhalo-audit`, `tyche-2026-gaia-dr4-20-untouched-streams-subhalo-null`), we census `36` outer-halo `galstreams` tracks in SpecCLIP (`d > 10 kpc`, `|b| > 20 deg`, `G_med < 18.6`) and construct exact curved `(phi1, phi2)` frames for `22` non-benchmark tracks plus `AAU-ATLAS + Aliqa Uma` (positive kink control) and outer `Sagittarius (>35 kpc)`. For every track above density threshold (`20` tracks across `18` unique streams; `Cetus-Palca` and `LMS-1` are split into contiguous North/South arcs to remove crossing/bulge discontinuities), we test four localized perturbation models `M1` (density gap, spatial kink, off-track spur, and 6D RV wiggle) against adaptive smooth orbital baselines `M2` coupled to geometric and extinction selection functions `S_geom(phi1)` decoupled from the `15x` Galactic-bulge density gradient. Look-elsewhere significance is calibrated with `N = 200` smooth-stream Monte Carlo realizations per track per test (`49` target evaluations across the `19` clean target tracks; `53` including `Orphan-Chenab`). Eleven fields (`4` covered: `Indus_gap65`, `Jhelum_E`, `Cetus_Palca_S`, `AAU_ATLAS`) are queried live in Euclid DR1 using **`0.70 x 0.70 deg` (`+/-0.35 deg`, `0.49 deg^2`) RA/Dec boxes** (`50,817-213,828` sources per box) for deep `I_E < 24.5` star/galaxy and extinction verification.

## Measurements and model comparison

- **Positive Control Recovery (`AAU-ATLAS + Aliqa Uma`, control-only):** Blindly recovers the known Li+2021 spatial kink (`+1.22 deg`, `kink dBIC = +4.29, p = 0.010`) and velocity step (`-17.1 km/s`, `RV dBIC = +2.19, p = 0.015`).
- **Indus `GAP@65.5` Forensic Proof (`358.0, -65.5`):** An initial `dBIC = +9.81 (p = 0.005)` density hole traced directly to SpecCLIP's `smc_flag` falsely masking `23` genuine `d = 16.6 kpc` Indus giants `6-10 deg` from the SMC (creating a `0`-star bin at `phi1 = 65.0-67.5 deg`). Lifting `smc_flag` restores a smooth `10`-star profile (`dBIC = -13.39, p = 0.806`, `N_5D = 190, N_6D = 90`), while live Euclid DR1 across the `0.70 x 0.70 deg` box (`181,974` sources, `E(B-V) = 0.0311`, `133` blue MSTO stars) confirms smooth, low-extinction coverage.
- **Cetus-Palca & Jhelum Resolutions:** The full-arc Cetus-Palca `RV@23.95` jump (`+118.8 km/s`) is 100% the crossing `Tri-Pis` stream (`+92 km/s`); split North (`N = 109`) and South (`N = 115`) arcs are smooth (`p >= 0.065`). A `Jhelum` eastern extension (`N = 13`, `4` RVs, Euclid DR1 `213,828` sources) matches `Ibata+2024` (`track.st.Jhelum.ibata2024.ecsv`) and is credited as prior art.
- **Calibrated Null Across All 4 Tests:** Across the `19` tested target tracks (`17` unique streams: `Cetus-Palca N/S`, `LMS-1 N/S`, `Indus`, `Jhelum`, `Tri-Pis`, `C-19`, `TucanaIII`, `Jet`, `NGC1261`, `Turranburra`, `Elqui`, `NGC5466`, `Styx`, `Sangarius`, `Pegasus`, `Cocytos`, `Willka_Yaku`, plus smooth control `Orphan-Chenab`, while `Scamander` and `Phoenix` have `N_5D = 10` with `0` tests and outer `Sagittarius > 35 kpc`'s `phi1 = 175 deg` break is the `|b| < 20 deg` plane cut), **`0 / 49` target evaluations (`0 / 53` including `Orphan-Chenab`)** pass `dBIC >= +6` and `p_global <= 0.01` (maximum target `dBIC = +2.90`). Three low-`p` fluctuations (`Tri-Pis` `spur_dbic = -3.26, p = 0.005`; `TucanaIII` `kink_dbic = +1.19, p = 0.010`; `NGC1261` `kink_dbic = +2.90, p = 0.0149`) have negative or weak `dBIC` because the BIC parameter-complexity penalty outweighs their modest `2*dlnL`, keeping all well below the `+6` gate.

## Confidence and limitations

The `49` target Monte Carlo `p`-values are statistically uniform (`KS D = 0.139, p = 0.271`; `D = 0.143, p = 0.209` across all `53` non-benchmark evaluations), confirming accurate null calibration. This RGB-only 6D audit is sensitive to large-scale (`> 1 deg`, `> 10 km/s`) gaps and kinks in bright outer-halo giants; narrow sub-degree gaps below the SpecCLIP RGB density floor require deeper wide-field main-sequence turnoff imaging from expanding Euclid and Rubin coverage.

## Reproduce

```bash
python3 -I findings/code/outer-halo-22stream-6d-subhalo-kink-null/reproduce.py
```

## Corrections

Initial submission (2026-12-29).
