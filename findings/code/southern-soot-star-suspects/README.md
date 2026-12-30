# Files for the nine southern soot star suspects

`python3 recount.py` works out the counts, the falls and the chance of wrong finds again. It needs plain Python 3 and nothing else.

- `stars.csv`: 38 of the 983 southern suspects: the 12 that others had suspected, the 10 others that fall suddenly, and the 16 known soot stars that do.
  - `star` is the number in the list of Tisserand and others (2020). Places are in degrees, J2000.
  - `bright_level_g`: Gaia's magnitude in good times. One day in twenty was brighter. `falls_by`: how many magnitudes fainter the deepest point is. `days_seen`: on how many days Gaia saw the star.
  - `dust`: whether the warm dust goes on glowing while the star is dark, from the satellite NEOWISE. `dust_slope`: by how many magnitudes the dust fades when the star fades by one. The limit for "glows on" is 0.20.
  - `suspected_before_by`: who called it a soot star before. Everybody in the table also stands in the list of Tisserand and others, who chose by infrared color.
  - `type_in_vsx`: RCB is a soot star, RCB: a possible one, M a Mira star, SR and L other pulsating giants, RVB a pulsating star with a dust ring, ZAND a pair that shares gas. VSX is the index of variable stars. `label_in_gaia` is the word that a program gave in Gaia's fourth release.
  - `finer_spectrum`: what our study of Gaia's finer spectra says about the star. "Too weak" means no answer.
- `tests.csv`: the tests on stars of known kind, with the marks fixed before.
- `counts.csv`: how many of the 983 are left after each step.

## The rule

It was built on one half of the stars of known kind and tested once on the other half, before any southern star was opened.

1. The star stands in Gaia's table of strongly changing stars, and size and shape of the change fit.
2. It falls suddenly, or it has a ceiling that it keeps coming back to.
3. Its dust goes on glowing.
4. Carbon in Gaia's small spectra. This step was dropped, because its test was missed.

A star that passes 1 to 3 gets the words "hides behind dust: soot star or young star", and no more.

Data: Gaia's fourth release (ESA), NEOWISE (NASA), VSX (AAVSO) through VizieR. Our tables: CC BY 4.0.
