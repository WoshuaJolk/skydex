# A moving point in Gaia DR4 that matches Spektr-RG, 16 September 2019

`measure.py` runs offline in a few seconds:

    uv run --with numpy,scipy python measure.py

It prints and writes (`numbers.json`) the distance, the offset from the orbit, the predicted speed, the measured speed, the count of other passes and the chance of an accidental match. It also writes `residuals.csv`, which the figure uses.

| File | Content |
|---|---|
| `windows.csv` | Readout samples of the star Gaia DR4 6026563935010959232 in detectors AF2 to AF8 (AF9 where that row has one), for the crossing of 16 September 2019 (118823292496298812) and five others |
| `sky_mapper.csv` | Sky mapper images (20 by 3 samples) of the same crossings |
| `passes.csv` | 97 predicted passes over the place, 2014 to 2019: share of neighbouring stars recorded, distance of the nearest detection. 99 means nothing was recorded nearby |
| `controls.csv` | The same search for a moving source in other crossings of this star and four neighbours |
| `one_time_detections.csv` | The detection and 25 others like it on the same pass, in a field of 9.7 by 9.7 arcmin: G 18 to 20.65, no DR4 star within 0.6 arcsec, seen on none of the 12 to 14 other passes checked. Last column: how many of the field's 20,535 detections lie within 4.2 arcsec |
| `geometry.json` | Place and velocity of Spektr-RG and Gaia at the crossing, and the detection |
| `numbers.json`, `residuals.csv` | Output of `measure.py` |
| `orbit_fit.py` | How the Spektr-RG orbit was made. Needs three files from Project Pluto, the Minor Planet Center and JPL, named in the script |
| `make_figure.py` | Draws the figure |

How the speed is measured: the sky mapper sees the second source 1.475 arcsec after the star. The star's own readout windows are 0.7 arcsec long, so a still source at that place never enters them. In detector AF8, 39.1 seconds later, extra light sits 0.21 arcsec after the star. The star and its known faint neighbour are modelled with one shape shared by all seven detectors. Each detector gets its own background and brightness.

A moving source with 0.22 of the star's light improves the fit by 51 in chi-square. Nearly all of this comes from AF8. AF7 gives only a weak hint. Three other fits of the same data gave speeds of 32.3 to 32.7 mas/s. The error of 0.4 mas/s takes 10 mas for the place in AF8 and 12 mas for the place in the sky mapper image. The 12 mas comes from a separate fit of that image, which is not in this folder. The onboard detection times alone scatter by about 30 mas for pairs like this, which would give 0.8 mas/s.

How the chance is estimated: 0.7% of the places where Gaia detected something on this pass have one of the 25 other one-time detections within 4.2 arcsec. For six passes that is about 4%. This is an upper bound, because the other five fell on emptier sky. In 2 of 179 other crossings the search for a moving source finds one as strong and of like light by accident, at any speed from 28 to 36 mas/s. The product is 0.0005, or about 1 in 2,000. It assumes that the two accidents are independent. With only 2 cases the second share is uncertain: its 95% upper limit is 3.5%.

Sources: Gaia DR4 onboard detections, epoch images and source list (ESA/Gaia/DPAC). Ground positions: Bill Gray, Project Pluto (not redistributed). JPL DE440s (Park et al. 2021).
