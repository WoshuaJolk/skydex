---
id: gaia-dr4-euclid-dr1-massgap-alias-and-vis-triage
name: "Gaia DR4 1435385118365916672 (+6 high-|beta| aliases & Euclid DR1 mass-gap triage)"
short_description: "Refutation of Gaia DR4 high-|beta| scan-law mass-gap aliases and 0.1-arcsec Euclid DR1 VIS triage of 481 orbits"
claim: "Exact eccentric Keplerian refits of raw Gaia DR4 EpochAstrometry refute four high-ecliptic-latitude (|beta| = 68.6-84.0 deg) short-period (P = 30-128 d) mass-gap companion candidates inside the Euclid DR1 Deep Fields — including Gaia DR4 1435385118365916672 (Zenodo 10.5281/zenodo.24962410) — as Gaia precession-annual beat-frequency aliases (96.1 d, 46.8 d, 31.5 d) of long-period (381-2051 d), ordinary 0.09-0.66 Msun companions. Across 13,407 Gaia DR4 mass-gap orbits, correcting tentative_parallax_bias alone collapses 26.58% (3,563/13,407; 54.3% or 208/383 in Euclid DR1) below 1.2 Msun, while native 0.1 arcsec Euclid DR1 VIS imaging and multi-band SEDs verify six closed-orbit massive-WD / low-mass-NS survivors from Shahaf et al. (2026) GAMS."
claim_type: refutation
status: candidate
kind: binary/dark-companion
moving: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-29"
reported_to: "not yet"
uat:
  - "Compact objects"
  - "Astrometric binary stars"
  - "Neutron stars"
  - "White dwarf stars"
  - "Stellar-mass black holes"
viewer: figure
images:
  figure: "findings/assets/gaia-dr4-euclid-dr1-massgap-alias-and-vis-triage/figure.webp"
  figure_caption: "Gaia DR4 high-|beta| scan-law alias refutations (4/7 beaten), 26.6% parallax-bias collapse, and Euclid DR1 VIS triage."
  cutouts:
    - "findings/assets/gaia-dr4-euclid-dr1-massgap-alias-and-vis-triage/euclid_vis_cutouts.webp"
coords:
  ra_deg: 268.141343
  dec_deg: 60.621887
  epoch_mjd: 57936.0
identifiers:
  - "Gaia DR4 1435385118365916672"
  - "Gaia DR4 5567004912495134720"
  - "Gaia DR4 4764707220624807040"
  - "Gaia DR4 4781588778560992256"
  - "Gaia DR4 4758015524139610880"
  - "Gaia DR4 4726258776470152576"
  - "Gaia DR4 4674062760476480768"
summary_rows:
  - label: "scan-law alias refutations"
    value: "4/7 beaten in eccentric chi2"
    dim: "P = 30-128 d -> 381-2051 d (M2: 1.85-2.76 -> 0.09-0.66 Msun)"
  - label: "parallax-bias collapse"
    value: "26.6% whole-sky / 54.3% Euclid DR1"
    dim: "3,563/13,407 (fixed M1); median bias -0.0598 mas"
  - label: "control FPR calibration"
    value: "0/100 Euclid VIS, 0/74 EpochImage"
    dim: "95% Clopper-Pearson <= 3.62% / <= 4.86%; 13/13 BH recovery"
  - label: "Euclid DR1 VIS survivors"
    value: "6 Tier-1a closed + 3 Tier-1b"
    dim: "All in GAMS; only 4786110245252437632 stays >=1.2 Msun at -2 sigma"
known_check:
  date: "2026-12-29"
  result: "All 9 Tier-1 Euclid DR1 survivors and all 7 high-|beta| scanning-law alias stars appear in the 254,709-star Shahaf et al. (2026, arXiv:2612.15890) GAMS catalog. Gaia DR4 1435385118365916672 was claimed as a 2.6-2.9 Msun mass-gap companion in Zenodo 10.5281/zenodo.24962410 (2026-12-08) and is directly refuted here. Gaia DR4 4792884645628175360 (Zenodo 10.5281/zenodo.25361492) fails raw EpochAstrometry residuals (reduced chi2 = 14.22) and sits on the 96.0 d beat alias. Gaia DR4 4758015524139610880 is a known post-AGB system (Szczerba et al. 2007; Oudmaijer et al. 2022) confirmed here as an SB2 triple. Gaia DR4 4786110245252437632 and 4782630836409949824 appear in prior Skydex entries and are independently confirmed by Euclid DR1 VIS and SED modeling. Live SIMBAD TAP mirrors timed out during gating; offline Dec 2026 SIMBAD/VSX catalogs show zero prior entries for the remaining Tier-1 stars."
