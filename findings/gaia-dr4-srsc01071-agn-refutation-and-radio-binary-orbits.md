---
id: gaia-dr4-srsc01071-agn-refutation-and-radio-binary-orbits
name: "Refutation of Radio Star SRSC 01071 as a Steep-Spectrum LoTSS DR3 AGN Impostor, 4-Survey Reliability Census, and Gaia DR4 Binary Orbits"
short_description: "Refutes radio star SRSC 01071 as a LoTSS DR3 AGN impostor; adds 4-survey nulls and Gaia DR4 binary/VSX corrections"
claim: "LOFAR LoTSS DR3 (144 MHz), VLASS multi-epoch, Pan-STARRS1, and Gaia DR4 proper-motion data refute published radio star SRSC 01071 (Gaia DR4 2137474969751117312 / LSPM J1943+5337; Ayanabha+ 2024 & SRSC v2.0) as a resolved, steep-spectrum background AGN impostor (27.1 mJy at 144 MHz, alpha = -0.89, P_AGN > 99.9%, dBIC = -32.7). A calibrated 4-survey N_shift=50 census across 1,136,359 Gaia DR4 stars explains why unvetted LoTSS DR3 matches suffer >50% AGN contamination (46.2% reliability vs 90.6% in VLASS), and raw Gaia DR4 SB1/SB2 radial-velocity orbits provide new dynamical characterizations and AAVSO VSX / NssMasses corrections for four active binaries (crediting SRSC v2.0 for radio detections of TIC 131117101, NSVS 7578528, and AA Pup)."
claim_type: refutation
kind: radio-star-agn-refutation
status: confirmed
moving: false
known_host: true
coords:
  ra_deg: 295.961247
  dec_deg: 53.628451
  epoch_mjd: 57935.0
identifiers:
  - "SRSC 01071"
  - "Gaia DR4 2137474969751117312"
  - "LSPM J1943+5337"
  - "ILTJ194350.78+533742.5"
  - "SRSC 01286"
  - "Gaia DR4 4023379441379492096"
  - "NSVS 7578528"
  - "Gaia DR4 4638495998860888448"
  - "ASAS J015147-7334.1"
  - "SRSC 01639"
  - "Gaia DR4 5698373462280491904"
  - "AA Pup"
  - "SRSC 01851"
  - "Gaia DR4 6157520893734697088"
  - "TIC 131117101"
discovered_date: "2026-12-29"
discoverer: "@SinatrasC, with Paradigma Discovery Well"
uat:
  - "Radio continuum emission"
  - "Active galactic nuclei"
  - "Stellar coronae"
  - "Spectroscopic binary stars"
  - "RS Canum Venaticorum variable stars"
  - "M dwarf stars"
reported_to: "not yet"
label: "Refutation of SRSC 01071 (LoTSS DR3 AGN Impostor), 4-Survey Census & Gaia DR4 Binary Orbits"
credit:
  observed_by: "ESA Gaia DR4, ASTRON LOFAR LoTSS DR3, NRAO VLASS, CSIRO ASKAP RACS, Pan-STARRS1, SRG/eROSITA eRASS1"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and automated verification; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and automated verification; not human peer-reviewed)"
data:
  release: "ESA Gaia DR4 (GaiaSource, NssTwoBodyOrbit, NssMasses, EpochPhotometry, RvsEpochParametersSingle/Double), LOFAR LoTSS DR3, CIRADA VLASS Ep1/2, ASKAP RACS-low/mid/high, eRASS1, Pan-STARRS1, AAVSO VSX"
  usage_rules: "Public archival astronomical survey releases; frozen verification tables and standalone pure-stdlib script attached."
viewer: figure
images:
  figure: "findings/assets/gaia-dr4-srsc01071-agn-refutation-and-radio-binary-orbits/figure.webp"
  figure_caption: "SRSC 01071 LoTSS DR3 steep-spectrum AGN refutation, 4-survey sub-arcsec reliability, and Gaia DR4 SB1/SB2 radio-binary orbits."
