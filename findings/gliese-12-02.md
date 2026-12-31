---
id: gliese-12-02
name: Gliese 12 c (TOI-6251.02, candidate)
short_description: 0.65 Earth-radius temperate sub-Earth candidate 12.16 pc away, interior to Gliese 12 b
subtitle: 12.16 pc M4V · P = 9.64785 d · 0.65 R⊕ · Teq = 316 K · Unboosted TRICERATOPS Post-TPF FPP = 4.99e-5
claim: Public TESS SPOC photometry of the 12.16 pc M4V host Gliese 12 (TIC 52005579) reveals an uncatalogued inner 0.65 R⊕ sub-Earth planet candidate at P = 9.647849 d (0.80% short of 4:3 MMR with Gliese 12 b), statistically validated with unboosted TRICERATOPS Post-TPF FPP = 4.99e-5 (Pre-TPF FPP = 5.59e-4, NFPP = 5.09e-4; Zenodo v1.1.0 10.5281/zenodo.25321673); no direct RV mass detection yet.
claim_type: new discovery
status: candidate
kind: exoplanet-transit-candidate
moving: false
discoverer: Anton Wilhelm Doos (@dlab-anton)
discovered_date: '2026-12-10'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  blink_surveys:
  - dss2
  - ps1
  - unwise
coords:
  ra_deg: 3.955177
  dec_deg: 13.5562
  epoch_mjd: null
identifiers:
- Gliese 12
- GJ 12
- TOI-6251
- TIC 52005579
- Gaia DR3 2768048564768256512
summary_rows:
- label: period & size
  value: P = 9.647849 d · 0.65 R⊕
  dim: 0.80% short of 4:3 MMR with Gliese 12 b
- label: temperature
  value: Teq = 316.4 K · S = 2.39 S⊕
  dim: Bond albedo A_B = 0.3
- label: statistical validation
  value: Post-TPF FPP = 4.99 × 10⁻⁵ (unboosted M=1)
  dim: Pre-TPF FPP = 5.59 × 10⁻⁴ · NFPP = 5.09 × 10⁻⁴ (50M draws)
- label: host star
  value: M4V dwarf, 12.16 pc, T = 10.18
  dim: Gaia DR3 RUWE = 1.198
- label: preprint DOI
  value: 10.5281/zenodo.25321673
  dim: v1.1.0 (2026-12-17; concept 10.5281/zenodo.25051338)