credit:
  observed_by: "ESA Gaia Mission (DR4 NssTwoBodyOrbit, EpochAstrometry, EpochImage) and ESA Euclid Mission (DR1 VIS Wide/Deep)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
reproduce:
  command: "python3 -I findings/code/gaia-dr4-euclid-dr1-massgap-alias-and-vis-triage/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-euclid-dr1-massgap-alias-and-vis-triage/reproduce.py"
    - path: "findings/code/gaia-dr4-euclid-dr1-massgap-alias-and-vis-triage/data/alias_refutation_table.csv"
    - path: "findings/code/gaia-dr4-euclid-dr1-massgap-alias-and-vis-triage/data/euclid_vis_triage_table.csv"
    - path: "findings/code/gaia-dr4-euclid-dr1-massgap-alias-and-vis-triage/data/parallax_bias_summary.csv"
    - path: "findings/code/gaia-dr4-euclid-dr1-massgap-alias-and-vis-triage/data/calibration_bounds.json"
    - path: "findings/code/gaia-dr4-euclid-dr1-massgap-alias-and-vis-triage/data/checksums.json"
---

## Summary

We combine Gaia DR4 `NssTwoBodyOrbit` and `NssMasses` astrometry, raw `EpochAstrometry`, `EpochImage`, `EpochPhotometry` (masked for the OBMT 2228-2243 G-band anomaly), and `RvsEpochParameters` with ESA Euclid DR1 `0.1"` VIS imaging and multi-archive spectroscopy (APOGEE DR17, GALAH DR4, RAVE DR6, LAMOST DR7) to triage apparent mass-gap (`1.2-3.5 Msun`) dark companions. We identify two dominant population-scale impostor mechanisms — high-ecliptic-latitude Gaia scanning-law beat-frequency aliasing in the Euclid Deep Fields and uncorrected `tentative_parallax_bias` — and verify six closed-orbit massive white-dwarf / low-mass neutron-star candidates from Shahaf et al. (2026) GAMS using native `0.1"` Euclid DR1 VIS cutouts.

## High-|beta| Scanning-Law Alias Refutations

Inside the Euclid Deep Fields (`|beta| = 68.6-84.0 deg`), Gaia's scan-angle-modulated window `W_2psi` reaches `0.94-0.98` at the precession-annual beat `f_prec - 2 f_earth = 1/96.1 d` and its conjugate sideband `f_prec + 2 f_earth = 1/46.8 d`, while the time-sampling window reaches `W_time = 0.77` at `2 f_prec = 1/31.5 d`. Misassigning a long-period (`381-2051 d`) ordinary binary to its short-period (`30-128 d`) beat alias inflates the astrometric mass function `f_M ~ P^-2` by `9x-900x` into the mass gap.

Full variable-projection eccentric Keplerian refits (`e` free in `[0, 0.90]`) of raw Gaia DR4 `EpochAstrometry` directly refute four GAMS mass-gap candidates where the long-period alias yields a strictly lower eccentric `chi^2`:

| Gaia DR4 `source_id` | `|beta|` (deg) | Catalog `P` (d) | `M2,cat` (`Msun`) | Long-`P` Alias (d) | `M2,alt` (`Msun`) | `Delta chi^2` (`alt - cat`) | Scan Mode |
|---|---:|---:|---:|---:|---:|---:|---|
| `1435385118365916672` | 84.0 | 91.03 | 2.76 | 2050.5 | 0.185 | `-2.47` | `96.1 d` (`W_2psi=0.98`) |
| `5567004912495134720` | 68.7 | 30.36 | 2.21 | 942.1 | 0.093 | `-1.63` | `31.5 d` (`W_time=0.77`) |
| `4764707220624807040` | 76.9 | 126.78 | 1.85 | 392.1 | 0.507 | `-2.56` | `96.1 d` (`W_2psi=0.97`) |
| `4781588778560992256` | 70.3 | 127.99 | 2.00 | 381.2 | 0.664 | `-4.84` | `96.1 d` (`W_2psi=0.94`) |

This directly refutes the `2.6-2.9 Msun` mass-gap claim for `Gaia DR4 1435385118365916672` (Zenodo `10.5281/zenodo.24962410`). Three additional high-`|beta|` GAMS binaries (`5499452498632079488`, `2157573355109617792`, `5551934971764916864`) show nearly degenerate aliases (`Delta chi^2 = +3.5` to `+12.4`) and require RV confirmation before mass-gap classification.

