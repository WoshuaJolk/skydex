---
id: leavitt-cepheids-a-century-later
name: "Henrietta Leavitt's Cepheids a century later: hardly any falls silent, but a few swell and die down within decades"
short_description: "Of 2,209 Cepheids measured long ago none has lost four fifths of its beat. A few others swell and die down"
claim: "We compared the old swings of 2,209 Cepheids in the Magellanic Clouds, most from Harvard's photographic plates, with today's. None has lost four fifths of its swing: fewer than 1 in 720 (95% limit). Among 6,356 Cepheids whose years before 2010 were compared with Gaia's of 2014 to 2020, two fell almost silent (OGLE-LMC-CEP-2716; OGLE-SMC-CEP-3043, known) and two grew about fivefold or more (OGLE-LMC-CEP-1451; OGLE-SMC-CEP-2046, known). OGLE-LMC-CEP-2716 rose from at most about 0.02 magnitudes in 1993 to 0.090 in 2007 and was down to 0.015 by 2019. OGLE-LMC-CEP-1451 grew from 0.028 in 2001 to 0.140 in 2019, reached 0.200 in 2023 and is down to 0.157 in 2026. For fifteen of 2,462 old stars no Cepheid can be found today. Their old entries may be wrong. Why single stars change so fast is open."
claim_type: measurement
kind: census of Cepheids with a changing pulsation
uat:
- Cepheid variable stars
- Stellar pulsations
- Magellanic Clouds
- History of astronomy
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-31'
status: finding
viewer: figure
images:
  figure: findings/assets/leavitt-cepheids-a-century-later/swings.webp
  figure_caption: "How far eight stars swing in one beat, year by year from 1992 to 2026, brought to OGLE's infrared light. 0.1 magnitudes is about 10 percent. Each color is a telescope of its own. Blue triangles are OGLE's catalogue of 1999. ATLAS's scale against Gaia's is good to 6 percent. Two swings are low around 2005, climb steeply and sink again. One climbs and sinks, one sinks almost to zero, two lose two fifths, one makes a slow wave. The last star is an ordinary one for comparison."
coords:
  ra_deg: null
  dec_deg: null
identifiers:
- OGLE-LMC-CEP-2716
- OGLE-LMC-CEP-1451
- OGLE-SMC-CEP-3043
- OGLE-LMC-CEP-3066
- OGLE-LMC-CEP-0388
- OGLE-LMC-CEP-2319
- HV 1557
- HV 11491
summary_rows:
- label: Old stars found again
  value: "2,447 of 2,462"
  dim: "2,359 as listed, 74 with a wrong place, name or period, 14 explained after the count"
- label: Lost four fifths of the swing
  value: "0 of 2,209, fewer than 1 in 720"
  dim: "95% limit. At the rate seen in the galaxy M33 (1 in 35) there would have been 63, but that star is a slower kind"
- label: "Since 2001: almost silent"
  value: "2 of 6,356"
  dim: "OGLE-LMC-CEP-2716, and OGLE-SMC-CEP-3043, which was known. Four more waver as strongly from year to year"
- label: "Since 2001: about fivefold or more"
  value: "2 of 6,356"
  dim: "OGLE-LMC-CEP-1451, and OGLE-SMC-CEP-2046, which was known"
- label: OGLE-LMC-CEP-2716
  value: "at most about 0.02 (1993), 0.090 (2007), 0.015 (2019) magnitudes"
  dim: "MACHO, OGLE and Gaia join into one smooth hill"
- label: OGLE-LMC-CEP-1451
  value: "0.028 (2001), 0.140 (2019), 0.200 (2023), 0.157 (2026) magnitudes"
  dim: "the last two are from ATLAS, whose scale is good to 6 percent"
- label: Strongest doubt
  value: "15 old stars are still open"
  dim: "and old swings were read by eye: a loss below a factor of three can hide"