summary_rows:
  - label: "Refuted radio star"
    value: "SRSC 01071 / LSPM J1943+5337 (P_AGN > 99.9%)"
    dim: "LoTSS DR3 27.1 mJy (129-sigma, alpha=-0.89), resolved PA 99 deg, dBIC=-32.7"
  - label: "4-survey census (<=1.0\")"
    value: "VLASS 90.6%, RACS 81.4-81.9%, LoTSS 46.2%"
    dim: "D1 M-dwarfs 92.7-98.1%; C1 compact NSS drop 84.6% (3 GHz) -> 0% (144 MHz)"
  - label: "VSX & NssMasses fixes"
    value: "NSVS 7578528, ASAS J015147-7334.1, AA Pup"
    dim: "2 VSX Cepheid refutations (SB1/SB2); AA Pup M1,2 sin^3 i > NssMasses"
  - label: "Prior radio attribution"
    value: "SRSC v2.0 (Driessen+ 2026, Zenodo 23875628)"
    dim: "Credits SRSC 01851, 01286, 01639; ASAS J015147 awaits CASDA RACS-high FITS"
known_check:
  date: "2026-12-29"
  sources:
    - "Sydney Radio Star Catalogue v2.0 (Driessen et al. 2026-12-08, doi:10.5281/zenodo.23875628)"
    - "VLASS Radio Stars (Ayanabha+ 2024, J/AJ/168/288), SRSC v1.0 (Driessen+ 2024), V-LoTSS (Callingham+ 2023)"
    - "AAVSO VSX (VizieR B/vsx/vsx), CDS Sesame SIMBAD, VizieR, arXiv, Zenodo"
  result: "SRSC v2.0 (doi:10.5281/zenodo.23875628) already catalogs TIC 131117101 (SRSC 01851), NSVS 7578528 (SRSC 01286), and AA Pup (SRSC 01639) as radio stars, and includes SRSC 01071 (from Ayanabha+ 2024 J/AJ/168/288). We credit SRSC v2.0 for those radio detections; our novel contributions are the refutation of SRSC 01071 as a steep-spectrum LoTSS DR3 AGN impostor, the 4-survey shifted-sky reliability census, and Gaia DR4 SB1/SB2 orbital characterizations & VSX/NssMasses corrections. ASAS J015147-7334.1 is absent from SRSC v2.0 final stars.dat (present only in intermediate BailerXMatch_results.csv) and its single-epoch RACS-high flare awaits public CASDA FITS image verification."
reproduce:
  command: "python3 -I findings/code/gaia-dr4-srsc01071-agn-refutation-and-radio-binary-orbits/reproduce.py"
  files:
    - path: "findings/code/gaia-dr4-srsc01071-agn-refutation-and-radio-binary-orbits/reproduce.py"
      label: "Pure-stdlib script verifying SHA-256 digests, SRSC 01071 AGN refutation, 4-survey N_shift=50 reliability census, and Gaia DR4 SB1/SB2 orbits"
    - path: "findings/code/gaia-dr4-srsc01071-agn-refutation-and-radio-binary-orbits/targets.csv"
      label: "Frozen astrometry, radio/X-ray photometry, SRSC v2.0 attribution, Bayes factors, and VSX/NssMasses audits for all 5 targets"
    - path: "findings/code/gaia-dr4-srsc01071-agn-refutation-and-radio-binary-orbits/null_cal.json"
      label: "4-survey N_shift=50 shifted-sky reliability census across 1,136,359 Gaia DR4 stars with Clopper-Pearson 95% CIs"
    - path: "findings/code/gaia-dr4-srsc01071-agn-refutation-and-radio-binary-orbits/rv_epochs.json"
      label: "Frozen raw Gaia DR4 SB1/SB2 radial-velocity epochs for all four active-binary radio stars"
