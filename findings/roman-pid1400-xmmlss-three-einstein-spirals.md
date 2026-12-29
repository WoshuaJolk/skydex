---
id: roman-pid1400-xmmlss-three-einstein-spirals
name: "HSC J021743-054938 (Roman J021743.86-054938.4) + 2"
batch_count: 3
short_description: "Roman WFI 5-band modeling of 3 XMM-LSS disk lens candidates (ES-1 SURVIVES, ES-2/3 UNDECIDED, REF-1 refuted)"
claim: "First 0.055 arcsec/pixel 5-band NASA Roman WFI Program 1400 (F087/F106/F129/F146/F213, 2026-12-23 to 2026-12-27; 3-visit median stacks for targets, empirical PSFs [FWHM 0.155-0.184 arcsec], blank-sky f_corr [3.34-4.73 on fit coadds], and 12 same-skycell edge-on disk controls; Gaia DR3 PM-propagated WCS RMS 0.21-0.59 px; 6-11 WFI detectors) space-resolved characterization and equal-budget 12-start SIE+shear modeling of three zero-HST/JWST ground-selected inclined/edge-on disk lens candidates in XMM-LSS plus space-resolved refutation of SL2SJ022533-042414. Flagship ES-1 (HSC J021743-054938, prior SuGOHI X Grade B, verdict: SURVIVES; z_l=0.831 SuGOHI / 0.854 NED photo-z, inclined disk q_disk=0.349, PA=101.9 deg E of N, B/T_F213=0.333) resolves a cyan tangential double-arc system across its minor axis (measured centroids: Arc_N at 1.04 arcsec, F146=24.05+/-0.12 AB, 9.4 sigma; Arc_S at 0.68 arcsec, 17.2 sigma; opening angle 169.0 deg; 5-band achromatic p=0.532, CCM89 Delta A_V=+0.208 mag, p=0.621). Across 1-, 2-, and 3-component lensed sources, theta_E remains stable at 0.847-0.864 arcsec (M(<R_E)=3.23e11 Msun at z_s=2.0 for single-source theta_E=0.864 arcsec, Delta PA=3.9 deg); the single-Gaussian SIE beats ring (+978), 2-blob (+963), and 3-blob (+270) but trails ring+1-knot (-49), while a 3-component SIE source (theta_E=0.847 arcsec) beats five of six 12-start unlensed rivals including 4-blob (+122) and ring+1-knot (+140), trailing only the 21-parameter ring+2-knot model (-38, whose second Gaussian hits its 0.70 arcsec upper width bound). Blind single-arc disk-aligned SIE fitting predicts Arc_N from curved Arc_S within 0.16 arcsec, whereas the reverse short-arc Arc_N -> Arc_S fit misses by 0.87 arcsec. Companion REF-1 (SL2SJ022533-042414, GAMA spec-z=0.17299, verdict: DOES NOT PASS) is refuted as an unlensed pair of round red galaxies (b/a=0.98 and 0.75, opening angle 108.5 deg, Delta BIC_scaled SIE vs Pair=-5613). Two lower-tier candidates are held UNDECIDED pending spectroscopy: ES-2 (HSC J022329-032731, ungraded SuGOHI X, edge-on q_disk=0.216, 4-band achromatic twin minor-axis blue knots at 169.3 deg, p=0.998, but SIE hits bounds and trails M2_pair by Delta BIC_scaled=-106) and ES-3 (HSC J022840-041844, prior SuGOHI VI/X Grade C, reclassified from ground DEV elliptical to q_disk=0.177 edge-on disk with bulge n_bulge=6.00 bound hit, 37 sigma SE arc and 2.4 sigma NW feature, but SIE hits shear bounds at gamma=0.255 and trails M2_pair/M3_3blob). Under the identical 3-visit unmasked 2D minor-axis scan, only ES-1 passes (ES-2 and ES-3 fail), while 12 fainter same-skycell edge-on controls (F213=19.95-21.90 vs target 17.84-19.38 AB) yield 0/12 joint F087+F146 bilateral >5 sigma false positives (0/12 in F087, 4/12 in F146). No spectroscopy was found for ES-1/2/3 in SIMBAD-IDIA, SDSS DR16, VIPERS PDR-2, or NED (DESI DR1 NOT TESTED due to NOIRLab Data Lab outage)."
claim_type: measurement
status: candidate
known_host: true
kind: einstein-spiral-lens
hunt: einstein-spirals-multiply-lensed
uat:
  - Strong gravitational lensing
  - Spiral galaxies
  - Einstein rings
  - Disk galaxies
  - Infrared astronomy
