# How the triangles were counted

`python3 check.py` counts the main numbers again: plain Python, no packages, no network, about ten seconds. It reads the shares off the attached lists and finds the triangles anew from the places of the hills.

## Words used here

- **Triangle:** three hills. Two kinds count, both set by one angle t. Right: 90, 45 + t/2 and 45 - t/2 degrees. With two equal sides: 90 - t, 45 + t/2 and 45 + t/2. The claim is about t = 19.47 degrees, the angle whose sine is one third.
- **Leeway:** one point is chosen in a square around each hill's middle, the same point for all triangles that use the hill. The leeway is how far the square reaches each way.
- **Fits:** the angles are right to 0.2 degrees, as in the paper of 1999.
- **Most triangles:** the largest number of the 220 possible triangles that fit at once, over all angles t: every half degree from 0 to 90, as in the paper, and 14 angles of simple figures, 19.47 among them.
- **Nearness:** how far the chosen points lie from the middles, as root mean square.
- **As well as the hills near the Face:** at least as many triangles, and points at least as near. That is the paper's own measure, except that any angle may win.
- **Natural group:** a hill drawn by lot from a list of 250,547 cones on Mars, and its nearest neighbors until there are twelve. One that stands closer to another than the closest two near the Face is passed over. Only groups half to double as large count. All are brought to the same size, so the leeway is the same share of the group. One region (60 to 90 E, 0 to 30 N) served for practice and doesn't count.

## Result

| Leeway each way | Most triangles near the Face | Middle natural group | As well as near the Face |
|---|--:|--:|---|
| 205 m, fixed beforehand | 11, points off by 178 m | 11 | 588 of 2,000, 29 in 100 (27 to 31) |
| 255 m, by the plan's rule | 20, points off by 256 m | 12 to 13 | 138 of 9,566, 1 in 69 (1 in 59 to 82) |
| 102 m, triangles alone | 8 | 7 | 79 of 455, 17 in 100 |
| 51 m, triangles alone | 5 | 4 | 716 of 3,504, 20 in 100 |

The marks, set before the sharp picture was opened: 1 in 100 or more is "ordinary", between 1 in 100 and 1 in 3,000 "unusual".

**The scale.** The paper takes 47 m for a point of its picture. Distances between ten of the hills in its table 1 are too short by a factor of 1.24 against the sharp picture. So a point is 58.5 m, and the paper's square (76 points in area) reaches 255 m, not 205. This was noticed after the first count.

