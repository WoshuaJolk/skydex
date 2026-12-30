# Tables and program

`python3 recount.py` counts cells, patches and verdicts again from the tables here (plain Python, no packages, a few seconds).
`python3 recount.py RA DEC` looks up one place in degrees, for example `python3 recount.py 93.8 15.1`.

## verdicts.csv: all 45 marked patches

| Column | Meaning |
|---|---|
| `patch`, `kind` | Number, and whether LOFAR looks `faint` or `bright` beside TGSS |
| `cells` | Number of cells of sky. One cell has 0.839 square degrees |
| `ra`, `dec`, `gal_lat` | Middle of the patch in degrees, and its distance from the Milky Way's plane |
| `lofar_tgss` | Middle ratio of LOFAR to TGSS, 1 = usual |
| `sources` | TGSS sources with exactly one partner in NVSS |
| `tgss_nvss`, `lofar_nvss` | Middle ratio to NVSS, 1 = usual |
| `low90`, `high90` | Range of `lofar_nvss` that holds in 90 of 100 redrawn lists |
| `verdict` | By the rule below |

The entry advises to leave out the patches `LOFAR too faint` and `LOFAR too bright` and the other faint ones. The other bright ones deserve care as well, except where the verdict is `TGSS too faint`.

## cells-south.csv and cells-north.csv: 22,625 cells of sky

The two files are one table, cut at +30 degrees only because of its size. The cells are HEALPix cells of order 6 (nested numbers).

| Column | Meaning |
|---|---|
| `cell`, `ra`, `dec`, `gal_lat` | Number and middle of the cell |
| `sources` | TGSS sources of 100 mJy or more within 0.7 degrees of the middle |
| `without_picture` | Those with no LOFAR source at all within 8 arcminutes, not used |
| `ratio` | Middle ratio of LOFAR to TGSS, 1 = usual. `nan`: fewer than five sources |
| `kind`, `patch` | Whether the cell is marked, and its patch |

Neighboring cells share sources, because the circles overlap. Three marked cells stand at 0.600 here, because they were marked before rounding.

A pale ratio such as 0.7 or 1.4 doesn't say which of the two surveys is off. NVSS wasn't asked there.

## other-surveys.csv

Number of sources and middle ratios to GLEAM (151 MHz), Texas (365 MHz) and VLSSr (74 MHz), 1 = usual. Values from fewer than five sources stand there for completeness, and the entry doesn't count them. Empty: not asked, or fewer than three sources. GLEAM was asked during the study without a vote. Texas and VLSSr were asked after the verdict, by a reader of the study.

## The rules, fixed before NVSS was asked

1. **Sources:** lonely, compact TGSS sources, at least 10 times brighter than the noise and at least 10 arcminutes inside LOFAR's map. LOFAR's light is the sum of the list within 45 arcseconds. No source there counts as zero.
2. **Marked cell:** middle ratio below 0.6 or above 1.7 of the usual one. Neighboring marked cells (middles closer than 1.45 degrees) make a patch.
3. **NVSS as judge:** all sources of 50 mJy or more in the patch with exactly one NVSS source within 30 arcseconds and no other within 60. At least 10, or "can't tell". The light of NVSS is scaled with the spectral index of the makers, -0.78. The usual ratios come from 100 ordinary cells drawn by lot.
4. **Verdict:** one survey is "too faint" below 0.6 or "too bright" above 1.7, while the other lies between 0.7 and 1.5. Both between 0.7 and 1.5: "both usual". Anything else: "can't tell".

The plan was fixed on 29 December 2026 at 09:43 UTC and the verdict was made once, at 10:09 UTC. The patches themselves were known before, and in five of them GLEAM, too.

## The color of a source in these patches

If a source is listed at a part f of its real light at 144 MHz, its spectral index against 1.4 GHz shifts by -ln(f) / ln(1400/144). That is 0.22 for f = 0.60 and 0.44 for f = 0.37, toward a flatter spectrum.

## What the program doesn't calculate again

It starts from the ratios in the tables. The ratios themselves, the test with 100 ordinary cells, the test for luck and the count with fainter sources need the full lists of LOFAR, TGSS and NVSS.

## Data

- LoTSS-DR3, list version 1.0: Shimwell and others 2026 (arXiv 2602.15949), through ASTRON's table service
- TGSS ADR1: Intema and others 2017 (doi 10.1051/0004-6361/201628536), through ASTRON's table service
- NVSS: Condon and others 1998 (doi 10.1086/300337), VizieR VIII/65
- GLEAM: Hurley-Walker and others 2017 (doi 10.1093/mnras/stw2337), VizieR VIII/100
- Texas: Douglas and others 1996 (doi 10.1086/117932), VizieR VIII/42
- VLSSr: Lane and others 2014 (doi 10.1093/mnras/stu256), VizieR VIII/97

Tables and text: CC BY 4.0. Program: Apache 2.0.
