---
id: desi-dr1-gaia-3244963210786057984-dark-companion
name: "Gaia DR3 3244963210786057984: DESI DR1 Multi-Epoch High-Amplitude RV Binary Candidate (Delta RV = 121.5 km/s)"
batch_count: null
short_description: "DESI DR1 multi-epoch RV binary candidate (G=16.73, Delta RV=121.5 km/s at 62.5 sigma, 1932 flat ZTF epochs)"
subtitle: "DESI DR1 MWS (3 tiles, 5 exp) | G = 16.73 | Delta RV = 121.5 +/- 1.9 km/s (62.5 sigma) | 1,932 flat ZTF epochs | 8-band SED disfavors MS twin"
claim: >-
  Identifies Gaia DR3 3244963210786057984 (DESI TARGETID 39627634937694383, 2MASS J03564106-0616204,
  AllWISE J035641.06-061620.4; RA = 59.171078 deg, Dec = -6.272364 deg; G = 16.727, d = 2.04 kpc) as a
  dark-companion and compact-binary candidate around an isolated, metal-poor halo F/G main-sequence star
  (Teff = 6200 K, logg = 4.6, [Fe/H] = -1.9, v_tan = 110.3 km/s, RUWE = 1.072). Across three independent DESI DR1
  tiles (5 exposures, all zwarn = 0, coadd_fiberstatus = 0, S/N = 29-104, vsini = 0.0 km/s), the star exhibits a
  peak-to-peak radial-velocity swing of Delta RV = 121.5 +/- 1.9 km/s (62.5 sigma): -100.85 +/- 0.71 km/s on
  MJD 59531.34 (Tile 2477), +20.69 +/- 1.81 km/s on MJD 59605.15 (Tile 26134), and -34.88 +/- 1.14 km/s just
  4.30 days later on MJD 59609.44 (Tile 11828; a -55.6 km/s drop in 4.30 d, implying K1 >= 60.8 km/s and a
  short-to-intermediate orbital period). All 1,932 ZTF photometric epochs (912 g, 933 r, 87 i) are completely flat
  (std_r = 0.0171 mag, std_g = 0.0235 mag, zero eclipses, Lomb-Scargle power < 0.03), and the 8-band Gaia + 2MASS +
  AllWISE SED fits a single metal-poor dwarf (R_fit/R_MS = 0.82) while ruling out an equal-mass MS+MS twin
  (dchi2 = +11,569). Zero hits in Skydex upstream/main, NASA ADS full-text, SIMBAD, VSX, LAMOST, APOGEE, GALAH,
  SDSS, or X-ray catalogs as of 2026-12-20. Because three DESI epochs do not yet uniquely determine the
  orbital period P_orb, eccentricity e, or minimum companion mass M2_min; 3-5 follow-up RV epochs and a
  high-resolution spectrum are required to constrain f(M) and rule out an unequal-mass low-mass K/M dwarf companion
  or hierarchical triple.
claim_type: new discovery
status: candidate
kind: compact-object
uat:
  - Spectroscopic binary stars
  - Compact objects
  - White dwarf stars
  - Binary stars
  - Metal-poor stars
author: "@seryn33"
date: "2026-12-20"
known_host: false
moving: false
discoverer: "Samuel De Queiroz (@seryn33)"
discovered_date: "2026-12-20"
viewer: data-plot
images:
  crosshair: false
  scale_label: "Legacy Survey DR10 optical cutout (grz, 10 arcsec bar) and DESI DR1 RV + ZTF + 8-band SED audit"
  cutout_label: "Isolated LS-DR10 point source and 3-panel DESI DR1 multi-epoch RV / flat ZTF / 8-band SED verification"
  cutouts:
    - src: findings/assets/desi-dr1-gaia-3244963210786057984-dark-companion/desi_rv_ztf_sed_audit.webp
      label: "Left: Three independent DESI DR1 tile radial velocities showing a 121.5 +/- 1.9 km/s (62.5 sigma) peak-to-peak swing including a -55.6 km/s drop over 4.30 days. Center: 1,932 ZTF g/r/i epochs showing flat photometry (std_r = 0.0171 mag, 0 eclipses). Right: 8-band Gaia + 2MASS + AllWISE SED matching a single metal-poor halo dwarf and disfavoring an equal-mass MS+MS twin (dchi2 = +11,569)"
    - src: findings/assets/desi-dr1-gaia-3244963210786057984-dark-companion/cutout.webp
      label: "Legacy Survey DR10 (grz) optical cutout centered on Gaia DR3 3244963210786057984 (G = 16.73), confirming a clean, isolated point source with zero neighbors within 5 arcsec (RUWE = 1.072, ipd_frac_multi_peak = 0)"
