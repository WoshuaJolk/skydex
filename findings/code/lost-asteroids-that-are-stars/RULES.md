# Rules

**Question.** The archive of the Minor Planet Center has 9,144 designations of asteroids that were measured before 1993 and never again. How many of them are stars that were taken for asteroids, and which ones?

**Lost objects.** From the file of asteroids without a number (3 June 2026): every designation whose last position is from 1992 or earlier. Left out are the 175 of `left_out.csv`: 146 that the Skydex entry
`lost-asteroids-wrong-dates-and-places` matches with known asteroids (12 of them not counted there), 17 that the Minor Planet Center has linked itself since June, and 12 that its service does not know any more. Only positions printed finely enough are used (rounding error below 5 arcsec): 12,052 positions of 7,614 objects.
The other 1,355 objects have only coarse or cancelled positions and couldn't be tested.

**A mark** is a single position, or a trail: positions that one observatory measured of the same object within 3.6 hours, each less than 30 arcsec from the one before. There are 8,656 marks, 2,646 of them trails.

**Stars.** All stars of Gaia DR3 brighter than G = 19.5 within 40 arcsec of every position, moved to the date of the position with their proper motion. The same for twelve control places around every position, six at 300 and six at 600 arcsec.
The distance of a star from a mark is the distance from the position, or from the line through the positions of the trail.

**Expected by chance.** For every star within 10 arcsec of a mark (3 arcsec if it is fainter than G = 17): how many stars at least as bright (plus 0.25 magnitudes) would lie as near by chance? That is the density of such stars times the area as near to the mark (at least 1 arcsec around it). The density comes from the
control places of the 60 nearest marks on the sky. Every mark keeps the star with the smallest number. If that number is below 0.01, the tables and the entry say that the mark has a star close by.

**Which objects can be named.** Those that were seen in one night only (all positions count here, also the coarse ones), since 1930: 6,718 objects with 7,000 marks. If an object was seen in several nights, one of them may be a star and the other one real.
Objects of three or more nights and those from before 1930 have hardly more stars close by than chance gives (`groups.csv`).

**Probability.** All marks of these objects are sorted into classes by three things:

1. the number expected by chance: eight steps up to 0.05;
2. the brightness: G minus noted magnitude (mean of the mark) lies between -2.5 and 1.5, or it doesn't, or no magnitude is noted. This window is wide, because old magnitudes are rough: more than half of the chance stars are in it, too;
3. how reliable such stars are at the observatory: the share of its marks with a star close by that chance doesn't explain, for stars nearer than 5 arcsec and farther ones apart, and for objects with one and with several marks apart. Ten marks of the average are added, so that a few marks don't decide. Four steps: below 75, 85, 93 percent, and above.

The control places are sorted in the same way. The probability that a mark is a star is the share of the marks of its class that the control places don't explain: 1 - (c + 0.15) / (n + 0.15), where n is the number of marks in the class and c the mean number at the twelve control places; the 0.15 keep small classes from reaching 1. `classes.csv` has all numbers.
If an object has several marks in its night, its probability is that at least one of them is a star. An object is named if it reaches 0.9.

"Is a star" and "goes back to a star" mean: at least one of the images that were taken for the asteroid is a star. The other image, if there was one, may be something else, such as a flaw of the plate.

## Controls

- **How often the star is there by chance.** The probabilities say: in 71 of the 1,539 cases. If the classes and probabilities found for the real places are used for the control places, 68 objects per place reach 0.9 (54 to 82). If they are made from one half of the objects and used for the other, 71 are expected and 67 found.
  If they are used for 12,379 positions of numbered asteroids, 95 reach 0.9, or 0.8 percent; of the lost objects it is 23 percent. The true number may be smaller, because many of the control places belong to marks that are stars anyway.
  The same comparison was made separately for near and far, bright and faint stars, for Nauchnyi and the other observatories, for single positions and trails, for every few years and for the 30 largest observatories. In no group of 20 or more named objects are more than 11 percent of the stars there by chance.
- **Another place taken as the measured one.** Each of the twelve control places takes the part of the measured place in turn, with the other eleven as controls, and all classes are made anew. No object reaches 0.9 then.
- **Other lost objects** (`groups.csv`). 162 that were found among the known asteroids (300 marks, 4 with a star close by, 7.4 by chance), 32 seen in three or more nights (225 marks, 6, 5.6 by chance), and 337 from before 1930 (370 marks, 11, 8.3 by chance). Those seen in two nights have 1,061 marks, 164 with a star close by, 27.1 by chance: there are stars among them, too, but they aren't named.
- **Real asteroids.** 12,379 positions of numbered asteroids, drawn at random from the same observatories and years. They have 88 stars of G 13 to 18 within 3 arcsec; the density of stars 25 to 40 arcsec from them would give 70. The lost objects have 1,202, and chance would give 95.
- **The motion of the stars.** Stars move by up to some arcsec in decades. For stars of G 8 to 18 near marks with one position that moved by 0.5 to 8 arcsec between the photograph and 2016 (984 stars whose place halfway lies within 15 arcsec of the mark), two places were compared: where the star stood in the year of the photograph and where Gaia saw it in 2016.
  How often stars lie at which distance was taken from stars that hardly moved. The ln likelihood for the year of the photograph is larger by 17.6. `motion.csv` has the numbers for other shares of the motion. The best is 0.75 of it; the full motion fits a little less well.
