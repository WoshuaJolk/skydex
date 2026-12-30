---
id: sutlej-twin-branch-6d-rvs-rrlyrae
name: "Sutlej Twin-Branch Stream: First 6D Gaia DR4 RVS Confirmation & Blind RR Lyrae Distance Gradient"
short_description: "First 6D Gaia DR4 RVS velocities across both Sutlej branches (-157.4 km/s) and 17 RR Lyrae measuring 3D gradients"
claim: "Seven Gaia DR4 RVS velocities across both parallel branches of the ultra-metal-poor Sutlej stream (Branch 1 median v_GSR = -156.3 km/s, Branch 2 median -156.8 km/s; weighted mean -157.4 +/- 4.2 km/s with sigma_int = 8.0 km/s; held-out dBIC = +39.37 vs smooth halo and +42.33/+58.12 vs unperturbed Tucana III) provide the first 6D spectroscopic confirmation of Sutlej, independently corroborated by a blind whole-sky Gaia DR4 VariRrlyrae potential-free VelPCA detection and 17 halo-calibrated RR Lyrae resolving parallel distance gradients (+0.674 kpc/deg, RMS = 0.91 kpc; joint held-out dBIC = +106.31)."
claim_type: discovery
hunt: new-stellar-streams
kind: stellar-stream
status: confirmed
moving: false
known_host: false
coords:
  ra_deg: 1.872
  dec_deg: -57.197
  epoch_mjd: 57935.0
identifiers:
  - "Sutlej"
  - "Gaia DR4 4919934107570406784"
  - "Gaia DR4 6496645223594525056"
  - "Gaia DR4 4922910176309605376"
  - "Gaia DR4 4906642592538760960"
  - "Gaia DR4 6496481568160615168"
  - "Gaia DR4 4919112493210997888"
  - "Gaia DR4 4906315934505919488"
discovered_date: "2026-12-29"
discoverer: "@SinatrasC, with Paradigma Discovery Well"
uat:
  - "Stellar streams"
  - "Milky Way stellar halo"
  - "RR Lyrae variable stars"
  - "Radial velocity"
  - "Halo stars"
reported_to: "not yet"
credit:
  observed_by: "ESA Gaia DR4 (GaiaSource, GaiaSourceWithRv, VariRrlyrae), SpecCLIP Metal-Poor Halo RGB Catalog"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and automated verification; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and automated verification; not human peer-reviewed)"
data:
  release: "ESA Gaia DR4 (VOParquet), SpecCLIP Distant Halo RGB Catalog (arXiv:2612.41003)"
  usage_rules: "Public archival astronomical survey releases; compact frozen proof tables and standalone pure-stdlib verification script attached."
viewer: figure
images:
  figure: "findings/assets/sutlej-twin-branch-6d-rvs-rrlyrae/figure.webp"
  figure_caption: "Sutlej twin-branch stream: 18 strict SpecCLIP RGBs, 7 Gaia DR4 6D RVs (-157.4 km/s), and 17 blind RR Lyrae distances."
summary_rows:
  - label: "First 6D RVS Lock"
    value: "7 Gaia DR4 RVS (-156.3 vs -156.8 km/s)"
    dim: "Weighted v_GSR = -157.4 +/- 4.2 km/s (sigma_int=8); dBIC = +39.37 vs halo (+30.22 cleanest 5)"
  - label: "Tucana III Separation"
    value: "+42.2 to +49.8 km/s off Tuc III"
    dim: "dBIC = +42.33 (core) / +58.12 (tail); confirms Burdett+2026 LMC-perturbed prediction"
  - label: "Gaia DR4 RR Lyrae 3D"
    value: "17 RRLs (13 strict non-Tuc III)"
    dim: "dd/dDec = +0.674 kpc/deg, B1 +2.25 kpc, RMS = 0.91 kpc; dBIC_(d+[Fe/H]) = +66.93"
  - label: "Blind VelPCA & Nulls"
    value: "Sole masked RRL pass; 0/500 RGB null"
    dim: "Joint held-out dBIC = +106.31; 0/24 NSS/astrometric flags; RUWE 0.94-1.04"
