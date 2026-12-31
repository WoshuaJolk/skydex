---
id: lost-asteroids-that-are-stars
name: "1539 lost asteroids are most likely stars"
batch_count: 1539
short_description: "Three in ten of the old one-night asteroid sightings that never got a match go back to a star"
claim: "In the archive of the Minor Planet Center, 6,718 objects were measured precisely in a single night between 1930 and 1992, were never seen again and match no known asteroid. About 2,000 of them go back to a star of Gaia DR3 that was taken for an asteroid. For 1,539 we name the star, with a probability of at least 0.9 each; in about 71 of these cases it stands there by chance."
claim_type: correction
kind: correction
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
  - "1539 provisional designations from 1930 VC to 1992 WC10, listed in stars.csv"
summary_rows:
  - label: Named
    value: "1,539 objects"
    dim: "probability of at least 0.9 each, 0.95 on average; the star is given for every one"
  - label: In all
    value: "about 2,000 of 6,718"
    dim: "sum of the probabilities: three in ten of the lost asteroids that were seen in one night only since 1930 and have a precise position"
  - label: By chance
    value: "about 71 of 1,539"
    dim: "that is what the probabilities say; by the same measure, 68 objects would be named at a control place, and 0.8 percent of the positions of real, numbered asteroids"
  - label: Other lost objects
    value: "4 stars, 7 by chance"
    dim: "close to 162 lost objects that were found among the known asteroids; for the ones in question it is 1,877 against 172"
  - label: Brightness
    value: "1,203 against 62"
    dim: "stars close by with the noted brightness: found, by chance. Without it: 93 against 50"
reproduce:
  command: "python3 findings/code/lost-asteroids-that-are-stars/verify.py"
  files:
    - path: findings/code/lost-asteroids-that-are-stars/rings.csv
      label: The numbers in the chart
    - path: findings/code/lost-asteroids-that-are-stars/stars.csv
      label: "2,238 objects with a probability of 0.5 or more: star, distance, brightness, probability"
    - path: findings/code/lost-asteroids-that-are-stars/RULES.md
      label: How the probabilities are made, the controls, and how to read the tables
    - path: findings/code/lost-asteroids-that-are-stars/verify.py
      label: Offline check of the numbers in this entry
    - path: findings/code/lost-asteroids-that-are-stars/groups.csv
      label: "Stars close to the objects in question, to other lost objects and to numbered asteroids"
    - path: findings/code/lost-asteroids-that-are-stars/filed_under.csv
      label: "217 named objects that were once filed under another asteroid: where it stood, how bright it was"
    - path: findings/code/lost-asteroids-that-are-stars/motion.csv
      label: Were the stars there in the year of the photograph?
    - path: findings/code/lost-asteroids-that-are-stars/classes.csv
      label: The classes behind the probabilities
    - path: findings/code/lost-asteroids-that-are-stars/observatories.csv
      label: How often each observatory measured a star
    - path: findings/code/lost-asteroids-that-are-stars/decades.csv
      label: The same per decade
    - path: findings/code/lost-asteroids-that-are-stars/magnitudes.csv
      label: Brightness of the star against the noted one
    - path: findings/code/lost-asteroids-that-are-stars/trails.csv
      label: Where the star stands on the measured trail
    - path: findings/code/lost-asteroids-that-are-stars/left_out.csv
      label: "175 objects left out: matched with known asteroids, or gone from the archive"
    - path: findings/code/lost-asteroids-that-are-stars/counts.json
      label: Totals
    - path: findings/code/lost-asteroids-that-are-stars/fetch.py
      label: Step 1, downloads the archive and the stars
    - path: findings/code/lost-asteroids-that-are-stars/search.py
      label: Step 2, probabilities, controls, tables
    - path: findings/code/lost-asteroids-that-are-stars/first.py
      label: Step 3, the asteroids under which some objects were once filed
  data_inputs: "Minor Planet Center: UnnObs.txt.gz (25,956,436 lines) and NumObs.txt.gz of 3 June 2026, the list of observatory codes and the service for designations; Gaia DR3 at the GAVO data centre; JPL Horizons; read from 29 to 31 December 2026"
