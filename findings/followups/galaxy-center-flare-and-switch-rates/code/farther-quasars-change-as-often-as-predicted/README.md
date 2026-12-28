# Files for "Farther quasars halved or doubled their hydrogen line about as often as we had predicted from the near ones"

`python3 recount.py` counts the main numbers of the page again from `quasars.csv`, in about a second, with Python 3 alone and without a network. It stops with an error if a number doesn't fit.

**What it doesn't recount.** It doesn't measure the spectra or the infrared light again. Taken over from our study: the predicted ranges and the near quasars they were learned from, the second prediction, all ranges in brackets, the planted changes, the 2,000 exchanges of the dust, the 400 practice pairs, the comparison with Guo et al. 2025, and how many of the 61 had been named before. The programs of the study need files of our earlier work and are not attached.

**One small difference.** The page says that twofold lines are 10.4 and 5.2 times as common where the dust changed by more than 0.4 magnitudes (1.45 times). The program prints 10.6 and 5.4. The attached values are rounded to 0.001, and four quasars then lie exactly on the border. The mark (4 times) is met either way.

`quasars.csv`: one line for each of the 4,605 quasars with a clear hump. **No single one of them is sure.** We would name only those with "both" in `twofold_by`.

| Column | Meaning |
|---|---|
| `number`, `ra`, `dec`, `redshift` | our number, place in degrees, redshift |
| `old_day`, `new_day` | days of the two spectra |
| `group` | "as bright": light at 5100 Angstrom between the 5th and the 95th percentile of the near quasars; "brighter": above that |
| `strength` | how clear the hump is, halfway between both spectra, in errors |
| `change_scaled` | change of H beta in magnitudes by our program, scaled by the sharp oxygen line; plus = brighter, 0.75 = twofold |
| `change_smaller_of_both` | the smaller of the scaled change and the change as measured, 0 if they have opposite signs; beyond 0.7526 it counts as halved or doubled |
| `second_program_scaled`, `second_program_smaller_of_both` | the same by the second program; empty for the 302 it couldn't measure |
| `twofold_by` | who calls the quasar halved or doubled: both, ours, second or none |
| `dust_lot` | 1 = drawn by lot for the infrared light; 0 = loaded because a program had called it changed; empty = not loaded |
| `dust_weight` | how many quasars it stands for in the shares by dust |
| `dust_change` | change of the infrared light at 4.6 micrometers in magnitudes, against quasars of the same brightness; plus = brighter |

## Small things that are not on the page

- **The near shares used here** are 6.2 in 100 by our program, 5.4 by the second and 3.0 by both. The earlier follow-up has 6.2, 4.7 and 3.3. They were counted anew for this comparison: with the published changing quasars put back, without the red hydrogen line, which lies outside the farther spectra, and only for the near quasars that the prediction could use (1,328).
- **Middle of the predictions:** 2.3, 3.6 and 1.6 in 100 by our program (all, as bright, brighter), 2.7, 3.8 and 2.1 by the second, 1.2 for all by both.
- **Practice pairs:** 400 farther pairs, drawn by lot, served for trying out the programs. 227 have a clear hump. They are not among the 4,605.
- **Order of things.** Ranges, marks and programs were fixed on 27 December 2026, before anybody had measured one of the 8,142 pairs. The infrared light of the last 147 quasars was loaded after the count of the lines, and the dust was counted once.
- **Not in the plan:** the look at the leaning of the second program, the comparison with Guo et al., and what the dust says about each program's own cases.
- **The dust and each program's own cases.** The dust went the same way in 54 of 57 quasars that both programs call twofold, and in 82 of 94 that only the second one does. But where only the second one does, the dust changed by 0.18 magnitudes in the middle, against 0.37 where both do.

Spectra: Sloan Digital Sky Survey (Data Release 17) and DESI Data Release 1, through SPARCL at NOIRLab's Astro Data Lab. Infrared light: WISE and NEOWISE single exposures from the NASA/IPAC Infrared Science Archive (IRSA). WISE is a project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, funded by NASA.

Text and tables: CC BY 4.0. Program: Apache 2.0.
