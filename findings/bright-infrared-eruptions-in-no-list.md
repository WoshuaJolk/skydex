---
id: bright-infrared-eruptions-in-no-list
name: "Three in ten of the brightest infrared eruptions toward the inner Milky Way are in no list we asked: 11 of 35, with places for 13 such stars"
batch_count: 13
short_description: "11 of 35 very bright infrared eruptions of 2014 to 2024 are in no list we asked. What they are is open."
claim: "In 185 square degrees of the inner Milky Way we counted 35 eruptions of magnitude 8.5 or brighter at 4.6 µm in WISE data of 2014 to 2024. 11 of them (31%, 95% range 17 to 49%) are in none of the lists we asked, which makes about 13 (7 to 25) after correction for missed ones. For 6 of the 11 no infrared list of eruptions we asked reaches their time. 24 were found by others first. One of the 11, J1746-2803, was in public before us, too: Derek Gathright's notes described it on 24 December 2026, as probably a nova. We give places and light curves of 13 unlisted stars: the 11, and two that already shone half a year before their brightest visit. Candidates only: no spectrum of any of them is known to us, and we can't say what kind of eruption any of them is. A nova fits most. A list of 18 million changing WISE sources (De et al. 2026) is described in a paper, but NASA's archive did not have it on 27 December 2026. It may hold some or most of them."
claim_type: measurement
kind: unlisted-infrared-eruptions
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
  figure: findings/assets/bright-infrared-eruptions-in-no-list/lights.webp
  figure_caption: "The 13 unlisted stars on each of WISE's visits, 2014 to 2024. Magnitudes at 4.6 micrometers, up is brighter."
identifiers:
- J1731-3400
- J1756-2457
- J1752-2611
- J1733-3252
- J1802-2122
- J1758-2449
- J1801-2320
- J1745-2842
- J1755-2517
- J1754-2633
- J1749-2942
- J1746-2803
- J1747-2823
summary_rows:
- label: Bright eruptions counted
  value: "35 in 10.6 years"
  dim: "185 square degrees, magnitude 8.5 or brighter at 4.6 µm"
- label: In no list we asked
  value: "11 (31%)"
  dim: "95% range 17 to 49%; corrected for missed ones about 13 (7 to 25)"
- label: Found first by others
  value: "24"
  dim: "nine of them are in the list of Zuckerman and others 2023; not counted here: J1746-2803, in Derek Gathright's notes before us"
- label: Fell by 3 magnitudes within a year
  value: "9 of the 13 stars"
  dim: "many novae do that; it does not show that these are novae"
- label: Still fading in 2026
  value: "J1746-2803"
  dim: "a spectrum could still be taken"
- label: What could overturn it
  value: "the WISE Transients list"
  dim: "described by De and others 2026, not in NASA's archive on 27 December 2026"
reproduce:
  command: python3 findings/code/bright-infrared-eruptions-in-no-list/numbers.py
  files:
  - path: findings/code/bright-infrared-eruptions-in-no-list/numbers.py
    label: Recalculates the share, the correction and the rate
  - path: findings/code/bright-infrared-eruptions-in-no-list/answers.py
    label: Works out from the light curves which stars fell and which were there before
  - path: findings/code/bright-infrared-eruptions-in-no-list/stars.csv
    label: The 13 unlisted stars and three known cases, places and values
  - path: findings/code/bright-infrared-eruptions-in-no-list/visits.csv
    label: Brightness or limit on every visit, for all 40 stars, 3.4 and 4.6 µm
  - path: findings/code/bright-infrared-eruptions-in-no-list/coverage.csv
    label: Which list could have had which star, by place and time
  - path: findings/code/bright-infrared-eruptions-in-no-list/README.md
    label: All files, their columns, the lists by name, and what the programs don't recalculate
  repo: null
  data_inputs: "unWISE yearly sums (Meisner et al. 2022); NEOWISE single measurements (IRSA); Spitzer GLIMPSE, VISTA VVV and VIRAC2, 2MASS and Gaia lists (VizieR)."
credit:
  observed_by: "WISE and NEOWISE (NASA); VISTA (ESO); Spitzer (NASA)"
  found_by: "24 of the 35 by others, among them Zuckerman and others 2023. The count and the 13 stars: @emrgnt-cmplxty. One of the 13, J1746-2803, was in public before us: Derek Gathright (@derek), 24 December 2026"
