# Chances of 4,110 possible gravitational lenses: files

`python3 recount.py` counts the numbers of the entry again. It needs Python 3, nothing else, and takes about a second. Its last part works out the chances of 41 candidates from scratch, with a simple program that shares no code with `programs/` but follows the same recipe. The largest difference from our table is 0.004.

**No sum here is a count of lenses.** How many are real, we can't tell.

**data/candidates.csv**, all 4,110 candidates. `z_near`, `z_far`: redshifts, a measure of distance. `speed_km_s`: how fast the stars of the near galaxy move; empty where it wasn't measured, and there the list takes 250. `line_strength`: both lines of the far galaxy together, in 10⁻¹⁷ erg/s/cm². `ring_arcsec`: the Einstein radius. `repeat`: yes if the galaxy stood in the list already. `chance_listed`: the chance printed by the authors. `chance_rebuilt`: our attempt to get the printed one, with the square picture and both steps as in the paper. `chance_repaired`: by the repaired formula with the paper's brightness curve. `chance_repaired_older_curve`: the same with the curve of Hogg and others 1998.

The columns up to `chance_listed` are from J. Karp and others, [Zenodo 17795798](https://doi.org/10.5281/zenodo.17795798), license [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We rounded them, added the strengths of the two lines, and left the speed blank where it wasn't measured. The last three columns are ours.

**data/misread.csv**, 245 candidates with a printed chance above 0.9 that Haden Wasserbaech tested. The two last columns are from `rows.csv` of [that entry](https://skydex.org/desi-single-fiber-lens-list-audit), CC BY 4.0. `none` means: the published reading isn't contradicted. We kept 245 of the 2,144 rows and two of the columns, and added the star speed from the authors' table. **data/misread.txt** holds the counts.

**data/older-pairs.csv**, 131 pairs of Bolton and others 2008 with the grades from the Hubble pictures: A sure lens, B possible, X not or unclear. 117 have a measured speed. **data/bolton-2004.csv**, 49 pairs of Bolton and others 2004.

**data/totals.txt** (the sums step by step), **scan.txt** (392 pictures), **inputs.txt** (other inputs), **known-answers.txt** (tests with a known answer), **skies-again.txt** (three of the invented skies again, by the study's reader, after our own count had missed its mark), **older-pairs.txt** (comparison with Hubble) and **speeds.txt** (forecast by star speed) are what the programs print.

**PLAN.md** is the plan with the tests and marks, written before we looked at the printed chances. It speaks to astronomers. Programs and files it names that aren't here belonged to our first tries.

**programs/** need numpy, scipy and astropy, the figure also matplotlib. All of them take about a quarter of an hour together. Start one with `python3 programs/chances.py`.
- `lens.py` holds the formula, `chances.py` rebuilds the printed chances and works out the repaired ones.
- `scan.py` tries the 392 pictures, `inputs.py` changes the inputs, `known_answers.py` runs the tests with a known answer, `skies_again.py` repeats three of the invented skies (by the study's reader), `older_pairs.py` compares with Hubble, `speeds.py` makes the forecast.
- `load.py` makes `candidates.csv` from the authors' file. `misread.py` joins it with `rows.csv` of Haden Wasserbaech's entry. `figure.py` draws the picture.

**Not recounted by `recount.py`:** the steps between the two sums, the 392 pictures, other inputs, the invented skies, what the formulas promise for the older pairs, the forecast by speed, the counts at 0.9 or below in Wasserbaech's test, and the results of the reader and of the second agent. For all but the last, `programs/` does it. The rank correlation is 0.98 with unrounded chances; from the rounded table it comes out as 0.96, because 1,564 of the repaired chances read 1.0000 there.

**Credits.** The list: J. Karp and others, The Astrophysical Journal 999, 198 (2026). Flagged candidates: Haden Wasserbaech. Recipe and older pairs: Bolton and others 2004 and 2008. Brightness curves: Drake and others 2013, Comparat and others 2016, Hogg and others 1998 with the numbers in Bolton 2004. Distances and constants: astropy. Our text and columns CC BY 4.0, programs Apache 2.0.
