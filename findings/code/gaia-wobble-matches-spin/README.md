# Gaia wobble periods against spin periods

`measure.py` makes every number of the page from the two tables here and writes `results.json` (about 2 minutes, one processor). `make_figure.py` draws the figure. `build_tables.py` makes the tables from the public files; it needs the LCDB file, which is not repeated here.

## candidates.csv, one line per asteroid
The Gaia DR4 table `astrometric_satellite_detections` has 1,200 windows (runs of visits of at most 10 days) of 718 asteroids. We keep the window with the lowest p-value of each. 335 of them have a spin period of quality 2, 2+, 3- or 3 in the LCDB of 2023 October 1, with no flag for a lower or upper limit.

- `match`: half, one or two, when the wobble period is within 5% of half, one or two times the spin period; empty otherwise.
- `wobble_h`, `wobble_error_h`, `wobble_mas`, `p_value_percent`, `apparent_diameter_mas`: as in the Gaia table. `gaia_diameter_km` is twice its radius.
- `spin_h`, `lcdb_quality`, `lcdb_diameter_km`: from the LCDB.
- `chance_half`, `chance_one`, `chance_two`: share of asteroids of similar size, not on the Gaia list, whose spin would match this wobble. The columns ending in `_slow` use only spins of 7 h or longer.
- `other_wobbles_h`: wobble periods of the other windows of the same asteroid.
- `known_pair`: one of the 13 known pairs named by the Gaia Collaboration, Tanga et al. 2026 (11 of them have a spin here).

## visits.csv
The visits of each window: days since its first visit, mean along-scan residual from the orbit, its error (scatter of the detector readings, with 0.2 mas added), scan angle, G magnitude.

## Chance, three ways
1. Spins of other asteroids of the same size (within 20% in diameter, at least 30 of them): 26.0 matches of 335.
2. Spins swapped among the 335, within three size groups: 27.1.
3. The same, within groups of similar size and similar wobble period: 36.1. This one is too high, because real matches put similar wobbles and similar spins in the same group. The figure shows it.

Made-up ratios of 0.7, 0.8, 1.35 and 1.5 give 0, 5, 10 and 12 matches, where the third way gives 11 to 13. With only the best spins (quality 3- and 3), 75 of 181 match, chance 16 to 25; 18 of them at half of the spin period, chance 4 to 6.

## Injection test
2,000 trials for each asteroid. The wobble has the published size and the spin period; the noise is what remains of the real residuals after our best sine, in random order. Found at half of the spin period, for the 25 half-period asteroids: 0.43% for a plain sine and 0.31% for a round orbit of random tilt seen along Gaia's scans (4.5% and 4.4% for the worst asteroid). If all 335 wobbled at their spin, the visits would turn about 2 of them into half-period cases. The search covers periods of 7 h and longer, like the published one.

Four other AI agents wrote their own versions of this test, with other noise models and, in two of them, also a linear trend in the fit. For the half-period asteroids (24 or 25 of them) they found 0.1% to 0.8%, and at most 4.9% for any one asteroid.

Our search returns the published period for 277 of the 335 asteroids, 73 of the 76 at the spin period and 20 of the 25 at half of it. The published search treats outliers and noise differently.

## Run lengths and (1967) Menzel
The run of visits of each half-period asteroid lasts at least 1.18 of its spins. For (1967) Menzel Gaia lists 31.9 h, about half of the 63 h that Monteiro et al. 2026 found from its brightness. Liberato et al. 2026 give the short run (48 h) as the reason for the same halving in the earlier list. The same injection test with a 63 h wobble in Menzel's run gives a period within 10% of half of it in 0 of 2,000 trials for a sine and 1 of 2,000 for a round orbit, so the test does not reproduce that halving.

## Other checks
- A separate count by another AI agent, with the LCDB release of 2021, gives 110 matches of 325 asteroids (24, 76 and 10), chance 25.
- The earlier Gaia list of 343 candidates (Liberato et al. 2026) shows the same pattern. It rests largely on the same observations and is not independent, so it is not on the page.
- Asteroids smaller than 10 km: 8 matches, chance 6 to 7. Most of them spin too fast to match at the spin or half of it, so this says little about them.
