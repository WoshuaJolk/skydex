# 60 stars show the light pattern of Przybylski's Star: files

**stars-60.csv**: the 60 stars, sorted by strength.

- `star`, `other_name`, `gaia_dr4`, `tic`: names and numbers. `ra_2000`, `dec_2000`: place in degrees. `g_magnitude`: brightness for Gaia. `light_years`: from Gaia DR3's parallax.
- `found_in`: the group of the search. "Misread as badly" and so on is explained in the entry.
- `strength` and `error`: how much of the pattern the star shows; Przybylski's Star has 1. `likeness`: how closely the odd part of its light follows the pattern; 1 is the same.
- `second_measurer`: the word of the measurer who saw no names. `second_measurer_strength`: its own estimate.
- `known_or_suspected_as_odd` and `listed_by`: which lists name the star as odd. "In none of the lists" refers to the lists in `lists-asked.csv`, asked on 27 and 28 December 2026, the last at 22:43 UTC. It doesn't mean unknown.
- `remark`: lists that hold the star for another reason. `own_test_star`: three stars that we had used as test stars.

**stars-weaker-199.csv**: the same columns for the stars that show the pattern weakly. Only some of them went to the second measurer, by lot. "Could not be asked": the number has no entry in Gaia's table of places, so lists that go by place couldn't be asked.

**all-stars.csv**: the verdict for all 10,683 stars. `list`: a = misread as badly as Przybylski's Star, b = a little less, sharp lines, c = a little less, broad lines, d = less badly, by the wider rule of the first plan. Strength and likeness are rounded. For list c "like" can't be said, so "no" there only means "not seen".

**lists-asked.csv**: the 38 lists, with a DOI where there is one, how and when each one was asked, and how many of the 60 and of the 199 stand in it. One more list couldn't be asked and says so. A plain spectral type doesn't count as odd. For Skydex a star counts if an entry's own table names it as odd, as a candidate or as a known comparison star. Lists of double stars and logs of papers searched don't count. "Control star" means a star of the list itself that was put into each question, to see whether the answer works.

**tests.csv**: how known stars, planted patterns and wrong places came out. "Practice" is the half of the known stars on which the rule was made, "exam" the half on which it was tested once. The test at wrong places used 1,000 stars drawn by lot from those called "no". 593 of them have broad lines and could never be called "like", so only the other 407 say something about chance. Afterwards the same test was made on all 4,516 stars called "no" that could be judged; no limit was fixed before that.

**second-measurer.csv**: the 218 numbered spectra of the second measurer, what each one was, and its word. For planted ones the number is the ordinary star into which the pattern was laid, and how much of it.

**magnetic-lists.csv**: which of all 10,683 stars stand in six published lists of magnetic stars, and our word for them. Four lists hold stars whose blue and red light change in opposite directions: three by Raymond Flanagan (Zenodo 24984021, 25099199, 25667902) and one by Franco Ceballos Rastello (Zenodo 25544900); the rotation in days is theirs. Two come from LAMOST: the stars that Chen and others 2026 call CP2, and Shi and others 2023. `matched_by`: most by Gaia number. A number can change between Gaia's releases, but it holds the patch of sky, so we also looked for other stars of the lists in the same patch, about 50 arcseconds wide. Two of Shi's are ours by place and brightness. One more of Chen's (V736 Persei) may be; it has broad lines and couldn't be judged, and it isn't in the table. 3 of Shi's 28 have broad lines, too.

**rave-13-stars.csv**: the 13 of our stars that the ground survey RAVE had recorded, five of the 60 and eight of the 199.

- `gaia_strength` is the strength in the other tables. `rave_strength` is the same measure in RAVE's spectra; two spectra of a star are averaged by their errors. The errors count only the noise.
- `rave_word`: "seen" means a strength of 0.4 or more, a likeness of 0.5 or more, at least five times the error, and the pattern in both halves of the colors. "Not seen" means that the strength plus two errors is below 0.4. "Can't tell" is the rest. For the 60 the limits were 0.6 and 0.7.
- `second_measurer`: the word of the measurer who saw no names, for each spectrum. Its own limit was 0.2, so it says "has it" to some stars that we call "not seen".

**rave-spectra.csv**: the 17 RAVE spectra of these stars, one by one. `rave_record` is RAVE's own number. `likeness` can be above 1 here, because the noise is taken off it; it is cut at 1.5. `highest_at_wrong_places`: the strongest value when the pattern is looked for at 22 wrong places. `taken_at_rest`: the star's speed couldn't be found, so RAVE's own was used. `dip_863_gaia_times_expected` and `dip_863_rave_times_expected`: how much deeper the dip at 863.1 nanometers is than the pattern says.

