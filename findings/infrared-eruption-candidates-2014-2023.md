---
id: infrared-eruption-candidates-2014-2023
name: "Four candidates for overlooked eruptions in the Milky Way, seen in infrared light from 2014 to 2023"
batch_count: 4
short_description: "Four bright infrared lights that faded away. None is in any list we could ask. We can't say what they are."
claim: "Candidates; we can't say what any of them is. Four bright infrared lights in the Milky Way faded away in pictures of the satellite WISE. J1822-1237 came between September 2015 and March 2016 (magnitude 7.5 at 4.6 µm) and J1817-1639 between March and September 2023 (8.6); half a year later they were at least 4.5 and about 3.1 magnitudes fainter. J1809-1811 (6.2 or brighter) and J1845-0307 (about 7.1) were already bright in 2014 and took about five years to fade. A second reader without names, places or dates agrees with our reading in 164 of 164 lines. We knew where to look before we measured. None is in any list we could ask, but most lists could never have had most of them, and we couldn't ask the list of the WISE Transients Project. None is shown to be a nova, and we know of no spectrum."
claim_type: archival candidate
kind: infrared-eruption-candidates
uat:
- Transient sources
- Infrared astronomy
- Classical novae
- Milky Way Galaxy
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-24'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/infrared-eruption-candidates-2014-2023/curves.webp
  figure_caption: "Infrared brightness of the four lights on every visit of the satellite WISE, 2014 to 2024. Rings: the second reading. Triangles: not seen, fainter than this."
identifiers:
- J1822-1237
- J1817-1639
- J1809-1811
- J1845-0307
summary_rows:
- label: J1822-1237
  value: "magnitude 7.5 in March 2016"
  dim: "at least 4.5 fainter after half a year"
- label: J1817-1639
  value: "8.6 in September 2023"
  dim: "3.1 fainter after half a year"
- label: J1809-1811
  value: "6.2 or brighter in March 2014"
  dim: "a slow fade; already bright on the first visit"
- label: J1845-0307
  value: "about 7.1 in October 2014"
  dim: "a slow fade; already bright on the first visit"
- label: Second reading without names
  value: "agrees in 164 of 164 lines"
  dim: "from the same pictures"
- label: What they are
  value: "we can't say"
  dim: "no spectrum known to us"
- label: Not asked
  value: "the list of the WISE Transients Project"
  dim: "some or all of the four may be in it"
reproduce:
  command: python3 findings/code/infrared-eruption-candidates-2014-2023/recount.py
  files:
  - path: findings/code/infrared-eruption-candidates-2014-2023/recount.py
    label: Works out from the light curves how each light faded, when it came and how well both readings agree
  - path: findings/code/infrared-eruption-candidates-2014-2023/lightcurves.csv
    label: Both readings on every visit, 3.4 and 4.6 µm
  - path: findings/code/infrared-eruption-candidates-2014-2023/older-stars.csv
    label: What older catalogs list within 12 arcseconds of the four places
  - path: findings/code/infrared-eruption-candidates-2014-2023/lists.csv
    label: The lists we asked, and which of the four each could have had
  - path: findings/code/infrared-eruption-candidates-2014-2023/README.md
    label: Meaning of the columns, and the limits fixed before
  repo: null
  data_inputs: "Single pictures of NEOWISE, March 2014 to spring 2024 (public copy at Amazon); AllWISE; Spitzer GLIMPSE, 2MASS and GLOSTAR (VizieR); Gaia DR3; raw pictures of VISTA from 2022 at two of the places."
credit:
  observed_by: "WISE and NEOWISE (NASA); Spitzer (NASA); 2MASS; Gaia (ESA); VISTA (ESO, programs 198.B-2004 and 104.20VA.001)"
  found_by: "The lights in WISE's pictures: @emrgnt-cmplxty. The radio source at J1809-1811: Yang and others 2023"
data:
  survey: "NEOWISE; AllWISE; Spitzer GLIMPSE; 2MASS; GLOSTAR; Gaia; VVVX"
  release: "Public archive data"
  usage_rules: "Measurements from public archives, with credit to each survey. Tables and chart are our own (CC BY 4.0)."
