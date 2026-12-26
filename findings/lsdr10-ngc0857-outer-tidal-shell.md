---
id: lsdr10-ngc0857-outer-tidal-shell
name: NGC 0857 (ESO 415-G006, PGC 8455)
short_description: "Candidate ~37–40 kpc southeast shell-like stellar feature around lenticular galaxy NGC 0857."
claim: "A 400-galaxy Tier-1 isolated nearby-galaxy sweep of DESI Legacy Imaging Surveys DR10 (SGA-2020 hosts, E(B-V) < 0.04, no SGA neighbor within 5 R26; 192-trial synthetic injection-recovery completeness 100% at mu_r = 29 and 84.4% at mu_r = 30 mag/arcsec^2) identifies a candidate SE outer shell-like stellar structure not found in the checked catalogs (centroid RA = 33.1990 deg, DEC = -31.9626 deg; R_peak = 154.5 arcsec = 37.0 kpc, sharp outer edge R_edge ~ 168 arcsec = 40.2 kpc ~ 2.25 R26, PA = 98-132 deg) around the spectroscopic S0 galaxy NGC 0857 (ESO 415-G006, PGC 8455, z_spec = 0.011695 +/- 0.000077, D_L = 50.54 Mpc). Across three independent host-subtraction baselines (unsubtracted outer-sky-zeroed, full-360 deg elliptical isophote median, and reflected NW-hemisphere median), the SE caustic rim (mu_r,0 = 25.94 +/- 0.06_sky +/- 0.02_sys mag/arcsec^2, rim (g-r)_0 = 0.743 +/- 0.004_sys matching the host outer halo 0.724) is detected at +19.3 to +22.1 sigma in LS DR10 r (24 empirical outer-sky apertures; +17.0 to +19.3 sigma in g), +22.5 to +24.4 sigma in separate DES DR1 reduction of DECam r (+18.4 to +20.1 sigma in g), and +7.44 sigma on independent non-DECam DSS2-Red plates, while the opposite NW control sector sits at -1.7 to +1.7 sigma (DR10) and -2.9 to -0.5 sigma (DES). An asymmetric sawtooth radial cliff (d(ln I)/d(ln r) = -12.5 to -18.7 in unsubtracted DR10; -15.8 to -17.1 in DES across 6 sky-placement and masking configurations), failed symmetric 2D Sersic modeling (n = 0.27 with dipolar caustic residual), 85.9 deg tangential alignment, halo color match, bright-star mask-growth stability to 60 arcsec (+13.6 sigma), and a flat unWISE W3 12 um cirrus null (Delta/MAD = +0.061) support a shell-like interpretation and disfavor a simple symmetric diffuse galaxy or DECam-only artifact. Follow-up tests reproduce the edge in an independent 1997 photographic plate; an asymmetric patch competes closely with a host-centred shell model, so physical association and tidal origin remain provisional. Historical aperture-scatter ratios are descriptive, not calibrated false-alarm probabilities."
claim_type: new discovery
kind: extragalactic-tidal-features
status: candidate
moving: false
known_host: true
hunt: extragalactic-tidal-features
uat:
  - Lenticular galaxies
  - Galaxy tides
  - Galaxy mergers
  - Stellar streams
  - Galaxy stellar halos
discoverer: "Rishabh Rai (@ronniecurious)"
discovered_date: "2026-12-26"
reported_to: not yet
viewer: figure
images:
  figure: findings/assets/lsdr10-ngc0857-outer-tidal-shell/figure.webp
  figure_caption: "Six-panel discovery and verification figure for NGC 0857 (ESO 415-G006, PGC 8455, z_spec = 0.011695, D_L = 50.54 Mpc). (A) Full-resolution 0.262 arcsec/px LS DR10 g/r/z RGB cutout (7.5 arcmin FOV, 25 kpc scale bar, N up, E left). (B) Deep asinh-stretched LS DR10 g+r image with photometry wedges (SE shell full, SE caustic rim, opposite NW control) and the only nearby Gaia star (G = 15.37, 40.7 arcsec away, magenta circle). (C) Host-subtracted (ell_360) LS DR10 g+r smoothed residual SNR map. (D) Independent DES DR1 DECam g+r residual SNR map at identical scale and stretch. (E) Unsubtracted total-light 1D radial r-band profiles comparing the SE shell (PA 104-126 deg) and opposite NW control in both LS DR10 and DES DR1, highlighting the peak at R = 154.5 arcsec (37.0 kpc) and sharp outward caustic cliff (d(ln I)/d(ln r) = -18.7 DR10, -12.3 DES). (F) Empirical 24-aperture blank-sky SNR across LS DR10 (g,r,i,z), DES DR1 (g,r,z), and non-DECam DSS2-Red."
