# Roman VAR J034207.29-471209.5: broad H-alpha, Hubble pair, December visit

Quick check, about a minute, no download: `uv run --with numpy,scipy python check.py`. It prints the measured numbers of the page. The figure: `uv run --with numpy,scipy,matplotlib,pillow python make_figure.py figure.webp`.

| File | What it is |
| --- | --- |
| `roman_flux.csv` | One row per Roman exposure: flux in nJy inside 0.275 arcsec, sky subtracted, for the object and 183 neighbours (empty = off the detector or bad pixels). Epoch 0 = 5/6 November, 1 = 16/17 November, 2 = 15 December 2026. No zero-point correction yet; `check.py` makes it from the neighbours |
| `roman_sources.csv` | Places measured, in arcsec from star A by its Hubble F814W coordinates (RA 55.530321, Dec -47.202655). The Roman frame lies 0.12 arcsec east and 0.06 north of that, which is why the object itself is not at 0, 0. Last column: distance to the nearest other source |
| `muse_halpha.csv` | Spectra near H-alpha, 1e-20 erg/s/cm2/angstrom, wavelengths in air. `object` is A and B together |
| `muse_blank_places.csv` | The red side of the broad line (+170 to +640 km/s from the narrow line) and a broad [S II] pair, at the object, at W and at 150 empty places a night (the places overlap in part) |
| `other_broad_lines.csv` | Matched filter for lines 1,500, 3,000 and 6,000 km/s wide: the five highest bumps of 22 November, the same place a night earlier, and the highest bumps at the empty places. Left out: 5,790 to 5,990 angstrom, where the cubes have a gap, and the known narrow lines of the galaxy |
| `varying_light_position.csv` | Centre of the light lost from 5 to 16 November, minus star A |
| `hubble_2015.csv`, `hubble_2015_info.csv` | F657N (H-alpha) and F547M of 26 July 2015: cut-outs of the object and of one star, in microjansky, on the original pixel grid (not north-up) |
| `hubble_2013.csv` | F555W and F814W of 10 September 2013, north up, 0.0396 arcsec per pixel, for the figure |

Traps. The full Hubble frames of the pipeline are rotated: take directions from the header. The two MUSE cubes are off by 0.6 to 2 arcsec in absolute position: find the object by its pattern with W. Roman exposures need a zero point from neighbours: the detector's throughput changed between the dates (see the parent entry).

## From the public files

1. Roman: `roman_cutouts.py DIR EXPOSURE ...` with the names in `roman_flux.csv` (needs numpy, asdf, lz4, gwcs, astropy, roman-datamodels), then `roman_photometry.py DIR roman_flux.csv`.
2. MUSE: cubes `ADP.2019-12-22T01:22:27.741` (21 November) and `ADP.2019-12-22T01:43:14.831` (22 November), cut to a radius of 8 arcsec around RA 55.530365, Dec -47.202647 with ESO's cut-out service, then `muse_extract.py CUBE_21NOV CUBE_22NOV OUTDIR`.
3. Hubble 2013: north-up combined images of programme 13364 (`hst_13364_10_wfc3_uvis_f555w_icdm10_drc.fits`, same for f814w), then `position.py DIR F555W F814W OUT.csv`. The whole images are large; cut-outs of 20 arcsec radius are enough.
4. Hubble 2015: `icnk02010_drc.fits` (F657N) and `icnk02020_drc.fits` (F547M) of programme 13773. The star used as the image of a point is at RA 55.531926, Dec -47.207632.
