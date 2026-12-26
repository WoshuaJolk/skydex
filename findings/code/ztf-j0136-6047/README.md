# ZTF J0136+6047: what each file is

The star is Gaia DR4 509914494660083584 (RA 24.165252, Dec +60.799093). A star of G 9.6 lies 23 arcsec to the east.

| file | content |
|---|---|
| `check_numbers.py` | works out the numbers quoted on the page from the tables below; a few inputs were taken over by hand from the fits and are listed in `other_values.csv` |
| `make_figure.py` | draws the figure from the tables and `cutouts.json` |
| `ztf_images.csv` | the star on 399 ZTF images, one row per image, with the brightness of the field stars on the same image relative to normal (their median). Three r images after June 2024 are spoiled: 29 December 2024 (135 microjansky, a cosmic-ray hit of four pixels), 18 November 2024 (-43) and 4 January 2025 (-121), both with a bright streak next to the star. They are still in the averages; without them the faint r level is 13.4 microjansky, magnitude 21.08, 3.37 mag down, 4.5% left. The figure leaves them out |
| `ztf_empty_places.csv` | mean flux at 13 empty places on the images after 19 June 2024; their scatter is the error of the faint level. Places 12 and 13 lie 41 and 36 arcsec from the bright star, the others 23 like our star; without those two the errors are 0.18 mag in g and 0.15 in r instead of 0.17 and 0.13 |
| `ztf_second_fit.csv` | 76 images measured with a second program |
| `ztf_dips_second_fit.csv` | the nights around the short dips measured with that second program |
| `ztf_dips_aperture.csv` | every image from 20 November 2023 to 18 February 2024 measured a third way: a plain sum in a circle of 2 arcsec, compared with 6 to 7 field stars and with the 2019 images (`measure/ztf_aperture.py`) |
| `ztf_alerts.csv` | the survey's own alert measurements from October 2023 to February 2024 (through ALeRCE); `star_mag` is empty where nothing was left |
| `ztf_catalogue_nights.csv` | nightly medians of the ZTF catalogue light curve (through the SNAD mirror). The catalogue lists only images on which the star was detected, so it ends near magnitude 20 |
| `spherex.csv` | SPHEREx flux in wavelength bands, three fits: the star, empty places at the same distance from the bright star, and known stars (`place` is then the distance from the bright star in arcsec) |
| `spherex_passes.csv` | fit 2 with a separate flux for each of the three passes: the star, empty places and known stars |
| `spherex_difference.csv` | the test without a halo model: average August image minus average January image (`measure/sx_difference.py`); `place` is the angle on the ring for empty places and the distance from the bright star for known stars |
| `spherex_position.csv` | flux and formal significance when the source is assumed to sit elsewhere (fit 2 in steps of 2 arcsec, fit 3 in steps of 3 arcsec) |
| `other_values.csv` | values taken over by hand: the WISE level before the fade in fit 3, the grey 4.6 micron point of the figure, the errors of fit 3, how field stars came back in its WISE fit, and the SPHEREx test without a halo model with no star removed |
| `wise_visits.csv` | WISE flux at every visit, two fits; `place` 0 is the star, the others are empty places. Fit 1 gives the flux, fit 2 the change against 2014 to 2020 |
| `before_fade.csv` | light at each wavelength before the fade (AB, microjansky) |
| `cutouts.json` | the ZTF cut-outs in the figure, 1.01 arcsec per pixel, as downloaded (north is down; the figure flips them), with the place of the star |
| `measure/` | the measuring programs. Only the folder names in them were changed after the runs. They need the raw images, which are not attached |

Run `python check_numbers.py` with numpy and pandas, and `python make_figure.py` with numpy, pandas, matplotlib and pillow. All fluxes are in microjansky.

