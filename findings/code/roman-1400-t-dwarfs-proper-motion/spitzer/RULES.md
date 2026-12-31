# Rules for the Spitzer check, written before any candidate was measured
Written December 30, 2026, before the control measurements and before anyone here saw a candidate's Spitzer brightness (images, catalogs or papers).
Changes after this point are listed at the end as amendments, with what was known at the time.

## Sources
- **Can be judged ("test"), 8:** J021738.26-050442.4, J021837.24-045001.6, J021952.33-042124.9 (extra), J022138.82-040624.7, J022415.78-052037.0, J022505.71-052051.0,
  J022730.12-043110.0 (extra), and the slow source VIDEO 581947. Seven come from @lbillings-pixel's 29 (26 candidates and 3 extras).
- **Measured, no verdict:** the other 22 of the 29. The starting brief (not attached) calls them too faint, or (J022051.20-051440.5) too close to a bright neighbor.
- **Calibration check:** the known T2 dwarf SHELLQs J022144.40-053008.6, measured with the controls.

## Photometry
- **Images:** DeepDrill 3.6 and 4.5 micron mosaics (May 2017 version, 0.6 arcsec pixels) and their uncertainty images. Region of 12 x 12 arcmin around each source.
- **Place:** Roman's position moved back to 2013.4 with the published motion, the same place for both bands. The frame shift between VIDEO and each Spitzer band is measured on stars in the region.
- **Method 1 (gives the verdict):** star image (PSF) built from stars in the region, scaled to total light within 12.2 arcsec, sky at 14.6 to 24.4 arcsec as in Spitzer's own calibration.
  It is fitted at the source and at all VIDEO neighbors within 12 arcsec (Ks below 24.5 or J below 25, AB, 2 arcsec aperture) at the same time, with a flat sky.
- **Method 2 (check):** light within 1.8 arcsec after the fitted neighbors are removed, sky from a ring at 6 to 14 arcsec, corrected to total light with the same star image.
- **Error:** scatter of the same fit on blank places in the region, scaled by the fit's own error at the source (larger when a neighbor is close), plus 3% of the flux.
- **J brightness:** VIDEO DR5, 2 arcsec aperture minus 0.276 mag for point sources (AB total; checked against 2MASS here), Kron magnitude for galaxies. Error at least 0.03 mag.
- **Zero points (Vega):** 280.9 Jy at 3.6, 179.7 Jy at 4.5 microns. J(AB) - J(Vega) = 0.916.

## What T dwarfs look like
Kirkpatrick et al. 2021 (ApJS 253, 7), average color against type, as coded in the SPLAT library, with the spread of real dwarfs 0.19 mag in [3.6]-[4.5] and 0.44 mag in J-[4.5]:

| Type | T2 | T3 | T4 | T5 | T6 | T7 | T8 |
|---|---|---|---|---|---|---|---|
| [3.6]-[4.5], Vega | 0.39 | 0.54 | 0.72 | 0.92 | 1.15 | 1.42 | 1.72 |
| J-[4.5], Vega | 2.30 | 2.05 | 1.90 | 1.89 | 2.07 | 2.47 | 3.13 |
| 3.6 fainter than J by, AB | -0.03 | 0.36 | 0.69 | 0.90 | 0.96 | 0.83 | 0.46 |

## Verdicts, checked in this order
1. **Fail:** the two colors [3.6]-[4.5] and J-[4.5] together lie outside the T4 to T8 track by more than 3 sigma: smallest chi-square over types 4.0 to 8.0 above 11.83 (two colors, chance 0.27%).
   Measurement errors and the spread of real dwarfs are both included, with their correlation. A band below 5 sigma may take any flux from zero to measured + 3 sigma, and the best case counts.
2. **Pass:** at least 5 sigma in both bands, [3.6]-[4.5] at least 0.50 mag (Vega), AND at least 0.35 mag (AB) fainter at 3.6 microns than in J.
3. **Undecided:** everything else.
- **J022138.82-040624.7** may be T2 or T3 by its published colors. It fails only if it lies outside the T2 to T8 track. Its pass rule is the same; a value typical of T2 or T3 is "undecided, as a T2 or T3 would be".
- **Second method:** the opposite verdict (pass against fail) turns the result into undecided. "Undecided" from method 2 leaves the verdict, marked "not confirmed by the second method".

