# J0905-0156: visible flare of 2016

Quick check, a few seconds, numpy only: `uv run --with numpy python check.py`. It prints the measured numbers of the page.

The nucleus is Gaia DR4 5763373325527754368, the star next door (4.6 arcsec) is 5763373325527256704.

| File | What it is |
| --- | --- |
| `gaia_passes.csv` | Gaia DR4 epoch photometry of both, one row per pass, in microjansky (AB zero points). `good_G` = 1 for passes used. Times are MJD in Gaia's own time scale (TCB, as seen from the centre of mass of the Solar System) |
| `gaia_positions.csv` | Gaia DR4 epoch astrometry: place along the scan direction relative to the catalogue place, one row per pass, first detector left out |
| `gaia_red_spectra.csv`, `gaia_red_scale.csv` | Gaia DR4 red (RP) spectra per pass, counts per sample, and the wavelength of each sample |
| `wise.csv` | WISE and NEOWISE, Vega nanomaggies. `unTimely` rows separate the nucleus from the star, `NEOWISE sum` rows hold both together |
| `images.csv` | Brightness and change of the nucleus, the star and field objects in each pair of images, microjansky, 2 arcsec circles; made by `images.py` |
| `gaia_field.csv` | Gaia stars of the field, input of `images.py` |
| `other_galaxies.csv` | 338 galaxies of the GAMA survey, redshift 0.12 to 0.19, G 19.3 to 20.6, put through the same brightness rule in Gaia |
| `make_figure.py` | The figure |

Passes spoiled by cosmic rays are left out of the line measurement: 2 of 40 for the nucleus, 1 of 40 for the star.

## From the public images

Save these in one folder, then `python images.py FOLDER` (numpy, pandas, scipy, astropy) and `python make_figure.py FOLDER figure.png`.

| Name in the folder | Public file |
| --- | --- |
| `decam_2016-03-01.fits` | NOIRLab Astro Data Archive, c4d_160301_055638_ooi_z_v1, detector N9 |
| `decam_2017-03-26.fits` | c4d_170326_235243_ooi_z_v1, detector N13 |
| `decam_2018-02-24.fits` | c4d_180224_021340_ooi_z_vx, detector N9 |
| `kids_i_2012.fits` | ESO Science Archive, ADP.2024-12-16T08:02:30.671, cut to 2160 x 2160 pixels around the nucleus |
| `kids_i_2018.fits` | ADP.2024-12-16T08:02:30.675, same cut |

One trap: the star next door is several times brighter than the nucleus in DECam and leaves a small trace in the difference. Saturated stars must not guide the blurring.

Two numbers on the page are ranges because separate measurements differed. KiDS: this script gives 15%, others 23 to 36 of 227 microjansky, hence 10 to 16%. Emission line in late 2018: 37 ± 7% here, 40% and 44% in two other measurements, hence 30 to 45%.