known_check:
  date: "2026-12-29"
  sources:
    - "Nidever (2024), Burdett et al. (2026, arXiv:2611.29794), galstreams (Mateu 2023), CCATS (arXiv:2612.39517)"
    - "Skydex claims ledger, VizieR paper tables, Zenodo, arXiv full-text index, CDS Sesame SIMBAD"
  result: "Sutlej was discovered photometrically and astrometrically by Nidever (2024) and mapped in DELVE DR3 by Burdett et al. (2026, arXiv:2611.29794), who explicitly stated radial velocities had not yet been measured and predicted v_hel ~ -100 to -50 km/s. Zero prior spectroscopic RVs, zero galstreams entries, and zero Skydex findings exist. One RGB (Gaia DR4 4917991682841282176) matched CCATS Tucana III and was removed; four southern Branch 2 RR Lyrae overlapping Tucana III / Burdett+2026 Segment 4 are explicitly flagged."
reproduce:
  command: "python3 -I findings/code/sutlej-twin-branch-6d-rvs-rrlyrae/reproduce.py"
  files:
    - path: "findings/code/sutlej-twin-branch-6d-rvs-rrlyrae/reproduce.py"
      label: "Standalone pure-stdlib offline verifier recomputing branch medians, intrinsic-dispersion weighted mean RV, and parallel RR Lyrae OLS gradients (17 total and 13 strict non-Tuc III)"
    - path: "findings/code/sutlej-twin-branch-6d-rvs-rrlyrae/sutlej_6d_rvs_members.csv"
      label: "Frozen table of the 7 first-epoch Gaia DR4 RVS giants across Sutlej Branch 1 and Branch 2"
    - path: "findings/code/sutlej-twin-branch-6d-rvs-rrlyrae/sutlej_rrlyrae_members.csv"
      label: "Frozen table of the 17 halo-GC-calibrated Gaia DR4 RR Lyrae (with Tucana III Segment 4 overlap flags)"
    - path: "findings/code/sutlej-twin-branch-6d-rvs-rrlyrae/proof_summary.json"
      label: "Integrity-sealed summary of held-out dBIC comparisons, N=500 RGB and N=600 RR Lyrae null calibrations, and Gaia DR4 forensic checks"
  data_inputs: "ESA Gaia DR4 (GaiaSource, GaiaSourceWithRv, VariRrlyrae); SpecCLIP Metal-Poor Halo RGB Catalog (arXiv:2612.41003)"
---

## What is claimed

We present the first 6D spectroscopic radial-velocity confirmation of the split, ultra-metal-poor **Sutlej** halo stream across both parallel branches using **7 Gaia DR4 RVS** red giants (`v_GSR = -157.4 +/- 4.2 km/s`, including `sigma_int = 8.0 km/s`), independently corroborated by a blind whole-sky **Gaia DR4 `VariRrlyrae`** potential-free `VelPCA` detection and **17 halo-GC-calibrated RR Lyrae** (`13` strictly disjoint from Tucana III) that measure parallel 3D distance gradients (`dd/dDec = +0.674 kpc/deg`, `RMS = 0.91 kpc`).

## Data and method

We combine the SpecCLIP Gaia DR4 XP metal-poor halo giant catalog (`740,054` stars, `204,185` clean RVs) with all `245,812` whole-sky Gaia DR4 `VariRrlyrae` stars joined to `GaiaSource`. RR Lyrae Wesenheit (`W = G - 1.90(BP-RP)`) and `G0` PLZ zero-points are calibrated directly on uncrowded halo anchors (`NGC 5466`, `M15`, `M53`, `Sculptor`, `Draco`; `-1.2%` to `+3.0%` bias, avoiding the `+16%` LMC BP/RP crowding offset), yielding `89,813` outer-halo RR Lyrae (`12-120 kpc`, `|b| >= 15 deg`). After masking the Magellanic Clouds, Sagittarius (`|B_Sgr| < 12 deg`), `372` MW satellites/GCs, `12,495` CCATS structures, and `217` `galstreams` tracks, we run potential-free, chemistry-free `VelPCA` across `26,579` masked RR Lyrae and evaluate held-out radial velocities, distances, and metallicities with competing models `M1` (coherent twin-branch stream) vs `M2` (empirical smooth halo), `M3` (single branch), and `M4` (unperturbed Tucana III).

