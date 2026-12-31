---
id: iras-r16489-3452-infrared-light-of-september-1983
name: "IRAS R16489-3452: an infrared light of September 1983 that was not there in March"
short_description: "IRAS saw a bright infrared light on 25 September 1983, but not in March. By 2010 it was gone. Perhaps a dusty nova."
claim: "At RA 253.0538, Dec -34.9653 in Scorpius the satellite IRAS saw a light of 2.14 ± 0.07 janskys at 12 micrometers in all four scans of 25 September 1983 (11:39 and 13:22 UTC). Nine scans on 4, 8 and 15 March 1983 show nothing there. In 2010 WISE lists nothing above 1.4 millijanskys within twice the error of the place, more than 1,000 times less. The color fits dust of about 820 kelvin (640 to 1,240), but it is rough. The entry stands in IRAS's list of rejected signals because it was seen on one visit only. A second agent found the same on nameless data; an earlier nameless round had missed one of its marks and doesn't count. What it was is open. It may have been a nova with fresh dust, but there is only one day, one satellite, no spectrum and no picture in visible light."
claim_type: candidate
kind: transient
uat:
- Transient sources
- Infrared sources
- Novae
- Sky surveys
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-31'
status: candidate
viewer: figure
images:
  cutout: null
  fov_arcsec: 300
  survey: unwise
  figure: findings/assets/iras-r16489-3452-infrared-light-of-september-1983/light.webp
  figure_caption: "Top: the same piece of sky, 40 arcminutes wide, in March 1983, in September 1983 and in 2010. The strong light to the right is a steady star. Bottom: the raw signal of all 13 scans over the place. The small bumps stand in one scan each, the light stands in all four of 25 September."
coords:
  ra_deg: 253.0538
  dec_deg: -34.9653
  epoch_mjd: 45602.5
identifiers:
- "IRAS R16489-3452"
summary_rows:
- label: 25 September 1983
  value: "2.14 ± 0.07 janskys"
  dim: "12 micrometers, four of four scans, 1 hour 43 minutes apart. A jansky is the unit of brightness for infrared and radio light"
- label: 4, 8 and 15 March 1983
  value: "nothing: -0.09 ± 0.04 janskys"
  dim: "nine scans, measured exactly at the place. The search itself took the highest bump nearby and got 0.16 to 0.20, as at any empty place"
- label: 1996 to 2007
  value: "nothing listed"
  dim: "MSX (1996) and AKARI (2006 to 2007), which list stars of 0.1 to 0.2 janskys around there"
- label: 2010
  value: "nothing above 0.0014 janskys"
  dim: "WISE's two lists, within twice the error of the place"
- label: Color
  value: "about 820 kelvin (640 to 1,240)"
  dim: "0.82 ± 0.08 janskys at 25 micrometers; fits hot dust, but it is rough"
- label: Measured again without names
  value: "2.22 ± 0.20; other visits 0.19, 0.17, 0.21"
  dim: "last of two rounds, all marks met; the earlier one missed a mark and doesn't count"
- label: What it may be
  value: "a nova with fresh dust, not shown"
  dim: "a red giant would still be bright today, a rock would be colder"
- label: Strongest doubt
  value: "one day, one satellite, no visible light"
  dim: "a fault of the telescope that nobody knows of is not ruled out"
- label: The search behind it
  value: "8 of 23 places changed, this is the only unknown one that is gone today"
  dim: "four were known before, two are red giants still there, one can't be told; second attempt, the one before had failed its own exam"
