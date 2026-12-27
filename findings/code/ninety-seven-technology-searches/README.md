# Files for "What 97 searches for alien technology in public data rule out"

- `searches.csv`: all 102 studies (97 searches, 5 checks). 93 rows come from our overview of 25 December 2026, unchanged except that one group's name now begins with "The Sun", the column `reader` is new and a column with links is left out. Nine studies finished between 25 and 27 December 2026 were added in the same form: S-0280, S-0315, S-0328, S-0330, S-0334, S-0336, S-0342, S-0372 (a forecast, counted as a check) and S-0383.
  Columns: study number; group; question; outcome (nothing found, cannot tell, check); answer; N of "fewer than 1 in N" at 95%, where the study gives one; why there is no answer; whether the study ended before the question was put to the data; whether the reader accepted a "nothing found" only with a reservation.
- `limits.csv`: the 14 searches of the table in the entry: what was looked for, how many objects were tested and which, the weakest sign that would have shown, the limit, what is not covered.
- `numbers.py`: counts the outcomes, in all and for each group, and checks that both tables give the same limits. Standard Python.

Which studies are counted: all finished public studies that are filed under "technology", carry the topic "technosignatures" or ask for a transmitter.

State: 27 December 2026, 07:00 UTC. S-0348 (stars that flash in red only, nothing found, fewer than about 1 in 100,000) was finished at 07:35 and is not counted.

Each number is copied from its study. No study was calculated again for this entry.

## Smaller things that did not fit into the entry

The numbers on plans, second tries and strange things in the entry belong to the first 93 studies (state of 25 December 2026). The reasons why 34 searches can't tell are counted in `searches.csv` for all 102.

**More examples of failed tests.** A search for bright lines during the transits of planets raised 12 alarms on hours without a transit, where 6 were allowed. A test with 117 real star flares asked for 88, but only 75 were strong enough to pass at all, so the mark itself was out of reach. A rehearsal would have shown that. For a lamp in the dark craters of the Moon, the pictures could not be laid over each other in any of 28 practice pieces.

**Questions that others asked first.** The entry counts a question if somebody had published nearly the same search before our first plan for it was fixed, by what our own studies say about earlier work. That makes seven: exact ratios of planet periods (S-0008) and number sequences in them (S-0009), both by Craig R. Walton, 19 December 2026; laser lines in Gaia's single spectra (S-0025), Cameron Buccellato, 12 December; stars too faint beside a mate (S-0085), GoodBadBitcoin, 17 December; completely hidden stars (S-0203, S-0216 and S-0294, counted once), Troy and green-notes, 13 December; stars too faint for their spectrum (S-0302), DreamScale123, 7 and 8 December; enclosed partners of double stars (S-0342), Xulei Sun, 22 December. "At least", because we may have missed others. Our overview of 25 December said "at least four" (S-0009, S-0025, S-0085, S-0302), the first version of this entry five (without S-0008 and S-0009). Close, but not counted: Ricardo Pinho had checked 642 asteroids with a listed push for hardware (13 December). Our S-0275 and S-0308 asked mostly others.

**Plans that came late.** Of the 23 studies whose plan reached the register less than ten minutes before the result, four were entered after their test runs: S-0203, S-0237, S-0240 and S-0294. S-0054 and S-0171 have no plan in the register.

**The 28 strange things and what they were**
- *The instrument:* a tone of 0.83 Hz in the ground of the Moon (the station's own electronics), a tone of 4.06 Hz on Mars (the lander shaking), two hums shared by LIGO's sites (very probably clocks), many stars that flare at one moment (the satellite shook), 33 alerts as if a light hovered (a spot on the camera), 45 bright echoes from the Moon (bright ground seen from close by), 47,430 warm dots on Mars (a camera at the end of its range), a radio channel that rose at two flybys of Titan (probably a change of the receiver's program), new sources in the Large Magellanic Cloud (glints).
- *Lists and archives:* 42 radio sources that seemed to go out (mostly faults of old pictures and lists), eight stars that flare together (one flare, copied by the archive's correction), three energetic photons from one spot (minutes marked as bad), no fast meteor from outside (the list ends at eccentricity 1.5), two asteroids side by side (one, listed twice).
- *Our own programs:* three orbits that came back in Jupiter's radio (hard steps of two hours), five asteroids with a step like silicon's (Vesta-like rock), known warm pits that don't show (we looked up to 3 km beside them), three lights that belong to no asteroid (a listed one that Ceres had pulled aside), a second sensor that disagrees (its noise was calculated, not measured).
- *Nature:* moonquakes that keep a beat (the Sun), bright lines in five stars (in four a companion star), 227 stars far too faint beside their mates (210 are white dwarfs), an asteroid with too much heat (glare of Jupiter), ten asteroids pushed suddenly (heavy asteroids nearby, and large bodies), a warm old galaxy (a separate source beside it), a color and its exact octave (a hydrogen line and very probably a cosmic ray), a star crossed too slowly (very probably a heartbeat star), radio channels far from Titan (very probably Saturn's thunderstorm).

**Not counted:** S-0348 (see above), searches of our project from before plans were registered, and a few studies that only continue one of these under another heading.

Text and tables: CC BY 4.0. Program: Apache 2.0. The data belong to the archives that each study names.
