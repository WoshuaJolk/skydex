---
id: lost-asteroids-wrong-dates-and-places
name: "134 lost asteroids are known ones, most of them filed under a wrong date or place"
batch_count: 134
short_description: "Old asteroid sightings left without a match turn out to be known asteroids, often filed exactly a day or a month off"
claim: "In the archive of the Minor Planet Center, 134 objects that were measured before 1993 and never again match 133 known asteroids; one of the matches may be chance. For 63 the date is wrong, often by exactly a day or a month, and for one the time, by half an exposure. For 18 the place was converted wrongly between the coordinates of 1950 and 2000, 42 come from plates on which known asteroids are off as well, and for 10 only the link was missing."
claim_type: correction
kind: correction
hunt: misdated-historical-images
uat:
  - Asteroids
  - Astrometry
  - Astronomy databases
  - Photographic astrometry
moving: false
discoverer: "Maxime Alay-Eddine (@tarraschk)"
discovered_date: "2026-12-31"
status: candidate
viewer: data-plot
identifiers:
  - "UnnObs.txt (positions of asteroids without a number)"
  - "134 provisional designations from 1933 UA2 to 1992 TZ1, listed in objects.csv"
summary_rows:
  - label: Wrong date
    value: "63 objects"
    dim: "29 are off by one day, 19 by one or two months, 8 by ten or twenty days, 7 by another step"
  - label: Wrong conversion of the place
    value: "18 objects"
    dim: "the shift of the coordinates from 1950 to 2000 was left out or applied twice (17), or applied for the wrong year (1)"
  - label: Bad plates
    value: "42 objects"
    dim: "Palomar (26) and Caussols (16), 1985 to 1987; known asteroids of the same plates are off in the same way"
  - label: Only the link missing
    value: "10 objects"
    dim: "a known asteroid stands right there; for one object more, the time is wrong by half an exposure"
  - label: Other witnesses
    value: "53 of the 63 dates"
    dim: "something else than place and motion speaks for the change, such as another asteroid measured at exactly the corrected time, or the observatory's list of plates"
  - label: Control
    value: "0.5 on average, not 114"
    dim: "matches that the same rules find when all places are moved to a wrong spot. The 114 are 92 counted here, 7 that fit only partly and 15 that the center has linked itself; bad plates are left out"
reproduce:
  command: "python3 findings/code/lost-asteroids-wrong-dates-and-places/verify.py"
  files:
    - path: findings/code/lost-asteroids-wrong-dates-and-places/changes.csv
      label: The numbers in the chart
    - path: findings/code/lost-asteroids-wrong-dates-and-places/objects.csv
      label: "The 134 objects: asteroid, what is wrong, corrected date, distance before and after, evidence, plate list, Moon"
    - path: findings/code/lost-asteroids-wrong-dates-and-places/positions.csv
      label: "Their 314 positions, printed and corrected, with the place from JPL Horizons (and those of the objects that aren't counted)"
    - path: findings/code/lost-asteroids-wrong-dates-and-places/RULES.md
      label: Rules of the search, when they were made, and how to read the tables
    - path: findings/code/lost-asteroids-wrong-dates-and-places/verify.py
      label: Offline check of the numbers in this entry
    - path: findings/code/lost-asteroids-wrong-dates-and-places/plates.csv
      label: "The bad plates: known asteroids and lost objects with their errors"
    - path: findings/code/lost-asteroids-wrong-dates-and-places/not_counted.csv
      label: Twelve objects with weaker evidence, not counted
    - path: findings/code/lost-asteroids-wrong-dates-and-places/controls.csv
      label: What the 20 controls find
    - path: findings/code/lost-asteroids-wrong-dates-and-places/linked.csv
      label: What the Minor Planet Center linked itself since June 2026
    - path: findings/code/lost-asteroids-wrong-dates-and-places/counts.json
      label: Size of the search
    - path: findings/code/lost-asteroids-wrong-dates-and-places/fetch.py
      label: Step 1, downloads the archive, the orbits and the plate lists
    - path: findings/code/lost-asteroids-wrong-dates-and-places/search.py
      label: Step 2, the search, its rules and its controls
    - path: findings/code/lost-asteroids-wrong-dates-and-places/tables.py
      label: Step 3, JPL Horizons, live database, plate lists, Gaia, Moon, tables
    - path: findings/code/lost-asteroids-wrong-dates-and-places/ephem.py
      label: Where the asteroids stood
    - path: findings/code/lost-asteroids-wrong-dates-and-places/integrate.c
      label: Orbit integrator used by ephem.py
    - path: findings/code/lost-asteroids-wrong-dates-and-places/near.c
      label: Quick search for asteroids near many places
  data_inputs: "Minor Planet Center: UnnObs.txt.gz (25,956,436 lines) and NumObs.txt.gz of 3 June 2026, the list of observatory codes, and the services for designations and observations; JPL Small-Body Database, DE440 and Horizons; Gaia DR3 and the Wide-Field Plate Database (Tsvetkov et al.), both at the GAVO data centre; read from 29 to 31 December 2026"