known_check:
  date: '2026-12-28'
  sources:
  - "Novae: the tables of Schaefer and of K. Mukai; variable stars: VSX and GCVS (VSX asked a second time, at another copy)"
  - "Copies of the Transient Name Server's list (22 December 2026) and of Gaia's alerts (23 December 2026)"
  - "Infrared lists: Zuckerman et al. 2023 (arXiv 2303.08795), Kang et al. 2026 (doi 10.3847/1538-4365/ae623c), Lucas et al. 2024 (arXiv 2401.14471)"
  - "SIMBAD (copy in South Africa); 263 lists in VizieR that cover one of the places, of which 260 answered"
  - "DataCite, by name"
  - "Skydex, all texts and attached tables, by place and by name"
  - "Not asked: the list of the WISE Transients Project (arXiv 2611.38160), which wasn't in NASA's archive on 28 December 2026, and VarWISE, which gave no answer that day"
  result: "None of the four is in a list we could ask. Most of these lists could never have had most of them, see lists.csv. Onuegbu et al. (arXiv 2511.11541) found 54 candidates in the same data but give no places."
reported_to: "not yet"
---

## Plain-language summary

**Four bright infrared lights shone in the Milky Way and later faded away. They are candidates for overlooked eruptions, and we can't say what any of them is.** Two came suddenly, by March 2016 and by September 2023, and faded fast. The other two were already bright in 2014 and took about five years to fade. None is shown to be a nova, and we know of no spectrum.

**Each was measured twice, and the second reader didn't know our numbers. Both agree.** But we weren't blind: we knew the places and the claim before we measured.

**None is in any list we could ask. The most important one we couldn't ask:** the list of the WISE Transients Project. Some or all of the four may be in it. No astronomer has checked this.

## The four lights

The satellite WISE looked at every place twice a year, in spring and in fall. Smaller magnitudes are brighter, and 5 magnitudes are a factor of 100. All values are light of 4.6 µm.

| Candidate | Place (J2000) | The light came | Brightest seen | How it faded | Last seen |
|---|---|---|--:|---|---|
| **J1822-1237** | 18:22:26.25 -12:37:58.1 | between 22 September 2015 and 24 March 2016 | 7.5 | at least 4.5 fainter after half a year | the same visit |
| **J1817-1639** | 18:17:10.24 -16:39:29.8 | between 26 March and 5 September 2023 | 8.6 | 3.1 fainter after half a year | March 2024, our last visit |
| **J1809-1811** | 18:09:37.28 -18:11:05.9 | before 23 March 2014 | 6.2 or brighter, overexposed | 1.7, 2.9 and 4.0 fainter 1, 2 and 3 years after March 2015 | September 2018, weak traces to March 2020 |
| **J1845-0307** | 18:45:59.55 -03:07:02.0 | before 1 October 2014 | about 7.1, nearly overexposed | 3.6 fainter after three and a half years | April 2020, perhaps March 2021 |

**The two slow ones very probably began after 2010.** WISE's first survey of that year lists nothing within 15 and 13 arcseconds of them. We looked at this only after the measurement. If something still shone in the last visits, which we took as "quiet", they were a little brighter than the table says.

**J1845-0307 got redder while it faded:** it was 1.8 magnitudes brighter at 4.6 than at 3.4 µm in 2014, and 2.6 in 2018. Dust that cools could do that.

**One picture of J1822-1237 is odd.** Three pictures of 24 and 25 March 2016 agree, the only one of 31 March is 1.1 magnitudes fainter. We found no other telescope with a picture from those days.

## How sure is it?

| Test | Outcome |
|---|---|
| Invented stars had to come back at least 30 times in 40 or 42 tries, before a place was opened | 36, 35, 36 and 30 times. **The last one, J1845-0307, passed only just** |
| The second reading agrees with the first | in 42 of 42, 42 of 42, 41 of 41 and 39 of 39 lines |
| A known nova hidden among the second reader's pictures | recovered in 40 of 40 lines |
| Stars that the second reader planted | middle error 0.03 magnitudes, 0.25 was allowed |
| False alarms at empty places, second reader: 2 in 100 allowed | **missed:** 2.2 in 100 |
| Places of both readings | at most 0.16 arcseconds apart |