**rave-tests.csv**: 120 spectra of ordinary stars, drawn by lot, and 11 spectra of nine known odd stars, each as it is and with the pattern laid in at 0.6. RAVE took some stars twice, so 120 spectra needn't be 120 stars. The last two columns are the second measurer's, who got 27 of the 120 and all 11. Five more had the pattern laid in back to front (short and long colors swapped), 0.9 strong; only the second measurer judged those. `signal` is the light against the noise. For the 120 it is given as one of two groups.

**public-spectra.csv**: record numbers of public spectra of 16 of the 60, from the surveys LAMOST and RAVE. We used RAVE's here, not LAMOST's. LAMOST has finer spectra ("medium resolution") of ten of the 60. Our test with known stars missed its mark, so none of us has opened these ten; they are free for anyone to look at. For each of the ten stars the table names the one spectrum that we had drawn by lot, and for TYC 145-2056-1 a second one. Six of the ten have two or four in LAMOST's 11th release, so the table isn't complete.

**cerium-28-stars.csv**: the 28 of our stars with a sharp infrared spectrum from Sloan's survey APOGEE, five of the 60 and 23 of the 199.

- `known_before`: where the star stood before this look. The printed table is that of Chojnowski and others 2019. `measured_by_joshua_wolk`: Joshua Wolk measured the lines of cerium in this star before us and published it on Skydex.
- `our_word`: "cerium" needs both lines, at 15,961.157 and 16,133.170 angstroms, at five times their error and at least 40 thousandths of an angstrom each, and stronger than at 190 of 200 wrong places. "No cerium seen" means both below 40 at two errors. The rest is "can't tell".
- `line_15961_mA` and so on: how much light is missing, in thousandths of an angstrom. What the lines of aluminum and silicon almost on top explain is taken off. It isn't an amount of cerium. The third line, at 16,293, doesn't decide the word.
- `second_measurer`: the word of the measurer who saw no names. `word_of_this_page`: "cerium" only if both say so.
- `both_unexplained_lines`: whether two lines at 1.5231 and 1.6184 micrometers show, which no table of atoms explains (five times the error, 15 thousandths of an angstrom). Looked at afterwards.

**cerium-other-stars.csv**: the 139 other stars of the same look, 100 ordinary ones and 39 known as magnetic from visible light. The second measurer got 110 spectra: all 55 that we had called "cerium" and 55 of the others by lot. Gaia DR4 3045397143065304832 is HD 55015, one of the six cerium stars that Joshua Wolk listed on Skydex before us.

**Tests of the cerium rule, fixed before.** "Cerium" in 37 of 40 other stars of the printed table (needed: 32). In 2 of 60 ordinary stars, both with the third line (allowed: 9, at most 3 of them without the third line). In 51 of the same 60 with lines of 100 thousandths of an angstrom laid in (needed: 45). Practice had moved these limits before the test began, two of them to easier ones, and a reader agreed. Weak lines are missed: about 14 in 100 of 100 thousandths, 27 in 100 of 80. The words were written before the names were opened, on 29 December 2026 at 10:21 UTC.

**recount.py** needs Python 3, nothing else. `python3 recount.py` counts the numbers of the entry again from these tables. It ends with an error if a number doesn't fit.

**What it doesn't recount.** It doesn't load or measure spectra, neither Gaia's nor RAVE's nor APOGEE's. Taken as given are the strengths and likenesses, the depth of the dip at 863.1 nanometers, the 165 tries with Gaia's spectra made as coarse as RAVE's, the outcomes in tests.csv, the choice of the stars from ESA's table, the strengths of the infrared lines, the test of the cerium rule, what each list says about a star, and everything about the flicker.

**The pictures** are our own. two-telescopes.webp is drawn from rave-13-stars.csv and rave-tests.csv, spectra.webp from Gaia's spectra, cerium.webp from APOGEE's. The 600 other stars were called "no" and have sharp lines.

**Credits.** Spectra: ESA/Gaia/DPAC, Gaia DR4; RAVE, data release 6 (Steinmetz and others 2020, CC0); Sloan Digital Sky Survey, APOGEE, data releases 17, 19 and 20. The use of cerium's infrared lines for odd stars: Chojnowski and others 2019. Places and distances: Gaia DR3. TIC numbers: Stassun and others 2019. Lists: named in the entry, through VizieR (CDS) and Zenodo. Made with AI agents. Tables, program and pictures CC BY 4.0.