credit:
  observed_by: "The observers of the asteroid observatories, archived by the IAU Minor Planet Center; stars: ESA Gaia, DPAC"
  measured_by: "Claude (Anthropic AI agent), directed by the discoverer"
  found_by: "Claude (Anthropic AI agent) for Maxime Alay-Eddine"
data:
  survey: "Observation archive of the IAU Minor Planet Center (MPCAT-OBS), asteroids without a number; Gaia DR3"
  release: "File of 3 June 2026"
  usage_rules: "Public data; acknowledge the IAU Minor Planet Center and ESA Gaia/DPAC. Tables CC BY 4.0, code MIT."
known_check:
  date: "2026-12-31"
  sources:
    - "Skydex index of 31 December: every entry that mentions lost or unnumbered asteroids"
    - "Web, arXiv and journal searches"
  result: "That such objects can be stars is known: (330) Adalberta of 1892 turned out in 1982 to be two stars (West, Madsen and Schmadel, IAU Circular 3672). Since mid-1992 the Minor Planet Center as a rule gives no designation for a single night (Marsden 1996, IAU Symposium 172, 153). A review by Jedicke et al. (2015, arXiv:1503.04272) expects many false detections among later one-night objects. Sansaturio & Arratia (2012, MNRAS 419, 3399) matched such later objects with near-Earth asteroids; as far as we can see, they did not look for stars. We found no comparison of the old designations with a star catalogue, and no list of those that are stars. The Minor Planet Circulars and NASA ADS were not searched, so single cases may have been published."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/lost-asteroids-that-are-stars/rings.csv", "x": "arcsec", "line": ["lost_times_chance", "numbered_times_chance"]}
    mode: "scatter"
    x_label: "Distance of the star from the measured place (arcsec)"
    y_label: "Stars, times the number expected by chance"
    series:
      - label: "Lost asteroids"
        style: line
        points:
          [[0.5, 21.44], [1.5, 15.5], [2.5, 9.39], [3.5, 6.15], [4.5, 4.76], [5.5, 3.48], [7.5, 2.41], [8.5, 2.33],
           [9.5, 1.71], [10.5, 1.53], [11.5, 1.6], [12.5, 1.54], [13.5, 1.36], [14.5, 1.31], [15.5, 1.34], [16.5, 1.17],
           [17.5, 1.14], [18.5, 1.07], [19.5, 1.18], [20.5, 1.01], [22.5, 0.99], [23.5, 1.03], [24.5, 1.02], [25.5, 0.94],
           [26.5, 1.07], [27.5, 1.11], [28.5, 1.03], [30.5, 1.03], [32.5, 0.97], [33.5, 1.06], [34.5, 0.99], [35.5, 1.07],
           [36.5, 1.1], [38.5, 1.1], [39.5, 1.08]]
      - label: "Numbered asteroids"
        style: line
        points:
          [[0.5, 1.92], [1.5, 1.15], [2.5, 1.18], [3.5, 0.92], [4.5, 0.9], [5.5, 0.99], [6.5, 1], [7.5, 1],
           [8.5, 0.88], [10.5, 0.94], [11.5, 1.14], [12.5, 1.07], [13.5, 0.96], [14.5, 0.92], [15.5, 1.09], [16.5, 0.97],
           [17.5, 0.99], [18.5, 0.87], [19.5, 1.01], [20.5, 1.02], [21.5, 1.09], [22.5, 1], [23.5, 0.96], [24.5, 1.06],
           [25.5, 1], [26.5, 1.01], [27.5, 0.98], [28.5, 0.99], [29.5, 0.96], [30.5, 1], [31.5, 1.07], [32.5, 1.03],
           [33.5, 1], [34.5, 1.02], [35.5, 1.05], [36.5, 1.03], [37.5, 0.97], [38.5, 1.01], [39.5, 0.89]]
---

## Plain-language summary

