---
id: quiet-cepheid-beat-tripled-2015-2019
name: "Gaia DR4 4655017810351157120: a Cepheid whose beat was too weak to see from 2001 to 2008 and tripled from 2015 to 2019"
short_description: "A pulsating star showed no beat in 366 old measurements. From 2015 to 2019 its swing tripled, and it still beats"
claim: "The Cepheid Gaia DR4 4655017810351157120 in the Large Magellanic Cloud (beat 4.374 days, found by Gaia's team) showed no beat in OGLE's 366 infrared measurements from 2001 to 2008: a swing above about 0.020 magnitudes would have shown. In Gaia's light its swing grew from 0.061 ± 0.005 (2015) to 0.188 ± 0.008 magnitudes (2019). TESS sees the beat from 2018 to 2025, strongest in 2019, and ATLAS from 2022 to 2026 at a steady level. So it swings at least three times as strongly now as in 2001 to 2008. The climb itself is seen by Gaia alone. Why it grew is open. Of 31 such Cepheids we asked about, 15 had no entry in the old maps, and this was the only one that came out quiet: about 1 in 1,100 Cepheids within some twelve years (95% range 1 in 250 to 1 in 50,000)."
claim_type: measurement
kind: Cepheid with a growing pulsation
uat:
- Cepheid variable stars
- Stellar pulsations
- Large Magellanic Cloud
- Light curves
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-31'
status: finding
viewer: figure
images:
  figure: findings/assets/quiet-cepheid-beat-tripled-2015-2019/course.webp
  figure_caption: "Top: how far the star swings in one beat, by year, brought to red light. 0.1 magnitudes is about 10 percent. Blue band: the most that OGLE's 366 measurements allow for 2001 to 2008. Orange: Gaia. Purple: TESS, about 15 percent higher than Gaia in the same year, which is within the error of the comparison. Green: ATLAS, one value a year. Bottom: Gaia's single measurements laid over each other at the beat of 4.374 days. Gray crosses are two bad points of May 2015, one of them lies much lower than drawn."
coords:
  ra_deg: 71.109063
  dec_deg: -69.868559
identifiers:
- "Gaia DR4 4655017810351157120"
summary_rows:
- label: Star
  value: "a Cepheid of 15th magnitude, beat 4.374 days"
  dim: "in the Large Magellanic Cloud, called a Cepheid by Gaia's team since 2022"
- label: "Swing, 2001 to 2008"
  value: "too small to see, at most about 0.020 magnitudes"
  dim: "OGLE, 366 measurements in infrared light"
- label: "Swing, 2015 to 2019"
  value: "0.061 ± 0.005, 0.081 ± 0.006, 0.117 ± 0.006, 0.162 ± 0.014, 0.188 ± 0.008"
  dim: "Gaia, all visible light, one value for each year or so"
- label: "Swing, 2022 to 2026"
  value: "0.106 to 0.117 magnitudes in red light, level"
  dim: "ATLAS; each ± 0.008. Gaia's 0.188 is 0.141 in red light"
- label: Blue against red
  value: "1.73 ± 0.13 times as much swing in blue"
  dim: "six known Cepheids: 1.67 to 1.79"
- label: How often
  value: "about 1 in 1,100 Cepheids within some twelve years"
  dim: "95% range 1 in 250 to 1 in 50,000, from one star among 31 asked about"
- label: Strongest doubt
  value: "Gaia alone saw the climb"
  dim: "and the planned test against a tilting pair of stars was missed"
reproduce:
  command: python3 findings/code/quiet-cepheid-beat-tripled-2015-2019/check.py
  files:
  - path: findings/code/quiet-cepheid-beat-tripled-2015-2019/check.py
    label: "Counts 43 numbers again (plain Python, no packages)"
  - path: findings/code/quiet-cepheid-beat-tripled-2015-2019/gaia-light.csv
    label: "Gaia's 176 single measurements of the star in three colors"
  - path: findings/code/quiet-cepheid-beat-tripled-2015-2019/course.csv
    label: "The swing and its timing by telescope and year"
  - path: findings/code/quiet-cepheid-beat-tripled-2015-2019/asked.csv
    label: "The 104 stars of the search and what the old maps say"
  - path: findings/code/quiet-cepheid-beat-tripled-2015-2019/README.md
    label: "Columns, factors, and what the program does not count again"
  repo: null
  data_inputs: "Gaia DR4 (single measurements); OGLE-III star maps and OGLE's Collection of Variable Stars; TESS full pictures (MAST); ATLAS pictures (Small Bodies Node); MACHO; EROS-2; SkyMapper DR4"
