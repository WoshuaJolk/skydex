# Gaia DR4 2059892158021156992: files

`check_numbers.py` rebuilds the quoted numbers from the tables here in a few seconds: `uv run --with numpy,pandas python check_numbers.py`. The other scripts need public images, which are not attached; each script says how to fetch them.

| File | What it is |
|---|---|
| `gaia_visits.csv` | Gaia DR4 epoch photometry of the star. Kept: visits with 3 or more CCDs and no quality flag on them. Days count from 2010-01-01 (Gaia's barycentric time) |
| `gaia_field_changes.csv` | The same changes for 605 comparison stars within 0.35 degrees, G 16.2 to 17.0 and BP-RP 1.0 to 1.6 |
| `panstarrs_nights.csv` | Pan-STARRS1 DR2, 2009 to 2014: offset of each night from the star's median, against 48 to 78 stars of like brightness |
| `infrared_visits.csv` | Light added at the star on each half-year visit of WISE, from single exposures, in Vega nanomaggies (magnitude = 22.5 - 2.5 log10). Columns a, b, c, d: see below |
| `infrared_yearly.csv`, `infrared_stamps.csv` | The same from the yearly unWISE images, and the difference images themselves |
| `untimely_passes.csv` | Brightness of the star in the unTimely catalogue, one row per pass; the field's median change is taken out |
| `spitzer_stars.csv` | Stars around it in the Spitzer GLIMPSE360 Archive, used for the flux scale |
| `exposures.csv` | The 505 WISE exposures used for column a |
| `infrared_yearly.py`, `infrared_visits.py`, `fetch_exposures.py`, `make_figure.py` | Yearly images; single exposures (column a); their download; the figure |

## Several measurements of the same light
Column a was made by an AI agent that was asked what the star did, without being given our numbers. Column b was made by a second agent that was asked to refute the claim. Columns c and d (matched filter and aperture) are our first reduction; its quiet visits scatter by 150 to 190 units, those of a and b by 46 and 75. All use the same exposures but separate programs. The page gives ranges. Not used, because the flux scale of the visit failed: W2 in columns b, c and d in October 2018, 2022 and 2023.

| 3.4 micron, part of the peak | a | b | c | d |
|---|---|---|---|---|
| May 2017 | 0.34 | 0.26 | 0.46 | 0.24 |
| October 2017 | 0.66 | 0.64 | 0.81 | 0.77 |
| 2021 | 0.66 | 0.64 | 0.90 | 0.73 |
| 2023 | 0.33 | 0.41 | 0.63 | 0.45 |
| May 2024, in sigma | 2.3 | 2.9 | 6.3 (3.2 by the scatter of its quiet visits) | 1.1 |

## The normal brightness of the star in the infrared
A star of W1 8.7 lies 20 arcsec away, and its halo makes the normal level uncertain in WISE. The page uses Spitzer: [3.6] = 14.447 +- 0.053 and [4.5] = 14.500 +- 0.054 (GLIMPSE360 Archive, SSTGLMA G072.9454+02.7346, observed between June 2010 and January 2012). That row carries the flag for "wing of a saturated star". WISE itself gives a fainter normal level, about 14.8 in both bands, and with it the rise would be 0.65 to 0.75 mag at 3.4 micron and 0.75 to 0.95 mag at 4.6 micron.

## Control for the bright neighbours
On the yearly images the same measurement was repeated at 29 places as far from the two bright neighbours (20.2 and 29.0 arcsec) as the star is, at other angles. At 3.4 micron they give -109 to +246 units in 2018 and 2019, against +975 and +1013 at the star. In the unTimely catalogue the neighbour 20 arcsec away is constant within 2%. The neighbour 29 arcsec away is a known variable star (HAT 199-48695).

## Further checks, not used as evidence
- Colour of the added light: W1-W2 comes out between 0.3 and 0.8 mag, depending on the year and the reduction. That does not separate ionised gas from hot dust.
- H-alpha: an index from Gaia's low-resolution spectra rose by 3.2 times the scatter of 25 hot field stars. Our limit, set beforehand, was 4.
- Pan-STARRS: no offset over 0.03 mag in g, r, i and z on 19 nights from 2009 to 2014, so no earlier dip on those dates.
- After the dip RP is 0.02 mag brighter and BP 0.02 mag fainter than before; 34 and 63 of about 600 comparison stars change as much.
- ZTF (public light curves, Bellm et al. 2019, through the SNAD mirror): in spring 2018 the star was 0.04 mag fainter in g and r than in 2019; from 2021 on it was 0.03 mag brighter in g and 0.02 mag brighter in r than in 2019. None of 61 comparison stars in g and at most 1 of 134 in r changed as much. So 'back to normal' holds for Gaia G in 2019; afterwards the star became slightly brighter.

## Kind of star
Gaia DR4 (automatic): type B, 11,980 K, log g 3.95, A_V 3.2, about 5 kpc. Parallax 0.150 +- 0.033 mas.

## Earlier listings
Chen et al. (2020, ApJS 249, 18, table 3) list ZTFJ200355.81+362339.1 as a suspected variable with formal periods of 0.4996 days in g (close to half a day) and 934.5 days in r, and no description. The long one may reflect the end of the dip. Gaia DR4 flags the star as variable without a class. ZTF has sent four weak alerts for it (ZTF20acabuhn; 2020-09-18, and May to July 2025; g about 20 in the difference images, real-bogus scores 0.33 to 0.51).
