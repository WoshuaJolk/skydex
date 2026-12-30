---
id: desi-dr1-gaia-3092042235945236352-dark-companion
name: "Gaia DR3 3092042235945236352: Silver DESI DR1 Multi-Epoch High-Amplitude RV Binary (Delta RV = 82.2 km/s) around a G8/K0 Dwarf"
batch_count: null
short_description: "Silver DESI DR1 multi-epoch RV binary (G=17.19, Delta RV=82.2 km/s at 80.4 sigma, S/N=51, 1418 ZTF epochs)"
subtitle: "DESI DR1 MWS (2 tiles) | G = 17.19 | Delta RV = 82.2 km/s (80.4 sigma) | 1,418 ZTF epochs | 8-band SED rejects MS twin"
claim: >-
  Identifies Gaia DR3 3092042235945236352 (DESI TARGETID 39627865355981714, 2MASS J08243115+0322279, AllWISE J082431.19+032227.6;
  RA = 126.129852 deg, Dec = 3.374349 deg; G = 17.190, d = 2080 pc) as a Silver
  dark-companion and compact-binary candidate around an isolated G8/K0 main-sequence dwarf
  (Teff = 5458 K, logg = 4.08, [Fe/H] = -0.56, RUWE = 1.139). Across 2 independent
  DESI DR1 tiles (all zwarn = 0, coadd_fiberstatus = 0, rvs_warn = 0, S/N_R = 30.9-51.4, vsini = 0.01 km/s, Redrock and
  RVSpecFit consistent within 1 km/s), the star exhibits a peak-to-peak radial-velocity swing of
  Delta RV = 82.20 km/s (80.4 sigma), implying a conservative semi-amplitude lower bound
  K1 >= 41.1 km/s. All 1,418 ZTF g/r/i photometric epochs show zero eclipses, and the 8-band Gaia + 2MASS + AllWISE
  SED matches a single main-sequence dwarf (R_fit / R_MS = 1.07) while strongly rejecting an equal-mass MS+MS twin
  (dchi2 = +1,726). Zero prior binary/compact-object claims in Skydex upstream/main, NASA ADS full-text, OpenAlex, SIMBAD, Gaia DR4 BH/NSS,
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
    - src: findings/assets/desi-dr1-gaia-3092042235945236352-dark-companion/desi_rv_ztf_sed_audit.webp
      label: "Four-panel verification for Gaia DR3 3092042235945236352: (A) DESI DR1 per-tile radial velocities showing Delta RV = 82.2 km/s (80.4 sigma); (B) 1,418 ZTF g/r/i photometric epochs with zero eclipses; (C) 8-band Gaia + 2MASS + AllWISE SED matching a single main-sequence star (R_fit/R_MS = 1.07) and rejecting an MS+MS twin (dchi2 = +1,726); (D) Legacy Survey DR10 optical cutout (0 neighbors within 5 arcsec)"
    - src: findings/assets/desi-dr1-gaia-3092042235945236352-dark-companion/cutout.webp
      label: "Legacy Survey DR10 (grz) optical cutout centered on Gaia DR3 3092042235945236352 (G = 17.19), confirming a clean isolated point source with 0 Gaia DR3 neighbors within 5 arcsec (RUWE = 1.139, ipd_frac_multi_peak = 0)"
coords:
  ra_deg: 126.129852
  dec_deg: 3.374349
  epoch_mjd: null
identifiers:
  - Gaia DR3 3092042235945236352
  - DESI 39627865355981714
  - 2MASS J08243115+0322279
  - AllWISE J082431.19+032227.6
