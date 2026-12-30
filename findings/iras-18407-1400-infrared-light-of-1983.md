---
id: iras-18407-1400-infrared-light-of-1983
name: "IRAS 18407-1400: an infrared light of 1983 that faded within months and is gone today"
short_description: "An infrared light of spring 1983 had faded to a quarter by October and is gone today. It may be a nova nobody noticed."
claim: "At RA 280.9010, Dec -13.9575 in Scutum the satellite IRAS saw a light of 3.13 ± 0.22 janskys at 12 micrometers in all seven counted scans of 27 March and 7 April 1983. On 10 October 1983 two scans gave 0.70 ± 0.18, about a quarter. Today's stars nearby explain only 0.05 to 0.18 janskys of that, so a rest of the light was probably still there. MSX (1996), AKARI (2006) and WISE (2010) list nothing like it there. A second program, used on nameless data, found the same fall, and the IRAS team's own values for each pass show it, too (3.59, 2.84 and 0.76). What it was is open. It may be a nova of late 1982 or early 1983 that nobody noticed, but there is no spectrum and no picture in visible light, and the color doesn't decide. It came out of a comparison of 94,054 bright sources of 1983 with later maps. Eleven others were dark in 2010, and none of them is an overlooked eruption."
claim_type: candidate
kind: transient
uat:
- Transient sources
- Infrared sources
- Novae
- Sky surveys
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-30'
status: candidate
viewer: figure
images:
  cutout: null
  fov_arcsec: 300
  survey: unwise
  figure: findings/assets/iras-18407-1400-infrared-light-of-1983/light.webp
  figure_caption: "Top: the same piece of sky, 38 arcminutes wide, in the three passes of 1983 and in 2010. Bottom: single scans of 1983. Open circles: crossings that were added later. The nova V4077 Sagittarii is divided by 8. For clarity its points are moved by four days, those of the steady star by two, and the open circles by one or two."
coords:
  ra_deg: 280.9010
  dec_deg: -13.9575
  epoch_mjd: 45431.0
identifiers:
- "IRAS 18407-1400"
summary_rows:
- label: March and April 1983
  value: "3.13 ± 0.22 janskys"
  dim: "12 micrometers, seven scans over eleven days, all of them show it. A jansky is the unit of brightness for infrared and radio light"
- label: 10 October 1983
  value: "0.70 ± 0.18 janskys"
  dim: "two scans; today's stars nearby explain at most 0.2 of it"
- label: All crossings, added later
  value: "3.17 ± 0.20, then 0.72 ± 0.15"
  dim: "eight in spring, four in October; two detectors saw the place in both"
- label: 2010
  value: "nothing above about 0.003 janskys"
  dim: "WISE's list, a thousandth of the old light"
- label: Measured again without names
  value: "2.42 ± 0.15, then 0.61 ± 0.11"
  dim: "own program, 13 lettered sets; the lights come out 15 to 25% lower for all sets, the ratio is the same"
- label: "The IRAS team's own values"
  value: "3.59 ± 0.32, 2.84 ± 0.26, then 0.76 ± 0.09"
  dim: "one for each pass; the catalog left the last one out of its average of 3.18"
- label: What it may be
  value: "a nova that was overlooked, not shown"
  dim: "the known nova V4077 Sagittarii faded in the same months, from seven times the brightness"
- label: Strongest doubt
  value: "no spectrum, and October means one single day"
  dim: "a known pulsating giant fell just as much in the same months, but no such star stands here"
- label: The search behind it
  value: "11 of 94,054 lights of 1983 dark in 2010"
  dim: "none of the eleven an overlooked eruption; 33 more undecided, this one among them"
