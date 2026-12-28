# j065257-repeating-tidal-disruption-candidate-hendrik

- `photometry.csv`: NEOWISE fluxes per visit (relative) and ZTF g/r fluxes above the quiet level (30-day bins).
- `catalog.csv`: position, redshift, flares, ZTF alert name.
- `analyze.py`: flare strengths and the rough time of a next flare (standard library only).
- `pipeline/fetch_neowise.py` with `targets.csv`: rebuilds `neowise_visits.csv` from the public single-exposure files.
- `pipeline/ztf_bins.py`: rebuilds `ztf_bins.csv` from the public ZTF light-curve service.
