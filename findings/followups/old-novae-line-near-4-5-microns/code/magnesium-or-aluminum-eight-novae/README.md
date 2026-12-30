# Files

`python3 recount.py` needs no packages and prints every number of the follow-up that can be counted again from these tables. `python3 fit.py` takes about half a minute (longer on a busy computer). It fits the middle of the line again from the single light values with a program written separately, and gets all 14 middles of `novae.csv` to within 0.00001 µm.

- `light.csv`: the light of the 14 novae with a strong line, in every single SPHEREx picture that was used. `visit` numbers the visits of the satellite. `color_micrometers` is the middle of the color filter at that place.
- `novae.csv`: results of the first measurement. `counts`: at least 9 pictures and an error of at most 0.0035 µm. A gas speed below 4,500 km/s and a misfit of at most 5 per free point were asked, too. Only two nebulae, 77 and 78, fail there. `misfit_worse_if_magnesium` and `misfit_worse_if_aluminum`: how much the misfit (chi-squared) grows above the best fit if the line is held at that atom's place. A nova gets a word if the two differ by 9 or more. `nameless_middle` and `nameless_error`: the second measurement. `distance_to_argon`: how far the argon line stands from this one, both fitted freely.
- `nebulae.csv`: 81 steady nebulae, 41 of which count by the same limits. A control, since SPHEREx's scale itself comes from nebulae.
- `nameless-answers.csv`: the 24 answers of the second agent, given before the names were opened: 8 novae, 8 nebulae, 8 made-up aluminum lines. `poor`: it called the middle too uncertain. Its made-up lines come out at 4.4794 on average, where the true mean is 4.4789.
- `second-line.csv`: light at 4.49 and at 2.045 µm in millijansky, 19 visits. `used` says which 14 make the limit and why the others don't. They were chosen after the opening. NIST puts aluminum's line at 2.045 µm, Evans and others 2003 at 2.036. That is a fifth of SPHEREx's color step there and hardly matters.
- `aluminum-levels.csv`: the 69 levels of aluminum that has lost eight electrons, from the NIST Atomic Spectra Database, 29 December 2026, in units of 1/cm. They are given in steps of 10, and near 4.48 µm one such step is 0.02 µm.
- `iso.csv`: spectra of ten novae and of nebulae from the atlas of ISO. Heights in jansky.
- `draw.py`: the picture.

**Evans and others 2003, Nova Cassiopeiae 1995 (V723 Cas):** magnesium at 4.487 µm has at most 2.7e-15 W/m² on day 805 (three errors, 2.1 jansky at the peak, their table 8). Aluminum's line at 2.036 µm has 6.5e-16 W/m² on day 698 (their table 6). The first is 4.2 times the second.

**Can't be counted again here:** the light itself from the pictures, the 178 novae without a strong line, the 600 made-up novae with and without a hidden far side, and the place of the rise in Nova Ophiuchi 1994 (4.477 ± 0.003 µm). Their numbers are copied from our records.

**What went wrong on the way**

- Among the made-up novae three times as many of magnesium counted as of aluminum. A run with the two swapped showed that the empty places caused it, not the atom.
- In the ISO test the nebulae first missed their mark, 4 with a line instead of 5, because the program threw away the faster scans. That was corrected before any nova spectrum was opened, and the fifth came in.

**Fixed before the novae were opened:** the fit, what counts, the word for a single nova, the rule for all together and the trap with dust. **Told without a mark:** the distance to argon, the line at 2.045 µm. **Thought of after the result:** ISO, with its own rule written before those spectra were opened.

Data: SPHEREx (NASA/JPL-Caltech), Koji Mukai's list of novae, ISO atlas of Sloan and others 2003 (https://doi.org/10.26131/IRSA549), NIST Atomic Spectra Database. Our tables: CC BY 4.0. Programs: Apache 2.0.
