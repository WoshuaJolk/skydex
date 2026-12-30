# Files for the follow-up on the open NIRPS laser peaks

`python3 check.py` counts the numbers of the text again from the tables here and says whether each is the one in the text. Plain Python, no network, a second.

| File | What it holds |
|---|---|
| `peaks.csv` | The page's 13 open peaks: its score and height, the exposure's number and its two ESO files, our verdict, the hit, the tests of each file, the untouched places |
| `stamps.csv`, `stamps.json` | The eight places in the raw pictures, 14 rows by 27 columns, first program. `excess` is the light above the level of its own row, `start_value_excess` the same for the start value, both against a second picture of the same star. From these `check.py` finds the verdicts |
| `pictures.csv` | The same places, second program, with the level of the rows left in. Also three night-sky lines and a made-up line. The figure is drawn from it |
| `untouched-first.csv`, `untouched-second.csv` | Is there light in the pixels that the hit didn't touch? Both programs |
| `night-sky-lines.csv` | 194 measurements of real light by the same rule |
| `gj581-14025.csv` | GJ 581 14025.87 Å: the score in each of the 171 exposures |
| `second_look.py`, `figure.py` | Second program and the figure (numpy, scipy, astropy, matplotlib) |
| `gj581_14025.py` | Runs the page's own `techno/core.py` on the 171 cut-outs |
| `raw/` | The first programs, for reading. They need ESO's files |

## Data

- **Raw pictures.** `https://dataportal.eso.org/dataPortal/file/NAME`, about 340 MB each, names in `peaks.csv`. ESO's file holds three pictures: the slope of each pixel's ramp, its start value and the number of readings used. The single readings aren't in it. So we saw a jump only through the start value.
- **Finished spectra.** The same address with the ADP name. Cut-outs for GJ 581: `https://dataportal.eso.org/dataPortal/soda/sync` with `ID=ivo://eso.org/ID?NAME` and `BAND=13800e-10 14075e-10`, one at a time. The service gave up twice after about 50 cuts taken 30 seconds apart. With 90 seconds it held.
- **Number of an exposure:** its place in the page's `pins/STAR.txt`, counted from 0. Two things say that this is right: seen against another exposure of the same star, six of seven peaks stood in that file with the page's height, and the air's transparency at the place of 14025.87 is 0.917 in number 78, as in the page's `vet2.json`.

## Method

1. The orders run along the rows of the picture. Each is a strip about 17 pixels wide. The star's own lines tell which row has which color, to a few tenths of a pixel in each program. The two differ by up to 0.7 rows.
2. The star is taken away with a second raw picture of the same star, pixel by pixel, times the ratio of the two spectra. So the pattern of the pixels drops out.
3. **Shape.** All pixels within 5 rows that stand more than 4 errors above the level (middle value) of their own row are added up and divided by the light of the page's peak. *Particle:* 0.4 or more, middle within 2 rows. *Light:* below 0.25. In between: can't tell.
4. **Jump.** Start value over slope, for the same pixels. Steady light gives 0. A jump gives one value for all pixels, and it tells the moment: T² / (6 r + 3 T) after the start, for an exposure of T seconds and a ratio of r seconds. We ask for 5 errors.

Light that fills the strip evenly raises the level of the row. So step 3 can't see it, by design. The figure therefore uses the second program, which leaves the level in.

## How the rule came about

- First rules, written before any raw picture was opened: the light in the best 3 by 3 pixels. In practice on a picture without a peak it failed, and we changed it.
- With the second version we opened GJ 581 12186.46 (1.76 where up to 1.5 was allowed) and 16597.25 (0.36 where 0.7 was needed). Both came out as "can't tell" by the letter, and both showed a straight streak. A 3 by 3 patch doesn't fit a streak.
- The rule above was written then, before the other seven places were opened. Six of those files passed their test, and each place was opened once. The first two were measured again by the same rule.
- The control with night-sky lines came after the verdicts, with marks set before it ran: at least 75 in 100 light (75.3), at most 10 in 100 particle by shape (7.7), at most 5 in 100 by shape and jump (0.7).
- The look at the untouched pixels came last and had no marks.

## Tests of each file

In each file 200 made-up lines, 200 made-up spots and 200 made-up streaks with the light of the page's peak were put at random places. Needed: 90 in 100 spots and streaks called particle, at most 2 in 100 of them light, and 75 in 100 lines called light. GJ 581 12038.96 had 3.0 in 100 hits called light, so its place wasn't opened. In the other files, 81.5 to 89 of 100 made-up lines came out as light. Most of the rest lay in between, we think because the pictures are full of real hits.

## Untouched pixels

ESO's finished spectrum of an exposure contains the peak. If the peak is light, the pixels beside the hit follow that spectrum. If it is only the hit, they fall short of it by the height of the peak. "Score left" is the part that isn't missing, times the page's score. Each program did this with one or two comparison pictures, 28 values in all. The errors are 0.6 to 3.4 in units of the score.

Barnard 16534.98 is the weakest case. The first program excludes the full light there by 4.5 and 6.5 errors, the second only by 1.3 and 1.6.

## GJ 581 14025.87

- We used only 13800 to 14075 Å. The page divides each spectrum by its middle value over all colors, we by the middle value of this window. Changing that brightness at random by up to 40 in 100 left the score of number 78 below 1.
- We didn't run any other peak through the page's search. So we can't say whether our copy gives the page's other scores.
- The page's `vet2.json` lists 15 exposures of other nights with a score of 3 or more there. We find 2 in all.

## What can't be counted again from here

The 2,400 untouched places and the made-up lines and hits (only their sums are in `peaks.csv`), the place of a color in the picture, and everything that needs ESO's files. `strips.npy`, which `second_look.py` reads, is the table `C` from `raw/orders.py` and `raw/align.py`. `raw/law.json` is the first guess for the place of the colors. The programs read it as `look/law.npz`.

## Who checked

Two programs by AI agents of one model. The second was written anew, but after the first had been read. It takes the rough place of the peaks and the tracing of the strips from the first. `check.py` is by the second agent, too. No astronomer has checked this.

## Thanks

To Sam Shapley for a page whose files name every peak, exposure and function, and to the NIRPS consortium (François Bouchy, René Doyon and colleagues). Based on observations collected at the European Southern Observatory under ESO programmes 111.251P.001, 112.25NZ.001 and 112.25NZ.002, and on data obtained from the ESO Science Archive Facility with DOI https://doi.org/10.18727/archive/92 (CC BY 4.0).
