# For the reader of the pictures

**Please open nothing else in this project before you are done:** no plan, no other folder, no list of places, no notes of earlier sessions. Look nothing up by position.

For many of these circles a radio telescope measured hydrogen gas somewhere inside, not far from our own galaxy. **Is there a galaxy inside the circle that could hold such gas?**

Each picture `pictures/Gnnn.jpg` shows the same piece of sky three times, north up, east left, 210 arcseconds wide. The circle's radius is 90 arcseconds. Left: color. Middle: green and red light added and smoothed a little, black on white. Right: the same, smoothed much more, so that very faint wide smudges show. Look at each picture singly and full size, in the order of the names.

Write one letter for each picture into `answers.csv`, column `answer`:

| Letter | Meaning |
|---|---|
| G | a possible partner: a loose, fuzzy or lumpy patch, mostly blue, usually wider than about 8 arcseconds. It may be so faint that only the middle or the right panel shows it. A large galaxy counts too |
| E | nothing of that kind in the circle |
| U | there is something, but you can't decide |
| N | no picture, or a bright star or a flaw covers more than half of the circle |

**Don't count:** stars, small smooth red or yellow spots and tiny spirals (galaxies far behind), rings and glow around bright stars, straight lines, edges. In the right panel several small stars side by side can melt into one smudge: check in the middle panel.

`sure`: 1 (hardly), 2, 3 (very). For G and U also the place of the patch, in arcseconds from the center: `east_arcsec` (left is plus), `north_arcsec` (up is plus). `note`: a few words if you like.

There is no right number of any letter. Don't go back and change answers to make them fit. When every line has a letter, hand in `answers.csv` and say how long it took.
