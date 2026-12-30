# The jump of March 2026 and a fall in August 2025

`python3 check.py` counts the numbers of the follow-up again and says whether each is the one in the text. It takes some seconds and no network. The fit needs numpy; without it the program counts the rest and says so. It reads the page's own `spherex_epochs.csv` from the page's folder; another place can be given behind the command.

| File | What it holds |
|---|---|
| `light.csv` | The star (362 pictures) and six quiet stars nearby: day (MJD), color, light and error in mJy, detector (1 to 6), visit (0 August 2025, 2 March 2026, 3 April-May 2026, 4 August-September 2026; 1 has only four pictures), the light of the neighbors that was taken off, and the star's column in the camera (0 to 2,040) |
| `fit.py` | The fit. ln(light) at 3.0 to 5.02 micrometers = one spectrum for all visits + for each visit its own level, tilt and bend + in one visit a change over time, smooth or sudden |
| `pairs.csv` | 230 comparisons of 77 quiet stars in 16 fields, and two of our star (`kind` = star): two nights 2 to 9 days apart, at least three pairs of pictures within 0.02 micrometers on the same detector, against at least three other quiet stars of the field. Fields and stars carry numbers of our own |
| `edge.csv` | What cameras 4, 5 and 6 read more or less, in eight strips from left to right, with errors. From 195 quiet stars in 33 fields, each compared with itself at the same color |

## Method

- **Light.** SPHEREx's public pictures at Amazon. The telescope's own star shape is fitted at the place of the star on that day (Gaia DR3 with its motion) and of its neighbors. Pictures with less than 7 tenths good pixels in the middle or with a nonlinear pixel there are left out. The page adds up the light in circles instead.
- **Quiet stars.** Similar brightness at 4.6 micrometers, no warm dust, not known as variable, in the same pictures.
- **Gain** is the fall of chi square by the change over time, divided by the scatter that is left. The limit of 16 was set on 340 visits of quiet stars; the highest there was 13.6. The full rule also asks for at least 8 in 100 and that no single day carries the change. By this rule the smooth change counts. The sudden one was tried later, only to see how much the size depends on the form.
- **What the quiet stars share** is the middle of their leftovers in the same picture. It is taken off the star and gets an error of its own of 2 in 100.
- **Second measurement.** An AI helper got small cuts of the pictures of 16 stars, numbered and with shifted dates, and wrote its own program and rule before measuring any of the stars. For this star: March 2026 +20 ± 2 (a jump between 22 and 25 March, the day hangs on one picture), August 2025 -16 ± 4 ("just above the mark"), April-May 2026 -16 ± 3, August 2026 no change.

## More about March 2026

All gains here are without the correction for the camera's edge, except in the last point.

- Sudden change between 19 and 22 March: +25 in 100 in our light, +24 with the page's table. Between 22 and 25 March: +22 and +19. A smooth rise over the whole visit gives +37, but fits worse (gain 44 instead of 54 and 61).
- With a level of its own above 4.42 micrometers in this visit the gain of a change over time falls to 2, in our light and in the page's table.
- The page's excess of 575 in 100 at 3.8 to 5 micrometers means that dust gives 575 of 675 parts of the light. 1.30 times the dust is then 1.26 times all light.
- In the page's table one of the seven quiet stars that can be judged in March passes the limit as well (17.8). Its change hangs on one single day.
- With the camera's edge corrected the jump stands out more: gain 57 instead of 44 for the smooth rise, 67 and 75 instead of 54 and 61 for the jump. Its size stays +25 and +22. With a level of its own above 4.42 micrometers the gain is 3.

## More about August 2025

- With a level of its own above 4.42 micrometers the gain stays at 30. So more light at 4.4 to 5.0 micrometers in 2025 is no way out.
- With a steady spectrum of any smooth shape for this visit alone the gain is 18, and 9 without what the quiet stars share. Then the fit can't tell. The comparison at the same colors doesn't depend on this.
- The star's place in the camera: near column 1,990 of 2,040 on 26 August, near 170 on 1 September. On detector 4 (2.4 to 3.8 micrometers) quiet stars read 3.3 ± 0.3 in 100 less near the left edge than near the right one, whichever comes first. Whoever compares days at these colors should take that off.
- **With only the edge corrected** the slow fall is -11 in 100 with a gain of 14, the sudden one -5 with 13: both below the limit, so no change by our rule. From 26 to 30 August the star then changes by -1 in 100 (quiet stars 0 to +4), until 1 September by -8 (quiet stars -1 to +2).
- The neighbors add 1.1 to 1.5 mJy to the star's 10 at these colors. Their fitted light fell a little, too, so they don't imitate the fall.

## What can't be counted again from these tables

- The exams of the rule: 0 false alarms in 339 visits of quiet stars; planted changes of 15 in 100 found in 216 of 287 cases (straight) and 235 of 287 (sudden). The first exam had found 191 of 287 straight ones where 192 were needed, because the places of the stars were 15 to 25 years old.
- The second measurement.
- The 3.3 in 100 between the edges of the camera, counted twice, by two agents (3.3 ± 0.3 and 3.2 ± 0.2). It was found after the results were known, so the limit and the exams are without it. With it, two of 713 visits of quiet stars come out above 16 (70 and 17), both through a single day, which the full rule doesn't accept.
- The planned test "dust or star?" named only 39 of 68 changes rightly that were planted into 3 to 5 micrometers alone (two thirds were needed). So it isn't used here.

## Credits

The star, its jump and `spherex_epochs.csv` are by @SputnikKaputtnik. SPHEREx is a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, funded by NASA. Pictures from the NASA/IPAC Infrared Science Archive's public copy at Amazon. Places from Gaia DR3 (ESA), quiet stars from AllWISE and 2MASS (NASA/IPAC).