coords:
  ra_deg: 33.153965
  dec_deg: -31.944630
identifiers:
  - NGC 0857
  - ESO 415-G006
  - ESO 415-6
  - PGC 8455
  - LEDA 8455
  - MCG-05-06-005
  - SGA 1224362
summary_rows:
  - label: Host galaxy
    value: "NGC 0857 (S0, z_spec = 0.011695 +/- 0.000077; D_L = 50.54 Mpc, 0.2394 kpc/arcsec)"
    dim: "SGA-2020 R26 = 74.73 arcsec (17.89 kpc), m_r,0 = 12.09, outer halo (g-r)_0 = 0.724, log10(M*/Msun) ~ 10.83"
  - label: SE outer shell (caustic rim)
    value: "R = 128-170 arcsec (30.6-40.7 kpc), peak 154.5 arcsec (37.0 kpc), rim mu_r,0 = 25.94 +/- 0.06 (sky) +/- 0.02 (sys)"
    dim: "DR10 r +19.3 to +22.1 sigma across 3 models; DES DR1 r +22.5 to +24.4 sigma; non-DECam DSS2-Red +7.44 sigma"
  - label: Shell-like morphology
    value: "Asymmetric caustic cliff d(ln I)/d(ln r) = -12.5 to -18.7 (DR10) / -15.8 to -17.1 (DES); 85.9 deg tangential"
    dim: "Symmetric Sersic fit leaves a rim residual; flexible asymmetric patch fits nearly as well as the shell in held-out blocks."
  - label: Null controls & cirrus
    value: "Opposite NW control -1.7 to +1.7 sigma (DR10), -2.9 to -0.5 sigma (DES); star mask to 60 arcsec retains +13.6 sigma"
    dim: "E(B-V) = 0.0238, b = -71.7 deg; unWISE W3 12 um (tile 0335m319) Delta/MAD = +0.061"
  - label: Integrated properties
    value: "m_r,0 = 17.37, M_r,0 = -16.15, log10(M*/Msun) = 8.77-8.82 (~6e8 Msun), L_shell / L_host = 0.77%"
    dim: "Sky/mask systematic stability across 6 configs: mu_r +/- 0.022 mag/arcsec^2, (g-r)_0 +/- 0.004 mag"
reproduce:
  command: python3 findings/code/lsdr10-ngc0857-outer-tidal-shell/reproduce.py --offline
  files:
    - path: findings/code/lsdr10-ngc0857-outer-tidal-shell/reproduce.py
      label: Standalone verification and live LS DR10 / DES DR1 FITS recomputation script
    - path: findings/code/lsdr10-ngc0857-outer-tidal-shell/results_summary.json
      label: Frozen photometry, 3-model host comparison, 6-config sky/mask robustness matrix, DSS2-Red & unWISE W3 checks
    - path: findings/code/lsdr10-ngc0857-outer-tidal-shell/followup/reproduce_followup.py
      label: Independent DSS2 plate and competing spatially blocked morphology models
credit:
  observed_by: "DESI Legacy Imaging Surveys DR10 (CTIO Blanco/DECam), Dark Energy Survey DR1 (DECam), DSS2-Red (UK Schmidt), Siena Galaxy Atlas 2020, ESA Gaia DR3, unWISE"
  measured_by: "Rishabh Rai (@ronniecurious)"
  found_by: "Rishabh Rai (@ronniecurious)"
data:
  survey: "DESI Legacy Imaging Surveys DR10; Dark Energy Survey DR1; DSS2-Red; unWISE W3; Gaia DR3"
  release: "Public archival releases (LS DR10 South, DES DR1, DSS2-Red, SGA-2020, Gaia DR3, unWISE)"
  usage_rules: "Public archival data only; no proprietary observations used."
