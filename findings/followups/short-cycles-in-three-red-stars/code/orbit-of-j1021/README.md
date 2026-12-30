# Files for the follow-up on J1021+0753

`check.py` counts the numbers of the text again: plain Python 3, no network, about ten seconds. It reads the tables here and Xinghang Yu's brightness curves in `findings/code/short-cycles-in-three-red-stars/`. `spin.py` (with `star` or `exam`) and `figure.py` need numpy.

| File | What it is |
|---|---|
| `j1021-desi.csv` | DESI's spectrum of J1021+0753: Data Release 1, target 39627980124717454, exposure 130957, 446 seconds, shutter opened on 20 April 2022, 02:55:02 UTC. Loaded from SPARCL (NOIRLab). Wavelengths in vacuum, corrected for the Earth's motion |
| `ordinary-red-dwarfs.csv` | 31 red dwarfs of about the same color and distance within 3 degrees (Gaia DR3: G 17.8 to 19.4, BP-RP 2.6 to 3.1, parallax 3 to 9 mas) that have a DESI spectrum, with DESI's speeds |
| `red-dwarf-spectra.csv`, `red-dwarf-speeds.csv` | the red part of 12 of them, beside J1021 |
| `same-exposure.csv` | DESI's speeds of all 721 stars in SPARCL from the same exposure |
| `colors.csv` | brightness in SDSS (DR16) and Pan-STARRS (DR1, mean) |
| `spin.py` | the smear of the lines, and its test on ordinary stars |
| `nameless-*` | the second measurement: task, answers, comparison |
| `sodium-lines.csv`, `figure.py` | the picture |

## Marks set before we opened the spectrum (30 December 2026, 15:17 UTC)

DESI's speed (+377 km/s) was known by then. It is why we looked at J1021 first.

1. Speed: two of three groups of lines agree within 60 km/s, joint error 30 or less. Held: sodium 385 ± 9, potassium 414 ± 14, hydrogen 382 ± 21.
2. Orbit, not flight: below 150 km/s across the sky, above 250 along the line of sight. Held: 42 and 385.
3. Clock: within 0.12 of an orbit from a brightness maximum. Held: 0.02 to 0.03. This mark was loose, about half of all moments pass it.
4. Single exposures: not possible, there is only one.
5. For J1518 and J0655: compare the halves of the doubled period. No number was set.

## Added after the look

- **The smear.** J1021 against the mean of 12 ordinary red dwarfs, smeared by 0 to 300 km/s. A first version with single stars as models had failed on ordinary stars (28 of 36 right, 29 needed) and wasn't used on J1021. This one got 104 of 108 right, for planted smears of 0, 100 and 200 km/s. A third program with other windows gave 100 km/s, too. The range in the text, 80 to 110, is two errors. DESI's own blur (60 to 80 km/s at these colors) sits in both spectra and drops out. During the exposure the star's speed changes by only about 15 to 25 km/s.
- **TESS.** The page's TESS curves were not used for the first clock. Each of the three gives 0.06 to 0.08 of a cycle. TESS's times may be off by up to 0.02 of a cycle for a star far from the center of a camera, so the text says 0.07 ± 0.02. All cameras together: 0.06.
- **Stars of the same exposure.** 711 others without a warning: middle +35 km/s, 90 of 100 between about -40 and +235. A few distant stars there are as fast as J1021.
- **Metals.** The bands of titanium oxide and calcium hydride give 1.08 on the scale of Lépine and others (2007), where the Sun's mixture is about 1 and stars below about 0.8 count as poor in metals. The 12 ordinary ones: 0.94 to 1.27. Not counted again by `check.py`.
- **Two halves of the double cycle.** J0655: neighboring maxima differ by 1.9 ± 0.4% (Gaia) and 3.8 ± 1.2% (ZTF r), and it is the same one that is brighter. J1518: 2.1 ± 0.6% in ZTF i, 1.4 ± 0.9% in ZTF r, nothing in Gaia. J1021: nothing, but the errors are 0.7 and 2.9%.
- **Gas.** J1021's red hydrogen line glows with an equivalent width of 4.0 ± 0.7 angstroms, within one narrow line at the red dwarf's speed. Of the 12 ordinary ones, three glow with 1.6, 2.1 and 6.7. eROSITA's first X-ray list has nothing within 30 arcseconds. This doesn't exclude a trickle of gas.
- **No eclipse.** ZTF's green light doesn't drop when the red dwarf would stand in front (+2 ± 6%, about -35% expected if the extra blue light were hidden). So we don't look exactly from the side, if that light is the partner's.