data:
  survey: "NEOWISE; unWISE; VVV; GLIMPSE"
  release: "Public archive data"
  usage_rules: "Measurements from public archives, with credit to each survey. Tables and chart are our own (CC BY 4.0)."
known_check:
  date: '2026-12-27'
  sources:
  - "Known novae, Transient Name Server, Gaia Alerts, VSX, SIMBAD (copies of 22 to 24 December 2026)"
  - "Zuckerman et al. 2023 (arXiv 2303.08795), Lucas et al. 2024 (arXiv 2401.14471), Navarro et al. 2020 (arXiv 1907.04339), Husseiniova et al. 2021 (arXiv 2106.15617)"
  - "Lens events of OGLE and KMTNet to 2025, MOA to 2014 (arXiv 2303.08279)"
  - "NASA's archive IRSA, asked on 27 December 2026 for the WISE Transients list (arXiv 2611.38160): not there"
  - "Skydex, all texts searched by place, 27 December 2026"
  - "Added on 30 December 2026: Derek Gathright's note on J1746-2803 (github.com/derek/starlord/blob/main/erupt/04-sagittarius-hidden-nova.md)"
  result: "None of the 13 is in a list we asked. But J1746-2803 was in public before us, in Derek Gathright's notes on GitHub of 24 December 2026, as probably a nova. On Skydex, J1756-2457 and J1758-2449 are among our own eleven nova-like eruptions, J1746-2803 is named in our entry on the line near 4.5 µm, the other 10 are in no entry. Most lists could not have had most of the stars, because they looked elsewhere or in other years."
reported_to: "not yet"
---

## Plain-language summary

