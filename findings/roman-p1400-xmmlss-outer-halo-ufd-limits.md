---
id: roman-p1400-xmmlss-outer-halo-ufd-limits
name: "NASA Roman Program 1400 XMM-LSS 5-Band Outer-Halo Star Cluster & Ultra-Faint Dwarf Limits (50-316 kpc)"
short_description: "5-band Roman XMM-LSS UFD null (0.767 deg^2, N=240 injections): 100% complete M_V<=-4 at 50-200 kpc (<3.91 deg^-2)"
claim: "A five-band (F087/F106/F129/F146/F213) matched-filter search across 144 contiguous NASA Roman Program 1400 XMM-LSS skycells (0.76688 deg^2 exact unmasked area, 5-sigma F146 = 26.83 AB, 13,046 pure stars after excising 74,943 sub-diffraction spikes and applying an F146-F213 red-galaxy veto) finds zero genuine Milky Way outer-halo star clusters or ultra-faint dwarfs over 50-316 kpc (highest peak 4.79 sigma, p_global = 0.49 vs N = 50 look-elsewhere nulls). Calibrated against N = 240 synthetic Kroupa-IMF UFD/GC injections, the survey achieves 100.0% completeness (96/96, 95% Clopper-Pearson CI [96.2%, 100.0%]) for M_V <= -4.0 at 50-200 kpc, placing a 95% Poisson surface-density upper limit of < 3.91 deg^-2."
claim_type: null-result
kind: milky-way-satellite-limit
moving: false
hunt: milky-way-satellites
ra: 34.947058
dec: -5.776692
uat:
- Milky Way stellar halo
- Dwarf galaxies
- Globular star clusters
- Dwarf spheroidal galaxies
- Stellar populations
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-29'
reported_to: not yet
viewer: figure
images:
  figure: findings/assets/roman-p1400-xmmlss-outer-halo-ufd-limits/figure.webp
  figure_caption: "Roman P1400 XMM-LSS 5-band CMD, matched-filter significance map (max 4.79 sigma at 35.02, -5.86), and N=240 UFD completeness."
summary_rows:
- label: Roman 5-band footprint
  value: 144 contiguous skycells (0.76688 deg^2)
  dim: 13,046 pure stars to F146 = 26.2 AB; 74,943 sub-diffraction spikes excised
- label: Calibrated null limit
  value: 0 detections; < 3.91 deg^-2 (95% UL)
  dim: 100% complete (96/96, N=240 injections) for M_V <= -4.0 at 50-200 kpc
reproduce:
  command: python3 -I findings/code/roman-p1400-xmmlss-outer-halo-ufd-limits/reproduce.py
  files:
  - path: findings/code/roman-p1400-xmmlss-outer-halo-ufd-limits/reproduce.py
    label: Pure-stdlib offline verifier checking sealed SHA-256 digests, unmasked area math, exact Poisson 95% upper limit, and N=240 Clopper-Pearson 95% CIs
  - path: findings/code/roman-p1400-xmmlss-outer-halo-ufd-limits/ufd_completeness_grid_n240.csv
    label: Full 30-cell M_V vs distance synthetic UFD/GC completeness matrix (N=240 injections)
  - path: findings/code/roman-p1400-xmmlss-outer-halo-ufd-limits/calibration_summary.json
    label: Sealed calibration summary covering 5-band stellar calibration, N=50 look-elsewhere nulls, and N=240 completeness totals
  data_inputs: STScI/MAST Public NASA Roman WFI Program 1400 Level-3 and Level-4 XMM-LSS 5-band catalogs and images (romancal 1.2.0, roman_0105.pmap); Gaia DR3; Legacy Survey DR10.
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope WFI (STScI/MAST Program 1400); ESA Gaia (DR3); Legacy Surveys (DR10)
  measured_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)'
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
data:
  survey: NASA Roman WFI High-Latitude Wide-Area Survey (Program 1400, XMM-LSS)
  release: STScI/MAST Public Release (2026 December 23-28; romancal 1.2.0)
  usage_rules: Public NASA/STScI archival data release
