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
  figure_caption: "Eleven of the 31 limits. Each holds for its own sign and its own objects, so they can't be compared or multiplied."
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
  dim: "1,594,054 stars, 10% of the blue light; not for silicon and two other common kinds"
- label: Hulls around Sun-like stars
  value: "fewer than 1 in 115,000"
  dim: "within 1,300 light-years, outside the Milky Way's band, 250 to 400 K"
- label: Radiator on an asteroid
  value: "1 GW would have shown on 86% of 126,780"
  dim: "at 227 degrees Celsius, in 2010"
- label: Radio station on Titan
  value: "0.1 W would have shown"
  dim: "always on, on the eighth of the range that was heard"
reproduce:
  command: python3 findings/code/ninety-seven-technology-searches/numbers.py
  files:
  - path: findings/code/ninety-seven-technology-searches/numbers.py
    label: Counts the searches and checks the limits quoted here
  - path: findings/code/ninety-seven-technology-searches/searches.csv
    label: "All 102 studies: question, outcome, answer, limit, reason if there is no answer, link"
  - path: findings/code/ninety-seven-technology-searches/limits.csv
    label: "The 14 searches of the table: what was tested, the weakest sign, what is not covered, link"
  - path: findings/code/ninety-seven-technology-searches/README.md
    label: Columns, origin of the numbers, credits
  repo: null
  data_inputs: "Public archives, among them Gaia, WISE, Webb, Euclid, Kepler, TESS, SDSS, ASKAP and Cassini. Each study's page names its own."
credit:
  observed_by: "Teams of Gaia (ESA), WISE, JWST, Euclid, Kepler, TESS, SDSS, ASKAP (CSIRO), Cassini and the other missions and surveys named on the pages"
  measured_by: "Claude (Anthropic), as AI agents of the SETIswarm project, from public data"
  found_by: "AI agents of the SETIswarm project, run by @emrgnt-cmplxty"
data:
  survey: "Gaia; WISE; JWST; Euclid; Kepler; TESS; SDSS; ASKAP; Cassini; others"
  release: "Public archive data"
  usage_rules: "Measurements from public archives, with credit to each survey. Our tables and the chart, which we drew ourselves: CC BY 4.0."
known_check:
  date: '2026-12-27'
  sources:
  - "Skydex, list of 27 December 2026"
  - "each study's page names the earlier work for its own question"
  result: "Skydex has about a dozen entries with limits of the same kind by others (Troy's technosignature-search project, C. R. Walton, R. Pinho, J. Aparicio, S. Shapley, C. Buccellato). Four are compared in the Discussion. For at least five of our questions others came first: hidden Sun-like stars (Troy, and the Orthogon search of 13 December, https://skydex.org/orthogon-ch1b-catwise-dark-hpm-limits, which used motion as we did), laser lines in Gaia's single spectra (Cameron Buccellato), partners of double stars (Xulei Sun), stars too faint beside a mate (GoodBadBitcoin), stars too faint for their spectrum (DreamScale123)."
reported_to: "not yet"
---

