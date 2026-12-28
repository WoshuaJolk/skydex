# NGC 1637 field, winter 1941–42

Run `python3 findings/code/ngc1637-1941-harvard/verify.py` from the repository root with NumPy and SciPy installed. It fits the comparison stars, re-estimates each magnitude, repeats the color and uncertainty simulation and checks the Ross ranking. This starts from reduced measurements. It does not need the original images or network access.

## Reconstructing the measurements

The target is at ICRS 70.37651°, −2.84682°. Use the plate centers in `plates.csv` to retrieve the same fields. The nominal target on the common grid is (394.4, 445.0) in zero-based pixels. Translate each position in `standards.csv` by the displacement from that point to (x0, y0) on each individual plate. Use bilinear sampling. The six columns in `rings.csv` are averages in annuli with edges at 0, 2, 4, 6, 8, 10 and 12 pixels. The sky estimate is the median at radii 12 through 17 pixels. The native scale here is 1.44″ per pixel.

The reference magnitudes and B−V colors come from Gaia synthetic photometry. APASS provides a calibration check. The fit uses stars with 12.4 < B < 16.5 and assumes the background is locally uniform in flux. In `photometry.csv`, mag_ref uses B−V = 0.65. B_skyap gives an alternative background treatment. The two approaches differ by up to about 0.83 mag, a warning that the quoted intervals do not cover all systematics.

`calibrations.csv` contains 250 calibration draws per exposure. The simulation varies the color linearly in time. The initial B−V is uniform from −0.2 to 0.8 and the change is uniform from −0.25 to 1.0 with final color clipped to [−0.3, 1.7]. It includes 0.30 mag common scatter, 0.12 mag per camera and a leave-one-out scatter floor of 0.12 mag for MA and 0.25 mag otherwise. It averages the measurements on each UTC date. In `lightcurve.csv` the p columns give 2.5%, 16%, 50%, 84% and 97.5% quantiles. The plotted errors are half the central 68% span. Day zero is the start of MA09162. Primary and caution groups refer to the sleeve review only. Every candidate detection has a DASCH defect warning.

`recovery.csv` contains artificial-source trials at the target. Count unique source stars and sum recovered for method nonlinear and 16 ≤ B < 16.5. Reusing the same stars on different backgrounds makes these correlated trials. The December 10 depth is a working estimate, without a formal confidence level. In `ross.csv` the radii are in pixels and the contrast is scaled by 1.4826 times the median absolute deviation of field apertures. The three apertures overlap. Their ranks do not give independent significance tests.

## Archive and attribution

Use the [DASCH DR7 archive](https://dasch.cfa.harvard.edu/dr7/) and [data guide](https://dasch.cfa.harvard.edu/data-guide/). To retrieve a field, POST JSON to `https://api.starglass.cfa.harvard.edu/public/dasch/dr7/cutout` with the lowercase plate name as `plate_id` and the numeric `solution_number`, `center_ra_deg` and `center_dec_deg` in the plate table. Decode the base64 response to recover the compressed FITS file. The corresponding `platephot` request also specifies `refcat` as `apass` or `atlas`. Follow the archive's current access and rate limits. Local archive member names and checksums identify the input copies.

Display stamps cover 189 × 189 native pixels, north up and east left. They use Gaussian smoothing (σ = 1.1 pixels), individual asinh stretches based on the 3rd and 99.85th percentiles, and resizing for display. Compare positions and shapes by eye. Use the numeric tables for brightness.

Harvard College Observatory photographic plates digitized by DASCH, [Grindlay et al. (2012)](https://doi.org/10.1017/S1743921312000166). DASCH received partial support from NSF grants AST-0407380, AST-0909073 and AST-1313370 and the Smithsonian American Women’s History Initiative Pool. See the [DASCH acknowledgments](https://dasch.cfa.harvard.edu/citing/). This analysis also uses AAVSO APASS, ATLAS and ESA Gaia data processed by DPAC. Analysis and figures by Ben Church (@benvchurch) with assistance from OpenAI Codex.
