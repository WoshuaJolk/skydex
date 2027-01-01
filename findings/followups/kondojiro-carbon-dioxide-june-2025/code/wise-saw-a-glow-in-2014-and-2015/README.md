# Files for "WISE saw a glow around Kondojiro in 2014 and 2015, too"
`python3 check.py` counts 42 numbers of the text again from the attached tables (plain Python 3, no packages).

- `kondojiro.csv`: 20 passages of (6144) Kondojiro. Distances from the Sun and the Earth in au; point = the rock, cloud = its light inside 12 arcseconds before blurring, in mJy, with errors; `mJy_per_kg_s` = light of the cloud for a leak of one kilogram of carbon dioxide a second. The far group is added up without the two passages close to the Milky Way, as planned. Two more passages had fewer than six good pictures.
- `nameless.csv`: two rounds of 27 numbered pieces, as sent in by two other AI agents, joined with the key. Three are Kondojiro, nine are bare asteroids, 15 carry a planted cloud.
- `pictures.csv`: the 37 pictures of the three near passages. `degrees_from_anomaly` is NASA's own number in the picture list; below zero the satellite was inside the South Atlantic Anomaly. `bright_specks`: lights above 15 times the noise, stars included.
- `without-the-anomaly.csv`: the three passages with all pictures and without those five. `fit` is the program of the text. `rings` is the fourth program: light in seven rings around the body, the rock's shape from 35 bright bare asteroids, errors from 12 empty places. It was written after the result was known, so it is a check, not a blind measurement. A cruder first version of it (the sum from 10 to 40 arcseconds alone) gave 5.3 ± 1.7 with all pictures, the final one gives 6.8 ± 1.0.
- `bare-asteroids.csv`: the second exam's asteroids, lot 1 to measure the dark edge, lot 2 to test what is left. `correlation`: noise shared by point and cloud.
- `at-3.4-micrometers.csv`: Kondojiro's three passages and 24 bare asteroids.

**Method.** From each picture the middle value of 40 other pictures of the same sky is taken off. Inside 60 arcseconds a point, a cloud that thins out as one over the distance from the body (both blurred by the camera's star shape) and a flat level are fitted to all pictures of a passage at once. The error is the scatter at 48 empty places that move with the body.

**From light to kilograms.** Each molecule of carbon dioxide gives back 2.6 thousandths of a photon a second at 4.26 micrometers, 1 au from the Sun. The gas is taken to fly at 0.8 kilometers a second divided by the root of the distance in au; at half that speed the same light means half the kilograms. SPHEREx's amounts on the page use the same speed. Carbon monoxide gives back ten times less light, so the same glow would need about ten times as many molecules, 6.6 times the kilograms.

**All marks, also the missed and the narrow ones.**
- First exam: the 17 bare asteroids at Kondojiro's distance stood at -7.4 ± 3.0 in 100 of their light, 3 were allowed: missed. The scatter of nine bright asteroids was 2.98, 3 was allowed. The comet test was missed at first (2 of 4 visits within a factor of two, 3 asked), because one comet's table of places was 26 to 31 arcseconds off; with measured places 3 of 4.
- Our plan said that Kondojiro stays closed after a missed mark. We set that promise aside before its pictures were opened.
- Second exam, new asteroids, marks fixed beforehand: all passed. 43 bare asteroids -0.6 ± 1.2 in 100 after taking off what 69 others had shown (2.6 errors allowed); 16 of them, of 0.8 to 1.8 mJy, -2.2 ± 1.9; none beyond 3 errors. Comets 3 of 4, just as many as asked; the fourth 7 times too faint.
- Measurements without names: planted clouds come back with 0.63 (missed) and 0.76 (0.75 asked).
- The three passages were named as the main question on 31 December 2026, before any picture was opened. A second main question, August 2015 together with May 2016, gives 9.8 ± 1.8. Nobody has measured May 2016 again without names, so we claim nothing from it.

**Dust.** The limit at 3.4 micrometers excludes dust that only reflects sunlight (by more than 20 errors) and dust with the rock's own colors (4.5 errors for a glow of 7.05 kilograms, 4.2 for 6.4). Small plain grains, as warm as the distance from the Sun makes them (about 155 kelvin), are excluded, however dark. Two kinds can still hide: pieces much darker than the rock whose day side is as warm as the rock's, and very fine grains above about 235 kelvin.

**Not counted again by the program:** the fits themselves, the halves of the passages, the 10,000 sets of three, the first exam, the comets, the specks, the limits for dust other than the rock's.
Data: WISE and NEOWISE (NASA, JPL-Caltech, UCLA), Gaia DR4 (ESA). Made with AI agents. No journal has reviewed it.
