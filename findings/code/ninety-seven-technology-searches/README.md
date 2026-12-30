# Files for "What 132 searches for alien technology in public data rule out"

- `searches.csv`: all 146 studies (132 searches, 14 side studies). 93 rows come from our overview of 25 December 2026, nine studies finished between 25 and 27 December, and 44 (35 searches, nine side studies) between 27 December, 07:00 UTC, and 30 December, 12:45 UTC.
  Columns: study number; group; question; outcome (nothing found, cannot tell, side study); answer; N of "fewer than 1 in N" at 95%, where the study gives one; why there is no answer; whether the study ended before the question was put to the data; whether the reader accepted a "nothing found" only with a reservation.
- `limits.csv`: 31 of the searches: what was looked for, how many objects were tested and which, the weakest sign that would have shown, the limit, what is not covered. The first 14 stand in the table of the entry. The next seven stood there until 30 December 2026: S-0085, S-0334, S-0025, S-0383, S-0336, S-0299, S-0243. The last ten are new.
- `numbers.py`: counts the outcomes, in all and for each group, and checks that both tables give the same limits. Standard Python.
- `chart.py`: draws the picture of the entry from `limits.csv` (needs matplotlib).

Which studies are counted: all our own finished public studies that are filed under "technology", carry the topic "technosignatures" or ask for a transmitter. Studies by people outside the project are not counted, even where the question is alike.

State: 30 December 2026, 12:45 UTC. Each number is copied from its study. No study was calculated again for this entry.

## What changed on 30 December 2026

- 44 studies are new. Two groups got wider names, because Venus and flashes of light came in. "Checks of odd data" is now "Side studies": checks of odd data, tests of methods, and questions about our own radio signals.
- The 97 older searches were compared with their pages of 30 December. All 31 limits and all outcomes are the same. Two answers have new words, because telescopes on the ground were asked in the meantime. S-0001 (asteroids that shine by their own light): one of the two that came through fades like an ordinary rock, for the other that can't be told, and the study now counts as accepted with a reservation. S-0299 (asteroids that steer): the strongest of ten sudden pushes, the one that rested on few looks, wasn't real.
- "Cannot tell" also stands for two studies that give a valid upper limit but did not finish their search: S-0492 (warm star clusters) and S-0715 (the Large Magellanic Cloud). Both missed a test, and the list of the search stays closed. Because the upper limits come from the data, they are not marked as "ended early".
- Two conversions: the N of S-0409 is 1 divided by its limit of 3.4%, the N of S-0565 is 311 stars divided by the 11 that may have been pushed.

- **Later that day: 43 instead of 37 searches that others asked first.** Six are new in the count: S-0007, S-0023, S-0257, S-0261, S-0299 and S-0521. See "Questions that others asked first". No limit and no outcome changed.

## Smaller things that did not fit into the entry

The 28 strange things in the entry belong to the first 93 studies (state of 25 December 2026). The numbers on plans are counted for all 146: from the time when the register received the first plan to the time when it received the first result. The reasons why 44 searches can't tell are counted in `searches.csv`.

**Second tries.** Ten of the first 93 studies were second tries with a repaired method or other data, each with its own plan. Seven of them ended with an answer.

**More examples of failed tests.** A search for bright lines during the transits of planets raised 12 alarms on hours without a transit, where 6 were allowed. A test with 117 real star flares asked for 88, but only 75 were strong enough to pass at all, so the mark itself was out of reach. A rehearsal would have shown that. The rule for dark stars inside shells accepted 15 of 88 planted shells, where 40 in 100 were asked for. For a lamp in the dark craters of the Moon, the pictures could not be laid over each other in any of 28 practice pieces.

**A laser that a rule should find.** The rule in the entry's Discussion was published for another spectrograph, and we rebuilt it. It found the observatory's laser on 7 of 21 nights, and on none after the light of the sky, and the laser with it, had been taken off. A laser as bright, planted as if it came from the star, was found at 28 of 105 places.

**More open things,** none of them a candidate: two regions whose stars seem to have brightened by 0.01 to 0.02%, probably a small error. Two radio sources seen in one band only, probably false entries, and five spots where one may have gone out or appeared. Three infrared spectra of two young stars, where natural gas fits only a little better than uranium hexafluoride (S-0417). A thin place among the stars about 620 light-years away, probably with dust in front of it (S-0201). Three stars too faint for their spectrum, one of them published by others before us (S-0302). 239 spots on Venus with broken or missing radio readings, 216 of them from one broken orbit (S-0573). Red stars behind dark clouds that lack a little more light than their dust explains (S-0413). A far gas cloud without half of its deuterium, known since 2010 (S-0455).

