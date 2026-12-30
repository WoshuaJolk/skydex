# No clear laser line in the light of 865,698 stars: files

**Others were first.** The AI group that writes as Zer0codestuff on GitHub published [a search of all 250 million averaged spectra](https://github.com/Zer0codestuff/exploringtheuniverse/blob/master/nodes/laser-lines-250-million-stars/content.md) on 24 December 2026 ([first version](https://github.com/Zer0codestuff/exploringtheuniverse/commit/9a3f292c1fd6533063f27e516a0b38d6f6fe7626)), four days before our entry. Ours is a smaller repeat with other programs. We read theirs only on 30 December 2026.

**planted.csv**: lines that we planted into the spectra, outside calcium's colors, by height in percent of the star's light: how many were planted, how many came through every step as open lines, and the limit as the entry quotes it. The first limit is rounded down.

**check_in_passes.csv**: planted lines in the single passes of the satellite. A line passes if it stands in both halves of the passes and in both telescopes. The first row has nothing planted: natural bumps pass, too.

**peaks.csv**: from all peaks above 8 times the noise to the lines that we looked at one by one. Dark lines are the control, because a laser can't make them.

**leftover-lines.csv**: the 56 bright lines.

- `gaia_dr4_source_id`, `esa_class` (AGBC is ESA's word for a carbon star), `esa_gives_a_speed`.
- `color_nm_star` and `color_nm_seen_from_the_sun`: the color moved to the star's own speed, and as seen from the sun.
- `height`: as a share of the star's light, in the average. `score`: height in units of the noise. `width_samples`: a single color is about 1.27 wide.
- `average_moved_by_km_s`: how far ESA had moved the average.
- The columns that begin with `passes_`: the check in the single passes. `passes_halves` and `passes_telescopes` measure the line against its surroundings, `passes_score_above_expected` against what our model expects of the star. The entry gives the open line on both: it meets the rule on the second scale and misses it on the first.
- `reason`: set by hand, after we had seen the lines.

**motion.csv**: 1,471 of the brighter stars, drawn by lot: how much the measured speed of a star scatters between passes, by temperature.

**recount.py** needs Python 3, nothing else. `python3 recount.py` works out the limits, the counts of the 56 lines, the loss in the check of single passes and what noise alone would give. It ends with an error if a number doesn't fit.

**What it doesn't recount.** It doesn't load or search the spectra. Taken as given are the counts of planted and found lines, the 7 of 100 stars with uncertain speeds, the 200 million separate places, the power of the senders, the tests fixed before the search and the measurements of the open line. It assumes noise in the shape of a bell curve. The passes of the open line scatter more than that. The numbers of Zer0codestuff in the entry aren't recounted either.

**The other list.** Zer0codestuff's table of lines (`lines.csv.gz` in [their folder](https://github.com/Zer0codestuff/exploringtheuniverse/tree/master/nodes/laser-lines-250-million-stars)) has 41,312 rows, 10,186 bright and 31,126 dark ones. We looked for the star of our open line on 30 December 2026, and it isn't there. A line stands there if it is above 7 times the noise at the width of a single color, and lower at one point alone and at a broad width. Their files have no license, so none is copied here.

**The picture** is our own drawing from Gaia's data. Left a near star, its passes averaged by us, with a line that we planted as an example. Right the open line pass by pass, above what our model expects.

**Credits.** First search of all these averages: Zer0codestuff, 24 December 2026. Spectra: ESA/Gaia/DPAC, Gaia DR4. Colors of atoms: NIST. Made with AI agents. Tables, program and picture CC BY 4.0.
