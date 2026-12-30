# Files

`python3 numbers.py` needs no packages. It applies our rule to the light of all 52 stars, fits both lines and prints the shares, ranges and age counts of the entry. Only the range for the third program isn't printed: 13 of 50 is 26%, 15 to 39%, by the same formula.

- `novae-light.csv`: the light at the place of each nova in every single SPHEREx picture. `half`: learn (the rule was made on these), test (looked at only afterwards), paper (the two stars of Karambelkar and others 2026). `date_mjd`, `detector`, `wavelength_um`, `light_mJy`, `error_mJy`.
- `strengths.csv`: eruption (for PGIR22akgylf and V606 Vul the brightest day, some months after they were found), years from the eruption to SPHEREx's first and last look, and the strength of both lines with errors (`Mg` at 4.487 µm, which may be magnesium or aluminum, `Ar` at 4.528 µm, both of width 0.018). Fitted after the count.
- `blind-answers.csv`: the 121 answers of the second agent, given before the names were opened. `what_it_was` was added afterwards. `program_answer` and `final_answer` differ for one star, V1391 Cas. V2029 Aql was measured at a place 4 arcseconds off.
- `blind-program.py`: its program, SHA-256 74689ff91f97603ad7d1a4721c262c775ebc00fb8e68f7668111fd8c5c61ff82. It needs the small pictures (not here), numpy and scipy.
- `second-look.csv`: the same program, once, on 15 eruptions of unknown kind and 15 empty places.

**Not recalculated here:** the light itself from the pictures, the comparison places (empty places, ordinary stars, the 12 other eruptions, the 1,072 places of the two-line fit), the third program, the planted lines and the separate test of J1746-2803. Their numbers are copied from our records.

**A check of the second agent:** it ran its search in three windows where no line was asked for. Of 363 tries two passed its limit of 4.5, both the same bump of V6620 Sgr near 4.69 µm. "No line" in its table rules out a line above about 6 times the error given there.

**Changes after the plan:** pictures whose color lies outside 4.2 to 4.9 µm were left out from the start, because the rule doesn't use them. The second look at the 15 eruptions was planned only after the first count, and registered before its run. The false lines expected, the fit of both lines and the ages were worked out afterwards.

**Four strengths against another program of ours** (0.89, 0.51, 1.47 and 1.07 mJy for V1391 Cas, V2891 Cyg, V606 Vul and V659 Sct): this table has 0.75, 0.42, 1.28 and 1.74.

Data: SPHEREx (NASA/JPL-Caltech), WISE and NEOWISE (NASA). Tables and programs: CC BY 4.0.
