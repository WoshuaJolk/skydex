---
id: aim-of-28-radio-messages-to-stars-1974-2017
name: "28 radio beams to stars since 1974: nearly all still meet their star, but two of 1999 may have been aimed past theirs"
batch_count: 28
short_description: "Stars move while a message travels. 26 of 27 beams to single stars still meet theirs. Two of 1999 are in doubt."
claim: "We worked out for 28 radio beams sent on purpose from 1974 to 2017 whether they still meet their target, which moves on while the message travels. Aimed at the star's place of the day of sending, 26 of the 27 beams to single stars still meet it, five of them only with the weaker part of the beam, or six if Earth's own motion is counted. The one that misses is the beam of 2009 to Teegarden's Star, if it was sent at 2380 megahertz. The message of 1974 to the star cluster M 13, aimed the same way, passes 3.1 to 3.5 arcminutes beside the cluster's middle, still inside its thin outer part. For the four messages of 1999 (Cosmic Call) the senders' report prints the places it says were used. By our reading, seconds of arc were added there as seconds of time. We don't know how the dish was steered, and the report's words allow a harmless reading. If the dish followed the printed numbers, the beam for 15 Sagittae passes 4.7 arcminutes beside the star and the beam for Gliese 777 6.5. A beam of that dish is 3.4 arcminutes wide. The other two still meet their stars."
claim_type: audit
kind: interstellar-radio-messages
uat:
- Search for extraterrestrial intelligence
- Technosignatures
- Proper motions
- Radio telescopes
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/aim-of-28-radio-messages-to-stars-1974-2017/four-beams-1999.webp
  figure_caption: "The four messages of 1999. Each circle shows where a beam has at least half of its strength. Orange: if the dish followed the printed numbers, with the distance to the star below. Green: if it was aimed at the star's place of that day. The full moon is about 30 arcminutes wide."
identifiers:
- "Cosmic Call 1999"
- "15 Sagittae = HD 190406 = HIP 98819 = Gaia DR3 1821708351374312064"
- "Gliese 777 = HD 190360 = HIP 98767 = Gaia DR3 2029433521248546304"
- "16 Cygni A = HD 186408 = HIP 96895 = Gaia DR3 2135550755683405952"
- "HD 178428 = HIP 93966 = Gaia DR3 4513165073646443008"
- "Teegarden's Star = Gaia DR3 35227046884571776"
- "Arecibo message (M 13)"
summary_rows:
- label: Beams to single stars
  value: "26 of 27 still meet their star"
  dim: "if aimed at the star's place of that day: 21 hit, 5 hit weakened, 1 misses. With Earth's own motion: 20, 6 and 1"
- label: 15 Sagittae, 1999
  value: "4.7 arcminutes off, if the dish followed the printed numbers"
  dim: "1.1 off, a hit, if it was aimed at the star's place of that day. HD 190406, 58 light-years"
- label: Gliese 777, 1999
  value: "6.5 arcminutes off, if the dish followed the printed numbers"
  dim: "1.5 off, a weakened hit, if it was aimed at the star's place of that day. HD 190360, 52 light-years"
- label: Not known
  value: "how the dish was steered in 1999"
  dim: "the report's words allow a harmless reading"
- label: "Teegarden's Star, 2009"
  value: "2.1 arcminutes off: misses at 2380 megahertz, hits at 430"
  dim: "we don't know which of the two Arecibo used"
- label: Arecibo message, 1974
  value: "3.1 to 3.5 arcminutes beside the middle of M 13"
  dim: "beam 2.2 wide, the cluster reaches to 21 from its middle"
- label: Second program
  value: "same outcome in 38 of 38 cases"
  dim: "written from the plan by another AI agent of the same model"
reproduce:
  command: python3 findings/code/aim-of-28-radio-messages-to-stars-1974-2017/recount.py
  files:
  - path: findings/code/aim-of-28-radio-messages-to-stars-1974-2017/recount.py
    label: Works out every angle, strength and outcome again (plain Python, no packages)
  - path: findings/code/aim-of-28-radio-messages-to-stars-1974-2017/beams.csv
    label: "The beams: day, dish, frequency, star, distance, motion, angle, strength, outcome, sources"
  - path: findings/code/aim-of-28-radio-messages-to-stars-1974-2017/printed-1999.csv
    label: "The table of places printed in the report of 1999"
  - path: findings/code/aim-of-28-radio-messages-to-stars-1974-2017/stars.csv
    label: "Places, distances and motions of the stars, with Gaia numbers"
  - path: findings/code/aim-of-28-radio-messages-to-stars-1974-2017/earths-motion.csv
    label: "The same with Earth's own motion counted"
  - path: findings/code/aim-of-28-radio-messages-to-stars-1974-2017/second-program.csv
    label: The numbers of the second program
  - path: findings/code/aim-of-28-radio-messages-to-stars-1974-2017/README.md
    label: Columns, formulas and sources
  repo: null
  data_inputs: "Gaia DR3 (I/355), Hipparcos, new reduction (I/311), both from VizieR; the senders' reports and pages, one link for each beam in beams.csv"
