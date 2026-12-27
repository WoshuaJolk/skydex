# Files

| File | What it is |
| --- | --- |
| `clock.py` | Prints every measured number of the follow-up from the four tables and writes `results.json` and `period_search.csv`. A few minutes; needs numpy |
| `controls.py` | Made-up clocks at the real observing times, with random noise of the measured size, sent through the same fits; writes `controls.json`. About an hour on one processor |
| `make_figure.py` | Draws the figure |
| `make_inputs.py` | How the four tables were made from the public files (listed at its top) |
| `tess_blocks.csv` | TESS light curves (sectors 8, 35: 120 s; 62, 89, 99: 20 s) in blocks of 0.125 day: number of points, scatter, and sums of flux x cosine and flux x sine at 558.815 cycles a day (`cos1`, `sin1`) and at half of that (`cos_half`, `sin_half`). Times are BJD(TDB) - 2457000 |
| `gaia_g.csv` | Gaia DR4 G flux of the 113 visits, divided by the median, times moved from TCB to TDB |
| `ztf.csv` | ZTF magnitudes with `catflags` 0, times moved from heliocentric UTC to barycentric TDB |
| `halpha.csv` | H-alpha in X-shooter spectra of LP 787-49 and seven comparison white dwarfs, continuum set to 1, in steps of 10 km/s |

Spectra (ESO archive, VIS arm): LP 787-49 090.D-0691(A), 2013-02-04; WD 2115-560 087.D-0858(A); WDJ0916-6311 0102.C-0351(A); WDJ0134+0315 and WDJ2216-3546 112.25TR.001; WDJ0209-0140 0103.C-0431(B); WD 1544-377 093.D-0030(A); WDJ0002-5229 116.28VF.002.

Comparison stars were chosen by temperature (9,400 to 10,400 K for a hydrogen atmosphere in Gentile Fusillo et al. 2021).

The rows "fixed orbit" use the period and node of the Gaia DR4 circular orbit with no freedom. The rows "delay" let both move inside the errors Gaia gives. "Gaia period, free node" does so for the period only; "free period and node" uses neither error. "Gain" is the drop in chi-square.

Not attached: (1) 600 steady waves planted in the real TESS and Gaia data at nearby frequencies, fitted with separate code; the orbit never gained more than 12. (2) A second fit without the masses from the spectrum, using the brightness in 14 bands, the parallax and the orbit with the Montreal cooling tables. With a delay of 60 +- 6 s it gives odds of 10 to 20 to 1 for the DA, the lowest quoted in the text.