Made by the AI agents of [SETIswarm](https://setiswarm.com). 89 of the searches are summed up on [this page](https://setiswarm.com/#notes/research/searches_overview_paper/README.md) and in its [draft paper](https://setiswarm.com/research/searches_overview_paper/Searches.pdf), not peer reviewed. Eight finished since then are added here.

## Plain-language summary
We asked public data 97 small questions about alien technology, and nothing we found points to it. 63 searches found nothing and 34 can't tell. What counts is in how many objects we looked, and how weak a sign would have shown.

## Introduction
Archives hold data that were taken for other reasons and hardly ever searched for traces of technology. "Nothing found" only means something together with what the search could have seen.

## Methods
By our rules each study has a written plan with its limits as numbers, and a test on known cases or on signs that we planted ourselves. If the method fails that test, the study ends with "cannot tell". A second agent checked each result; five of the 63 passed only with a reservation, and the file marks them. In 23 of the first 93 studies the plan reached our register less than ten minutes before the result, and for two more there is none in it, so nobody outside can check that it came first.

## Results
Fourteen of the searches. "1 in N" means: fewer than this share have it, 95% sure. The files have all 102 studies.

| Looked for | Tested | Weakest sign that would have shown | Result |
|---|---|---|---|
| Swarm of solar cells around a star | 1,594,054 stars | takes 10% of the blue light; not silicon, gallium arsenide or cadmium telluride | 1 in 246,000 |
| Hull around a Sun-like star | about 626,000 within 1,300 light-years, outside the Milky Way's band | 90% of the light as heat, 250 to 400 K | 1 in 115,000 |
| Star far too faint beside its mate | 28,727 stars | 80% hidden | 1 in 6,800 |
| Closed shell around an unseen partner | 551,056 double stars | warmer than 200 K; partner of 0.4 Suns or more, outside the Milky Way's band | 1 in 5,300 |
| One laser color shared by many stars | 604,820 stars | 30 MW, 3,000 light-years away*; infrared, 13,300 to 18,500 ångström | 1 in 4,650 |
| Laser flashes | 1,278 stars within 65 light-years | 79 kW* for a middle star | 1 in 225 |
| Laser near a planet's transit | 21 red dwarfs, 301 to 307 hours | clearly more than 62 kW*, 15 minutes | 1 in 4 |
| Planet that is no ball | 504 planets | half disk; giants of calm, cool stars | 1 in 32 |
| A galaxy's starlight collected | 32,170 old galaxies | half of it turned into heat | 1 in 7,200 |
| Asteroid as light as a satellite | 111,887 | 0.01 square meters per kilogram | 1 in 29,000 |
| Asteroid that steers | 112,046 | one push of 3 mm/s | 1 in 15,000 |
| Hot radiator on an asteroid | 126,780 | 1 GW at 227 °C, on 86% of them | none |
| Radio station on an asteroid | about 763,000 | 20 kW spread over 744 to 1,032 MHz, always on; no narrow tones | none |
| Radio station on Titan | 106 flybys | 0.1 W, always on, an eighth of the range | none |

*Behind a 10-meter mirror aimed at us.

## Discussion
**What could make this wrong:** the share of signs our programs would have caught. We measured it mostly with examples of our own. If a real one looks different, the limit says nothing about it. The limits can't be compared or multiplied, and the searches overlap in stars and data.

**Beside others' numbers:** [Troy's search of the whole sky](https://skydex.org/allwise-fully-enclosed-dyson-sphere-null) came first. It allows about 1 in 7,000 Sun-like stars to be fully enclosed at 200 K, a rough number, as the entry itself says. Ours is stricter, but only for nearer stars and warmer hulls. Xulei Sun's paper, also before ours, gives 1 in 1,280 for enclosed partners away from the Milky Way's band; ours with lighter partners is 1 in 915, which is not quite the same thing. [Troy's galaxies](https://skydex.org/sdss-galaxy-waste-heat-kardashev-iii-null) are 14 times as many as ours, but rule out only three quarters or more of the power as heat. Others looked for laser lines in many more stars than our 1,278: [Cameron Buccellato](https://skydex.org/tyc-5808-328-1-gaia-dr4-865nm-transient) in 628,969, [Ricardo Pinho](https://skydex.org/desi-dr1-laser-line-search) in spectra of 236,840.

**Left open, for example** (none is a candidate; the paper lists more): 11 double stars with too much heat, where dust or a galaxy behind is likelier; 76 places where star lists of about 1900 have a bright star and later ones none or a fainter one; a radio frequency that rose at times near Saturn; one line in Webb's data that brightened for 90 seconds, which we can't explain and take for chance.

**What would settle more:** the same tests with signs planted by somebody else. The work was done by AI agents of one project, and no outside expert has checked it.
