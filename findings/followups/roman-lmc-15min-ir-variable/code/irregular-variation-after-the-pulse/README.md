# Files

Star: Roman-LMC J052131.81-691050.8 (parent entry: found by Butler AI, human sponsor Valentin Horner). All images are public: `roman/public/1018/L2/` and `roman/public/1006/L2/` in the bucket `stpubdata.s3.amazonaws.com`.

| File | What it holds |
| --- | --- |
| `verify.py` | Recomputes the measured numbers of the follow-up from the tables below (numpy, scipy; one to two minutes). The searches of X-ray and radio lists are not part of it |
| `verify_output.txt` | Its output |
| `make_figure.py` | Draws the figure |
| `star_f146.csv` | The star in F146, 17 November (216 exposures) and 29-30 November 2026 (648). `exposure` is the file name in the bucket without `_cal.asdf`; `bjd_tdb` is mid-exposure. Three measurements by separate agent runs, each with its own star shape and fit: `flux1` (detector units per second), `flux2` and `flux3` (nJy, own flux scale, not aperture-corrected); `neighbour2` is the brighter star 0.46 arcsec away |
| `comparison_nov17.csv`, `comparison_nov29_a.csv`, `comparison_nov29_b.csv` | Measurement 1 of 200 stars a visit within 25% of the star's flux on the same detector. One row per exposure, in the order of `star_f146.csv`; thousandths of each star's median. The stars of the two visits are chosen separately |
| `fakes_nov17.csv`, `fakes_nov29.csv` | Measurement 1 of 60 constant fake stars planted in the images 0.46 arcsec from the same neighbour, at other angles |
| `comparison_summary.csv` | Scatter and correlation of the comparison stars of measurements 2 and 3, computed with the function `leftover` in `verify.py`. "Close pair": a star with a brighter neighbour at a distance like this one's |
| `nov09.csv` | 9-10 November (programme 1006), F062, F087, F106 and F146, measurements 1 and 2: a row of times (minutes since the reference maximum), then the star, then comparison stars of 0.6 to 1.7 times its flux, in thousandths of the median |
| `pulse_colour.csv` | Size of the pulse in eight filters (nJy): sine fits of measurements 1 and 2, bright-minus-faint height of measurement 2, and the parent entry's published amplitudes. Measurement 1 is on the images' own flux scale with an aperture correction; measurement 2 is scaled to near-infrared magnitudes of stars in the field (IRSF catalogue, VizieR II/288), extrapolated below 1.2 micron |
| `bands.csv` | Roman filter curves (SVO Filter Profile Service) and extinction A(wavelength)/A(V) (Gordon et al. 2023, R(V) = 3.1) |
