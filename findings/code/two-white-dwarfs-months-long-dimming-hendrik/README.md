# two-white-dwarfs-months-long-dimming-hendrik

- `photometry.csv`: all light-curve points used (Gaia G, ZTF g/r), relative flux.
- `catalog.csv`: the two stars with Gaia DR4 ids and catalog parameters.
- `analyze.py`: prints depth, lowest point, comparison stars and the ZTF check (standard library only).
- `pipeline/gaia_g.csv`: Gaia DR4 G transits. `comparison_median` is the median of stars of similar brightness in the same source file within 15 days.
- `pipeline/ztf_check.py` rebuilds `ztf.csv` from the public IRSA service.