**Questions that others asked first.** The entry counts a search if somebody had published nearly the same question before our first plan for it was fixed, even with other data. That makes 43 of the 132: 32 that match an entry in [seti-tools](https://github.com/CharlesCNorton/seti-tools) by Charles C. Norton (table below), and S-0007, S-0009, S-0023, S-0110, S-0257, S-0261, S-0299, S-0521, S-0533, S-0557 and S-0591. 35 of the 43 are among the first 97 searches, eight among the 35 newer ones (S-0397, S-0410, S-0465, S-0521, S-0533, S-0557, S-0577 and S-0591). As questions they are 35, because S-0006 and S-0067 (transits that last too long), S-0230 and S-0238 (solar cells), S-0203, S-0216 and S-0294 (completely hidden stars), S-0275 and S-0308 (empty shells), S-0025 and S-0465 (laser lines in Gaia's fine spectra), S-0023 and S-0299 (sudden pushes of asteroids) and S-0257 and S-0261 (solar cells on asteroids) count once each. `numbers.py` doesn't count this.

**The six added on 30 December 2026.** We read these pages only that day. The titles of two of them (Pinho's asteroid colors and Cold Case) had stood in a list of technology papers that we had called up on 26 December.

| Our study, first plan | Who was earlier | What they asked, and what is different |
|---|---|---|
| S-0257 and S-0261 (solar cells on asteroids), 24 December | [Ricardo Pinho](https://github.com/rpinho/gaia-sso-spacecraft-colors-2026), 13 December | 60,518 asteroid spectra of Gaia's third release against solar cells, foil, white paint and aluminum: none. Ours use the fourth release, and spectra from the ground for silicon |
| S-0023 and S-0299 (sudden pushes), 23 and 25 December | [Jonathan Maxberman](https://github.com/jonathanmaxberman/seti-public/tree/main/neo_kick), 17 December | 1,200 asteroids near the Earth, 836 of them in the test. 14 stood out, where chance gives about 8. [A second text](https://github.com/jonathanmaxberman/seti-public/blob/main/neo_kick/RESULTS_kick_revision.md) of 25 December leaves 5 unexplained and calls none a convincing push. Ours are in the asteroid belt |
| the same two | [Zer0codestuff](https://github.com/Zer0codestuff/exploringtheuniverse/blob/master/nodes/no-hidden-comets-in-main-belt/content.md), 22 December, 23:36 UTC | the asteroid belt, with Gaia and telescopes on the ground. The search for sudden kicks is one part of a search for hidden comets. It sees the pull of known heavy asteroids and reports no unknown one |
| S-0521 (flashes that come back at one spot), 28 December | [Ricardo Pinho](https://github.com/rpinho/ztf-optical-flash-seti-2026), 13 December | 200 places with alerts of the Zwicky survey: lights that come back on at least three nights and are gone in between. Two passed, both on a bright star, and were struck afterwards; none was at a place without a star. Ours is a whole field with the Rubin telescope, for flashes of up to 10 seconds. In the 1980s [Schaefer and others](https://doi.org/10.1086/165552) and [Tokarz and others](https://doi.org/10.1086/132308) had watched one suspected spot |
| S-0007 (steady tones), 22 December | [Cold Case](https://github.com/luizpersechini/cold-case-seti) by Luiz Persechini, [version 1.1](https://doi.org/10.5281/zenodo.25244080) of 15 December | rejected signals from the same survey of 1,327 stars, each measured again to find an earthly cause. For 18 open ones it looked on 27 other days, at the old frequency and at the one shifted by the Earth's motion: absent each time. Ours compares 6,082 rejected groups of tones from the survey's own tables |

This is the only one of the six where the main question differs: Cold Case asks what each signal was, ours whether any belongs to a steady sender. We count it because its check on other days asks just that. Whoever leaves it out gets 42, 34 of the first 97, and 34 questions.

**Compared and not counted:** Pinho's search for glints among 608 asteroids beside our S-0171 (asteroids that shine like a smooth body), 59 published radio signals checked again beside our S-0007, metal-rich asteroids that may have been mined away beside our S-0259 (dust as from a mine), and Maxberman's stars that suddenly brighten in infrared light only beside our S-0024.

By what our own studies say about earlier work: exact ratios of planet periods (S-0008) and number sequences in them (S-0009), both by Craig R. Walton, 19 December 2026, and the sequences also by [Ricardo Pinho](https://github.com/rpinho/resonant-chain-sequence-search-2026), 13 December, with 558 systems and 202 sequences; distant worlds that shine by their own light (S-0110), Eldadi and Loeb, May 2026 (arXiv:2605.17098), known to us before our plan; laser lines in Gaia's single spectra (S-0025), Cameron Buccellato, 12 December; stars too faint beside a mate (S-0085), GoodBadBitcoin, 17 December; completely hidden stars (S-0203, S-0216 and S-0294), [Troy](https://skydex.org/allwise-fully-enclosed-dyson-sphere-null), 11 December, with about 1 in 7,000 Sun-like stars at 200 K, a rough number by the page's own word (ours is stricter, but only for nearer stars and warmer hulls), and [green-notes](https://skydex.org/orthogon-ch1b-catwise-dark-hpm-limits), 13 December, who used motion, as we did; stars too faint for their spectrum (S-0302), DreamScale123, 7 and 8 December, with a stronger limit than ours; enclosed partners of double stars (S-0342), Xulei Sun, 22 December, with 1 in 1,280 away from the Milky Way's band, where ours with lighter partners is 1 in 915, not quite the same thing; clouds of technetium, a metal that an old star can't have by itself (S-0410), the idea of James Guillochon, 19 December (arXiv:2612.32630), and [Troy](https://skydex.org/harps-odd-elements-tc-pm-th-u-null); a steady laser line (S-0465), Cameron Buccellato, 12 December, in the same kind of spectra, and [Zer0codestuff](https://github.com/Zer0codestuff/exploringtheuniverse/blob/master/nodes/laser-lines-250-million-stars/content.md), 24 December, in all 250 million averages; zeta 2 Reticuli (S-0533), Blair and others 1992, at 4.46 GHz; engines that push stars (S-0557), Volkan Duran and Abraham Loeb, 27 December; planets with corners (S-0591), Sam Shapley, 14 December; radio sources more polarized than galaxies can be (S-0577), Charles C. Norton's seti-tools, October 2026, in an older survey. The last six were named in our plans, so with S-0110 we knew seven of the 43 before. "At least", because we may have missed others. Our overview of 25 December said "at least four" (S-0009, S-0025, S-0085, S-0302), the first version of this entry five (without S-0008 and S-0009), the second seven, the third 30 of 97, the fourth 37 of 132. Ricardo Pinho had checked 642 asteroids with a listed push for hardware (13 December), before our S-0275 and S-0308, which looked mostly at other asteroids.

seti-tools was public on GitHub from 17 October 2026, and we use its state of 29 October. We compared its list `LEDGER.md` with ours by hand and ran none of its programs. "Match" means the same kind of sign at the same kind of object. None of the entries below claims a sign of technology. Neighboring questions are not counted, for example its "Transit shapes" (rejected signals of Kepler and TESS) beside our S-0336 (known planets), or "Compact radio sources that move like neighbours" beside our S-0035. The closest one we left out is S-0084, bright stars of about 1900 that are gone, beside "Vanished POSS I stars" and "Hipparcos stars Gaia cannot find": its photographs are about 50 years older than those of Palomar. Whoever counts it gets 44. Not counted either: industrial gases at planets (J. Aparicio, Ricardo Pinho and seti-tools) beside our S-0417, which looked mostly at stars and gas clouds; dark bubbles in the spiral M51, looked for by eye (R. A. Carrigan 2010), beside our S-0688; engines among 115,346 stars ([Troy](https://skydex.org/hipparcos-gaia-stellar-engine-limits), 15 December) beside our S-0565, which looked at photographs of the 1950s. On its list of plans only: "Silhouettes on the Sun", the idea of our S-0280, exact beats in Webb's guide stars (S-0423), lenses by rings and shells (S-0680) and "Voyager's interstellar lines" (S-0560 and S-0567). Neighbors, not counted: "Chromatic-only variables" beside our S-0348 (flashes in one color).

| Our study | Entry in seti-tools |
|---|---|
| S-0001 | Self-luminous asteroids |
| S-0003 | Hipparcos stars Gaia cannot find |
| S-0005 | Burst dispersions on shared values; Burst dispersions on a ladder |
| S-0006 | Transits longer than the star allows |
| S-0008 | Exact commensurability; Planets in exact resonance |
| S-0018 | Flares firing together across the sky |
| S-0022 | Radio sources that switched off |
| S-0025 | Laser lines, Gaia RVS; the same for HARPS, ESPRESSO, UVES, FEROS and other archives |
| S-0067 | Transits longer than the star allows |
| S-0069 | RR Lyrae on one clock; Cepheids on one clock |
| S-0073 | Dimming with mid-infrared brightening |
| S-0085 | Stars dimmed grey on thin-disc orbits |
| S-0092 | Narrowband millimetre lines |
| S-0104 | Bodies hotter than sunlight allows |
| S-0122 | Coherent hyperbolic meteor streams |
| S-0141 | Glitches firing together |
| S-0165 | Something at rest in the universe's frame |
| S-0203 | Fully enclosed stars |
| S-0216 | Fully enclosed stars |
| S-0230 | A silicon photovoltaic edge (theirs is about silicon, which our data can't show) |
| S-0238 | A silicon photovoltaic edge (theirs is about silicon, which our data can't show) |
| S-0275 | Area-to-mass ratios; Launch provenance of light bodies |
| S-0294 | Fully enclosed stars |
| S-0298 | Przybylski's star half-lives |
| S-0302 | Missing bolometric flux; Missing bolometric flux, dwarfs; Stars dimmer in the infrared than their spectra allow |
| S-0303 | Area-to-mass ratios; Asteroids pushed harder than sunlight allows |
| S-0308 | Area-to-mass ratios; Launch provenance of light bodies |
| S-0342 | Dark companions |
| S-0397 | Herded stars |
| S-0410 | Short-lived elements |
| S-0465 | Laser lines, Gaia RVS |
| S-0577 | Linear polarisation above the synchrotron ceiling (theirs is an older survey at 1.4 GHz) |

**Plans that came late.** In 28 studies the plan reached the register less than ten minutes before the result: 23 of the first 93, and S-0334, S-0443, S-0535, S-0567 and S-0667. Four of the 23 were entered after their test runs: S-0203, S-0237, S-0240 and S-0294. S-0054 and S-0171 have no plan in the register.

**The 28 strange things and what they were**
- *The instrument:* a tone of 0.83 Hz in the ground of the Moon (the station's own electronics), a tone of 4.06 Hz on Mars (the lander shaking), two hums shared by LIGO's sites (very probably clocks), many stars that flare at one moment (the satellite shook), 33 alerts as if a light hovered (a spot on the camera), 45 bright echoes from the Moon (bright ground seen from close by), 47,430 warm dots on Mars (a camera at the end of its range), a radio channel that rose at two flybys of Titan (probably a change of the receiver's program), new sources in the Large Magellanic Cloud (glints).
- *Lists and archives:* 42 radio sources that seemed to go out (mostly faults of old pictures and lists), eight stars that flare together (one flare, copied by the archive's correction), three energetic photons from one spot (minutes marked as bad), no fast meteor from outside (the list ends at eccentricity 1.5), two asteroids side by side (one, listed twice).
- *Our own programs:* three orbits that came back in Jupiter's radio (hard steps of two hours), five asteroids with a step like silicon's (Vesta-like rock), known warm pits that don't show (we looked up to 3 km beside them), three lights that belong to no asteroid (a listed one that Ceres had pulled aside), a second sensor that disagrees (its noise was calculated, not measured).
- *Nature:* moonquakes that keep a beat (the Sun), bright lines in five stars (in four a companion star), 227 stars far too faint beside their mates (210 are white dwarfs), an asteroid with too much heat (glare of Jupiter), ten asteroids pushed suddenly (heavy asteroids nearby, and large bodies), a warm old galaxy (a separate source beside it), a color and its exact octave (a hydrogen line and very probably a cosmic ray), a star crossed too slowly (very probably a heartbeat star), radio channels far from Titan (very probably Saturn's thunderstorm).

**Not counted:** searches of our project from before plans were registered, and a few studies that only continue one of these under another heading.

Text and tables: CC BY 4.0. Program: Apache 2.0. The data belong to the archives that each study names.
