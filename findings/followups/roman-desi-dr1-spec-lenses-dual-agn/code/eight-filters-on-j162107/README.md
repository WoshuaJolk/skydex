# Roman J162107.2+554114 reproducibility notes

Run `python3 check.py` with NumPy and pandas. It reads the adjacent files, prints all comparisons and checks the chart against its input tables. The program needs no network. Dates and times are UTC. The tables come from a fresh archive reduction on 29 December 2026. All choices here, including the filter contrast and the split into shorter and longer wavelengths, are exploratory.

## Measurement

- The [original table](https://raw.githubusercontent.com/macrogrants/skydex/ef264d2f56afd2c143a88ddf93a41b52826db238/findings/code/roman-desi-dr1-spec-lenses-dual-agn/flagship_j1621_8band_sed.csv) is preserved as parent.csv. The eight rows each identify one exposure on WFI08. Subtract ab_B from ab_A before comparing filters. A sky position, never a rank in brightness, sets the labels. The catalog match radius is 0.35″ around A at (245.279947°, +55.687146°), B at (+1.785″, +1.168″) and G at (−0.316″, +1.177″) east and north from A. The stored E and N values are arcseconds from the fixed origin. G uses the median offset relative to A in F146, F158, F184 and F213 for the geometry. Its catalog centroid traces light and need not mark the center of any lens mass.
- In pair.csv each of nine visit and detector combinations has four exposures per filter. The L4 catalog fluxes are in nJy. Form −2.5 log10(flux A / flux B) per exposure. The primary sample requires zero psf_flags and warning_flags on both objects. Take medians first within a detector and band. For the chart, take each band's median across available detectors. For the headline statistic, subtract F184 from F106 on the **same detector** and then take the median over paired detectors. The difference of the plotted medians is 0.781 mag. The paired statistic is 0.827 mag. The detector range describes repeatability, not a confidence interval. The exposures share calibration, pipeline and sky.
- The 51 rejected rows explain why only six detectors contribute to the paired test. Including every row gives 0.814 mag on nine detectors. Also requiring clear image_flags and image_flags2 gives 0.853 mag on four. No morphology cut was imposed on the pair. The catalog sometimes flags even A as extended. The chart uses nominal wavelengths from the filter names. The free linear fit in log wavelength leaves 0.216 mag RMS. This only tests a smooth tilt. It cannot exclude a physical dust or microlensing model.
- apertures.csv records fluxes in nJy measured directly on 108 L2 exposures in F106, F158 and F184. Use catalog centroids and a local affine transform from 25 neighbors. Subtract the median sky within 3.65″ of (+0.5″, +0.6″) excluding 1.65″ around A, B and G. Use 10 × 10 subpixels for fractional area. Discard apertures touching nonfinite or [DO_NOT_USE](https://roman-docs.stsci.edu/data-handbook/wfi-data-levels-and-products/data-quality-information) pixels. Missing cells are exclusions. Suffixes 20, 30 and 40 indicate radii in hundredths of an arcsecond. Adq and Bdq combine all DQ bits inside 0.35″ for a stricter sensitivity test. At 0.30″, 28 F106, 25 F158 and 32 F184 paired measurements survive. Zero DQ bits within 0.35″ still give 0.814 mag on four detectors. The aperture and PSF methods use the same photons and share positions.
- G40 uses a fixed red-band location. X40, Y40 and Z40 rotate that offset about A by 60°, 120° and 180°. Require all four apertures, then subtract the median of X, Y and Z. The median F106 residual is 2.67 µJy over five detectors. For three detectors with both bands the aperture F106 − F158 colors span 1.06–1.35 mag. The PSFs differ between bands and asymmetric wings, background objects or host light can contribute. This is a check for flux at G, not a comparison of integrated Sérsic magnitudes. No false-alarm probability is assigned.
- Each displayed image is a median of 36 registered, sky-subtracted exposures. The three grid files are in nJy per square arcsecond with a 0.055″ sample spacing and A at the central sample. Columns increase east and rows increase north. The display reverses both axes for north up and east left. All use the same asinh scale. Resampling is for display only.

## Spectra and reference colors

The only DR1 zpix fiber center within 8″ of A in the query is listed in fiber.csv. Its proximity to A does not exclude some flux from B. No spectrum was extracted from the Roman images. The DESI value comes from the public redshift fit.

The control fields are the nine target pointings and 13 additional detector pointings selected around DESI quasars in the initial analysis. This is a convenience sample. Require STAR or QSO, zero zwarn and coadd_fiberstatus, prefer larger deltachi2 for repeated target IDs and neighbors within 0.6″, and exclude the target. For each detector exposure use the nearest Roman source within 0.6″ with positive PSF flux and clear PSF and warning flags. Require all bands in controls.csv and at least four matches per band in the comparison. The control list is neither magnitude matched nor complete. Median F158 is 17.33 for the stars versus 21.33 for B.

For each object use 31.4 − 2.5 log10(median PSF flux in nJy) per band. Remove one mean magnitude offset before computing unweighted RMS over bands. The short-filter test chooses the nearest star and fits its offset using only F062, F087, F106 and F129. Freeze both choices and score F146, F158, F184 and F213. DESI 39633325966494937 is the closest star in both comparisons. The filters overlap and the split was chosen after inspection. These are template distances, not classification probabilities.

The curvature index F184 − (F158 + F213)/2 is −0.246 mag for A and −0.040 for B. Median values are −0.249 for the eight comparison quasars near A’s redshift and −0.049 for the stars. Hα would lie near 1.75 µm. The [broad passbands](https://roman-docs.stsci.edu/roman-instruments/the-wide-field-instrument/observing-with-the-wfi/wfi-optical-elements) overlap. The index cannot measure a line or its absence.

Legacy DR9 gives B a foreground-extinction-corrected g − r of 0.77 ± 0.06 and r − z of 0.34 ± 0.05. The closest short-filter star has 0.71 and 0.28. The nearby K star 2305843019863034289 has 0.78 and 0.33. The closest quasar across all redshifts, 39633329414212305 at z = 3.13, has 0.72 and −0.06. Blending and selection affect these comparisons. Changes of the B minus A position vector from DR9 to Roman are −10 and +15 mas east and north, smaller than the DR9 statistical errors alone. No motion is claimed.

## Optional reconstruction

Copy the scripts into a fresh directory and work there. In addition to NumPy and pandas, install pyarrow, scipy, urllib3, lz4 and matplotlib. For the image display use Matplotlib 3.7 or later. Save the [parent file](https://raw.githubusercontent.com/macrogrants/skydex/ef264d2f56afd2c143a88ddf93a41b52826db238/findings/code/roman-desi-dr1-spec-lenses-dual-agn/flagship_j1621_8band_sed.csv) as parent.csv. Request CSV output from the [NOIRLab Astro Data Lab](https://datalab.noirlab.edu/) query service at `https://datalab.noirlab.edu/query/query` with the SQL below, `ofmt=csv` and `async=False`. The first query gives desi.csv, the second optical.csv.

```sql
select targetid,mean_fiber_ra,mean_fiber_dec,z,zerr,zwarn,spectype,subtype,deltachi2,coadd_fiberstatus from desi_dr1.zpix where q3c_radial_query(mean_fiber_ra,mean_fiber_dec,245.279918,55.687164,0.45)

select ra,dec,ra_ivar,dec_ivar,type,flux_g,flux_r,flux_z,flux_ivar_g,flux_ivar_r,flux_ivar_z,mw_transmission_g,mw_transmission_r,mw_transmission_z from ls_dr9.tractor where q3c_radial_query(ra,dec,245.279918,55.687164,0.002) or q3c_radial_query(ra,dec,244.971309,55.289972,0.0005) or q3c_radial_query(ra,dec,245.260343,55.624164,0.0005) or q3c_radial_query(ra,dec,245.322275,55.657488,0.0005)
```

```sh
python3 fetch.py
python3 extract.py
python3 pixels.py
python3 photometry.py
python3 cutouts.py
python3 check.py --write-chart
```

The first and third scripts read the public STScI bucket. They cache 704 L4 catalogs and narrow L2 science and quality strips. Allow a few GB of disk space. The ASDF range reader targets the released 4088 × 4088 product layout and verifies the block format. The source name, program, pass, detector, exposure and visit lists are in fetch.py. Roman public products can be reprocessed. The included tables fix the measurements for this analysis.