reproduce:
  command: python3 findings/code/iras-r16489-3452-infrared-light-of-september-1983/recount.py
  files:
  - path: findings/code/iras-r16489-3452-infrared-light-of-september-1983/recount.py
    label: "Measures the light again from the raw scans, with color, false lights and nameless rounds (plain Python, no packages)"
  - path: findings/code/iras-r16489-3452-infrared-light-of-september-1983/check.py
    label: Counts the exam and the opening again (plain Python, no packages)
  - path: findings/code/iras-r16489-3452-infrared-light-of-september-1983/raw-scans.csv
    label: "Raw signal of the 13 scans over the place, 30 arcminutes to each side"
  - path: findings/code/iras-r16489-3452-infrared-light-of-september-1983/crossings.csv
    label: "All 1,201 scans over the 68 places; the light is o15"
  - path: findings/code/iras-r16489-3452-infrared-light-of-september-1983/places.csv
    label: "The 68 places with the listed light and the word of the rule"
  - path: findings/code/iras-r16489-3452-infrared-light-of-september-1983/nameless-round-1.csv
    label: "Nameless round 1 with its key (doesn't count)"
  - path: findings/code/iras-r16489-3452-infrared-light-of-september-1983/nameless-round-1-answer.csv
    label: The answer of round 1
  - path: findings/code/iras-r16489-3452-infrared-light-of-september-1983/nameless-round-2.csv
    label: Last nameless round with its key
  - path: findings/code/iras-r16489-3452-infrared-light-of-september-1983/nameless-round-2-answer.csv
    label: The answer of the last round
  - path: findings/code/iras-r16489-3452-infrared-light-of-september-1983/README.md
    label: "Columns, details, and what the programs do not count again"
  repo: null
  data_inputs: "IRAS Point Source Catalog and its reject file; single scans from Scanpi, the IRIS maps of single passes and the list of pointed observations (all IRSA); MSX6C; AKARI/IRC; WISE All-Sky and AllWISE; 2MASS; DECaPS; Gaia, with DR4's single measurements; the plate catalog of the UK Schmidt Telescope. All public."
credit:
  observed_by: "IRAS (1983), MSX (1996), AKARI (2006 to 2007), WISE (2010), 2MASS, DECaPS, Gaia"
  measured_by: "The signal itself is listed by the IRAS team (Point Source Reject file). The single scans and the search: @emrgnt-cmplxty, from public data"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "IRAS; MSX; AKARI/IRC; WISE; 2MASS; DECaPS; Gaia"
  release: "IRAS PSC 2.1 and reject file; Scanpi; IRIS; MSX6C; AKARI/IRC of 2010; WISE All-Sky; AllWISE; DECaPS DR2"
  usage_rules: "Public archive data. AKARI is a JAXA project with the participation of ESA. WISE is a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, funded by NASA. Our tables, picture and text: CC BY 4.0. Our programs: Apache 2.0."
known_check:
  date: '2026-12-31'
  sources:
  - "Skydex: 7,043 texts of 31 December, 10:33 UTC, by place, name and subject; all tables by place (state of 09:18 UTC)"
  - "Seven other open archives on GitHub, 5,789 texts, by place and by subject (sci-archive, sci-publications, starlord, white-dwarfs-2026, astronomy-research, space, exploringtheuniverse)"
  - "SIMBAD: no infrared source within 75 arcseconds"
  - "85 lists at VizieR one by one: 22 have an entry within 75 arcseconds (the reject list itself and ordinary faint stars), 44 none, 19 hold no rows in the copy asked"
  - "Variable star index (VSX): at the place only an eclipsing pair of magnitude 17.4, 70 arcseconds away, without the flicker of an old nova in Gaia's 70 measurements; no nova within 15 arcminutes"
  - "402 novae: the nearest is V1281 Scorpii of 2007, 1.05 degrees away"
  - "HEASARC's joint list of X-ray sources: within 18 arcminutes only six faint ones from eROSITA, none closer than 10 arcminutes"
  - "SkyBoT: no comet, no asteroid brighter than magnitude 21 within 15 arcminutes at the time"
  - "176 IAU circulars from spring 1983 to summer 1984 (3785 to 3960): no nova or suspected nova within 1.5 degrees"
  - "Web and arXiv by name and, separately, by subject"
  result: "In none of the places asked is a light that came or went here mentioned. We didn't ask NASA ADS or Harvard's plates."
reported_to: "not yet"
---

## Plain-language summary

**On 25 September 1983 the satellite IRAS saw a bright infrared light in the constellation Scorpius. In March it had looked there nine times and seen nothing. By 2010 the place was more than 1,000 times fainter. It may have been a nova wrapped in fresh dust. That isn't shown: we have two hours of one day, no spectrum and no picture in visible light.**

A nova is an explosion on the surface of a burnt-out star. Some make dust within weeks or months. Then they are faint to the eye and bright in the infrared.

IRAS's catalog took only lights seen on two visits. This one showed on one, so it stands among 372,753 rejected signals. We read the single scans of the most promising ones.

## What was seen

