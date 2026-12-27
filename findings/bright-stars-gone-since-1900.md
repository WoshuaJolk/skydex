---
id: bright-stars-gone-since-1900
name: "No bright star found that went out unnoticed since about 1900: of 856,013 old entries two are gone or nearly gone, both well known, and 76 stay open"
short_description: "856,013 stars of the old sky charts looked up today: two are gone or nearly gone, both known. 76 entries stay open."
claim: "Null result with a gap. Of 856,013 entries of the photographic catalog AC 2000.2 (plates of 1891 to 1950, each seen on two or more, no Tycho-2 number), all but 242 have their star today or were explained in the first comparison. 166 of the 242 are explained later, 76 stay open. Two stars are gone or nearly gone, both well known: Sanduleak -69 202 (supernova 1987A) and SAO 244567 (Stingray Nebula, faded from about 1980). If none of the 76 is a star that went out, fewer than 1 in 128,000 such stars (mostly of blue magnitude 12 to 13) disappears or fades by 2 magnitudes or more in about 110 years (95%). Beside it a correction table: 12,219 lights seen on a single plate are very probably stars with one wrong digit in the catalog, and 18 more are known variable stars caught in a bright phase."
claim_type: measurement
kind: vanished-star-search
uat:
- Astrographic catalogs
- Photographic astrometry
- Variable stars
- Time domain astronomy
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-24'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/bright-stars-gone-since-1900/steps.webp
  figure_caption: "Lights on a single old plate with no fitting star at their place: far too many have one at an exact step beside it. That is what a wrong digit looks like."
identifiers:
- AC 2000.2
- Sanduleak -69 202
- SAO 244567
summary_rows:
- label: Old entries looked up
  value: "856,013"
  dim: "plates of 1891 to 1950, each star on two or more"
- label: Gone or nearly gone
  value: "2, both well known"
  dim: "supernova 1987A and the star of the Stingray Nebula"
- label: Still open
  value: "76"
  dim: "so we have not shown that there were only two"
- label: Limit, if none of the 76 went out
  value: "fewer than 1 in 128,000 in 110 years"
  dim: "95% certainty, for a fade to a sixth of the light or less"
- label: Wrong digits in the catalog
  value: "12,219 lights"
  dim: "very probable, about 370 of them by chance; table attached"
- label: Known stars caught in a bright phase
  value: "18"
  dim: "1892 to 1925; no unknown one shown"
reproduce:
  command: python3 findings/code/bright-stars-gone-since-1900/numbers.py
  files:
  - path: findings/code/bright-stars-gone-since-1900/numbers.py
    label: Recalculates the limits and counts the tables
  - path: findings/code/bright-stars-gone-since-1900/wrong-digits.csv
    label: "12,219 lights with the star they very probably belong to"
  - path: findings/code/bright-stars-gone-since-1900/explained.csv
    label: 145 entries that seemed to be missing, with what became of each
  - path: findings/code/bright-stars-gone-since-1900/caught-in-eruption.csv
    label: 30 known erupting stars with a light of the old plates at their place
  - path: findings/code/bright-stars-gone-since-1900/README.md
    label: Columns, and what the program does not recalculate
  repo: null
  data_inputs: "AC 2000.2 (VizieR I/275); Gaia DR3 and DR4; 2MASS; Tycho-1 and Tycho-2; Hipparcos; LSPM and NLTT; VSX; SkyBoT; APPLAUSE DR4; DASCH DR7."
credit:
  observed_by: "About 20 observatories of the Astrographic Catalogue, 1891 to 1950; Gaia (ESA); 2MASS; the plate archives APPLAUSE and DASCH"
  measured_by: "The catalog: S. Urban and others 1998, 2001"
  found_by: "Supernova 1987A: I. Shelton, O. Duhalde and A. Jones. SAO 244567: its new nebula, M. Parthasarathy and others 1993; its fading, M. Parthasarathy and others 1995, B. Schaefer and Z. Edwards 2015. The count: @emrgnt-cmplxty"
data:
  survey: "AC 2000.2; Gaia; 2MASS; APPLAUSE; DASCH"
  release: "Public archive data"
  usage_rules: "Measurements from public archives and catalogs, with credit to each. Tables and chart are our own (CC BY 4.0)."
known_check:
  date: '2026-12-27'
  sources:
  - "Urban et al. 1998 (AJ 115, 1212), section 6.3 on wrong digits"
  - "VASCO: Villarroel et al. 2019 (arXiv 1911.05068), Solano et al. 2022 (arXiv 2206.00907)"
  - "Schaefer & Edwards 2015 (arXiv 1509.01202) and Parthasarathy et al. 1993, 1995 on SAO 244567; the last two read as quoted there and in arXiv 1403.6056"
  - "Kato et al. 2001, 2003 and Wils et al. 2010 (arXiv 0910.3218) on eruptions in old catalogs"
  - "Fresneau et al. 2001 (AJ 121, 517) on short flares of stars on such plates; known to us by title and as quoted in arXiv 1205.1485"
  - "Skydex, titles and summaries, 27 December 2026"
  result: "Both lost stars are well known. The catalog's makers knew of wrong digits and repaired many bright cases. We found no earlier comparison of this whole catalog with today's sky, and no count of the wrong digits that are left."