moving: false

discoverer: "Andrew Montague (@montnyc)"
discovered_date: "2026-12-29"

viewer: figure

images:
  cutouts:
    - src: "findings/assets/roman-pid1400-xmmlss-three-einstein-spirals/cutout_es1.webp"
      label: 'ES-1 HSC J021743-054938 (SURVIVES) · Inclined Disk q=0.349 · Roman F213/F146/F087'
    - src: "findings/assets/roman-pid1400-xmmlss-three-einstein-spirals/cutout_es1_sub.webp"
      label: 'ES-1 Bulge+Disk Sub + SIE θ_E=0.86" (core-centered)'
    - src: "findings/assets/roman-pid1400-xmmlss-three-einstein-spirals/cutout_es2.webp"
      label: 'ES-2 HSC J022329-032731 (UNDECIDED) · Edge-on Disk q=0.216 + Twin Blue Knots'
    - src: "findings/assets/roman-pid1400-xmmlss-three-einstein-spirals/cutout_es3.webp"
      label: 'ES-3 HSC J022840-041844 (UNDECIDED) · DEV→Edge-on Disk (q=0.177) + 37σ SE Arc'
    - src: "findings/assets/roman-pid1400-xmmlss-three-einstein-spirals/cutout_ref1.webp"
      label: 'REF-1 SL2SJ022533-042414 (DOES NOT PASS) · Round Red Pair (108.5°)'
  crosshair: false
  fov_arcsec: 6.1
  scale_label: '1.0" (0.055"/px NASA Roman WFI)'
  figure: "findings/assets/roman-pid1400-xmmlss-three-einstein-spirals/figure.webp"
  figure_caption: 'Five-band 0.055"/px NASA Roman WFI Program 1400 characterization of three zero-HST/JWST inclined/edge-on disk lens candidates (ES-1 SURVIVES; ES-2, ES-3 UNDECIDED) and space-resolved refutation of SL2SJ022533-042414 (REF-1 DOES NOT PASS). Columns left-to-right: (1) 3-visit median F213/F146/F087 RGB; (2) 4×/8×-oversampled Bulge+Disk-subtracted RGB with core-centered dashed SIE θ_E; (3) residual fit stack with dashed fit-mask contour; (4) 2×-oversampled PSF-convolved single-source SIE+shear model; (5) Data − SIE residual annotated with dispersion-scaled ΔBIC_scaled against 12-start unlensed ring (R), 2-blob pair (P), and 3-blob group (3B) nulls (extended ES-1 4-blob, ring+1/2-knot, and 2/3-source SIE comparisons in text and results.json).'

coords:
  ra_deg: 34.43275
  dec_deg: -5.82734
  epoch_mjd: 61399.5

identifiers:
  - "HSC J021743-054938"
  - "Roman J021743.86-054938.4"
  - "SSTSL2 J021743.84-054938.3"
  - "HSC J022329-032731"
  - "HSC J022840-041844"
  - "SL2SJ022533-042414"
  - "GAMA J022533.12-042415.0"

summary_rows:
  - label: flagship ES-1 (SURVIVES)
    value: 'θ_E = 0.85–0.86" (1–3 src)'
    dim: '3-src SIE vs 4-blob/R+1k/R+2k: +122/+140/-38 · blind S→N 0.16" / N→S 0.87"'
  - label: ES-1 enclosed mass
    value: '3.23 × 10¹¹ M☉ (z_s=2)'
    dim: 'σ_SIE = 259 km/s · R_E = 6.57 kpc · q_d=0.349 (SuGOHI B)'
  - label: ES-2 & ES-3 (UNDECIDED)
    value: 'q_d = 0.216 & 0.177'
    dim: 'ES-2 achrom p=0.998 (SIE<Pair) · ES-3 DEV→Disk (SuGOHI C; n_b=6.00*)'
  - label: 3-visit controls
    value: '0 / 12 joint F087+F146 FP'
    dim: 'F087: 0/12 · F146: 4/12 · fainter controls (F213 19.9–21.9)'
  - label: REF-1 (DOES NOT PASS)
    value: 'SL2SJ022533-042414 refuted'
    dim: 'GAMA z=0.17299 · round red pair (b/a=0.98) · ΔBIC_sc Pair -5613'

