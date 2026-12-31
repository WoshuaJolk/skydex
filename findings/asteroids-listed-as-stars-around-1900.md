---
id: asteroids-listed-as-stars-around-1900
name: "102 'stars' in an old star list were asteroids, five of them photographed before their discovery"
batch_count: 102
short_description: "102 dots on old star photographs were asteroids passing by. Five were caught before their discovery"
claim: "The star list AC 2000.2 holds 4.6 million dots from photographs of 1891 to 1950. We took 70,866 dots that stand on one photograph only, that the list's makers couldn't verify, and where Gaia shows no fitting star. Then we calculated where 2,585 asteroids stood at those hours. 102 dots lie within 2.5 arcseconds of an asteroid's path, half of them within 0.3, in the right night and with a fitting brightness. By chance we expect 0.02. They are 76 different asteroids. Six dots show five asteroids before their discovery: Peraga (21 and 28 February 1894), Massinga (8 May 1894), Venetia (16 November 1894), Arachne (3 October 1895) and Bella (18 December 1901). None of the six was in the Minor Planet Center's list of measurements on 31 December 2026. Whether an observer of the time knew one of them is open, and none of us has seen a plate."
claim_type: archival survey
kind: asteroids in an old star list
uat:
- Asteroids
- Astrometry
- Sky surveys
- Astronomy data reduction
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-31'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/asteroids-listed-as-stars-around-1900/before-discovery.webp
  figure_caption: "The six dots measured before the asteroid's discovery. Each asteroid's path, calculated from today's orbit, runs through its dot, and no star of today stands there. The bends come from the turning Earth. North is up, east is left."
identifiers:
- "AC 2000.2 rows 699795, 699640 (Peraga), 2218023 (Massinga), 2114489 (Venetia), 869341 (Arachne), 886716 (Bella)"
summary_rows:
- label: Dots that were asteroids
  value: "102 of 70,866"
  dim: "76 different asteroids. The 70,866 are dots seen on one photograph only, without a star of today"
- label: By chance
  value: "0.02"
  dim: "asteroids moved to wrong places, 1,000 times: 24 false hits in all, the same number in both programs"
- label: Before the discovery
  value: "five asteroids, six dots"
  dim: "Peraga (twice), Massinga, Venetia, Arachne, Bella. None of the six in the Minor Planet Center's list on 31 December 2026"
- label: Distance from the path
  value: "0.3 arcseconds in the middle"
  dim: "89 of 102 within 1 arcsecond, a small coin seen from 4 kilometers"
- label: Checked without names
  value: "204 of 204 the same"
  dim: "the 102 dots mixed with 102 others, one answer marked 'unsure'"
- label: Open
  value: "did an observer of the time know?"
  dim: "the plates and notebooks weren't looked at"
reproduce:
  command: python3 findings/code/asteroids-listed-as-stars-around-1900/numbers.py
  files:
  - path: findings/code/asteroids-listed-as-stars-around-1900/asteroids.csv
    label: "The 102 dots: row in the old list, date, measured and computed place, distance, brightness"
  - path: findings/code/asteroids-listed-as-stars-around-1900/numbers.py
    label: Counts the numbers again (plain Python, no packages)
  - path: findings/code/asteroids-listed-as-stars-around-1900/README.md
    label: "Columns, rules, all tests, and what the program doesn't count again"
  - path: findings/code/asteroids-listed-as-stars-around-1900/nameless-check.csv
    label: "The 204 dots of the check without names, with the answers"
  - path: findings/code/asteroids-listed-as-stars-around-1900/more-dots.csv
    label: "Five more dots of the second program, and four that the rule doesn't count"
  - path: findings/code/asteroids-listed-as-stars-around-1900/false-hits.csv
    label: "False hits of the asteroids moved to wrong places"
  - path: findings/code/asteroids-listed-as-stars-around-1900/paths.csv
    label: "The paths in the picture"
  - path: findings/code/asteroids-listed-as-stars-around-1900/stars-today.csv
    label: "Today's stars in the picture"
  - path: findings/code/asteroids-listed-as-stars-around-1900/draw.py
    label: Draws both pictures (matplotlib, pillow)
  repo: null
  data_inputs: "AC 2000.2 (VizieR I/275); orbits from Lowell Observatory (astorb, 30 December 2026), the Minor Planet Center and AstDyS (Pisa); planets from JPL's DE440; Gaia; the plate tables of Maxime Alay-Eddine."
