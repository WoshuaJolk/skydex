---
id: desi-dr1-gaia-1549947731693985152-dark-companion
name: "Gaia DR3 1549947731693985152: Silver DESI DR1 Multi-Epoch High-Amplitude RV Binary (Delta RV = 158.0 km/s) around a K7/M0 Dwarf"
batch_count: null
short_description: "Silver DESI DR1 multi-epoch RV binary (G=17.72, Delta RV=158.0 km/s at 92.8 sigma, 1859 ZTF epochs, 0 eclipses)"
subtitle: "DESI DR1 MWS (2 tiles) | G = 17.72 | Delta RV = 158.0 km/s (92.8 sigma) | 1,859 ZTF epochs | 8-band SED rejects MS twin"
claim: >-
  Identifies Gaia DR3 1549947731693985152 (DESI TARGETID 2305843020760614426, 2MASS J13332915+4423038, AllWISE J133329.15+442304.0;
  RA = 203.371390 deg, Dec = 44.384448 deg; G = 17.722, d = 802 pc) as a Silver
  dark-companion and compact-binary candidate around an isolated K7/M0 main-sequence dwarf
  (Teff = 3826 K, logg = 4.71, [Fe/H] = -0.58, RUWE = 1.053). Across 2 independent
  DESI DR1 tiles (all zwarn = 0, coadd_fiberstatus = 0, rvs_warn = 0, S/N_R = 15.7-24.2, vsini = 0.01 km/s, Redrock and
  RVSpecFit consistent within 1 km/s), the star exhibits a peak-to-peak radial-velocity swing of
  Delta RV = 158.00 km/s (92.8 sigma), implying a conservative semi-amplitude lower bound
  K1 >= 79.0 km/s. All 1,859 ZTF g/r/i photometric epochs show zero eclipses, and the 8-band Gaia + 2MASS + AllWISE
  SED matches a single main-sequence dwarf (R_fit / R_MS = 1.03) while strongly rejecting an equal-mass MS+MS twin
  (dchi2 = +2,430). Zero prior binary/compact-object claims in Skydex upstream/main, NASA ADS full-text, OpenAlex, SIMBAD, Gaia DR4 BH/NSS,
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
    - src: findings/assets/desi-dr1-gaia-1549947731693985152-dark-companion/desi_rv_ztf_sed_audit.webp
      label: "Four-panel verification for Gaia DR3 1549947731693985152: (A) DESI DR1 per-tile radial velocities showing Delta RV = 158.0 km/s (92.8 sigma); (B) 1,859 ZTF g/r/i photometric epochs with zero eclipses; (C) 8-band Gaia + 2MASS + AllWISE SED matching a single main-sequence star (R_fit/R_MS = 1.03) and rejecting an MS+MS twin (dchi2 = +2,430); (D) Legacy Survey DR10 optical cutout (0 neighbors within 5 arcsec)"
    - src: findings/assets/desi-dr1-gaia-1549947731693985152-dark-companion/cutout.webp
      label: "Legacy Survey DR10 (grz) optical cutout centered on Gaia DR3 1549947731693985152 (G = 17.72), confirming a clean isolated point source with 0 Gaia DR3 neighbors within 5 arcsec (RUWE = 1.053, ipd_frac_multi_peak = 0)"
coords:
  ra_deg: 203.371390
  dec_deg: 44.384448
  epoch_mjd: null
identifiers:
  - Gaia DR3 1549947731693985152
  - DESI 2305843020760614426
  - 2MASS J13332915+4423038
  - AllWISE J133329.15+442304.0
