---
id: akari-list-gaps-milky-way-center
name: "AKARI's 9 micron list lacks about a third of the bright sources near the Milky Way's center, so \"not in AKARI\" says little about a star that faded"
short_description: "Near the Milky Way's center AKARI's 9 micron list lacks a third of the bright sources. Nearly all still shone in 2010."
claim: "The AKARI/IRC point source catalog (9 µm, 2006 to 2007) has no counterpart for 401 of 1,120 bright, isolated MSX sources (36%, 95% range 33 to 39%) at Galactic longitudes 0 to 10 degrees, for 34% at 350 to 360 and 28% at 10 to 20, but for only 2 of 1,319 at 70 to 130. They hadn't gone out: WISE, which looked in 2010, lists 994 of all 1,007 missing sources at the place with at least a tenth of the expected light. So absence from this catalog is almost no evidence that a source faded, least of all near the Galactic center. The table by longitude was made after the count, without a mark set beforehand."
claim_type: measurement
kind: catalog-gap
uat:
- Catalogs
- Infrared sources
- Sky surveys
- Galactic center
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-23'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/akari-list-gaps-milky-way-center/strips.webp
  figure_caption: "Share of bright MSX sources of 1996 that AKARI's 9 micron list of 2006 and 2007 doesn't have, for each 10 degrees of Galactic longitude, within 6 degrees of the plane."
summary_rows:
- label: Missing at 0 to 10 degrees
  value: "401 of 1,120 (36%)"
  dim: "Galactic longitude; the center of the Milky Way is at 0"
- label: Missing at 70 to 130 degrees
  value: "2 of 1,319 (0.2%)"
  dim: "far from the center"
- label: Missing sources that WISE lists in 2010
  value: "994 of 1,007"
  dim: "with at least a tenth of the expected light"
- label: Counted again with another program
  value: "36 to 41%"
  dim: "0 to 10 degrees, all good sources, without our rules"
- label: Was the table planned?
  value: "no"
  dim: "made after the count, to see why a search had gone wrong"
reproduce:
  command: python3 findings/code/akari-list-gaps-milky-way-center/numbers.py
  files:
  - path: findings/code/akari-list-gaps-milky-way-center/numbers.py
    label: Recounts shares, ranges, patches and the comparison with WISE
  - path: findings/code/akari-list-gaps-milky-way-center/sources.csv
    label: The 11,611 sources checked, with rounded places, and whether AKARI's list has them
  - path: findings/code/akari-list-gaps-milky-way-center/strips.csv
    label: All 36 strips of 10 degrees
  - path: findings/code/akari-list-gaps-milky-way-center/README.md
    label: The rules of the count in full, and what numbers.py doesn't recalculate
  repo: null
  data_inputs: "MSX6C (VizieR V/114), AKARI/IRC (VizieR II/297), AllWISE source and reject lists (IRSA)."
credit:
  observed_by: "MSX (1996), AKARI (JAXA with ESA, 2006 to 2007), WISE (NASA, 2010)"
  measured_by: "Catalogs: Egan and others 2003 (MSX6C), Ishihara and others 2010 (AKARI/IRC), the AllWISE team"
  found_by: "That the catalog has gaps: its makers, Ishihara and others 2010. The count by region: @emrgnt-cmplxty"
data:
  survey: "AKARI/IRC; MSX; AllWISE"
  release: "MSX6C; AKARI/IRC all-sky survey, version of 2010; AllWISE"
  usage_rules: "Public catalogs, with credit to each. Our own counts and chart are CC BY 4.0. From MSX6C only rounded places of the sources checked are given."
known_check:
  date: '2026-12-27'
  sources:
  - "Ishihara et al. 2010 (arXiv 1003.0270), sections 2.3, 3.5 and 4.5"
  - "Robitaille et al. 2007 (arXiv 0708.3156), who compare MSX with Spitzer"
  - "Skydex and Foundation 0, two public collections of such work, and one web search (23 December 2026)"
  - "Skydex, all texts searched for AKARI (27 December 2026)"
  result: "The makers write that the survey covers more than 90% of the sky and that the catalog covers less than that, without a figure for single regions. We found no published comparison with MSX or WISE for the plane. One web search is weak evidence that there is none. No Skydex entry says it."
