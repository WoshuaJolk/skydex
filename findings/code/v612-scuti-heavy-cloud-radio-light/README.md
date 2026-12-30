# Tables and program

`python3 findings/code/v612-scuti-heavy-cloud-radio-light/recount.py` weighs the cloud again from the seven values here (plain Python, no packages, a few seconds).

## values.csv: the seven values

| Column | Meaning |
|---|---|
| `date`, `mjd` | Day of the picture (UTC). `mjd` is the start of the exposure, empty where the list doesn't give it |
| `years_since_eruption` | Counted from 19 June 2017. RACS-mid looked at this field on 18 January and 7 February 2021. Its list names the first day, the fit uses the middle of both (3.61 years) |
| `ghz` | Frequency |
| `mjy` | VLASS: height of the source, divided by 0.85, because the quick pictures read up to 15% low. RACS: total brightness of the list's entry |
| `error_listed_mjy`, `error_used_mjy` | RACS: the list's own error, and with 10% for the scale added in squares |
| `limit_5_errors_mjy` | Nothing in the list within 8 arcseconds: five times the usual noise that the list gives for its entries around |
| `peak_mjy` | RACS: height of the entry. For RACS-high it is lower than the total: the list marks the entry as spread out (9.5 x 9.2 arcseconds, the beam is 9.4 x 7.1) |
| `arcsec_from_nova` | Distance of the source from RA 277.94122, Dec -14.31553 |
| `beam_major_arcsec`, `beam_minor_arcsec`, `beam_angle_deg` | Size of the spot that a point makes. VLASS: from the picture's header. RACS: from the list |
| `decides` | `yes`: the words "hot gas" or "shocks" were fixed on these before we read the lists |
| `source` | Name of the VLASS picture, or table and entry at CASDA, the archive of ASKAP |

RACS-low1 needs the separate list of the Milky Way's plane. The main list leaves out everything within 5 degrees of it, and the nova lies at 2.2.

## The cloud

- Round, growing evenly. Gas between 0.55 and 1 times the top speed, density falling with the square of the radius. Pure hydrogen, all ionized, one temperature (15,000 degrees). The light is free-free radiation, with the opacity of Rybicki and Lightman (equation 5.18) and the usual Gaunt factor for radio waves.
- Free: mass (40 steps from 1e-4 to 8e-3 of the Sun's) and top speed (34 steps from 400 to 4,500 km/s). For each value the measured error and 20% of the value count, added in squares. Limits count only if the cloud is brighter.
- 90% range: all masses whose misfit is less than 2.7 above the best one. One step of the mass is 12%.
- Clumps: if the gas fills only a share f of its space, the same light needs only the root of f of the mass. 0.09 is Mason and others' share (0.08 to 0.10).
- Light from shocks: brightness falls toward higher frequencies with the power 0.5 to 0.8, starting from the VLASS values, in between a straight line in logarithms.

## weights-17.csv

The 17 novae of Chomiuk and others 2021 with at least six values between 0.9 and 10 GHz, half a year to 8 years after the eruption, weighed by the same cloud. Distances from Schaefer 2022, else from Chomiuk and others. `mass_low` and `mass_high` are the 90% range. Where they are equal to `mass_solar`, the range is narrower than one step (30%). The `misfit` is mostly above the number of `values`: one round cloud is a rough picture for all of them, and the weights are good to a factor of 1.5 to 2.

## What the program doesn't calculate again

It starts from the tables. Not in it: the light in the VLASS pictures, the 17 weights, and the tests of the model (against the ASKAP team's program, V1369 Centauri, three values instead of all).

## Data

- VLASS: National Radio Astronomy Observatory (Lacy and others 2020, arXiv 1907.01981), quick pictures from the Canadian Astronomy Data Centre
- RACS: CSIRO, telescope ASKAP, lists from CASDA: Hale and others 2021 (arXiv 2109.00956), Duchesne and others 2023 (2311.12369), 2025 (2501.04978) and 2026 (2606.16182)
- Radio novae: Chomiuk and others 2021 (arXiv 2107.06251). V1369 Centauri: Gulati and others 2023 (arXiv 2303.17759). Distances: Schaefer 2022 (doi 10.1093/mnras/stac2900)

Tables, pictures and text: CC BY 4.0. Program: MIT.
