# Gaia DR4 458580156490421248: tables and scripts

`uv run --with numpy,pandas python measure.py` rebuilds every measured number of the page in a few seconds and writes `results.json` and `neowise_visits.csv`. `make_figure.py OUT.webp` (also needs matplotlib and pillow) then draws the figure.

| File | Content |
|---|---|
| `neowise_star.csv` | every usable NEOWISE exposure within 2.5 arcsec of the star, 2014 to 2024; `dx`, `dy` in arcsec east and north, `mm` the moon flag, fluxes in the archive's own units |
| `neowise_field_w1.csv`, `neowise_field_w2.csv` | mean flux in each of the 21 visits, for the star (`target`) and 991 stars within 10 arcmin |
| `neowise_visits.csv` | the star's magnitudes per visit after correction |
| `gaia_star.csv` | Gaia DR4 brightness, passage by passage |
| `ztf_star.csv` | ZTF data release 24, from the SNAD copy (`zg`, `zr`, `zi`) |
| `ztf_alerts.csv` | ZTF alerts from ALeRCE; `magpsf_corr` is the total brightness, 0.05 mag fainter than the release on the common nights in r; alerts with errors over 1 mag are left out |
| `ztf_field_r.csv` | medians in r of the star and 295 neighbours before the event and in three later seasons |
| `iphas_stars.csv` | IPHAS DR2: the star (first row) and stars within 12 arcmin with r - i within 0.15 mag of it |
| `spherex.csv` | SPHEREx fluxes (`f`, `e` in microjansky, `lam` in micron) of the star and 143 comparison stars; `w1` is the AllWISE magnitude |
| `catalogue_values.csv` | single values taken from catalogues |
| `build_tables.py` | how the tables were cut out of the raw downloads |

## Method
- **Infrared.** Mean of the profile-fit fluxes in each visit (error: scatter over the square root of the number). Fluxes, unlike magnitudes, stay fair when the star is not detected in an exposure, which is common at 4.6 micron before 2019. A visit's common drift (up to 3 percent at 3.4 micron, 5 at 4.6) is taken from field stars of W1 13 to 14.5 and divided out.
- **Temperature.** Black body through the added flux at 3.4 and 4.6 micron. This script gives 1,110 K (1,020 to 1,230); a second program with another old level at 4.6 micron 1,250 K (1,100 to 1,400). The page gives the span of both. For 2020 to 2024 the script gives 1,560 K (1,350 to 1,870), and 1,310 to 1,790 K without reddening or with the CatWISE2020 level; the page gives the span of all.
- **SPHEREx.** The star, its neighbours in AllWISE and a flat sky were fitted together in each image. The flux at 3.0 to 3.8 micron is compared with the old 3.4 micron level, for a slope of 1/wavelength squared, and divided by the median of the same ratio in 143 comparison stars. A second program with its own comparison stars found 1.7 times.
- **H-alpha.** r - Halpha of the star against single stars of the same r - i (within 0.1 mag). Our own photometry of the images gives an excess of 0.25 to 0.31 mag.

## Left out
- The colour of the dips: in green light the star is often too faint for ZTF when it is dim, which biases the ratio.
- The raw downloads (NEOWISE field, 80 MB; SPHEREx cut-outs). They are public; `build_tables.py` names the tables.
