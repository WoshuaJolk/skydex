# Gaia DR4 2159768220835801600: files and method

Run `uv run --with numpy,pandas python measure.py` in this folder. It prints every number on the page and writes `numbers.json`.

| File | What it is |
|---|---|
| `ztf_images.csv` | Our brightness of the star on 298 public ZTF images, 9 January to 22 July 2019 (1.000 = normal) |
| `ztf_images_controls.csv`, `_err.csv` | The same for 29 comparison stars, in thousandths of their normal light |
| `photometry.py`, `stars.csv`, `exposures.csv` | The program that made these tables from the images; it fetches the cut-outs from IRSA |
| `ztf_catalogue.csv` | The star in the ZTF DR24 catalogue, 2018 to 2025 (IRSA). `mjd` is the start of the exposure |
| `controls_nights.csv`, `_err.csv` | Nightly values of 92 red dwarfs of similar brightness and colour, thousandths of a magnitude fainter than their normal level (ZTF catalogue through SNAD) |
| `gaia.csv` | Every Gaia DR4 visit. `day` + 55197 = MJD (TCB) |
| `gaia_spectra.csv` | Gaia's prism spectra, visit by visit, 60 samples each; the first row of each prism gives the wavelength |
| `make_figure.py` | Draws the figure |

**Rules.** A faint night is at least 0.10 mag (8.8%) below normal at 4 sigma in one colour or more. Normal is the median of the quiet time: after 20 May 2019 for the images, before 25 December 2018 and from 15 May 2019 for the catalogue and Gaia. Errors include 0.012 for the scatter of bright comparison stars.

**Number of faint nights.** The images give 10. Three more programs, written separately, find 10, 10 and 9 of them. The one that finds 9 leaves out 29 January (its images carry the flag for clouds or moonlight) and adds 5 May (0.105 mag); one of the others adds 1 April, from one image taken low in the sky. A cruder method, which adds up the light in a fixed circle, finds 7 to 9 of the 10, depending on the circle: its errors are larger. The plain catalogue gives 8: it has no value for 29 January, and 27 February stays just under the limit. Hence "about ten".

**A catalogue value that contradicts Gaia.** The ZTF catalogue has the star at normal brightness on 23 January 2019, two hours before Gaia saw it 41% faint. That image is poor (stars 5.3 arcsec wide, limit 18.7 mag, brighter than the star). Measured on the image the star is at 69 ± 20% of normal.

**A mark in Gaia's data.** On both faint Gaia visits all nine main detectors carry the processing mark 0x80. We found no definition. In one of Gaia's DR4 files it is on about 5% of all visits, but on 68 of 76 single faint visits of otherwise steady stars. So it looks like a mark for outliers, and we do not use it as evidence for or against.

**Colour of the ZTF nights.** Green light fell more than red on 6 of the 7 faint nights with both (on 3 by over twice the error), on average by 4.7 ± 1.0 percent of the star's light. The nights differ by more than their errors (chi2 23 for 6 degrees of freedom). The two were mostly taken one to two hours apart, and the star may have changed in between. So these nights hint at fine dust and do not prove it.