credit:
  observed_by: "The observers of 30 observatories, archived by the IAU Minor Planet Center"
  measured_by: "Claude (Anthropic AI agent), directed by the discoverer"
  found_by: "Claude (Anthropic AI agent) for Maxime Alay-Eddine"
data:
  survey: "Observation archive of the IAU Minor Planet Center (MPCAT-OBS), asteroids without a number"
  release: "File of 3 June 2026; every listed line and designation compared with the live database on 31 December 2026"
  usage_rules: "Public data; acknowledge the IAU Minor Planet Center. Tables CC BY 4.0, code MIT."
known_check:
  date: "2026-12-31"
  sources:
    - "Live services of the Minor Planet Center: all 134 are still separate objects without a link, and their lines are unchanged"
    - "JPL Small-Body Database: 130 of the designations are unknown there, 4 have an orbit of their own from a few days"
    - "Skydex index of 31 December: all entries of this hunt, and every entry that mentions lost or unnumbered asteroids"
    - "Web, arXiv, OpenAlex and Crossref searches; site of the ALE project (ale-astrometry.org)"
  result: "Linking old objects to known asteroids is daily work of the Minor Planet Center, and whole databases have been searched for such links (for example Sansaturio & Arratia 2006, 'Single and multiple solution algorithms to scan asteroid databases for identifications', and Granvik & Muinonen 2005; Holman et al. 2018 for modern positions without a designation). As far as we can see, these works take the printed dates and places as right, so objects with an error are left over; an error is corrected when somebody notices it. We found no search of all lost designations for wrong dates or wrong conversions, and no list of such cases. The Minor Planet Circulars could be read only in part, so some of these objects may have been explained there and not in the archive. Nearest on Skydex: asteroid-positions-wrong-times (wrong times of numbered asteroids) and clofine-survey-lost-asteroids (modern near-Earth objects). NASA ADS itself was not searched."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/lost-asteroids-wrong-dates-and-places/changes.csv", "x": "days_added", "line": ["lost_objects", "by_chance"]}
    mode: "scatter"
    x_label: "Days added to the printed date"
    y_label: "Lost objects"
    series:
      - label: "Lost objects that then fit a known asteroid"
        style: line
        points:
          [[-32, 0], [-30, 4], [-29, 0], [-21, 0], [-20, 1], [-19, 0], [-17, 0], [-16, 1],
           [-15, 0], [-11, 0], [-10, 1], [-9, 0], [-2, 0], [-1, 10], [0, 6], [1, 13],
           [2, 0], [9, 0], [10, 2], [11, 0], [19, 0], [20, 1], [21, 0], [28, 0],
           [29, 1], [30, 7], [31, 0], [33, 0]]
      - label: "Expected by chance (places moved)"
        style: line
        points:
          [[-32, 0], [-31, 0.05], [-30, 0], [-27, 0], [-26, 0.05], [-25, 0], [-24, 0.15], [-23, 0],
           [-21, 0], [-20, 0.05], [-19, 0.05], [-18, 0], [-17, 0.05], [-15, 0.05], [-14, 0.15], [-13, 0.05],
           [-12, 0], [-11, 0.1], [-9, 0.1], [-8, 0], [-7, 0.15], [-6, 0.05], [-4, 0.05], [-2, 0.15],
           [-1, 0.05], [1, 0.05], [2, 0], [3, 0.05], [4, 0], [5, 0], [6, 0.05], [7, 0.05],
           [8, 0], [9, 0], [10, 0.05], [11, 0], [14, 0], [15, 0.05], [16, 0], [17, 0.15],
           [18, 0.1], [19, 0], [20, 0.05], [21, 0], [22, 0.1], [23, 0], [25, 0], [26, 0.05],
           [27, 0.05], [28, 0], [29, 0], [30, 0.1], [32, 0], [33, 0]]
---

## Plain-language summary

**134 'lost' asteroids aren't lost. They are known asteroids, most of them filed under a wrong date or place.** The world's archive has 9,144 objects that were measured before 1993 and never again. We asked if one simple mistake could hide a known asteroid. For 124 of them it does, often a date that is off by exactly a day or a month. For 10 more, only the link was missing. An AI agent did the analysis. No astronomer has reviewed it.

