# Roman P1400 F213 Compact Obscured AGN and Intermediate-z Little Red Dots in XMM-LSS

This directory contains the frozen measurement tables, individual L2 dither verification log,
empirical star calibration and shifted-sky null calibration summaries, prior-art search log,
and pure-standard-library verification script (`reproduce.py`) for six compact Roman WFI
`F213 (2.13 um)` obscured AGN and Little Red Dot (LRD) candidates in NASA Roman Program 1400
(`XMM-LSS`): one genuinely uncataloged V-shaped LRD (`Roman J022504.59-050352.1`) and the first
`0.11 arcsec` Roman `F213` nuclear decompositions of five archival Spitzer/WISE/radio/X-ray AGN.

## Reproduction

Run with an isolated Python 3 interpreter (standard library only, `< 1 s`):

```bash
python3 -I reproduce.py
```

## Files

- `targets.csv`: Calibrated 5-band Roman (`F087`, `F106`, `F129`, `F146`, `F213`) photometry,
  forced pixel SNR, multi-start raw and variance-calibrated (`rchi2 -> 1`) 2D PSF/Sersic Delta-BIC
  fits, NED identifiers, UV/NIR spectral slopes, WISE mid-IR colors, XMM-SERVS X-ray properties,
  and MeerKAT MIGHTEE 1.28 GHz fluxes.
- `l2_dithers.csv`: 18 individual calibrated L2 `F213` dither exposures (3 per target across
  multiple WFI SCAs) with `3x3` DQ bad-pixel counts, empirical aperture SNR, and astrometric offsets.
- `calibration_and_null.json`: Five-band empirical star encircled-energy ratios (905-1,097 stars/band)
  and `N = 100` shifted-sky chance-coincidence null calibration with Clopper-Pearson 95% bounds.
- `searches.json`: Full archival and literature search log (NED, VizieR, Zhang+ 2025, XMM-SERVS, MIGHTEE).
- `results.json`: Quoted headline metrics and SHA-256 checksums for all frozen tables and figure.

## Acknowledgements

This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope
(Program 1400, HLWAS), obtained from MAST at STScI under NASA contract NAS5-26555. Additional
archival data come from XMM-SERVS (Chen et al. 2018), MeerKAT MIGHTEE (Heywood et al. 2022),
Zhang et al. (2025, ApJ 978, 9), Subaru HSC-SSP DR2/DR3, DES DR2, Spitzer SERVS/SWIRE,
AllWISE/CatWISE2020, and Herschel-VVDS.
