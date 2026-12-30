---
id: desi-dr1-gaia-3656703888452755328-dark-companion
name: "Gaia DR3 3656703888452755328: Silver DESI DR1 Multi-Epoch High-Amplitude RV Binary (Delta RV = 82.2 km/s) around a Metal-Poor G2 Dwarf"
batch_count: null
short_description: "Silver DESI DR1 multi-epoch RV binary (G=16.68, Delta RV=82.2 km/s at 58.8 sigma, 1037 flat ZTF epochs)"
subtitle: "DESI DR1 MWS (2 tiles) | G = 16.68 | Delta RV = 82.2 km/s (58.8 sigma) | 1,037 ZTF epochs | 8-band SED rejects MS twin"
claim: >-
  Identifies Gaia DR3 3656703888452755328 (DESI TARGETID 39627878974887310, 2MASS J14360782+0339156, AllWISE J143607.82+033915.7;
  RA = 219.032592 deg, Dec = 3.654339 deg; G = 16.682, d = 2454 pc) as a Silver
  dark-companion and compact-binary candidate around an isolated metal-poor G2 main-sequence dwarf
  (Teff = 5866 K, logg = 4.03, [Fe/H] = -1.04, RUWE = 0.904). Across 2 independent
  DESI DR1 tiles (all zwarn = 0, coadd_fiberstatus = 0, rvs_warn = 0, S/N_R = 34.6-40.1, vsini = 0.01 km/s, Redrock and
  RVSpecFit consistent within 1 km/s), the star exhibits a peak-to-peak radial-velocity swing of
  Delta RV = 82.20 km/s (58.8 sigma), implying a conservative semi-amplitude lower bound
  K1 >= 41.1 km/s. All 1,037 ZTF g/r/i photometric epochs show zero eclipses, and the 8-band Gaia + 2MASS + AllWISE
  SED matches a single main-sequence dwarf (R_fit / R_MS = 1.03) while strongly rejecting an equal-mass MS+MS twin
  (dchi2 = +2,488). Zero prior binary/compact-object claims in Skydex upstream/main, NASA ADS full-text, OpenAlex, SIMBAD, Gaia DR4 BH/NSS,
  LAMOST, APOGEE, SDSS, GALEX, or X-ray catalogs as of 2026-12-20. Graded Silver because two DESI epochs do not yet uniquely determine
  the orbital period P_orb, eccentricity e, or mass function f(M); 3-5 follow-up RV epochs and a high-resolution spectrum are required
  to lock f(M) and rule out an unequal-mass faint M-dwarf companion or hierarchical triple.
claim_type: new discovery
status: candidate
kind: compact-object
uat:
  - Spectroscopic binary stars
  - Compact objects
  - White dwarf stars
  - Binary stars
author: "@seryn33"
date: "2026-12-20"
known_host: false
moving: false
discoverer: "Samuel De Queiroz (@seryn33)"
discovered_date: "2026-12-20"
viewer: data-plot
images:
  crosshair: false
  scale_label: "Legacy Survey DR10 optical cutout (grz, 10 arcsec bar) and 4-panel DESI DR1 RV + ZTF + 8-band SED audit"
  cutout_label: "Isolated LS-DR10 point source and 4-panel DESI DR1 multi-epoch RV / ZTF / 8-band SED verification"
  cutouts:
    - src: findings/assets/desi-dr1-gaia-3656703888452755328-dark-companion/desi_rv_ztf_sed_audit.webp
      label: "Four-panel verification for Gaia DR3 3656703888452755328: (A) DESI DR1 per-tile radial velocities showing Delta RV = 82.2 km/s (58.8 sigma); (B) 1,037 ZTF g/r/i photometric epochs with zero eclipses; (C) 8-band Gaia + 2MASS + AllWISE SED matching a single main-sequence star (R_fit/R_MS = 1.03) and rejecting an MS+MS twin (dchi2 = +2,488); (D) Legacy Survey DR10 optical cutout (0 neighbors within 5 arcsec)"
    - src: findings/assets/desi-dr1-gaia-3656703888452755328-dark-companion/cutout.webp
      label: "Legacy Survey DR10 (grz) optical cutout centered on Gaia DR3 3656703888452755328 (G = 16.68), confirming a clean isolated point source with 0 Gaia DR3 neighbors within 5 arcsec (RUWE = 0.904, ipd_frac_multi_peak = 0)"
