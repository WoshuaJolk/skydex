# Files

- `check.py`: run it in this folder (`uv run --with numpy,scipy,pandas python check.py`, about two minutes). It prints every measured number and writes `numbers.json`, `shift_by_brightness.csv`, `two_source_fits.csv` and `rhythm.csv`.
- `make_figure.py`: draws the figure from these tables (needs `matplotlib` and `pillow`).
- `gaia_visits.csv`: one row a visit, Gaia DR4 epoch astrometry (mean of the CCDs that Gaia used itself, position along the scan in mas, angle of the scan, parallax factor) joined with the epoch photometry. `star` is Gaia DR4 1829717645071301120; `n36` is 1829717645060854016 (3.6 arcsec away) and `n41` is 1829717645071944832 (4.1 arcsec).
- `ztf_nights.csv`: nightly mean brightness in ZTF g and r, in microjansky, for the same three. Times are heliocentric MJD.
- `wise.csv`: medians by half-year, WISE and NEOWISE single exposures (`n` exposures), with the median ZTF r within 20 days and Gaia G within 25 days.
- `spectra.csv`: the two SDSS DR20 spectra in steps of 10 angstrom (1e-17 erg/s/cm2/angstrom, vacuum wavelengths), and three model stars (PHOENIX, Husser et al. 2013, log g 4.5) in the same steps, scaled to 1 at 7000 angstrom.
- `halpha.csv`: the same spectra around H-alpha, not binned.

Cuts: Gaia visits with at least three used CCDs and a G measurement; ZTF exposures that SNAD lists as good; WISE and NEOWISE exposures within 2 arcsec, frame quality above 0, image quality factor at least 0.5, away from the South Atlantic Anomaly and unmasked moonlight.

Two-source fit: Gaia fits every visit with the image of one star. `check.py` imitates this for a red and a blue source, for four widths of the image (blur of 10 to 45 mas), with the blue source moving with the red star or fixed on the sky, and with or without the light that a one-star fit misses in a blend. The image model is ours, not ESA's.

The black-body temperature that `check.py` prints joins Swift's 2008 ultraviolet value to ZTF's floor in g, so it assumes that the blue source is steady.

Swift values: Swift/UVOT Serendipitous Source Catalogue (VizieR II/339), observations 00036920003 (UVM2) and 00036920001 (UVW2).

Other methods, by three separate AI agents with their own code: separation 0.08 to 0.15 arcsec, direction 214 to 215 degrees, parallax of the red star 0.35 to 0.8 mas, period 8.519 to 8.521 days. One of the three was not told the result.