## Measurements and model comparison

- **First 6D Radial Velocities (`N = 7`, all Gaia DR4 RVS):** Branch 1 (`4` stars: `4906315934505919488`, `4906642592538760960`, `4919934107570406784`, `4922910176309605376`) yields median `v_hel = -66.6 km/s`, `v_GSR = -156.3 km/s` (`MAD = 8.2 km/s`, `[Fe/H] = -2.45`). Branch 2 (`3` stars: `4919112493210997888`, `6496481568160615168`, `6496645223594525056`) yields median `v_hel = -72.0 km/s`, `v_GSR = -156.8 km/s` (`MAD = 13.7 km/s`, `[Fe/H] = -2.39`). Both branches agree to `0.5 km/s`, directly validating Burdett et al. (2026)'s pre-DR4 N-body prediction (`v_hel ~ -100 to -50 km/s`). Against the empirical local off-stream 6D halo (`N = 532`, `-6.1 +/- 113.6 km/s`), held-out RV `dBIC(M1 vs M2) = +39.37`, remaining `+30.22` even after dropping both weakest stars (`4906315934505919488` with `rv_err = 20.48 km/s` and `4919112493210997888` at `1.85 deg` from Tucana III). Relative to unperturbed Tucana III (`-199.6` core / `-207.2 km/s` tail), `dBIC(M1 vs M4) = +42.33 / +58.12` (`10-12 sigma`), confirming an LMC-sheared orbital wrap or co-orbiting tributary (`r_apo ~ 50 kpc`, `e ~ 0.82`).
- **Blind Whole-Sky RR Lyrae `VelPCA` & 3D Gradient:** Across all `26,579` strictly masked RR Lyrae (`12-120 kpc`), Sutlej (`RA = 1.87 deg, Dec = -57.20 deg, d = 28.55 kpc, N = 10, 4 seeds`) is the sole surviving `VelPCA` component (`0/200` FP in `12-25` and `50-120 kpc`, `7/200` high-`|b|` FP in `25-50 kpc`). Full twin-branch matching recovers `17` RR Lyrae (`4` Branch 1, `13` Branch 2; `[Fe/H]_med = -2.14`) fitting a parallel gradient `dd/dDec = +0.674 kpc/deg` with Branch 1 `+2.25 kpc` farther than Branch 2 (`RMS = 0.91 kpc`; `dBIC_d = +34.25`, `dBIC_(d+[Fe/H]) = +66.93`, `dBIC(M1 vs M3) = +9.05`). Joint held-out `dBIC(M1 vs M2) = +106.31`.

## Confidence and limitations

Chemistry-free on-branch RGB selection (`Dec in [-59, -52] deg`, `dpm <= 0.25 mas/yr`, `d < 40 kpc`) yields `18/18` ultra-metal-poor stars (`[Fe/H] < -1.8`, median `-2.45`, `0/500` velocity-permuted nulls, `p = 0.0020`, after dropping one CCATS Tucana III star `4917991682841282176`). All `24` headline stars (`7` RVS + `17` RR Lyrae) have `0` Gaia DR4 non-single-star flags across all 15 NSS tables, `RUWE = 0.94-1.04`, `|plx_z| <= 1.9 sigma`, and `0` SMC contaminants. Four southern Branch 2 RR Lyrae overlap Tucana III / Burdett+2026 Segment 4; excluding them leaves `13` strict non-overlap RR Lyrae (`dd/dDec = +0.539 kpc/deg`, `RMS = 0.89 kpc`, Branch 1-2 offset `+1.57 kpc`, `dBIC(M1 vs M3) = +2.42`). All 5 Sutlej fields lie outside Euclid DR1 Wide coverage (`0` sources).

## Reproduce

```bash
python3 -I findings/code/sutlej-twin-branch-6d-rvs-rrlyrae/reproduce.py
```

## Corrections

Initial submission (2026-12-29).