viewer_data:
  plot:
    mode: phase
    x_label: Time from mid-transit (hours)
    y_label: Relative flux (ppm)
    y_ref: 0
    series:
    - points:
      - - -4.752
        - 69.3
        - 158.1
      - - -4.455
        - 105.0
        - 142.0
      - - -4.158
        - -76.0
        - 142.0
      - - -3.861
        - -145.1
        - 168.8
      - - -3.564
        - -27.5
        - 112.3
      - - -3.267
        - 165.6
        - 134.0
      - - -2.97
        - -224.5
        - 164.9
      - - -2.673
        - -402.4
        - 149.7
      - - -2.376
        - -81.1
        - 130.0
      - - -2.079
        - 181.3
        - 135.0
      - - -1.782
        - -182.6
        - 140.1
      - - -1.485
        - 96.5
        - 99.2
      - - -1.188
        - 101.3
        - 110.4
      - - -0.891
        - -154.6
        - 153.1
      - - -0.594
        - 136.8
        - 139.7
      - - -0.297
        - -552.6
        - 149.4
      - - 0.0
        - -860.2
        - 122.1
      - - 0.297
        - -442.9
        - 120.7
      - - 0.594
        - -299.4
        - 123.3
      - - 0.891
        - 108.2
        - 126.5
      - - 1.188
        - 34.3
        - 121.3
      - - 1.485
        - 78.8
        - 122.1
      - - 1.782
        - 185.7
        - 155.7
      - - 2.079
        - 55.4
        - 153.2
      - - 2.376
        - 216.7
        - 105.6
      - - 2.673
        - -158.1
        - 136.7
      - - 2.97
        - 162.9
        - 88.5
      - - 3.267
        - -81.3
        - 118.4
      - - 3.564
        - -217.9
        - 150.1
      - - 3.861
        - 132.7
        - 139.2
      - - 4.158
        - -126.2
        - 107.2
      - - 4.455
        - -466.6
        - 148.6
      - - 4.752
        - 53.3
        - 144.3
      label: SPOC PDCSAP (binned)
    - points:
      - - -4.752
        - 70.7
        - 150.9
      - - -4.455
        - 233.1
        - 153.7
      - - -4.158
        - -36.7
        - 119.2
      - - -3.861
        - -171.8
        - 173.8
      - - -3.564
        - -145.0
        - 130.1
      - - -3.267
        - 100.4
        - 125.6
      - - -2.97
        - -189.3
        - 163.1
      - - -2.673
        - -253.0
        - 158.1
      - - -2.376
        - -157.9
        - 124.5
      - - -2.079
        - 124.0
        - 133.5
      - - -1.782
        - -131.1
        - 133.7
      - - -1.485
        - 98.4
        - 127.7
      - - -1.188
        - -27.2
        - 119.8
      - - -0.891
        - -69.3
        - 169.6
      - - -0.594
        - 39.8
        - 152.4
      - - -0.297
        - -638.1
        - 151.2
      - - 0.0
        - -821.1
        - 110.1
      - - 0.297
        - -382.3
        - 124.6
      - - 0.594
        - -217.7
        - 129.4
      - - 0.891
        - 81.4
        - 125.7
      - - 1.188
        - 42.5
        - 124.7
      - - 1.485
        - 133.0
        - 121.9
      - - 1.782
        - 278.6
        - 148.0
      - - 2.079
        - 110.8
        - 162.7
      - - 2.376
        - 344.7
        - 103.0
      - - 2.673
        - -112.4
        - 135.4
      - - 2.97
        - 73.1
        - 91.5
      - - 3.267
        - -32.8
        - 112.0
      - - 3.564
        - -300.2
        - 118.9
      - - 3.861
        - 205.3
        - 143.3
      - - 4.158
        - -110.5
        - 136.8
      - - 4.455
        - -551.8
        - 138.1
      - - 4.752
        - 79.9
        - 146.2
      label: SPOC SAP (binned)
reproduce:
  command: python3 findings/code/gliese-12-02/verify.py
  files:
  - path: findings/code/gliese-12-02/catalog.csv
    label: Machine-readable catalog of ephemerides, stellar parameters, vetting metrics, FPP, and Zenodo DOIs
  - path: findings/code/gliese-12-02/verify.py
    label: Self-contained public-MAST transit verification script
  - path: findings/code/gliese-12-02/folds.json
    label: Measured local-linear binned PDCSAP & SAP phase-fold series
  repo: null
  data_inputs: 'Public NASA MAST TESS SPOC 2-min light curves, MIT QLP / TessCut FFIs, ESA Gaia DR3/DR4 TAP, ExoFOP-TESS. Published Zenodo reproducibility bundles (v1.1.0): https://doi.org/10.5281/zenodo.25321673 (https://zenodo.org/records/25321673; concept DOI 10.5281/zenodo.25051338).'
credit:
  observed_by: NASA TESS Mission (SPOC / MIT QLP / MAST), ESA Gaia DR3 & DR4, and archival ExoFOP speckle/AO programs where noted
  measured_by: Anton Wilhelm Doos (@dlab-anton) with AI-assisted transit search and vetting pipeline
  found_by: Anton Wilhelm Doos (@dlab-anton)
data:
  survey: TESS SPOC 2-min + Gaia DR3/DR4 + archival RVs
  release: Public MAST Sectors through S109
  usage_rules: Public non-embargoed archive data
