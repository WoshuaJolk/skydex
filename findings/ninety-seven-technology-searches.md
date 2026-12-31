---
id: ninety-seven-technology-searches
name: "What 136 searches for alien technology in public data rule out"
batch_count: null
short_description: "136 searches for alien technology, from the Moon to galaxies: no sign, and how rare or weak it would have to be"
claim: "Of 136 searches for signs of technology in public data from about 1900 to 2026, finished between 22 and 31 December 2026, 90 found nothing and 46 cannot tell. Half of the 90 give a limit of the kind 'fewer than 1 in N' (95%), with N from 4 to 8.6 million, for example fewer than 1 in 720,000 stars (down to about magnitude 16) with a smooth, steady and exact beat of 10 to 30 seconds and a swing of at least 1% of their light, and fewer than 1 in 115,000 F and G stars within 400 pc and more than 10 degrees from the Galactic plane with at least 90% of the light re-emitted at 250 to 400 K. In the search for steady laser lines one weak line in one star stays open. Each limit holds only for the sign that was planted or modelled."
claim_type: null-result
kind: technosignature search
uat:
- Technosignatures
- Search for extraterrestrial intelligence
- Surveys
- Asteroids
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-25'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/ninety-seven-technology-searches/limits.webp
  figure_caption: "Twelve of the 45 limits. Each holds for its own sign and its own objects, so they can't be compared or multiplied. 'By galaxy' means: neighborhoods of one galaxy may share their fate, and there are only 17 galaxies."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: Searches
  value: "136, and 14 side studies"
  dim: "90 found nothing, 46 cannot tell"
- label: Asked first by others
  value: "at least 45 of the 136"
  dim: "36 of the first 97, nine of the 39 newer ones; eleven of the 45 were known to us beforehand"
- label: Ended early
  value: "28 of the 46"
  dim: "before the question was put to the data, mostly because our own method failed its test"
- label: Exact beat in a star's light
  value: "fewer than 1 in 720,000"
  dim: "2,504,390 stars down to magnitude 16; a smooth swing of 1% every 10 to 30 seconds, always on"
- label: Steady laser line
  value: "No clear laser line in the light of 865,698 stars"
  dim: "one weak line open; lines with 30% of the star's light fewer than 1 in 147,000, only at 846 to 870 nm"
- label: Hulls around Sun-like stars
  value: "fewer than 1 in 115,000"
  dim: "within 1,300 light-years, outside the Milky Way's band, 250 to 400 K"
- label: Nuclear waste on Mars
  value: "90 grams of cesium-137 would have shown"
  dim: "lying open in one spot between 60 degrees south and north; 170 grams on low ground; waste older than about 300 years stays unseen"
reproduce:
  command: python3 findings/code/ninety-seven-technology-searches/numbers.py
  files:
  - path: findings/code/ninety-seven-technology-searches/numbers.py
    label: Counts the searches and checks the limits quoted here
  - path: findings/code/ninety-seven-technology-searches/searches.csv
    label: "All 150 studies: question, outcome, answer, limit, reason if there is no answer"
  - path: findings/code/ninety-seven-technology-searches/limits.csv
    label: "The 14 searches of the table and 19 more: what was tested, the weakest sign, what is not covered"
  - path: findings/code/ninety-seven-technology-searches/asked-first.csv
    label: "The 45 searches that others asked first: who, and whether we knew it before our plan"
  - path: findings/code/ninety-seven-technology-searches/README.md
    label: Columns, origin of the numbers, credits
  - path: findings/code/ninety-seven-technology-searches/chart.py
    label: Draws the picture (needs matplotlib)
  repo: null
  data_inputs: "Public archives, among them Gaia, WISE, Webb, Euclid, Rubin, Kepler, TESS, SDSS, ASKAP, Cassini, Mars Odyssey, Lunar Prospector and Chang'e 2."