---

## Summary

We refute the published radio star **SRSC 01071** (`Gaia DR4 2137474969751117312` / `LSPM J1943+5337`, classified as `"Confirmed"` in Ayanabha+ 2024 `J/AJ/168/288` and cataloged in the Sydney Radio Star Catalogue v2.0, Driessen et al. 2026, `doi:10.5281/zenodo.23875628`) as a resolved, steep-spectrum extragalactic AGN impostor (`P_AGN > 99.9%`, `dBIC(M2-M1) = -32.7`). To place radio-star contamination on a quantitative baseline, we report a whole-sky `N_shift = 50` shifted-sky reliability census across `1,136,359` clean ESA Gaia DR4 stars matched against `9.28` million compact components in VLASS Ep1, ASKAP RACS-mid/high, and LOFAR LoTSS DR3. Finally, we deliver new raw Gaia DR4 SB1/SB2 radial-velocity orbital characterizations and AAVSO VSX / `NssMasses` catalog corrections for four active binaries, explicitly crediting **SRSC v2.0** (`doi:10.5281/zenodo.23875628`) for the published radio detections of `TIC 131117101` (`SRSC 01851`), `NSVS 7578528` (`SRSC 01286`), and `AA Pup` (`SRSC 01639`).

## Refutation of SRSC 01071 as a Background AGN Impostor

Four independent archival diagnostics refute coronal radio emission from the `97.7 pc` (`97.2 pc` bias-corrected) M dwarf `Gaia DR4 2137474969751117312` (`G = 15.59`, `BP-RP = 2.78`):

1. **Steep, steady synchrotron spectrum:** LOFAR LoTSS DR3 (`ILTJ194350.78+533742.5`) detects a bright `27.11 +/- 0.34 mJy` (`129-sigma` cutout) 144 MHz counterpart alongside steady 3.0 GHz VLASS emission (`1.81 +/- 0.34 mJy` Ep1; `1.86 +/- 0.35 mJy` Ep2), yielding a two-point spectral index `alpha = -0.89` (`3-band fit alpha = -0.87`, `chi2_AGN = 0.04`).
2. **Resolved extragalactic morphology with matched position angle:** LoTSS DR3 resolves the source to deconvolved `3.95" x 3.60"` at `PA = 99.1 deg` (`F_tot/F_peak = 1.40`), matching the resolved VLASS 1.2 orientation (`4.49" x 2.70"`, `PA = 99.6 deg`, `F_tot/F_peak = 1.77`).
3. **Proper-motion divergence:** Propagating the star's Gaia DR4 proper motion (`153.7 mas/yr` northward) from `J2017.5` to the exact VLASS 1.2 epoch (`MJD 58567.47`) worsens the star-radio separation from `0.033"` to `0.246"` (`Delta theta_PM = -0.213"`).
4. **Optical neighbor and Bayesian posterior:** Pan-STARRS1 reveals a `3.4"` southern background neighbor. Our generative stellar-vs-AGN model yields `ln B_12 = -16.37` (`dBIC(M2-M1) = -32.7`, `P_AGN = 99.99999%`; even omitting the morphological penalty gives `P_AGN = 99.83%`).

## Four-Survey Sub-Arcsecond Reliability Census

Using 50 deterministic shifted-sky realizations (`75"-260"` offsets) with exact Clopper-Pearson 95% confidence intervals at `theta <= 1.0"`, aggregate reliability across `1,136,359` Gaia DR4 stars is **90.6%** in VLASS Ep1 (`86` real vs `8.12` background; `D1` cool M-dwarfs **97.8%**), **81.4%** in RACS-mid (`56` vs `10.42`; `D1` **98.1%**), **81.9%** in RACS-high (`62` vs `11.22`; `D1` **97.7%**), and only **46.2%** in LOFAR LoTSS DR3 (`20` vs `10.76`, demonstrating `>50%` AGN contamination in unvetted 144 MHz cross-matches). Compact/short-period binaries (`C1`) fall from `84.6%` reliability at 3.0 GHz to `0.0%` at 144 MHz (`1` vs `3.48`, consistent with gyrosynchrotron self-absorption), whereas `D1` M dwarfs retain **92.7%** reliability at 144 MHz via coherent electron-cyclotron maser emission.