reproduce:
  command: "python3 -I -B findings/code/roman-pid1400-xmmlss-three-einstein-spirals/reproduce.py"
  files:
    - path: "findings/code/roman-pid1400-xmmlss-three-einstein-spirals/reproduce.py"
      label: "End-to-end live MAST HTTP 206 extractor + 3-visit PSF/f_corr/Gaia WCS/SIMBAD-IDIA + 4×/8×-oversampled Bulge+Disk + 12-start parity SIE (1/2/3-src) vs M0–M6 + blind prediction + mask sensitivity + 12 3-visit controls"
    - path: "findings/code/roman-pid1400-xmmlss-three-einstein-spirals/skycell_visits.json"
      label: "Exact STScI MAST Program 1400 L3 fileSetNames (3 visits × 5 bands × 4 targets) and 12 same-skycell control coordinates"
    - path: "findings/code/roman-pid1400-xmmlss-three-einstein-spirals/results.json"
      label: "Complete machine-readable measurements, ES-1 extended rivals (4-blob, ring+1/2-knot) & 2/3-src SIE fits, boundary hits, uniform-mask sensitivity, blind predictions, Gaia DR3 WCS, and SIMBAD-IDIA provenance"
    - path: "findings/code/roman-pid1400-xmmlss-three-einstein-spirals/catalog.csv"
      label: "Full 50-column summary table for ES-1, ES-2, ES-3, and REF-1"
    - path: "findings/code/roman-pid1400-xmmlss-three-einstein-spirals/controls.csv"
      label: "All 12 3-visit-stacked same-skycell edge-on disk negative controls (F087, F146, and joint 2D minor-axis scans)"
  repo: null
  data_inputs: "STScI MAST NASA Roman WFI Program 1400 L3 skycells (1_XMM-LSS_Deep, 2026-12-23 to 2026-12-27, romancal 1.2.0); Gaia DR3 via VizieR-CfA (I/355/gaiadr3); SIMBAD via IDIA TAP mirror; SuGOHI public catalog (list_ra_asc_public.csv); NED TAP; SDSS DR16 (VizieR V/154/sdss16); VIPERS PDR-2 (VizieR J/A+A/609/A84); lenscat (SuGOHI VI/X, SL2S Sygnet et al. 2010); Legacy Surveys DR10 (VizieR VII/292); Hatfield et al. (2022, VizieR J/MNRAS/513/3719)."

credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope (WFI Program 1400, PI Thomas Barclay)"
  measured_by: "Andrew Montague (@montnyc)"
  found_by: "Andrew Montague (@montnyc)"

data:
  survey: "NASA Roman WFI HLWAS (Program 1400, XMM-LSS Deep)"
  release: "Public Dec 2026 MAST release (romancal 1.2.0)"
  usage_rules: "Public archival STScI MAST data"

known_check:
  date: "2026-12-29"
  sources:
    - "MAST CAOM HST & JWST cone search (5 arcsec around all 4 targets: 0 HST, 0 JWST)"
    - "Live arXiv API (export.arxiv.org, Dec 2026 Roman lens papers & coordinate/name queries for all 4 targets: 0 prior space-modeling papers)"
    - "SuGOHI public list (list_ra_asc_public.csv): ES-1 Grade B (SuGOHI10, z_phot=0.83), ES-2 ungraded (SuGOHI10), ES-3 Grade C (SuGOHI6/SuGOHI10, z_phot=0.45)"
    - "Live SIMBAD-IDIA TAP (10 arcsec), NED TAP (ES-1 SSTSL2 J021743.84-054938.3 z_phot=0.854 PUN), SDSS DR16 (VizieR V/154/sdss16: photometry only, 0 spectra), VIPERS PDR-2 (VizieR J/A+A/609/A84: 0 rows) — 0 spectra for ES-1/2/3; GAMA J022533.12-042415.0 z_spec=0.17299 qual C for REF-1"
    - "DESI DR1 spectra: NOT TESTED (NOIRLab Data Lab TAP timed out on 2026-12-29)"
    - "Live Skydex origin/main and open PRs (all 13 prior einstein-spirals-multiply-lensed entries + 3 Roman P1400 XMM-LSS strong-lenses-roman entries)"
  result: "All four targets are previously cataloged ground-based strong-lens candidates (ES-1: SuGOHI X Grade B; ES-2: ungraded SuGOHI X candidate; ES-3: SuGOHI VI/X Grade C; REF-1: Sygnet+2010 SL2S candidate) with 0 HST exposures, 0 JWST exposures, 0 prior space-resolution modeling in arXiv/NED, and 0 coordinate overlaps with existing Skydex entries (reconciled against Roman P1400 XMM-LSS findings roman-p1400-xmmlss-5band-strong-lens-null, roman-pid1400-xmmlss-four-deep-lenses, and roman-xmmlss-nir-einstein-ring-j022204, which searched uncataloged DESI/DeepDrill deflectors—predominantly ellipticals, plus 52 virgin DESI spirals in the null audit—outside lenscat)."

