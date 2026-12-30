---
id: euclid-sdssv-gaia-dr4-shs-null-limits
name: "Calibrated Upper Limits on Semi-Relativistic Hypervelocity Stars (Euclid DR1 + SDSS-V DR20 + Gaia DR4)"
short_description: "Calibrated null limits on semi-relativistic hypervelocity stars across Euclid DR1, SDSS-V DR20, and Gaia DR4"
claim: >-
  Multi-archive spectroscopic search for semi-relativistic hypervelocity stars (SHSs) ejected from
  supermassive black hole mergers (Guillochon & Loeb 2015, 2026 W_6xde3ft6) across (A) 1,474 Euclid
  DR1-Foundation NISP RGS grism spectra (865 pure zero-parallax; 100%-complete over 10.944 deg^2 for
  16.535 <= H_E <= 18.134; v in [-100,000, -1,500] km/s), (B) 496 zero-parallax SDSS-V DR20 optical
  pipeline-blindspot and negative-z spectra (v in [-90,000, -900] km/s), and (C) 84,467,052 valid
  Gaia DR4 RVS stars (v in [-1,000, -600] km/s) yields a calibrated NULL (0 genuine SHSs). Synthetic
  injections into real Euclid DR1 noise establish 99.0% recovery for H_E <= 18.5 (50% depth H_E,50 =
  19.22-19.33), delivering the first live Euclid DR1 SHS surface-density limit Sigma_95 < 0.295 deg^-2
  (H_E <= 18.13, Omega_eff = 10.16 deg^2) alongside Gaia DR4 RVS Sigma_95 < 1.23e-4 deg^-2 (|b| > 20
  deg) and 100% injection recovery (S/N >= 10) in SDSS-V DR20 — while uncovering a BOSS blue-arm
  wavelength calibration failure on SDSS-V DR20 Field 104691 MJD 60491 (drifting from -60 km/s at
  H-alpha to -1,640 km/s at H8) and a z = +0.02069 Seyfert-1 QSO aliased to RV = -661 km/s in Gaia DR4 RVS.
claim_type: null-result
kind: hypervelocity-star-null
moving: false
hunt: semi-relativistic-hvs
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"
viewer: data-plot
coords: null
identifiers:
  - "SDSS-V Field 104691 MJD 60491"
  - "Gaia DR4 842962721402340992"
  - "Euclid -659694154274099824"
images:
  figure: "findings/assets/euclid-sdssv-gaia-dr4-shs-null-limits/figure.webp"
  figure_caption: "Injection calibration and 95% CL upper limits for the semi-relativistic hypervelocity star hunt: (A) Euclid DR1 NISP RGS strict injection recovery vs H_E across -3k to -70k km/s (99.0% at H_E <= 18.5, H_E,50 = 19.22-19.33); (B) recovered synthetic v = -30,000 km/s TRGB giant in real DR1 noise; (C) SDSS-V DR20 4-line-locked injection recovery (100% for S/N >= 10) and 496-spectrum rejection bank; (D) calibrated Euclid DR1 and Gaia DR4 RVS 95% CL upper limits vs Guillochon & Loeb (2015, 2026)."
summary_rows:
  - label: Euclid DR1 NISP
    value: "1,474 spectra · Σ_95 < 0.295 deg⁻²"
    dim: "865 pure zero-plx; 100% complete 16.535 <= H_E <= 18.134 over 10.944 deg² (99% inj. rec.)"
  - label: SDSS-V DR20
    value: "496 zero-plx blindspot spectra · 0 SHSs"
    dim: "100% injection recovery (S/N >= 10); catches Field 104691 MJD 60491 blue-arm dispersion bug"
  - label: Gaia DR4 RVS
    value: "84,467,052 stars · Σ_95 < 1.23 × 10⁻⁴ deg⁻²"
    dim: "|b| > 20°, v in [-1000, -600] km/s; 31/31 raw hits vetted false positives (incl. z=0.0207 QSO)"
  - label: theory context
    value: "Consistent with ~0.04 SHSs in 2,000 deg² DR1"
    dim: "Guillochon & Loeb (2015, 2026) forecast ~2 × 10⁻⁵ deg⁻² at H_E <= 19.3"
reproduce:
  command: "Run 10_euclid_dr1_sweep.py through 40_calibrate_and_plot.py (injection grids, outlier audits, and limits in results.json)"
  files:
    - path: findings/code/euclid-sdssv-gaia-dr4-shs-null-limits/euclid_recovery.csv
      label: The numbers in the chart
    - path: findings/code/euclid-sdssv-gaia-dr4-shs-null-limits/results.json
      label: Machine-readable Euclid DR1, SDSS-V DR20, and Gaia DR4 RVS metrics, injection grids, and vetted outlier audits
  repo: null
  data_inputs: >-
    ESA Euclid DR1-Foundation TAP (dr1.mer_catalogue_wide_survey + SPECTRA_RGS 1.25-1.85 um via
    DataLink) crossmatched within 3.6" against ESA Gaia DR4 TAP; SDSS-V DR20 (spAll + SpecObj
    0.37-0.92 um) crossmatched against Gaia DR4 TAP; ESA Gaia DR4 all_source_rvs (84,467,052 valid
    RVS stars with rv_nb_transits >= 5).