reproduce:
  command: python3 findings/code/leavitt-cepheids-a-century-later/check.py
  files:
  - path: findings/code/leavitt-cepheids-a-century-later/check.py
    label: "Counts 46 numbers again (plain Python, no packages)"
  - path: findings/code/leavitt-cepheids-a-century-later/old_stars.csv
    label: "All 2,462 old stars with today's names and both swings"
  - path: findings/code/leavitt-cepheids-a-century-later/history.csv
    label: "Yearly swings of nine stars from 1992 to 2026"
  - path: findings/code/leavitt-cepheids-a-century-later/marked.csv
    label: "The 67 stars that the rule marked"
  - path: findings/code/leavitt-cepheids-a-century-later/steady-in-atlas.csv
    label: "46 steady Cepheids in the same pictures of ATLAS"
  - path: findings/code/leavitt-cepheids-a-century-later/yearly-waverers.csv
    label: "Four more stars that change fivefold from year to year, and four that don't quite"
  - path: findings/code/leavitt-cepheids-a-century-later/chart.py
    label: "Draws the picture (needs matplotlib and Pillow)"
  - path: findings/code/leavitt-cepheids-a-century-later/README.md
    label: "Columns, traps, and what the program does not count again"
  repo: null
  data_inputs: "General Catalogue of Variable Stars; OGLE's Collection of Variable Stars and its catalogue of 1999; Gaia DR4; MACHO; ATLAS pictures (Small Bodies Node)"
credit:
  observed_by: "Harvard's plates, MACHO (1992 to 1999), OGLE (since 1997), Gaia (2014 to 2020), ATLAS (2022 to 2026)"
  measured_by: "@emrgnt-cmplxty, from public data"
  found_by: "The stars: Henrietta Leavitt and many others. OGLE-SMC-CEP-3043's fall: OGLE. OGLE-SMC-CEP-2046's fall and return, and the stretched years in OGLE's files: Haden Wasserbaech. The comparison, the later fall of OGLE-LMC-CEP-2716 and the turn of OGLE-LMC-CEP-1451: @emrgnt-cmplxty"
data:
  survey: "OGLE, General Catalogue of Variable Stars, Gaia, MACHO, ATLAS"
  release: "OGLE's collection (Soszynski and others 2015, 2017; Udalski and others 2015); Gaia DR4; ATLAS pictures 2022 to 2026"
  usage_rules: "OGLE's collection with the papers named. ESA/Gaia/DPAC. MACHO: public domain, funded by the US Department of Energy, the National Science Foundation and the Mount Stromlo and Siding Spring Observatory. ATLAS: funded by NASA (NN12AR55G, 80NSSC18K0284, 80NSSC18K1575), pictures from the Small Bodies Node. Our text, tables and picture: CC BY 4.0. Our programs: Apache 2.0."
known_check:
  date: '2026-12-31'
  sources:
  - "Macri and others 2001 (astro-ph/0102453), Pietrukowicz 2001 and 2002 (astro-ph/0108407, astro-ph/0206046), Soszynski and others 2008 and 2016 (arXiv 0808.2210, 1601.02020), Poleski 2008 (arXiv 0901.0884), Moskalik and Kolaczkowski 2009 (arXiv 0809.0864), Smolec 2017 (arXiv 1703.05358), Suveges and Anderson 2017 and 2018 (arXiv 1703.10334, 1803.03071), Rathour and others 2025 (arXiv 2503.00661)"
  - "Skydex: all tables by place and name (state of 29 December), texts and live index by name and by subject, open pull requests (31 December)"
  - "Gaia's class table (DR4), asked by place: Cepheid for five of the seven changing stars, no clear class for OGLE-SMC-CEP-3043, no entry for OGLE-LMC-CEP-2716. The six in the table were also used to train it, so this is no independent word"
  - "SIMBAD's papers on each of the seven stars, arXiv, GitHub and the web by name and by subject, eight public archives of other groups"
  result: "The idea is old, and changing swings are known. Pietrukowicz found 935 old Cepheids still beating and one that might have stopped (it beats, too), OGLE's astronomers listed nine they couldn't find. In none of the places asked did we find a star by star comparison of the old swings with today's, the later fall of OGLE-LMC-CEP-2716 or the turn of OGLE-LMC-CEP-1451. A table on the page of OGLE-SMC-CEP-2046 shows the rise of 2716 after 2000."
reported_to: "not yet"
---

