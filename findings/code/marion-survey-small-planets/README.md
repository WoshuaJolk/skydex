# Marion Survey: 200 planet candidates that nobody is known to have seen before

`candidates.csv` has one row per candidate. Times are BJD in the TDB scale. Light curves, single dips, tests and programs are at https://github.com/ogienet/marion-survey.

- `list`: main for the smaller planets, larger for those that are probably wrapped in gas.
- `evidence`: our own grade, strong, fair or thin.
- `depth_ppm`: for K2 and Kepler stars the square of the radius ratio, not the depth at mid-transit. For TESS stars (TIC numbers) it is the measured depth of the dip.
- `light_earth`: light that the planet gets, with Earth = 1. `habitable_zone` says whether it is inside or at an edge.
- `odds_false_planet` comes from TRICERATOPS and does not include noise.
- `weak_in_own_pixels`: yes for the 13 K2 candidates that lie below 6.2 sigma in our own measurement of the raw pixels. Three TESS candidates lie below it too: Marion-41 b, 44 b and 48 b.
- Not in this table: 23 candidates of the survey that others had seen before us, three that are open because others had pointed telescopes at their stars before us (Marion-22 b, 78 b and 81 b), and Marion-4 b, which has its own page.
- `period_d` of Marion-G74 b is the shortest of 18 possible periods, because K2 saw only two transits. Marion-G76 c could have twice the period in the table.