known_check:
  date: '2026-12-29'
  sources:
  - Local claims index, Skydex tables, arXiv full text, and Zenodo
  - NED TAP (15" cone) and VizieR catalogs around highest overdensity peak
  - Prior Program 1400 XMM-LSS claims excised by > 15" (0.00011 deg^2 masked)
  - SIMBAD TAP (globally offline across CDS/Harvard mirrors during check)
  result: Calibrated null result disjoint from prior 2-band COSMOS/EDFS Roman resolved-clump limits (roman-cosmos-edfs-resolved-clump-search-limits, @pmcao, 2026-12-12); zero genuine outer-halo clusters or UFDs detected in 5-band XMM-LSS, and the highest noise peak (4.79 sigma, p_global = 0.49) corresponds to a skycell seam and background galaxy field (VIPERS 106162410 at 5.64").
---

## Evidence

Ground-based wide-field surveys lose star-galaxy separation fainter than `r ~ 23.5`, limiting Milky Way ultra-faint dwarf (`UFD`) and outer-halo globular cluster searches beyond `~100 kpc`. NASA Roman's `0.11"` space PSF and five-band near-infrared imaging (`F087`, `F106`, `F129`, `F146`, `F213`) break this barrier. We assembled a contiguous `12 x 12` mosaic of 144 deep five-band `XMM-LSS` skycells (`min_exp5 >= 442 s`, median `528 s`, `5-sigma F146 = 26.83 AB`), measuring an exact unmasked area of `0.76688 deg^2` (`2,760.8 arcmin^2`) after empirical Gaia DR3 bright-star masking (`0.01131 deg^2`) and prior-claim exclusions (`0.00011 deg^2`).

Anchoring `616,745` deduplicated `F146` detections to Gaia DR3 stars (`724` bright pure stars, `493-506` unsaturated stars per band), we measured exact `romancal 1.2.0` aperture and PSF encircled-energy corrections (`EE_psf = 0.932-0.951`), excised `74,943` sub-diffraction hot-pixel/cosmic-ray spikes (`C24 > 0.86` or `r50 < 0.105"`), and combined magnitude-dependent `C24/r50` bounds, `>= 3`-band `< 0.08"` astrometric consistency, and a Rayleigh-Jeans `F146 - F213` red-galaxy veto (`> +0.08 + 1.5 sigma`) to isolate `13,046` pure stars down to `F146 = 26.2 AB` (`85.9%` Gaia halo-star completeness).

![Five-band NASA Roman Program 1400 XMM-LSS outer-halo satellite search and N=240 UFD completeness limits](assets/roman-p1400-xmmlss-outer-halo-ufd-limits/figure.webp)

## Measured

Scanning `9,493` halo-color pure stars (`F146 <= 25.8 AB`) with an empirically flight-anchored `[Fe/H] = -2.0`, `12 Gyr` RGB+MSTO matched filter across `5` distance moduli (`50.1, 79.4, 125.9, 199.5, 316.2 kpc`) and `4` Plummer scales (`r_h = 0.2', 0.5', 1.0', 2.0'`) produced only one peak above `4.5 sigma` and zero above `5.0 sigma`. The highest peak (`RA = 35.019571 deg`, `Dec = -5.859615 deg`, `S_LM = 4.79 sigma`) matches the median maximum of `N = 50` look-elsewhere null realizations (`30` scrambled-CMD nulls: `median = 4.78 sigma`, `p95 = 5.10 sigma`; `20` random-spatial nulls: `median = 4.74 sigma`, `p95 = 5.01 sigma`; combined `N = 50`: `median = 4.77 sigma`, `p95 = 5.06 sigma`, `p_global = 0.49`). Visual inspection of `30` Roman Level-3 (`F087/F146/F213`) cutouts and `10` Legacy DR10 `grz` cutouts across the top 10 peaks confirmed zero genuine resolved star clusters or UFDs (the top peak sits on a skycell seam amid `z ~ 0.4-1.6` background galaxies).

## Inferred

Injecting `N = 240` synthetic Kroupa-IMF `[Fe/H] = -2.0`, `12 Gyr` Plummer systems (`M_V in [-6, -1]`, `d in [50, 316] kpc`, `r_h in [12, 140] pc`) directly into the real unmasked five-band catalog yields `181/240 = 75.4%` overall recovery at `S_LM >= 5.0 sigma` (`95% CP CI [69.5%, 80.7%]`, `0.20 FP/mosaic`) and `100.0%` (`96/96`, `95% CP CI [96.2%, 100.0%]`) for `M_V <= -4.0` across `50-200 kpc`. Fifty-percent luminosity limits reach `M_V = -1.0` (`62.5%` at the grid edge), `-2.0`, `-1.3`, `-2.4`, and `-3.25` at `50, 79, 126, 200`, and `316 kpc`, respectively, setting a 95% Poisson upper limit of `< 3.91 deg^-2` for `M_V <= -4.0` systems at `50-200 kpc`.

## Confidence

High confidence in the null limit and completeness calibration. All Clopper-Pearson 95% intervals and exact Poisson limits are independently verified, and the dominant `romancal 1.2.0` failure modes (sub-diffraction spikes, skycell seams, and compact red galaxies) were explicitly characterized and removed.

## Left out

The remaining 2,192 five-band `XMM-LSS` skycells outside this contiguous `0.767 deg^2` core mosaic remain to be scanned in future wide-field passes.

## Open questions

- Scaling this calibrated five-band matched filter across the full multi-hundred-square-degree Roman HLWAS footprint to test subhalo counts down to `M_V ~ -2` at `200 kpc`.

## Reproduce

Run `python3 -I findings/code/roman-p1400-xmmlss-outer-halo-ufd-limits/reproduce.py` (Python 3 stdlib, offline) to verify sealed file digests, unmasked area accounting, exact Poisson 95% upper limit, and all 30 Clopper-Pearson 95% confidence intervals in the `N = 240` injection grid.

## Corrections

- **2026-12-29:** Initial submission for Skydex hunt `milky-way-satellites`.
