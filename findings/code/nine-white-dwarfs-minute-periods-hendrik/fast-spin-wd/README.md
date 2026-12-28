# five-white-dwarfs-minute-periods-hendrik

- `catalog.csv`: positions, Gaia DR4 source ids, periods and photometric parameters of the five stars.
- `gaia/gaia_J*.csv`: Gaia DR4 epoch photometry in G for four stars, in percent around the median (transit times as published, 0.3 % added to the errors in quadrature). Source: public EpochPhotometry tables of Gaia DR4, selected by source id.
- `ztf_J1701.csv`: ZTF g and r points of WD J1701+3308, rebuilt by `pipeline/ztf_fetch.py`.
- `analyze.py`: period search and folded curves (needs numpy, about one minute), writes `folded.csv`.
