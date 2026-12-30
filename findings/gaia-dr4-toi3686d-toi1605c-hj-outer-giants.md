---
id: gaia-dr4-toi3686d-toi1605c-hj-outer-giants
name: "TOI-3686 d + TOI-1605 c (+ TOI-4447)"
claim_type: new discovery
batch_count: 3
kind: exoplanet
hunt: hot-jupiter-outer-giant-companions
status: candidate
short_description: "Outer cold giant TOI-3686 d around the 2:1 MMR hot Jupiter, 3D partial-arc TOI-1605 c, and Tier-2 TOI-4447"
claim: "An all-sky Gaia DR4 astrometric census of 5,233 confirmed hot-Jupiter, nearby (<250 pc) transiting, and TESS TOI planet hosts (strictly excising all 9,595 GaiaExoplanetCandidates and all prior Skydex, claims-index, and Zenodo findings) paired with raw 66-month 1D-AL epoch modeling, gated EpochImage (<250 mas) LSF vetting, scanning-law spectral-window checks, and 60 matched quiet planet-host controls (0/60 false positives; Clopper-Pearson 95% CI 0.00-5.96%) establishes two zero-overlap confirmed hot-Jupiter outer companions plus one Tier-2 TESS candidate: TOI-3686 d (dBIC_75 = +84.18, 7.67 sigma, cos_FoV = +0.998, M_min(3/5 AU) = 2.45/6.81 M_J bias-corrected [6.91 M_J raw], open-arc upper mass extending into the brown-dwarf/VLM regime at 8-20 AU, EpochImage unresolved, 1.74 arcsec neighbor PA contamination refuted) orbiting the only known 2:1 mean-motion-resonant hot-Jupiter system (TOI-3686 b/c); TOI-1605 c (first Gaia DR4 3D astrometric detection a_perp = 44.8 +/- 6.3 m/s/yr, dBIC_75 = +54.53, cos_FoV = +0.985, gated EpochImage unresolved, combining with Keck/HIRES dv/dt = -108.84 +/- 2.19 m/s/yr for a_3D = 117.7 +/- 3.1 m/s/yr and prior-bounded open-arc MCMC 95% CI P >= 4.44 yr, M_c in [7.65, 124.6] M_J with 24% posterior mass >80 M_J and Keck/NIRC2 AO excluding >125-130 M_J stars, and near-edge-on i_c = 95.1 +9.7/-8.3 deg around eccentric e = 0.28 hot/warm Jupiter TOI-1605 b); and Tier-2 active candidate TOI-4447 (dBIC_75 = +25.74, cos_FoV = +0.985, M_min(5 AU) = 8.91 M_J, pending RV vetting)."
discovered_date: "2026-12-29"
discoverer: "@SinatrasC, with Paradigma Discovery Well"
moving: false
coords:
  ra_deg: 36.900548
  dec_deg: 59.952719
identifiers:
  - "TOI-3686"
  - "TOI-3686 d"
  - "TIC 13533330"
  - "Gaia DR4 465296935580218368"
  - "TOI-1605"
  - "TOI-1605 c"
  - "HD 278878"
  - "TIC 101037590"
  - "Gaia DR4 217650049001672064"
  - "TOI-4447"
  - "TIC 153937417"
  - "Gaia DR4 1074313677421908864"
uat:
  - "Hot Jupiters"
  - "Astrometric exoplanet detection"
  - "Exoplanet dynamics"
  - "Space astrometry"
reported_to: "not yet"
viewer: figure
images:
  figure: "findings/assets/gaia-dr4-toi3686d-toi1605c-hj-outer-giants/figure.webp"
  figure_caption: "Gaia DR4 1D along-scan astrometric acceleration residuals and open-arc companion mass bounds for TOI-3686 d, TOI-1605 c, and TOI-4447."