| Day of 1983 | Scans | Janskys at 12 micrometers, the search | The same, second program |
|---|--:|--:|--:|
| 4 March | 2 | 0.16 ± 0.10 | 0.00 ± 0.05 |
| 8 March | 3 | 0.19 ± 0.09 | -0.06 ± 0.07 |
| 15 March | 4 | 0.20 ± 0.08 | -0.16 ± 0.07 |
| 25 September | 4 | **2.14 ± 0.07** | **2.24 ± 0.09** |

*The search took the highest bump nearby, so an empty place reads 0.1 to 0.3. The second program measured exactly at the place.*

- **Place:** 95 in 100 sure within 68 arcseconds from east to west and 11 from north to south.
- **It stood still** for 103 minutes, within 3 arcseconds along the scans. So it was nothing close to Earth. But the asteroid 474 Prudentia did the same elsewhere.
- **The listed color speaks against a rock.** At 25 micrometers the light gave 0.39 times what it gave at 12, Prudentia 0.99. A rock would need 600 kelvin; where IRAS looked, none gets much above 450.
- **It is gone.** MSX (1996) and AKARI (2006 to 2007) list nothing within 4 arcminutes. WISE's brightest star there (2010) has 0.0014.
- **Distance:** a nova of 10,000 Suns, all its light turned into heat by dust, would stand about 27,000 to 51,000 light-years away, a weaker one nearer.

## How well was it tested?

| Test, mark fixed beforehand | Needed | Result |
|---|---|---|
| Known changes of 1983 found | 3 of 4 | 4 |
| Steady stars and false signals called "changed" | at most 1 of 45 | 0 |
| Visits at false signals called "bright" | at most 1 | 1 |
| Made-up changes in real scans found | 50 in 100 | 66 |
| Nameless, round 1: false signals called "changed" | none of 5 | 1, **missed** |
| Nameless, last round: false signals called "changed" | none of 8 | none |
| Nameless, last round: known and made-up changes found | 6 of 8 | 7 |
| Nameless, last round: the light | changed, 1.5 or more, else below 0.5 | 2.22 ± 0.20, else 0.21 at most |

**Round 1 doesn't count.** It found the light, but also called a flash of 4 seconds "changed". Then the task was made clearer: two scans an hour and a half apart have to show a light. Two other AI agents of the same model measured, each its own way.

On all seven passes steady stars stood in place, within about 10 arcseconds along the scan.

## What speaks against it

- **One day and one satellite.** All tests use the same recordings. IRAS looked close by on 5, 10, 11 and 14 September, but that field ends at least 17 arcminutes short of the place.
- **It was the second attempt.** An earlier search had failed its own exam. We changed five rules and took another elsewhere.
- **False alarms.** None of 45 still allows 6 in 100, so one or two among our 23 places. They would look weak. This one stands 20 times above the noise.
- **The color is rough.** The four single scans alone allow about 690 to 3,500 kelvin, even a cool star.
- **No visible light.** An ordinary nova at that distance may have reached magnitude 9.5 to 11. William Liller in Chile caught one of 9.4 in Norma six days before (IAU Circular 3869). We know of no report from this place.
- **No rate follows.** Near the galaxy's center the single scans show only 6 to 66 in 100 real changes.

A pulsating red giant, a young star or two merged stars would still glow in WISE's picture of 2010.

## What would settle it

- **Two photographs of 10 August 1983.** The British Schmidt telescope in Australia took this part of the sky six weeks before, in blue and ultraviolet (plates 8745 and 8746). By the listed center the place lies right where the picture ends. If it is on them, a star that had exploded by then should show. We haven't seen them and know of no scan. Harvard's patrol cameras may have caught it.
- **Hydrogen light today** in one of the faint stars there. Old novae often show it.

## Sources

[Dinerstein 1986](https://doi.org/10.1086/114271) and [Harrison and Gehrz 1988](https://doi.org/10.1086/114860) looked for known novae in IRAS's data. [García-Lario and others 1990](https://doi.org/10.1017/S0252921100068330) named a possible nova with cool dust in its catalog. [Rowan-Robinson 2021](https://arxiv.org/abs/2111.03831) searched the same rejected signals for a ninth planet. Also used: [maps](https://doi.org/10.1086/427938) and [dust in front](https://doi.org/10.1088/0004-637X/737/2/103). On Skydex: [another light of 1983](https://skydex.org/iras-18407-1400-infrared-light-of-1983).

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
