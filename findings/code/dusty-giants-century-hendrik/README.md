# dusty-giants-century-hendrik

- `plates.csv`: DASCH DR7 photometry (B-like, APASS calibration). `seen` is a measured magnitude, `limit` is the plate limit where the star was not detected. Only plates deep enough to matter are kept as limits.
- `gaia.csv`: Gaia DR4 epoch photometry, G band.
- `ztf_g.csv`: ZTF g, nightly medians (Gaia19fru is too far south).
- `analyze.py`: counts faint plates inside and outside the episodes (standard library only).
