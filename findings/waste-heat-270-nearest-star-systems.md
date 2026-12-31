---
id: waste-heat-270-nearest-star-systems
name: "No huge use of energy seen at 213 of the 270 nearest star systems"
short_description: "Heat of 27 °C above 1,000 million times humanity's use is excluded there. The other 57 systems aren't cleared"
claim: "Whoever uses energy gives off heat, which glows in the infrared. For all 270 systems with a star or white dwarf in the Reylé list of the 10-parsec neighborhood we worked out how much heat of 300 K could hide near the star. At 213 of them 1,000 million times humanity's use of energy (2 x 10^22 watts, 1 part in 19,000 of the Sun's light) is excluded, each at 95%. At 5 there is more warm light than allowed: four have an ordinary cause, GJ 570 isn't settled. 52 can't be judged, 17 of them because our forecast of the star's own light was too high. By the rule fixed beforehand it would have been 230. A good part could be had before: by our sum the limits on warm dust by Huang and others (2025) alone exclude as much at 151 of the 270 (3 errors) or 170 (at 95%). Red dwarfs are covered best (184 of 202 systems), systems with a brighter star worst (16 of 55). Not covered: energy that leaves as a beam, heat far from the star, and heat much colder than 200 K or hotter than 700 K."
claim_type: null-result
kind: technosignature search
uat:
- Technosignatures
- Search for extraterrestrial intelligence
- Solar neighborhood
- Infrared excess
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-31'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/waste-heat-270-nearest-star-systems/limits-by-distance.webp
  figure_caption: "Each mark is one star system. Its height is the most heat of 27 °C that could hide near the star, 95 in 100 sure. Below the dashed line 1,000 million times humanity's use is excluded, unless the mark is hollow: there the forecast of the star's own light was too high or the lists are too coarse"
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: Excluded
  value: "1,000 million times humanity's use, at 213 of 270 systems"
  dim: "heat of 27 °C (300 K) near the star, 95 in 100 sure for each system"
- label: What that is
  value: "115,000 times the sunlight that falls on Earth"
  dim: "2 x 10^22 watts, or 1 part in 19,000 of the Sun's light"
- label: Not excluded
  value: "5 systems with too much warm light"
  dim: "four have an ordinary cause, GJ 570 isn't settled"
- label: Can't be judged
  value: "52 systems"
  dim: "forecast of the star's own light too high (17), lists too coarse (34), no usable light (1)"
- label: Limit at the middle system
  value: "95 million times humanity's use"
  dim: "all 269 systems with a usable light"
- label: Systems like these elsewhere
  value: "at most about 1 in 20 hides that much"
  dim: "95 in 100 sure, counts the five as if their heat were real"
- label: Already in earlier work
  value: "151 of the 270 systems, by our sum"
  dim: "from limits on warm dust by Huang and others 2025 (3 errors), 170 at our certainty. For many red dwarfs Avenhaus and others 2012 go deeper than we do"
reproduce:
  command: python3 findings/code/waste-heat-270-nearest-star-systems/check.py
  files:
  - path: findings/code/waste-heat-270-nearest-star-systems/check.py
    label: Counts the numbers of the entry again (plain Python, no packages)
  - path: findings/code/waste-heat-270-nearest-star-systems/README.md
    label: "Method, columns, the 13 warm lights, GJ 570, and what the program doesn't count again"
  - path: findings/code/waste-heat-270-nearest-star-systems/systems.csv
    label: "270 systems at six temperatures: the limit of each"
  - path: findings/code/waste-heat-270-nearest-star-systems/lights.csv
    label: "Foretold and measured light of every star at 27 °C"
  - path: findings/code/waste-heat-270-nearest-star-systems/warm-lights.csv
    label: "The 13 lights far above the forecast, with causes"
  - path: findings/code/waste-heat-270-nearest-star-systems/huang-2025.csv
    label: "Earlier limits for the same stars, from the table of Huang and others 2025"
  - path: findings/code/waste-heat-270-nearest-star-systems/linked-telescopes.csv
    label: Nine stars measured by linked telescopes
  - path: findings/code/waste-heat-270-nearest-star-systems/planted.csv
    label: The test with made-up heat
  - path: findings/code/waste-heat-270-nearest-star-systems/red-dwarf-shares.csv
    label: "Limits as a share of the star's light, 57 red dwarfs"
  - path: findings/code/waste-heat-270-nearest-star-systems/recount.csv
    label: Limits from a second program
  - path: findings/code/waste-heat-270-nearest-star-systems/chart.py
    label: Draws the picture
  repo: null
  data_inputs: "List of C. Reylé and others (VizieR J/A+A/650/A201). AllWISE, AKARI, IRAS, 2MASS (NASA/IPAC Infrared Science Archive), Gaia"