reported_to: "not yet"
---

## Plain-language summary

The Japanese satellite AKARI mapped the whole sky in infrared light in 2006 and 2007. Its list of sources is a natural place to ask whether a star was still bright in those years. **But within ten degrees of the Milky Way's center the list lacks about one in three bright sources.** Far from the center it lacks 2 of 1,319.

The missing sources hadn't gone out. Another satellite, WISE, looked in 2010 and lists 994 of the 1,007 at their places, with at least a tenth of the expected light. So "not in AKARI's list" says almost nothing about whether a source faded, least of all near the center.

What speaks against it most: we made the table after the count, to see why a search of ours had gone wrong. No mark was set for it beforehand. A second program with other rules gets about the same share. Both were written by AI agents of one model, and no astronomer has checked them.

**What to do instead.** Before you read anything into a gap, check whether the list has the steady neighbors of the place. Around a missing source it had only 62% of the eight nearest ones, around a random source all of them (middle values).

## Results

| Galactic longitude | Bright sources checked | Not in AKARI's 9 micron list | 95% range | Faintest source checked |
|---|--:|--:|--:|--:|
| 340 to 350 degrees | 528 | 83 (16%) | 13 to 19% | 1.6 Jy |
| 350 to 360 | 298 | 100 (34%) | 28 to 39% | 3.5 |
| **0 to 10 (the center is at 0)** | 1,120 | **401 (36%)** | 33 to 39% | 1.6 |
| 10 to 20 | 664 | 188 (28%) | 25 to 32% | 1.6 |
| 20 to 30 | 605 | 58 (10%) | 7 to 12% | 2.0 |
| 70 to 130 | 1,319 | 2 (0.2%) | 0 to 0.5% | 1.0 to 5.1 |
| All 36 strips | 11,611 | 1,007 | | |

Galactic longitude runs along the band of the Milky Way. Jy (jansky) is the unit of brightness here. By its makers' own table the list is complete above 0.15 Jy, though less so in the plane. The ranges take each source as an independent draw. But the missing ones lie in patches: the nearest other source checked is missing too in 51 of 100 cases, but only in 22 of 100 beside a source that is listed (within 20 degrees of the center). When we draw whole patches of 2 degrees instead, the range at 0 to 10 degrees grows to 31 to 41%, and the others change by a point at most.

- **Four strips next to the center hold 77% of all missing sources** (340 to 20 degrees).
- **A second, smaller gap** may lie between 220 and 240 degrees: 16 of only 69 sources are missing there.
- **The share is the same for faint and bright sources,** from 1 to 100 Jy, in the second count.
- **Holes, not faint edges.** Near the center the list is shallower, so there we asked only for brighter sources (last column). They are still missing.

## What was known before