coords:
  ra_deg: 59.171078
  dec_deg: -6.272364
  epoch_mjd: null
identifiers:
  - Gaia DR3 3244963210786057984
  - DESI 39627634937694383
  - 2MASS J03564106-0616204
  - AllWISE J035641.06-061620.4
summary_rows:
  - label: DESI DR1 multi-epoch RV
    value: "Delta RV = 121.5 +/- 1.9 km/s"
    dim: "62.5 sigma across 3 independent tiles (5 exp, zwarn=0, S/N=29-104); -55.6 km/s swing in 4.30 d"
  - label: host star (metal-poor halo)
    value: "Teff = 6200 K, [Fe/H] = -1.9"
    dim: "G = 16.73, d = 2.04 kpc, v_tan = 110.3 km/s, logg = 4.6, RUWE = 1.072, isolated LS-DR10 PSF"
  - label: ZTF g/r/i photometry
    value: "1,932 epochs flat (0 eclipses)"
    dim: "912 g (std=0.0235) + 933 r (std=0.0171) + 87 i (std=0.0262); max LS power < 0.03"
  - label: 8-band optical-to-MIR SED
    value: "R_fit / R_MS = 0.82"
    dim: "Gaia + 2MASS + AllWISE single-star SED; equal-mass MS+MS twin disfavored at dchi2 = +11,569"
  - label: anti-duplicate (2026-12-20)
    value: "0 hits (Skydex, ADS, VSX, SIMBAD)"
    dim: "Also 0 hits in LAMOST, APOGEE, GALAH, SDSS, eROSITA, ROSAT, XMM, Swift, Chandra"
viewer_data:
  export_pill: "Gaia DR3 3244963210786057984: DESI DR1 Per-Tile Radial Velocities (Delta RV = 121.5 km/s)"
  plot:
    mode: scatter
    title: "Gaia DR3 3244963210786057984: DESI DR1 Multi-Epoch RV (km/s vs MJD)"
    x_label: "MJD"
    y_label: "Radial Velocity (km/s)"
    x_min: 59520
    x_max: 59620
    y_min: -120
    y_max: 40
    legend_pos: top-left
    series:
      - label: "DESI DR1 per-tile RV (Tiles 2477, 26134, 11828)"
        color: "#38bdf8"
        style: line
        points:
          - [59531.3389, -100.85]
          - [59605.1470, 20.69]
          - [59609.4416, -34.88]
---

## Discovery Summary

During a systematic scan of all **6,372,607 spectra** in the NERSC **DESI DR1 Milky Way Survey (MWS) iron v1.0** release (18 `rvpix-*.fits` catalogs; 1,432,460 unique clean main-sequence stars, 93,183 with at least two DESI coadd epochs), **Gaia DR3 3244963210786057984** is selected as a multi-epoch high-amplitude radial-velocity binary candidate passing our spectroscopic, photometric, astrometric, and literature cross-checks.

Unlike single-epoch DESI-vs-Gaia RVS discrepancies (which can suffer from Gaia DR3 `rv_method_used = 2` cross-correlation outliers), this detection is **100% self-contained within DESI DR1**, backed by **three independent tiles (5 exposures total)** with zero pipeline warnings (`rvs_warn = 0`, `zwarn = 0`, `coadd_fiberstatus = 0`), high signal-to-noise (`S/N = 29-104` across B, R, and Z arms), and agreement within `1.3-2.8 km/s` between RVSpecFit and Redrock.

## DESI DR1 Multi-Epoch Spectroscopy

| DESI Tile | Survey / Program | N_exp | t_exp (s) | Mean MJD | Redrock z*c (km/s) | dChi2 | Flags |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 2477 | main/dark | 1 | 1544 | 59531.3389 | -100.85 +/- 0.71 | 53,775 | zwarn=0, fs=0 |
| 26134 | main/bright | 1 | 1212 | 59605.1470 | +20.69 +/- 1.81 | 9,954 | zwarn=0, fs=0 |
| 11828 | main/dark | 3 | 3490 | 59609.4416 | -34.88 +/- 1.14 | 45,357 | zwarn=0, fs=0 |

