# D31 orbit check

Use **arc.csv** for the nine-position fit. The older positions.csv and covariance.csv describe three nightly fits to the same 2008 exposures. Combining the two sets would count the light twice. The original analysis remains available through check.py.

Run `python3 findings/code/d31-subaru-2008/verify_arc.py` from the repository root to recompute the reported RMS values from residuals, check stack membership and count comparison fields. The script uses the Python standard library. To fit the orbit, use the PSV with Find_Orb.

## Measurements

Positions are topocentric ICRF degrees at UTC epochs. In arc.csv the residuals are observed minus computed in arcseconds, east and north. The plot uses the FO columns. The fit gives each coordinate an assumed uncertainty of 0.20″. The alternative weights are 0.20″, 0.27″ and 0.24″ in chronological order.

- **Subaru, September 2008.** Suprime-Cam program o08317, CCD 2, W-J-VR. Each of the six disjoint stacks has its own position, motion and response-weighted shutter midpoint. The time weights are in arc_frames.csv. D101 appears on CCD 9.
- **CFHT, September 2010.** MegaCam run 10BD94, r.MP9601, products 1235641p through 1235700p, extension 3 (ccd02). CF10 is the fitted track position at MJD 55447.485629175 UTC. The original 2008 and 2024 fit predicted RA 359.25409145°, Dec −1.14121632°, moving −5.307″/h east and −2.144″/h north. Holding the motion fixed, I measured a score of −1.57 at the center and +3.47 at the selected peak, 1.10″ east and 1.20″ north.
- **Subaru, December 2024.** Hyper Suprime-Cam program o24280, detector 34, EB-gri. Each epoch is the mean of the shutter midpoints for the full stack. Masking nearby stars left 24 of 24 and 20 of 25 exposures, with local scores of +2.58 and +4.40. The mask test uses the same data.

## Orbit fits

Find_Orb_settings.json records the arguments for fo64 dated 17 November 2025. Set the working directory, environ.dat and DE440 paths locally. The packet run uses a heliocentric equatorial starting vector in AU and AU/day, PERTURBERS=7fe and OUTLIER_REJECTION_LIMIT=3. The internal label D31n120 groups the trial inputs. The JSON gives per-coordinate RMS. The article uses radial RMS.

Starting from the eight positions in 2008 and 2024 with immediate outlier rejection dropped CF10. Starting near the nine-position orbit retained all nine. Unseeded starts missed this solution. The omitted-observation tests refit the same orbit family. The 1.67″ CFHT omission error is from Find_Orb. The 1.63″ search offset used the original local fit.

In uorb_solutions.csv, core excludes 2010, pre24 excludes 2024, no2 and no3 each exclude one December night, and nominal changes the weights. The earlier-epoch energy trials use Uranus-relative states in AU and AU/day on ICRF axes at the listed JD TDB. Energy is in AU²/day². Their residual arrays use computed minus observed. The escape trials test the same nine sky positions.

## Comparison searches

CFHT_controls.csv uses a common background scale across fields. Row 0 is the target. Origin offsets locate each comparison field in arcseconds. The e and n columns locate its peak within that field. The weaker cross-half score measures how well the position selected in one half predicted the signal in the other. Only controls reaching the target peak or cross-half score received orbit fits.

In the comparison fits I translated each offset to the D31 search center. Of 410 fields, 17 matched the full score, 10 also matched the RMS and one also matched the cross-half score. That peak, number 106, was 59.48″ from CF10. At its actual coordinates it gave 3.13″ RMS on this orbit family. These counts cover the CFHT test alone. The other nights vary in sensitivity.