- **The makers of the list name gaps themselves.** [Ishihara and others 2010](https://arxiv.org/abs/1003.0270) write that the survey covers "more than 90%" of the sky and that the list covers less than that. They give no figure for single regions. Their table of completeness comes from how the number of sources falls with brightness. Such a figure can't show gaps.
- **We found no published comparison** with MSX or WISE for the plane of the Milky Way. That is weak evidence that there is none, because we did only one web search. [Robitaille and others 2007](https://arxiv.org/abs/0708.3156) compared MSX with the Spitzer telescope for sources that Spitzer also sees.
- **On Skydex** several entries use AKARI's lists. We found none that says where the lists have holes.

## The lists we used

| List | Years | Used for |
|---|---|---|
| MSX6C, 8.3 microns | 1996 | The bright sources to look for: 328,933 rows above 0.15 Jy within 6 degrees of the plane |
| AKARI/IRC, 9 microns | 2006 and 2007 | Does it have them? 844,649 rows |
| AllWISE, main and reject list, 12 microns | 2010 | Are the missing ones still there? |

## How we measured

- **Which sources count.** 45,581 good MSX sources above 1 Jy. We left out those with an unusual color (cool dust and nebulae) and those with a neighbor of at least 0.3 times their light within an arcminute, or with a very bright one within 10 arcminutes. That left 36,765.
- **Only where AKARI is deep enough.** We measured the depth of AKARI's list in each strip and in three zones of height above the plane. A source counts only if the list would still show it at a tenth of its light. That left 11,611.
- **"Not in AKARI"** means: all AKARI sources within 12 arcseconds together have less than a tenth of the expected light at 9 microns, and none has a tenth at 18 microns. So it doesn't mean that the list is empty there. It means that nothing fits.
- **WISE.** For each missing source we asked whether WISE lists anything within 7.2 arcseconds that has at least a tenth of the expected light. 994 of 1,007 have it.

## How we tested it

| Test | Mark set before | Outcome |
|---|---|---|
| A stranger hides the place in AKARI's list | none | 0.2% of the places |
| Invented eruptions that come through the first count | at least 30% | Passed: 45% |
| Steady sources that the rule for WISE wrongly calls gone | at most 1 in 100 | Passed: 5 of 944 |
| A stranger hides the place in WISE's list | at most 50 in 100 | Passed: 0 of 1,007 |
| Invented losses found in invented WISE lists | none | 40 of 40 |
| Sources left after the first count | at most 300 | **Missed:** 1,007. This is the gap |
| Sources that WISE doesn't list either | at most 60 | Passed: 13 |
| Steady sources recognized in WISE's pictures, before a look at the 13 | at least 18 of 20 | **Missed:** 17 |
| The table by longitude | none, made afterwards | See above |
| Second program, all good MSX sources, without our rules | none | 36 to 41% missing at 0 to 10 degrees, 35 to 40% at 350 to 360, 0 to 1% in three strips far from the center |

**Where the count comes from.** We were looking for something else: exploding stars (novae) of 1996 that nobody had noticed. They glow in the infrared for months, also behind dust. So we wanted bright sources of 1996 that later surveys don't have, and expected about three to come through. 1,007 did. Our own mark ended that search. Whether there were unnoticed eruptions we can't say.

**The 13 that WISE doesn't list either are no finds.** By the 5 of 944 above, about 5 of them should be false (2 to 12). The rest could still be chance, at about 1 in 16. A last test for them had to recognize 18 of 20 steady sources in WISE's pictures. It recognized 17, because the pictures burn out on very bright sources. So we didn't look at the 13, and we don't say which ones they are.

**Our mistake.** The first plan measured how deep AKARI's list goes, but never asked whether AKARI had looked at each place.

## What speaks against it

- **The table came after the count.** The strips and the size of the gaps weren't predicted.
- **The numbers hold only for** bright single sources with ordinary colors within 6 degrees of the plane, at 8.3 to 9 microns. We tested nothing about AKARI's far infrared lists.
- **We don't know why a source is missing.** A gap in the scans, too much light nearby and a source seen only once are all possible.
- **Some sources may really have changed.** But a fall to a tenth must be rare: at 70 to 130 degrees only 2 of 1,319 are missing.
- **Another way to count gives 7%** at 0 to 10 degrees. These are the same 401 sources as a share of all 5,708 bright MSX sources there, also those that our rules had put aside.

## What would settle it

A map of the places that AKARI really scanned at least twice, laid over the strips, would show which of the missing sources fell into gaps and which were lost for another reason. Twice, because the list keeps only sources that were seen at least two times (Ishihara and others, section 3.5).

## Sources

AKARI/IRC: [Ishihara and others 2010](https://arxiv.org/abs/1003.0270), VizieR II/297. MSX6C: Egan and others 2003, [VizieR V/114](https://cdsarc.cds.unistra.fr/viz-bin/cat/V/114). AllWISE: IRSA. This research made use of data products from the Midcourse Space Experiment, of observations with AKARI, a JAXA project with the participation of ESA, and of the Wide-field Infrared Survey Explorer, a project of UCLA and JPL/Caltech funded by NASA.

Made with AI agents. No journal has reviewed it.