credit:
  observed_by: "Gaia (2014 to 2020), OGLE (2001 to 2008), TESS (2018 to 2025), ATLAS (2022 to 2026)"
  measured_by: "@emrgnt-cmplxty, from public data"
  found_by: "The star: Gaia's team (Ripepi and others). Its quiet years and its growth: @emrgnt-cmplxty"
data:
  survey: "Gaia, OGLE, TESS, ATLAS"
  release: "Gaia DR4; OGLE-III maps (Udalski and others 2008); TESS sectors 1 to 98; ATLAS pictures 2022 to 2026"
  usage_rules: "ESA/Gaia/DPAC. OGLE's collection and maps with the papers named. TESS: NASA, from MAST. ATLAS: funded by NASA (NN12AR55G, 80NSSC18K0284, 80NSSC18K1575), pictures from the Small Bodies Node. MACHO: public domain. SkyMapper DR4: doi 10.25914/5M47-S621. Our text, tables and picture: CC BY 4.0. Our program: Apache 2.0."
known_check:
  date: '2026-12-31'
  sources:
  - "Skydex: all tables by place and Gaia number (state of 29 December), texts and live index by name and by subject, open pull requests (31 December)"
  - "Lists of variable stars: OGLE's eleven lists for the Cloud, EROS-2, MACHO, ASAS-SN, VSX, SIMBAD; ATLAS's and ZTF's lists don't reach so far south"
  - "Gaia's own class table: 99 percent Cepheid, 0.6 percent egg-shaped pair"
  - "Papers: Ripepi and others 2026 (arXiv 2612.03559), Soszynski and others 2008 and 2016 (arXiv 0808.2210, 1601.02020), Buchler and Kollath 2002 (astro-ph/0110488)"
  - "GitHub, OpenAlex, DataCite, arXiv and the web by subject, eight public archives of other groups"
  result: "The star and its beat are Gaia's. In none of the places asked is its growth described, nor another Cepheid that was quiet before it beat without having been known to beat earlier. OGLE's light of this star after 2008 isn't public."
reported_to: "not yet"
---

## Plain-language summary

**This star swells and shrinks every 4.4 days. From 2001 to 2008 its beat was too weak to see. From 2015 to 2019 it tripled, and in 2026 the star still beats strongly.**

It is a Cepheid, a giant star that pulses like a slow heart. Gaia's team found it. We asked old star maps which such stars had been quiet before. Of 31 stars, 15 had no entry there, and this was the only one that came out quiet. We don't know why its beat grew. By theory it is more likely a beat that comes and goes than a star that has just begun to pulse. The main doubts: only Gaia saw the climb, and a planned test against two close stars was missed.

## Introduction