reproduce:
  command: python3 findings/code/iras-18407-1400-infrared-light-of-1983/check.py
  files:
  - path: findings/code/iras-18407-1400-infrared-light-of-1983/check.py
    label: Counts the numbers again (plain Python, no packages)
  - path: findings/code/iras-18407-1400-infrared-light-of-1983/scans.csv
    label: "The counted scans of the light, five stars, the nova and the other undecided lights"
  - path: findings/code/iras-18407-1400-infrared-light-of-1983/crossings.csv
    label: "All 13 crossings of the light with their detectors, and what is left without today's stars"
  - path: findings/code/iras-18407-1400-infrared-light-of-1983/nameless.csv
    label: The second measurement with its key
  - path: findings/code/iras-18407-1400-infrared-light-of-1983/team-passes.csv
    label: "The IRAS team's own value for each pass (IRSA's table iraspsch)"
  - path: findings/code/iras-18407-1400-infrared-light-of-1983/gone.csv
    label: The eleven lights that were dark in 2010
  - path: findings/code/iras-18407-1400-infrared-light-of-1983/open.csv
    label: The 33 undecided lights
  - path: findings/code/iras-18407-1400-infrared-light-of-1983/README.md
    label: "Columns, the rule, and what the program does not count again"
  repo: null
  data_inputs: "IRAS Point Source and Faint Source Catalogs; single scans from Scanpi and the IRIS maps of single passes (both IRSA); MSX6C; AKARI/IRC; WISE All-Sky and AllWISE; 2MASS; Gaia DR3 and DR4. All public."
credit:
  observed_by: "IRAS (1983), MSX (1996), AKARI (2006 to 2007), WISE (2010), 2MASS, Gaia"
  measured_by: "The source itself is listed by the IRAS team (Point Source Catalog). Its values for each pass show the fall. The single scans and the search: @emrgnt-cmplxty, from public data"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "IRAS; MSX; AKARI/IRC; WISE; 2MASS; Gaia"
  release: "IRAS PSC 2.1, FSC 2.0; Scanpi; IRIS; MSX6C; AKARI/IRC of 2010; WISE All-Sky; AllWISE; Gaia DR3 and DR4"
  usage_rules: "Public archive data. AKARI is a JAXA project with the participation of ESA. WISE is a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, funded by NASA. Our tables, program, picture and text: CC BY 4.0."
known_check:
  date: '2026-12-30'
  sources:
  - "Skydex: all texts and tables by place (copy of 29 December), live index of 30 December by subject"
  - "SIMBAD: the name IRAS 18407-1400 is given to a red giant 92 arcseconds west; no paper on a change"
  - "Lists at VizieR by place, variable star index (VSX, GCVS): no nova or variable star within the error"
  - "GCVS holds no nova of any year within 2 degrees"
  - "The six novae that GCVS lists from January 1982 to September 1983, and eight IAU circulars of 1982 to 1985 with novae and suspected novae: none at this place"
  - "Dinerstein 1986 and Harrison and Gehrz 1988 on novae in IRAS's data: known novae only (abstracts read)"
  - "Web searches by catalog name, by place and by subject"
  result: "In none of the lists asked is a change at this place mentioned."
reported_to: "not yet"
---

## Plain-language summary

**In spring 1983 the satellite IRAS saw a bright infrared light in the constellation Scutum. By October it had faded to about a quarter. Later satellites see nothing there, less than a thousandth of it. It may be a nova that nobody noticed. That isn't proven: we have no spectrum and no picture in visible light.**

A nova is an explosion on the surface of a burnt-out star. Some novae wrap themselves in fresh dust for some months. Then they are faint to the eye and bright in the infrared. Around New Year 1983 the Sun stood only 9 degrees from this place in the sky, so an explosion in those weeks could easily have passed unseen.

We found it by asking which bright infrared lights of 1983 were dark in 2010. Of 94,054 there are eleven, and none of them is an overlooked eruption. This light is one of 33 that our rule left undecided: the summed map of 1983 holds only 43 in 100 of its listed light, and the rule asks for 50. The single scans of 1983 then showed the fall, which can explain that.

## What was seen

| 12 micrometers, janskys | March and April 1983 | October 1983 | October / spring |
|---|--:|--:|--:|
| **The light** | 3.13 ± 0.22 | 0.70 ± 0.18 | 0.22 |
| The light, without names | 2.42 ± 0.15 | 0.61 ± 0.11 | 0.25 |
| The light, the IRAS team's own values | 3.59 ± 0.32, 2.84 ± 0.26 | 0.76 ± 0.09 | 0.24 |
| The light, all crossings (added later) | 3.17 ± 0.20 | 0.72 ± 0.15 | 0.23 |
| V4077 Sagittarii, nova of October 1982 | 22.8 ± 0.9 | 2.46 ± 0.12 | 0.11 |
| Four stars nearby | | | 0.78 to 1.13 |

*A jansky is the unit of brightness for infrared and radio light. ± is one standard error of the mean, from the scatter of the scans; for the light in October from the noise. The team's catalog flags the light's values as disagreeing and lists 3.18, without the last pass.*