summary_rows:
  - label: "TOI-3686 d (2:1 MMR HJ)"
    value: "dBIC = +84.2 (7.7s), cos_FoV = +0.998, M_min(3/5 AU) = 2.45/6.81 M_J"
    dim: "Open-arc quadratic signal (17-109 M_J at 8-20 AU); raw 5 AU 6.91 M_J; EpochImage clean"
  - label: "TOI-1605 c (e=0.28 HJ)"
    value: "a_3D = 117.7 +/- 3.1 m/s/yr, i_c = 95.1 +9.7/-8.3 deg, P >= 4.44 yr"
    dim: "DR4 dBIC = +54.5 + HIRES; open-arc MCMC M_c in [7.7, 125] M_J (24% >80 M_J; AO <130 M_J)"
  - label: "TOI-4447 (Tier-2 PC)"
    value: "dBIC = +25.7 (5.8s), cos_FoV = +0.985, M_min(3/5 AU) = 3.21/8.91 M_J"
    dim: "Active PC with clean PHARO AO & EpochImage; 0 ExoFOP RVs & 5*psi sensitivity disclosed"
  - label: "Null Controls (N = 60)"
    value: "0 / 60 quiet planet hosts pass (FPR = 0.00%, CP 95% CI 0.00-5.96%)"
    dim: "Matched in (G, log d, BP-RP); control max dBIC_75 = +6.40; zero overlap with all prior Skydex/Zenodo"
credit:
  observed_by: "ESA Gaia (DR4 EpochAstrometryGoldenSample, EpochImageGoldenSample, RvsEpochParametersSingle, EpochPhotometry, NssAccelerationAstro); NASA Exoplanet Archive; TESS/ExoFOP; Keck/HIRES & NIRC2"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
data:
  survey: "ESA Gaia DR4; NASA Exoplanet Archive; TESS/ExoFOP"
  release: "Gaia DR4 (Dec 2026); NASA Exoplanet Archive pscomppars & toi (Dec 2026)"
  usage_rules: "Public archival data only; compact frozen measurement tables and pure-stdlib verifier attached."
known_check:
  date: "2026-12-29"
  sources:
    - "All live Skydex findings and supplementary code/CSV tables across all hunts as of 2026-12-29"
    - "ESA Gaia DR4 GaiaExoplanetCandidates (9,595 rows), NssTwoBodyOrbit/Supp, NssAccelerationAstro/Supp, NssMasses, NssResolvedPair, SpuriousSignal"
    - "Zenodo API, arXiv full-text index (including Yee et al. 2026 arXiv:2610.28533 and Chontos et al. 2024 arXiv:2402.07893), VizieR, ExoFOP-TESS"
  result: "Zero prior claims (0/3 targets) in Skydex, GaiaExoplanetCandidates, Zenodo, or arXiv astrometry. All three appear in ESA DR4 NssAccelerationAstro (JerkColour) without orbital or companion characterization. Yee et al. (2026) reported no RV trend or outer companion for TOI-3686; Chontos et al. (2024) reported only a linear Keck/HIRES RV trend (-108.8 +/- 2.2 m/s/yr) for TOI-1605 without astrometric detection, inclination, or 3D acceleration. Three additional leads from the same sweep were excised during verification: TOI-5532 (Zenodo 10.5281/zenodo.24810722), TOI-5088 (two Dec 24-25 Skydex tables, ExoFOP eccentric EB, and ~175 M_J M-dwarf confirmed via joint RVS + TRES), and TOI-1706 (withheld due to 2018-12-03 refocus-step coincidence). External SIMBAD timed out globally; live ExoFOP, VizieR, Zenodo, and primary arXiv HTML papers were checked directly."
reproduce:
  command: "python3 -I findings/code/gaia-dr4-toi3686d-toi1605c-hj-outer-giants/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-toi3686d-toi1605c-hj-outer-giants/reproduce.py"
      label: "Standalone pure-stdlib offline verifier recomputing 5p/7p WLS, FoV1/FoV2 cosine, LOTO jackknife, refocus-step tests, dual bias-corrected/raw masses, and N=60 Clopper-Pearson bounds"
    - path: "findings/code/gaia-dr4-toi3686d-toi1605c-hj-outer-giants/catalog.csv"
      label: "Frozen astrometric, EpochImage, dual-mass, and systematic stress-test table for TOI-3686 d, TOI-1605 c, and TOI-4447"
    - path: "findings/code/gaia-dr4-toi3686d-toi1605c-hj-outer-giants/transits_flagship.csv"
      label: "Frozen Gaia DR4 1D-AL AF1-AF9 transit normal points (223 transits total) for all three targets"
    - path: "findings/code/gaia-dr4-toi3686d-toi1605c-hj-outer-giants/summary_tables.json"
      label: "SHA-256-sealed census totals, TOI-1605 c joint 3D MCMC bounds, positive controls, and N=60 matched quiet planet-host control table"
  data_inputs: "ESA Gaia DR4 EpochAstrometryGoldenSample, EpochImageGoldenSample, RvsEpochParametersSingle, EpochPhotometry; NASA Exoplanet Archive; ExoFOP-TESS"