**At 255 m the claim comes back.** Of the 20 triangles, 16 stand in the list of the 19 ([printed by Greenberg](https://sites.math.washington.edu/~greenber/moundillustrations.html)). At 205 m it is 8 of 11.

**At 51 m** the count allows a little more than 0.2 degrees in single corners. If every corner has to fit to 0.2 degrees, 4 triangles are left near the Face, and 214 of 325 natural groups have as many.

## The larger leeway: two faults, one in each direction

1. **The list ran out.** No hill serves twice. After about 5,000 groups only leftovers remain, and these do well too often: 15 of the first 5,000, then 123 of 4,566. Three counts without this fault:

| Count at 255 m | As well as near the Face |
|---|---|
| Only the first 5,000 groups (this line was drawn after the rise was seen) | 15, 1 in 333 (1 in 202 to 595) |
| Late places drawn anew from the full list | 6 of 1,093, 1 in 182 (1 in 84 to 496) |
| Groups spread as evenly as the hills near the Face, from the full list, a hill may serve in several | 6 of 3,000, 1 in 500 (1 in 230 to 1,360) |

2. **Natural groups were searched less hard.** The hills near the Face got 2,000 random starts, a natural group 10, and 200 when it came close. Searched like a natural group, the hills near the Face reach their 20 triangles in only 71 of 114 tries. So natural groups are missed. With triangles alone 16 of the first 5,000 and 8 of the 3,000 have 20. Divided by 71/114 that makes 5 and 4 in 1,000, and the late places about 9 in 1,000. This is rough. At 205 m the lighter search finds the 11 triangles every time (60 of 60).

## The second program

It was written from the description alone, works in another way (it takes in triangles one by one as long as points can be found in all squares) and searches every group as hard as the hills near the Face.

| | Hills near the Face | Natural groups |
|---|---|---|
| 205 m | 11 triangles | 431 groups: 279 have 11 or more. 158 with points within 178 m, 101 within 166 m, the nearest this program finds for the hills near the Face |
| 255 m | 20 triangles, in 51 of 60 tries | 2,000 groups from the full list: 8 have 20 or more with points as near, 4 in 1,000 |
| 102 m | 8 triangles | 32 of 167 have 8 or more |

It drew all 12,566 natural groups of the first program anew from the list: same sizes, distances and spacing, line by line. In the first 431 groups both programs agree for 392 on "11 or more", for 384 on "as near, too".

The 8 groups have 20 to 26 triangles, four of them at 19.47 or 19.5 degrees. The true share lies between 1.7 and 7.9 in 1,000 (95 in 100 sure). The run was planned for 4,000 groups and cut to 2,000 for lack of time, when 5 of 1,271 had been found.

**Natural groups that beat the hills near the Face at 19.47 degrees.** Counted after the result: the same 2,000 groups at this one angle, at both leeways. 6 have at least as many triangles at both (3 in 1,000, range 1.1 to 6.5), all with points at least as near. 3 have more at both:

| First hill | From the Face | 255 m | 205 m |
|---|--:|--:|--:|
| 87.3 E, 33.6 N | 4,350 km | 24 | 20 |
| 5.1 W, 40.6 N | 210 km | 23 | 17 |
| 91.5 E, 7.6 N | 5,530 km | 22 | 12 |
| **Hills near the Face** | | **20** | **11** |

The first is the best of the 2,000 at this angle, so it isn't a typical group. It isn't among the groups of the first program. Measured more strictly it fades too: 9 triangles at 102 m, 3 at 51 m. Its twelve places are in `hills.csv` ("natural"), and `check.py` finds its triangles. It is smaller than the group near the Face, so its leeway in meters is smaller by the same share.

## How exact would a builder have to be?

48 copies of a perfect pattern of 19 triangles, each hill off by a random amount (second program, made after the result). Lowest, middle and highest number of triangles:

| Each hill off by (root mean square) | Leeway 51 m | 102 m | 205 m | 255 m |
|---|---|---|---|---|
| 50 m | 12, 19, 19 | 19, 19, 19 | 19, 19, 20 | 19, 20, 20 |
| 100 m | 6, 9, 13 | 12, 18, 19 | 19, 19, 20 | 19, 20, 20 |
| 150 m | 2, 5, 8 | 9, 11, 17 | 18, 19, 20 | 19, 19, 20 |
| 200 m | 1, 4, 6 | 6, 9, 13 | 12, 17, 20 | 13, 19, 24 |
| 250 m | 0, 3, 6 | 4, 7, 10 | 10, 14, 19 | 13, 18, 23 |
| **Hills near the Face** | **4 (5)** | **8** | **11** | **20** |

So the count speaks against a builder who was exact to 150 m: 18 to 20 triangles are left at 205 m in these copies, 17 to 20 in 60 copies counted with the first program. The hills near the Face have 11.

One who missed by 250 m could leave hills like these: each single number in the last line is reached. But no copy shows them together. None has 20 at 255 m and only 11 at 205 m, neither among 336 in the second program (48 each at 20 to 300 m) nor among 300 in the first (60 each at 100 to 300 m). And 250 m is farther than most of the hills reach from their middles (about 175 m, half of width or height).

**Where the corners lie.** For the 20 triangles at 255 m the corners lie 257 m from the middles (root mean square, the nearest solution found). By our outlines 11 of 12 corners are then outside their hill, two of them barely. At 205 m it is 7 of 12 in the first program's solution (178 m from the middles) and 5 of 12 in the nearest one the second program finds (167 m). At 102 m all twelve are inside. In natural groups the size of the hills isn't looked at, for them the leeway is only a share of the group.

## The angle

Near the Face 19.47 degrees fits best. Among natural groups it's the best angle in 13 of 196 at 205 m and in 9 of 94 at 255 m, more often than any other of the 193 angles. In the second program 19.47 or 19.5 degrees win in 36 of 431 groups at 205 m, the next, 25 degrees, in 10. At 51 m it isn't ahead any more.

## Checks

| Check | Outcome |
|---|---|
| Copies of the claim, each hill off by as much as the paper measured: 16 or more triangles at 205 m | 24 of 24 |
| Six triangles printed in 2016, their angles against ours | 1.1 degrees apart on average (mark: 2) |
| Three AI helpers who weren't told what the pictures show marked the outlines of the hills | 4 m apart in the middle, 54 m at most (mark: 40 m in the middle) |
| Three more helpers chose twelve hills by the paper's written rules | all took the same twelve, ten of them the paper's. In place of B and Q they took two of a close group of four that the paper leaves out |
| Triangles in that choice, at 205 m | 10 or 11, at 19.47 degrees 9 or 10 |
| Did they recognize the place? | two did, the third's answer is missing |
| Natural groups within 1,500 km of the Face, and farther away, at 205 m | 27 and 32 in 100 |

## Where 15 in a million comes from

It is the paper's chance that twelve random points give 19 triangles at this one angle, with points as near. The first program finds 4 in 35,103 for the same question (about 110 in a million), perhaps because it searches harder, and 33 in 35,103 if nearness isn't asked.

## Files

- `hills.csv`: places of the twelve hills in km from their common middle, with width and height, measured in the picture H3253_0000_ND4 of the High Resolution Stereo Camera on Mars Express (ESA/DLR/FU Berlin). Below them the natural group with 24 triangles.
- `natural-groups.csv`: one line for each natural group in the order drawn. `count`: `205`, `255`, `255-late-anew` or `255-even`. Longitude and latitude of its first hill. `triangles`: 1 if it has as many as the hills near the Face. `as_near`: 1 if its points are also as near.
- `second-count.csv`: one line for each group of the second program: leeway, first hill, most triangles, and the smallest distance of the points from the middles with 11 (20) triangles or more. For the 2,000 groups also the most triangles at 19.47 degrees alone, at 205 and 255 m.
- `check.py`, `chart.py` (matplotlib, Pillow).

## Not counted again by check.py

The nearest points (`check.py` stops at the first good ones, so its distances are a little larger), the search in natural groups (except that one), the rows for 102 and 51 m of the natural groups, the builder's exactness, the angle, the random points, and the helpers' work.

## Credit

Natural hills: [Z. Chen and others 2024](https://doi.org/10.1038/s41597-024-03811-1), "A Global Database of Pitted Cones on Mars", [Zenodo 12736804](https://zenodo.org/records/12736804), CC BY 4.0. We passed on the places of the first hill of each group and of one whole group. Claim, letters and way of counting: H. W. Crater and S. V. McDaniel 1999.
