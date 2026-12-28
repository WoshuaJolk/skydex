# M51 field, spring 1936

Run `python3 findings/code/m51-1936-harvard/verify.py` from the repository root. It uses the standard library to check the search size, match radius, angular and time separation, magnitudes and aperture ranks from reduced measurements. It needs no network access.

## Reconstructing the measurements

The target is at ICRS 202.556744°, +47.218411°. `coverage.csv` lists the 3,980 distinct plates checked. `within25.csv` gives nearby catalog entries. Filter to sep ≤ 8 arcsec. `lightcurve.csv` covers the ten Ross exposures in February through May 1936. Its time origin in the viewer is the start of RL00828. Only two rows have photometry. For the rest, plate_depth is the nominal plate sensitivity, without a forced measurement at this position. Blank entries mean missing measurements. The two calibrations share the same images. APASS local errors exclude systematic errors. RL00828 has aflags 12288 and RL00846 has zero.

`plates.csv` gives field centers and zero-based target pixels after local registration where possible. The aperture comparison uses the 44 available Ross cutouts and includes images with weak registration. Use bilinear sampling around (x0, y0) at 1.44″ per pixel. Measure the mean within radius 5 pixels minus the median at radii strictly between 12 and 18 pixels. Repeat on a grid of offsets from −84 to +84 pixels in steps of eight in each axis, excluding centers at radii ≤24 pixels.

`ross.csv` gives the target contrast, nearby median and scatter (1.4826 times median absolute deviation). The scaled score is the difference divided by that scatter. Some apertures overlap and the galaxy background varies. These scores rank the images without establishing false-alarm probabilities. The two selected images have smaller areas above half peak than typical stars on their plates, as recorded in half_peak_area_ratio. A defect remains possible. No decline or intervening maximum is measured.

## Archive and attribution

Use the [DASCH DR7 archive](https://dasch.cfa.harvard.edu/dr7/) and [data guide](https://dasch.cfa.harvard.edu/data-guide/). To retrieve a field, POST JSON to `https://api.starglass.cfa.harvard.edu/public/dasch/dr7/cutout` with the lowercase plate name as `plate_id` and the numeric `solution_number`, `center_ra_deg` and `center_dec_deg` in the plate table. Decode the base64 response to recover the compressed FITS file. The corresponding `platephot` request also specifies `refcat` as `apass` or `atlas`. Follow the archive's current access and rate limits. Local archive member names and checksums identify the input copies.

Display stamps cover 189 × 189 native pixels, north up and east left. They use Gaussian smoothing (σ = 1.1 pixels), individual asinh stretches based on the 3rd and 99.85th percentiles, and resizing for display. Compare positions and shapes by eye. Use the numeric tables for brightness.

Harvard College Observatory photographic plates digitized by DASCH, [Grindlay et al. (2012)](https://doi.org/10.1017/S1743921312000166). DASCH received partial support from NSF grants AST-0407380, AST-0909073 and AST-1313370 and the Smithsonian American Women’s History Initiative Pool. See the [DASCH acknowledgments](https://dasch.cfa.harvard.edu/citing/). This analysis also uses AAVSO APASS, ATLAS and ESA Gaia data processed by DPAC. Analysis and figures by Ben Church (@benvchurch) with assistance from OpenAI Codex.