known_check:
  checked_date: "2026-12-26"
  sources:
    - "All merged findings and open PRs in macrogrants/skydex (0 matches)"
    - "ESO/Uppsala (VII/34C), RC3 (VII/155/rc3), Arp-Madore (VII/170), Malin & Carter (1983)"
    - "Martinez-Delgado et al. (2023 A&A 669 A103, NGC 922); Miro-Carretero et al. (2023 A&A 669 L13; 2024 A&A 691 A196) and Tanoglidis et al. (2021 DES Y3 LSBGs J/ApJS/252/18)"
    - "SMUDGes I-IV (J/ApJS/240/1, 257/60, 261/11, 267/27), MATLAS (Bilek+2020), Kado-Fong+2018, HyperLEDA (VII/237/pgc)"
    - "OpenAlex and arXiv across NGC 857, NGC 0857, ESO 415-G006, ESO 415-6, PGC 8455, and MCG-05-06-005"
  result: "No matching tidal-shell or diffuse-galaxy catalog report was found in the checked sources. Follow-up 120 arcsec cone searches centred on the southeast feature itself also return no matches in the specified catalogs; this is a bounded screen, not exhaustive priority or physical-association evidence."
---

## Summary

From the same 400-galaxy Tier-1 isolated nearby-galaxy sweep of DESI Legacy Imaging Surveys DR10 that surfaced [PGC 127800](https://skydex.org/lsdr10-pgc127800-tidal-shell-umbrella), we report a second candidate low-surface-brightness tidal structure: a prominent outer shell-like arc ~2.5 arcmin SE of the lenticular galaxy **NGC 0857** (`ESO 415-G006`, `PGC 8455`, `MCG-05-06-005`, `SGA 1224362`; `z_spec = 0.011695 +/- 0.000077` from da Costa et al. 1991 via NED; `D_L = 50.54 Mpc`, `D_A = 49.38 Mpc`, `0.2394 kpc/arcsec` for `H0 = 70, Om0 = 0.30`).

During initial visual triage of the Tier-1 sweep, this isolated SE patch was temporarily deferred to test whether it might be an unrelated ultra-diffuse galaxy (UDG) or LSB dwarf. Subsequent quantitative 2D Sersic modeling, unsubtracted 1D radial caustic profiling, tangential geometry, and multi-band halo color comparison disfavored a simple symmetric diffuse-galaxy profile and support a candidate shell-like caustic edge morphology at `R_peak = 154.5 arcsec` (`37.0 kpc`), plunging sharply to zero sky at `R_edge ~ 168 arcsec` (`40.2 kpc`, `~2.25 R26`).

## Multi-Survey Detection & 3-Model Photometry

All optical measurements use full-resolution (`0.262 arcsec/px`, `1900 x 1900 px` = `8.3 arcmin` FOV) **LS DR10 (`g, r, i, z`)** and separately reduced **DES DR1 (`g, r, z`)** cutouts, plus an independent non-DECam **DSS2-Red** (UK Schmidt photographic plate) FITS cutout. The original empirical blank-sky ratios use scatter across 24 circular apertures placed at `R = 205 arcsec`. Some full-wedge controls can overlap; the independent plate check below uses disjoint apertures. These descriptive ratios are not calibrated global detection probabilities.

| Aperture | Host Baseline | DR10 `g` | DR10 `r` (`mu_r,0`) | DR10 `i` | DR10 `z` | DES `g` | DES `r` | DES `z` |
|---|---|---|---|---|---|---|---|---|
| **SE Shell Rim** (`142-168"`, `PA 102-128 deg`) | Unsubtracted | +19.3s | **+22.1s** (25.79) | +22.5s | +18.0s | +20.1s | **+24.4s** | +15.1s |
| **SE Shell Rim** | Full-360 `ell_360` | +17.0s | **+19.3s** (25.94) | +19.8s | +15.7s | +18.4s | **+22.5s** | +13.7s |
| **SE Shell Rim** | NW-Hemi `nw_hemi` | +18.4s | **+20.9s** (25.87) | +21.5s | +17.1s | +19.7s | **+24.1s** | +14.9s |
| **SE Shell Full** (`128-170"`, `PA 98-132 deg`) | Full-360 `ell_360` | +13.3s | **+15.0s** (26.30) | +15.3s | +14.0s | +13.0s | **+20.6s** | +11.3s |
| **Opposite NW Control** (`128-170"`, `PA 278-312 deg`) | Unsubtracted | +1.2s | +1.7s (28.70) | +1.7s | +1.7s | -0.5s | -0.5s | -0.7s |
| **Opposite NW Control** | NW-Hemi `nw_hemi` | -0.4s | -0.2s | +0.0s | +0.1s | -1.0s | -1.3s | -0.9s |

- **Non-DECam Telescope Confirmation (DSS2-Red):** Recovered at **`+7.44 sigma`** in the SE shell aperture vs `+1.45 sigma` in the opposite NW control, and directly visible at identical position and curvature in matched-scale unsubtracted LS DR10 `r`, DES DR1 `r`, and DSS2-Red imaging, disfavoring DECam-specific flat-field or scattered-light artifacts.
- **Azimuthal Counter-Shell Scan:** Across 12 azimuthal `30 deg` sectors in `ell_360 r`, only the SE shell sectors (`PA 90-120 deg: +11.2 sigma`, `PA 120-150 deg: +7.4 sigma`) are significant; all other 10 outer sectors are `<= +0.4 sigma` and no inner sector (`R = 60-125 arcsec`) exceeds `+1.5 sigma`.

## Quantitative shell-like morphology and competing diffuse-object explanation

1. **Asymmetric Sawtooth Caustic Cliff:** Along the SE radial wedge (`PA = 104-126 deg`) in unsubtracted `r`-band light, the profile rises gradually inward (`w_in = 21.6 arcsec` DR10) to a peak at `R_pk = 154.5 arcsec` (`37.0 kpc`) and plunges sharply outward (`w_out = 11.4 arcsec`, `d(ln I)/d(ln r) = -18.7` DR10, `-12.3` DES across the full cliff window; `-12.5 to -14.0` DR10 and `-15.8 to -17.1` DES across 6 sky/mask configurations) to zero sky at `R ~ 168 arcsec` (`40.2 kpc`). The opposite NW control stays flat near zero.
2. **Symmetric 2D Sersic Fit:** Fitting a symmetric 2D Sersic model yields a flat-topped `n = 0.27` (`R_eff = 21.0 arcsec = 5.0 kpc`, `b/a = 0.48`) and leaves a coherent dipolar arcuate positive/negative residual directly along the sharp outer caustic rim.
3. **Concentric Tangential Alignment:** The fitted major axis (`PA = 21.1 deg`) lies **`85.9 deg`** from the host radial vector (`PA = 115.2 deg`; `90.0 deg` = perfectly concentric).
4. **Host Halo Color Match:** Rim `(g-r)_0 = 0.743 +/- 0.004_sys` (full wedge `0.776 +/- 0.109_stat`, `(r-z)_0 = 0.535 +/- 0.106`) matches NGC 0857's outer halo (`R = 35-60 arcsec`, `(g-r)_0 = 0.724`, `(r-z)_0 = 0.581`) within `< 0.5 sigma`.

## Sky-Placement, Cirrus, & Bright-Star Null Controls

- **Local-Background & Masking Robustness (6 Configurations):** Varying the unsubtracted sky estimator across (i) global outer ring `190-240"`, (ii) local SE-only outer sky `185-230"` (`PA 70-160 deg`), (iii) identical-radius flanking tangential sky (`R = 128-170"`, `PA 58-88 deg` & `142-172 deg`), and (iv) a full 2D tilted sky plane, plus tight/nominal/loose source masks (`3/4/5 sigma`), shifts `mu_r,0` by only **`+/- 0.022 mag/arcsec^2`** (`25.788-25.833`) and `(g-r)_0` by only **`+/- 0.004 mag`** (`0.740-0.748`), while maintaining `+16.9 to +28.2 sigma` (DR10) and `+18.4 to +27.6 sigma` (DES).
- **Galactic Cirrus Null:** Real NERSC unWISE W3 12 um coadd (tile `0335m319`, `2.75 arcsec/px`) yields **`Delta / MAD = +0.061`** across 24 outer-sky apertures (`E(B-V) = 0.0238`, `b = -71.7 deg`).
- **Bright-Star PSF-Wing & Mask-Growth Null:** Gaia DR3 lists only 1 star (`G = 15.37`, `40.7 arcsec` away at `R_host = 192.5 arcsec`) within `120 arcsec` of the shell. Growing its mask out to `45 arcsec` (`+20.1 sigma`) and `60 arcsec` (covering 75% of the aperture) still retains **`+13.6 sigma`**. The brightest star in the `8.3 arcmin` frame (`G = 13.84`) has PSF wings at `mu_r = 28.25-29.22` at `25-60 arcsec`, more than 3 mag fainter than the shell rim.

## Integrated properties (conditional on host distance) & caveats

- Assuming association with NGC 0857 and its adopted distance, integrated extinction-corrected photometry (`se_shell_full`, `ell_360`): `m_r,0 = 17.37`, `M_r,0 = -16.15` (`L_r = 2.08 x 10^8 L_sun`), stellar mass `log10(M*/Msun) = 8.77` (Bell+2003 Chabrier) to `8.82` (Roediger & Courteau 2015 Chabrier), or `~6 x 10^8 M_sun`, corresponding to `L_r,shell / L_r,host = 0.77%`.
- **Caveats:** Physical association with NGC 0857 is provisional and based on morphology and photometry rather than spectroscopy (no spectrum exists at `mu_r ~ 26`). No NW counter-shell is detected above noise (`<= +0.4 sigma`), which is common in single-sided or multi-radius minor-merger shell systems.

## Independent validation and competing-model check (2026-12-26)

The independently retrieved STScI DSS2-Red UK Schmidt AAO-SES plate A2XE (1997-11-22) reproduces the southeast brightness edge with native WCS, a robust local sky plane, no host subtraction and 15/30 arcsec known-star masks. The rim mean divided by disjoint blank-aperture scatter is 6.22/7.18, versus 0.42/0.45 in the NW control. The SE sector median rises about 36% from the 125–142 to 150–160 arcsec bands and falls 70%/64% in 168–180 arcsec. The full wedge uses 19 geometrically disjoint circular sky controls instead of 24 overlapping ones. Photographic scanner values are not calibrated linear flux; the exact radial peak and significance are not independently determined. This supports a real diffuse structure, not its physical association. See the [plate profile and image](assets/lsdr10-ngc0857-outer-tidal-shell/independent-dss2.webp) and [reproducible check](code/lsdr10-ngc0857-outer-tidal-shell/followup/REPORT.md).

A host-centred 120 arcsec coordinate cone cannot reach the feature centre (approximately 152 arcsec from the host). Actual 120 arcsec VizieR cones at RA 33.1990°, Dec −31.9626° returned no matching records in DES Y3 LSBGs, SMUDGes II–IV, 2MASS XSC, APM, Arp–Madore, ESO/Uppsala and RC3. Catalogue selection and completeness remain limited.

We also compared three phenomenological profiles on DR10 r, DES DR1 r and the independent DSS2-Red plate: a host-centred asymmetric shell, a straight asymmetric patch and a symmetric elliptical Sérsic. Identical local sky plane or quadratic nuisance fits and four spatially blocked holdouts (12 arcsec blocks, 3 arcsec bins) were used. The shell reduces held-out RMSE relative to the Sérsic by 5.8–7.3% in the two DECam reductions; relative to the asymmetric patch the improvement is only 0.7–1.3%. DSS2 slightly favours the patch. The data support a shell-like asymmetric edge, but the short arc does not uniquely establish host-centred curvature or exclude a separate diffuse object. No calibrated model odds or physical association are claimed. See [model comparison](assets/lsdr10-ngc0857-outer-tidal-shell/morphology-models.webp), [methods and results](code/lsdr10-ngc0857-outer-tidal-shell/followup/MORPHOLOGY-REPORT.md).

AI assistance: OpenAI ChatGPT assisted with this dated validation, catalogue queries, image reprocessing, model comparison and drafting. Original discovery and measurement credit are unchanged.

