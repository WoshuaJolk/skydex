# Dip-length test (written 31 Dec 2026 ~22:25 UTC, before any width is measured)
Physics: a single elongated body turning once per P_T gives two broad, roughly sinusoidal minima per cycle; each minimum's
full width at half depth is about 0.25 of the cycle. Mutual eclipses in a small binary are short: typically 0.05-0.15 of the orbit.
Measure, for all 37 census DET asteroids, in every census sector on disk: residuals from rep.prep (spin removed as in the census),
folded at the census pair period P_T into 80 phase bins, smoothed by a 3-bin running mean. Deeper dip = highest bin (fainter);
baseline = median of all bins; width = number of contiguous bins (circular) around the peak at or above half the peak-minus-baseline,
divided by 80. Per asteroid: median width over sectors that cover >= 3 cycles.
NARROW if the median width <= 0.15. Expected: known binaries NARROW; rotation impostors not.

## Result (31 Dec ~22:30 UTC), width_results.json
NARROW: known binaries 9/9, unexplained 12/15 measurable (incl. Hakkaisan 0.06, Ops 0.09), impostors 11/12.
The test does not separate moons from impostors. Likely reason: the census only passes signals that already look like narrow
paired dips (the search uses windows of 0.05-0.08 in phase), and broad rotation signals are removed by the spin fit, so
everything that survives is narrow. Reported as a failed discriminator; no claim is made from it.
