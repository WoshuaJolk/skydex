# The run of big close asteroids, 2027 to 2029

`python3 run.py`, then `python3 figure.py`. Each takes a few seconds. They need Python with numpy, pandas, matplotlib and pillow.

| File | What it is |
| :--- | :--- |
| `run.py` | Gets NASA JPL's list of close passes, counts the big ones and works out the luck |
| `big-close-asteroids.csv` | The 11 passes |
| `figure.py` | Draws the picture |

## How the answer depends on the limits

"In the run" means 7 August 2027 to 13 April 2029. "Luck" is how often that many passes would fall in one 20-month window if the same number were scattered at random over the 301 years. One LD is the Moon's average distance, 384,400 km.

| Width at least | Within | Passes, 1900 to 2200 | In the run | Best other 20 months | Luck |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 300 m | 1.05 LD | 11 | 3 | 1 | 1.5% |
| 300 m | 2.5 LD | 50 | 4 | 3 | 11% |
| **340 m** | **1.05 LD** | **11** | **3** | **1** | **1.4%** |
| 340 m | 2.5 LD | 41 | 4 | 3 | 5% |
| 400 m | 1.05 LD | 9 | 2 | 1 | 34% |
| 400 m | 2.5 LD | 34 | 3 | 3 | 38% |
| 500 m | 1.05 LD | 4 | 2 | 1 | 7% |
| 500 m | 2.5 LD | 19 | 3 | 2 | 8% |
| 700 m | 1.05 LD | 3 | 2 | 1 | 3% |
| 700 m | 2.5 LD | 12 | 3 | 1 | 2% |

Apophis, 340 m in JPL's list, drops out of the rows from 400 m up.

## Known gaps

- The limits were chosen after the run was seen, so the 1.4% makes it look rarer than it is.
- Four of the 11 widths are guesses from brightness, with 14% of light reflected: 1998 KJ9, 2011 MD5, 2019 CD2 and 1999 AN10. The 2022 Apophis report gives 650 to 1,000 m for 1999 AN10.
- The list holds known asteroids only. More will be found.
- 2023 GQ2 (about 380 m) could also come within the limit in November 2193, at the 3-sigma edge of its orbit.
