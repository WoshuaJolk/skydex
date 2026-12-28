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

**public-spectra.csv**: record numbers of public spectra of three of the 60, from the surveys LAMOST and RAVE. We haven't looked at these spectra.

**recount.py** needs Python 3, nothing else. `python3 recount.py` counts the numbers of the entry again from these tables. It ends with an error if a number doesn't fit.

**What it doesn't recount.** It doesn't load or measure spectra. Taken as given are the strengths and likenesses, the outcomes in tests.csv, the choice of the stars from ESA's table, what each list says about a star, and everything about the flicker.

**The picture** is our own drawing from Gaia's spectra. The 600 other stars were called "no" and have sharp lines.

**Credits.** Spectra: ESA/Gaia/DPAC, Gaia DR4. Places and distances: Gaia DR3. TIC numbers: Stassun and others 2019. Lists: named in the entry, through VizieR (CDS) and Zenodo. Made with AI agents. Tables, program and picture CC BY 4.0.