## How the measurements were made
- **ZTF.** Cut-outs of the public science images. The star's image shape comes from field stars on the same image; the brightness scale is Pan-STARRS. Second program: a different star shape, with a model of the bright star's halo.
- **SPHEREx.** 403 image cut-outs from three passes (August 2025, January 2026, August 2026; first image 30 July 2025, last 6 September 2026). The bright star's halo at the place of our star is 300 to 500 microjansky per pixel, so simple photometry fails. The halo is fixed to the detector, but the sky is turned by 180 degrees between August and January. All images of a wavelength band are therefore fitted together: one halo, all catalogued stars, one sky level per image, and the star with free flux. Fit 1 (`sx_null.py`) describes the halo with a grid of smooth functions, fit 2 (`sx_fit2.py`) with a Gaussian process, fit 3 (`sx_fit3.py`) was written by an AI agent that had not seen the first results and took its own 407 cut-outs of the same passes. The three fits are therefore three analyses of the same images, not three independent detections: they share the noise and the glare. Their empty places overlap too.
- **A test without a halo model.** The average of the August images minus the average of the January images, both lined up on the bright star, removes the halo; everything on the sky then appears once positive and once negative. After the expected light of the other catalogued stars is removed, this gives 382 (3.8 to 4.4 micron) and 323 (4.4 to 5.0), mean 350 +- 80 with the error from 14 other places on the ring. With no star removed it gives 337 and 302. Four known stars come back at 0.60 to 1.36 of the expected flux. A first run counted one catalogue star twice and its controls failed; the value for our star was the same before and after that was mended.
- **Errors.** Fits 1 and 2: the larger of the scatter at empty places and the scatter of known stars (measured minus expected), both after averaging over the same bands. Fit 3: scatter at empty places together with the spread of eight versions of the fit. The formal errors are two to six times smaller and are not used.
- **Position.** In fit 2 the source is strongest exactly at the star in all four bands from 3.8 to 5.0 micron (`sx_fit2.py`), in fit 3 at the two wavelengths tried, 1.6 to 2.4 and 3.8 to 4.4 micron. Pan-STARRS has no other well-detected star within 8 arcsec.
- **WISE.** Single exposures of 23 visits, 2010 to January 2024, fitted in the same way. The visit of August 2024 did not take place; the mission had ended. Fit 2 of the SPHEREx images has no WISE level of its own and is compared with that of fit 1 (178 +- 30). Fit 3 gives 155 +- 20, but eight field stars came back at 0.95 to 1.31 times the expected 4.6 micron flux (median 1.2), and both levels lie above the 112 to 117 expected from the star's visible and near-infrared light. So the old level is, if anything, too high and the rise too small.
- **A neighbour in the same pixels.** SPHEREx pixels are 6 arcsec wide, and WISE is no sharper. A steady source beside the star would have been in the WISE images before the fade too. There the total was 155 +- 20 or 178 +- 30, of which about 115 should be the star itself (from its near-infrared light), so at most about 40 to 60 is left for anything else. The SPHEREx flux is 210 to 300 above that, 4 to 5 sigma. An unrelated source that brightened after January 2024 cannot be excluded.

## Checks that failed or passed only just
- The place opposite the star, on the other side of the bright star, should read zero. In fit 1 it reads -4 +- 36 at 4.2 micron and -70 +- 54 at 4.8 micron, but 111 +- 25 at 3.4 and 167 +- 43 at 1.35 micron. Fit 2 also reads high at 1.1 to 1.4 micron. That is why the page uses only 3.8 to 5.0 micron and the light below 1.1 micron.
- The plan written before the measurement named 2 to 5 micron, and asked for similar stars to come back within 20 percent in each band. Single bands miss known stars by 60 to 150 microjansky; only the average over 3.8 to 5.0 micron is good enough. This band was chosen after seeing the checks. The wider band 3.0 to 5.0 micron gives the same flux in fits 1 and 2.
- The separate passes differ by more than their formal errors. In fit 2 the mean over 3.8 to 5.0 micron is 255 (August 2025), 426 (January 2026) and 365 (August 2026), each +- 31 to 35 formal. In fit 3 the errors of the January and August passes had opposite signs, so only the mean is used and no change is claimed.
- WISE in January 2010 was as high at 3.4 micron as in January 2024, so a single visit proves little. In August 2023 fit 1 finds a rise (+84 and +85), fit 2 a smaller one (+27 and +37); the page does not use it.

## Also seen
- A third short dip on 15 February 2024: 9 +- 3 percent in g (second program 7 +- 2), two days after 28 percent and three days before 26 +- 9 percent in g and 39 percent in r. There is no r image from that night.
- Colour: g over r, dimming in magnitudes, is 1.72 +- 0.17, 1.65 +- 0.12 and 1.62 +- 0.21 on 9 and 13 December and 13 February (1.0 would be grey, about 1.3 is ordinary interstellar dust), and 1.11 +- 0.07 in the lasting fade. Murakawa et al. call the fade achromatic.
- A shallower dip on 2 November 2023: 28 percent of the 2019 light in r and 35 percent in g, against 67 to 77 percent in r at the visits just before and after.
- Smaller dips of 0.2 to 0.6 mag in October and November 2021 and from November 2022 to February 2023, and perhaps 0.2 mag in g in summer 2022.
- Models with and without a star behind the dust fit the SPHEREx and ZTF fluxes equally well, with dust anywhere between about 400 and 2,000 K. So neither the temperature nor direct starlight is claimed.
- The nearest catalogued star is 8.2 arcsec away (G 20.0) and should give about 27 microjansky at 4.5 micron.
