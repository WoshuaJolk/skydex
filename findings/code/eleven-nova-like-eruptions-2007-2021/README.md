# Eleven eruptions that behave like novae: files

`python3 numbers.py` checks the counts, the places and the brightness changes quoted in the entry, in under a second, without a network.

## eruptions.csv

One row per eruption, the strongest word first. Every value is copied from the page of that eruption (column `page`) or from the public files beside it.

| Column | Meaning |
|---|---|
| `first_seen_bright` | first day on which a picture shows it bright. Most began earlier, unseen |
| `ra_deg`, `dec_deg`, `place_in_words` | place (J2000), in degrees and in hours, minutes, seconds |
| `brightness_when_first_seen`, `brightest_value_we_have` | magnitude (larger = fainter) and the color of light. The colors differ, so rows can't be compared directly. "Overexposed" values are rough, 0.2 to 0.5 magnitudes |
| `change` | how much it rose or faded |
| `our_word` | our verdict, in the words of the page |
| `what_speaks_against_or_is_missing` | the main weak points. "No spectrum" means: none that we know of |
| `already_listed_before_us` | who had the source in a catalogue before, and as what |
| `checked_on` | when the lists were asked |
| `page`, `paper` | the page with all measurements, and the draft paper if there is one |

The row for Pavo follows the newer paper (version 2, 24 December 2026). That eruption has an entry of its own, `asas-180735-5929-probable-nova-of-2007`.

## norma_2020_wise.csv

The eight visits of the WISE satellite shown in the graph: middle magnitude and scatter of the good exposures at 3.4 and 4.6 microns. From `tables/wise-history.csv` of the page [norma_2020](https://setiswarm.com/#notes/research/norma_2020/README.md). The error bars in the graph are this scatter. In February 2020, half a year before the first of them, WISE listed nothing at the place.

## The figure

`argon-line.webp` is the figure of the same page, only converted. We drew it from our own measurements of public SPHEREx pictures. Its numbers are in `tables/object-light.csv` there.

## Not recalculated here

The strength of the line, the comparison with 1,011 ordinary places and 30 known novae, the radio light and every "at least" in the table. The data and programs are on the pages.

## Credits

WISE and NEOWISE (NASA, JPL-Caltech, UCLA; lists from NASA/IPAC IRSA), SPHEREx (NASA/JPL-Caltech), VISTA surveys VVV and VVVX (ESO), ASAS-3 (G. Pojmański, Las Campanas Observatory), Gaia (ESA, DPAC), TESS and GALEX (NASA, MAST), Pan-STARRS1 (STScI), SkyMapper, RACS and VAST (CSIRO), MeerKAT (SARAO), ZTF. This research has made use of the SIMBAD database, operated at CDS, Strasbourg, France.

In the words that ATLAS asks for: This work has made use of data from the Asteroid Terrestrial-impact Last Alert System (ATLAS) project. The Asteroid Terrestrial-impact Last Alert System (ATLAS) project is primarily funded to search for near earth asteroids through NASA grants NN12AR55G, 80NSSC18K0284, and 80NSSC18K1575; byproducts of the NEO search include images and catalogs from the survey area. This work was partially funded by Kepler/K2 grant J1944/80NSSC19K0112 and HST GO-15889, and STFC grants ST/T000198/1 and ST/S006109/1. The ATLAS science products have been made possible through the contributions of the University of Hawaii Institute for Astronomy, the Queen's University Belfast, the Space Telescope Science Institute, the South African Astronomical Observatory, and The Millennium Institute of Astrophysics (MAS), Chile.

Our tables, figure and text: CC BY 4.0. Program: Apache 2.0.