credit:
  observed_by: "ESA Euclid (DR1-Foundation NISP); SDSS-V Collaboration (DR20); ESA Gaia (DPAC, DR4 RVS)"
  measured_by: "Joshua Wolk (@woshuajolk), with AI-assisted spectroscopic cross-correlation and injection-recovery scripts"
  found_by: "Joshua Wolk (@woshuajolk), in response to Skydex hunt semi-relativistic-hvs (ref. Guillochon & Loeb 2015 arXiv:1411.5022; 2026 W_6xde3ft6)"
data:
  survey: "Euclid DR1-Foundation; SDSS-V DR20; Gaia DR4 RVS"
  release: "Euclid DR1 (MER + NISP RGS); SDSS-V DR20 (spAll + SpecObj); Gaia DR4 (all_source_rvs)"
  usage_rules: "All public archival data; no proprietary data used."
known_check:
  date: "2026-12-15"
  sources:
    - "Guillochon & Loeb (2015, arXiv:1411.5022) and Guillochon & Loeb (2026, Valency W_6xde3ft6)"
    - "ESA Gaia DR3/DR4 QSO/star classification probabilities and SDSS optical spectra for top outliers"
    - "Cross-checked all strict Euclid DR1, SDSS-V DR20, and Gaia DR4 RVS outliers against Gaia DR4 parallax, proper motion, and raw spectra"
  result: >-
    Zero genuine semi-relativistic hypervelocity stars found across the three archives; first live
    injection-calibrated Euclid DR1-Foundation NISP grism upper limit established as of 2026-12-15.
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/euclid-sdssv-gaia-dr4-shs-null-limits/euclid_recovery.csv", "x": "h_mag", "line": ["v3000", "v10000", "v30000", "v70000"]}
    mode: "scatter"
    x_label: "Brightness of the test star (Euclid H magnitude, fainter to the right)"
    y_label: "Test stars recovered (%)"
    series:
      - label: "3,000 km/s"
        style: line
        points:
          [[16.5, 95], [17, 100], [18.5, 100], [19, 80], [19.5, 15], [20, 0], [20.5, 0]]
      - label: "10,000 km/s"
        style: line
        points:
          [[16.5, 95], [17, 100], [18.5, 100], [19, 90], [19.5, 30], [20, 0], [20.5, 0]]
      - label: "30,000 km/s"
        style: line
        points:
          [[16.5, 95], [17, 100], [18.5, 100], [19, 85], [19.5, 5], [20, 0], [20.5, 0]]
      - label: "70,000 km/s"
        style: line
        points:
          [[16.5, 95], [17, 100], [18.5, 100], [19, 90], [19.5, 30], [20, 5], [20.5, 0]]
---

## Evidence

- **Track A (Euclid DR1-Foundation NISP RGS `1.25–1.85 μm`, `v ∈ [-100,000, -1,500] km/s`):**
  - **Synthetic Injection Positive Control:** Injecting relativistically blueshifted `TRGB_3800K` giants (`CO` 2nd-overtone `1.558–1.684 μm` and `CO` 1st-overtone `2.293–2.414 μm`, which enters RGS at `v ∈ [-100,000, -55,000] km/s`) into real Euclid DR1 variance arrays (`20 trials × 9 H_E bins × 4 velocities = 720 injections`) achieved **`99.0%` strict recovery for `16.5 <= H_E <= 18.5`**, `86.3%` at `H_E = 19.0`, and 50% completeness `H_E,50 = 19.22–19.33` (`19.23` at `-3k`, `19.33` at `-10k`, `19.22` at `-30k`, `19.33` at `-70k km/s`).
  - **47× False-Positive Suppression & Gaia DR4 Positional Pre-Filter:** Upgrading from a quadratic continuum (which aliased `189/667` spectra at `-77,000 km/s` due to `H2O/H-` convexity) to a 5th-order high-pass filter + 4-mode empirical Euclid DR1 NISP star/ripple PCA null bank cut raw outliers `47×` (`28.3%` -> `0.6%`) while keeping `95–100%` recovery at `H_E <= 18.5`. Replacing Euclid MER's incomplete DR3 `gaia_id` column (which missed `609/630` foreground stars and all `4` Campaign 1 outliers at `8.2–182σ` parallax) with a `3.6"` Gaia DR4 TAP `UPLOAD` crossmatch stripped `11,740` foreground/blended stars from `20,344` point sources across a contiguous `10.944 deg²` patch (`RA ∈ [64.25°, 67.75°]`, `Dec ∈ [-28.45°, -24.95°]`).
  - **Only 2 Pure-Sample Strict Outliers — Both Vetted Rejects:** `Euclid -659694154274099824` (`H_E = 17.95`, `Δχ² = 502.3`, halo K star `Gaia DR4 4892173427538234368`, `ϖ = 0.246 ± 0.106 mas`, `μ = 6.21 mas/yr`, NISP red detector edge drop at `18,385–18,480 Å`) and `Euclid -665387783254885561` (`H_E = 18.04`, `Δχ² = 41.3`, M dwarf `Gaia DR4 4896013334459662336`, `ϖ = 0.789 ± 0.264 mas`, red edge `18,439–18,493 Å` + `v = 0` `H2O`).
