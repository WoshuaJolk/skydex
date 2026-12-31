# J1209+6924: data behind the page

Run `python3 verify.py` (needs numpy) to recompute the quoted numbers.

## spectrum_exposures.csv
The four Euclid DR1 red-grism spectra, one row per native 13.4 Å pixel.

- `velocity_kms`: relative to He I* 10830 (10833.3 Å in vacuum) at z = 0.471736.
- `flux_1e-16cgs`: flux density in 1e-16 erg/s/cm2/Å; `flux_err` is the pipeline error.
- `good`: 1 if mask bits 1 and 4 are clear and the pipeline quality is at least 0.8. The archive stores quality in half precision, so 0.7998 counts as 0.8.
- `flux_norm`: flux divided by a straight line fitted to rest 10200-10560 Å and 11060-11400 Å.

## spectrum_combined.csv
Inverse-variance averages on an 8 Å rest-frame grid for all four exposures and for each grism. Each exposure is first scaled by its median in rest 10200-10440 Å and 11060-11400 Å. Neighboring grid points are correlated because the grid is finer than the pixels.

## control_window.csv
Mean fractional deficit at observed 15720-15910 Å, against a straight line through the pixels 60-330 Å to either side.

- Object 0 is J1209+6924. All other objects are controls with H < 18.5, a deficit error below 5%, and no strong line within 400 Å of the window. They are numbered, not named.
- `neighbour_clean`: 1 if no catalogued neighbor above 25% of the target flux can overlap rest 10150-11450 Å. The page counts all controls, clean or not.
- Object 217 has an unphysical 194% deficit in its only usable exposure. It is kept in the counts.