reported_to: "not yet"
---

## Plain-language summary

Around 1900 some 20 observatories photographed the whole sky on glass plates and listed the stars. We looked up 856,013 of these stars, all seen on at least two plates, in the sky of today. Most are bright for a telescope, but far too faint for the naked eye. **Two are gone or nearly gone, and both are well known.** One exploded in 1987. The other faded from about 1980 on and now sits in a small glowing nebula. We found no bright star that went out without anybody noticing.

What speaks against it most: for 76 old entries we can't say what they were. So we haven't shown that there were only two. We also left out two million stars that still shone about 1991, and didn't ask what became of them since. No astronomer has checked this.

**What it is good for.** Whoever hunts for lost stars in this catalog will meet thousands of empty places. For 12,219 of them the attached table names the star they very probably belong to: one digit in the old list is wrong.

## Results

| Of 856,013 entries | |
|---|--:|
| The star is still there | 855,533 |
| Explained in the first comparison (motion, double stars, glare, bad plates) | 238 |
| Left over | 242 |
| of these explained later | 166 |
| **of these still open** | **76** |

Explained means the likeliest cause, found by rule, not proven for each. The 166 are: the star is still there (76, only by chance the same number as the open ones), a star stands 5 to 20 arcseconds beside the place (47), one plate had a wrong place (15), the star is listed twice (13), very bright stars beside their place (5), known erupting or exploded stars (3, one is Sanduleak -69 202), a galaxy and a nebula (2), the two stars of alpha Centauri, burnt out on every early picture (2), two stars measured as one (1), the asteroid Thalia in 1930 (1), and SAO 244567 (1).

