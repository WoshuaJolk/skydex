# Timing a star behind Apophis

These are screening calculations, not directions to observing stations. The location and UTC in seeds.csv belong together and represent a point on a coarse shadow track. The camera experiment assumes the array has subsequently been centered on an updated track. None of the probabilities incorporates the bias from taking a coarse sample as a location.

Use Python 3.11 or 3.12 with NumPy, pandas 2.2+, Astropy, pyerfa, SciPy, requests, Matplotlib and Pillow. Run in this directory in a scratch copy.

```sh
python verify.py
python spacings.py
python metrics.py
python fetch_inputs.py
python figures.py
python sample.py
python geofig.py
python summarize.py
python replay.py
mv seeds.csv frozen-seeds.csv
python astro.py
python verify.py
```

The first three commands work offline. The first reprojects all three Horizons epochs for each of 60 cases from observer.json in an empty temporary directory. The remaining commands rebuild the sample and tables. To request fresh ephemerides instead, omit replay.py and start without histobs. Changes to the orbit or available data can change the sample. Current leap-second assumptions affect 2029 UTC. ERFA may issue future-year warnings.

## Selection

The [ESA Hipparcos catalog via NASA HEASARC](https://heasarc.gsfc.nasa.gov/W3Browse/all/hipparcos.html) supplies 61,728 stars at V ≤ 8.5. We use 61,701 with positions, proper motions and parallaxes. Advance from J1991.25 with linear proper motion. For the screen, include annual parallax at mid-interval with negligible parallax substituted for nonpositive values. See sources.json for exact queries, the hashes for our run and Natural Earth 1:50m public-domain country data.

Interpolate the [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/) geocentric astrometric position and magnitude every two seconds over two days starting at 00:00 UTC on 13 April 2029. A widened search cone around one-minute positions selects candidate stars. Intersect the parallel shadow axis with a 6,371 km sphere. Include rotation in projected speed. The central duration is width divided by speed. For full loss of the star, the change in unresolved magnitude is 2.5 log10(1 + 10 raised to 0.4 times the asteroid minus star magnitude difference). Initially correct only the range term. Changing assumed asteroid brightness by one magnitude changes the 756 shortlist to 408 or 1,289.

The broad sample requires star altitude >20°, solar altitude <−12°, drop ≥0.1 mag and duration ≥20 ms at the same instant. Keep every fifth passing two-second point, convert to geodetic longitude and latitude using ERFA c2t06a (UT1≈UTC, zero polar motion, TT−UTC 69.184 s) and identify land using country polygons at coordinates rounded to 0.01°. The strict screen uses >30°, <−18°, ≥0.2 mag and ≥30 ms. The three paths are illustrative. Land classification ignores roads, islands below map resolution, clouds, terrain and safety.

## Rechecking the selected cases

Take the highest elevation strict land sample per HIP. Query Horizons for an observer at zero height at the sampled time and ±0.5 s. Recompute parallax for the star. Project position and speed onto its tangent plane. At this step use the topocentric apparent magnitude. The solar elevation comes from the screen. offset_m is the absolute cross-track residual. It exceeds 170 m for 56 of the 60 seeds. The coarse points are unsuitable as observing sites.

Project the one-third scale of the JPL 3σ error ellipse onto the direction perpendicular to the motion (Theta measured from increasing RA toward increasing Dec). Treat the shift as common to all nine cameras and Gaussian. For diameter D in m, speed v in km/s and duration T in ms, the usable half-width is sqrt(max(0, D² − (vT)²))/2. Integrate the Gaussian over intervals where the required number of stations is within this distance. spacings.csv reports the median and mean probabilities across 60 stars for three diameters, two thresholds and 63 projected spacings. The grid winner is descriptive. Ground spacings require a local projection and refreshed prediction.

This exercise excludes uncertainty in the stellar position, duplicity, finite disk, shape and spin, diffraction, saturation, exposure time, dead time, atmosphere and local deployment. No actual capture probability or safe position is inferred. Review with current IOTA, Occult Watcher and mission ephemerides before planning.