- **It wasn't quite gone in October.** Seen through the same detectors, today's stars nearby explain only 0.05 to 0.18 janskys of October's light. None of these stars is in reach of all four October crossings, so a star that was brighter in 1983 doesn't explain it either. Of 350 other spots in these scans only three have as much left over. So a rest of the light was probably still there.
- **The path of the scans doesn't explain the fall.** Two detectors crossed the place in both seasons. They measured 3.4 and 3.5 janskys in March, 0.8 and 0.7 in October. The first ran over nearly the same strip both times. Three seconds before it reached the place in October, it saw the star IRAS 18405-1349 at full strength.
- **Place:** RA 280.9010, Dec -13.9575. Good to about 3 arcseconds from north to south, but only to about 50 from east to west, because IRAS's detectors were long and narrow.
- **It stood still:** within 7 arcseconds from north to south over eleven days. Something in the solar system would have shifted, unless it was 900 times farther away than the Sun.
- **Neighbors:** a red giant 92 arcseconds to the west isn't the source. At least two of the detectors that saw the light in spring don't reach it.

## How well was it tested?

| Test, mark fixed before the data were loaded | Needed | Result |
|---|---|---|
| First look, at the maps of single passes: comparison stars visible | 9 of 12 in each pass | **Missed** in two of three passes, so the maps decide nothing |
| Seen in two scans 12 hours apart | 2 | 7 of 7 |
| Faded to a third or less, by 4 errors | yes | 0.22, 8.4 errors |
| Stars nearby steady within 35% | 4 of 5 | 4 of 5, the fifth doubled |
| Without names: called "faded" | yes | yes, 9.6 errors |
| Without names: sure changes recognized | 3 of 4 | 4 of 4 |
| Without names: steady places called "faded" | none of 5 | none |

The marks for the single scans and the nameless test were set after the search had been opened. The light had already stood out then.

The nameless measurement was made by another AI agent of the same model with a program of its own. It got 13 sets of raw scans under letters, three of them with light that we had planted.

The line "all crossings" and the comparison with today's stars came last, from a third program. No mark was fixed for them. The standard settings of NASA's scan service had left out three usable crossings, two of them in October.

## What speaks against it

- **The color doesn't decide.** The best values lie between about 1,600 and 2,400 kelvin, a little hotter than dust usually gets. But the error is large, and anything above about 900 is possible, so hot dust still fits. A light as hot as a star, 3,000 kelvin or more, would have shone at about magnitude 8 or brighter to the eye, less the dust in front. Then nova hunters had a chance to see it.
- **At 25 micrometers the fall isn't shown,** and the catalog gives a likelihood of variability of only 25 in 100. That number needs a change in both bands, and the light is weak at 25.
- **Pulsating giants can fall like that.** IRAS 17117-2735, a known one, did so in the same months. But such a star stays bright and red. Where our light stood, the brightest star is of magnitude 12.6 at 2.2 micrometers.
- **October means one day,** with scans 103 minutes apart.
- **We chose it** among 33 undecided lights.
- **The distance is open.** If it was as strong as V4077 Sagittarii, it was 2.7 times farther away, on the far side of the galaxy.

A young star in outburst or two merged stars would often keep warm dust for decades. WISE sees none here.

## What would settle it

- **Old photographs of late 1982 and 1983.** Harvard's patrol cameras worked then. A star that shines there and is gone later would show the eruption.
- **Hydrogen light today.** Old novae often show it. Gaia lists 38 faint stars where the light may have stood. The VPHAS+ survey has no pictures of the place in its releases 2 and 3.

## Sources

[Dinerstein 1986](https://doi.org/10.1086/114271) and [Harrison and Gehrz 1988](https://doi.org/10.1086/114860) looked for known novae in IRAS's data; V4077 Sagittarii is theirs. IRIS maps: [Miville-Deschênes and Lagache 2005](https://doi.org/10.1086/427938). [IRAS's handbook](https://irsa.ipac.caltech.edu/IRASdocs/exp.sup/ch5/H.html) explains the averages and the likelihood of variability. On Skydex, [our comparison in the other direction](https://skydex.org/infrared-stars-brighter-since-1983) asks what has lit up since 1983, and [Varun Mathur's page](https://skydex.org/iras-planet-nine-source-stayed-put) used the same kind of single scans for another IRAS source.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