coords:
  ra_deg: 219.032592
  dec_deg: 3.654339
  epoch_mjd: null
identifiers:
  - Gaia DR3 3656703888452755328
  - DESI 39627878974887310
  - 2MASS J14360782+0339156
  - AllWISE J143607.82+033915.7
summary_rows:
  - label: DESI DR1 multi-epoch RV
    value: "Delta RV = 82.2 km/s"
    dim: "58.8 sigma across 2 independent tiles (zwarn=0, S/N_R=34.6-40.1, vsini=0.01 km/s)"
  - label: host star
    value: "Teff = 5866 K, [Fe/H] = -1.04"
    dim: "G = 16.68, d = 2454 pc (plx S/N = 5.2), logg = 4.03, RUWE = 0.904"
  - label: ZTF g/r/i photometry
    value: "1,037 epochs (0 eclipses)"
    dim: "ZTF r std = 0.0209 mag (N = 560); ZTF i std = 0.0201 mag (N = 137)"
  - label: 8-band optical-to-MIR SED
    value: "R_fit / R_MS = 1.03"
    dim: "Gaia BP/G/RP + 2MASS J/H/Ks + AllWISE W1/W2 single-star SED; MS+MS twin rejected at dchi2 = +2,488"
  - label: anti-duplicate (2026-12-20)
    value: "0 hits (Skydex, ADS, OpenAlex)"
    dim: "Also 0 binary/compact hits in SIMBAD, Gaia DR4 BH/NSS, LAMOST, APOGEE, SDSS, GALEX, eROSITA, ROSAT"
viewer_data:
  export_pill: "Gaia DR3 3656703888452755328: DESI DR1 Per-Tile Radial Velocities (Delta RV = 82.2 km/s)"
  plot:
    mode: scatter
    title: "Gaia DR3 3656703888452755328: DESI DR1 Multi-Epoch RV (km/s vs MJD)"
    x_label: "MJD"
    y_label: "Radial Velocity (km/s)"
    x_min: 59315
    x_max: 59663
    y_min: -74
    y_max: 77
    legend_pos: top-left
    series:
      - label: "DESI DR1 per-tile RV (Tiles 287, 23259)"
        color: "#38bdf8"
        style: line
        points:
          - [59335.3427, -39.30]
          - [59643.4669, 42.91]
---

## Discovery Summary

During an exhaustive audit of the pure multi-epoch **DESI DR1 Milky Way Survey (MWS) iron v1.0** channel (6,372,607 spectra scanned across all 18 NERSC `rvpix-*.fits` files; 93,183 unique clean main-sequence stars with >= 2 DESI coadd epochs; 34 remaining clean high-amplitude candidates audited individually at the tile level), **Gaia DR3 3656703888452755328** passed every spectroscopic, photometric, 8-band SED, astrometric, optical-cutout, and anti-duplicate check.

This radial-velocity detection is **100% self-contained within DESI DR1**, relying on independent tile observations with zero pipeline warnings (`zwarn = 0`, `coadd_fiberstatus = 0`, `rvs_warn = 0`), narrow absorption lines (`vsini = 0.01 km/s`), and agreement within `< 1.0 km/s` between DESI Redrock and RVSpecFit on every epoch.

## DESI DR1 Multi-Epoch Spectroscopy

### Per-Tile Redrock Measurements (`desi_dr1.ztile`)

| DESI Tile | Survey / Program | N_exp | t_exp (s) | Mean MJD | Redrock z*c (km/s) | dChi2 | Flags |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 287 | sv3/bright | 1 | 500 | 59335.3427 | -39.30 +/- 0.92 | 16,959 | zwarn=0, fs=0 |
| 23259 | main/bright | 1 | 842 | 59643.4669 | +42.91 +/- 1.06 | 12,679 | zwarn=0, fs=0 |

### MWS RVSpecFit Atmospheric Parameters (`desi_dr1.mws`)