reported_to: "not yet"
---

## Plain-language summary

Using five-band infrared imaging of XMM-LSS from NASA's Nancy Grace Roman Space Telescope (`0.055"/px`), we resolve and model four ground-selected strong-lens candidates that have zero prior HST or JWST observations. Our flagship **`ES-1`** (`HSC J021743-054938`, prior SuGOHI X Grade B, **`SURVIVES`**) is an inclined disk galaxy (`q_disk = 0.349`) lensing a blue background galaxy into opposite tangential arcs across its minor axis, while legacy candidate **`REF-1`** (`SL2SJ022533-042414`, **`DOES NOT PASS`**) resolves into an unlensed pair of round red galaxies. Two additional edge-on disk systems (**`ES-2`** and **`ES-3`**) show genuine Roman-resolved disks and minor-axis blue features—including reclassifying `ES-3` from a ground-based elliptical (`DEV`) to an edge-on disk—but fail individual morphological checks and are held **`UNDECIDED`** pending spectroscopy.

## Context & Prior Roman XMM-LSS Searches

Ground-based searches (Subaru HSC SuGOHI: Sonnenfeld et al. 2018; Jaelani et al. 2020, 2024; CFHTLS SL2S: Sygnet et al. 2010) flagged small-separation (`θ_E ~ 0.5–1.0"`) candidates whose `0.6–0.8"` seeing could not separate thin disks from ellipticals or rule out unlensed companions. Cross-matching `lenscat` (`32,838` entries) against all `14,451` Roman Program 1400 skycells isolates these four zero-HST/JWST XMM-LSS systems (`0` coordinate overlap with all `13` prior `einstein-spirals-multiply-lensed` Skydex entries). Three prior Skydex entries analyzed Roman Program 1400 XMM-LSS under `hunt: strong-lenses-roman` (`roman-p1400-xmmlss-5band-strong-lens-null`, `roman-pid1400-xmmlss-four-deep-lenses`, and `roman-xmmlss-nir-einstein-ring-j022204`); all three targeted uncataloged DESI/DeepDrill deflectors (predominantly ellipticals, plus 52 virgin DESI spirals in the null audit) explicitly excluding `lenscat`, making our `lenscat` disk-lens audit strictly complementary.

## Methods

For each target (`ES-1`, `ES-2`, `ES-3`, `REF-1`), `reproduce.py` fetches three independent Roman Program 1400 L3 visits in all five filters (`F087`, `F106`, `F129`, `F146`, `F213`; `2026-12-23` to `2026-12-27`) serially from STScI MAST (`skycell_visits.json`), masks zero-weight pixels (`0.0 -> NaN`), and median-stacks **identically across 3 visits** for: (a) targets, (b) empirical PSF stars (`6–15` isolated stars/band, `FWHM = 0.155–0.184"`, all `>= 0.85 λ/D`), (c) blank-sky boxes measuring correlated drizzle noise `f_corr` per band (`3.04–6.30`) and **directly on the multi-band fit coadd** (`f_corr_fitstack = 3.34–4.73`), and (d) `12` same-skycell edge-on disk negative controls. Live `gwcs` vectors (`+1" N -> dy=+18.18 px`, `+1" E -> dx=-18.18 px`), PM-propagated Gaia DR3 field-star cross-matches (`RMS = 0.21–0.59 px`), per-target L2 `s_region` containment (`6–11` WFI detectors), and split-visit correlations (`r_vis = 0.880–0.9986`) verify astrometry and multi-detector reality.