- **Swings that change are known.** Polaris, the North Star, almost lost its beat and regained some of it ([Bruntt and others 2008](https://arxiv.org/abs/0804.3593)). [V473 Lyrae](https://arxiv.org/abs/1406.0494) swells and fades every 1,200 days, and slower every 14.5 years. [OGLE-SMC-CEP-2046](https://skydex.org/ogle-smc-cep-2046), described by Haden Wasserbaech, almost stopped, came back and faded again. Josh Ludan found two stars that build up for years and collapse, [one every four years](https://skydex.org/asassn-v-j183007-cepheid-swing-changes), [one every five to six](https://skydex.org/tyc-7662-1647-1-swing-grows-and-collapses).
- **Others looked for beginners.** OGLE's astronomers listed Cepheids with tiny swings that may be entering or leaving the range in which stars pulse ([2008](https://arxiv.org/abs/0808.2210)), and three that fell silent ([2016](https://arxiv.org/abs/1601.02020)).
- **The star.** Gaia's third release (2022) called it a Cepheid, the fourth gives the beat. It fits the 1,174 Cepheids that [Ripepi and others (2026)](https://arxiv.org/abs/2612.03559) count as Gaia's own finds.

## Methods

1. From Gaia's fourth release and OGLE's lists we took 104 Cepheids of the Magellanic Clouds that stood in none of the lists from before 2009 that we asked.
2. OGLE's star maps give the scatter of each star's brightness from 2001 to 2008. We compared it with quiet stars nearby. The marks were fixed beforehand, the maps opened once.
3. One star came out quiet. For it we wrote a second plan, with tests on known Cepheids before each look.
4. "Swing" is the full height of one wave with the beat of 4.374 days, fitted to each span of time.

## Results

| Years | Telescope | Swing, in magnitudes |
|---|---|---|
| 2001 to 2008 | OGLE, 366 times, infrared | at most about 0.020 |
| 2015.0 | Gaia, all visible light | 0.061 ± 0.005 |
| 2015.9 | Gaia | 0.081 ± 0.006 |
| 2017.0 | Gaia | 0.117 ± 0.006 |
| 2018.0 | Gaia | 0.162 ± 0.014 |
| 2019.2 | Gaia | 0.188 ± 0.008 |
| 2022 to 2026 | ATLAS, brought to red light | 0.109, 0.106, 0.114, 0.117, 0.112, each ± 0.008 |

*For comparison: 0.188 in all visible light is 0.141 in red and 0.138 in infrared light. If all of OGLE's scatter were swing, it would be 0.027, still about a quarter of any year since 2022.*

- **It grew fast.** Until 2018 the swing doubled in about two years, 0.4 percent with each beat. A straight line that starts from zero in 2013 fits as well. The mean brightness stayed the same to 0.006 magnitudes.
- **Then it stopped growing.** TESS watched the star in 43 stretches of about 25 days. The beat lies at the star's own place and in step with Gaia. In 2023 it was 21 percent smaller than in 2018 and 2019 ("smaller" by our rule), in 2025 14 percent ("level"). A second agent gets 22 and 23 percent and calls both "can't tell".
- **Its clock isn't steady.** From 2021 to 2025 the beat came earlier and earlier, by a fifth of a beat in all.
- **How often?** We asked about 31 stars that swing by 0.07 or more today. A quiet one would have been noticed in 15 of 100 cases: about half have no entry in the old maps, and small swings hide in the noise. One came out. That makes about 1 in 1,100 Cepheids within some twelve years, with a range from 1 in 250 to 1 in 50,000. For ten stars, this one among them, our exam had too few calm stars of the same brightness, and our rule counts them as never noticed. With this star judged by the 15 there are, it is 1 in 1,300. The other nine are fainter than every star of the exam.

| Test | Outcome |
|---|---|
| Old maps: known Cepheids must not look quiet, quiet stars must | passed; none of 104 known Cepheids looked three times weaker |
| Does Gaia feign growth? Eight known Cepheids around the star | passed: 34 of 39 values level, 85 percent needed. One star came close to the limit |
| TESS on the same eight | passed |
| The star in TESS: strength, place, timing, size | passed |
| ATLAS: 46 known Cepheids, 8 swings planted into its pictures | passed |
| Another agent measured ten numbered light tables without names, this star among them | passed: right word for all ten. One of five yearly values differs, 0.131 for 2017 against our 0.117 |
| Do tilting pairs always swing less in blue than this star? | **Missed:** 7 of 8, 95 percent needed. For 12 of 20 pairs the light was too poor |
| WISE, infrared | **Missed** by one: 13 of 18 calm tests, 14 needed. We didn't look at the star with it |
| SkyMapper, a telescope in Australia that also looked between 2015 and 2019 | **Missed:** one steady star seemed to grow. We don't count it |

*The marks for SkyMapper were written when we already knew that its light of this star seems to grow, too.*

## Discussion

**What it could be.** In theory a star that enters the pulsing range stays quiet for about a thousand years and then climbs ([Buchler and Kolláth 2002](https://arxiv.org/abs/astro-ph/0110488)). From that paper's example follows a doubling in about 17 years. This star was eight times faster. So it had probably been in the range for long, had beaten before and paused.

**What speaks against it**
- **A tilting pair.** Two close stars pull each other into egg shapes. If their orbit tilts, their swing can grow, about the same in all colors. Josh Ludan describes such a likely case, [V2173 Cygni](https://skydex.org/v2173-cygni-swing-tripled). This star swings 1.73 ± 0.13 times as much in blue as in red, like known Cepheids. Our test of that argument was too weak. A sum made afterwards is simpler: by brightness and color the star is about 48 times as wide as the Sun. In a pair that circles in two beats, 8.7 days, and weighs ten Suns, each star has room for about 15. For 48 it would have to weigh 100 Suns or more. A fainter pair hidden behind the star stays possible.
- **Two steady beats** drifting in and out of step don't fit the quiet years.
- **A neighbor's light** doesn't explain it: OGLE's map and Gaia show nothing within 3 arcseconds that is bright enough.
- **A slow cycle** longer than about 25 years can't be ruled out. [OGLE-LMC-CEP-1451](https://skydex.org/leavitt-cepheids-a-century-later) grew about fivefold from 2001 to 2019 and sinks again.
- **The climb is Gaia's alone.** Two bad points of May 2015 are left out. With them the value for 2015 would be 0.139. Without that whole year the swing still grows from 0.081 to 0.188.

**What would settle it:** the star's speed through one beat, from spectra, and OGLE's unpublished years since 2010, which would show the start of the climb.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
