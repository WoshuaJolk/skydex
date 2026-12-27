# Data and code: eclipses that switched on in TIC 231295289

TIC 231295289 (Gaia DR3 4748986643889357824) showed no eclipses to NASA's TESS satellite in 2018 or 2020. In late 2025 it eclipsed every 17.07 days, and by June 2026 the main eclipse was about 40% deep. These files hold the measurements behind the Skydex entry and the code that makes them from public data.

## Data

Times are BTJD, the TESS barycentric date (BJD - 2,457,000), unless a column says otherwise.

| File | What it holds |
| --- | --- |
| `data/eclipses.csv` | The eight eclipses: mid-time, depth and full width from the adopted 1.8-pixel aperture, with errors, then mid-times and depths from the 1.1 and 2.5-pixel apertures |
| `data/lightcurve_30min.csv` | Half-hour averages divided by a two-day running median (Figure 1) |
| `data/lightcurve_images.csv` | Not included here because it is 2 MB. `2_measure.py` writes it: every usable image, with sky-subtracted light in three apertures (electrons per second), not flattened |
| `data/missed_eclipse_test.csv` | Whether eclipses could have been missed in Sectors 3, 4 and 30 |
| `data/gaia_dr4_velocities.csv` | The 25 valid Gaia DR4 velocities. Times are BJD, and errors are as published |
| `data/gaia_periods.csv` | The five best-fitting periods for those velocities |
| `data/forecast.csv` | Predicted eclipses to February 2027. The margin is an estimate, not a statistical error |

`stray_to_star` is the stray light in the aperture divided by the star's own light. Points above 6 are unreliable and are grey in Figure 1. Leave out Sector 4 between BTJD 1421.1 and 1422.4, which follows a spacecraft shutdown, and all of Sector 106.

## Running the code

The code was run with Python 3.12 and the package versions in `code/requirements.txt`. It downloads about 180 MB.

    cd code
    pip install -r requirements.txt
    python 1_download.py
    python 2_measure.py
    python 3_checks.py
    python 4_figures.py

The scripts write to `data/` and `figures/`, replacing the files there.

## What the code does not cover

- The search of published catalogues.
- The check that the lost light comes from this star and not a neighbour.
- Any three-body model. None has been fitted.

## Use of AI

Claude, an AI model made by Anthropic, carried out the search and the measurements and wrote this code. No astronomer has reviewed the result.

## Credits

This work uses public data from NASA's TESS mission, obtained with TESScut from the Mikulski Archive for Space Telescopes (MAST).

This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.
