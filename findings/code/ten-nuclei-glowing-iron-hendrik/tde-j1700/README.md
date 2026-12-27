# j170056-coronal-line-tde-candidate-hendrik

- `photometry.csv`: infrared (NEOWISE, per half-yearly visit) and optical g (ZTF, bins of 1/8 year) fluxes relative to the quiet level.
- `catalog.csv`: position, redshift and DESI target id.
- `analyze.py`: range per band, line fluxes and the [Fe X]/[O III] ratio (standard library only).
- `pipeline/fetch_neowise.py` with `targets.csv`: rebuilds `neowise_visits.csv` from the public single-exposure files.
- `pipeline/ztf_bins.py`: rebuilds `ztf_bins.csv` from the public ZTF light-curve service.
- `pipeline/desi_lines.py`: reads the DESI DR1 spectrum and rebuilds `desi_lines.csv`.