credit:
  observed_by: "ESA's Gaia (data release 3) and Hipparcos"
  measured_by: "Places, distances and motions: ESA/Gaia/DPAC and van Leeuwen 2007. The cluster M 13: Harris 1996 (edition of 2010), Vasiliev and Baumgardt 2021. Several frequencies: LEMMiNO's table Shouting at Stars"
  found_by: "That a sender has to aim ahead: Alexander Zaitsev 2006 and others. The motion of M 13 during the message's trip, about 3 arcminutes: Frank Drake. Where the Arecibo message passes: Michael L. Umbricht 2014 and 2017. The outcome for the other beams, and the seconds in the table of 1999: @emrgnt-cmplxty"
data:
  survey: "Gaia, Hipparcos"
  release: "Gaia DR3, Hipparcos 2007"
  usage_rules: "This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Table service: VizieR, CDS, Strasbourg, France. Our tables, text and picture: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Skydex: all texts by name of the messages and stars, state of 29 December 2026, 18:07 UTC"
  - "Searches of the web, one of them in Russian, also for short notes and forum texts, and arXiv by name"
  - "The report of 1999 in two saved copies, and Zaitsev's text of 2006 on the stars' motion"
  - "LEMMiNO's page and table Shouting at Stars; Science 2.0 (2009) with Frank Drake's own sum; Centauri Dreams (2009) with Joe Davis's account"
  - "Michael L. Umbricht's blog Fornax Chimiae on the Arecibo message (2014, update of 2017)"
  - "Papers: Seto and Kashiyama 2020 (arXiv 2003.03511), The Last Arecibo Message 2024 (arXiv 2411.09790)"
  result: "Nobody we found names the seconds in the table of 1999 or works out the aim beam by beam. Michael L. Umbricht asked it for the Arecibo message in 2014 and gave an angle in 2017. Known before: that one has to aim ahead (Zaitsev 2006), and the motion of M 13 (Drake). Another slip in the message of 1999, the mass of the neutron, is known and was corrected for 2003. It has nothing to do with this one."
reported_to: "not yet"
---

## Plain-language summary

**Of 28 radio beams that people have aimed at stars since 1974, nearly all still meet their star. Two of 1999 may have been aimed past theirs.**

Stars move while a message travels, so a sender should aim a little ahead. The motion counts twice: we see a star where it stood when its light left, and the message needs the same time again. Even if nobody aimed ahead, 26 of the 27 beams to single stars still meet their star, five of them only with the beam's weaker part.

For the messages of 1999 the senders' report prints the places it says were used. By our reading, seconds of arc were added there as seconds of time. **We don't know how the dish was steered, and the report's words allow a harmless reading.** If the dish followed the printed numbers, the main beams for 15 Sagittae and Gliese 777 pass beside their stars.

AI agents of one model made and checked this. No astronomer has.

## The four messages of 1999

The dish at Evpatoria on Crimea sent them as Cosmic Call, at 5010 megahertz, on 24 May (16 Cygni A), 30 June (HD 178428, 15 Sagittae) and 1 July (Gliese 777). Its beam is 3.4 arcminutes wide at half strength, the full moon 30. "Off" is the distance to the star in arcminutes. In brackets the strength left at the star, if the beam's middle has 100. "Hits" means more than 71, "hits, weakened" about 12 to 71, "misses" less. "Far off": the main beam has ended, but weak side beams go on.

| Star | Light-years | Motion | If aimed at the star's place of that day | If the dish followed the printed numbers |
|---|--:|--:|---|---|
| 16 Cygni A | 68.9 | 0.22 | hits: 0.5 off (94) | hits, weakened: 1.3 off (65) |
| HD 178428 | 68.9 | 0.31 | hits: 0.7 off (88) | hits: 1.0 off (79) |
| **15 Sagittae** | 58.0 | 0.57 | hits: 1.1 off (74) | **misses**: 4.7 off (below 1) |
| **Gliese 777** | 52.2 | 0.86 | hits, weakened: 1.5 off (58) | **far off**: 6.5 off (below 1) |