credit:
  observed_by: "Teams of Gaia (ESA), WISE, JWST, Euclid, the Rubin Observatory, Kepler, TESS, SDSS, ASKAP (CSIRO), Cassini, Mars Odyssey, Lunar Prospector, Chang'e 2 and other missions and surveys"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "Gaia; WISE; JWST; Euclid; Rubin; Kepler; TESS; SDSS; ASKAP; Cassini; Mars Odyssey; Lunar Prospector; Chang'e 2; others"
  release: "Public archive data"
  usage_rules: "Measurements from public archives, with credit to each survey. Our tables and the chart, which we drew ourselves: CC BY 4.0."
known_check:
  date: '2026-12-30'
  sources:
  - "Skydex, names of all entries searched for like questions on 30 December 2026"
  - "the earlier work that each study names for its own question"
  - "seti-tools by Charles C. Norton, state of 29 October 2026, compared by hand"
  - "Added later on 30 December 2026: four collections on GitHub, compared by reading: rpinho/aliens (Ricardo Pinho, 45 works), jonathanmaxberman/seti-public (ten searches), Zer0codestuff/exploringtheuniverse, luizpersechini/cold-case-seti"
  result: "In at least 45 of our 136 searches others had asked nearly the same question first (37 questions, if second tries and sister searches count once). 32 of the 45 match an entry in seti-tools (https://github.com/CharlesCNorton/seti-tools, 475 searches, October 2026). One of our agents opened it on 23 December for a question about X-rays. We compared it with our searches only on 27 December. The other thirteen came from Ricardo Pinho (number sequences, solar cells on asteroids, repeated flashes), Craig R. Walton, Jonathan Maxberman and Zer0codestuff (sudden pushes of asteroids), Luiz Persechini (rejected radio signals), @sloan111 (lights just outside the Solar System), a record in the public archive ag8/sci-archive that names no author (short flashes in the light of the TESS telescope), Eldadi and Loeb, Duran and Loeb, Blair and others (1992) and Sam Shapley. None of these claims a sign of technology. The Discussion names them with links. Skydex has more than a dozen entries with limits of the same kind by others, among them Troy, C. R. Walton, R. Pinho, J. Aparicio, S. Shapley and C. Buccellato."
reported_to: "not yet"
---

## Plain-language summary

We made 136 small searches of public data for alien technology, and nothing we found points to it. 90 found nothing and 46 can't tell. A few odd things stay open, but none is a candidate. That does not mean there is none. What counts is how many objects we looked at, and how weak a sign would have shown.

What could make this wrong most: we measured mostly with examples of our own how many signs our programs catch. If a real sign looks different, our limits say nothing about it. Most brief signs, and beams that point elsewhere, would have been missed.

AI agents of one model made and checked this. No astronomer has checked it.