credit:
  observed_by: "The observatories of the Astrographic Catalogue, among them Paris, San Fernando, Oxford, Cape Town, Tacubaya, Bordeaux, Cordoba, Algiers and Toulouse, 1891 to 1950; Gaia (ESA)"
  measured_by: "The dots: the people who measured the plates at these observatories. The list: Sean Urban and others, US Naval Observatory, 1998 and 2001. Orbits: Lowell Observatory, the Minor Planet Center, AstDyS (Pisa)"
  found_by: "The asteroids: Paul Götz (Peraga), Franz Kaiser (Massinga), Luigi Carnera (Venetia), Max Wolf (Arachne), Joel Metcalf (Bella), and the discoverers of the others. The dots among the stars: @emrgnt-cmplxty. Plates with doubtful dates: Maxime Alay-Eddine"
data:
  survey: "Astrographic Catalogue (Carte du Ciel); Gaia"
  release: "AC 2000.2; Gaia DR3; astorb of 30 December 2026"
  usage_rules: "Public archive data. Orbits: astorb, Lowell Observatory (Edward Bowell; NASA grant NAG5-4741 and the Lowell Observatory endowment). This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Plate tables: Maxime Alay-Eddine, CC BY 4.0. Our tables, pictures and text: CC BY 4.0. Our programs: Apache 2.0."
known_check:
  date: '2026-12-31'
  sources:
  - "The Minor Planet Center's list of measurements for the five asteroids, under every name and number, asked on 31 December 2026, 12:03 UTC. The same for the five more dots of the second program, 12:51 UTC"
  - "Urban and others 1998 (AJ 115, 1212) and the notes of AC 2000.2 at VizieR"
  - "Skydex: live index and 12,888 collected texts of Skydex and other open archives, by subject and by the five names"
  - "Web, 12 searches by subject and by observatory; GitHub, 4 searches"
  result: "We found no list of asteroids among the stars of the Astrographic Catalogue. The makers of the list marked all 102 as unverified, but their paper has no word on asteroids. The Minor Planet Center has no measurement of the five on or before these dates. Its list isn't complete for that time, and we couldn't read the observatories' own journals. We didn't ask NASA ADS. On Skydex, lost-asteroids-that-are-stars is about the reverse, stars taken for asteroids. Asteroids on other old photographs before their discovery: Perlbarg and others 2023, Qianghao Wu 2026, and on Skydex near-earth-asteroids-harvard-plates-before-discovery (31 December 2026)."
reported_to: "not yet"
---

## Plain-language summary

**102 dots that an old star list keeps were not stars. They were asteroids passing by. Five of these asteroids were photographed before their discovery, Massinga 19 years before.** Whether somebody knew at the time is open. We haven't seen the plates.

From 1891 on, some 20 observatories photographed the whole sky on glass plates. People laid each plate under a microscope and measured every dot by hand. Later the US Naval Observatory joined the results into one list, AC 2000.2, with 4.6 million dots.

An asteroid is a rock that circles the Sun. On a photograph of a few minutes it looks like a star. Only a second photograph, on another night, shows that it has gone. So a dot on one plate only may have been an asteroid. The list's makers gave such dots a warning: "stars at these positions may not exist". It doesn't say what they were.

We took 70,866 of them that fit no star of today and calculated where 2,585 asteroids stood at that hour.

## Photographed before their discovery

| Asteroid | Photographed | At | Discovered | Earlier by | Arcseconds from the path |
|---|---|---|---|--:|--:|
| Peraga | 21 February 1894 | Paris | 9 January 1905 | 10.9 years | 0.2 to 0.4 |
| Peraga | 28 February 1894 | Paris | the same | 10.9 years | 0.3 to 0.7 |
| Massinga | 8 May 1894 | San Fernando | 28 August 1913 | 19.3 years | 0.4 to 1.4 |
| Venetia | 16 November 1894 | San Fernando | 9 July 1902 | 7.6 years | 0.5 to 0.6 |
| Arachne | 3 October 1895 | Oxford | 13 October 1895 | 10 days | 0.1 to 0.4 |
| Bella | 18 December 1901 | Oxford | 8 November 1909 | 7.9 years | 0.1 to 0.6 |

*Days in Universal Time. The last column gives the range for three lists of orbits. An arcsecond is 1/3600 of a degree. Dot and path together are good to about 0.3 to 0.6, for Massinga to about 1.*