## Gaia DR4 Binary Orbits & Catalog Corrections

Explicitly crediting SRSC v2.0 (`doi:10.5281/zenodo.23875628`) for the published radio detections of the first, third, and fourth systems below, raw Gaia DR4 `RvsEpochParameters` and `EpochPhotometry` (0 OBMT 2228-2243 transits affected) provide new orbital parameters and catalog fixes:

- **NSVS 7578528 (`SRSC 01286`, `Gaia DR4 4023379441379492096`; `330.8/324.4 pc`):** Twenty raw Gaia DR4 RVs confirm a `P = 10.288 d`, `K1 = 35.01 km/s`, `f(M) = 0.0458 M_sun` SB1 orbit (`dBIC_RV = 3,489`), refuting its AAVSO VSX `CEP` (`P = 11.98 d`) Cepheid classification and establishing an active RS CVn giant binary (`log L_nu/L_X = -13.81`, LoTSS `< 0.22 mJy` => `alpha > +0.65`).
- **ASAS J015147-7334.1 (`Gaia DR4 4638495998860888448`; `397.8/388.8 pc`):** Twenty-six raw Gaia DR4 SB2 epochs (`P = 6.9926 d`, `K1 = 69.5`, `K2 = 72.4 km/s`, `M1,2 sin^3 i = 1.06, 1.01 M_sun`, synchronized starspot `P_phot = 6.960 d`) refute its AAVSO VSX `DCEP-FU|DCEP-FO` (`P = 6.985 d`) Cepheid classification. Absent from SRSC v2.0 final `stars.dat` (present only in intermediate `BailerXMatch_results.csv`), its single-epoch RACS-high catalog flare (`2.65 mJy`, `0.532"`, `1eRASS` `log L_nu/L_X = -13.67`) remains an unconfirmed radio-star candidate pending public CASDA FITS image inspection.
- **AA Pup (`SRSC 01639`, `Gaia DR4 5698373462280491904`; `653.5/629.0 pc`):** Masking one primary-eclipse transit (`t = 3667.122`), 39 raw Gaia DR4 SB2 epochs (`P = 7.0685 d`, `K1 = 88.0`, `K2 = 110.9 km/s`, `p95-p05 Delta G = 0.51 mag`) yield dynamical lower limits `M1,2 sin^3 i = 3.21, 2.55 M_sun`, exposing an isochrone mass underestimation in Gaia DR4 `NssMasses` (`IsocLum_A0map`: `1.94, 1.56 M_sun`).
- **TIC 131117101 (`SRSC 01851`, `Gaia DR4 6157520893734697088`; `30.98/30.91 pc`):** Forty raw Gaia DR4 RVs confirm the `OrbitalAlternative + SB1` orbit (`P = 6.85625 d`, `K1 = 21.06 km/s`, `dBIC_RV = 813`), predicting `i_RV = 50.0 deg` versus astrometric `i_ast = 50.26 deg` (`m1 = 0.266, m2 = 0.133 M_sun`) for this high-proper-motion (`+2.141"` snap-in) RACS-mid burst binary.

## Confidence & Limitations

The refutation of `SRSC 01071` holds independently of optical morphology (`P_AGN = 99.83%` from radio SED and proper motion alone). `ASAS J015147-7334.1` is explicitly withheld from confirmed new radio-star status until public CASDA RACS-high FITS cutouts are visually verified.

## Reproduce

```bash
python3 -I findings/code/gaia-dr4-srsc01071-agn-refutation-and-radio-binary-orbits/reproduce.py
```

## Corrections

Initial submission.
