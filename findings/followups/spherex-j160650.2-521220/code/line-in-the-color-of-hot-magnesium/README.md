# Notes to the follow-up on SPHEREx J160650.2-521220

`python3 recount.py` counts the numbers of the text again, from the tables here and from the page's own `measurements.csv`. The programs that measured the pictures aren't attached.

## How the light was measured

- **Pictures:** every public SPHEREx picture of the place between 4.34 and 4.72 micrometers. For J160650 also those from 2.4 to 5 micrometers.
- **Light:** the telescope's own star shape is fitted at the place, together with the listed neighbors. Broken pixels are left out.
- **Line:** each visit gets a level with a slope and three lines: magnesium at 4.487, argon at 4.530 and hydrogen at 4.654 micrometers. All visits share one shift and one width. "Beside the line" is the level at 4.5 micrometers. The errors hold the picture's own error, 5 in 100 of the light, 0.002 micrometers of color, and the scatter beside the line.
- **Which atom:** with these errors and a free width, the eleven pictures of August 2026 between 4.42 and 4.60 micrometers give a chi squared of 0.7 for magnesium at 4.487, 6.3 for aluminum at 4.480, 105 for carbon at 4.499 and 299 for magnesium at 4.525. Argon may stand beside the line in this fit.
- **Two programs:** `measurements.csv` and `j160650-colors.csv` come from two different fits, so the same picture has slightly different values.

## Order of work

The prediction, the rule and the tests were fixed first. Until then we knew only the text of the page. The four candidates were opened after the 55 test places had passed. We chose J160650 and J173431 because they had faded below 30 millijansky: brighter dust hides the line. Of eight known novae that faint, 5 to 14 months after their eruption, we saw a line in six (`novae-of-that-age.csv`).

The two extra tests were thought of after the result. The first asked whether several kinds of hot gas shine, as they should in a nova. Of its seven lines only the one at 3.03 micrometers stands up in J160650, and two known novae with a weaker line at 4.49 show none. The second asked whether the line is wider than in steady nebulae. Some of these look just as wide.

## The tables

Light is in millijansky, color in micrometers, days are UTC.

- **measurements.csv:** all four candidates, one row for each picture near 4.5 micrometers.
- **j160650-colors.csv:** `star_better_than_nothing_chi2` and `star_better_than_one_pixel_chi2` say how much better a star fits than nothing, or than one bright pixel. A minus means worse. The picture of 4 August 2026 at 4.657 micrometers is spoiled by a bright pixel.
- **nameless-answers.csv:** the second agent's words and numbers for 15 cases. `kind`, `name` and `known_answer` were added afterwards. `light1` to `light3` are the line's light on up to three visits. It changed parts of its program after seeing the data, because bright stars that no list has had spoiled its first run. "Can't tell" stands for three known cases without a line.
- **words.csv:** our word for each of the 59 places, with the light beside the line and in it. The two known novae get only "hint", because in that test no visit counted as "before the eruption".
- **novae-of-that-age.csv:** twelve known novae, one row for each visit 5 to 14 months after the eruption. `stronger_line_millijansky` is the line at 4.487 (magnesium) or at 4.530 (argon), as `line_micrometers` says. V615 Vul shows the one at 4.530.
- **clouds.csv:** both lists of Elia and others 2017, the reliable one ("high") and the less reliable one ("low"). With other circles around the place, from 15 to 60 arcminutes, the chance to lie so near to a middle is 1 in 700 to 1 in 900.
- **chart.csv:** the points of the chart, from `measurements.csv`.

## The page's own table

- 56.0 (8 August 2026) has the quality flag 0. 50.5 (3 August 2026) has the flag 1, like the 353 of 5 August 2025. Measured again without broken pixels, the picture of 3 August gives 47.6 ± 2.9, that of 5 August 2025 gives -1.1 ± 0.6.
- Its values lie some 3 to 5 millijansky above ours, beside the line as well: as the page says, they hold some light of the neighbors.

## Hydrogen and the line at 3.03

- **At 4.05 micrometers,** above the colors beside it: 1,424 in March 2026 and 15.1 in August in the page's table, a factor of 94. With our 17.5 for August it is 81.
- **At 3.039 micrometers** hydrogen could give about 0.3 of the 10 millijansky, judged by its light at 4.05 and the usual ratio of the two.
- **Hydrogen molecules,** common around young stars, have a line at 3.004, which falls into the same picture. But their line at 2.80 is about three times stronger. It would show in the picture at 2.836, which has 2.1 ± 0.4, no more than beside it.