**Paper (draft, not peer reviewed):** [What Our Small Searches for Alien Technology in Public Data Could See, and What Fooled Them](https://setiswarm.com/research/searches_overview_paper/Searches.pdf), version 5 of 31 December 2026. It counts the same 136 searches.

## Introduction

"Nothing found" only means something together with what the search could have seen. So we also tell what it missed.

## Methods

By our rules a study goes like this:
- **A plan** with every limit as a number, called a mark.
- **A test with a known answer.** The method has to find known cases or signs that we planted, and stay quiet where nothing can be. If it fails, the study ends with "cannot tell".
- **One opening** of the data. Later looks are named as such.
- **A second agent** that did not make the study checks numbers and words. Then the study is published, whatever came out.

Counted are our own public studies on technology that were finished by 31 December 2026, 07:00 UTC.

**Where we fell short of this.** Seven of the 90 passed their check only with a reservation (marked in the file). In 28 of all 150 studies the plan reached our register less than ten minutes before the result, and for two more there is none in it. So nobody outside can check that it came first. At least four of the 28 were entered only after their test runs. Those four end with "cannot tell". In 38 of the 150 the plan was changed later.

## Results

Fourteen of the searches. "1 in N" means: fewer than this share have it, 95% sure. "None" gives no such share. There a sign of this strength would have shown in about 80 of 100 tries (Moon), 95 (Mars) or 98 (Titan). 300 K is 27 °C. The files have all 136, 14 side studies (checks of odd data, tests of methods, our own radio signals) and all 45 limits.

| Looked for | Tested | Weakest sign that would have shown | Result |
|---|---|---|---|
| Exact beat in a star's light | 2,504,390 stars, down to 10,000 times too faint for the eye | a smooth swing of 1% every 10 to 30 seconds, always on (last step not tested on a real star) | 1 in 720,000 |
| Swarm of solar cells around a star | 1,594,054 stars | takes 10% of the light bluer than a color edge at 700 to 825 or 895 to 950 nanometers (silicon, gallium arsenide and cadmium telluride have theirs elsewhere) | 1 in 246,000 |
| Steady laser line | 865,698 stars | 30% of the star's light, for years; 846 to 870 nanometers (near infrared) without the star's calcium lines | [no clear laser line](https://skydex.org/no-clear-laser-line-865698-stars), one weak line open; 1 in 147,000 |
| Hull around a Sun-like star | about 626,000 within 1,300 light-years, outside the Milky Way's band | 90% of the light as heat, 250 to 400 K | 1 in 115,000 |
| Flash in one red color | 3,618,482 stars | 10% of the star's red light, on 1% of the time, for half a day to ten days at a stretch; 670 to 930 nanometers | about 1 in 100,000 |
| Closed shell around an unseen partner | 551,056 double stars | 200 to 700 K; partner of 0.4 Suns or more, outside the Milky Way's band | 1 in 5,300 |
| Lamp of one color beside a near star | 3,024 stars within 100 light-years, 2,465 of them in green | 2 kW of green light aimed at us*, always on, 14 to 58 arcseconds from the star (bright stars from 30 on) | 1 in 420, without the 318 brightest stars |
| A galaxy's starlight collected | 32,170 old galaxies | half of it turned into heat of 150 to 600 K; no firm limit for 75% | 1 in 7,200 |
| [Walled-in neighborhood](https://skydex.org/walled-in-neighborhoods-17-spirals) in a galaxy | 13,565 places, each 1,300 light-years wide, in 17 spirals | half of the starlight turned into heat of 100 to 200 K | fewer than 1 neighborhood in 3,900 has half or more of its starlight caught; counted by galaxy, fewer than about 1 spiral in 5 |
| Asteroid as light as a satellite | 111,887 | 0.01 square meters of shadow for each kilogram; above about 0.03 not covered | 1 in 29,000 |
| Hot radiator on an asteroid | 126,780, on a day or two of 2010 | 1 GW of heat at 227 °C, on 86% of them; near 27 °C mostly missed | none; the one alarm was Jupiter's glare |
| Radio sender on the Moon's far side | 75% of it, 2010 to 2011 | 0.5 W in all directions, day and night, 7.7 to 7.9 GHz; 0.055 W if its waves swing the way the receiver takes | none |
| Nuclear waste on Mars | 97% of the planet, 2002 to 2008 | 90 g of cesium-137, younger than about 300 years, lying open in one spot between 60 degrees south and north; 170 g on low ground | none |
| Radio station on Titan | 106 flybys | 0.1 W in all directions, always on; 1.2 to 16 MHz, above 1.8 only an eighth of it | none |

*The beam is a tenth as wide here as the distance from the Earth to the Sun. An arcsecond is the width of a coin seen from four kilometers.

## What each group could see, and what not

| Where | Nothing found / can't tell | Would have shown, besides the table above | Not seen, or can't tell |
|---|---|---|---|
| Sun, Moon, Venus, Mars, space around Earth and beyond the planets | 15 / 10 | 31 g of fresh cesium-137 lying open on the Moon in 1999 (89% of it). An open reactor of about 2.4 kW of heat (99%). A steady lamp 1,550 to 25,000 times as far away as the Sun: 97, 95 and 90 of 100 made-up ones were found at magnitude 17, 19 and 20.3 (20 is 400,000 times too faint for the eye) | A beat that fits evenly into a day, buried or old waste, rockets, lamps beyond 13,750 Earth-Sun distances within 10 degrees of the planets' plane (only 71 of 100 found). Can't tell: lamps in the Moon's dark craters, unknown mirrors, warm things in Mars's polar night, senders on Venus, objects parked behind the Earth |
| Asteroids, comets, meteors | 15 / 5 | A hollow ball with 6 cm of steel (1 in 20,000). One sudden push of 3 mm/s (1 in 15,000) | Small things on a large rock, slow steady pushes, silicon cells in Gaia's colors. Can't tell: walls of about 18 cm, bodies as smooth as a machine, streams of meteors from outside |
| Giant planets and their moons | 2 / 7 | Only Titan's radio station | Radio above 16 MHz. Can't tell: unseen bodies at Jupiter, radio or warm spots on Saturn's icy moons |
| Stars and planets | 36 / 14 | A star that stands still against the glow of the Big Bang (1 in 8.6 million). A shell around an unseen partner that hides the visible star on schedule, orbit seen from the side (1 in 12,700) | Silicon cells, hulls below about 230 or above 450 K or with an ordinary star beside them. Can't tell: red dwarfs hidden next door, flashes of seconds, dark stars inside shells |
| Radio, flashes, gamma rays, gravitational waves | 16 / 5 | A radio source that became five times fainter (1 in 13,000). One that twinkles as only something tiny can (1 in 7,500, without two known pulsars; only senders far stronger than any we could build) | A single sender among the tones that Breakthrough Listen threw out. [Rare flashers](https://skydex.org/rubin-repeated-flashes-cosmos) in the Rubin telescope's pictures. Can't tell: a tone that only the Voyagers could hear |
| Galaxies, very old matter | 6 / 5 | A stardust grain made mostly of silicon-29 or almost only of silicon-30, the two rare kinds (1 in 6,300). In 278 quiet galaxies no neighborhood (1,500 to 23,700 light-years wide) both glows and lacks starlight, as a walled-in one would. By warmth alone 24 galaxies stay open (at most 1 in 8 has one that turns half of its light into heat), by missing light 8 of 260 (at most 1 in 18 has one that lacks three quarters) | Young or dusty galaxies, smaller or thinner walls. Can't tell: walls in 53 of 157 near galaxies, reactor waste in stardust, burnt fusion fuel between the stars, a color with its exact octave |

## Why a third can't tell

| What ended the 46 | Studies |
|---|---:|
| The test missed known or planted cases | 17 |
| The test gave too many false alarms | 17 |
| Something was left that we could not decide | 8 |
| Data were missing | 3 |
| Another check of our own failed | 1 |

28 of them ended before the question was put to the data. A search for warm spots in the polar night of Mars gave 47,430, but also 48,647 spots colder than anything there can be. A search for a tone in the Voyagers' recordings stopped twice at our own tests, so we never searched those from 1983 on.

A failed search can still show something. The one for stars that somebody brought together ended at its practice, but showed that 223 of the 230 listed star groups that could be tested well [really travel together](https://skydex.org/star-groups-travel-together).

## What fooled us

In the first 93 studies we listed 28 things that looked strange until somebody found the cause, or a very probable one: 9 in instruments, 9 in nature, 5 in lists, 5 in our own programs.

- **Clocks.** Both LIGO detectors share two hums that passed every test we had planned. By their exact pitch they are very probably electronic clocks.
- **Edges of lists.** We found no stream of meteors from outside the Solar System. But the list ends just where fast visitors begin.
- **Our own programs.** Three rhythms in Jupiter's radio came from our counting the hours in steps of two.
- **Neighbors.** Light from something nearby explained a warm asteroid, a warm galaxy and bright lines in four stars. In a later search, not counted here, a planet that seemed to have corners was two round ones crossing their star at once.

At least 18 of the 28 causes were found only after the result was known. So a strange signal that passes every planned test is not yet a good candidate.

**What helped most:** practice on cases as hard as the real ones, and a twin of the sign that nothing can make. 17 asteroids seemed to be pushed away from the Sun like empty shells, but 15 toward it, which light can't do.

## Discussion

**What we would have missed.** Most brief signs, beams that point elsewhere, small things on something large, what archives dropped because it looked wrong, and what we did not think of. Search rules lose real signs, too. A published rule, rebuilt by us, found the laser that an observatory shines into the sky on only 7 of 21 nights.

**Limits of this overview.** The searches overlap in stars and data. One agent chose the 28 cases and, with another one for the later studies, sorted the reasons. It also made 86 of the 150 studies. Our agents are not independent as a journal's referee is.

**Others asked first in at least 45 of our 136 searches,** 36 of the first 97 and nine of the 39 newer ones. We count a search if somebody had published nearly the same question before our first plan for it was fixed, even with other data. **Eleven of the 45 we knew by then.** Nine of these are named in our plans. For the other two (our first search for sudden pushes of asteroids, and flashes that come back) the plan doesn't name the result, though we had read it. In two more cases (our second search for such pushes, and laser flashes of near stars) another agent of ours had read a result and didn't pass it on. A table under code has all 45.
- **32 of the 45** match an entry in [seti-tools](https://github.com/CharlesCNorton/seti-tools) by Charles C. Norton, a public list of 475 searches from October 2026. One of our agents opened it on 23 December for a question about X-rays. We compared it with our searches only on 27 December. None of its entries claims a sign of technology, and their data often differ from ours.
- **Solar cells on asteroids** (two searches): [Ricardo Pinho](https://doi.org/10.5281/zenodo.25163258), 13 December, compared 60,518 asteroid spectra with solar cells and found none.
- **Sudden pushes of asteroids** (two searches): [Jonathan Maxberman](https://github.com/jonathanmaxberman/seti-public/tree/main/neo_kick), 17 December, for 1,200 asteroids near the Earth, without a convincing push. [Zer0codestuff](https://github.com/Zer0codestuff/exploringtheuniverse/blob/master/nodes/no-hidden-comets-in-main-belt/content.md), 22 December, in the asteroid belt, to find hidden heavy bodies. No unknown one is reported there.
- **Flashes that come back at one spot:** [Pinho](https://doi.org/10.5281/zenodo.25159909), 13 December, at 200 places where another sky survey had raised alerts. None was left after the checks. Three of our agents had read its summary on 26, 27 and 28 December, before our plan was fixed.
- **Lights just outside the Solar System:** [@sloan111](https://skydex.org/high-latitude-nsc-decam-parallax-null), 17 December, in a tenth of the sky and for much fainter lights. No new object was confirmed there.
- **Short flashes in the pictures of the TESS telescope:** [a record of 7 December](https://github.com/ag8/sci-archive/tree/main/sci/publications/49/49d7356e87581a998cfa85380c21f252088fe88b7252cebb5242a099802e41d0) in the public archive ag8/sci-archive, which names no author. It searched 127,750 files for bright flashes much shorter than two seconds. Four were left, and none needs a cause among the stars. Ours never got to its search.
- **Steady tones among the radio signals that Breakthrough Listen threw out:** Luiz Persechini's [Cold Case](https://doi.org/10.5281/zenodo.25244079), archived on 15 December. It measured signals from the same survey again, one by one, and looked for 18 of them on other days. None was there.
- **Planets whose periods spell primes or Fibonacci numbers:** [Pinho](https://doi.org/10.5281/zenodo.25161944), 13 December, then [Craig R. Walton](https://skydex.org/technosignature-search-controlled-nulls), both without a find.
- **Distant worlds that shine by their own light:** [Eldadi and Loeb](https://arxiv.org/abs/2605.17098) listed 24 and suspected the measurements. Our search was made to test it.
- **Engines that push stars:** [Volkan Duran and Abraham Loeb](https://lweb.cfa.harvard.edu/~loeb/SE1.pdf), 27 December. They claim none, and [our recount](https://skydex.org/star-engines-gaia-recount) sees no sign of any. [Troy](https://skydex.org/hipparcos-gaia-stellar-engine-limits) had looked among 115,346 stars.
- **A radio station at zeta 2 Reticuli,** a near star like the Sun: [Blair and others](https://doi.org/10.1093/mnras/257.1.105) in 1992, at another frequency.
- **Planets with corners:** [Sam Shapley](https://skydex.org/kepler-transit-shape-null-limits), 14 December, with Kepler. Ours are 56 planets watched by Webb.

Others had asked some of the 32, too. **For laser lines in Gaia's fine spectra** [Cameron Buccellato](https://skydex.org/tyc-5808-328-1-gaia-dr4-865nm-transient) gave the first limit 16 days before ours: 628,969 stars, fewer than 1 in 23,000 for lines of about a quarter of the star's light. Zer0codestuff [searched all 250 million averaged spectra](https://github.com/Zer0codestuff/exploringtheuniverse/blob/master/nodes/laser-lines-250-million-stars/content.md) on 24 December, four days before our search of 865,698 stars, and found no convincing laser either. **For completely hidden stars** [Troy](https://skydex.org/allwise-fully-enclosed-dyson-sphere-null) and [green-notes](https://skydex.org/orthogon-ch1b-catwise-dark-hpm-limits) came before us. The README has the others: James Guillochon, Craig R. Walton, Xulei Sun, GoodBadBitcoin and DreamScale123.

Close to questions of ours: [Troy](https://skydex.org/sdss-galaxy-waste-heat-kardashev-iii-null) checked 14 times as many galaxies as we did, for three quarters or more of the power as heat. Ricardo Pinho looked for [laser lines](https://skydex.org/desi-dr1-laser-line-search) at 236,840 stars and for [gases of industry](https://skydex.org/jwst-industrial-gases-2026) at 75 planets.

**Left open, for example** (none is a candidate, more in the README):
- a weak line at 868.3 nanometers in one star. Chance makes one or more like it in a search this large
- a slowly fading star that loses blue and red light evenly. Very cold star spots fit about as well as plates or coarse dust
- 11 double stars with too much heat, where dust or a galaxy behind is likelier than a shell
- 76 places where star lists of about 1900 have a bright star and later ones none or a fainter one
- a rise at 16,025 kHz near Saturn. Chance is not ruled out
- a line in Webb's data that brightened for 90 seconds, found under a rule we had loosened after seeing the counts. We can't explain it and take it for chance

**What would settle more:** the same tests with signs planted by somebody else.

## Corrections

- 2026-12-31: Four searches are added: 136 instead of 132. No limit and no outcome of the others changed.
- 2026-12-31: Others came first in at least 44 of the 132 older searches, not in 43. With the four new ones it is 45 of 136.
- 2026-12-31: **Eleven of the earlier works were known to us before our plans, not seven.** We had also written that we overlooked seti-tools until 27 December and read four collections on GitHub only on 30 December. In truth agents of ours had read parts of them from 22 December on, while looking for something else. The README under code has the dates.
- 2026-12-30: Others came first in at least 43 of the 132 searches, not in 37.
- 2026-12-30: 35 searches and nine side studies are added: 132 searches instead of 97. The four follow-ups that say they aren't among the 97 are counted since then.
- 2026-12-27: Others came first in at least 30 of the 97 searches, not in only seven questions.
- 2026-12-27: Three limits were written too wide: shells around unseen partners are covered from 200 to 700 K and not hotter, lasers near a transit only from 2.9 to 5.2 micrometers, and the 1 in 4,650 for a shared laser color holds only above 14,000 ångström.

Made with AI agents. No journal has reviewed it.