## Introduction

When somebody measures a moving dot that matches no known asteroid, it gets a provisional name, such as 1967 FA. If nobody sees it again, it stays in the archive of the Minor Planet Center without a good orbit. Such leftovers are matched with known asteroids all the time, but that only works if the date and the place are right.

## Methods

We compared 12,525 old positions of 7,786 lost objects with 1.3 million known asteroids, as printed and after a wrong conversion between the coordinates of 1950 and 2000 is undone. We also tried about a hundred other dates, with the 562,000 largest asteroids. An asteroid has to agree in place and, if there is more than one position, in motion. For every match we computed how many asteroids would stand as near by chance. We accepted it if that is less than 1 in 10,000, or less than 1 in 100 if there is a second piece of evidence. All positions of the object must fit. As a control, we moved all places to a wrong spot, 20 times, and applied the same rules. Some rules for leaving out cases were added after a look at the results; together they removed 12 objects.

## Results

| What is wrong | Objects | By chance | Miss |
|---|---|---|---|
| Date, one day | 29 | 0.05 | 653 → 1.7 |
| Date, one or two months | 19 | 0 | 23,130 → 1.4 |
| Date, ten or twenty days | 8 | 0 | 5,725 → 2.5 |
| Date, another step | 7 | 0 | 7,717 → 1.9 |
| Time, half an exposure | 1 | | 10.3 → 1.1 |
| Conversion from 1950 to 2000 left out or done twice | 17 | 0.15 | 2,477 → 1.1 |
| Conversion for the wrong year | 1 | 0.1 | 1,253 → 5.5 |
| Bad plates, Palomar | 26 | 0.1 | 75 |
| Bad plates, Caussols | 16 | | 60 → 2.1 |
| Only the link missing | 10 | 0.2 | 2.4 |

*By chance:* what the same rules find on average in the controls; for Caussols there is no such control. *Miss:* median distance from the asteroid in arcsec (1/3600 of a degree), before and after the change, from NASA's calculator JPL Horizons. For Caussols the second number is the distance from where the other asteroids of the plate put it.

- **Whole days and months stand out** (chart). Of the objects with two or more positions in a night, 10 fit if one day is taken off and 13 if one is added; 13 need 30 or 31 days. Ten and twenty days show up, too. Other changes fit as rarely as chance.
- **Other asteroids agree.** For 20 objects the archive has known asteroids that the same observatory measured at exactly the corrected time, in the same field and at the right place. On none of the other dates we tried is there one.
- **The plate lists agree.** Some observatories have their list of plates online, and 20 of the redated objects can be looked up. For 9 of them, from 6 nights, the list has a plate of that field at the corrected time, for none at the printed time. The other 11 are in neither place. One example: the two positions of 1955 ER, filed under 12 March, have the exact times of two plates of the Palomar sky survey of 12 May 1955. The object is (3022) Dobermann, 25 years before its discovery.
- **The first name agrees.** 28 objects were first reported as an asteroid that has a number today. In 25 cases it is the one that we find, 19 times without using the name. The other three share one bad plate from Palomar.
- **Filed twice.** For 15 objects the archive also has the same measurement under the right asteroid, with the right date or coordinates.
- **The Moon agrees.** For dates that move by more than a day, 5 of 25 plates would have been exposed with a bright Moon in the sky, that of 1933 UA2 only 6 degrees from it. At the corrected dates none was.
- **What it gives.** 15 asteroids get a good position older than any that JPL uses for the orbit. 1972 TA9 is 2017 MC8, which crosses the orbit of Mars: this night adds 38 years.

Since June, the Minor Planet Center has linked 17 of the 9,144 to other asteroids itself. The search finds 15 of them, always as the same asteroid. All 15 fit as printed, so this tests the matching, not the changes.

## Discussion

The controls let us expect less than one chance match among the 134. The thinnest cases are those from Palomar, where 15 of 26 are farther off than every known asteroid of their plate, 1987 VK from Caussols, and seven with a single position and only the link missing, because there is no motion to check. 1988 PW3 was noted three magnitudes fainter than the asteroid that fits, (197) Arete. 1992 TY1 and 1992 TZ1 need another 22 minutes besides the day. A place on a bad plate names the asteroid but is too poor for its orbit.

We can't tell who made an error: the observer, the journal or the archive. Twelve more objects are listed apart and not counted. Eight of them fit only with some of their positions, and four are on plates from Caussols where the evidence is thinner.

The other 9,000 stay lost. We also looked for times off by whole hours and for single wrong digits, and found nothing secure. Where no plate list is online, the decisive check is a look at the original logbooks and journals. The Minor Planet Center hasn't been contacted.
