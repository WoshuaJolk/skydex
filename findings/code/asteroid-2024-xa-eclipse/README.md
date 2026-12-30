# Earth's shadow and asteroid 2024 XA

This is an orbital reconstruction. No measurement of an eclipse light curve is claimed. All data come from public NASA/JPL and ESA services.

## Replay

Use Python 3.11 or 3.12, NumPy, pandas 2.2+, SciPy, Astropy, requests, Matplotlib and Pillow. For the orbital integrations use rebound 4.5.0 and jplephem. Run inside a scratch copy of this directory.

```sh
python verify.py
python figures.py
python fetch.py
python propagate.py
```

The first two commands use only included products. The verifier reads vectors0.json through vectors4.json (the Horizons target header and all geometric samples for 43 cases), computes contact conditions again and compares duration, margin and radius tests. The last two fetch the DE440s kernel and catalogs and replay the orbit sensitivity test. Existing sol0.json to sol3.json supply the four frozen JPL covariance solutions. Check hashes in sources.json before updating. A change to live orbital solutions can be meaningful. Versions, platform and eigenvector signs can also change individual random draws. ERFA warnings for future UTC dates reflect uncertain leap seconds.

To rerun the original preselection separately, start with screen-input.csv and the kernel. Run the following commands in a fresh copy. To update the 2,124 inputs from the latest large catalogs instead, run catalog.py after fetch.py first. That changes row identifiers. Do not mix versions or cache directories.

```sh
python scout.py
python refine.py
python eclipse.py
python tests.py
```

## Selection and time scales

The [JPL close approach API](https://ssd-api.jpl.nasa.gov/doc/cad.html) queries cover 1990–29 December 2026 within 0.003 au of Earth (1,844 encounters) and 30 December 2026–1 January 2050 within 0.012 au (280). Link the 2,124 encounters by designation to the 43,750-object NEO elements query. Each row in screen-input.csv gives the matching osculating elements and encounter information, JDs in TDB, angles in degrees, distances in au, speeds in km/s and dt in days. The two samples have different distance cuts. Never use their ratio as a frequency estimate.

scout.py uses REBOUND with the Sun, planets and Moon from DE440s for a fast approximate search around each encounter. Distances off the shadow axis and along it appear as off and proj in km in scan.csv. Minimize off − 0.00466 proj behind Earth with a penalty for being sunward. Retain 6,000 < proj < 1,500,000 km and off + 0.00466 proj < 8,500 km. Keep the known 2012 XE54 case for comparison. The integration neglects relativistic and nongravitational forces. It can miss eclipses. This stage only nominates cases for Horizons.

refine.py queries [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/) for geocentric geometric states every two minutes for six hours around each nominee. eclipse.py interpolates those states with a cubic Hermite spline. Astropy supplies the Earth and Sun barycentric velocities. We correct for first-order light travel from each body to the asteroid and solve for tangencies between the apparent disks. The angular separation plus solar radius must be smaller than the terrestrial angular radius for totality. Radii are 695,700 km and 6,371 km. polar_s uses 6,356.75 km for Earth, plus50_s uses 6,421 km. margin is the signed angular clearance times range in km near deepest eclipse. Positive is inside. UTC times describe events at the asteroid. Future rows have large ephemeris uncertainty and are unsuitable for scheduling.

For four historical examples we drew 512 Gaussian samples from each JPL orbital covariance near its encounter. propagate.py integrates the test particles separately from the preselection. It brackets contacts at 20 s intervals and interpolates linearly. draw 0 is the nominal solution. The intervals quantify orbit sensitivity within this model. They omit interpolation and force model bias, atmosphere, refraction, scattered or reflected light, irregular shape and rotation. Both calculations depend on the same JPL orbit information.

tests.py extracts optical epochs in the [ESA NEOCC](https://neo.ssa.esa.int/) RWO files within one day of each modeled deepest approach to shadow center. The observation table preserves reported magnitudes as strings and station codes where supplied. These are observer timestamps, with no correction for subsecond asteroid-to-site light travel for XA. uncertainty.csv provides additional formal Horizons sky ellipses one hour before, at and after the modeled minimum. Neither an astrometric timestamp nor a missing report measures the light during totality.