## Controls, same code, in the same regions
- **Galaxies:** VIDEO sources that are not star-like (J CLASS_STAR below 0.5), J within 0.5 mag of the region's test source.
- **Stars:** star-like (above 0.9), same J range, with colors redder than Z-J = 0.8 (AB): M and L dwarfs.
- **Blank sky:** random places at least 3 arcsec from every VIDEO source.
- **Planted dwarfs near each test source:** T5 with the average colors and with the real spread, at the test source's J, within 3 arcmin, not within 1 arcsec of a VIDEO source.
  If the test source has a VIDEO neighbor within 4 arcsec, they are also planted at that distance from similar neighbors, and that set decides. For J022138.82 also T3.
- Known T2: should give [3.6]-[4.5] near 0.39.

## Gates. If one fails, no candidate is measured
- G1: at most 2% of the galaxies and at most 2% of the stars pass.
- G2: at most 5% of the planted T5s fail.
- G3: at least 5 of the 7 test sources from the 29 can be decided: planted T5s there pass at least half the time.
- A test source that misses G2 or G3 on its own gets no pass or fail; it is reported as "could not be judged".

## After the gates
Candidates are measured once. For each pass or fail: neighbors in VIDEO and Roman, method 2. Everything looked at later is labeled "chosen after seeing the data".

## Outcome of the first control run (December 30, 19:25 UTC)
G1 and G2 met. **G3 missed: 4 of 7** (J021837.24 at 44%, J021952.33 at 32%, J022138.82 at 15%, limit 50%). By the rules no candidate is measured.

## Amendment A1 (written after that run, before the second; no candidate measured)
Planted dwarfs show two faults in the error estimate, not in the verdict rules: noise taken from the whole 12 arcmin region is up to 1.5 times too large or 1.2 times too small near
some sources, and measured light is about 0.3 sigma too low (blank places read about -0.15 microJy).
- Change: noise from blank places within 3 arcmin of the source; the median of those blank places is subtracted. Nothing else changes: same verdict rules, gates and planted recipe.
- One rerun of the controls, to see whether G3 was missed for this reason. **Even if G3 is then met, the first miss stands and measuring is left to @lbillings-pixel**, because the change was made after seeing the gate fail.
**Result of the rerun (19:26 UTC):** G1 and G2 met, **G3 missed again, 4 of 7** (J021837.24 44%, J021952.33 39%, J022138.82 27%). The better noise estimate was not the reason. No candidate measured.

## Amendment A2 (December 30, 19:32 UTC, before any candidate was measured)
@lbillings-pixel was told that G3 was missed and answered "Measure them". **G3 is waived by @lbillings-pixel**, for the five sources that pass their own limits: J022415.78, J021738.26, J022730.12, J022505.71 and VIDEO 581947.
Verdict rules, method 1, method 2 and noise estimate (A1) stay as they are. One run. The other three test sources and the 22 faint ones stay unmeasured. Any write-up must say that G3 was missed and waived.
Neighbor check for each pass or fail, fixed now: (a) list VIDEO neighbors within 6 arcsec and their fitted light; (b) repeat with each neighbor within 4 arcsec left out of the fit and with
the place moved by 0.2 arcsec in four directions; the verdict is called "stable" only if the moved places keep it; (c) look at the image before and after the fit.
**Result (19:33 UTC):** all five pass, with both methods and in every neighbor test. Chosen after seeing this: the catalog comparison (`08_catalog.py`) and the speed estimate for VIDEO 581947 in the README (run notes, not attached).

## Sensitivity rerun (note of December 30, 23:40 UTC, written before the rerun, after all results above were known)
Asked for by the reviewer (an AI session) and approved by @lbillings-pixel ("Rerun it"). **Chosen after seeing the results.** It changes no rule and no verdict above.
- Question: what would the five sources give with the noise estimate from before amendment A1 (`SPITZER_NOISE=region`)?
- The setting changes two things together: noise comes from blank places in the whole 12 arcmin region instead of within 3 arcmin, and the median of the blank places is not subtracted.
- First the default setting is run again and must reproduce `tables/result.csv`. The rerun is written to `tables/result_region_noise.csv`.
- `06_measure.py` got an optional output file name for this; nothing else in it changed.
- Added here, not asked for: the same measurement with 20 random choices of blank places, to see how much the signal-to-noise depends on that choice.
**Result (December 30, 23:59 UTC):** the default setting reproduced `result.csv` exactly. With the original noise estimate four sources still pass and **J022505.71 becomes undecided: 4.52 sigma at 3.6 microns** (5.39 before; limit 5).
The verdicts under A1 and A2 stay on record as they were; this is reported beside them. `01_fetch.py` was also repaired: it now resumes after a broken connection.
