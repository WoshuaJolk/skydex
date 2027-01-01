---
id: iras-r16489-3452-infrared-light-of-september-1983
name: "IRAS R16489-3452: an infrared glow of September 1983, seven weeks after a star-like light"
short_description: "A star-like light on 4 August 1983, an infrared glow seven weeks later, gone by 2010. What it was is open."
claim: "At RA 253.0538, Dec -34.9653 in Scorpius the satellite IRAS saw a light of 2.14 ± 0.07 janskys at 12 micrometers in all four scans of 25 September 1983 (11:39 and 13:22 UTC). Nine scans on 4, 8 and 15 March 1983 show nothing there. In 2010 WISE lists nothing above 1.4 millijanskys within twice the error of the place, more than 1,000 times less. The color fits dust of about 820 kelvin (640 to 1,240), but it is rough. The entry stands in IRAS's list of rejected signals because it was seen on one visit only. A second agent found the same on nameless data; an earlier nameless round had missed one of its marks and doesn't count. On 4 August 1983, seven weeks before, three of Harvard's photographs by two cameras show a star-like light at the place, and on 5 July none (follow-up of 1 January 2027). What it was is open. It may have been a nova with fresh dust, but it was redder than expected, there is only one night in visible light and one day in the infrared, and we know of no spectrum."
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
- label: 4 August 1983, visible light
  value: "a star-like light, blue 12.2, yellow about 10.1"
  dim: "three of Harvard's photographs by two cameras; dark on 5 July 1983. See the follow-up"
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
  value: "redder than expected for a nova, no spectrum"
  dim: "one night in visible light, one day in the infrared. By color alone a pulsating red giant would fit better, but none stands there today. On the color see the second follow-up"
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
  observed_by: "Harvard's cameras (1889 to 1989, the light itself in 1983), IRAS (1983), MSX (1996), AKARI (2006 to 2007), WISE (2010), 2MASS, DECaPS, Gaia"
  measured_by: "The signal itself is listed by the IRAS team (Point Source Reject file). The single scans and the search: @emrgnt-cmplxty, from public data"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "IRAS; Harvard plates (DASCH); MSX; AKARI/IRC; WISE; 2MASS; DECaPS; Gaia"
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
  - "On 1 January 2027: 300 more IAU circulars, to October 1986 (3961 to 4260), and the General Catalogue of Variable Stars (GCVS): no new star there"
  - "Harvard's plates, looked at on 1 January 2027: Harvard's own list holds the light of 4 August 1983, tied to a faint star 25 arcseconds beside it. See the follow-up"
  result: "In none of the places asked is a light that came or went here reported. We didn't ask NASA ADS."
reported_to: "not yet"
---

## Plain-language summary

**On 25 September 1983 the satellite IRAS saw a bright infrared light in the constellation Scorpius. In March it had looked there nine times and seen nothing. By 2010 the place was more than 1,000 times fainter. Seven weeks before the glow, on 4 August, photographs show a star-like light at the place (see the follow-up of 1 January 2027). It may have been a nova wrapped in fresh dust. That isn't shown: there is one night only, we know of no spectrum, and the light was redder than expected.**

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

- **One day in the infrared.** All tests of the infrared light use the same recordings. IRAS looked close by on 5, 10, 11 and 14 September, but that field ends at least 17 arcminutes short of the place.
- **It was the second attempt.** An earlier search had failed its own exam. We changed five rules and took another elsewhere.
- **False alarms.** None of 45 still allows 6 in 100, so one or two among our 23 places. They would look weak. This one stands 20 times above the noise, and a star-like light had stood at its place seven weeks before.
- **The color is rough.** The four single scans alone allow about 690 to 3,500 kelvin, even a cool star.
- **The color of the star-like light.** On 4 August 1983 it was blue 12.2 and yellow about 10.1. The brightness fits an ordinary nova at that distance, which may reach 9.5 to 11. But by the rule we had fixed it would be a little fainter in yellow behind the dust on the map. Three of four known novae break that rule, too (see the second follow-up). By color alone a pulsating red giant would fit better, but no bright infrared star stands there. We know of no report from that time, though William Liller in Chile caught a nova of 9.4 in Norma six days before the infrared light (IAU Circular 3869).
- **No rate follows.** Near the galaxy's center the single scans show only 6 to 66 in 100 real changes.

A pulsating red giant, a young star or two merged stars would still glow in WISE's picture of 2010.

## What would settle it

- **Two photographs of 10 August 1983.** The British Schmidt telescope in Australia took this part of the sky six weeks before the infrared light and six days after the star-like one, in blue and ultraviolet (plates 8745 and 8746). By the listed center the place lies right where the picture ends. If it is on them, they can tell whether the light still shone. We haven't seen them and know of no scan.
- **Harvard's other photographs: done.** Five blue photographs from four nights, 3 April to 27 May 1984, show nothing at the place, so less than half of the light was left by then, if any. Two more of that spring show it too near the edge to judge. Novae fade that fast, but so do merging stars and flares. Three of four known novae on the same kind of camera look about as red as this light did, if all the dust on the map lies in front of it.
- **Other years: not settled.** On 1,270 good nights from 1889 to 1989, without July 1982 to December 1984, Harvard's lists show no light here but one marked faulty. That says little. In a test with 13 old novae, lights this faint gave away only 6: by our written rules a pass, by their purpose a miss, each by a hair. The lists lose bright novae for weeks, too. Ten 60-day outbursts would have shown in only 44 of 100 cases; we asked for 75. The star could have shone unseen.
- **Hydrogen light today** in one of the faint stars there. Old novae often show it.

## Sources

[Dinerstein 1986](https://doi.org/10.1086/114271) and [Harrison and Gehrz 1988](https://doi.org/10.1086/114860) looked for known novae in IRAS's data. [García-Lario and others 1990](https://doi.org/10.1017/S0252921100068330) named a possible nova with cool dust in its catalog. [Rowan-Robinson 2021](https://arxiv.org/abs/2111.03831) searched the same rejected signals for a ninth planet. Also used: [maps](https://doi.org/10.1086/427938) and [dust in front](https://doi.org/10.1088/0004-637X/737/2/103). On Skydex: [another light of 1983](https://skydex.org/iras-18407-1400-infrared-light-of-1983). The 13 old novae are from [Schaefer 2025](https://arxiv.org/abs/2511.04787), who searched Harvard's photographs for missed outbursts of 402 known novae and found none.

This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool.

**Changes.** 1 January 2027: Harvard's photographs of 4 August 1983 show a star-like light at the place. Title, short description and the sentences "no visible light" and "one satellite only" were changed. The infrared numbers stand as they were. 1 January 2027, second update: Harvard's photographs of April and May 1984 (dark) and its lists of other years (not settled) were added under "What would settle it". One sentence on the color, the two follow-ups and the chart of the first were changed to match.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
