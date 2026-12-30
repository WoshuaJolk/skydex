# Notes to the follow-up on the 19 near-Earth asteroids

`python3 recount.py` counts the numbers of the text again, from the attached tables and the page's own `detections.csv`.

## The two ways to the three asteroids

1. **By time and place.** `find_tracks.py` reads the Minor Planet Center's public file of isolated tracklets (minorplanetcenter.net/iau/ITF/itf.txt.gz) and looks for the page's dots among the lines of Rubin's station, X05. Times agree within 0.04 seconds. Places agree within 0.01 arcseconds for NE01 and NE11, and within 0.22 for NE17 (middle value 0.05). Our copy was loaded on 23 December 2026 at 00:42 UTC. Its SHA-256 begins with 62bfb2abbc0c0876.
2. **By Rubin's own numbers.** `ask_mpc.py` asks the center's open service "Where are my observations" about the tracks found that way. The answer names Rubin's measurement number of every dot, and these are the numbers in the page's `detections.csv`. It also gives the day of sending (the time in the center's submission number) and the status: I means "in the file of isolated tracklets". We asked on 30 December 2026 at 00:53 UTC. The table shows that moment; a later answer may differ.

The five tracks hold 337 dots. 331 are on the page, six are not (one more in each track of NE01, two more in each of NE11).

Lead 104 of the page's `single-night-leads.csv` has no measurement numbers there. We matched it by its middle place (within 0.02 degrees), its day and its speed (0.467 and 0.468 degrees a day).

## The orbits

`refit.py` starts from a straight line at three guessed distances (0.6, 1 and 1.5 times the page's), and fits place and speed with the pull of the Sun, Earth, Moon, Venus and Jupiter. Every dot has the same weight. The errors come from the scatter of the dots alone, so the true ones are larger. `typical_miss_arcsec` counts both directions on the sky together.

As a test the same program fitted the page's `controls.csv`, the dots of three known asteroids. The start was 100 million km for all three (times 0.6, 1 and 1.5). `orbits-known.csv` compares the result with NASA's values from the page's README.

## Terms

We found no terms of use for the file or the service on the center's documentation pages. So we attach no places or brightnesses from them, only track names, measurement numbers, days, status and counts.