**The two that are gone**
- **Sanduleak -69 202** was photographed in 1893 and exploded as supernova 1987A, which Ian Shelton, Oscar Duhalde and Albert Jones found. We knew this case, so it only shows that the search doesn't throw such a star away.
- **SAO 244567** in Ara had magnitude 10.7 in blue light in 1913. From about 1980 it faded, and in 1996 the star alone had 14.6, about 3 in 100 parts of its old light ([Schaefer and Edwards 2015](https://arxiv.org/abs/1509.01202)). [Parthasarathy and others](https://ui.adsabs.harvard.edu/abs/1993A%26A...267L..19P) showed in 1993 that a nebula had just lit up around it, the Stingray, and [in 1995](https://ui.adsabs.harvard.edu/abs/1995A%26A...300L..25P) that the star was fading in ultraviolet light. Our search came upon it without a hint, on German plates of 1963 to 1971. It is still there, but no longer as a bright star.

**The 76 that stay open.** We asked the German plate archive APPLAUSE about them.
- At 30 places no star like the listed one stood from the first good plate on (between 1914 and 1968), on none of 1,047 good plates. That can be a fault, a short outburst or a star that went out early.
- For 46 places we can't tell.
- At 21 of the 76 a star 7 to 28 times fainter stands there today. The list probably gives a wrong brightness. That is a guess, and for SAO 244567 it was wrong.

We don't print the list of the 76 places, because somebody may still measure them without knowing what others saw.

**How rare is it?** If none of the 76 is a star that went out, fewer than 1 in 128,000 stars like these (80 in 100 have a blue magnitude of 12 to 13) disappears, or fades by 2 magnitudes or more, in about 110 years. Exploding stars count, too. Without a supernova it is 1 in 167,000. Both hold with 95% certainty, and both are unproven as long as the 76 are open. They also assume that the causes of the 166 are right. For fainter stars and the 70 years since the 1950s the project VASCO has much stronger limits: [less than 1 in 90 million](https://arxiv.org/abs/1911.05068). What we add are the 50 years before that, and bright stars.

## Wrong digits: 12,219 lights to strike off

The catalog also has 199,039 lights marked as seen on a single plate only. At 71,139 of them no fitting star stands today. If these were dust and scratches, stars should lie around them at random. Instead they pile up at exact steps, straight north, south, east or west:

| Step | On the glass | Lights with a star there | By chance |
|---|---|--:|--:|
| 30 arcseconds | half a millimeter | 1,162 | 18 |
| 60 | 1 millimeter | 3,683 | 46 |
| 120 | 2 millimeters | 1,023 | 65 |
| 300 | one square of the printed grid | 5,246 | 119 |

Somebody wrote square 14 instead of 15, or 3.2 instead of 4.2. The makers of the catalog knew such errors and repaired many bright ones ([Urban and others 1998](https://doi.org/10.1086/300264)). New here are the count of what is left, a test by date, and the list.

**The date test.** Each plate has a date. A star written down at a wrong place can't also stand at its right place on the same plate. Indeed only 5 in 100 of these stars have an entry of the same date, against 48 in 100 of other stars nearby. It also speaks against second exposures on the same plate as the main cause. For 1 to 4 in 100 that may still be the reason.

**How to use the table.** About 370 of the 12,219 rows will be chance neighbors. Each row gives its own chance. For 5,260 rows the date speaks for a slip, for the others it can't say. We saw neither plates nor printed books.

## Known stars caught in a bright phase

At 18 places a known variable star that is faint today was at least 2 magnitudes brighter on the old plate, among them U Geminorum (1899), SS Aurigae (1897) and KU Cassiopeiae (1911). Most are dwarf novae, stars that flare up again and again. For 15 we found no earlier mention of the old light. No unknown star is shown: three passed our filter, and chance predicts 3.1.

## Tests

| Test | Mark set before | Outcome |
|---|---|---|
| First comparison: empty places left for a check by eye | at most 40 | **Missed**: 167. That study ended with "we cannot tell". The later ones began with its counts known |
| Ordinary entries: is the star still there? | at least 285 of 300 | Passed: 299 |
| Fast stars found in the year of their plate | at least 95 in 100 | Passed: 170 of 174, after a repair. Before it 163 of 171 |
| Entries spoiled by us get the right cause | at least 51 of 60 | Passed: 60. A weak test, we made the cases ourselves |
| Invented places that get a cause by chance | at most 5 in 100 | Passed: 8 of 590 |
| Four known cases called "known variable or supernova" | all 4 | **Missed**: 3 |
| Picture reader recognizes known stars | 27 of 30 | **Missed**: 25. So pictures count for nothing here |
| German plates: ordinary stars and empty spots | 95 in 100 right | Passed: 32 of 32 and 30 of 30 |
| German plates: stars deleted from the lists after a random year | 90 in 100 recognized | Passed: 99 |
| Harvard's plates: ordinary stars recognized | 12 of 15 | **Missed**: 11. So we asked them about no open place |
| Wrong digits: a star exactly one step away, 51,139 fresh lights | at least 12 in 100 more than by chance | Passed: 18.9, by chance 1.1 to 1.5 |
| Wrong digits: steps we made ourselves | 75 in 100 found | Passed: 287 of 300 |
| Wrong digits: same date, stars pointed to and others | at most 15, at least 45 in 100 | Passed: 5 and 48 |
| Wrong digits: chance share allowed before an open place may be closed | at most 10 in 100 | **Missed**: 10 to 14. So none was closed this way |
| Bright phases: known dwarf novae come back | all 12 | Passed: 12 |
| Bright phases: passes by chance | at most 2 | **Missed**: 3.1. So we call no unknown star a candidate |

**Two marks were set low.** For the 48 in 100 a reader of the plan had proposed 85. Our learning sample had given 59, so we asked for 45. With 85 this half of the test would have been missed. The other, on photographs missing from the star's own entry (mark 0.6, result 0.99), couldn't tell slips from chance (0.59).

**Three bright-star traps.** Gaia alone makes bright stars vanish: used as the only list, 54 of 1,141 bright entries seem to be gone. The brightest stars, such as Aldebaran and Fomalhaut, are not in it. For some close pairs it gives no motion. And the fastest stars have left the search circle.

## Methods

- **Comparison.** Every entry was compared with 2MASS, Gaia and older lists, with each star moved back to the year of the plate. "Still there" means at most 2 magnitudes fainter than listed.
- **The rest,** one by one by rules fixed before: beside its place, one bad plate, listed twice, two stars as one, known variable, asteroid, nebula.
- **German plates.** A plate counts if it shows at least 70 in 100 comparison stars nearby. "A star stood there" needs 3 good plates of 2 nights and half of all. "No such star" needs 6 plates of 3 nights and none with a light.
- **Wrong digits.** The rule was learned on 20,000 lights and used once on the other 51,139. The step has its own length for each observatory.
- **Checks.** Other agents counted the plate results again with their own programs. All are AI agents of the same model, so they can share a mistake.

## What this cannot see

- Stars seen on a single plate, and 52,152 entries in a strip along the path of the planets.
- **Stars that went out after about 1991.** 2,051,447 entries have a number in the star list Tycho-2, so they still shone then. We left them out. A star that went out earlier should be among those we looked up.
- A star that faded by less than 2 magnitudes (25 of the 63 "still there" in our table are 1.5 to 2 fainter than listed), or went out within 5 arcseconds of one that is still there.
- **Stars that went out soon after their plate.** Had all open places been stars that went out in a random year between 1900 and 2016, the German plates would have shown 28 in 100. Of those gone within ten years, none.

Harvard's plates reach back to about 1885 and could settle the 76. A better program would choose comparison stars by their blue light: of blue neighbors we found 92 in 100 there, of red ones only 40.

Made with AI agents. No journal has reviewed it.
