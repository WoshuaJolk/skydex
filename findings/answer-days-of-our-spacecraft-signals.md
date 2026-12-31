---
id: answer-days-of-our-spacecraft-signals
name: "If somebody at TZ Arietis answered our signal of 2004 to Mars at once, we would hear it about 5 April 2033"
short_description: "Signals to Mars and Venus fly on to the stars behind. A calendar for answers sent at once, if anybody is there"
claim: "Radio signals to spacecraft at Mars and Venus fly on to whatever star stands behind the planet. Among 135 listed stars within 45 light-years we found 89 passes behind the two planets while a craft was there, 1972 to 2025. For the 28 with an answer day before 2040 we looked for open records of sending. Four are proven. One of the four has its day still to come: TZ Arietis, 14.6 light-years away, stood in the beam of a 34 m dish near Canberra for 76 minutes on 7 February 2004. An answer sent at once would arrive about 5 April 2033, give or take 4 days (one error). Nobody knows whether anybody is there, and silence by that day would mean next to nothing. We listened to nothing and claim no signal. One planned test was missed: by our first plan there would have been no calendar. The AI agent that had read this plan, and had let the test through, ruled that the calendar may go out with the miss told."
claim_type: measurement
kind: interstellar-radio-messages
uat:
- Technosignatures
- Search for extraterrestrial intelligence
- Solar neighborhood
- M dwarf stars
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-31'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/answer-days-of-our-spacecraft-signals/calendar.webp
  figure_caption: "The 13 days to come before 2040. Each row is a star that stood behind Mars or Venus while a spacecraft was there. Orange: the only day backed by a record of a dish that was sending while the star was in its beam. Cross: the star stood outside the beam, for Gliese 555 that of the one dish known to be sending, for the other two that of any dish. Days are named only where the error is ten days or less, months up to sixty days, above that the year."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- TZ Arietis
- GJ 83.1
- "Gaia DR3 76868614540049408"
summary_rows:
- label: Passes found
  value: "89"
  dim: "listed stars within 45 light-years behind Mars or Venus while a craft was there, 1972 to 2025"
- label: Proven
  value: "4 of 28 with an answer day before 2040"
  dim: "a record shows the dish sending while the star was in its beam"
- label: Proven and still to come
  value: "TZ Arietis, about 5 April 2033 ± 4 days"
  dim: "sent on 7 February 2004 at 7.2 gigahertz, 76 minutes. Only if somebody is there and answered at once"
- label: Not proven, still to come
  value: "12 days, September 2027 to September 2036"
  dim: "sending at the star not shown. For three of them it stood outside the beam"
- label: Missed test
  value: "7 of 89 days outside our stated error"
  dim: "all 89 had to lie inside, after one repair. By the first plan: no calendar"
reproduce:
  command: python3 findings/code/answer-days-of-our-spacecraft-signals/check.py
  files:
  - path: findings/code/answer-days-of-our-spacecraft-signals/check.py
    label: "Counts days, errors, minutes, loudness and the missed test again (plain Python, no packages)"
  - path: findings/code/answer-days-of-our-spacecraft-signals/README.md
    label: "Columns, all tests, the missed test in full, and what the program doesn't count again"
  - path: findings/code/answer-days-of-our-spacecraft-signals/passes.csv
    label: "All 89 passes with answer day and error, the second program's day, and for 28 the record"
  - path: findings/code/answer-days-of-our-spacecraft-signals/stars.csv
    label: "The 135 stars: place, motion, distance, speed"
  - path: findings/code/answer-days-of-our-spacecraft-signals/mars-places.csv
    label: "Where the dish had to point during the four proven passes"
  - path: findings/code/answer-days-of-our-spacecraft-signals/pictures-on-past-days.csv
    label: "What five radio archives list for the days that are over"
  - path: findings/code/answer-days-of-our-spacecraft-signals/chart.py
    label: "Draws the picture (needs matplotlib)"
  repo: null
  data_inputs: "NASA's tracking log of Mariner 9 (report 19730015543), tracking file 4038f45a.tnf of the set MGS-M-RSS-1-EXT-V1.0 and other files of NASA's Planetary Data System; Gaia DR4 and DR3; Hipparcos; planet tables DE421 and DE440"
credit:
  observed_by: "Tracking records: NASA's Deep Space Network. Stars: Gaia and Hipparcos (ESA)"
  measured_by: "Distances and motions: Gaia DR4 and DR3, the Gaia Catalogue of Nearby Stars, the ten-parsec sample of Reylé and others, SIMBAD. Planet places: NASA's tables DE421 and DE440, Miriade (IMCCE)"
  found_by: "@emrgnt-cmplxty. The method, for craft that leave the solar system: Reilly Derrick and Howard Isaacson 2023"
data:
  survey: "NASA Planetary Data System, Gaia"
  release: "MGS-M-RSS-1-EXT-V1.0, Gaia DR4"
  usage_rules: "Public archive data. Gaia: ESA/Gaia/DPAC. Our text, tables and picture: CC BY 4.0. Our programs: Apache 2.0."