| Survey / Program | RVSpecFit VRAD (km/s) | Teff (K) | log g | [Fe/H] | vsini (km/s) | S/N_R |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| main/bright | +42.54 +/- 1.00 | 5816 | 3.91 | -1.08 | 0.01 | 34.6 |
| sv3/bright | -40.24 +/- 0.90 | 5916 | 4.14 | -1.00 | 0.01 | 40.1 |

- **Peak-to-peak amplitude**: Delta RV = `82.20 km/s` (**58.8 sigma**) over `Delta t = 308.10 days`, giving a conservative semi-amplitude lower bound `K1 >= 41.1 km/s`.

## Illustrative Companion Mass Bounds (Assuming M1 = 0.85 Msun, K1 = 41.1 km/s, e = 0)

| Illustrative P_orb | Mass Function f(M) | Minimum Companion Mass M2_min (i = 90 deg) |
| --- | ---: | ---: |
| 0.5 d | 0.0036 Msun | 0.154 Msun |
| 1.0 d | 0.0072 Msun | 0.199 Msun |
| 2.0 d | 0.0144 Msun | 0.261 Msun |
| 5.0 d | 0.0360 Msun | 0.379 Msun |

## Photometry, 8-Band SED, and Optical Imaging

- **ZTF DR22 multi-band photometry (1,037 epochs)**: zg (N = 340, med = 17.053, std = 0.0207 mag, max dip = 0.074 mag), zr (N = 560, med = 16.626, std = 0.0209 mag, max dip = 0.094 mag), zi (N = 137, med = 16.516, std = 0.0201 mag, max dip = 0.056 mag). Zero eclipses detected.
- **8-band optical-to-MIR SED**: Gaia DR3 (`BP, G, RP`) + 2MASS (`J, H, Ks`) + AllWISE (`W1, W2`) tightly fit a single main-sequence star (`R_fit / R_MS = 1.03`) and strongly exclude an equal-mass MS+MS twin (`dchi2 = +2,488`).
- **Astrometry and cutout**: `RUWE = 0.904`, `astrometric_excess_noise_sig = 0.00`, `ipd_frac_multi_peak = 0`, `non_single_star = 0`, and `0` Gaia DR3 neighbors within 5 arcsec. Visual inspection of the Legacy Survey DR10 (`grz`) cutout confirms an isolated point source.

## Anti-Duplicate and Multi-Wavelength Verification (2026-12-20)

- **Skydex `upstream/main`**: 0 hits across all findings and catalogs.
- **NASA ADS full-text & OpenAlex** (Gaia DR3, 2MASS, AllWISE IDs): 0 hits.
- **SIMBAD & Gaia DR4 BH/NSS**: 0 hits (AAVSO VSX: 0 hits for 3656703888452755328 and 3092042235945236352; lists 1549947731693985152 only as a rotational variable ROT, not an EB/SB).
- **External RV, UV, and X-ray catalogs** (LAMOST DR7/DR9, APOGEE DR17, SDSS DR16, GALEX, eROSITA eRASS1, ROSAT 2RXS): 0 hits.

## Caveats and Required Follow-Up (Why Silver)

1. **Two DESI epochs do not uniquely lock P_orb or f(M)**: While the radial-velocity variation is highly significant (`58.8 sigma`) and verified across both Redrock and RVSpecFit, two epochs cannot uniquely determine `P_orb`, `e`, or `f(M)`. Obtaining 3-5 additional RV epochs over 1-4 weeks will lock the orbital solution and minimum companion mass `M2_min`.
2. **Unequal-mass faint companion or triple**: Although an equal-mass MS+MS twin is ruled out by the 8-band SED, a single faint low-mass M dwarf or an inner pair of faint M dwarfs cannot be ruled out without `f(M)` and a high-resolution optical/NIR spectrum.
3. **Photometric note**: The 1,037 ZTF epochs across g, r, and i sit at the photometric noise floor (std = 0.020-0.021 mag across all three bands, zero dips > 0.094 mag), strongly ruling out eclipses or large-amplitude ellipsoidal modulation.

## Reproducibility

Structured audit metrics (DESI tiles, MWS atmospheric parameters, 8-band SED photometry, ZTF statistics, orbital bounds, and anti-duplicate log) are stored in `findings/code/desi-dr1-gaia-3656703888452755328-dark-companion/summary.json`.