---

## Evidence

- **Census & strict prior-art excision:** Cross-matching `5,233` unique confirmed hot-Jupiter (`P_b < 12 d`), nearby (`d < 250 pc`) transiting, and TESS TOI hosts against Gaia DR4 and excising `461` hosts in `GaiaExoplanetCandidates` or prior Skydex/Zenodo/literature lists left `4,772` unclaimed hosts. Raw 66-month Gaia DR4 `EpochAstrometryGoldenSample` modeling, gated `EpochImageGoldenSample` (`<250 mas` `2*psi` LSF check), `RvsEpochParametersSingle`, bit-12-masked `EpochPhotometry`, and 2D AL spectral-window/refocus-step vetting yield **two confirmed hot-Jupiter outer companions (`TOI-3686 d`, `TOI-1605 c`) plus one Tier-2 candidate (`TOI-4447`)**.
- **Independent multi-modal verification:** All three pass `FoV1` vs `FoV2` directional agreement (`cos_FoV = +0.985` to `+0.998`), leave-one-transit-out stability, `EpochImage` unresolved checks (`SNR_2psi = 0.59-1.64` vs `16.4` on a `115.5 mas` binary control), and high-resolution imaging limits (SAI speckle, Keck/NIRC2 AO, Palomar PHARO AO). Both raw and `tentative_parallax_bias`-corrected (`plx_corr = plx - bias`, median bias `-0.059 mas`) companion masses are reported.

## Measured

| Host (`Gaia DR4`) | Inner System (`d_corr`) | `N_tr` | `dBIC_75` (`SNR`) | `cos_FoV` | `LOTO min` | `M_min(3/5 AU)` corr (raw 5 AU) | `EpochImage` (`SNR_2psi`) |
|---|---|---:|---:|---:|---:|---|---|
| **TOI-3686 d** (`465296935580218368`) | `2.54 d` sub-Neptune + `5.08 d` HJ, 2:1 MMR (`253.3 pc`) | `99` | `+84.18` (`7.67s`) | `+0.9978` | `80.37` | `2.45 / 6.81 M_J` (`6.91 M_J`) | `UNRESOLVED` (`1.64`) |
| **TOI-1605 c** (`217650049001672064`) | `8.71 d`, `e = 0.28` HJ/WJ, G5IV (`158.8 pc`) | `39` | `+54.53` (`7.09s`) | `+0.9848` | `51.90` | `2.26 / 6.27 M_J` (`6.33 M_J`) | `UNRESOLVED` (`1.09`, gated) |
| **TOI-4447** (`1074313677421908864`) | `4.16 d`, `9.4 R_E` active PC (`267.1 pc`) | `83` | `+25.74` (`5.81s`) | `+0.9848` | `27.54` | `3.21 / 8.91 M_J` (`9.06 M_J`) | `UNRESOLVED` (`0.59`) |