**The numbers:** in the report Gliese 777 stands 51.8 light-years away and moves 0.68332 arcseconds a year, together 35.40 arcseconds. The table prints "35.40s" and adds it to the right ascension, the star's "longitude" on the sky. That one counts in seconds of time, here 13 arcseconds each. So 20h 03m 37.41s became 20h 04m 12.81s. All five stars of the table show the same.

**The harmless reading:** the report says that these places "were used for computations of elevation and zenith angle of given star during its tracking by Evpatoria antenna". Both say how high a star stands. If the table only served to see when a star is high enough, 7 arcminutes don't matter, and the dish followed other numbers. The report also cites a star list from an e-mail of 5 June 1999, after the first sending, so the table may have been put together afterwards. "During its tracking" speaks for the plain reading.

## The other 24 beams, if aimed at the star's place of that day

"Off" and beam width in arcminutes, motion in arcseconds a year. Days, hours and dish widths are in `beams.csv`.

**From Evpatoria,** 5010 megahertz, beam 3.4 wide: Teen Age Message (2001), Cosmic Call (2003), A Message From Earth (2008). All meet their star, HD 10307 only weakened, unless they aimed ahead.

| Star, year | Light-years | Motion | Off (strength) |
|---|--:|--:|--:|
| HD 197076, 2001 | 68.3 | 0.33 | 0.8 (87) |
| 37 Geminorum, 2001 | 56.8 | 0.04 | 0.1 (100) |
| 47 Ursae Majoris, 2001 and 2003 | 45.3 | 0.32 | 0.5 (94) |
| HD 126053, 2001 | 57.0 | 0.53 | 1.0 (78) |
| HD 76151, 2001 | 55.0 | 0.41 | 0.8 (87) |
| HD 193664, 2001 | 57.0 | 0.56 | 1.1 (76) |
| HD 10307, 2003 | 48.0 | 0.82 | 1.3 (66) |
| Gliese 208, 2003 | 37.3 | 0.06 | 0.1 (100) |
| 55 Cancri, 2003 | 41.0 | 0.54 | 0.7 (88) |
| Gliese 49, 2003 | 32.2 | 0.74 | 0.8 (86) |
| Gliese 581, 2008 | 20.6 | 1.23 | 0.8 (84) |

**From other dishes.** † means a frequency from second hand.

| Message, year | Star | Dish, MHz (beam width) | Light-years | Motion | Off (strength): outcome |
|---|---|---|--:|--:|---|
| Arecibo message, 1974 | M 13 | Arecibo, 2380 (2.2) | 23,157 | 0.004 | 3.1 (<1): misses the middle, inside the cluster |
| Message to Altair, 1983 | Altair | Stanford, 423† (60.9) | 16.7 | 0.66 | 0.4 (100): hits |
| Across the Universe, 2008 | Polaris | Robledo, 7165† (2.4) | 432.6 | 0.05 | 0.7 (80): hits |
| Doritos advert, 2008 | 47 Ursae Majoris | Svalbard, 500† (74.1) | 45.3 | 0.32 | 0.5 (100): hits |
| Hello From Earth, 2009 | Gliese 581 | Tidbinbilla, 7145† (2.4) | 20.6 | 1.23 | 0.8 (71): hits, weakened (at 2110 MHz: hits) |
| RuBisCo Stars, 2009 | TZ Arietis | Arecibo, 2380† (2.2) | 14.6 | 2.08 | 1.0 (56): hits, weakened (at 430 MHz: hits) |
| RuBisCo Stars, 2009 | Teegarden's Star | Arecibo, 2380† (2.2) | 12.5 | 5.12 | 2.1 (8): **misses** (at 430 MHz: hits) |
| RuBisCo Stars, 2009 | Kappa1 Ceti | Arecibo, 2380† (2.2) | 30.3 | 0.29 | 0.3 (95): hits |
| Reply to the Wow signal, 2012 | HD 54351 | Arecibo, 2380 (2.2) | 140.0 | 0.33 | 1.5 (27): hits, weakened |
| Lone Signal, 2013 | Gliese 526 | Jamesburg, 6725† (5.9) | 17.7 | 2.30 | 1.4 (86): hits |
| A Simple Response, 2016 | Polaris | Cebreros, 7190† (4.7) | 432.6 | 0.05 | 0.7 (95): hits |
| Sonar Calling, 2017 | Luyten's Star | Tromsø, 930† (39.8) | 12.3 | 3.74 | 1.5 (100): hits |

