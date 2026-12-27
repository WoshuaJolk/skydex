---
id: gas-without-stars-fast-list-60-dwarf-galaxies
name: "No sure gas cloud without stars at 67 places of FAST's second list. One entry in six seems to come from a known galaxy. 60 dwarf galaxies in no list we asked"
short_description: "Hydrogen signals near us with no known galaxy: 52 of 67 places show a faint one, and none is a sure cloud without stars."
claim: "Of the near, narrow hydrogen signals in FASHI DR2 that no galaxy catalog explains, we judged 67 places on Legacy Survey pictures: 52 show a small faint galaxy, 8 are empty for two blind readers, 7 can't be decided. Six of the 8 lie beside a big galaxy, the other 2 have no sure radio signal, so none is a candidate for a cloud without stars. We had predicted at least two. Fewer than about 1 in 3 of the lonely places can be such clouds (95 percent, one-sided); a galaxy with fewer than about 450,000 suns of stars would mostly escape us. Brian McCallion had set out before us to look for dark galaxies in the same list (plan of 6 October 2026, no result found yet). About one in six of all 156,411 entries of FASHI DR2 seems to come from its search at known galaxies. These entries carry an integration area of exactly 3.5 by 3.5 arcminutes and no flag. Wentao Li had shown before that 14,585 entries stand on a galaxy, and 97 percent of these have this area. 60 dwarf galaxies with hydrogen stand in none of the galaxy lists we asked on 27 December 2026; at least two of them probably have a name we missed."
claim_type: null-result
kind: search-for-hydrogen-clouds-without-stars
hunt: hi-dark-galaxies
uat:
- Neutral hydrogen clouds
- Dwarf galaxies
- Low surface brightness galaxies
- Dark matter halos
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-27'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/gas-without-stars-fast-list-60-dwarf-galaxies/dwarfs.webp
  figure_caption: "The 60 dwarf galaxies that stand in none of the lists we asked, brightest first, numbered as in the table. Each picture is one arcminute wide, north is up. Number 41 lies at the edge of the survey. Pictures: Legacy Surveys / D. Lang (Perimeter Institute)."
summary_rows:
- label: Places judged
  value: "67"
  dim: "52 show a faint galaxy, 8 empty, 7 undecided"
- label: Candidates for a cloud without stars
  value: "0"
  dim: "we had predicted at least 2"
- label: How faint a galaxy we would see
  value: "about 450,000 suns of stars"
  dim: "half of the invented dwarfs were found at this mass"
- label: Entries that seem to be found at known galaxies
  value: "about 26,000 of 156,411"
  dim: "integration area exactly 3.5 by 3.5 arcminutes, and a galaxy at the listed place"
- label: Dwarf galaxies in no list we asked
  value: "60"
  dim: "at least 2 of them probably have a name"
reproduce:
  command: python3 findings/code/gas-without-stars-fast-list-60-dwarf-galaxies/numbers.py
  files:
  - path: findings/code/gas-without-stars-fast-list-60-dwarf-galaxies/numbers.py
    label: Counts the numbers of this page again from the tables
  - path: findings/code/gas-without-stars-fast-list-60-dwarf-galaxies/dwarfs.csv
    label: "The 60 dwarf galaxies: place, brightness, gas, distance, stars, why gas and galaxy belong together"
  - path: findings/code/gas-without-stars-fast-list-60-dwarf-galaxies/fields.csv
    label: All 82 places with both readers' answers
  - path: findings/code/gas-without-stars-fast-list-60-dwarf-galaxies/known.csv
    label: 25 more dwarf galaxies at such signals that others had listed before, with the list
  - path: findings/code/gas-without-stars-fast-list-60-dwarf-galaxies/guided.py
    label: Counts the entries found at known galaxies in the whole of FASHI DR2 (needs the public tables)
  - path: findings/code/gas-without-stars-fast-list-60-dwarf-galaxies/load.py
    label: Makes the pictures for the readers
  - path: findings/code/gas-without-stars-fast-list-60-dwarf-galaxies/README.md
    label: Columns, the other tables, what is not recalculated
  repo: null
  data_inputs: "FASHI DR2 (arXiv 2606.31539), pictures of the DESI Legacy Imaging Surveys (release 11), HECATE (VizieR J/MNRAS/506/1896), spectra of DESI and SDSS through NOIRLab's SPARCL, Wentao Li's list of entries near a galaxy (Skydex)"
