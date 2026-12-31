---
id: asteroid-trails-in-old-sky-surveys
name: "106,847 asteroids found on sky photographs that are older than any known observation of them"
batch_count: 106847
short_description: "A star list made from the sky surveys of 1949 to 2002 holds the trails of 135,909 asteroids"
claim: "The SuperCOSMOS archive lists 1.9 billion stars and galaxies from the photographic sky surveys of 1949 to 2002. On 3,478 of these photographs, 231,285 times an object or a row of objects that no other photograph shows lies on the computed trail of a known asteroid; about 560 of these by chance. They show 135,909 asteroids. For 106,847 of them the oldest photograph is older than any known observation, for half of these by more than 11.7 years, for 8,562 by 40 years or more. Six photographs that stand in the archive as red ones of the first Palomar survey are the blue ones."
claim_type: precovery
kind: asteroids on photographic plates
uat:
  - Asteroids
  - Sky surveys
  - Astronomy databases
  - Photographic astrometry
  - Astrometry
moving: false
discoverer: "Maxime Alay-Eddine (@tarraschk)"
discovered_date: "2026-12-31"
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/asteroid-trails-in-old-sky-surveys/trails.webp
  figure_caption: "Eight of them. Left: on the old photograph, with marks at both ends of the computed trail. Right: the same place on another date."
identifiers:
  - "135,909 asteroids, packed in sightings_1.txt to sightings_6.txt; the oldest ones in early_1.csv to early_4.csv"
summary_rows:
  - label: Trails found
    value: "231,285"
    dim: "of 135,909 asteroids on 3,478 photographs, 19 November 1949 to 17 March 2002"
  - label: By chance
    value: "about 560"
    dim: "that many turn up beside the right tracks, with the same rules on the same photographs"
  - label: Before any known observation
    value: "106,847 asteroids"
    dim: "62,125 of them by at least 10 years, 25,498 by 20, 8,562 by 40; about 440 trails in this group are chance"
  - label: Measured before by others
    value: "15,206 trails"
    dim: "7 in 100; the rest isn't in the archive of the Minor Planet Center"
  - label: Light on another scan
    value: "92 in 100"
    dim: "of 2,764 trails drawn at random, where the Digitized Sky Survey used the same photograph; 8 in 100 of 233 where it used another"
  - label: Photographs mixed up
    value: "6"
    dim: "blue ones of the first Palomar survey stand in the archive as red"
reproduce:
  command: "python3 findings/code/asteroid-trails-in-old-sky-surveys/verify.py"
  files:
    - path: findings/code/asteroid-trails-in-old-sky-surveys/coding.py
      label: "Unpacks the sightings: python3 coding.py > sightings.csv"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/RULES.md
      label: "Rules, controls, meaning of every table"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/plates.csv
      label: "The photographs, with the measured middle of the exposure"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/verify.py
      label: "Offline check of the numbers; with \"online 25\" it asks JPL and GAVO"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/sightings_1.txt
      label: "All sightings, packed, part 1 of 6"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/sightings_2.txt
      label: "All sightings, packed, part 2 of 6"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/sightings_3.txt
      label: "All sightings, packed, part 3 of 6"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/sightings_4.txt
      label: "All sightings, packed, part 4 of 6"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/sightings_5.txt
      label: "All sightings, packed, part 5 of 6"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/sightings_6.txt
      label: "All sightings, packed, part 6 of 6"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/early_1.csv
      label: "Asteroids photographed at least 25 years before their first known observation, part 1 of 4"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/early_2.csv
      label: "Asteroids photographed at least 25 years before their first known observation, part 2 of 4"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/early_3.csv
      label: "Asteroids photographed at least 25 years before their first known observation, part 3 of 4"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/early_4.csv
      label: "Asteroids photographed at least 25 years before their first known observation, part 4 of 4"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/unnumbered.csv
      label: "Asteroids without a number"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/controls.csv
      label: "Found and by chance, for each survey and magnitude"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/pixels.csv
      label: "Light along 3,000 of the trails on another scan"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/counts.json
      label: "Totals"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/other_times.csv
      label: "Ten photographs with a new day or time"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/late.csv
      label: "Photographs whose listed middle is more than 10 minutes off"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/blue.csv
      label: "First Palomar survey: does the grain agree with the red or the blue photograph?"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/fetch.py
      label: "Step 1, downloads"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/search.py
      label: "Step 2, the asteroids and the objects around them"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/rules.py
      label: "The rules"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/tables.py
      label: "Step 3, the tables"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/pixels.py
      label: "Step 4, the test on another scan"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/others.py
      label: "Comparison with positions by others"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/blue.py
      label: "Red or blue photograph? By the grain of the pictures"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/orbits.py
      label: "Where every asteroid stood"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/near.c
      label: "Fast calculation of the orbits"
    - path: findings/code/asteroid-trails-in-old-sky-surveys/integrate.c
      label: "Exact calculation of the orbits"
  data_inputs: "SuperCOSMOS Science Archive, table Source, at the GAVO data centre; JPL Small-Body Database and Horizons; Minor Planet Center: MPCAT-OBS of June 2026, MPCORB; lists of the photographs by Owen Colegrove, Donal Hill and Thomas Coffy; read from 29 to 31 December 2026"
