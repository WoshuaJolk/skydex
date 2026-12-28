# J1037-3729: files

`uv run --with numpy,pandas python check_numbers.py` rebuilds the numbers quoted on the page from the tables here and writes `numbers.json`. From elsewhere: BP-RP and the nearest neighbour (15.1 arcsec) are from the Gaia DR4 catalogue, the 0.3% is worked out below, and g 25.3 in the Legacy Surveys is from its DR11 catalogue (flux_g 0.0777 nanomaggies, nobs_g 3, first image at MJD 56808.9762, which is the first of the three 267 s images in decam.csv plus 35 s, the TAI clock).
`uv run --with numpy,pandas,matplotlib,pillow python make_figure.py out.webp` draws the figure.

| File | What it is |
|---|---|
| gaia_star.csv | the 18 Gaia DR4 passes that recorded the star. MJD = 55197 + g_obs_time (barycentric, TCB) |
| gaia_field.csv | for every date with Gaia data: how many of 46 stars of G 18.4-19.4 within 4 arcmin were recorded, and how often this star was. One more pass, on 19 June 2015, recorded none of 829 stars within 12 arcmin and is not in the table |
| gaia_positions.csv | position along the scan for each pass (weighted mean of the CCDs that Gaia used), with scan angle and parallax factor |
| gaia_quasars.csv | false motion of 60 quasars, fitted in the same way to their passes within 2 days of the star's. The largest false motion, 12.9 mas/yr, belongs to a quasar with 11 passes; with 15 passes or more the largest is 6.8 |
| skymapper.csv, decam.csv | brightness at the place in each image; negative values are noise |
| decam_sums.csv | the same for all DECam images of one filter and year together, with the error from up to 1,200 blank places. share_as_bright: share of those places with at least as much light (3.2% for g_2014). They avoid only Gaia stars, so faint galaxies and the edges of brighter ones count; the 0.3% below counts separate peaks close to the place |
| faint_object_again.csv | the images of May 2014 measured in four other ways, with separate code |
| atlas.csv | brightness at the place for each ATLAS telescope and night, 587 images, with the error from 300 blank places |
| atlas_comparison.csv | 12 comparison stars of 70-108 microjansky in ATLAS's own filters on the same nights |
| measure_*.py, make_cutouts.py | how the tables and cut-outs were made. They need the raw data: Gaia DR4 epoch photometry and epoch astrometry, SkyMapper DR4 images, DECam calibrated images (NOIRLab archive), ATLAS images (NASA CATCH), ATLAS-REFCAT2 |

## Details left off the page

- **Faint object.** Sum of seven g images of 2014-05-31 (1,011 s together): 0.272 +- 0.057 microjansky, g 25.31 +- 0.23, 4.7 sigma. Its peak is 0.2 arcsec from the star's place. In the same strip of the images 25 peaks are as high on 2,102 square arcsec, so an unrelated one falls within 0.3 arcsec with a chance of 0.3%. Other reductions of the same images by our agents gave 3.4 to 5.7 sigma and g 25.2 to 25.4. The smallest rise allowed at 3 sigma is 5.8 mag with the sum above and 5.7 mag in the four ways of faint_object_again.csv; the page quotes 5.7.
- **Later images.** i 23.5 +- 0.3 (2018-05-23, 3.6 sigma), r 24.1 +- 0.3 (2019-01-30, 4.4 sigma), g 24.5 +- 0.3 (2021-11-30, 3.2 sigma).
- **ATLAS.** A night counts as "not bright" if 70 microjansky is excluded at 3 sigma; the star was at about 79 (o) to 90 (c) in early 2015. This holds for 157 of 160 telescope-nights. Highest value on them: 29 +- 12.
- **A test that missed its mark.** The first ATLAS test, written down before any image was seen, asked for 90% of the comparison stars to be found; 88.4% were. Some of those stars are fainter in ATLAS's filters than their Gaia magnitude suggests. With stars chosen by their brightness in ATLAS's own filters (this table) it is 98%.
- **Catalogue values.** Gaia DR4 lists BP-RP 0.157, motion -19.2 +- 1.5 and -4.9 +- 1.2 mas/yr, parallax 0.08 +- 0.52 mas, and marks this solution as unreliable (`unreliable_astrometry`). Gaia DR2 listed -19.6 +- 1.6 and -4.4 +- 1.2.