So the lights were there, and their brightness is right within a few tenths. Both readings use the same pictures of one satellite, so they check the reading, not the camera. Both readers are the same AI model.

## What could they be?

A nova is an explosion on a white dwarf, a burnt-out star. Other things can flare up like this, too. The limits come from known objects of each kind and were fixed before we looked.

| Kind | J1822-1237 | J1817-1639 | The two slow ones |
|---|---|---|---|
| **Nova** | its fading fits | its fading fits | J1809-1811: 3 of 6 known novae faded alike, too few to mean much. J1845-0307: can't tell |
| **Two merged stars** | faded faster than the few known ones | the same | can't tell |
| **Young star** | faded faster than known ones usually do (outside the range of 95 in 100) | the same, but only just: 1 of 27 known ones fell as far | J1809-1811: none of 6 faded alike, too few to exclude it. J1845-0307: can't tell |
| **Dwarf nova near us,** a smaller eruption | spoken against: Gaia sees no near star | the same | not tested |
| **Star magnified by another one** | not excluded | not excluded | not tested |
| **X-ray star** | can't tell | can't tell | not tested |

"A nova fits" is weak. A known magnified star fades in the same way.

**Older stars stand close by.** Each may be the star that flared up, or a stranger.
- **J1822-1237:** one of magnitude 13.8, 1.0 arcseconds away. By chance that happens at about 1 of 24 places here.
- **J1845-0307:** one of 12.1, 1.0 arcseconds away. By chance at about 1 of 90 places. We counted both afterwards.
- **J1817-1639:** the nearest (12.3) is 1.7 arcseconds away. In September 2020 the second reader saw a weak light of 13.9 there, at one wavelength only. Its place fits that star better than our light, and about one false alarm was expected. We don't count it as an earlier flare.
- **J1809-1811:** a weak radio source is 0.5 arcseconds away ([Yang and others 2023](https://arxiv.org/abs/2310.09777)). They tentatively call it the rim of a cloud lit up by a hot star. Clumps of cold dust lie 18 to 56 arcseconds away, and one holds a young star. So a young star stays possible.

## Who saw it before?

"In no list" says less than it sounds.
- Lists of novae and variable stars hold only what somebody noticed.
- The Transient Name Server and Gaia's alerts work mostly in visible light, and thick dust lies in front of these places.
- [Zuckerman and others 2023](https://arxiv.org/abs/2303.08795) list infrared outbursts from the same satellite. Of the four only J1822-1237 falls into their time, and they don't have it.
- [Kang and others 2026](https://doi.org/10.3847/1538-4365/ae623c) list 7 million changing sources, none within 54 arcseconds. But their list starts from the stars of 2010, so a light that began later can't be in it.
- **We couldn't ask the [WISE Transients Project](https://arxiv.org/abs/2611.38160):** 18 million changing sources from the same pictures. NASA's archive didn't have the list on 28 December 2026. VarWISE, another one, gave no answer that day.

## What would settle it

- **J1822-1237:** any infrared picture from the winter of 2015 to the summer of 2016, or a spectrum of the red star beside it.
- **J1817-1639:** pictures or spectra from between March 2023 and 2024.
- **J1809-1811:** a new radio measurement at 5.8 gigahertz. If the source has faded, that would link it to the eruption. Old pictures at 2.2 µm may help, too: the survey VVVX of the telescope VISTA looked at this part of the sky 34 times between 2016 and 2022 ([Saito and others 2024](https://arxiv.org/abs/2406.16646), table A.1). We have looked only at the one of 29 July 2022: nothing new, down to magnitude 16.6. How we measured it stands in [another entry](https://skydex.org/eleven-nova-like-eruptions-2007-2021).
- **J1845-0307:** a spectrum of the star 1.0 arcseconds away. VISTA's picture of 22 May 2022 isn't good enough to say anything.

## How we did it

For each visit we subtracted a picture of the quiet time and fitted the shape of a star to what was left. The limits were fixed on 23 December 2026, before any of these pictures was opened, and each place was opened once. The second reader got pictures without names, places or dates and wrote a program of its own. Its limits were fixed before it started.

Made with AI agents. No journal has reviewed it.