credit:
  observed_by: "FAST radio telescope, FASHI survey (Zhang et al. 2026). Pictures: DESI Legacy Imaging Surveys (Legacy Surveys / D. Lang, Perimeter Institute). Speeds of the light: DESI"
  measured_by: "Hydrogen signals: the FASHI team. Speeds of the light: DESI"
  found_by: "The gas: the FASHI team. Entries that stand on a galaxy: Wentao Li (@VictorLiwentao). The area of 3.5 by 3.5 arcminutes as a sign, the dwarf galaxies in the pictures and the counts: @emrgnt-cmplxty"
data:
  survey: "FASHI; DESI Legacy Imaging Surveys; DESI; ALFALFA"
  release: "FASHI DR2; Legacy Surveys DR11; DESI DR1; ALFALFA of 2018, 2011 and the compact clouds of 2013"
  usage_rules: "Public data, with credit to the surveys. Tables are our own (CC BY 4.0)."
known_check:
  date: '2026-12-27'
  sources:
  - "HyperLEDA (its copy of 2003 at VizieR), Siena Galaxy Atlas 2020, SMUDGes, HECATE, the 50 Mpc galaxy catalog, the Local Volume database"
  - "ALFALFA: the final list of 2018 and its table with SDSS"
  - "NED, within 45 arcseconds"
  - "Papers with nearby dwarf galaxies: arXiv 2210.11070, 2312.04930, 2404.07636, 2411.15603, 2501.07912, 2509.12828; lists of places without a galaxy: 2604.09082, 2604.14699"
  - "Skydex: every text file, state of 27 December 2026, 21:34 UTC"
  - "Zenodo: the works about this radio list, by Brian McCallion (10.5281/zenodo.23173038), Paul Barbaste (10.5281/zenodo.24118368) and David Jiménez Alba (10.5281/zenodo.25465403)"
  result: "None of the 60 is listed as a nearby dwarf galaxy there. The same search recognized 42 of 45 dwarfs that do have a name, so at least two of the 60 probably have one, too. SIMBAD was out of service, and HyperLEDA's present version is closed to programs, so neither was asked. 25 of the 60 are among the 3,098 radio signals of McCallion's plan, without a word about a galaxy. The gas of all 60 is the FASHI team's detection, and DESI had measured the light of 20."
reported_to: "not yet"
---

## Plain-language summary

