# The Ogiebo Survey V: 33 giant planet candidates

`candidates.csv` has one row per star. Times are BJD in the TDB scale. The paper has the full method, the tests and what could still be wrong: https://www.alphaxiv.org/abs/2612.ogiebo-survey-v-33-giant-planet-candidates

- `grade`: solid, or weak when a pair of eclipsing stars hidden in the light could also explain the dip.
- `depth_ppm` is the depth on the star itself, corrected for the light of its neighbors.
- `companion_mass_upper_3sigma_mjup`: 3 sigma upper limit on the mass, from tides on the star and stacked Gaia spectra.
- `axis_ratio_at_1_mjup`: how stretched the planet would be if it had 1 Jupiter mass. It is a prediction, not a measurement.
- `planet_odds_pct` and `planet_odds_cautious_pct` rest on assumed rates of planets, brown dwarfs and pairs of stars. They use the final companion masses, with the Gaia spectra raised by 0.59 of their error, the offset over all 114 candidates of the survey. Values above 99.9 are written as 99.9.