- **Peak-to-peak amplitude**: Delta RV = `121.54 +/- 1.94 km/s` (**62.5 sigma**), giving a conservative semi-amplitude lower bound `K1 >= 60.8 km/s`.
- **Rapid orbital motion**: Between Tile 26134 (`MJD 59605.1470`) and Tile 11828 (`MJD 59609.4416`), the radial velocity drops by **`-55.57 km/s` in 4.30 days** (`|dRV/dt| >= 12.9 km/s/d`), pointing to a short-to-intermediate orbital period (`P_orb <= 30 d` for a circular orbit).
- **Atmospheric parameters and line width**: In the two DESI MWS coadds (`main/bright` at `S/N_R = 36.8` and `main/dark` at `S/N_R = 100.1`), RVSpecFit recovers a metal-poor halo F/G dwarf with `Teff = 6151-6239 K`, `logg = 4.44-4.76`, `[Fe/H] = -1.79 to -2.05`, `vrad_skew = -0.026 / +0.019`, `vrad_kurt = 3.00`, and **`vsini = 0.0 km/s`** (ruling out double-lined broadening or rapid contact-binary rotation).

## Photometry, 8-Band SED, and Imaging

- **ZTF light curve (1,932 epochs, 2018-2024)**: `zg` (N = 912, med = 17.081, std = 0.0235 mag), `zr` (N = 933, med = 16.686, std = 0.0171 mag), `zi` (N = 87, med = 16.558, std = 0.0262 mag). Zero eclipses, zero ellipsoidal/spot periodicity (max non-alias Lomb-Scargle power < 0.03), and zero outbursts.
- **8-band optical-to-MIR SED (Gaia DR3 BP/G/RP + 2MASS J/H/K + AllWISE W1/W2)**: Matches a single metal-poor halo dwarf (`T_fit = 5795 K`, `R_fit = 0.795 Rsun` at `d = 2042.9 pc`, `R_fit / R_MS = 0.82`) and strongly rejects an equal-mass MS+MS twin (`dchi2 = +11,569`).
- **Optical imaging and astrometry**: Legacy Survey DR10 (`grz`) confirms a clean, isolated point source with 0 Gaia DR3 neighbors within 5 arcsec, `RUWE = 1.072`, `ipd_frac_multi_peak = 0`, `astrometric_excess_noise_sig = 0.8`, and `v_tan = 110.3 km/s`.

## Anti-Duplicate and Multi-Wavelength Verification (2026-12-20)

- **Skydex `upstream/main`**: 0 hits across all findings and catalogs.
- **NASA ADS full-text** (`Gaia DR3 3244963210786057984`, `2MASS J03564106-0616204`, `AllWISE J035641.06-061620.4`): 0 hits.
- **SIMBAD, AAVSO VSX, Gaia DR3 `vari_eclipsing_binary`**: 0 hits.
- **External RV and X-ray catalogs** (LAMOST DR7/DR9, APOGEE DR17, GALAH DR3, SDSS DR16, eROSITA eRASS1, ROSAT 2RXS, 4XMM-DR13, 2SXPS, Chandra CSC2): 0 hits.

## Limitations and Recommended Follow-Up

1. **Unconstrained orbital period and mass function**: Three DESI epochs firmly establish a real `121.5 km/s` RV binary with rapid (`4.30 d`) motion, but cannot uniquely determine `P_orb`, `e`, or `f(M) = P_orb K1^3 (1-e^2)^(3/2) / (2 pi G)`. For example, `P_orb ~ 10 d` with `K1 ~ 65 km/s` gives `f(M) ~ 0.28 Msun` (`M2_min ~ 1.0 Msun`, massive WD / NS regime), whereas `P_orb ~ 2 d` gives `f(M) ~ 0.057 Msun` (`M2_min ~ 0.45 Msun`).
2. **Faint unevolved companion or hierarchical triple**: While an equal-mass MS+MS twin is ruled out by the 8-band SED, a single faint K/M dwarf (`M2 <= 0.6 Msun`) or an inner pair of faint K/M dwarfs cannot be excluded until `f(M)` is measured and a high-resolution optical/NIR spectrum rules out secondary lines.
3. **Recommended follow-up**: 3-5 medium/high-resolution spectroscopic epochs over 1-3 weeks (accessible to 4m-class spectrographs at `G = 16.73`) to solve the Keplerian orbit and determine `M2_min` directly.

*Catalog-check note:* Absence from automated full-text and catalog queries does not exclude appearance under an unlisted cross-identifier or in unpublished follow-up lists.