Theory says that small clumps of dark matter can hold hydrogen gas without ever making a star. Two good cases are known near us, [Cloud-9](https://arxiv.org/abs/2508.20157) and [J1351+0039](https://arxiv.org/abs/2612.06403). **We looked for more and found none that passes our checks. We had predicted at least two.**

We looked at pictures of 67 places where the radio telescope FAST in China lists a signal (list FASHI DR2) and no catalog has a galaxy. 52 of them do show a small, faint one. Eight looked empty to two readers: six lie beside a big galaxy that may have lost the gas, and for the other two the signal isn't sure.

**What "none" covers:** places 10 to 75 million light-years away, narrow signals (15 to 45 km/s) with at most 30 million suns of gas, from 12 degrees south to 62 degrees north of the sky's equator. Galaxies with fewer than about 450,000 suns of stars would mostly escape us.

**Others were here before us.** [Brian McCallion](https://doi.org/10.5281/zenodo.23173038) set out on 6 October 2026 to look for dark galaxies in this same radio list. We found no result of it yet. [Wentao Li](https://skydex.org/fashi-alfalfa-position-dependence#followup-wallaby-offset-test) showed on 24 December 2026 which entries of the list stand on a galaxy.

Two more results: about one entry in six of FAST's list seems to come from a known galaxy, without a mark. And 60 dwarf galaxies with gas stand in none of the galaxy lists we asked on 27 December 2026. At least two of them probably have a name we missed.

## 1. No sure cloud without stars

![Left an empty place beside NGC 4242, right a place with a faint blue dwarf galaxy](findings/assets/gas-without-stars-fast-list-60-dwarf-galaxies/empty-and-not.webp)

*Left: FASHI J122016.82+461953.7. Right: dwarf galaxy number 32. The circle is what the radio telescope sees at once, 2.9 arcminutes. Pictures: Legacy Surveys / D. Lang (Perimeter Institute).*

| Places | All | Alone in space |
|---|--:|--:|
| A galaxy is there | 52 | 36 |
| Empty for both readers | 8 | **2** |
| Can't decide | 7 | 4 |
| No picture | 4 | 3 |

"Alone" means: no bright galaxy at that speed within 200 kiloparsecs (650,000 light-years), no stronger gas within 15 arcminutes.

- **The two lonely empty places.** The signal of FASHI J135541.45+061516.8 is 17 times the noise. But the older survey ALFALFA should have seen it at 14 times its own noise, and none of its three lists has it. FASHI J133348.50+330754.7 has only 8 times the noise; we had asked for 10.
- **The six beside big galaxies** can't be judged with this telescope: the big galaxy may have lost the gas. The two strongest, FASHI J122016.82+461953.7 and J122007.19+462404.9, lie 4.5 arcminutes apart beside NGC 4242 at almost the same speed and are probably one cloud.
- **The limit.** Of 42 lonely places with a picture, 6 are empty or undecided, and a chance galaxy may hide one or two more. Even if all were clouds without a visible galaxy, it would be fewer than about 1 in 3 (95 percent, one-sided).

**Left out:** places within 40 arcminutes of a big galaxy at the same speed, and gas slower than 300 km/s relative to our galaxy, where the Milky Way has clouds of its own.

## 2. Entries of FASHI DR2 that were found at known galaxies

The FASHI team searched blindly, and also at galaxies that the surveys DESI and SDSS had measured. [Their paper](https://arxiv.org/abs/2606.31539) says openly that the list doesn't tell which entries came which way, and plans a mark for the next list (sections 4.3 and 6.6). [Brian McCallion](https://doi.org/10.5281/zenodo.23173038) warned of it on 6 October 2026, too. This matters only in a search for gas without a galaxy, because an entry of the second kind always has one.

**One sign was known before us.** [Wentao Li](https://skydex.org/fashi-alfalfa-position-dependence#followup-wallaby-offset-test) showed on 24 December 2026 that 14,585 entries stand within 1 arcsecond of a DESI or SDSS galaxy. No scan with this telescope can point that well: its makers give an accuracy of about 15 arcseconds. Li added that such a match alone can't tell how an entry was found. [Haden Wasserbaech](https://skydex.org/fashi-alfalfa-position-dependence#followup-offset-changes-with-declination) already leaves these entries out.

**We found a second sign, in the list itself:** the patch of sky over which the gas was added up (columns ell_maj, ell_min) is exactly 3.5 by 3.5 arcminutes. 29,490 of the 156,411 entries have it. Only 3,264 have 3.4 and 2,990 have 3.6. So about 26,000 entries, one in six, seem to have been found at a known galaxy. Three things say so:

- **It fits Li's sign.** Of Li's 14,585 entries 97 percent have this area, of all others 11 percent.
- **It stands on the galaxies of another catalog, too.** Where a galaxy of the catalog HECATE lies within 3 arcminutes, it is within 2 arcseconds for 59 in 100 of the entries with this area, and for fewer than 1 in 100 of the others.
- **It is missing where the surveys are blind,** near the band of the Milky Way. DESI and SDSS have hardly any galaxies there:

| Distance from the band of the Milky Way | 0 to 10° | 10 to 20° | 20 to 30° | 30 to 45° | over 45° |
|---|--:|--:|--:|--:|--:|
| Share with 3.5 by 3.5, percent | 2.4 | 2.8 | 12.5 | 22.3 | 24.8 |
| Share with 3.4 by 3.4, percent | 2.6 | 2.5 | 2.1 | 1.9 | 2.0 |

**A single entry** with this area may still be an ordinary one: about 3,000 of those should have it, too. So look at its place as well. A galaxy within 2 arcseconds is the other sign.

Eleven of our first 82 places have both signs and could never have been empty. We noticed it only after the readings and count them out. All eleven had been read as "galaxy". Of the other 71, 67 have a picture.

## 3. 60 dwarf galaxies in none of the lists we asked

They come from the 82 places and from 23 others, where a galaxy at the speed of the gas had been measured before. The table is at the end.

**The lists,** asked on 27 December 2026: HyperLEDA (a copy of 2003), Siena Galaxy Atlas, SMUDGes, HECATE, the 50 Mpc galaxy catalog, the Local Volume database, two ALFALFA lists, NED, six newer papers, all tables of Skydex and the works about this radio list at Zenodo. Automatic surveys of the sky do have a row for each of these spots, as they do for a billion others, and 20 have a measured speed at DESI. But nobody we found names them as nearby dwarf galaxies. ALFALFA's final list doesn't have the gas of any of them.

**Is that search good enough?** Of 45 dwarfs with a name it recognized 42. So at least two of our 60 probably have a name we missed. That is an estimate, and nobody can say yet which ones. SIMBAD was out of service, and HyperLEDA's present version is closed to programs. Teams that work with DESI have counted [467,214 dwarf galaxies](https://arxiv.org/abs/2606.02699), most of them far away. Some of our 20 with a speed may be among those; we found no list that names them.

**Does the gas belong to the galaxy in the picture?** FAST sees 2.9 arcminutes at once, so the place alone is no proof.

| Link | Dwarfs | Why, and how sure |
|---|--:|---|
| speed | 20 | DESI measured the galaxy's own light, and its speed agrees with the gas within 30 km/s. This is the strongest link. But for 8 of the 20 the gas was probably looked for at this very galaxy and speed, so there the agreement is no separate check. |
| place | 9 | The radio list gives the galaxy's own place, so its makers already knew it as the partner. We found no reliable public speed of its light. |
| probable | 31 | The only fitting galaxy that a reader saw in the circle, without a speed. 29 lie within 45 arcseconds of the middle; by chance it would be about one in four. |

So only for 12 of the 60 does a separately measured speed tie gas and galaxy together.

**Weak signals:** 22 of the 60 have less than 10 times the noise, the weakest 4.6 times (`radio_signal` in `dwarfs.csv`). **Number 57** isn't sure: DESI gives two different far distances for it, and its spectrum is too weak to tell.

## How we did it

An AI reader without names or places looked at pictures in three colors. All empty and unsure places went to a second reader, among new test pictures. Plan and marks were fixed before the first picture was loaded.

| Test | Mark set before | Outcome |
|---|---|---|
| Known dwarfs, first reader | at least 18 of 20 | Passed: 20 |
| Cloud-9 and J1351+0039 | both empty | Passed |
| Random sky, first reader | a "galaxy" in at most a third | Passed: 2 of 15 |
| Known dwarfs, second reader | at least 9 in 10 | Passed: 15 of 15 |
| Dwarfs with a name, found in the lists | at least 11 in 12 | Passed: 42 of 45. Without NED 32, without NED and the lists built on HyperLEDA 24 |
| Candidates for a cloud without stars | at least two (our prediction) | **Missed:** none |
| Eight places that Nazarova and others had found empty, first reader | none | 6 empty, 2 undecided |
| Random sky, second and third reader | none | a "galaxy" in 4 of 9 and 6 of 24 |
| Invented round dwarfs, half their light within 500 parsecs | none | half were found at 450,000 suns of stars (350,000 to 630,000) |
| The 60 dwarfs, third reader without names | added later | all seen again within 15 arcseconds |

## What was known before

**The same radio list, before us:**

- **[Brian McCallion](https://doi.org/10.5281/zenodo.23173038) set out before us to look for dark galaxies in this same radio list.** The plan is dated 6 October 2026. It keeps 3,098 signals, 14 of them as the best candidates, chosen without looking at any picture. We found no result of it yet. Of our 60 dwarfs 25 are among the 3,098, and of our 82 places 39, as radio signals without a word about a galaxy. One of the 82 is among the 14 as well. McCallion means to judge these blind, so we don't say here which one. `fields.csv` says what we saw there.
- **[Wentao Li](https://skydex.org/fashi-alfalfa-position-dependence#followup-wallaby-offset-test)** showed before us which entries stand on a galaxy (section 2). Li also found [9,127 other entries](https://skydex.org/fashi-alfalfa-position-dependence) at exactly the place of a signal in ALFALFA's list. Only 81 of these have the area of 3.5 by 3.5. **[Haden Wasserbaech](https://skydex.org/fashi-alfalfa-position-dependence#followup-offset-changes-with-declination)** already leaves out both groups. We found nobody who had used the area as a sign (27 December 2026).
- **[Paul Barbaste](https://doi.org/10.5281/zenodo.24118368)** looked for galaxies at 12,284 signals of the list near the band of the Milky Way and names 6,910 (10 November 2026). [465 of them](https://skydex.org/fashi-zoa-465-galaxies) are on Skydex. None of our 60 is among them. One of our four places without a picture was looked at: no galaxy was found.
- **[David Jiménez Alba](https://doi.org/10.5281/zenodo.25465403)** compared the list with pictures of the space telescope Euclid (20 December 2026, also [on Skydex](https://skydex.org/euclid-dr1-fashi-dr2-narrow-hi-lsb-udg-catalog)). None of our places is among the objects there.
- One of our 82 places, FASHI J122412.11-081516.3, belongs to [an entry by @SinatrasC](https://skydex.org/fashi-dr2-lsdr10-hi-udgs-and-dark-halos). It isn't among the 60.

**FAST's first list:** [Nazarova and others 2026](https://arxiv.org/abs/2604.09082) looked at it the same way. Their places are not in ours. [Monaci and others 2026](https://arxiv.org/abs/2604.14699) list 70 candidates from it. [Ruturaj Bhosale](https://skydex.org/fashi-dr1-dark-galaxy-candidates-dr2-audit) finds only 10 of 68 of these again in the second list. The table there already notes a galaxy at our number 24 and a faint possible one at number 51.

## What speaks against it

- An empty picture doesn't prove a cloud without stars. And one to three of the 52 galaxies probably stand there by chance and may hide an empty place.
- FAST's beam is almost 3 arcminutes wide. Where there is more than one galaxy in it, the gas may belong to another one.
- All readers are AI agents of the same kind and may share blind spots. The first and the third saw the name of our working folder, which hints at the subject. No astronomer has checked this.
- We asked Zenodo with eleven questions. Another work under other words could still be missing.

## What would settle it

A sharper radio map of the pair beside NGC 4242, a longer look at the two lonely places, SIMBAD for the names of the 60, and spectra of the 31 probable partners.

## The 60 dwarf galaxies

Places in degrees (J2000). g: brightness in green light, smaller is brighter, dust in our galaxy not taken out. Log gas: mass of hydrogen as a power of ten, 7 means 10 million suns. One Mpc is 3.26 million light-years. The distances come from the speed of the gas alone and can be wrong by a third for the nearest ones.

| Nr | RA | Dec | g, mag | Gas speed, km/s | Distance, Mpc | log gas, suns | Link |
|--:|--:|--:|--:|--:|--:|--:|---|
| 1 | 75.4233 | +6.3459 | 17.0 | 747 | 11 | 7.4 | probable |
| 2 | 248.4869 | +3.5942 | 17.3 | 1452 | 20 | 7.3 | probable |
| 3 | 187.7757 | -12.2705 | 17.3 | 1082 | 11 | 7.1 | probable |
| 4 | 44.8719 | -2.1253 | 17.6 | 1434 | 17 | 7.4 | speed |
| 5 | 188.4555 | -7.9096 | 17.6 | 1035 | 10 | 7.2 | probable |
| 6 | 69.9418 | +6.1732 | 17.6 | 767 | 11 | 7.3 | probable |
| 7 | 358.9013 | +22.2234 | 17.6 | 384 | 7 | 6.6 | probable |
| 8 | 168.9041 | +52.0908 | 17.6 | 856 | 17 | 7.5 | probable |
| 9 | 257.6774 | +55.8953 | 17.8 | 1171 | 20 | 7.4 | place |
| 10 | 223.1873 | -6.4406 | 17.8 | 855 | 9 | 7.0 | speed |
| 11 | 35.9639 | -2.0900 | 17.8 | 1454 | 17 | 6.9 | speed |
| 12 | 197.4200 | -9.9576 | 17.9 | 1189 | 12 | 7.2 | probable |
| 13 | 184.8676 | +35.9610 | 17.9 | 947 | 19 | 7.3 | speed |
| 14 | 19.8691 | +10.6433 | 18.1 | 605 | 9 | 6.7 | probable |
| 15 | 186.8766 | +6.6724 | 18.1 | 934 | 9 | 6.5 | place |
| 16 | 167.3485 | +60.0872 | 18.2 | 832 | 14 | 7.2 | probable |
| 17 | 154.2729 | +4.4027 | 18.2 | 1344 | 22 | 7.1 | speed |
| 18 | 255.5843 | +62.8967 | 18.2 | 705 | 13 | 7.3 | speed |
| 19 | 234.4729 | +14.0298 | 18.2 | 929 | 12 | 7.0 | speed |
| 20 | 163.2293 | +28.8407 | 18.3 | 1346 | 23 | 7.4 | probable |
| 21 | 41.1805 | +18.3229 | 18.3 | 795 | 11 | 6.8 | probable |
| 22 | 55.5987 | -10.8744 | 18.4 | 1107 | 12 | 7.4 | probable |
| 23 | 168.9795 | +58.3299 | 18.4 | 1053 | 20 | 6.4 | speed |
| 24 | 41.8818 | -4.0084 | 18.4 | 1342 | 15 | 7.2 | probable |
| 25 | 43.9049 | -6.7504 | 18.4 | 1331 | 15 | 7.2 | probable |
| 26 | 237.4297 | +9.3834 | 18.4 | 1294 | 17 | 7.3 | probable |
| 27 | 198.8114 | -9.7304 | 18.5 | 1304 | 14 | 7.4 | probable |
| 28 | 165.5139 | +16.5678 | 18.5 | 1277 | 24 | 7.4 | speed |
| 29 | 163.3626 | +18.5694 | 18.5 | 1021 | 18 | 7.0 | probable |
| 30 | 125.7125 | +57.3793 | 18.5 | 1151 | 20 | 7.3 | speed |
| 31 | 235.1241 | +13.8478 | 18.6 | 919 | 12 | 7.1 | probable |
| 32 | 160.5482 | +53.5319 | 18.6 | 805 | 14 | 7.2 | probable |
| 33 | 179.1695 | +41.3939 | 18.6 | 796 | 12 | 7.3 | probable |
| 34 | 162.5388 | +40.8056 | 18.6 | 1063 | 20 | 6.8 | speed |
| 35 | 173.7406 | +60.2289 | 18.7 | 1484 | 25 | 7.5 | speed |
| 36 | 190.1929 | -1.5986 | 18.7 | 1256 | 13 | 7.4 | speed |
| 37 | 162.9033 | +55.9145 | 18.7 | 1136 | 21 | 7.5 | probable |
| 38 | 159.9237 | +12.7997 | 18.8 | 1302 | 24 | 6.9 | speed |
| 39 | 179.0502 | +41.4738 | 18.8 | 624 | 9 | 6.8 | probable |
| 40 | 168.3007 | +61.5386 | 18.8 | 1088 | 20 | 6.7 | probable |
| 41 | 169.5796 | +25.0746 | 18.9 | 722 | 10 | 6.7 | probable |
| 42 | 148.0626 | +14.5401 | 19.1 | 1442 | 26 | 7.3 | place |
| 43 | 163.6357 | +38.1304 | 19.2 | 1465 | 25 | 7.3 | place |
| 44 | 42.9251 | -7.0919 | 19.2 | 1396 | 16 | 7.2 | place |
| 45 | 192.9845 | +14.3107 | 19.3 | 1049 | 12 | 6.8 | place |
| 46 | 201.6033 | +45.0273 | 19.4 | 1285 | 23 | 7.4 | place |
| 47 | 147.0701 | +2.2030 | 19.4 | 1317 | 20 | 7.3 | speed |
| 48 | 186.9216 | +2.8565 | 19.4 | 1492 | 25 | 7.2 | speed |
| 49 | 111.2417 | +56.0015 | 19.4 | 1411 | 22 | 7.3 | place |
| 50 | 198.6932 | +38.8713 | 19.4 | 1090 | 21 | 7.2 | place |
| 51 | 151.4797 | +49.9381 | 19.4 | 1125 | 20 | 7.0 | probable |
| 52 | 142.3992 | +52.7191 | 19.8 | 1485 | 25 | 7.3 | speed |
| 53 | 176.1486 | +29.7743 | 19.8 | 1103 | 21 | 7.4 | probable |
| 54 | 40.1667 | +10.2985 | 19.8 | 854 | 11 | 7.1 | probable |
| 55 | 155.5021 | +30.4333 | 19.9 | 1325 | 23 | 7.4 | speed |
| 56 | 224.9003 | +35.3517 | 20.0 | 1239 | 22 | 7.0 | speed |
| 57 | 178.1001 | +51.4474 | 20.1 | 389 | 7 | 6.3 | probable |
| 58 | 241.1660 | +9.0642 | 20.1 | 1349 | 19 | 7.5 | probable |
| 59 | 139.7605 | +3.3948 | 20.2 | 1346 | 21 | 7.2 | speed |
| 60 | 151.1840 | +54.6912 | 20.3 | 1200 | 21 | 7.2 | probable |

Made with AI agents. No journal has reviewed it.