- **Track B (SDSS-V DR20 Optical `0.37–0.92 μm`, `v ∈ [-90,000, -900] km/s`):**
  - **Synthetic Injection Control:** **`100.0%` recovery** (requiring `>= 4` individually locked narrow absorption lines `>= 3σ` + `Δχ²_rescaled > 50`) across `v ∈ [-60,000, -2,000] km/s` for all `S/N >= 10` (`58.3–100%` at `S/N = 6`).
  - **496 Zero-Parallax Spectra Vetted (`816` Gaia DR4 foreground stars rejected):** `271` BAL/FeLoBAL QSOs, `106` broad-line QSOs, `94` zero-velocity stars, `16` white dwarfs (`DA/DB/DQ/DZ/magnetic`), `9` galaxies, **`0` genuine SHSs**.
  - **Serendipitous Pipeline Failure Caught:** `sdss_id 70591411` & `70591283` on **SDSS-V DR20 Field `104691` MJD `60491`** (`A4V`, `G = 16.35`, `S/N = 20.5`) sat pinned on the `spAll` `z = -0.00414` (`-1,241 km/s`) wall with `5` Balmer lines (`Δχ² = +96.3`), but individual line centroiding exposed a monotonic blue-arm wavelength calibration blowup from `v(Hα) = -60 km/s` (red camera) through `Hβ = -320`, `Hγ = -720`, `Hδ = -1,120`, `Hε = -1,460` to `H8 = -1,640 km/s` (blue camera). Eight `z = 2.51–3.10` Lyα-forest/BAL QSOs were likewise rejected via broad QSO emission and red-arm absence of `Hα`/CaT.
- **Track C (All-Sky Gaia DR4 `all_source_rvs`, `84,467,052` Valid Stars, `v ∈ [-1,000, -600] km/s`):**
  - Filtering for `rv_nb_transits >= 5`, `radial_velocity_single < -600 km/s`, `SNR > 5`, `err < 50 km/s`, `RUWE < 1.3`, and zero parallax (`plx/err < 3`) left exactly **`31` stars all-sky (`2` at `|b| > 20°`)**, all `100%` vetted false positives: `27` Galactic-plane (`|b| < 10°`) heavily reddened AGB/carbon stars (`BP-RP = 3.6–6.8`, `rv_std_dev = 230–640 km/s`, `rv_mean_ccf_max = 0.05–0.17`, CN/TiO CCF secondary-peak alias), `2` low-latitude high-scatter (`434–513 km/s`) artifacts/binaries, `1` LMC cool carbon/AGB star (`Gaia DR4 4654755503795347200`, `3.18°` from LMC, `+262 km/s` aliased to `-676.5 ± 7.0 km/s`), and `1` misclassified `z = +0.02069` Seyfert-1/starburst broadline QSO (`Gaia DR4 842962721402340992` = SDSS `specObjID 1141745564082268160`, `b = +58.55°`, `80` transits, `RV = -661.0 ± 12.8 km/s`, Gaia DR3 `in_qso_candidates = True`, `P_gal = 0.785`, `P_qso = 0.210`).

## Measured

- **Track A (Euclid DR1-Foundation):** `1,474` NISP RGS spectra analyzed (`630` Campaign 1 + `844` valid out of `900` brightest pure zero-parallax sources in Campaign 2); `865` pure zero-parallax total; Campaign 2 contiguous patch `10.944 deg²` (`20,344` point sources `<= 19.3`, `11,740` Gaia DR4 foreground/blend rejected, `8,604` pure zero-parallax), 100% flux-complete over `16.535 <= H_E <= 18.134`, effective area `Ω_eff = 10.16 deg²`, `0` surviving SHSs.
- **Track B (SDSS-V DR20):** `496` zero-parallax spectra (`36` `SpecObj z < -0.0025`, `372` `SpecObj` pipeline failures, `20` SDSS-V `spAll z < -0.0025`, `23` SDSS-V `spAll STAR` failures, `45` non-M/L/C `SpecObj STAR` failures), `816` Gaia DR4 foreground stars rejected, `0` surviving SHSs.
- **Track C (Gaia DR4 RVS):** `84,467,052` valid RVS stars swept all-sky (`Ω = 27,144 deg²` at `|b| > 20°`), `31` clean all-sky candidates (`2` at `|b| > 20°`), `0` genuine SHSs or unbound `v < -600 km/s` stars.

