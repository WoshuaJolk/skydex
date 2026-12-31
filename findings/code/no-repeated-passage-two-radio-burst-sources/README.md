# How the rows of flashes were compared

`python3 check.py` counts the numbers for FRB 20201124A again: plain Python, no packages, no network, about 20 seconds.

**For both sources** you need the list of FRB 20121102A. It isn't attached because its paper carries no license that lets us pass it on. Load the paper from https://arxiv.org/pdf/2107.08205v2 (15 MB), turn it into text with any program (we tried pypdf and PyMuPDF, both give all 1,652 rows), and run `python3 check.py paper.txt`. About 30 seconds. A table with the columns number, time in days and dispersion works too.

`flashes-frb20201124a.csv` holds three columns of table A.1 in Y.-K. Zhang, P. Wang, Y. Feng and others 2022 (https://arxiv.org/abs/2210.03645, CC BY 4.0): the number of the flash, its time (Modified Julian Date at the center of the Solar System, at 1.5 GHz) and the dispersion used for that day. Nothing was changed.

## Words used here

- **Flash:** one line of the printed list. Flashes less than 0.1 s after the one before count as one. That leaves 1,329 of 1,652 and 690 of 881.
- **Row (passage):** the flashes in the 30, 100, 300 or 1,200 seconds after a given flash.
- **Came back:** after another flash, at least 1 second later, other flashes stand at the same gaps, within 9 thousandths of a second. At least three must, so with the first flash four come back.
- **Points:** minus the logarithm of the chance to get so many matches or more. If the two rows hold n and m flashes in w seconds, chance gives n x m x 0.018 / w matches (Poisson statistics). 10 points are 1 in 10,000 million for one pair of rows. The longer list has 880,000 pairs.
- **Mark:** at least 10 points, and more than all 100 lists without a repeat. Fixed before the lists were opened.
- **Shuffled list:** the gaps change places in blocks of ten, inside each session. The pauses in listening, the busy and quiet minutes and even a steady beat stay.
- **Dispersion:** gas on the way delays low radio frequencies. The first paper took that out with a value of its own for each flash, and the errors of these values move the times typically by 1.5 thousandths of a second, at most by 12.5. So each time goes back to one value for the whole list. With the times as printed the answer is the same.

## Result

| | FRB 20121102A | FRB 20201124A |
|---|--:|--:|
| Flashes, compared | 1,652, 1,329 | 881, 690 |
| Sessions with flashes | 41 | 4 |
| Listening (from the papers) | 59.5 hours, 29 August to 29 October 2019 | 4 hours, 25 to 28 September 2021 |
| Separate stretches with ten or more flashes in 100 / 300 / 1,200 s | 0 / 12 / 71 | 34 / 23 / 11 |
| Best match | no four flashes | 6 flashes within 1,200 s, 5.0 points |
| 100 shuffled lists, highest | 7.0 (99 have no four) | 6.9 |
| Pairs of rows with two or more flashes back, seen (chance) | 7 (4) | 2,484 (2,486) |
| Pairs of rows with three or more back, seen (chance) | 0 (0.01) | 189 (213) |
| One fixed delay for all flashes: best, mark 11 | 6.4 | 6.3 |

The count was made twice, by two programs. The second was written from the description alone. Its author had seen the results of the first, but not the program. Both give the same stretches, the same best match and the same best delay. The first program's shuffled lists reached 7.7 (98 of 100 without four) and 7.1, one of its hundred read the second row backward.

After joining only flashes closer than 0.02 s, or with a tolerance of 5, 15 or 25 thousandths of a second, or with another middle of the radio band (1.1 or 1.4 GHz), the best match stays at "no four flashes" in the first list and at 6 points or less in the second.

## Rows hidden on purpose

A row is "found" if a match with 10 points or more sits on it.

**Before the count, with made-up rows** (first program; 12 or 20 flashes in 20, 80, 250 or 1,000 s, each caught by the telescope or not):

| Flashes back | FRB 20121102A | FRB 20201124A |
|---|--:|--:|
| 10 or more | 262 of 262 | 248 of 248 |
| 8 or 9 | 90 of 90 | 83 of 87 |
| 12 sent, each caught with 80 in 100 both times | 110 of 120 | 93 of 115 |

**After the count, with real stretches** (second program): some flashes of a real stretch with ten or more, picked by lot, come back at another moment of the listening time. Single times scatter by 2 thousandths of a second.

| | FRB 20121102A, 300 s | FRB 20121102A, 1,200 s | FRB 20201124A, 100 s | FRB 20201124A, 1,200 s |
|---|--:|--:|--:|--:|
| Ten back | 96 of 96 | 142 of 142 | 102 of 102 | 140 of 143 |
| Six back | 143 of 144 | 142 of 142 | 93 of 136 | 73 of 143 |
| Ten back, scatter 5 thousandths of a second | 93 of 96 | 142 of 142 | 87 of 102 | 61 of 88 |
| Ten back, scatter 10 thousandths of a second | 69 of 96 | 97 of 142 | 25 of 102 | 29 of 88 |
| Ten back, sender's speed changed by 3 km/s | 240 of 240 | 284 of 284 | 272 of 272 | 245 of 275 |
| Ten back, changed by 10 km/s | 240 of 240 | 88 of 142 | 272 of 272 | 44 of 143 |
| Ten back, changed by 30 km/s | 148 of 240 | 29 of 284 | 271 of 272 | 8 of 275 |

`check.py` repeats the lines "ten back", "six back" and "10 km/s" for 1,200 s.

## What it doesn't show

- **Whether the gaps are pure chance.** Neighboring gaps may well hang together, as other papers say. Here only rows that come back count.
- **A lens with a long delay.** Copies at one fixed delay would stand out in the first list if 1 flash in 100 had one, up to a delay of 15 minutes (first program), in the second if 1 in 20 had.
- **Anything about all such sources.** Two are too few.
- **A steady beat.** D. Li and others (2021) looked for one in FRB 20121102A and found none.
- **Three more lists.** 11,553 flashes of FRB 20240114A (https://arxiv.org/abs/2507.14707), 1,863 of FRB 20201124A from another month (https://arxiv.org/abs/2301.01429) and 1,076 of FRB 20220912A (https://arxiv.org/abs/2304.14665). They lie at the Science Data Bank, whose download server refused our program, and the papers don't print them. The longest has 157 stretches with ten flashes in half a minute, if a made-up copy with its rate is a guide (first program). The two lists counted here have 4.
- Both papers say that the times are corrected to the center of the Solar System. We couldn't check that from the lists.

## What check.py doesn't count again

The made-up rows, the test for one fixed delay, the lines with other scatter, speed or shorter rows, and the hours of listening.
