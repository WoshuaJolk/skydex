# Files for the search for missed type Ia supernovae in the Milky Way

`python3 recount.py` runs for a few seconds. It needs plain Python 3 and nothing else. It finds the rises again from the samples, checks the limits against the practice years, works out the table of shares and the expected number of missed explosions, and plants made-up explosions itself.

- `samples.csv`: 442 samples. `counts_per_second` is the rate that is exceeded a quarter of the time, in the brightest detector. `rise` is how far it lies above the middle of the samples 240 to 480 days before or after, whichever gives more. `least_rise_of_samples_in_a_row` is the lower rise of this sample and the next; for INTEGRAL it is the lowest of all within 40 days. `limit` is the limit of the satellite. Empty: too few samples around it.
- `noticed-by-half-year.csv`: share of made-up explosions that the search noticed, by the time of the explosion. `run_1` and `run_2` are two runs with other random numbers, 200 explosions each. `ordinary` is 0.6 suns of nickel, `weak` 0.3, `very_weak` 0.05. `A` and `B` are two pictures of the Milky Way: A is a thin disk with a scale of 2.6 kiloparsecs and 15 of 100 stars in the bulge, B a wide disk with 3.5 kiloparsecs. The table in the entry takes the lower one. The last half year, July to December 2026, can't be judged yet and isn't in the table.
- `glow.csv`: the computed glow in counts per second and cm² at 8.5 kiloparsecs, by days since the explosion, for each satellite.
- `compton-1997-detectors.csv`: how far each of Compton's eight detectors rose on the three days of 1997, in counts per second.
- `compton-orbit.csv`: height of Compton's orbit at each sample, with the rates of its brightest and faintest detector.

INTEGRAL's samples have only the day here, not the hour. So 50 of its 274 rises come out slightly different from the column `rise`, because a neighbor slips over the edge of the window of 240 to 480 days. The result doesn't change.

The program's own count of made-up explosions is simpler than the search: one mean area for each detector and direction, no shadow of the Earth, and the light is added to the finished samples. For ordinary explosions it agrees with the search from July 1990 on, within 5 of 100. In the first half year it gives 94 instead of 85. For weak and very weak ones it mostly gives more, for example 52 instead of 35 of 100 very weak ones since 2004. The entry uses the lower numbers of the search.

The program doesn't work out again: the way from the satellites' records to the samples, the computed glow, the tests with a known gamma-ray burst, the test with the shadow of the Earth, the fit for the summer of 2002, the missed test with Konus, and anything about Ulysses and NEAR. Their records are public and too large to repeat here.

Credit: Compton (BATSE), INTEGRAL (SPI shield) and Fermi (GBM) through NASA's HEASARC; Ulysses (gamma-ray burst experiment, K. Hurley) through NASA's CDAWeb; NEAR through the Planetary Data System. Rate of 1.4 a century: Adams and others 2013 (arXiv 1306.0559). Our tables: CC BY 4.0.