credit:
  observed_by: "WISE (NASA, JPL-Caltech, UCLA), AKARI (JAXA, with ESA), IRAS (NASA, NIVR, SERC), 2MASS (University of Massachusetts, IPAC), Gaia (ESA). Linked telescopes: Large Binocular Telescope Interferometer, Keck. Alpha Centauri A: James Webb Space Telescope (NASA, ESA, CSA)"
  measured_by: "List of near stars: Reylé and others 2021. Linked telescopes: Ertel and others 2020, Mennesson and others 2014. Webb: Beichman and others 2025, Sanghi and others 2025. Total light of red dwarfs: Mann and others 2015. Earlier limits: Huang and others 2025 (VizieR J/A+A/698/A246)"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "AllWISE, AKARI, IRAS"
  release: "AllWISE Source Catalog. AKARI and IRAS Point Source Catalogs"
  usage_rules: "Public archive data. Our tables, text and picture: CC BY 4.0. Our programs: Apache 2.0."
known_check:
  date: '2026-12-31'
  sources:
  - "Skydex, live list of 3,870 entries (31 December 2026)"
  - "5,789 collected texts of other groups, among them the README of seti-tools by Charles C. Norton"
  - "The papers named under Who looked before"
  - "Web search, five questions"
  result: "A good part was known before. Huang and others 2025 (same list of stars, WISE) gave a limit on warm dust for each star. By our sum their table alone excludes 1,000 million times humanity's use at 151 of the 270 systems (3 errors), and at 170 at our certainty. Avenhaus and others 2012 go deeper than we do for many red dwarfs. Rhys Sullivan gave limits for 212 planet hosts, some of them within 10 parsecs (https://skydex.org/hz-hosts-300k-hephaistos-f). We found no earlier table that says in watts how much heat could hide at each of the nearest systems. We didn't ask NASA ADS."
reported_to: "not yet"
---

## Plain-language summary

**At 213 of the 270 nearest star systems we can exclude that somebody uses 1,000 million times as much energy as humanity, if it ends as heat of about 27 °C near the star** (95 in 100 sure for each). Used energy ends as heat, and heat glows in the infrared, so the star would look too bright there. We compared what three space telescopes measured from 1983 to 2010 with the light each star should give by itself.

**That is still a huge amount:** 115,000 times all the sunlight that falls on Earth. At a growth of 2 in 100 a year we would get there in about 1,050 years. Neighbors like us would go unseen.