- **Brightness.** It is used for the probability, so it is no independent test for single objects. But where a magnitude was noted, stars close by that don't have it are much rarer than those that have it (93 marks, 50 by chance, against 1,203 and 62), as it should be if the star is what was measured.
  The stars that chance doesn't explain are 0.6 magnitudes brighter in G than noted (median; the middle half lies between -1.2 and 0.0), as expected for magnitudes from blue-sensitive plates.
- **Noted motions.** For 218 of the 6,718 objects the archive has a daily motion (columns 57 to 65, such as `0.6-  3+M`), mostly from Heidelberg and Nice. 62 of their 223 marks have a star close by, 6.6 by chance: the same share as for the others. So a noted motion doesn't prove that it was an asteroid.
- **Filed under another asteroid.** 217 of the named objects were once filed under an asteroid that has a number today (columns 57 to 63 of the line; the format of the center doesn't explain these old notes, so this is our reading of them). `first.py` asked JPL Horizons where it stood and how bright it was at that moment (`filed_under.csv`).
  In 156 cases it was less than one degree away, 17 arcmin in the median. Of these stars, 112 have the magnitude of the asteroid within one. Stars of other named objects of the same observatory and time would do so in 83 cases. For the asteroids that stood farther away, the note must have another reason.

## How many in all?

The sum of all probabilities is 2,044; for the control places it is 34 on average, because chance fluctuations count only if they are positive. That leaves about 2,000 of the 6,718 objects. It is more than the difference between the stars found close by and those expected (1,877 and 172), because marks with a weaker star count, too, each with its probability.
Another count needs no classes: within 20 arcsec of all 12,052 positions there are 4,509 more stars brighter than G = 19 than by chance, more than a third of the positions (`rings.csv` shows G 13 to 18). Several positions can belong to one star. Most of the excess ends at about 20 arcsec; between 25 and 40 arcsec the lost objects still have 5 percent more stars than the control places,
so chance may be that much larger than computed.

## When the rules were made

The excess was seen first in a simple count of stars within 3 arcsec. The classes, their limits, the limits for the brightness and the 0.9 were chosen after a look at the data. Then the shares of chance stars were compared in many groups of objects, and another AI agent, which hadn't seen the work before, recomputed the numbers with its own code and read the text, three times.
This led to stricter limits: a star must lie within 10 arcsec, or within 3 if it is faint; objects from before 1930 and those of two or more nights aren't named; the reliability of an observatory is taken for near and far stars apart. The versions named 1,571, 1,560, 1,647 and now 1,539 objects. With the final rules, the agent's code names 1,540 objects, 1,537 of them the same.

# The tables

- `stars.csv`: all 2,238 objects with a probability of 0.5 or more; the 1,539 with 0.9 or more are the named ones. `marks`: how many marks the object has; `marks_on_a_star`: how many of them have a probability of at least 0.5. The date and place are those of the first position of the best mark, copied from the archive (J2000); the noted magnitude is the mean of the mark.
  `star_ra`, `star_dec`: place of the star at that date. `arcsec_from_the_mark`: distance from the position or from the trail.
- `filed_under.csv`: the named objects that were once filed under an asteroid that has a number today: distance from it in arcmin, its magnitude V (both from JPL Horizons), and the star. `by_chance`: share of the other named objects of the observatory, from ten years before to ten years after, whose star would be within one magnitude of the asteroid.
- `groups.csv`: the objects that can be named and the others: marks with a star close by, and stars of G 13 to 18 within 3 arcsec of all their positions.
- `rings.csv`: stars of G 13 to 18 per 10,000 positions in rings of 1 arcsec: around the lost objects, around the control places (mean) and around the numbered asteroids, for which chance comes from their own stars at 25 to 40 arcsec; and how many times the number expected by chance that is (the chart, whose program leaves out points on the line between their neighbours).
- `classes.csv`: the classes and their probabilities.
- `motion.csv`: ln likelihood that the stars stood at the measured places when they had gone back this share of their motion (0: where they were in 2016, 1: where they were at the date of the photograph), compared with 0.
- `magnitudes.csv`: G minus noted magnitude for marks with a star close by, and the mean of the control places.
- `trails.csv`: for single positions, whether a star 5 to 10 arcsec away lies along the ecliptic, the way asteroids move, or across it; for trails, where along and across the trail the stars (G below 18.5) lie; and in how many trails with a star at one end there is another star at the other end, also with the trail turned around the first star.
- `observatories.csv`: marks with a star close by per observatory (objects that can be named). `decades.csv`: the same per decade, for all lost objects that aren't left out.
- `left_out.csv`: the objects left out, and why. `counts.json`: totals.