We fit a shared PSF-convolved Sérsic Bulge + Exponential Disk (`n = 1`) on `F213` using `4×` sub-pixel oversampling (`8×` in the central `7×7` core) and exact analytical total fluxes for `B/T` and `host_ab_mag`. Image centroids and opening angles are measured directly from flux-weighted 2D residual moments. Aperture photometry propagates correlated sky noise, empirical same-radius off-disk arc-free subtraction scatter, and a `2%` calibration floor (`ab_err >= 0.022 mag`), feeding both strict achromaticity and CCM89 (`R_V = 3.1`) differential dust tests at `z_l`. Forward lens modeling runs **equal-budget 12-start** fits comparing `2×`-oversampled Kormann et al. (1994) `SIE+shear` (`k = 11`, both unconstrained `|g_i| <= 0.18` and physical-shear `|g_i| <= 0.10`) against `M0` (`k = 0`), `M1_ring` (`k = 9`), `M2_pair` (`k = 12`), and `M3_3blob` (`k = 18`). On flagship `ES-1`, we additionally run equal-budget 12-start (`max_nfev = 250`) curved-arc rivals—`M4_4blob` (`k = 24`), `M5_ring_1knot` (`k = 15`), and `M6_ring_2knot` (`k = 21`)—against `2-` and `3-`component lensed SIE sources (`SIE_2src`, `k = 17`; `SIE_3src`, `k = 23`). Because unmodeled host-subtraction/substructure residuals yield `red_chi2_eff > 1`, we report both raw `ΔBIC_eff` and quasi-likelihood dispersion-scaled `ΔBIC_scaled = Δχ²_eff / red_chi2_min + Δk ln(N_eff)`. Per-target fit masks (`ES-1`/`REF-1`: `0.35–2.35"` full annulus; `ES-2`: `0.35–1.35"`, `±0.38"` disk strip, `1` neighbor mask; `ES-3`: `0.35–2.35"`, `±0.26"` disk strip; `REF-1` fit stack `F146+F213`) are contoured on `figure.webp` and cross-checked with uniform unmasked-annulus sensitivity runs (`results.json`).

## Results

| ID | Target (Prior Grade) | Verdict | `z_l` | `q_disk`, `PA`, `B/T_213` | Measured `A / B` (`r"`, `F146`, Open°) | 1-Src SIE `θ_E"`, `q_m`, `ΔPA°`, `γ` | `ΔBIC_scaled` (Ring / Pair / 3-Blob) |
|---|---|---|---|---|---|---|---|
| **ES-1** | `HSC J021743-054938` (SuGOHI B) | **`SURVIVES`** | `0.831` (p) | `0.349`, `101.9°`, `0.333` | `1.04"` (24.05±0.12 (9.4σ)) / `0.68"` (24.41±0.07 (17.2σ)), `169.0°` | `0.864"`, `0.65`, `3.9°`, `0.034` | **`+978` / `+963` / `+270`** |
| **ES-2** | `HSC J022329-032731` (SuGOHI ungraded) | **`UNDECIDED`** | `0.773` (p*) | `0.216`, `170.1°`, `0.182` | `0.72"` (25.25±0.16 (7.0σ)) / `0.71"` (25.35±0.16 (7.0σ)), `169.3°` | `0.745"`, `0.30`*, `2.9°`, `0.113` | `+32` / `-106` / `-318` |
| **ES-3** | `HSC J022840-041844` (SuGOHI C) | **`UNDECIDED`** | `0.539` (p) | `0.177`, `57.7°`, `0.584` | `0.76"` (22.82±0.04 (37.2σ)) / `0.54"` (25.57±0.46 (2.4σ)), `174.5°` | `0.532"` (`0.478"` phys), `0.49`, `39.3°`, `0.255`* | `+470` / `-21` / `-685` |
| **REF-1** | `SL2SJ022533-042414` (SL2S) | **`DOES NOT PASS`** | `0.17299` (s) | `0.328`, `25.3°`, `0.068` | `1.53"` (20.97±0.04 (29.0σ)) / `1.29"` (21.85±0.10 (11.6σ)), `108.5°` | `1.850"`*, `0.43`, `64.3°`, `0.060` | `+6804` / **`-5613`** / `-7983` |

