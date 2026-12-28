---
id: ninety-seven-technology-searches
name: "What 97 searches for alien technology in public data rule out"
batch_count: null
short_description: "97 searches for alien technology, from asteroids to galaxies: no sign, and how rare or weak it would have to be"
claim: "Of 97 searches for signs of technology in public data from about 1900 to 2026, finished between 22 and 27 December 2026, 63 found nothing and 34 cannot tell. 31 of them give a limit of the kind 'fewer than 1 in N' (95%), with N from 4 to 8.6 million, for example fewer than 1 in 246,000 stars with a swarm of solar cells (color edge at 700 to 825 or 895 to 950 nm, so not silicon, gallium arsenide or cadmium telluride) that takes 10% of the blue light, and fewer than 1 in 115,000 F and G stars within 400 pc and more than 10 degrees from the Galactic plane with at least 90% of the light re-emitted at 250 to 400 K. Each limit holds only for the sign that was planted or modelled."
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
  figure_caption: "Eleven of the 31 limits. Each holds for its own sign and its own objects, so they can't be compared or multiplied. The one for a shared laser color is weaker below 14,000 ångström: 1 in 3,200 to 3,800."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: Searches
  value: "97, and 5 checks of odd data"
  dim: "63 found nothing, 34 cannot tell"
- label: Ended early
  value: "21 of the 34"
  dim: "before the question was put to the data, mostly because our own method failed its test"
- label: Solar cells around stars
  value: "fewer than 1 in 246,000"
  dim: "1,594,054 stars, 10% of the blue light; only cells with a color edge at 700 to 825 or 895 to 950 nm, so not silicon"
- label: Hulls around Sun-like stars
  value: "fewer than 1 in 115,000"
  dim: "within 1,300 light-years, outside the Milky Way's band, 250 to 400 K"
- label: Radiator on an asteroid
  value: "1 GW would have shown on 86% of 126,780"
  dim: "at 227 degrees Celsius, in 2010"
- label: Radio station on Titan
  value: "0.1 W would have shown"
  dim: "always on, in all directions; above 1.8 MHz only an eighth of the range was heard"
reproduce:
  command: python3 findings/code/ninety-seven-technology-searches/numbers.py
  files:
  - path: findings/code/ninety-seven-technology-searches/numbers.py
    label: Counts the searches and checks the limits quoted here
  - path: findings/code/ninety-seven-technology-searches/searches.csv
    label: "All 102 studies: question, outcome, answer, limit, reason if there is no answer"
  - path: findings/code/ninety-seven-technology-searches/limits.csv
    label: "The 14 searches of the table: what was tested, the weakest sign, what is not covered"
  - path: findings/code/ninety-seven-technology-searches/README.md
    label: Columns, origin of the numbers, credits
  repo: null
  data_inputs: "Public archives, among them Gaia, WISE, Webb, Euclid, Kepler, TESS, SDSS, ASKAP and Cassini."
credit:
  observed_by: "Teams of Gaia (ESA), WISE, JWST, Euclid, Kepler, TESS, SDSS, ASKAP (CSIRO), Cassini and other missions and surveys"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "Gaia; WISE; JWST; Euclid; Kepler; TESS; SDSS; ASKAP; Cassini; others"
  release: "Public archive data"
  usage_rules: "Measurements from public archives, with credit to each survey. Our tables and the chart, which we drew ourselves: CC BY 4.0."
known_check:
  date: '2026-12-27'
  sources:
  - "Skydex, list of 27 December 2026"
  - "the earlier work that each study names for its own question"
  - "seti-tools by Charles C. Norton, state of 29 October 2026, compared by hand on 27 December 2026"
  result: "Skydex has about a dozen entries with limits of the same kind by others (Troy's technosignature-search project, C. R. Walton, R. Pinho, J. Aparicio, S. Shapley, C. Buccellato). Several are compared in the Discussion. In at least 30 of our 97 searches others had asked nearly the same question first (25 questions, if second tries and sister searches count once). 28 of the 30 match an entry in seti-tools by Charles C. Norton (https://github.com/CharlesCNorton/seti-tools, 475 searches, October 2026), which we had overlooked until 27 December. None of these entries claims a sign of technology. The other two: number sequences among planets (Craig R. Walton, https://skydex.org/technosignature-search-controlled-nulls) and distant worlds that shine by their own light (Eldadi and Loeb 2026, arXiv:2605.17098, which we knew and tested). Some of the 28 had been asked by others, too: enclosed partners of double stars (Xulei Sun), exact ratios among planets (Craig R. Walton), hidden Sun-like stars (Troy, and green-notes with the Orthogon search of 13 December, https://skydex.org/orthogon-ch1b-catwise-dark-hpm-limits, which used motion as we did), laser lines in Gaia's single spectra (Cameron Buccellato), stars too faint beside a mate (GoodBadBitcoin), stars too faint for their spectrum (DreamScale123)."
