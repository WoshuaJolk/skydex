# Files

| File | What it is |
|---|---|
| `fits.csv` | The results of all four fits, with 68 % and 95 % limits |
| `controls.csv` | Airless bodies, Saturn, Earth's twilight sky, other gases, planted copies |
| `single_lines.csv` | Strength at each line of nitrogen and midway between the lines, all 44 free in one fit (figure, top) |
| `spacing_scan.csv` | Improvement of the fit against the assumed spacing (figure, bottom left) |
| `by_wavelength.csv`, `by_wavelength_fit_c.csv` | Strength by wavelength, first and third fit (figure, bottom right) |
| `spectra.csv` | Every ESO file behind a number here, with its archive name, programme and the fits that used it |
| `fit_comb.py` | Fit A. Writes `single_lines.csv`, `spacing_scan.csv` and `by_wavelength.csv`, prints the rest |
| `check_fit.py` | Fit D, a separate code for the same question; prints its results |
| `extract_uves.py` | Makes spectra from the raw UVES frames, without ESO's pipeline |
| `make_figure.py` | Draws the figure from the tables |

## Rebuild
The spectra are public in the ESO archive and are not attached. Save each file under its name in `spectra.csv` (`:` may be `_`). `fit_comb.py` needs the ESPRESSO files with `A` in the column `used_by`.

```
uv run --with numpy,scipy,astropy python fit_comb.py FOLDER                      # ESPRESSO only
uv run --with numpy,scipy,astropy python fit_comb.py FOLDER reference R.npy      # the airless mean
uv run --with numpy,scipy,astropy python extract_uves.py base R.npy OUT TITAN_FRAME FLAT1 FLAT2 ...
uv run --with numpy,scipy,astropy python extract_uves.py run R.npy OUT FRAME1 FRAME2 ...
uv run --with numpy,scipy,astropy python fit_comb.py FOLDER OUT/UVES*.npz        # with UVES
uv run --with numpy,astropy python check_fit.py FOLDER [OUT/UVES*.npz]           # fit D, needs the files with D in used_by
```
`fit_comb.py` overwrites `by_wavelength.csv`, `spacing_scan.csv` and `single_lines.csv`. Run on ESPRESSO only, it leaves out the UVES numbers that `make_figure.py` needs, so keep a copy. Given frames, it labels them January 2005, whatever they are.

In `spacing_scan.csv` and `single_lines.csv` the four spectra of Juno are compared with the other eight airless spectra, so Juno is not part of its own reference.

## Files left out
- UVES 2002-03 as reduced by ESO: fit B took the 15 exposures of 1000 s with signal-to-noise above 100 that we had downloaded. Six others were downloaded and left out: two with signal-to-noise 3 and four shorter ones. Three of 2002-12-12 were not downloaded.
- UVES January 2005: five more frames (one of 15 January, four of 16 January) reached us after fits A and B. They are not in the 29 frames. Fitted alone with fit D they give 0.49 % (95 %: 0.32 to 0.67) at 0.9988 of the laboratory spacing (last row of `fits.csv`). One of the 29 used frames is a 70 s exposure, the rest are 500 s.
- UVES, Moon, 2002-03-21: unusable, its residuals are over 30 times larger than in the other airless spectra. It is listed in `controls.csv`.

## The model
- Nitrogen: B = 1.98957 cm-1, D = 5.76e-6 cm-1. A molecule going from J to J+2 moves the light by (4J+6)B, so the lines lie 4B = 7.958 cm-1 apart. Even J count twice as much as odd J because of the nuclear spins.
- "Light in the copies" is the sum over all lines on both sides, as a share of all light. Only the sharp lines are counted. A smooth extra filling of the solar lines is fitted freely and not reported.
- The average over 400-570 nm depends on how each wavelength is weighted, because the strength changes with wavelength.

## The four fits
A and B share the raw UVES frames extracted by `extract_uves.py`; everything else in B is its own code. C is separate from the download on, used three more spectra of Vesta, and its author was not given our numbers. C was run on ESPRESSO only, so the UVES results of January 2005 rest on fits A, B and D, which share one extraction. B and C are not attached; their results are in `fits.csv`, `controls.csv` and `by_wavelength_fit_c.csv`. D (`check_fit.py`) was written last, by an agent that had read the earlier results; it shares no code with A, but uses the UVES frames extracted for A.

## Known differences between the fits
- Below 416 nm fits C and D find 0.5-0.7 %, more than at 416-450 nm, and D finds it at nitrogen's spacing. Fit A has one bin from 400 to 440 nm with 0.30 %. Leaving out 403-408 nm, where Titan has a band of C3 (Rianco-Silva et al. 2026), or the solar H-delta line does not remove it (0.64 +- 0.11 and 0.59 +- 0.09 %). We have no explanation.
- Fit D by wavelength, both ESPRESSO nights together: 0.70 +- 0.09 % (400-416 nm), 0.10 +- 0.07 (416-432), 0.20 +- 0.06 (432-450), 0.31 +- 0.06 (450-470), 0.41 +- 0.06 (470-490), 0.55 +- 0.05 (490-512), 0.70 +- 0.05 (512-537), 0.95 +- 0.06 (537-570).
- UVES spectrum of Vesta of 2011-11-01, no air: 0.11 +- 0.07 % (A) and 0.14 +- 0.04 % (D). In D its best spacing is 0.996 of nitrogen's with a gain of 12; other airless UVES spectra reach gains of 11 to 22 at wrong spacings.
- The even/odd ratio is 1.5 to 2.0 in ESPRESSO (95 % limits of the single fits from 0.9 to 2.8), 2.1 to 2.4 in UVES January 2005 (1.5 to 5.6), and 3.9 (B, 95 %: 2.1 to 12) or 5.1 (D, 2.3 to 34) in the UVES spectra of 2002-03 as reduced by ESO. Our own extraction of 13 frames from December 2002 also gives 3.9, with a range too wide to test it. We do not know why these spectra come out above 2.
- Equal strengths of even and odd lines fit the ESPRESSO spectra worse by 20 (fit A) and 12 (fit B) in chi-square, but the 95 % ranges from redrawing the wavelength pieces, -3 to 50 and -29 to 59, reach below zero. Fit C of 2024 does not exclude a ratio of 1 at 95 %.
- Eight UVES exposures of December 2002 give 0.27 +- 0.05 % as reduced by ESO and 0.39 +- 0.05 % as extracted by us (A); 0.28 +- 0.03 and 0.39 +- 0.05 % in D.

## Could it be chance?
Wrong spacings reach 4 to 10 % of the gain at nitrogen's spacing in ESPRESSO and UVES 2005 (`gain` and `next` in `fits.csv`), and 13 to 14 % in the ESO-reduced UVES spectra of 2002-03. Fit B also tried 3,000 random line lists, each line moved by 1 to 3 cm-1 to either side: at most 9 % of the gain in ESPRESSO, 26 % in UVES 2005 and 2002-03. Fit C tried 300 lists with random offsets, some of which overlap real lines: at most 26 % (2024) and 38 % (2021). Fit D tried 1,000 lists like those of B in ESPRESSO (at most 6 %) and 300 in UVES 2005 (10 %).