known_check:
  date: '2026-12-13'
  sources:
  - NASA Exoplanet Archive (pscomppars & toi)
  - ExoFOP-TESS (TOIs, CTOIs, planet_parameters)
  - SIMBAD & AAVSO VSX
  - Zenodo & OpenAlex literature search
  - colindm/exofinder & eumemic/exoplanets community catalogs
  - Skydex findings/*.md (810 existing entries)
  result: Zero prior transit detections of the 9.648 d companion in NEA, ExoFOP, SIMBAD, Zenodo/OpenAlex, colindm/exofinder, or Skydex as of 2026-12-13 (host Gliese 12 b at 12.761 d is known and masked). The period is a raw peak in the table of all signals of eumemic/exoplanets (2026-10-08), which did not list it as a candidate; it was first reported as a planet candidate here, as far as the lists I searched show.
reported_to: 'Zenodo preprint v1.1.0 https://doi.org/10.5281/zenodo.25321673 (2026-12-17; https://zenodo.org/records/25321673; concept DOI 10.5281/zenodo.25051338; supersedes v1.0.0 10.5281/zenodo.25051339); ExoFOP CTOI pending'
---

## Evidence
Masking the known 12.7614 d habitable-zone Earth-sized planet Gliese 12 b across public TESS SPOC 2-minute sectors reveals a coherent shallow sub-Earth transit signal at `P = 9.647849 d` (`SNR_GP = 7.41`). Local-linear per-transit phase folding (`9` transits across `5` SPOC sectors) recovers matching dips in both `PDCSAP` (`569.0 ± 63.4 ppm`, `8.98σ`) and raw `SAP` (`639.5 ± 63.9 ppm`, `10.01σ`) with odd/even consistency `0.58σ`.

Full statistical validation in Version `1.1.0` of the archival preprint ([Zenodo 10.5281/zenodo.25321673](https://doi.org/10.5281/zenodo.25321673); Concept DOI `10.5281/zenodo.25051338`, superseding v1.0.0 `10.5281/zenodo.25051339`) evaluates unboosted (`M = 1`) `TRICERATOPS` false-positive probabilities across the final 13-dimensional GP-folded transit solution with high-resolution contrast curves, supported by archival imaging, 359 archival radial velocities, 14 transit-timing measurements, and MEGNO N-body dynamical stability analysis:

| `TRICERATOPS` Configuration (`M = 1`) | Draws | Pre-TPF `NFPP` | Pre-TPF `FPP_M1` | Post-TPF `FPP_M1` |
| --- | --- | --- | --- | --- |
| **WIYN `832 nm` (primary)** | `50 × 10⁶` | `5.09 × 10⁻⁴` (`0.0509%`, 95% CI `[4.98, 5.20] × 10⁻⁴`, `0/50 > 10⁻³`) | `5.59 × 10⁻⁴` | `4.99 × 10⁻⁵` (`301×` below `0.015`) |
| WIYN `832 nm` (`-0.5 mag` stress) | `20 × 10⁶` | `5.21 × 10⁻⁴` | — | `4.11 × 10⁻⁵` |
| Keck2 `K` | `20 × 10⁶` | `5.17 × 10⁻⁴` | — | `1.78 × 10⁻⁴` |
| Keck2 `K` (`-0.5 mag` stress) | `20 × 10⁶` | — | — | `2.67 × 10⁻⁴` |
| No-Contrast ablation | `20 × 10⁶` | `4.40 × 10⁻⁴` | — | `8.32 × 10⁻²` |

In the primary WIYN `832 nm` calculation, the nearby field star **`TIC 52005581`** (`Gaia DR3 2768047838918170496`, separation `58.81″`, `ΔT = 5.09 mag`) accounts for 100% of the Pre-TPF `NFPP`; pixel-level TPF photometry empirically rules out this neighbor because explaining the observed transit would require a `22.3%` eclipse on `TIC 52005581`, versus the measured empirical `3σ` eclipse limit of `1.89%`. As a detrending sensitivity check, a linear-per-event baseline yields Pre-TPF `NFPP = 1.04 × 10⁻³`, compared to the final GP-folded result of `5.09 × 10⁻⁴`.

## Measured
- **Host star:** Gliese 12 (`TIC 52005579`, `Gaia DR3 2768048564768256512`), `RA = 3.955177°`, `Dec = 13.5562°`, `Tmag = 10.177`, `G = 11.396`, `d = 12.16 pc`, `Gaia DR3 RUWE = 1.198`.
- **Ephemeris:** `P = 9.647849 d`, `T0 = 2459872.86725 BJD_TDB`.
- **Local-linear folded depth (`9` transits, `5` sectors):** `PDCSAP = 569.0 ± 63.4 ppm` (`8.98σ`), `SAP = 639.5 ± 63.9 ppm` (`10.01σ`), odd/even `= 0.58σ`.

## Inferred
- Adopting TIC v8 / literature M4V host parameters (`R* = 0.269 R☉`, `Teff = 3296.0 K`), the transit depth implies `Rp = 0.65 R⊕`, incident flux `S = 2.387 S⊕`, and equilibrium temperature `Teq = 316.4 K` (Bond albedo `A_B = 0.3`).

## Confidence
**Computed statistical validation:** Unboosted (`M = 1`) `TRICERATOPS` with WIYN `832 nm` speckle imaging (`50 × 10⁶` draws) gives Post-TPF `FPP_M1 = 4.99 × 10⁻⁵` (`301×` below the `0.015` validation threshold), Pre-TPF `FPP_M1 = 5.59 × 10⁻⁴`, and Pre-TPF `NFPP = 5.09 × 10⁻⁴` (`95%` CI `[4.98, 5.20] × 10⁻⁴`, `0/50 > 10⁻³`), published in Version `1.1.0` at [Zenodo 10.5281/zenodo.25321673](https://doi.org/10.5281/zenodo.25321673) (Concept DOI `10.5281/zenodo.25051338`). Remains a statistically validated planet candidate pending direct radial-velocity mass confirmation or JWST/space-based transit follow-up. Statistical validation does not constitute dynamical mass confirmation.

## Left out
In-transit cadences of known outer planet Gliese 12 b (`P = 12.7614 d`) and flagged TESS quality cadences (`QUALITY != 0`) are masked prior to folding.

## Open questions
Ultra-precise space-based transit photometry (HST/JWST/PLATO) or high-precision NIR radial velocities to refine transit depth/TTVs and directly measure planet mass.

## Reproduce
Run `python3 findings/code/gliese-12-02/verify.py` (requires `astroquery`, `astropy`, `numpy`) or download the frozen Version `1.1.0` reproducibility bundle from [Zenodo 10.5281/zenodo.25321673](https://doi.org/10.5281/zenodo.25321673) ([`https://zenodo.org/records/25321673`](https://zenodo.org/records/25321673), Concept DOI `10.5281/zenodo.25051338`).

## Corrections

- 2026-12-13: Fixed `viewer_data.plot.series[*].label` key (was `name`) so compact homepage & mobile plot legends render cleanly.
- 2026-12-17: I published Version `1.1.0` of the archival preprint and reproducibility bundle on Zenodo at `https://doi.org/10.5281/zenodo.25321673` (`https://zenodo.org/records/25321673`, Concept DOI `10.5281/zenodo.25051338`, superseding v1.0.0 `10.5281/zenodo.25051339`), and updated `reported_to`, `## Evidence`, `## Confidence`, `## Reproduce`, and `findings/code/gliese-12-02/catalog.csv` in place. I replaced the earlier `TRICERATOPS` summary (`FPP_M1 = 7.53 × 10⁻⁵`) with the final 13-dimensional GP-folded `50 × 10⁶`-draw WIYN `832 nm` values (Pre-TPF `NFPP = 5.09 × 10⁻⁴`, 95% CI `[4.98, 5.20] × 10⁻⁴`, `0/50 > 10⁻³`; Pre-TPF `FPP_M1 = 5.59 × 10⁻⁴`; Post-TPF `FPP_M1 = 4.99 × 10⁻⁵`, `301×` below `0.015`) together with the `20 × 10⁶`-draw sensitivity checks (WIYN `-0.5 mag`, Keck2 `K`, Keck2 `K -0.5 mag`, and no-contrast ablation), the explicit `TIC 52005581` TPF exclusion (`22.3%` required eclipse vs `1.89%` empirical `3σ` limit), and the linear-per-event detrending sensitivity note (`NFPP = 1.04 × 10⁻³`). The statistical validation classification is unchanged; statistical validation does not constitute dynamical mass confirmation.
- 2026-12-30: **Gliese 12.02 (TIC 52005579.91)** measured again with one program, batch 8 of the catalogue, https://doi.org/10.5281/zenodo.25786379 (first published 2026-12-10, 10.5281/zenodo.25051339). Period 9.64785 d then, 9.64784 d now; radius 0.65 Earth radii then, 0.70 Earth radii now; FPP 1.3 %, NFPP below 0.0001 %. Record: https://github.com/dlab-anton/validated-exoplanets/tree/5b4c7600e0f1d062e127dd79556ffa7068f363d9/stars/TIC-52005579
- 2026-12-31: I added to the check of known signals that eumemic/exoplanets had this period as a raw peak in a search table of 2026-10-08. The measurements are unchanged.
