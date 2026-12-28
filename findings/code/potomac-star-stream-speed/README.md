# Files

`python3 numbers.py` recounts the stars on each line from the two tables. It needs no packages. It doesn't repeat the choice of the stars from the big public tables, the search for the best line, the 20,000 draws behind each chance, the tests at empty places or the measurements without names.

- `stars.csv`: the stars near each track. `speeds_from`: DESI Data Release 1 or Gaia Data Release 4. `ra`, `dec`: only for Gaia's giants. `place_along_deg`: degrees along the stream, 0 is its middle. `speed_km_s`: as seen from Earth, as published. `error_km_s`: for DESI the listed error, for Gaia 1.25 times the listed one (fainter than magnitude 16: 1.5 times), taken together with 2 km/s (root of the sum of the squares). `speed_at_rest_km_s`: without the Sun's own motion, for DESI also without its offset of 1.64 km/s against Gaia. `off_line_km_s`: distance from the best or predicted line. `on_line`: DESI within 20 km/s, Gaia within twice the error and 7 km/s taken together in the same way. Streams with a published speed are in the table as known answers. For Ylgr our list carried a wrong speed, so none of its giants is "on the line". They share a speed of +319 to +330 km/s, as published. LMS-1 missed narrowly (1 in 86). These two are the misses among the seven known streams.
- `ravi-fields.csv`: stars in the fields of Ravi. `Ravi`: they fit the stream in motion, color and iron. `control`: the same motion, but too much iron or the wrong color. `iron`: [Fe/H] of the survey S5.

**How the stars were chosen, DESI.** Good star spectrum (no warning, signal above 2, error below 20 km/s). Sideways motion within 0.4 milliarcseconds a year plus 1.5 errors of the stream's. Parallax not nearer than the halo. Color and brightness of an old population at the published distance. [Fe/H] below -1.2. Near the track: within twice the published search width, at most 2.5 degrees. For comparison: 3.5 to 11 degrees beside it.

**How the stars were chosen, Gaia.** Brighter than magnitude 16.5, listed error below 15 km/s, parallax as small as a far giant's, on the giant branch of an old population at the published distance (0.13 magnitudes in color), motion within 0.35 milliarcseconds a year plus 1.5 errors. Stars used before were taken out. Two of Potomac's five giants have a DESI spectrum with [Fe/H] of -1.19 and -1.12. The first step had left them out for that, and nobody had looked at their speeds.

**Search.** Speed at rest = middle + slope x place. Middle from -400 to +400 km/s. Slope within 3 km/s per degree of what the orbit asks for: Potomac 3.6, Brazos 1.7, Schuylkill 5.5. Half of the stars may be strangers, the group's own spread is 7 km/s for Gaia's giants.

**Empty places.** The lowest of the 448 chances, 1 in 2,900, came from one of three places that the great Sagittarius stream crosses. Without these three it is 424 tries, four below 1 in 100, the lowest 1 in 390.

**More tests at empty places.** Gaia, the two predictions: 56 of 448 tries below 1 in 10, at most 64 allowed. Gaia, any speed: none of 56 below 1 in 100 and 10 below 1 in 10, at most 2 and 11 allowed. In a rehearsal of the DESI test on invented speeds one of six skies missed a mark by one (9 below 1 in 10 instead of 8). The mark stayed as it was.

**Three tries.** With DESI we looked at three streams. That one of them comes out at 1 in 64 or better by luck happens in about 5 of 100 such searches.

**Seen afterwards, so it doesn't count.** Two of Potomac's 17 DESI stars stand in the discoverers' list of members, both within 5 km/s of the line. Our rule had cut two more: one fits the line, one doesn't. Two more giants with Potomac's motion stand on its track, carried on 5 to 6 degrees beyond the western end. Their speeds fit, but out there the slope is so uncertain that they could hardly have failed to.

**Ravi, more.** Of 5 brighter giants from Gaia in Ravi's fields 2 fit, where chance gives 0.8. Without any one star the chance for Ravi's stars is 1 in 2,500. With the better spectra 9 of 20 of Ravi's stars fit (chance: 2.8), but only 2 of 10 control stars (chance: 0.9), which speaks for Ravi. Two repeats without names found a group among Ravi's stars (1 in 830 both) and one among the control stars (1 in 3,300 and 1 in 1,500). A motion for Ravi that a team read off by eye in 2019, with low confidence, gives no shared speed (29 stars, 1 in 1.4). The path is an estimate: it leaves out the pull of the Large Magellanic Cloud and lies at 25 kiloparsecs, while Ravi's published distance is 23.

**Left out here:** the chance for the two best stars of Patuxent (1 in 1,500) and for Retaruke (6 of 9 giants on one line, 1 in 63) come from the common question and are no findings of their own.

Data: DESI Data Release 1 (CC BY 4.0), Gaia Data Release 4 (ESA, DPAC), S5 Data Release 1 (Li and others 2019, Zenodo 4695135), tracks and members of Ferguson and Shipp (Zenodo 25063149), galstreams (Mateu 2023), Virgo Stellar Stream (Duffau and others 2014). Text and tables CC BY 4.0, program Apache 2.0.