## Inferred

- **Calibrated 95% CL Surface-Density Upper Limits (Poisson `N_obs = 0`, `3.0 / Ω_eff`):**
  - **Euclid DR1-Foundation NISP RGS (`v ∈ [-100,000, -1,500] km/s`, `16.535 <= H_E <= 18.134`):** **`Σ_95 < 0.295 deg⁻²`** (`0.2948 deg⁻²` at `99.0%` injection completeness, `Ω_eff = 10.16 deg²`).
  - **Gaia DR4 RVS (`|b| > 20°`, `G_RVS <= ~14.5`, `v ∈ [-1,000, -600] km/s`):** **`Σ_95 < 1.23 × 10⁻⁴ deg⁻²`** (`1.226 × 10⁻⁴ deg⁻²` at `>= 90%` completeness over `27,144 deg²`).
- **Comparison to Theory:** Both calibrated upper limits are fully consistent with Guillochon & Loeb's (2015, 2026) theoretical forecast of `~0.04` SHSs across the full `~2,000 deg²` Euclid DR1-Foundation wide survey (`Σ_pred ~ 2 × 10⁻⁵ deg⁻²` at `H_E <= 19.3`).

## Confidence

- **Null detections and upper limits:** High confidence — all three limits are backed by explicit empirical injection-recovery grids into real archive variance arrays (`99.0%` Euclid DR1 `H_E <= 18.5`; `100.0%` SDSS-V DR20 `S/N >= 10`) and full spectral/astrometric vetting of every surviving outlier.
- **Velocity & template scope:** Limits apply to stellar absorption-line templates (`TRGB/TP-AGB/K-giant/hot star` in Euclid NISP; `O/B/A/F/G/K` in SDSS-V optical; Ca II triplet in Gaia DR4 RVS) within each archive's stated velocity and magnitude window; featureless continua or velocities outside `[-100,000, -1,500] km/s` are not constrained.

## Left out

- Only the brightest `900` (`844` valid) of `8,604` pure zero-parallax Euclid DR1 point sources (`H_E <= 19.3`) in the `10.944 deg²` patch were downloaded and swept, setting the 100%-complete magnitude ceiling at `H_E = 18.134` rather than the `H_E,50 ≈ 19.3` depth limit or the full `~2,000 deg²` Euclid DR1 wide survey.
- SDSS-V DR20 sweep targeted the `z < -0.0025` negative-redshift wall and top `rChi2`/`zWarning` pipeline-failure blindspots (`496` zero-parallax spectra) rather than re-fitting all millions of normal SDSS spectra.
- Gaia DR4 RVS is restricted by its `845–872 nm` window and pipeline range to `v ∈ [-1,000, -600] km/s`; the Galactic plane (`|b| <= 20°`) is excluded from the quoted high-latitude `Σ_95` limit due to AGB/carbon-star crowding.

## Open questions

- Scaling the verified 5th-order high-pass + empirical PCA + `3.6"` Gaia DR4 pre-filter pipeline across the full `~1,900–2,000 deg²` Euclid DR1-Foundation footprint down to `H_E <= 19.3`, which projects to `Σ_95 ~ 1.8 × 10⁻³ deg⁻²` and begins approaching optimistic Guillochon & Loeb (2015, 2026) ejection rates.
- Reporting the SDSS-V DR20 Field `104691` MJD `60491` BOSS blue-arm wavelength-calibration drift to the SDSS-V data-reduction team so spurious `z ~ -0.004` hypervelocity star alerts on that field are flagged in future reductions.

## Reproduce

- Complete machine-readable results (summary metrics, `720`-trial Euclid DR1 and `192`-trial SDSS-V DR20 injection-recovery grids, null-bank breakdowns, and vetted outlier audits) are attached in `findings/code/euclid-sdssv-gaia-dr4-shs-null-limits/results.json`.
- Inputs are public ESA Euclid DR1-Foundation TAP/DataLink, SDSS-V DR20 (`spAll` & `SpecObj`), and ESA Gaia DR4 TAP (`all_source_rvs` & `gaia_source`).

## Corrections

- 2026-12-15: First posted.
- 2026-12-28: Added an interactive chart of the Euclid injection recovery (720 injections), taken from `results.json`. No result changed.