credit:
  observed_by: "Palomar Observatory (first and second sky survey), UK Schmidt Telescope Unit, European Southern Observatory; scanned and measured by SuperCOSMOS, Wide Field Astronomy Unit, Royal Observatory Edinburgh"
  measured_by: "Claude (Anthropic AI agent), directed by the discoverer"
  found_by: "Claude (Anthropic AI agent) for Maxime Alay-Eddine"
data:
  survey: "SuperCOSMOS Science Archive"
  release: "table Source as mirrored by GAVO (supercosmos.sources), read on 31 December 2026"
  usage_rules: "Public data; acknowledge the Wide Field Astronomy Unit, Edinburgh. Pictures: Digitized Sky Survey, © 1993 to 2000 by the California Institute of Technology, the Anglo-Australian Observatory Board and AURA. Tables CC BY 4.0, code MIT."
known_check:
  date: "2027-01-01"
  sources:
    - "Skydex index of 1 January 2027: every entry that mentions asteroids, SuperCOSMOS or sky-survey photographs"
    - "Web, arXiv and journal searches"
    - "Archive of the Minor Planet Center: positions of the same asteroids within 75 minutes of each photograph"
  result: "People have looked for single asteroids on these photographs since the 1990s, mostly for dangerous ones: McNaught et al. (1995, ASP Conf. 84, 170) on plates of the UK Schmidt, DANEOPS and ANEOPP (Boattini et al. 2001, A&A 375, 293) on the Digitized Sky Survey, film copies and plates, and many others since. 15,206 of our trails had been measured that way. Nearest to this entry is work in Ukraine: asteroids picked out of the object lists of another digitized sky survey, FON, of 1981 to 1989: 2,162 of them (Shatokhina et al. 2018, Kinem. Phys. Cel. Bodies 34, 270) and more than 4,500 asteroids and comets (Shatokhina 2018, Odessa Astron. Publ. 31, 235). Solano et al. (2022, MNRAS 515, 1380) looked for vanished stars among 298,165 objects that only the red photographs of the first Palomar survey show, and recognised 189 of them as known asteroids. We found no search for all asteroids in a catalogue made from the surveys used here. Nor did we find a note that the archive holds blue photographs among the red ones. On Skydex, Colegrove found 102 asteroids among the 'stars' of the AC 2000.2 catalogue (31 December 2026). NASA ADS was not searched."
reported_to: "not yet"
---

## Plain-language summary

**More than 100,000 asteroids were photographed years before anyone noticed them, and their traces are still listed as stars.** From 1949 to 2002, large telescopes photographed the whole sky several times. A machine in Edinburgh later turned the photographs into a list of 1.9 billion stars and galaxies. But an asteroid moves during the long exposure and leaves a short trail, and the machine often broke it into pieces and listed them as stars. We computed where 911,000 asteroids stood on each photograph and found 231,285 trails. An AI agent did the analysis. No astronomer has reviewed it.

