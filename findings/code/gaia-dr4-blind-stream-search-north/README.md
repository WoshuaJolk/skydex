# Blind search for star streams in Gaia DR4: files

`python3 recount.py` counts the numbers of the entry again from the tables below. It needs Python 3, nothing else, and takes less than a second. It ends with an error if a number doesn't fit.

`python demo.py` runs the whole search on three invented skies: an empty one, one with a thin stream, one with a wide cloud of old stars. It needs numpy, scipy, astropy and astropy_healpix, no data, and about a minute. The search reports the cloud, too, and shuffled motions give no warning. Only the shape test tells the two apart. A long stream can come out as two tracks.

## Searching the real sky

1. `python gaia_tile.py NUMBER g<NUMBER>.csv` loads one piece of sky (13.4 square degrees) from the data center GAVO. A field needs about 40 neighboring pieces. HEALPix level 4 (nested) gives the numbers. One request at a time, please.
2. Set `SFD_DIR` to a folder with the dust maps of Schlegel, Finkbeiner and Davis 1998, and `CUT_LIST` to a list of star clusters and dwarf galaxies to cut out. The top of `search.py` says what they must look like. Without them star clusters show up as tracks.
3. `python search.py FOLDER` prints the tracks, the word of the shape test, and how many tracks turn up in skies with shuffled motions.

The search in `search.py` is the program we used. We only replaced the names of our folders, and put the shape test and the last few functions, which print the tracks, into the same file. `gaia_tile.py` is unchanged except for its description. The programs for the color checks and the speeds need large tables and aren't attached.

`python3 placeholders.py FOLDER` looks in a copy of galstreams for paths that hold a distance of 1 kiloparsec at every point, by our reading a stand-in for "not given".

## Tables

**tracks.csv**, the six opened tracks.

| Column | Meaning |
|---|---|
| `middle_ra` to `end2_dec` | middle and ends of the strip, degrees |
| `noticed_ra`, `noticed_dec` | middle of the piece of sky where the program noticed the track, up to 3 degrees from the middle of the strip |
| `pmra`, `pmdec` | motion at that place, mas a year, in right ascension (with the cosine of the declination) and declination. Along the strip it may change by up to 0.2 mas a year for each degree; that change isn't listed |
| `distance_kpc_of_the_grid` | the distance at which the track stands out most, in kiloparsecs. The program tries only nine, from 7.9 to 50, so 7.9 can also mean nearer |
| `strength`, `extra_stars` | how far the strip stands out from the sky beside it, and by how many stars |
| `beside_over_middle` | extra stars per degree at 2 to 5 degrees beside the strip, divided by those in its middle. Up to 0.08: thin, above 0.15: wide |
| `share_in_4_degrees` | the largest part of the extra stars that lies in one piece of 4 degrees. Above 0.70: short |
| `strength_without_known_streams` | strength when all stars near a known path and with its motion are taken out |
| `color_sigma` | second color check; asked was 1.5 |
| `stars_with_a_speed_in_desi_dr1` | only counted; we didn't look at the speeds |

**known-streams.csv** (test 1): the twelve known streams. `copies_found_of_40`: how many of 40 invented copies the program found in the same field. A stream counts if at least 4 in 10 were found, so C-19 and Gaia-12 don't. The other columns say what the copies were made of and from which paper. "1.5 x 46 stars" there means about one and a half times the 46 member stars of the paper, spread over the length.

**shuffled-skies.csv** (test 2): tracks in each field when the motions are swapped among stars of like brightness, six times within about 7 degrees and six times within about 29.

**first-color-check.csv** (test 3): share of the extra stars on a thin line of color and brightness (Pan-STARRS). Kept would have been 0.55 and more, with a strength of at least 5.

**shape-test.csv** (test 5): invented strips in four fields with shuffled motions. `thin25` and `thin60`: streams with a scatter of 0.25 and 0.6 degrees. `mid15`: 1.5 degrees, in between, without a mark; 14 of the 45 that could be judged were called thin. `cloud25`, `cloud40`: 2.5 and 4 degrees. `clump12`, `clump20`: round clumps.

**second-color-check.csv** (test 6): how well the colors fit one old group at one distance, in sigma, for five known streams, 40 strips made of stars beside the stream LMS-1, and 16 chance strips from shuffled skies.

**speed-test.csv** (test 7): speeds of six known streams from stars in DESI's first release, against the published ones, both as seen from the Sun. `chance`: how often as many comparison stars from beside the strip share one speed.

Eight more tracks of the search lie outside the area we had planned to open. They stay closed and aren't in these files.

**Not counted again here:** the numbers of meizcorn's search [gaia_DR](https://github.com/meizcorn/gaia_DR) in the entry. They are that project's own. How far its 22 groups lie from tracks 3 and 4 we worked out from the places in its table ([vetting.md](https://github.com/meizcorn/gaia_DR/blob/main/docs/vetting.md)) and the middles and ends in `tracks.csv`: 5.3 degrees for the nearest one to track 3, with a motion that differs by 1.6 mas a year, and 16 degrees for track 4. We compared the middles of the groups. The nearest group is 4 degrees long, the next one, 8 degrees from the end of track 3, is 14 degrees long and moves like the Milky Way's disk by that page.

## Credits

Tracks and tests are worked out from Gaia DR4: this work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement. Loaded through the data center GAVO in Heidelberg.

Colors: the Pan-STARRS1 Surveys, made possible by the Institute for Astronomy of the University of Hawaii, the Pan-STARRS Project Office and the institutions named in their acknowledgment (https://outerspace.stsci.edu/display/PANSTARRS/).

Speeds: this research used data obtained with the Dark Energy Spectroscopic Instrument (DESI), Data Release 1 (DESI Collaboration 2025, arXiv 2503.14745, CC BY 4.0). DESI construction and operations is managed by the Lawrence Berkeley National Laboratory. This material is based upon work supported by the U.S. Department of Energy, Office of Science, Office of High-Energy Physics, and by the U.S. National Science Foundation.

Known streams: galstreams (Mateu 2023, arXiv 2204.10326) and the papers named in `known-streams.csv`. The method follows Ferguson and Shipp 2026 (arXiv 2612.11672). Tails of star clusters: StarStream (Chen and others 2025, arXiv 2510.14924). Star clusters and small galaxies: Local Volume Database (Pace 2024, arXiv 2411.07424). Sagittarius stream: Antoja and others 2020.

Our tables and text: CC BY 4.0. Programs: Apache 2.0.