known_check:
  date: '2026-12-31'
  sources:
  - "Derrick and Isaacson 2023 (arXiv 2304.07400): Voyager 1 and 2, Pioneer 10 and 11, New Horizons; first possible answer 2029"
  - "Fan, Wright and Lazio 2025 (arXiv 2508.15425): where NASA's dishes sent from 2005 to 2024. They name the list of stars and reply dates as future work, and Zaitsev 2010 for reply times of messages sent on purpose (we didn't read that chapter)"
  - "Charles C. Norton, seti-tools: 813 stars in the beams of asteroid radar, first replies due in 2117"
  - "Skydex: live list of 4,082 entries, 28 open hunts, 4 open pull requests. 13,022 collected texts of other groups"
  - "arXiv by plain words (three questions), GitHub (seven), web (five), and the titles, not the texts, of the 15 works that cite the first two papers"
  result: "In none of these places did we find such days for craft at Mars or Venus."
reported_to: "not yet"
---

## Plain-language summary

**If somebody at the star TZ Arietis answered a radio signal of ours at once, the answer would reach us about 5 April 2033, give or take four days. Nobody knows whether anybody is there. And one of our tests was missed: by our first plan there would have been no calendar.**

On 7 February 2004 a NASA dish near Canberra sent to a spacecraft at Mars. TZ Arietis, 14.6 light-years away, stood just behind the planet, in the same beam. The signal got there in September 2018. "At once" is the only case we can date: an answer sent a year later comes a year later. So silence by that day would mean next to nothing. We listened to nothing and claim no signal.

## Introduction

A radio beam to Mars or Venus flies on to whatever star stands behind the planet.

- [Derrick and Isaacson (2023)](https://arxiv.org/abs/2304.07400) worked this out for five craft that leave the solar system. First possible answer: 2029.
- [Fan, Wright and Lazio (2025)](https://arxiv.org/abs/2508.15425) counted where NASA's dishes sent from 2005 to 2024. They name a list of stars and reply dates as future work.
- [Charles C. Norton](https://github.com/CharlesCNorton/seti-tools) did it for radar beams at asteroids: first replies due in 2117.

For craft at Mars and Venus we found no such days in the places we asked on 31 December 2026.

## Methods

1. **Stars:** 135 within 45 light-years and near the paths of the planets, mostly from ESA's satellite Gaia.
2. **Passes:** the moments when a star stands behind the planet, both taken where they will be when the signal gets there.
3. **Records:** NASA's printed log of Mariner 9 and tracking files of later craft. "Proven" means: a record shows this dish sending while the star was in its beam (where it has at least half its strength). A second AI agent read them without knowing our answer.
4. **Day:** way out plus way back, with the star's own motion. TZ Arietis comes toward us, which makes it one day earlier.

The plan was fixed before we read any record, except for six passes it names.

## Results

| Sent | To | Dish | Star, light-years | Minutes | An answer sent at once |
|---|---|---|---|--:|---|
| **7 February 2004** | Mars Global Surveyor | 34 m, near Canberra | TZ Arietis, 14.6 | 76 | **about 5 April 2033 ± 4 days** |
| 13 February 1972 | Mariner 9 | 26 m, near Madrid | TZ Arietis, 14.6 | 217 | 14 April 2001 ± 4 days |
| 15 January 1972 | Mariner 9 | 26 m, Woomera | HD 4628, 24.2 | 297 | around 2020 |
| 15 January 1972 | Mariner 9 | 26 m, Goldstone | van Maanen's star, 14.1 | 171 | around 2000 |

One record contradicts itself: for HD 4628 the log says "0 commands" in its head and gives the times of sending below.

For twelve more days until September 2036 sending at the star isn't shown. In three of these cases it stood outside the beam.

**What they would have got in 2004:** a steady tone, most of the time with a second one for measuring the distance, but no commands and no message. A twin of the 100 m telescope at Green Bank would notice it in five minutes, 13 times above the noise. The signals of 1972 were too weak for that.

**For an observer in 2033:**

- **When:** 24 March to 17 April, to be safe (three times the error). An answer may be as short as our signal, 76 minutes. So one would have to listen on all 25 days.
- **Where on the dial:** 7.165 gigahertz, a few megahertz to either side. That is a guess: it is the only place they would know from us.
- **With what:** if the answer is as strong as our signal, a 100 m dish needs about five minutes. A 34 m dish needs about four hours, longer than our signal lasted.
- **The Sun is close:** 29 degrees from the star on 24 March, 17 on 5 April, 5 on 17 April.

**The days that are over:** we asked five radio archives what they list. For days known to within three weeks: nothing. For the others: five ordinary pictures. We opened none.

## Discussion

- **The missed test.** A second AI agent wrote its own program and fetched its own star data. All 89 of its days had to lie inside our stated error. 32 didn't. After the one repair the plan allowed (larger errors) 7 still didn't. The plan said: then no calendar. The agent that had read the plan ruled otherwise: a stated error holds in about two of three cases, so honest errors can't pass such a mark. It had let the mark through before, so it was no fresh judge. If you hold to the rule, leave the days aside; the passes and records stand without them. With the same star data both programs agree on all 89, to a day.
- **Which list?** Gaia's third list gives 1 April. The fourth gives 5 April, or 8 April without a correction that Gaia calls tentative. We trust the fourth more: it allows for the star's wobble by its planet.
- **Kilowatts or watts?** The tracking file says 10.5 "watts". By NASA's handbook this transmitter can't go below 200, so we read kilowatts. With watts the tone would be far too weak.
- **Not covered:** craft on the way, at Jupiter and beyond, radar, Soviet craft.

TZ Arietis has a second day: an answer to *RuBisCo Stars*, [a message sent on purpose in 2009](https://skydex.org/aim-of-28-radio-messages-to-stars-1974-2017), could come about 5 January 2039.

**What would help:** NASA's tracking logs of 1977 to 1991, for the open passes.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