**A good part of this could be had before.** [Huang and others (2025)](https://arxiv.org/abs/2505.07602) looked for warm dust at the same stars. By our sum their table alone excludes as much at 151 of the 270 systems (at their mark of 3 errors), and at 170 with our certainty. What we add is a number in watts for each of the nearest systems, whatever its stars. We found no earlier table like it.

**The other 57 systems aren't cleared.** Five have more warm light than we allow: four for an ordinary reason, GJ 570 isn't settled. 52 can't be judged.

AI agents of one model made and checked this. No astronomer has checked it.

## What we found

| Heat of 27 °C, in times humanity's use | Excluded | Too much warm light | Can't be judged: forecast too high | Can't be judged: lists too coarse, or no light |
|---|--:|--:|--:|--:|
| 100 million | 81 | 5 | 1 | 183 |
| **1,000 million** | **213** | **5** | **17** | **35** |
| 10,000 million | 236 | 0 | 24 | 10 |

At the middle system the limit is 95 million times. 1,000 million times is excluded at 221 systems for heat of -73 °C and at 148 for 427 °C.

**Red dwarfs are covered best, stars like the Sun worst,** because a bright star drowns a faint glow.

| Brightest star of the system | Excluded at 1,000 million | So at most 1 system in |
|---|--:|--:|
| Type A to K (the Sun is a G star) | 16 of 55 | 2 |
| Warmer red dwarf | 80 of 93 | 16 |
| Cooler red dwarf | 104 of 109 | 21 |
| White dwarf | 13 of 13 | 4 |
| All | 213 of 270 | 20 |

*Last column: how many such systems can hide that much, 95 in 100 sure. The five count as real heat, the 52 are left out.*

**Ten near stars have a second limit,** not in these counts. Two linked telescopes can cancel a star's light. From such searches for dust we get 62 million times our use for 61 Cygni A, 67 for Tau Ceti and 82 to 675 for seven more (list in the README). At Alpha Centauri A the Webb telescope would have clearly seen dust that glows as much as 24 million times our use. Brightness alone allows 2,800 million.

## How sure is it?

- **Made-up heat,** added to the numbers of 2,004 systems farther away: in 17 of 18 cases our limit lay above it for at least 97 of 100 stars. The last case has only 14 stars and gave 93.
- **A mistake in our forecast, found after the result was open.** For 27 systems the star's own light was foretold too high, for example because a close partner was counted twice. That makes a limit look too good, so we took all 27 out. By the rule fixed beforehand it would be 230 systems, not 213.
- **Counted again.** A second program with its own forecast excludes the same 213.
- **Thirteen lights in 12 systems are much warmer than foretold,** all for an ordinary reason. WISE's list splits six stars into two entries, and we had added both. Five run together with another star, one is the glare of a neighbor, and for one pair we had foretold only half the light. This changed no count: four of the systems stay under "too much warm light".
- **GJ 570 stays open.** To WISE this orange star, 19 light-years away, is 1.24 times as bright as foretold. AKARI and IRAS don't see that, but WISE and AKARI find the two red dwarfs beside it too bright.

**What we can't see:** energy sent away as a beam, stored, or given off as heat far from the star, heat below -73 or above 427 °C, and heat that all stars of a kind share. We assume that it glows like a black body, alike in all directions. Dust counts as heat here. It makes a limit weaker, never better.

## Who looked before

**The same stars, looking for dust.** Huang and others found none at any star. For the middle one of 185 single stars their table allows about 250 million times humanity's use, or 140 million at our certainty. Ours is 77 million. [Avenhaus and others (2012)](https://arxiv.org/abs/1209.0678) looked at the red dwarfs. **For many of them their limits go deeper than ours:** by our sum typically 1 part in 4,400 to 5,200 of the star's light at 27 °C, ours 1 in 2,500. [Rhys Sullivan](https://skydex.org/hz-hosts-300k-hephaistos-f) gave limits at 27 °C for 212 stars with planets, a few of them among ours.

**Many stars farther away:** [Carrigan 2009](https://arxiv.org/abs/0811.2376), [Suazo and others 2024](https://arxiv.org/abs/2405.02927), and in December 2026 [Ricardo Pinho](https://skydex.org/dyson-100pc-gaia-allwise-2026), [Troy](https://skydex.org/wise-swarm-excess-limits-206k-nearby-stars) and [James Jewiss](https://doi.org/10.5281/zenodo.25058998).

Made with AI agents. No journal has reviewed it.