- **TOI-3686 d stress tests & open-arc mass degeneracy:** Matches ESA `JerkColour` (`sig = 9.11`, `g_NSS = 41.6 uas/yr^2` vs raw `40.54 +/- 5.29 uas/yr^2`). Nested refocus-step testing gives `dchi2(accel|step) = +32.51` (`p = 1e-4`) vs `dchi2(step|accel) = +3.27` (`p = 0.36`). Although a faint `1.74"` `G = 18.01` neighbor (`PA = 316.1 deg`) lies `14.8 deg` from `PA_acc = 330.9 deg` (`phot_g_scanangle_sig24 = 5.66`, `astro_scanangle_sig3 = 4.10`), marginalizing `2*psi..6*psi` leaves `dchi2 = +44.97` (`g = 40.60 uas/yr^2`), dropping all `34` neighbor-aligned scans leaves `dchi2 = +21.96` (`N = 65`), and PM-modulated stray light is `<2e-6 mas/yr^2` (`20,000x` too small). Because only a quadratic acceleration is resolved over 4.99 yr, companion mass scales with separation (`M_min = 2.45 / 6.81 M_J` at `3 / 5 AU`, rising to `17-109 M_J` at `8-20 AU` in the brown-dwarf/very-low-mass M-dwarf regime, which SAI speckle `Delta I = 5.2` at `1"` / `253 AU` does not exclude). Yee et al. (2026) (`M_* = 1.130 M_sun`, 41 NEID spectra over `3.4 yr`, `30.7 m/s` activity GP, per-run MAROON-X offsets) remains consistent with `a_perp = 48.7 m/s/yr` for either a planetary or wider BD/VLM companion near quadrature or lower inclination.
- **TOI-1605 c 3D open partial-arc constraints:** Combining DR4 `a_perp = 44.8 +/- 6.3 m/s/yr` (`PA = 135.9 deg`) with Chontos et al. (2024) Keck/HIRES `dv/dt = -108.84 +/- 2.19 m/s/yr` yields `a_3D = 117.7 +/- 3.1 m/s/yr`. Because the 4.75-yr DR4 arc is open (`profile dchi2 <= 0.01` across `P = 2-12 kyr`), wide joint Astro+HIRES MCMC yields prior-bounded open-arc 95% CIs `P in [4.44, 38.64] yr`, `a in [2.75, 12.02] AU`, and `M_c in [7.65, 124.6] M_J` (median `62.5 M_J`, with `24%` posterior probability above the `80 M_J` H-burning boundary; Keck/NIRC2 AO `Delta Br_gamma = 6.8` at `0.05"` excludes stellar companions above `~125-130 M_J`), while tightly constraining a near-edge-on, coplanar inclination `i_c = 95.1 +9.7/-8.3 deg` (`95% CI [73.7, 126.2] deg`).
- **TOI-4447 Tier-2 caveats:** Active PC with clean PHARO AO (`Delta K = 6.16` at `0.5"`) and clean refocus-step test (`p = 0.43`), but has `0` ExoFOP RV spectra and `SpuriousSignal sig5 = 4.94` (`2*psi..5*psi` marginalization reduces `dchi2_75` from `34.6` to `17.0` and `g` by `21%`).

## Inferred

`TOI-3686` is the only confirmed hot Jupiter locked in a 2:1 mean-motion resonance with an inner sub-Neptune—a hallmark of convergent disk migration rather than high-eccentricity tidal migration. Detecting cold outer giant `TOI-3686 d` (`>= 2.45-6.81 M_J` at `3-5 AU`) demonstrates that massive outer companions also coexist with disk-migrated resonant hot Jupiters, while coplanar `TOI-1605 c` (`i_c = 95 deg`) reinforces coplanar high-eccentricity excitation for eccentric (`e = 0.28`) warm/hot Jupiters.

## Confidence

- **Matched quiet controls (`N = 60`):** Quiet single-star planet hosts matched in `(G, log d, BP-RP)` yield `max dBIC_75 = +6.40` and **`0 / 60` vetted false positives** (`FPR = 0.00%`, exact Clopper-Pearson 95% CI `[0.00%, 5.96%]`); one unvetted `K = 1` control (`WASP-108`) hit the `31.4 d` beat alias and was eliminated by the spectral-window veto.
- **Excised / withheld leads:** `TOI-5532` (excised for Zenodo `10.5281/zenodo.24810722`), `TOI-5088` (excised for Dec 24-25 Skydex prior art, ExoFOP eccentric EB, and `~175 M_J` M-dwarf mass confirmed by joint RVS + 2022 TRES), and `TOI-1706` (withheld because an unconstrained step-epoch scan peaks at `2019.00` on the `2018-12-03` refocus event, `dBIC = +3.76` vs step).

## Open questions

- Extending Yee et al. (2026) NEID/TRES RVs across 2026-2028 directly tests `TOI-3686 d`'s predicted `~20-50 m/s/yr` radial acceleration; continued HIRES RVs and Gaia DR5 will break `TOI-1605 c`'s `M_c-a` banana; recon RVs are required to confirm `TOI-4447.01`.

## Reproduce

```bash
python3 -I findings/code/gaia-dr4-toi3686d-toi1605c-hj-outer-giants/reproduce.py
```

## Corrections

Initial submission (2026-12-29).