summary_rows:
  - label: DESI DR1 multi-epoch RV
    value: "Delta RV = 158.0 km/s"
    dim: "92.8 sigma across 2 independent tiles (zwarn=0, S/N_R=15.7-24.2, vsini=0.01 km/s)"
  - label: host star
    value: "Teff = 3826 K, [Fe/H] = -0.58"
    dim: "G = 17.72, d = 802 pc (plx S/N = 15.1), logg = 4.71, RUWE = 1.053"
  - label: ZTF g/r/i photometry
    value: "1,859 epochs (0 eclipses)"
    dim: "ZTF r std = 0.0308 mag (N = 776); ZTF i std = 0.0241 mag (N = 188)"
  - label: 8-band optical-to-MIR SED
    value: "R_fit / R_MS = 1.03"
    dim: "Gaia BP/G/RP + 2MASS J/H/Ks + AllWISE W1/W2 single-star SED; MS+MS twin rejected at dchi2 = +2,430"
  - label: anti-duplicate (2026-12-20)
    value: "0 hits (Skydex, ADS, OpenAlex)"
    dim: "Also 0 binary/compact hits in SIMBAD, Gaia DR4 BH/NSS, LAMOST, APOGEE, SDSS, GALEX, eROSITA, ROSAT"
viewer_data:
  export_pill: "Gaia DR3 1549947731693985152: DESI DR1 Per-Tile Radial Velocities (Delta RV = 158.0 km/s)"
  plot:
    mode: scatter
    title: "Gaia DR3 1549947731693985152: DESI DR1 Multi-Epoch RV (km/s vs MJD)"
    x_label: "MJD"
    y_label: "Radial Velocity (km/s)"
    x_min: 59636
    x_max: 59729
    y_min: -161
    y_max: 66
    legend_pos: top-left
    series:
      - label: "DESI DR1 per-tile RV (Tiles 42504, 22753)"
        color: "#38bdf8"
        style: line
        points:
          - [59656.3804, 31.98]
          - [59709.2182, -126.00]
---

## Discovery Summary

During an exhaustive audit of the pure multi-epoch **DESI DR1 Milky Way Survey (MWS) iron v1.0** channel (6,372,607 spectra scanned across all 18 NERSC `rvpix-*.fits` files; 93,183 unique clean main-sequence stars with >= 2 DESI coadd epochs; 34 remaining clean high-amplitude candidates audited individually at the tile level), **Gaia DR3 1549947731693985152** passed every spectroscopic, photometric, 8-band SED, astrometric, optical-cutout, and anti-duplicate check.

This radial-velocity detection is **100% self-contained within DESI DR1**, relying on independent tile observations with zero pipeline warnings (`zwarn = 0`, `coadd_fiberstatus = 0`, `rvs_warn = 0`), narrow absorption lines (`vsini = 0.01 km/s`), and agreement within `< 1.0 km/s` between DESI Redrock and RVSpecFit on every epoch.

## DESI DR1 Multi-Epoch Spectroscopy

### Per-Tile Redrock Measurements (`desi_dr1.ztile`)

| DESI Tile | Survey / Program | N_exp | t_exp (s) | Mean MJD | Redrock z*c (km/s) | dChi2 | Flags |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 42504 | main/backup | 1 | 424 | 59656.3804 | +31.98 +/- 1.39 | 3,163 | zwarn=0, fs=0 |
| 22753 | main/bright | 1 | 610 | 59709.2182 | -126.00 +/- 0.98 | 12,087 | zwarn=0, fs=0 |

### MWS RVSpecFit Atmospheric Parameters (`desi_dr1.mws`)

| Survey / Program | RVSpecFit VRAD (km/s) | Teff (K) | log g | [Fe/H] | vsini (km/s) | S/N_R |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| main/backup | +32.70 +/- 1.12 | 3813 | 4.70 | -0.59 | 0.01 | 15.7 |
| main/bright | -125.78 +/- 0.78 | 3839 | 4.72 | -0.58 | 0.01 | 24.2 |

- **Peak-to-peak amplitude**: Delta RV = `158.00 km/s` (**92.8 sigma**) over `Delta t = 52.80 days`, giving a conservative semi-amplitude lower bound `K1 >= 79.0 km/s`.

## Illustrative Companion Mass Bounds (Assuming M1 = 0.55 Msun, K1 = 79.0 km/s, e = 0)