*(Full 50-column photometry, raw `ΔBIC_eff`, `red_chi2_eff`, uniform-mask sensitivity, extended `ES-1` rivals, and boundary hits are in `catalog.csv` and `results.json`; `(p)` = photo-z, `(p*)` = flagged LS-DR10 `fqual=0`, `(s)` = GAMA spec-z, `*` = optimizer boundary hit.)*

- **Flagship `ES-1` (`HSC J021743-054938`, prior SuGOHI X Grade B — `SURVIVES`):** Highly inclined golden disk galaxy (`q_disk = 0.349`, `r_disk = 0.751"`, `F213 = 19.38 AB`, `F087 − F146 = +1.00`, deflector boundary hits: `none`; photo-z `0.831` SuGOHI / `0.854` NED `SSTSL2 J021743.84-054938.3` / `0.763` LS-DR10) flanked by two cyan tangential arcs across its minor axis (`Arc_N`: `+0.61`; `Arc_S`: `+0.69`; `169.0°` opposite). All 5 bands are consistent with both strict achromaticity (`χ² = 3.15/4`, `p = 0.532`) and mild CCM89 foreground-disk reddening (`ΔA_V = +0.208` mag, `p = 0.621`). The single-Gaussian disk-aligned SIE+shear model (`θ_E = 0.864"`, `ΔPA = 3.9°`, `γ = 0.034`, boundary hits: `none`, `red_chi2_eff = 14.01`) beats `M1_ring` (`ΔBIC_scaled = +978`), `M2_pair` (`+963`), and `M3_3blob` (`+270`), but trails more flexible curved-arc rivals `M5_ring_1knot` (`-49`), `M4_4blob` (`-64`), and `M6_ring_2knot` (`-246`). With a 2- or 3-component lensed source (`SIE_2src` `θ_E = 0.852"`; `SIE_3src` `k = 23`, `θ_E = 0.847"`, `ΔPA = 5.3°`, `γ = 0.019`), SIE beats five of the six 12-start unlensed rivals—including `4-blob` (`ΔBIC_scaled = +122`) and `ring+1-knot` (`+140`)—trailing only the `21`-parameter `ring+2-knot` model (`-38`, whose second Gaussian pegs at its `0.70"` upper width bound to absorb diffuse host-subtraction halo: `s1=1.000 (ub=1.000), sig1=0.700 (ub=0.700)`). Across `1–3` source components, `θ_E` stays tightly locked at `0.847–0.864"`. Fitting a zero-shear disk-aligned SIE blindly to the curved southern `Arc_S` alone predicts `Arc_N` within `0.16"` (`θ_E_blind = 0.898"`, predicted/observed flux `0.71`), whereas the reverse short-arc `Arc_N -> Arc_S` fit misses by `0.87"` due to single-short-arc curvature degeneracy. In flat `ΛCDM` (single-source `θ_E = 0.864"`), `M(<R_E) = 4.20 / 3.23 / 2.83 × 10¹¹ M☉` (`R_E = 6.57 kpc`, `σ_SIE = 296 / 259 / 243 km/s`) for `z_s = 1.5 / 2.0 / 2.5`.
- **Companion Refutation `REF-1` (`SL2SJ022533-042414` — `DOES NOT PASS`):** Spectroscopically `GAMA J022533.12-042415.0` (`z_spec = 0.17299` via live SIMBAD-IDIA). Roman resolves both surrounding objects as round, unstretched galaxies (`Knot_A_NW`: `b/a = 0.94` in `F146`, `0.98` in `F213`; `Knot_B_E`: `0.81` / `0.75`), **redder** than the foreground disk (`+1.36` and `+1.53` vs host `+0.77`), at a non-collinear `108.5°` angle. Forward SIE ray-tracing is forced to predict a bright southern counter-image where only a `73×` fainter residual (`202 nJy`, `+0.3σ`; mirror-opposite `Knot_B` `-0.1σ`) exists, losing to an unlensed 2-galaxy pair by `ΔBIC_scaled = -5613` (`ΔBIC_eff = -45792`).
- **`ES-2` (`HSC J022329-032731`, ungraded SuGOHI X — `UNDECIDED`):** Razor-thin `q_disk = 0.216` edge-on disk straddled by two compact blue knots (`169.3°` opposite, `~1.0 mag` bluer than host `+1.24`, 4-band achromatic `χ² = 0.04/3`, `p = 0.998`). However, single-Gaussian SIE hits bounds (`q_m=0.300 (lb=0.300), sigma_s=0.240 (ub=0.240), q_s=1.000 (ub=1.000)`), loses to 12-start `M2_pair` (`ΔBIC_scaled = -106`) and `M3_3blob` (`-318`), and has a flagged LS-DR10 photo-z (`fclean=0, fqual=0`). It remains an `UNDECIDED` follow-up candidate.
- **`ES-3` (`HSC J022840-041844`, prior SuGOHI VI/X Grade C — `UNDECIDED`; `DEV -> Edge-on Disk` reclassification `SURVIVES`):** Roman reclassifies this ground-based `DEV` elliptical as an edge-on disk galaxy (`q_disk = 0.177`, `PA = 57.7°`; spiral arms are not individually resolved, and the `F213` bulge fit hits its upper Sérsic bound: `nb=6.000 (ub=6.000)`) with a `37σ` SE blue arc and a fainter NW blue feature (`2.4σ` including subtraction scatter, `26.0σ` above sky; `174.5°` opposite; `F213` NW sits on a `+0.2σ` bulge-subtraction residual). Three caveats hold the lensing verdict at `UNDECIDED`: (1) unconstrained SIE hits shear bounds (`g1=-0.180 (lb=-0.180), g2=-0.180 (lb=-0.180)`, compressing `θ_E` to `0.532"`; physical-shear `|g_i|<=0.10` also hits bounds at `θ_E = 0.478"`, `M(<R_E) = 0.60 × 10¹¹ M☉` at `z_s = 2.0`); (2) 12-start `M2_pair` (`ΔBIC_scaled = -21`) and `M3_3blob` (`-685`) both outperform single-Gaussian SIE due to multi-clump arc substructure; and (3) while 4-band colors are marginally consistent under subtraction-inflated errors (`p = 0.120`), the nominal CCM89 slope points to `ΔA_V = -1.148 mag` (`p_dust = 0.624`), and the blind single-arc fit on `Arc_SE` misses `Cnt_NW` by `0.33"`.
- **3-Visit Matched Controls (`0 / 12` joint FP):** Running the identical unmasked Bulge+Disk + 2D minor-axis bilateral `>5σ` scan in both `F087` and `F146` on `12` 3-visit-stacked same-skycell edge-on disk controls (`q_disk = 0.12–0.26`, `r_disk = 0.42–1.11"`, `F213 = 19.95–21.90 AB`; `controls.csv`) yields `0/12` in `F087`, `4/12` in `F146`, and `0/12` joint `F087+F146` bilateral false positives. Under the exact same unmasked scan, **only `ES-1` passes**, while **`ES-2` and `ES-3` fail**.