reported_to: "not yet"
---

## Plain-language summary

We asked public data 97 small questions about alien technology, and nothing we found points to it. 63 searches found nothing and 34 can't tell. That does not mean there is none. What counts is how many objects we looked at, and how weak a sign would have shown.

What could make this wrong most: we measured mostly with examples of our own how many signs our programs catch. If a real sign looks different, our limits say nothing about it. Anything brief, or a beam that points elsewhere, would have been missed.

AI agents of one project did the work, and others of the same AI model checked it. No astronomer has.

**Paper (draft, not peer reviewed):** [What Our Small Searches for Alien Technology in Public Data Could See, and What Fooled Them](https://setiswarm.com/research/searches_overview_paper/Searches.pdf). It covers the same 97 searches, and eight studies finished later.

## Introduction

Archives hold data that were taken for other reasons and can be searched for traces of technology. "Nothing found" only means something together with what the search could have seen. So we also tell what each group could not see, why a third failed, and what fooled us.

## Methods

By our rules a study goes like this:
- **A plan** with every limit as a number, called a mark.
- **A test with a known answer.** The method has to find known cases or signs that we planted, and stay quiet where nothing can be. If it fails, the study ends with "cannot tell".
- **One opening** of the data. Later looks are named as such.
- **A second agent** that did not make the study checks numbers and words. Then the study is published, also if it found nothing.

Counted are our public studies on technology that were finished by 27 December 2026, 07:00 UTC. One more, on stars that flash in red only, was finished half an hour later, also without a find.

**Where we fell short of this.** Five of the 63 passed their check only with a reservation (marked in the file). In 23 of the first 93 studies the plan reached our register less than ten minutes before the result, and for two more there is none in it. So nobody outside can check that it came first. Four of these 23 were entered only after their test runs, and all four end with "cannot tell". In 25 of the 93 the plan was changed after it had been registered.

## Results

Fourteen of the searches. "1 in N" means: fewer than this share have it, 95% sure. The files have all 97, 5 checks of odd data, and all 31 limits of this kind.

| Looked for | Tested | Weakest sign that would have shown | Result |
|---|---|---|---|
| Swarm of solar cells around a star | 1,594,054 stars | takes 10% of the blue light; color edge at 700 to 825 or 895 to 950 nanometers, so not silicon, gallium arsenide or cadmium telluride | 1 in 246,000 |
| Hull around a Sun-like star | about 626,000 within 1,300 light-years, outside the Milky Way's band | 90% of the light as heat, 250 to 400 K | 1 in 115,000 |
| Star far too faint beside its mate | 28,727 stars | 80% hidden, all colors alike | 1 in 6,800; at 95% hidden 1 in 4,300, above 98% not covered |
| Closed shell around an unseen partner | 551,056 double stars | 200 to 700 K; partner of 0.4 Suns or more, outside the Milky Way's band | 1 in 5,300 |
| One laser color shared by many stars | 604,820 faint stars | 30 MW, 3,000 light-years away*; infrared, 13,300 to 18,500 ångström | 1 in 4,650; below 14,000 ångström 1 in 3,200 to 3,800 |
| Laser flashes | 1,278 stars within 65 light-years | 79 kW* for a star of middle brightness, in two passes of Gaia; infrared, 8,460 to 8,700 ångström without the star's own lines | 1 in 225 |
| Laser near a planet's transit | 21 red dwarfs, 301 to 307 hours | clearly more than 62 kW*, 15 minutes; infrared, 2.9 to 5.2 micrometers | 1 in 4 |
| Planet that is no ball | 504 planets | half disk; giants of calm, cool stars | 1 in 32 |
| A galaxy's starlight collected | 32,170 old galaxies | half of it turned into heat of 150 to 600 K; no firm limit for 75% | 1 in 7,200 |
| Asteroid as light as a satellite | 111,887 | 0.01 square meters per kilogram; above about 0.03 not covered | 1 in 29,000 |
| Asteroid that steers | 112,046 | one push of 3 mm/s; above about 15 not covered | 1 in 15,000 |
| Hot radiator on an asteroid | 126,780 | 1 GW at 227 °C, on 86% of them | none |
| Radio station on an asteroid | about 763,000 | 20 kW in all directions, spread over 744 to 1,032 MHz, always on; no narrow tones | none |
| Radio station on Titan | 106 flybys | 0.1 W in all directions, always on; 1.2 to 16 MHz, above 1.8 only an eighth of it | none |

*Behind a 10-meter mirror aimed at us. The 79 kW are for a perfect beam; the other two are for light spread evenly over the beam, where a perfect beam would need about 3.6 times less.

## What each group could see, and what not

| Where | Nothing found / can't tell | Would have shown, besides the table above | Not seen, or can't tell |
|---|---|---|---|
| Sun, Moon, Mars, space around Earth | 9 / 8 | An open reactor of about 2.4 kW of heat on 99% of the Moon in 1999. A steady tone of 0.07 to 0.21 watts from the ground of a tenth of Mars on eight flyovers (15 to 25 MHz, the receiver's noise is a guess) | A beat that fits evenly into a day. Can't tell: lamps in the Moon's dark craters, unknown mirrors, warm things in Mars's polar night, objects parked behind the Earth |
| Asteroids, comets, meteors | 15 / 5 | A hollow ball with 6 cm of steel (1 in 20,000). Leaves or three kinds of solar cells that give half of an asteroid's light | Small things on a large rock, slow steady pushes, silicon cells in Gaia's colors, many rocks covered almost completely with leaves. Can't tell: walls of about 18 cm, bodies as smooth as a machine, streams of meteors from outside |
| Giant planets and their moons | 2 / 6 | Only Titan's radio station | Seven eighths of the radio range from 1.8 to 16 MHz, and all above it. Can't tell: unseen bodies at Jupiter, icy moons of Saturn |
| Stars and planets | 22 / 11 | A star that stands still against the glow of the Big Bang (1 in 8.6 million) | Silicon cells, hulls below about 230 or above 450 K or with an ordinary star beside them. Can't tell: red dwarfs hidden next door, flashes of seconds |
| Radio, gamma rays, gravitational waves | 12 / 2 | A southern radio source that became five times fainter (1 in 13,000) | A single sender among the tones that Breakthrough Listen threw out. Can't tell: a nameless gamma-ray source that switched once |
| Galaxies, very old matter | 3 / 2 | A stardust grain with an element sorted by weight, its light atoms enriched twofold or more (1 in 372) | Young or dusty galaxies, weak sorting, heavy atoms enriched. Can't tell: reactor waste in stardust, a color with its exact octave |

## Why a third can't tell

| What ended the 34 | Studies |
|---|---:|
| The test gave too many false alarms | 14 |
| The test missed known or planted cases | 10 |
| Something was left that we could not decide | 7 |
| Data were missing | 3 |

21 of them ended before the question was put to the data. The most common obstacle was our own method. A search for warm spots in the polar night of Mars gave 47,430 of them, but also 48,647 spots colder than anything there can be. The next try noticed 4 of 20 known warm pits, where 15 were asked for.

Ten of the first 93 studies were second tries with a repaired method or other data, each with its own plan. Seven of them ended with an answer.

## What fooled us

In the first 93 studies we listed 28 things that looked strange until somebody found the cause, or a very probable one: 9 in instruments, 5 in lists and archives, 5 in our own programs, 9 in nature. We chose them for that, so they don't tell how often a signal stays unexplained.

- **Clocks.** Both LIGO detectors share two hums that passed every test we had planned. They are the third and fifth multiple of 10 MHz halved twenty times, so very probably electronic clocks.
- **Edges of lists.** We found no stream of meteors from outside the Solar System. Then a reader noticed that the list ends just where fast visitors begin.
- **Our own programs.** Three rhythms in Jupiter's radio came from our counting the hours in steps of two.
- **Neighbors.** Light from something nearby explained a warm asteroid, a warm galaxy and bright lines in four stars.

At least 18 of the 28 causes were found only after the result was known. So a strange signal that passes every planned test is not yet a good candidate.

**Three habits helped most.** Practice on cases as hard as the real ones. Search for a twin of the sign that nothing can make: 17 asteroids seemed to be pushed away from the Sun like empty shells, but 15 toward it, which light can't do. And keep some data closed for a second try.

## Discussion

**What we would have missed.** Anything brief, beams that point elsewhere, small things on something large, what archives dropped because it looked wrong, and what we did not think of. Search rules lose real signs, too. We tried a published rule, rebuilt by us for another spectrograph, on the laser that an observatory shines into the sky. It found it on 7 of 21 nights, and on none after the light of the sky, and the laser with it, had been taken off. A laser as bright, planted as if it came from the star, was found at 28 of 105 places.

**Limits of this overview.** The numbers "1 in N" can't be compared or multiplied, and the searches overlap in stars and data. One agent sorted the reasons and chose the 28 cases, and it had made 54 of the first 93 studies. Our agents are not independent as a journal's referee is.

**Others asked first in at least 30 of our 97 searches,** 29 of the first 93 and one of the later ones. That makes 25 questions, if second tries and sister searches count once. We count a search if somebody had published nearly the same question before our first plan for it was fixed, even with other data. In all but one we learned that only after our first plan for the question.
- **28 of the 30** match an entry in [seti-tools](https://github.com/CharlesCNorton/seti-tools) by Charles C. Norton, a public list of 475 searches for traces of technology and life from October 2026. We had overlooked it until 27 December. None of these entries claims a sign of technology. Their data or objects often differ from ours, so the two lists add to each other. For solar cells, theirs is about silicon, which our data can't show. The README under code names all 28.
- **Planets whose periods spell primes or Fibonacci numbers:** [Craig R. Walton](https://skydex.org/technosignature-search-controlled-nulls), without a find, too.
- **Distant worlds that shine by their own light:** [Eldadi and Loeb](https://arxiv.org/abs/2605.17098) listed 24 that look like it and suspected the measurements. This is the one we knew. Our search was made to test it.

Some of the 28 had been asked by others, too:
- **Enclosed partners of double stars:** Xulei Sun's paper gives 1 in 1,280 away from the Milky Way's band. Ours with lighter partners is 1 in 915, not quite the same thing.
- **Periods of planets in exact ratios:** Craig R. Walton, on the same page.
- **Completely hidden stars** (three studies of ours): [Troy](https://skydex.org/allwise-fully-enclosed-dyson-sphere-null) allows about 1 in 7,000 Sun-like stars to be enclosed at 200 K, by the page's own word a rough number. Ours is stricter, but only for nearer stars and warmer hulls. [green-notes](https://skydex.org/orthogon-ch1b-catwise-dark-hpm-limits) used motion, as we did.
- **Laser lines in Gaia's single spectra:** [Cameron Buccellato](https://skydex.org/tyc-5808-328-1-gaia-dr4-865nm-transient) in 628,969 stars, against our 1,278.
- **Stars too faint beside their mate:** GoodBadBitcoin.
- **Stars too faint for their spectrum:** DreamScale123, with a stronger limit than ours.

Beside other questions of ours: [Troy's galaxies](https://skydex.org/sdss-galaxy-waste-heat-kardashev-iii-null) are 14 times as many, but rule out only three quarters or more of the power as heat. [Ricardo Pinho](https://skydex.org/desi-dr1-laser-line-search) looked for laser lines in spectra of 236,840 stars.

**Left open, for example** (none is a candidate):
- 11 double stars with too much heat, where dust or a galaxy behind is likelier
- 76 places where star lists of about 1900 have a bright star and later ones none or a fainter one
- the rise at 16,025 kHz near Saturn, with and without a moon close by. Chance is not ruled out
- a line in Webb's data that brightened for 90 seconds, found under a rule we had loosened after seeing the counts. We can't explain it and take it for chance
- two radio sources seen in one band only, where a false entry is the simplest explanation
- five spots where a southern radio source may have gone out or appeared
- a thin place among the stars about 620 light-years away, probably with dust in front of it
- three stars too faint for their spectrum, one of them published by others before us

**What would settle more:** the same tests with signs planted by somebody else.

Made with AI agents. No journal has reviewed it.

## Corrections

- 2026-12-27: Others came first in at least 30 of the 97 searches, not in only seven questions.
- 2026-12-27: Three limits were written too wide: shells around unseen partners are covered from 200 to 700 K and not hotter, lasers near a transit only from 2.9 to 5.2 micrometers, and the 1 in 4,650 for a shared laser color holds only above 14,000 ångström (below it 1 in 3,200 to 3,800). Other rows of the two tables now also say where their limits end, and the note below the first one says that the powers of the three lasers were not counted for the same kind of beam.