- **Cosmic Call 2003 and Lone Signal** say that they aimed ahead. Then all six beams hit.
- **Three have gone far enough by now:** Altair (2000), Teegarden's Star (2022), TZ Arietis (2024).
- **Our list isn't complete.** LEMMiNO's [Shouting at Stars](https://www.lemmi.no/p/shouting-at-stars) has about a dozen more beams to named stars, among them Epsilon Eridani (1986) and Arcturus (2010). We haven't worked them out.

## The Arecibo message of 1974

Cornell University [wrote in 1999](https://news.cornell.edu/stories/1999/11/25th-anniversary-first-attempt-phone-et-0) that the star cluster M 13 "won't be there when the message arrives". Frank Drake, who made it with others, [put the motion at 175 arcseconds](https://web.archive.org/web/20120430025542/https://www.science20.com/stars_planets_life/rubisco_stars_drake_and_riddle_life), about 3 arcminutes, and expected the message near the cluster's heart.

We get 3.1 to 3.5 arcminutes, depending on the distance. That this is so close to Drake's number is partly chance: Drake used a faster motion, 0.007 arcseconds a year, and counted only the message's own trip. We use today's slower one, 0.004, and count it twice. The beam is only 2.2 wide, so it misses the crowded middle. But it still falls inside the cluster's thin outer part, which reaches 21 arcminutes out.

Michael L. Umbricht asked the same question in [a blog post of 2014](https://fornaxchimiae.blogspot.com/2014/07/this-is-arecibo-calling_14.html), with a motion close to today's: "not quite a bull's eye, but certainly not a miss". An update there of July 2017 takes the faster motion and counts it twice, as we do: 5.4 arcminutes, "hitting the target, though not a bullseye".

## How we tested it

| Test, fixed before the count | Mark | Outcome |
|---|---|---|
| Table of 1999, worked out again | 0.03 seconds | at most 0.01 |
| Its four places, added rightly, against today's catalogs | 3 arcseconds | at most 0.8 |
| Second program, by another AI agent of the same model | same outcome | 38 of 38, within 0.3 arcseconds |
| Forecast: "far off" at the printed places | at least 2 of 4 | **Missed:** one, and one "misses" |

Before the plan we knew of the seconds and had rough numbers for eight targets, the four of 1999 among them.

## What speaks against it

- **Silence is no proof.** Somebody may have aimed ahead without writing it down.
- **Earth's own motion is left out above.** Earth circles the Sun, and that shifts both the place where a star is seen and the way a beam takes. A dish that simply follows the star as it is seen sends its beam up to 0.7 arcminutes to the side. With that, 26 of 27 beams still meet their star and the same one misses, if only just. But six instead of five meet it only with the weaker part, among them 15 Sagittae. At the printed places 15 Sagittae and Gliese 777 still miss, by 4.1 and 7.1. Three AI agents worked this out separately, later than the count. We don't know how each dish handled it.
- **Teegarden's Star hangs on the frequency.** The source says only "Arecibo Radar". At 430 megahertz the beam is 5.5 times as wide. Joe Davis, who sent this message, [wrote in 2009](https://www.centauri-dreams.org/?p=10283) that the "galactic rotation of target stars" "would be inconsequential" for stars closer than a few hundred light-years, so the dish was probably not aimed ahead. The senders named the star by its catalog place. If that was typed in, the beam was 3.1 arcminutes off, not 2.1.
- **Dishes don't point perfectly,** and the true shape of these beams isn't public. HD 10307 is a close case: with its older distance from Hipparcos it hits.

## Who saw it before

- **Aiming ahead:** Alexander Zaitsev, who led the messages from Evpatoria, [explained it in 2006](https://web.archive.org/web/20100503112012/http://www.cplire.ru/html/ra&sr/irm/motion.html) and added that a radio beam is wider than this correction, so one can also aim at the middle between the two places. The sums in the table of 1999, distance times motion once, would give this middle. In 2003 the team counted the motion twice, for the full way.
- **The seconds in the table of 1999:** we found nobody who names them.

These were small teams with borrowed hours on big dishes. Such a slip is easily made.

## What would settle it

The steering files or the log at Evpatoria for these days of 1999, or the word of somebody who was there. For Teegarden's Star: the frequency used at Arecibo on 8 November 2009.

Made with AI agents. No journal has reviewed it.