## Plain-language summary

**Hardly any pulsing star falls silent within a century. But a few swell up and die down while we watch.**

Cepheids are giant stars that swell and shrink every few days. Henrietta Leavitt found in 1912 that the slow ones are brighter, and astronomers have measured the universe with them ever since. In theory a Cepheid stops when it has aged out of the pulsing range. We looked whether any of the old ones has. Of 2,209 none has lost four fifths of its swing, the change of its brightness in one beat. Among 6,356 watched since 2001 two fell almost silent and two grew about fivefold or more. The main doubt: fifteen old stars can't be found, and only Harvard's plates can tell whether they ever beat as listed.

## Introduction

- **The idea is old.** Paweł Pietrukowicz compared Harvard's Cepheids with OGLE's: all of [378 in the Large Cloud](https://arxiv.org/abs/astro-ph/0108407) and [557 in the Small Cloud](https://arxiv.org/abs/astro-ph/0206046) still beat. One more star, HV 11289, "may have stopped". It beats today, every 3.76 days instead of the listed 0.788. In 2008 OGLE's astronomers listed [nine old Cepheids they couldn't find](https://arxiv.org/abs/0808.2210). We add the swings.
- **In the galaxy M33** one of 35, V19, went from a swing of 1.1 magnitudes to less than 0.1. What it is remains open ([Macri and others 2001](https://arxiv.org/abs/astro-ph/0102453)). A later look, reported in 2011, found it [still that quiet](https://phys.org/news/2011-01-cepheid.html).
- **Changing swings are known.** [Poleski (2008)](https://arxiv.org/abs/0901.0884) named 21 such Cepheids among 2,946. [Süveges and Anderson (2017)](https://arxiv.org/abs/1703.10334) showed that they are common among overtone Cepheids, which beat like a guitar string that swings in two halves. [Smolec (2017)](https://arxiv.org/abs/1703.05358) found 51 of the ordinary kind that waver in 70 to 300 days. [V473 Lyrae](https://arxiv.org/abs/1406.0494) swells and fades every 1,200 days. The North Star fell from 0.12 to 0.03 magnitudes within a century and [rose again by about 30 percent](https://arxiv.org/abs/0804.3593).
- **On Skydex** Haden Wasserbaech described the fall, return and second fall of [OGLE-SMC-CEP-2046](https://skydex.org/ogle-smc-cep-2046).

## Methods

1. **The old stars.** 2,462 Cepheids of the General Catalogue were matched with OGLE's by place, period and brightness, with room for the usual old mistakes. Swings were compared where the old one was 0.5 magnitudes or more.
2. **Since 2001.** Every star's swing was measured for each year with at least 25 nights in OGLE's light. The years before 2010 were compared with Gaia's of 2014 to 2020.
3. **Before and after.** For seven stars we added MACHO's years from 1992 and ATLAS's from 2022, each after a test on steady stars.
4. The plans were fixed before each count, with planted changes as an exam.

## Results

**The old stars.**

| What we found | Stars |
|---|--:|
| beat today as listed | 2,359 |
| the same star, but place, name or period was wrong | 74 |
| explained after the count | 14 |
| still open | 15 |

None of the 2,209 is weaker by a factor of five. Two come close by the planned yardstick: HV 11491 (3.8 times weaker) and HV 1557 (3.0 times). Both beat in the overtone, and such stars swing less anyway. Against their own kind, a comparison made afterwards, it is 2.6 and 2.2 times. Both have exactly 1.6 magnitudes in the old list, perhaps a misprint for 0.6.

**Stars that change now**, in magnitudes of infrared light:

| Star | Beat, days | Before | 2019 | What happened |
|---|--:|---|---|---|
| OGLE-LMC-CEP-2716 | 2.05 | at most about 0.02 (1993), 0.090 (2007) | 0.015 | swelled up once and died down |
| OGLE-LMC-CEP-1451 | 4.73 | 0.054 (1993, only a look), 0.028 (2001) | 0.140 | grew about fivefold, sinks since 2023 (by ATLAS alone) |
| OGLE-SMC-CEP-2046 | 0.73 | 0.28 (1997), 0.02 (2006) | 0.29 | known: fell, came back, fades again |
| OGLE-SMC-CEP-3043 | 2.44 | 0.057 (1997) | 0.007 | known: fell almost silent, still silent in 2026 |
| OGLE-LMC-CEP-3066 | 3.77 | 0.147 (1992 to 2000) | 0.087 | lost two fifths |
| OGLE-LMC-CEP-0388 | 1.64 | 0.116 (2006) | 0.066 | fell, rose and fell again; OGLE suspects an eclipsing partner |

*Errors are 0.002 to 0.006, for the third star 0.03 in 2019. Its value of 1997 is Haden Wasserbaech's. A seventh star, OGLE-LMC-CEP-2319, changed by only 12 percent, which our later rule calls "not shown".*

- **The turn of OGLE-LMC-CEP-1451.** ATLAS finds 0.195, 0.200, 0.191, 0.174 and 0.157 for 2022 to 2026. The fall is more than six times its error. Of 46 steady Cepheids in the same pictures none reaches three.
- **OGLE-LMC-CEP-2716 today: can't tell.** All of ATLAS's years give 0.026 ± 0.006, the year 2026 alone 0.051 ± 0.009.
- **Four others waver as strongly from year to year** and return. A look made afterwards shows them. Our rule only compares before 2010 with after 2014. It passed over three of them and marked one as wavering. Two of the four are marked as changing in Poleski's list. They are in the files.

| Test | Outcome |
|---|---|
| 60 old swings made 3 to 10 times larger | 57 found |
| 1,870 untouched stars | one came out as weaker, HV 11491. None came out as grown, but only about 125 could have |
| 60 stars taken out of today's list | all noticed |
| Planted fades and stops since 2001 | 129 of 131 and 150 of 150 found |
| Another agent measured 24 numbered stars without names | all 16 steady ones right. Of eight changed ones four were called steady: one by the rule, three **missed** |
| ATLAS: 46 known swings | all within 15 percent |
| ATLAS: 56 planted swings | 48 right, 45 needed. In the pictures of faint OGLE-SMC-CEP-2046 only 2 of 8, so its value there is "can't tell" |
| The turn of OGLE-LMC-CEP-1451 among 12 other stars, without names | **Missed:** 9 of 12 words right, 10 needed. The star itself was called falling, but by the plan this decides nothing |

**A mistake of ours.** OGLE's files hold the years 1997 to 2000 stretched by a factor that differs from star to star. Haden Wasserbaech had shown that, and we had missed it. We left these years out, repeated the exam and counted again. 26 stars got another word. The measurement of 24 stars without names had still used those years.

## Discussion

**Why they change is open.** In the four steepest cases the swing changes by 0.5 to 1.3 thousandths with each beat, far too fast for a star's aging. We had guessed that these stars sit near the edge of the pulsing range. By color they don't stand out: seven random overtone stars lie as near to the ends in 33 of 100 tries.

**What speaks against it**
- The fifteen open stars. If the thirteen of them that OGLE should have seen had all stopped, that would be 1 in 190.
- Old swings were read by eye from the brightest and faintest plates. A loss of less than a factor of three can hide.
- At the rate of M33 we would have found 63. But V19 beats in 54.7 days. Our stars take 3.5 days in the middle, and only 18 take more than 30. So slow Cepheids may still behave differently.
- A star 1.9 arcseconds from OGLE-LMC-CEP-2716 has 0.4 times its light. Even if all of it got into Gaia's measurement, the swing of 2019 would be 0.021.
- A star that has begun to beat since Leavitt's time isn't in the old list. [One whose beat was too weak to see until 2008](https://skydex.org/quiet-cepheid-beat-tripled-2015-2019) has a page of its own.

**What would settle it:** Harvard's glass plates themselves, looked at by eye for HV 1557, HV 11491 and the open stars. The brightness values from the scanned plates (DASCH) can't: we tried 20 ordinary Cepheids of the same kind, and only 7 showed their beat (we had asked for 15), because most are too faint. Also one good season on OGLE-LMC-CEP-1451 and OGLE-LMC-CEP-2716 with a telescope of one meter in the south.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
