# The probable nova of 2007 in Pavo: files

`python3 numbers.py` works out the numbers of the entry again in about a second, without a network. `python3 numbers.py 2027-07-01` also prints the eclipses of that day, in UTC as seen from the Earth.

**About the predicted eclipses.** They use the published clock, middle of eclipse = BJD(TCB) 2457862.71868(58) + 0.144849117(31) × E, and turn it into UTC. That step agrees with the program library Astropy within about 4 seconds on four days of 2027. The error printed beside each time comes from the errors of the clock. It assumes that the period stays the same and that no leap second is added.

## Files

| File | What is in it |
|---|---|
| `gaia_passes.csv` | Gaia DR4, every pass from 2014 to 2019: star (`A` is the eclipsing one, `B` its neighbour, Gaia DR4 6647379746552422400), time (BJD, TCB), G magnitude, error. From our first study |
| `asas3.csv` | ASAS-3, all 768 pictures from 2001 to 2009: time (HJD), V magnitude in the smallest aperture, grade, field. An empty magnitude means that the picture exists and no star was measured there. From our first study |

## Not recalculated here

The place of the light against the 70 control stars, the ultraviolet and infrared places, TESS, the limits before the eruption and the comparison with other explanations. All of that comes from our study and is not attached.

## Pictures

- `nuv-2008.webp`, `nuv-2010.webp`: NASA's GALEX, near ultraviolet, 1 May 2008 and 30 August 2010, through MAST. Cutouts of 41 by 41 pixels of 1.5 arcseconds, enlarged, both on the same scale of brightness. On the first one every star is stretched, because the place lay near the edge of the picture. The exposures differ (124 and 1,648 seconds), so the first one is grainier.
- `light-curve.webp`: our own figure.

## Credits

ASAS-3: G. Pojmański and the ASAS team, Warsaw University Observatory. Gaia: ESA/Gaia/DPAC. GALEX, TESS, WISE and Swift: NASA. AKARI: JAXA. Siding Spring Survey: Catalina Surveys. SMEI: UCSD. This work has made use of data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium, and of the SIMBAD database and the VizieR service, CDS, Strasbourg, France.

Our text and tables: CC BY 4.0. Program: Apache 2.0.