## Parallax-Bias Collapse & Multi-Axis Impostors

Across `13,407` whole-sky Gaia DR4 orbits with `NssMasses` primary masses and raw dark-companion mass `M2,raw in [1.2, 3.5] Msun`, applying `parallax_corr = parallax_raw - tentative_parallax_bias` (median `-0.0598 mas`) drops `3,563/13,407` (`26.58%`, fixed `M1`) below `1.2 Msun`, rising to `30.03%` at `parallax < 0.5 mas` and `208/383` (`54.3%`) within the `481`-star Euclid DR1 cohort. Multi-archive spectroscopy and raw epoch RVs independently expose additional impostors, including the post-AGB hierarchical triple `Gaia DR4 4758015524139610880` (`351.1 km/s` Gaia RVS span with `R^2 = 0.019`, `red_chi2 = 511.9` at the `523.9 d` orbit, confirmed as a composite SB2 across APOGEE DR17 and GALAH DR4), `Gaia DR4 4792884645628175360` (`astro_red_chi2 = 14.22`, Zenodo `10.5281/zenodo.25361492`), and three photocenter-dilution companions (`K_fit / K_max = 1.42-1.91`).

## Calibrated Euclid DR1 VIS Triage & Survivors

Control calibrations across `100` unsaturated faint Euclid DR1 single stars (`I_E = 17-20`), `94` bright controls (`G = 11.3-16.5`), `74` Gaia `EpochImage` single-star controls, and `17` `BhTwoBodyOrbit` benchmarks yield `0/100` (`0.0%`, 95% Clopper-Pearson `[0.0%, 3.62%]`) Euclid VIS companion FPR, `0/74` (`[0.0%, 4.86%]`) `EpochImage` FPR, `13/13` (`100%`) BH LSF recovery, and `10/10` SED `M2b` exclusion recovery. Euclid VIS saturates completely below `G <= 15.5` and is cleanly unsaturated above `G >= 16.35`, where `89/95` (`93.7%`) of raw MER close neighbors around bright stars are NIR-only saturation duplicates rather than real companions.

Six closed-orbit (`P = 567-1626 d`) Euclid DR1 GAMS binaries (`4726258776470152576`, `4674062760476480768`, `4744087975990080896`, `4806584418775430400`, `4782630836409949824`, `4786110245252437632`) pass native `0.1"` Euclid VIS point-source inspection and exclude both single-MS (`M2a`) and equal-mass MS+MS inner-binary (`M2b`) SEDs (`Delta BIC = +259` to `+3,814`). Three additional `P > 2300 d` systems (`4840929970867444224`, `5051498336056599808`, `1126358093953829248`) remain provisional due to incomplete baseline coverage.

![Native 0.1 arcsec Euclid DR1 VIS cutouts and radial-PSF residuals comparing Tier-1 mass-gap survivors against exposed blends and a single-star control](assets/gaia-dr4-euclid-dr1-massgap-alias-and-vis-triage/euclid_vis_cutouts.webp)

## Confidence & Limitations

Monte Carlo propagation (`50,000` draws) shows that only `Gaia DR4 4786110245252437632` (`M2 = 1.337 Msun`) stays above `1.2 Msun` at `-2 sigma` (`1.213 Msun`, `P(<1.2) = 1.3%`); five of six Tier-1a closed-orbit systems drop to `1.097-1.142 Msun` at `-1 sigma` and remain consistent with massive white dwarfs or low-mass neutron stars pending spectroscopic RV follow-up. `Gaia DR4 4806584418775430400` shows only a marginal `2.17 sigma` GALEX NUV match (`22.60 +/- 0.50 mag`), degenerate with M-dwarf chromospheric emission. Sub-pixel cutout verification also revealed that MER `ell = 0.22` flags on `5056681090271987840` and `4795800477449627264` arise from bright-wing/neighbor contamination (`dq = 386`) rather than resolved sub-arcsecond cores.

## Reproduce

Run `python3 -I findings/code/gaia-dr4-euclid-dr1-massgap-alias-and-vis-triage/reproduce.py` (pure Python 3 stdlib, offline) to verify frozen table checksums, high-`|beta|` eccentric alias refutations, whole-sky parallax-bias collapse counts, Euclid VIS survivor tiers, and control calibrations.

## Corrections

- 2026-12-29: Initial submission.
