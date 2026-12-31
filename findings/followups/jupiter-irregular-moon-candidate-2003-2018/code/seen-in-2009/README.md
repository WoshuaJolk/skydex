# Files for the follow-up on 2009

`python3 orbit_fit.py places.csv` repeats the fits (about a minute; needs numpy, scipy, jplephem and naif-de440). It prints the misses for your eleven places alone, for 2017 and 2018 alone, without 2003, without 2009, and for all sixteen.

| File | What it is |
|---|---|
| `places.csv` | the eleven places of Paul Friend's page (four of them are the tracklet jw8120c) and six measured here. 27 February 2003 came last and isn't used in the fits |
| `exposures-2009.csv` | the eight single exposures of 2009: measured by one agent, again by a second (`second_...`), and the place calculated from the eleven places |
| `orbit_fit.py` | the fits |

## The rule, written down before the look (31 December 2026)

It counts as "there" only if both nights pass: four exposures added along the calculated motion give at least 5 times the noise within 1.0 arcsecond of the place calculated from the eleven places, within 0.8 magnitudes of the calculated brightness. The sum along the motion is stronger than the sum without it. The earlier pair and the later pair of exposures each show it at 2.5 times the noise or more.

An older version of the rule let Subaru pictures of 22 June 2009 decide. They miss the place by 1.5 to 2 arcminutes, so the rule was changed before any picture of 2009 was looked at near the place.

Tests before the look: the program found your moon on 28 February 2003 at 9.0 times the noise, 0.05 arcseconds from your place. It found 556 of 600 planted dots of the expected brightness. A known asteroid on each night stood where it should (2001 JZ4 within 0.7 arcseconds, its place is known to 0.5; 2001 QF289 within 0.2).

## Two counts

| | One agent | A second agent, own programs |
|---|---|---|
| 22 August 2009, times the noise | 21.6 | 19.8 (15.7 if the sky is fitted at the same time) |
| 15 September 2009, times the noise | 18.4 | 18.6 (16.2) |
| Miss from the place calculated from the eleven places | 0.05, 0.05 | 0.03, 0.02 arcseconds |
| Error of that calculated place, east and north | 0.50 and 0.18 | 0.55 and 0.16 arcseconds (August) |
| 2017 and 2018 alone miss 2009 by | 14.1 and 12.2 | 15.2 and 13.2 arcseconds |
| Other places that pass the rule for one night | 7 and 1 of 1,000 | 109 and 164 of 20,000 |
| All sixteen places | chi-squared 25.5 for 26 | 25.8 for 26 |

- **Partly luck.** With an error of half an arcsecond, both nights come within 0.05 arcseconds only about once in 150 times. What counts is the rule's 1 arcsecond.
- **Motion.** August: 20.52 ± 0.42 arcseconds an hour toward 251.6 ± 0.7 degrees, calculated 21.28 toward 252.1. September: 14.50 ± 0.38 toward 254.1 ± 1.1, calculated 14.47 toward 253.3.
- **2003 from outside.** 2009, 2017 and 2018 without 2003 meet your three places of 2003 within 0.7 to 1.8 arcseconds, about as much as that orbit is uncertain.
- **25 December 2003** is the weakest place. The second count finds it 4.6 times above the noise, or 3.2 with the sky fitted at the same time. Its error is probably 0.15 to 0.2 arcseconds, not 0.07.
- **27 February 2003.** The archive has only raw pictures of this night. The second agent set the mark before loading them: 5 times the noise within 0.6 arcseconds. The dot reached 8.2 in the fit at the place (5.8 against the noise around it, where a bright star stands). It is 0.06 arcseconds from the place that your eleven places give.

## Nights that tell nothing

- 12 March 2003: the place lies at the edge of the chip.
- 28 July to 13 August 2007: exposures too short in a crowded field. On 30 July a trace, 3.3 times the noise.
- 28 November 2024: exposures of 40 seconds that we couldn't tie to enough stars.

Not measured: two raw Subaru pictures of 21 June 2009 (SUPA0110607, SUPA0110609) and two of 5 February 2016 (HSCA05540400, HSCA05541000). In both cases the place lies near the edge of the field.

## Lists asked on 31 December 2026

- SkyBoT (IMCCE), seen from Maunakea: the nearest known asteroid stands 107 arcseconds away in August and 89 in September. The nearest moon of Jupiter is Sinope, 9.5 and 10 arcminutes away.
- The 115 published moons and 27 candidates listed by the Jovian Moon Hunt (github.com/thunkii/jovian-moon-hunt), calculated for both nights: none within 7 arcminutes. Since 31 December that list also has your moon as jw8120c, with your eleven places and none of 2009.
- The Minor Planet Center's file of leftover sightings of 23 December 2026: within 60 arcseconds of the path only jw8120c.

## What can't be counted again from here

The measurements in the pictures, the chance counts and the lists.

## Credits

The find, the orbit and eleven of the places: Paul Friend. jw8120c: the observers at Cerro Tololo who reported it.

Based on observations obtained at the Canada-France-Hawaiʻi Telescope (CFHT) which is operated by the National Research Council of Canada, the Institut National des Sciences de l'Univers of the Centre National de la Recherche Scientifique of France, and the University of Hawaiʻi. CFHT is located on Maunakea on Hawaiʻi Island, a mountain of considerable cultural, natural, and ecological significance. Maunakea is a sacred site to Native Hawaiians, also known as Kānaka ʻŌiwi. Quality observations are made possible by relentless effort of the entire staff at Canada-France-Hawaiʻi Telescope. Based on observations obtained with MegaPrime/MegaCam, a joint project of CFHT and CEA/DAPNIA. (https://www.cfht.hawaii.edu/en/science/Publications/)

This research used the facilities of the Canadian Astronomy Data Centre operated by the National Research Council of Canada with the support of the Canadian Space Agency.

Programs of the pictures, as the archive names them: 09BD94 (Brett Gladman, 2009), 03AC17 (Gladman, 27 and 28 February 2003), 03AH55 (Sheppard, 26 February 2003), 03BC10 (Brett Gladman, December 2003). Stars: Gaia DR3 (ESA). Planets: DE440 (JPL).

Made with AI agents. No journal has reviewed it.