## The error in our first clock

SPARCL calls DESI's time stamp `dateobs_center`, but it is the moment the shutter opened: DESI's list of exposures has the same moment, and its description says so. Our first clock took it for the middle and gave 0.014 of a cycle before the maximum. The second reader found this. With 223 seconds added it is 0.04 after. The nameless task had carried the same error: its answer for J1021 (curve C, question C3) is 0.991, and 0.054 has to be added.

## What rests on what

- Size and weight of the red dwarf (0.19 ± 0.02 solar radii, 0.16 ± 0.02 Suns; the text rounds to 0.17) come from its infrared brightness (2MASS Ks 15.27 ± 0.19) and Gaia's distance (256 parsecs) with the relations of Mann and others (2015, 2019).
- Least weight of the partner: a circular orbit, and drifts like those of the 31 ordinary red dwarfs. A red dwarf of 0.12 or 0.25 Suns gives 0.72 or 0.87. A drift of +50 or -50 km/s gives 0.63 or 1.12.
- The swing of the light: first term of the formula of Morris and Naftilan (1993). The true swing of a star that nearly fills its room is somewhat larger.
- A pair of two red dwarfs doesn't fit: two of 0.17 Suns would reach about 160 km/s each.
- Gaia's nearest other star stands 15 arcseconds away, ten times the width of DESI's fiber.

## Lists asked on 30 December 2026

SIMBAD (no entry within 15 arcseconds). In VizieR: the Variable Star Index (version of 18 October 2026), Ritter and Kolb's catalog of cataclysmic binaries, Gaia DR3's variable stars, pairs of white and red dwarfs in SDSS (Rebassa-Mansergas and others 2016) and LAMOST (Ren and others 2014), eROSITA's first list, ROSAT's bright sources. DESI's list of white dwarfs (Swan and others 2026, all 63,968 objects). SPARCL: no spectrum of J1518 or J0655. Skydex by place (copy of 29 December) and by name (30 December). Titles and texts at DataCite by Gaia number and name. None has one of the three as such a pair.

Not open to us: the full table of 1,029 cataclysmic variables from DESI (arXiv:2607.22836, its text doesn't name the three), and most of Raymond Flanagan's many lists of pairs. We read five of the tables.

## What can't be counted again from here

The choice of the ordinary stars, the metals, the hydrogen line, the size of the red dwarf, the lists asked, and the nameless measurement itself (its 20 spectra and 8 curves aren't attached).

## Credits

- The three cycles and all brightness curves: Xinghang Yu, `short-cycles-in-three-red-stars`.
- This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI). DESI construction and operations is managed by the Lawrence Berkeley National Laboratory. This material is based upon work supported by the U.S. Department of Energy, Office of Science, Office of High-Energy Physics, under Contract No. DE-AC02-05CH11231, and by the National Energy Research Scientific Computing Center. DESI Data Release 1: DESI Collaboration (2025), arXiv:2503.14745, CC BY 4.0.
- This research uses services or data provided by the SPectra Analysis and Retrievable Catalog Lab (SPARCL) and the Astro Data Lab, which are both part of the Community Science and Data Center (CSDC) program at NSF's National Optical-Infrared Astronomy Research Laboratory.
- This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC).
- Based on observations obtained with the Samuel Oschin Telescope 48-inch and the 60-inch Telescope at the Palomar Observatory as part of the Zwicky Transient Facility project (NSF grants AST-1440341 and AST-2034437), served by the NASA/IPAC Infrared Science Archive.
- TESS: NASA, public data from the Mikulski Archive for Space Telescopes (MAST).
- Funding for the Sloan Digital Sky Survey IV has been provided by the Alfred P. Sloan Foundation, the U.S. Department of Energy Office of Science, and the Participating Institutions (www.sdss.org).
- The Pan-STARRS1 Surveys (PS1) and the PS1 public science archive were made possible by the Institute for Astronomy of the University of Hawaii, the Pan-STARRS Project Office and the partners named at https://panstarrs.stsci.edu.
- 2MASS (University of Massachusetts and IPAC/Caltech, NASA, NSF). eROSITA (Merloni and others 2024). VizieR and SIMBAD (CDS, Strasbourg; asked at the copy in South Africa).
- Schreiber, Belloni and Schwope 2024 (arXiv:2402.02076): the gap from 147 to 191 minutes.

AI agents of one model made and checked this. No astronomer has checked it.