summary_rows:
  - label: DESI DR1 multi-epoch RV
    value: "Delta RV = 82.2 km/s"
    dim: "80.4 sigma across 2 independent tiles (zwarn=0, S/N_R=30.9-51.4, vsini=0.01 km/s)"
  - label: host star
    value: "Teff = 5458 K, [Fe/H] = -0.56"
    dim: "G = 17.19, d = 2080 pc (plx S/N = 5.1), logg = 4.08, RUWE = 1.139"
  - label: ZTF g/r/i photometry
    value: "1,418 epochs (0 eclipses)"
    dim: "ZTF r std = 0.0472 mag (N = 956); ZTF i std = 0.0347 mag (N = 74)"
  - label: 8-band optical-to-MIR SED
    value: "R_fit / R_MS = 1.07"
    dim: "Gaia BP/G/RP + 2MASS J/H/Ks + AllWISE W1/W2 single-star SED; MS+MS twin rejected at dchi2 = +1,726"
  - label: anti-duplicate (2026-12-20)
    value: "0 hits (Skydex, ADS, OpenAlex)"
    dim: "Also 0 binary/compact hits in SIMBAD, Gaia DR4 BH/NSS, LAMOST, APOGEE, SDSS, GALEX, eROSITA, ROSAT"
viewer_data:
  export_pill: "Gaia DR3 3092042235945236352: DESI DR1 Per-Tile Radial Velocities (Delta RV = 82.2 km/s)"
  plot:
    mode: scatter
    title: "Gaia DR3 3092042235945236352: DESI DR1 Multi-Epoch RV (km/s vs MJD)"
    x_label: "MJD"
    y_label: "Radial Velocity (km/s)"
    x_min: 59504
    x_max: 59627
    y_min: -48
    y_max: 103
    legend_pos: top-left
    series:
      - label: "DESI DR1 per-tile RV (Tiles 7107, 22938)"
        color: "#38bdf8"
        style: line
        points:
          - [59524.4550, 68.68]
          - [59607.2296, -13.57]
---

## Discovery Summary

During an exhaustive audit of the pure multi-epoch **DESI DR1 Milky Way Survey (MWS) iron v1.0** channel (6,372,607 spectra scanned across all 18 NERSC `rvpix-*.fits` files; 93,183 unique clean main-sequence stars with >= 2 DESI coadd epochs; 34 remaining clean high-amplitude candidates audited individually at the tile level), **Gaia DR3 3092042235945236352** passed every spectroscopic, photometric, 8-band SED, astrometric, optical-cutout, and anti-duplicate check.

This radial-velocity detection is **100% self-contained within DESI DR1**, relying on independent tile observations with zero pipeline warnings (`zwarn = 0`, `coadd_fiberstatus = 0`, `rvs_warn = 0`), narrow absorption lines (`vsini = 0.01 km/s`), and agreement within `< 1.0 km/s` between DESI Redrock and RVSpecFit on every epoch.

## DESI DR1 Multi-Epoch Spectroscopy

### Per-Tile Redrock Measurements (`desi_dr1.ztile`)

| DESI Tile | Survey / Program | N_exp | t_exp (s) | Mean MJD | Redrock z*c (km/s) | dChi2 | Flags |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 7107 | main/dark | 1 | 1200 | 59524.4550 | +68.68 +/- 0.45 | 42,598 | zwarn=0, fs=0 |
| 22938 | main/bright | 2 | 2318 | 59607.2296 | -13.57 +/- 0.92 | 8,628 | zwarn=0, fs=0 |

### MWS RVSpecFit Atmospheric Parameters (`desi_dr1.mws`)

| Survey / Program | RVSpecFit VRAD (km/s) | Teff (K) | log g | [Fe/H] | vsini (km/s) | S/N_R |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| main/dark | +68.12 +/- 0.44 | 5507 | 4.23 | -0.56 | 0.01 | 51.4 |
| main/bright | -14.07 +/- 0.90 | 5408 | 3.92 | -0.57 | 0.01 | 30.9 |

- **Peak-to-peak amplitude**: Delta RV = `82.20 km/s` (**80.4 sigma**) over `Delta t = 82.80 days`, giving a conservative semi-amplitude lower bound `K1 >= 41.1 km/s`.