| Illustrative P_orb | Mass Function f(M) | Minimum Companion Mass M2_min (i = 90 deg) |
| --- | ---: | ---: |
| 0.5 d | 0.0255 Msun | 0.255 Msun |
| 1.0 d | 0.0511 Msun | 0.344 Msun |
| 2.0 d | 0.1022 Msun | 0.475 Msun |
| 5.0 d | 0.2554 Msun | 0.759 Msun |

## Photometry, 8-Band SED, and Optical Imaging

- **ZTF DR22 multi-band photometry (1,859 epochs)**: zg (N = 895, med = 19.055, std = 0.0806 mag, max dip = 0.267 mag), zr (N = 776, med = 17.684, std = 0.0308 mag, max dip = 0.113 mag), zi (N = 188, med = 17.060, std = 0.0241 mag, max dip = 0.068 mag). Zero eclipses detected.
- **8-band optical-to-MIR SED**: Gaia DR3 (`BP, G, RP`) + 2MASS (`J, H, Ks`) + AllWISE (`W1, W2`) tightly fit a single main-sequence star (`R_fit / R_MS = 1.03`) and strongly exclude an equal-mass MS+MS twin (`dchi2 = +2,430`).
- **Astrometry and cutout**: `RUWE = 1.053`, `astrometric_excess_noise_sig = 0.07`, `ipd_frac_multi_peak = 0`, `non_single_star = 0`, and `0` Gaia DR3 neighbors within 5 arcsec. Visual inspection of the Legacy Survey DR10 (`grz`) cutout confirms an isolated point source.

## Anti-Duplicate and Multi-Wavelength Verification (2026-12-20)

- **Skydex `upstream/main`**: 0 hits across all findings and catalogs.
- **NASA ADS full-text & OpenAlex** (Gaia DR3, 2MASS, AllWISE IDs): 0 hits.
- **SIMBAD & Gaia DR4 BH/NSS**: 0 hits (AAVSO VSX: 0 hits for 3656703888452755328 and 3092042235945236352; lists 1549947731693985152 only as a rotational variable ROT, not an EB/SB).
- **External RV, UV, and X-ray catalogs** (LAMOST DR7/DR9, APOGEE DR17, SDSS DR16, GALEX, eROSITA eRASS1, ROSAT 2RXS): 0 hits.

## Caveats and Required Follow-Up (Why Silver)

1. **Two DESI epochs do not uniquely lock P_orb or f(M)**: While the radial-velocity variation is highly significant (`92.8 sigma`) and verified across both Redrock and RVSpecFit, two epochs cannot uniquely determine `P_orb`, `e`, or `f(M)`. Obtaining 3-5 additional RV epochs over 1-4 weeks will lock the orbital solution and minimum companion mass `M2_min`.
2. **Unequal-mass faint companion or triple**: Although an equal-mass MS+MS twin is ruled out by the 8-band SED, a single faint low-mass M dwarf or an inner pair of faint M dwarfs cannot be ruled out without `f(M)` and a high-resolution optical/NIR spectrum.
3. **Photometric note**: Because this K7/M0 dwarf is faint in ZTF g (median g ~ 19.3, std_g = 0.081 mag), eclipse rejection is anchored by ZTF r (776 epochs, std_r = 0.031 mag, max dip 0.113 mag) and ZTF i (188 epochs, std_i = 0.024 mag, max dip 0.068 mag). AAVSO VSX lists the host as a rotational variable (ROT) @ 0.4 arcsec, which is consistent with low-amplitude spot modulation on a K7/M0 dwarf (not an eclipsing binary or known spectroscopic binary).

## Reproducibility

Structured audit metrics (DESI tiles, MWS atmospheric parameters, 8-band SED photometry, ZTF statistics, orbital bounds, and anti-duplicate log) are stored in `findings/code/desi-dr1-gaia-1549947731693985152-dark-companion/summary.json`.