**Three in ten of the lost asteroids that we could test are stars.** The world's archive of asteroid positions holds thousands of objects that were seen in one night, decades ago, and never again. We compared their places with the star map of the Gaia satellite. About 2,000 of 6,718 go back to a star, and for 1,539 we can say which one. An AI agent did the analysis. No astronomer has reviewed it.

## Introduction

Asteroids give themselves away by their motion. On a photograph of an hour or less, an asteroid leaves a short trail, or it stands in two places on two pictures. Until 1992, an object that matched no known asteroid could get a provisional name even if it was seen in one night only. About 9,000 names were never matched. Some belong to real asteroids with a wrong date or place (see lost-asteroids-wrong-dates-and-places). But what are the others? One numbered asteroid, (330) Adalberta, turned out to be two stars in 1982.

## Methods

We looked for stars around the measured places, and around twelve control places near each of them, which show what chance gives. A star is *close by* if it lies within 10 arcsec (3 if it is faint; 1 arcsec is 1/3600 of a degree) and chance would put fewer than 0.01 stars of its brightness so near. For the probabilities, all measurements were sorted by three things: how surprising the star is, whether it has the noted brightness (within about two magnitudes), and how reliable such stars are at that observatory. The share that the control places don't explain is the probability that the object goes back to that star. The rules were made after a look at the data.

## Results

| Lost objects | Measurements | With a star close by | By chance |
|---|---|---|---|
| One night, since 1930 | 7,000 | 1,877 | 172 |
| Two nights, since 1930 | 1,061 | 164 | 27 |
| Three or more nights, since 1930 | 225 | 6 | 6 |
| From before 1930 | 370 | 11 | 8 |
| Found among the known asteroids | 300 | 4 | 7 |

Only objects of the first row are named. In the second row one night may be a star and the other one real.

- **Real asteroids show nothing like it.** This holds for the last row, most of which we identified ourselves, and for 12,379 positions of numbered asteroids from the same observatories and years (chart).
- **The brightness fits.** Where a magnitude was noted, 1,203 stars close by have it (62 by chance) and 93 don't (50 by chance). In Gaia's band they are 0.6 magnitudes brighter than noted (median), as expected for blue-sensitive plates.
- **The stars were there at that time.** Stars move a little. The measured places fit where the stars stood in the year of the photograph much better than where Gaia saw them in 2016.
- **The star stands on the trail.** If two positions of one night form a short trail, there are ten times more stars on it than by chance, but none too many beside it. Of 307 trails with a star at one end, 34 have another star at the other end; chance gives 4. So some 'asteroids' are two stars that look like a trail. What the other end is in most cases, we don't know.
- **It depends on the observatory.** At Cerro El Roble in Chile 38 of 56 measurements have a star close by (2 by chance), at Kiso in Japan 43 of 87 (1), at Nauchnyi in Crimea 738 of 2,290 (49), at Klet in Czechia 196 of 654 (16).
- **Some were taken for a known asteroid first.** 156 of the named objects were once filed under an asteroid that stood less than a degree away that night. In some cases the observer was probably looking for it: 112 of the stars have its brightness within one magnitude, against 83 by chance. 1965 DF, for example, was filed under (222) Lucia. The star has magnitude 15.2; Lucia, 3 arcminutes away, had 14.8.
- **Bright ones, too.** Six lost asteroids from two nights at Caussols in 1978 are stars of magnitude 7 to 9, perhaps reference stars of the measurement. 1988 RM14 is one of magnitude 6.4. The steps between its three positions are exactly those of another asteroid, 1988 RX5, two nights earlier, so they were probably copied.

## Discussion

The list can't be right in every case: about 71 of the 1,539 stars will stand there by chance, and the object was something else. The probabilities in the table say which cases are safer. "Goes back to a star" means that at least one of the images that were taken for the asteroid is a star.

This doesn't make the observers careless. With hundreds of star images to compare by eye, a star that shows on only one of two plates, or a flaw next to a star, may be taken for a moving dot. And one night isn't enough to notice.

What the others are, we can't say, and 1,355 lost objects have no position precise enough for this test. Some are real asteroids with other errors. The original plates, where they still exist, would settle single cases. The Minor Planet Center hasn't been contacted.