- **None of the six was in the Minor Planet Center's list of measurements on 31 December 2026,** under any name of the asteroid. That list has gaps: Elsa was discovered in 1878, but there its measurements begin in 1904.
- **Peraga stands there twice,** a week apart, each time where it should be. Heidelberg photographed it in 1896 and 1900, before the night that counts as its discovery. The dots of 1894 are older still.
- **No star:** the nearest one of today that could have made a dot is 30 arcseconds away.
- Erminia (three dots of 1904) and Hispania (1910) were also photographed before their discovery, but the list has older measurements of both.

## How well was it tested?

![Distance and hour of the 102 dots, and of the false hits](findings/assets/asteroids-listed-as-stars-around-1900/distance-and-hour.webp)

*Second program. Top: the 102 dots. Bottom: false hits when all asteroids are moved to wrong places, 1,000 times. Shaded: the hours that the rounded date allows.*

| Test, mark fixed beforehand | Asked for | Result |
|---|---|---|
| Dots on an asteroid's path | at least 20 | **102** |
| The same with asteroids moved to wrong places, 1,000 times | at most half | 0.02 to 0.03 on average, at most 2 |
| Within 1 arcsecond of the path (first program) | 70 of 100 | 89 of 102 |
| Within 1 arcsecond and 5 hours (first program) | 60 of 100 | 86 of 99 (3 on plates with odd dates left out) |
| Made-up asteroids hidden in the list | 270 of 300 | 294, at the third try |
| Checked without names, half of the dots drawn by lot | 95 of 100 the same | 204 of 204, one "unsure" |

The first two tries with made-up asteroids (207 and 228) showed two mistakes in the programs. We repaired them and changed no mark.

**A second program,** written for this entry, asked all 70,866 dots again by the same rules. It finds the same 102 and five more. Four of them had been just outside the first program's limit, and for one it took the wrong observatory. We don't add them to the 102. One is **Gersuind**, photographed at Oxford on 25 October 1901 and discovered on 15 August 1909. The Minor Planet Center's list has none of these five photographs either (asked on 31 December 2026); for Gersuind it begins on 16 August 1909.

## What is it good for?

- **Orbits.** The six dots make the known tracks longer, Massinga's by 19 years. One dot changes today's very good orbits little. Many together may help to test how strongly large asteroids pull on others: without the pull of the 16 heaviest, Venetia would miss its dot by 4 arcseconds.
- **Star lists.** Whoever looks for stars that vanished since 1900 can strike out these 102.

## What speaks against it

- **We don't know who knew.** Some observatories, Algiers for one, also measured asteroids and printed them. We couldn't read all their journals.
- **Dirt on the glass** can lie on a path by chance. Among all 102 that should be none or one.
- **The dots are brighter than expected,** by 0.4 magnitudes in the middle, 83 of 102 on the bright side. Our limit was 1.5. We don't know why.
- **102 isn't all of them.** By our tables of plates, 40 times a known asteroid brighter than blue magnitude 12 stood on a plate. 17 of these are among the 102.
- **For 8 dots two lists of orbits differ** by more than 1 arcsecond. By our rule they count without a name. The table marks them and gives the asteroid that the later checks found.
- **One of the 102,** Themis in 1905, stands in [an earlier table of ours](https://skydex.org/bright-stars-gone-since-1900) as a wrong digit. That table gave a 16 in 100 chance that this is an error.

## Who looked before

Sean Urban and others checked bright single dots for misprints and galaxies ([1998](https://doi.org/10.1086/300264)). Maxime Alay-Eddine found [plates with wrong dates](https://skydex.org/carte-du-ciel-plates-wrong-dates) in this list; we left out 273 dots on doubtful ones. [Erik Høg and George Kaplan](https://arxiv.org/abs/1408.3302) wrote in 2014 that old photographs, measured again with Gaia's stars, can sharpen orbits. We found no earlier list of asteroids among these stars.

**Asteroids on other old photographs before their discovery.** Perlbarg and others ([2023](https://doi.org/10.1051/0004-6361/202347100)) searched plates from Palomar, ESO and France for near-Earth asteroids. Qianghao Wu found Ganymed on Harvard's plates of [1898](https://doi.org/10.5281/zenodo.24600764) and candidates for Ivar of [1901](https://doi.org/10.5281/zenodo.24691137). On the same day as this entry Matt showed [18 more near-Earth asteroids](https://skydex.org/near-earth-asteroids-harvard-plates-before-discovery) there. They searched the pictures, we a list of dots that others had measured. None of the 20 on Harvard's plates is one of ours.

## What would settle it

A look at the six plates, and at other plates of the same places, where the dot should be missing. The observatories' notebooks could tell whether somebody saw it.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