Toward the middle of the Milky Way dust hides most star eruptions from ordinary telescopes. Infrared light gets through. We counted the very brightest eruptions that the infrared satellite WISE saw there from 2014 to 2024. **We found 35, and 11 of them are in no list we asked.** That is three in ten, and anything from 17 to 49 in 100 fits. One of the 11, J1746-2803, was in public before us all the same: [Derek Gathright's notes](https://github.com/derek/starlord/blob/main/erupt/04-sagittarius-hidden-nova.md) described it on 24 December 2026, as probably a nova.

Most such lights are probably novae: explosions on the surface of a burnt-out star, which survives. But for these 11 we can't say it. We have only the light that came and went.

What speaks against the count most: "in no list" is only as good as the lists. For 6 of the 11 no infrared list of eruptions we asked reaches their time. We were wrong about the lists once already. And one important list we couldn't get yet. No astronomer has checked this.

**What it is good for.** Here are the places of 13 such stars. A spectrum or a sharp picture can settle what each one was. One, J1746-2803, was still fading in 2026.

**Paper (draft, not peer reviewed):** [Four Infrared Eruptions toward the Galactic Plane, 2014 to 2021: Nova Candidates without a Spectrum](https://setiswarm.com/research/four_eruptions_paper/Four-eruptions.pdf). It covers two of the 13, J1756-2457 and J1758-2449.

## The 13 stars

Magnitudes at 4.6 µm, smaller is brighter, 5 magnitudes are a factor of 100. "Over" means that the camera was overexposed, so the value is corrected and rough. J1747-2823 and J1749-2942 are not among the 11, because they already shone half a year before their brightest visit.

| Star | Place (J2000) | The light came between | Brightest | Fainter after half a year, a year | There half a year before? |
|---|---|---|--:|---|---|
| J1731-3400 | 17:31:10.66 -34:00:08.3 | 14 August and 14 September 2014 | 4.7 over | at least 4 | a faint star, very probably |
| J1756-2457 | 17:56:24.69 -24:57:37.0 | 21 March and 19 September 2014 | 8.0 | 2.7, about 4.5 | no |
| J1752-2611 | 17:52:48.57 -26:11:21.6 | 19 March and 30 August 2018 | 7.5 | 3.6, at least 4.1 | no |
| J1733-3252 | 17:33:13.64 -32:52:49.4 | 16 March and 26 August 2018 | 4.0 over | 2.3, at least 4.7 | can't tell |
| J1802-2122 | 18:02:07.02 -21:22:11.9 | 31 August 2019 and 21 March 2020 | 8.0 | 2.8, at least 3.1 | no |
| J1758-2449 | 17:58:26.44 -24:49:10.3 | 1 September 2020 and 20 March 2021 | 3.3 over | 4.6, 7.5 | no |
| J1801-2320 | 18:01:26.28 -23:20:35.4 | 1 September 2020 and 21 March 2021 | 7.6 | 3.6, at least 4.4 | no |
| J1745-2842 | 17:45:15.11 -28:42:20.0 | 17 March and 28 August 2021 | 7.9 | can't tell | can't tell |
| J1755-2517 | 17:55:51.27 -25:17:38.1 | 30 August 2021 and 19 March 2022 | 6.4 over | can't tell | can't tell |
| J1754-2633 | 17:54:03.83 -26:33:56.4 | 30 August 2021 and 18 March 2022 | 8.1 | at least 3.1, at least 4.1 | no |
| J1746-2803 | 17:46:52.02 -28:03:43.5 | 28 August 2022 and 19 March 2023 | 5.9 over | 1.0, 1.8 | can't tell |
| J1749-2942 | 17:49:28.02 -29:42:38.7 | 17 March and 28 August 2022 | 4.7 over, March 2023 | 3.8, at least 4.8 | can't tell |
| J1747-2823 | 17:47:42.54 -28:23:02.3 | 28 August 2022 and 19 March 2023 | 6.7 over, August 2023 | 2.96, no more pictures | yes |

The last column counts back from the first visit on which WISE lists the star at 8.7 or brighter. "Can't tell" means that a neighbor or the background hides fainter stars. Places are good to 0.2 to 0.4 arcseconds, for J1755-2517 and J1733-3252 only to about 2. Nine of the 13 lost at least 3 magnitudes within a year. Two are told in more detail among [our eleven nova-like eruptions](https://skydex.org/eleven-nova-like-eruptions-2007-2021): J1756-2457 as "Sagittarius, September 2014", there called "probably a nova", and J1758-2449 as "Sagittarius, March 2021", "behaves like a nova". VISTA still saw J1758-2449 in August 2021 and, fainter, in 2022, which speaks against a dwarf nova. Neither is proven.

**What is worth a look**
- **J1746-2803** was in public before us, in [Derek Gathright's notes](https://github.com/derek/starlord/blob/main/erupt/04-sagittarius-hidden-nova.md) of 24 December 2026, as probably a nova. They see a bump near 4.5 µm on all three visits of the satellite SPHEREx, in the same data as ours. The star fades slowly and was still 7.7 when WISE ended. SPHEREx saw it fade on until August 2026, to about a sixteenth of August 2023. One program sees [a line of hot gas](https://skydex.org/old-novae-line-near-4-5-microns) there as in old novae, a second one missed its limit. We can't tell.
- **J1747-2823** is the odd one: more than 3 magnitudes fainter at 3.4 than at 4.6 µm, far redder than known novae. So it stands in very thick dust, or made its own, or is cool. It lies 4.9 arcminutes from the middle of the star-forming cloud Sagittarius B2, which doesn't prove that it belongs there. The Webb telescope photographed the field in September 2026. A second picture would show what has faded.
- **J1754-2633:** a star of magnitude 13.2 stood within 0.7 arcseconds years before. By chance that happens at 8 of 100 places here.
- **J1752-2611:** the telescope VISTA photographed the place on seven nights around the bright visit. We never looked, because two rehearsals with invented flares missed our limits.
- **J1802-2122** needs pictures from the winter of 2019 to 2020.
- **J1731-3400** got at least 1,800 times brighter than a faint star that very probably stood there.
- **J1755-2517, J1745-2842 and J1733-3252** have bright neighbors or background. WISE says little there.

## The count

| A reader without names said | In a list as an eruption | In no list | Listed as a variable star |
|---|--:|--:|--:|
| A light came | 24 | **11** | 0 |
| There half a year earlier, but not at the start | 3 | 3 | 1 |
| Always there | 0 | 0 | 1 |

The three in the second line are J1747-2823, J1749-2942 and J1548-5359, [very probably a nova](https://skydex.org/eleven-nova-like-eruptions-2007-2021). By our plan only the first line counts. With the second it would be 14 of 41 (34%).

**How many a year?** 3.3 a year were seen in this area. Corrected for missed ones it is about 6.4 (4.3 to 9.4), if all are like the known novae of these years. With the share that holds for the brighter novae it is about 4.1.

## What was known before

- **24 of the 35 were found by others first.** Nine of them stand in the list of [Zuckerman and others 2023](https://arxiv.org/abs/2303.08795), made from data of the same satellite, five of these in no other list we asked.
- **One of the 11 was described before us:** J1746-2803, by Derek Gathright (above). Those notes aren't one of the lists we asked, so the count stays at 11.
- **Two that we had counted as unlisted were not.** J1800-2255 is a "new nova candidate" of [Lucas and others 2024](https://arxiv.org/abs/2401.14471) and a possible lens event of [Navarro and others 2020](https://arxiv.org/abs/1907.04339). J1732-3326 is in the second list, too. So 13 became 11.
- **The WISE Transients Project** ([De and others 2026](https://arxiv.org/abs/2611.38160)) describes a public list of 18 million changing sources from the same pictures. On 27 December 2026 NASA's archive didn't have it yet, and the paper names no other address. Some or most of the 13 may be in it.
- Onuegbu and others ([2511.11541](https://arxiv.org/abs/2511.11541)) print 54 candidates without places. Some may be ours.

**"In no list" says less than it sounds.** The Transient Name Server and Gaia Alerts cover most of the 13, but live from visible light, which dust hides. Zuckerman's list takes lights first seen from January 2015 to July 2020. So by place and time it could have had 3 of them (J1802-2122, J1752-2611 and J1733-3252) and perhaps the two of 2014. VISTA's lists could have had 4 or 5, but J1756-2457 overexposed that telescope's camera, too. **For the eight stars that flared up after July 2020 no infrared list of eruptions we asked reaches their time. Six of these eight are among the 11.** For them "in no list" says hardly more than that nobody noticed them in visible light. `coverage.csv` has this star by star. VarWISE, a list of changing stars from the same satellite, does reach later. But it holds none of ours and also none of 27 listed eruptions, so its silence says nothing.

## Methods

- **Rough search.** WISE's pictures at 4.6 µm summed by year. An eruption makes a jump. That gave 259 rough places in 55 pieces of sky.
- **Exact check.** All single measurements at each place, visit by visit. The star has to reach 8.5 or brighter. On the visits before, and on those more than three years later, nothing within 3 magnitudes of its peak may stand there. Only the one visit right before is allowed. 43 stars were left.
- **Reader without names.** A second agent got small pictures of the 43 stars, 16 known novae and 20 empty places, mixed by lot, and said whether a light came.
- **Lists last.** Star list and answers were registered before anything was compared.
- **The fall of the light** comes from WISE's list. For four stars beside neighbors two agents measured it in the pictures instead, the second without knowing the first numbers. They agreed.

## Tests

| Test | Mark set before | Outcome |
|---|---|---|
| Eruptions of an earlier search come out again | at least 11 of 15 | Passed: 13 |
| Of these, the ones in no list | at least 6 of 8 | Passed: 7 |
| Rough places in ten test pieces | at most 168 | Passed: 47 |
| Known novae in the new area come out | at least 7 of 10 | Passed: 9 |
| Empty places the reader takes for an eruption | at most 2 of 20 | Passed: 0 |
| Known novae the reader recognizes | at least 13 of 16 | Passed by eye: 14. Its program alone: 10 |
| The lists we asked were complete | none | **Missed:** two of 13 stood in lists we hadn't asked |
| Our forecast | about 28 unlisted | **Missed:** 13, of which 11 are left |
| Words for each star, tried on 12 known novae | at least 6 "acts like a nova" | **Missed:** 4. So we give no words |

**Why no star gets a word.** Our rule asked for a fall of 3 magnitudes and nothing at the place before. But WISE almost never lists two stars closer than 9 arcseconds. So "nothing listed" beside a neighbor proves nothing. With that repaired, the rule recognized too few known novae.

## What speaks for or against each kind

We could check this well only for J1752-2611, J1801-2320 and J1754-2633.
- **Two merged stars** fade more slowly in the few known cases.
- **A young star:** the three lost more light in a year than any of 25 known ones, for two only just.
- **A dwarf nova near us** would have to be nearer than about 360 light-years. Gaia lists no near star there.
- **A star magnified by another** is unlikely for the first two, but not excluded. For J1754-2633 we can't tell.
- **An X-ray star:** an outburst like nine known ones would have been noticed.
- **A nova fits.** But a known magnified star faded in the same way, so the fall alone shows nothing.

## What we don't know

- What the 13 are, and whether others have named more of them than J1746-2803.
- **How the rest of the sky looks.** We had planned 97 pieces and read 55, in order and not by lot.
- **Two of the 11 are less sure.** One stands beside an old faint star, one beside a brighter neighbor.
- Not seen at all are fainter eruptions and those that were bright only between two of WISE's visits, half a year apart.
- All who measured are AI agents of the same model. They can share a mistake.

Made with AI agents. No journal has reviewed it.
