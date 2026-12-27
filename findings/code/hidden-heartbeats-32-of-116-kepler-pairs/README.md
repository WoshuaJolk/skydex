# Files

`python3 numbers.py` recounts the groups, the share of false alarms with its range, the 14 pairs with the strongest pull by theory, the 25 of 29 pairs that agree on the side of the orbit, the raw light, the second program and the nameless repeat. It needs no packages. It starts from the tables and doesn't measure any light.

**Not recalculated here:** the 1.34 times (0.93 to 1.84) of the pull as a whole. It is the slope of S against theory through 103 pairs, measured again at the orbit that their eclipses give, weighted with the errors, with a range from 1,000 draws of pairs. The planted signals, and the 47 in 100 for plain waves.

- `pairs.csv`: all 256 pairs. `group` says whether a pair was asked, a control, had too few rounds, or was measured in an earlier study of ours. `S_ppm` is the strength of the pull, `theory_S_ppm` the same by theory: mass ratio times (star size / orbit size) to the third power, both stars weighted with their light. `change_in_window_ppm` is how much the pull changes the light in half an orbit. `w_used_deg` is the direction of the closest pass. `e_sin_w`: the part of the orbit that says which side faces us, from the light, from the lengths of the eclipses and from the published list. `thrown_back_light`: 1 is the most that is possible, below 0 can't be. `marks_1_to_4`: + passed, - failed. `orbits`: rounds used. `earlier_mention`: who named the pair as a heartbeat star before. For KIC 8023317 and 9474222 it says that the second program does not find the pull.
- `second_program.csv`: the reviewer's measurement of 216 pairs in the same light and with our orbits. It covers the whole orbit and leaves a plain wave free. The three `..._per_round_ppm` columns are the parts of the light that swing once, twice and three times in a round.
- `nameless_repeat.csv`: 16 pairs measured by a helper without names. `place` counts rounds from the first eclipse, from 0 to 1. The helper needs 4.5 errors for a "yes".

**The four marks for "seen".** (1) S is at least 5 errors. (2) Each half of the mission gives at least 2.5 errors. (3) S over error is larger than at all 22 wrong periods, and the same shape laid on other parts of the orbit nowhere gives a larger S. (4) With wider cuts around the eclipses (1.0 and 1.5 of their length instead of 0.75) S stays above 0.6 of its size, within 2 errors. A pair needs at least 16 rounds with 48 percent of the window filled.

**Why the control pairs differ from the asked ones.** They are too wide for much light to be thrown back. So they test noise, spots out of step and leftovers of eclipses, less so waves in step with the orbit.

**The known pair that we missed.** KIC 3869825 shows a strong change (25.6 errors), but the same shape fits as well at another place of the orbit. So mark 3 says no.

**Why the pairs of the nameless repeat aren't missed heartbeats.** Over the whole orbit the light of KIC 3938073 swings by 925, 85 and 9 ppm once, twice and three times per round, that of KIC 5622250 by 520, 121 and 22. On orbits stretched like these a pull makes the third part at least as strong as the first. One round of KIC 3938073 also takes 31.0 days, close to Kepler's own monthly rhythm. A first version of our page had said that these two might be heartbeats. The helper ran its program twice at the true orbits, because the first run gave infinite values for four pairs. That changed one word (KIC 9851142, from "unclear" to "yes").

**Three pairs that an earlier study of ours had left open.** It ended because its test failed. Two of them are in this list: KIC 6448768 is seen here with 28 errors, KIC 10874226 shows nothing. The question began with KIC 6448768: a program took it for a heartbeat star, and we asked whether eclipses had fooled it. It has both.

**KIC 8023317 and 9474222 in the second program.** It gets a strength of -0.9 ± 5.0 where we have 46, and 3.6 ± 4.6 where we have 27.

**Before any light of a closest pass was opened,** another agent read the plan and had four points of the marks changed. Two things look like a pull: light that the stars throw back at each other, and beaming. Our earlier study had only shown the first beside its result and hadn't mentioned the second. Here the first is part of the fit and the second is taken off.

Data: NASA's Kepler mission, from the Mikulski Archive for Space Telescopes. Orbits, sizes and mass ratios: Kjurkchieva, Vasileva and Atanasova 2017, Astronomical Journal 154, 105 (VizieR J/AJ/154/105), not copied here except for the values used. Tables and text: CC BY 4.0. Program: Apache 2.0.