## Illustrative Companion Mass Bounds (Assuming M1 = 0.80 Msun, K1 = 41.1 km/s, e = 0)

| Illustrative P_orb | Mass Function f(M) | Minimum Companion Mass M2_min (i = 90 deg) |
| --- | ---: | ---: |
| 0.5 d | 0.0036 Msun | 0.148 Msun |
| 1.0 d | 0.0072 Msun | 0.192 Msun |
| 2.0 d | 0.0144 Msun | 0.251 Msun |
| 5.0 d | 0.0360 Msun | 0.366 Msun |

## Photometry, 8-Band SED, and Optical Imaging

- **ZTF DR22 multi-band photometry (1,418 epochs)**: zg (N = 388, med = 17.656, std = 0.0611 mag, max dip = 0.165 mag), zr (N = 956, med = 17.089, std = 0.0472 mag, max dip = 0.155 mag), zi (N = 74, med = 16.955, std = 0.0347 mag, max dip = 0.101 mag). Zero eclipses detected.
- **8-band optical-to-MIR SED**: Gaia DR3 (`BP, G, RP`) + 2MASS (`J, H, Ks`) + AllWISE (`W1, W2`) tightly fit a single main-sequence star (`R_fit / R_MS = 1.07`) and strongly exclude an equal-mass MS+MS twin (`dchi2 = +1,726`).
- **Astrometry and cutout**: `RUWE = 1.139`, `astrometric_excess_noise_sig = 2.90`, `ipd_frac_multi_peak = 0`, `non_single_star = 0`, and `0` Gaia DR3 neighbors within 5 arcsec. Visual inspection of the Legacy Survey DR10 (`grz`) cutout confirms an isolated point source.

## Anti-Duplicate and Multi-Wavelength Verification (2026-12-20)

- **Skydex `upstream/main`**: 0 hits across all findings and catalogs.
- **NASA ADS full-text & OpenAlex** (Gaia DR3, 2MASS, AllWISE IDs): 0 hits.
- **SIMBAD & Gaia DR4 BH/NSS**: 0 hits (AAVSO VSX: 0 hits for 3656703888452755328 and 3092042235945236352; lists 1549947731693985152 only as a rotational variable ROT, not an EB/SB).
- **External RV, UV, and X-ray catalogs** (LAMOST DR7/DR9, APOGEE DR17, SDSS DR16, GALEX, eROSITA eRASS1, ROSAT 2RXS): 0 hits.

## Caveats and Required Follow-Up (Why Silver)

1. **Two DESI epochs do not uniquely lock P_orb or f(M)**: While the radial-velocity variation is highly significant (`80.4 sigma`) and verified across both Redrock and RVSpecFit, two epochs cannot uniquely determine `P_orb`, `e`, or `f(M)`. Obtaining 3-5 additional RV epochs over 1-4 weeks will lock the orbital solution and minimum companion mass `M2_min`.
2. **Unequal-mass faint companion or triple**: Although an equal-mass MS+MS twin is ruled out by the 8-band SED, a single faint low-mass M dwarf or an inner pair of faint M dwarfs cannot be ruled out without `f(M)` and a high-resolution optical/NIR spectrum.
3. **Photometric note**: ZTF g, r, and i light curves (1,418 epochs) show zero eclipses (0 dips > 0.20 mag) but exhibit a slow, coherent ~0.15 mag multi-year secular modulation across 2018-2025 (with RUWE = 1.139 and astrometric_excess_noise_sig = 2.90), which could reflect a long-term stellar magnetic activity cycle or subtle photometric variability; high-resolution spectroscopy is needed to test whether any faint chromospheric emission or secondary component is present.

## Reproducibility

Structured audit metrics (DESI tiles, MWS atmospheric parameters, 8-band SED photometry, ZTF statistics, orbital bounds, and anti-duplicate log) are stored in `findings/code/desi-dr1-gaia-3092042235945236352-dark-companion/summary.json`.