## Introduction

Most asteroids were discovered after 1995. Where they were before, only old photographs can tell. For 30 years people have searched them for one asteroid at a time, mostly for dangerous ones. We asked the finished star list instead, for all asteroids at once.

## Methods

A star stands on every photograph of its place, an asteroid on one only. So we took the objects that the archive knows from a single photograph, and looked which of them lie on the path of an asteroid, less than 1 arcsec (1/3600 of a degree) beside it, at a place that it passed during the exposure. A trail counts if there are several such objects, or one with the brightness of the asteroid. The same rules on four parallel tracks, 7 and 10 arcsec beside the right one, show what chance gives.

## Results

| Telescope | Years | Photographs | Trails | By chance | Before any known observation |
|---|---|--:|--:|--:|--:|
| Palomar, first survey | 1949 to 1957 | 464 | 21,945 | 33 | 17,066 |
| Siding Spring | 1974 to 2002 | 1,533 | 106,358 | 255 | 74,050 |
| ESO, La Silla | 1979 to 1990 | 226 | 6,451 | 51 | 4,522 |
| Palomar, second survey | 1985 to 2000 | 1,255 | 96,531 | 220 | 57,590 |
| **All** | 1949 to 2002 | **3,478** | **231,285** | **559** | **153,228** |

- **Old and new.** The record is (466530), photographed on 15 September 1952, 58 years before its first known observation.
- **Two targets of space probes.** (11351) Leucus, which NASA's Lucy is to pass in April 2028, is on photographs of 19 November 1949 and 9 January 1953; before, it was known from 1982 on. (59980) Moza, a target of the Emirates' MBR Explorer, was caught on 8 August 1951 instead of 1983.
- **The objects lie on the paths, not near them.** Less than 1 arcsec beside the paths there are 546,000 objects from a single photograph, but from 2 arcsec on only about 4,700 in each strip of that width.
- **Another scan shows the trails, too.** The Digitized Sky Survey was made by another institute, mostly from the same photographs. There, 92 in 100 of 2,764 trails drawn at random from the inner part of the photographs show light. Where it used another photograph of the field, it is 8 in 100 of 233, little more than on lines beside the trails (6). Of 600 trails from 1949 to 1957, 95 in 100 show light.
- **Others measured the same.** For 15,206 of the trails the Minor Planet Center has positions from the same exposure, mostly measured by hand on digital scans. Half of them lie within 0.4 arcsec of the same paths. Their times agree with ours to 0.6 minutes on half of the photographs.
- **Exact times.** Together, the asteroids of a photograph tell when it was taken. With at least 40 objects, the middle of the exposure agrees with the corrected lists to 0.7 minutes on half of the photographs, to 2.3 on 9 of 10. But on 39 photographs, not counting those exposed longer than listed, the list is more than 10 minutes off, on seven by an hour. In the pictures, the trails confirm the new time on all 36 that could be checked. Ten more had a wrong day or no time.
- **Six red photographs are blue.** For the fields 316, 500, 795, 1079, 1149 and 1517 of the first Palomar survey the archive used the short blue exposure in place of the red one. The grain of the pictures shows it, and on the first four the asteroids, too: they stand where they were during the blue exposure.

## Discussion

**What it is good for.** Whoever looks for vanished stars, or for flashes on old photographs, looks among the objects that only one photograph shows: 474,604 of those are pieces of asteroid trails. And orbits get older sightings; that matters most for the 138 of these asteroids that have no number yet. But only the 59,886 whole trails, which the archive has in one piece, are positions at a known time, the middle of the exposure (to 0.3 arcsec along the path for half of them, 0.8 for 9 in 10). For the others, the picture has to be measured.

**What is missing.** On 3,098 of the 6,576 photographs we found too few asteroids to tell the time, and left them out. Near-Earth asteroids and comets weren't searched.

**What could be wrong.** An older observation may exist that neither JPL nor the Minor Planet Center uses. In the live database of the Minor Planet Center we found none for 770 asteroids drawn at random.