## Discussion & Limitations

All four targets were originally selected by ground-based lens searches (`known_host: true`, `status: candidate`). Key limitations: (1) no spectroscopy was found for `ES-1`, `ES-2`, or `ES-3` in `SIMBAD-IDIA`, `SDSS DR16`, `VIPERS PDR-2`, or `NED` (`DESI DR1` spectra remain `NOT TESTED` due to a NOIRLab Data Lab TAP outage on `2026-12-29`), so `z_l` relies on photometric redshifts and `z_s` is unmeasured; (2) residual host-disk structure leaves `red_chi2_eff > 1` in all models, so dispersion-scaled `ΔBIC_scaled` is the load-bearing metric, and on `ES-1` a single-Gaussian source is outfit by `ring+1-knot` until a multi-component source is allowed; (3) while `ES-1`'s disk scale (`r_disk = 0.75"`) lies inside the controls' `0.42–1.11"` range, **all 12 same-skycell controls are fainter** (`F213 = 19.95–21.90 AB`) than all three candidates (`F213 = 17.84–19.38 AB`), so the control check tests residual-artifact rates on fainter disks rather than identical-luminosity hosts. Near-infrared slit or IFU spectroscopy (JWST NIRSpec, Keck OSIRIS/MOSFIRE, VLT ERIS/MUSE) is the decisive next step to measure `z_l` and `z_s` for `ES-1` and settle `ES-2` and `ES-3`.
