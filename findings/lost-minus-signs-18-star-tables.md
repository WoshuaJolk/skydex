---
id: lost-minus-signs-18-star-tables
name: '18 star tables list stars on the wrong side of the sky''s equator, because the minus sign of "-00" is gone'
short_description: "Stars just south of the sky's equator are listed north of it in 18 tables. The list, and how to repair them."
claim: "In 18 tables of the library VizieR, stars, galaxies and quasars that stand less than one degree south of the sky's equator are listed north of it, because the minus sign of \"-00\" degrees is gone. Such a row points up to two degrees away from the object. One of the tables is a copy of the quasar list ICRF2, where 31 of 62 rows within a degree of the equator are wrong. We asked two groups of tables, and their numbers can't be added. Of 3,000 tables drawn by lot, with places delivered by the papers, our rule could judge 615, and 11 of these have lost their signs: 1.8 in 100, range 1.0 to 3.2. All 11 are among the 225 that write places in degrees, minutes and seconds. None of the 390 with decimal degrees has the fault. Of the tables whose places come from the database Simbad our rule could judge 30, and 7 have lost their signs. In all six papers we found that print such places the sign is missing already, so there the library copied faithfully. We don't know who lost the signs. One more table is suspect, but not shown (Kelly and Bechtold 2007). Carl Heiles described the same fault in one catalog in 1999."
claim_type: correction
kind: correction
uat:
- Astronomical coordinate systems
- Catalogs
- Astronomy databases
- Astrometry
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/lost-minus-signs-18-star-tables/quasars.webp
  figure_caption: "The 62 quasars within one degree of the sky's equator in the list ICRF2. Left: the original list (VizieR I/323), 31 in the north and 31 in the south. Right: its copy in a table of 2015 (VizieR J/AJ/150/58), all 62 in the north. Orange dots really stand in the south."
identifiers:
- "J/ApJS/247/44"
- "J/AJ/150/58"
- "J/ApJS/228/22"
- "J/other/PBeiO/17.105"
- "J/MNRAS/445/2440"
- "J/AJ/139/1051"
- "J/A+A/684/A15"
- "J/ApJ/694/1085"
- "J/MNRAS/430/2633"
- "J/MNRAS/400/1962"
- "J/MNRAS/391/1009"
- "J/A+A/548/A79"
- "J/MNRAS/486/5785"
- "J/A+A/709/A35"
- "J/A+A/700/A154"
- "J/A+A/709/A277"
- "J/A+A/693/A4"
- "J/A+A/684/A126"
summary_rows:
- label: What to do
  value: "put the minus signs back before you use one of the 18 tables"
  dim: "not on every row: many really stand in the north. The list below says where to get the sign"
- label: Tables drawn by lot
  value: "11 of the 615 that our rule could judge"
  dim: "1.8 in 100, range 1.0 to 3.2; places delivered with the paper's table"
- label: Tables with places from Simbad
  value: "7 of the 30 that our rule could judge"
  dim: "another kind of group, so the two numbers can't be added"
- label: How the places are written
  value: "degrees, minutes and seconds: 11 of 225. Decimal degrees: none of 390"
  dim: "tables drawn by lot"
- label: A well-known list among them
  value: "a copy of the quasar list ICRF2, 31 of 62 rows near the equator"
- label: In the papers
  value: "the sign is missing already in all six that print such places"
  dim: "five of the 18 and the suspect, read in their free versions"
- label: Suspect, not shown
  value: "Kelly and Bechtold 2007 (J/ApJS/168/1)"
  dim: "the table gives no names to look up"
- label: Same fault before
  value: "Carl Heiles 1999, in one catalog"
- label: Authors and library
  value: "not told yet"
reproduce:
  command: python3 findings/code/lost-minus-signs-18-star-tables/recount.py
  files:
  - path: findings/code/lost-minus-signs-18-star-tables/recount.py
    label: Counts the numbers of the entry again, and lists the rows to repair in any of the 18 tables
  - path: findings/code/lost-minus-signs-18-star-tables/catalogs.csv
    label: "The 18 tables and the suspect: rows, proof, what the paper prints, where to get the sign"
  - path: findings/code/lost-minus-signs-18-star-tables/rows.csv
    label: "All 188 rows where a star stands only on the other side of the equator"
  - path: findings/code/lost-minus-signs-18-star-tables/signs-in-names.csv
    label: Four tables whose own names still carry the sign, row by row
  - path: findings/code/lost-minus-signs-18-star-tables/all-tables.csv
    label: "Every table with two places or more near the equator: judged or not, suspect or not"
  - path: findings/code/lost-minus-signs-18-star-tables/nameless-check.csv
    label: The check by an agent that didn't know what it was for
  - path: findings/code/lost-minus-signs-18-star-tables/README.md
    label: Columns, rule, tests, and what the program does not calculate again
  repo: null
  data_inputs: "Tables of papers in VizieR, through its copies at Harvard and in South Africa. Stars of Gaia's third release, through ESA's archive. Loaded on 28 and 29 December 2026."
credit:
  observed_by: "The authors of the 18 tables and the observers behind them; ESA's satellite Gaia, third release"
  measured_by: "ESA/Gaia/DPAC (places of the stars that serve as judge)"
  found_by: "The 18 tables and the shares: @emrgnt-cmplxty. The same fault in one catalog before: Carl Heiles 1999"
data:
  survey: "VizieR, tables of papers; Simbad; Gaia"
  release: "VizieR as served on 28 and 29 December 2026; Gaia DR3; all public"
  usage_rules: "This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, France (Ochsenbein and others 2000), and of data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium. Our tables, picture and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Carl Heiles 1999, 9286 Stars: An Agglomeration of Stellar Polarization Catalogs (arXiv astro-ph/9910303)"
  - "Searches of the web, Crossref, DataCite and OpenAlex, 28 and 29 December 2026"
  - "Skydex: all texts, tables and programs, searched by the names of the 18 tables and for lost minus signs, copy of 29 December 2026, 12:09 UTC; live list of the same day"
  result: "Heiles describes the fault in one catalog. We found no count of tables and no note on the 18. On Skydex, Haden Wasserbaech mentions a copy of another star list without its minus signs (README of the programs of gaia-dr4-white-dwarfs-round-orbits) and describes telescope scans that apparently lost a minus sign, listed before by Volynets and tested by Bulutoglulari (breakthrough-listen-mirrored-comparison-scans)."
reported_to: "not yet"
---

## Plain-language summary

**In 18 tables of stars, galaxies and quasars, objects just south of the sky's equator are listed north of it, because the minus sign of "-00" is gone. Such a row points up to two degrees away from the object. If you use one of these tables, put the signs back first. The list below says where to get them.**

The height of a star above the sky's equator is written like a latitude, and a star just below it has -00° 12'. A computer reads "-00" as the number 0, and 0 has no sign. If a program then writes the place again, +00° 12' comes out. The trap is old and known. We asked how often it really happens in [VizieR](https://vizier.cds.unistra.fr), the big library of tables from astronomy papers.

**In a sample drawn by lot it happened in 11 of the 615 tables that our rule could judge. Among tables whose places come from the database Simbad it was 7 of 30.** These are two different groups, so the numbers can't be added. We saw the fault only where places are written in degrees, minutes and seconds.

We don't know who lost the signs, and we blame nobody. AI agents of one model made and checked this, no astronomer has.

## The 18 tables

In all 18 the loss is complete: not one row within a degree of the equator is listed in the south.

**Places delivered with the paper's table:**

| Table in VizieR | What it lists | Star only in the south, of the places asked | Sign in the paper? | Where to get the sign |
|---|---|--:|---|---|
| [J/ApJS/247/44](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJS/247/44), table2 | variable stars of the KELT survey (Arnold and others 2020) | 35 of 91 | prints no places | column 2MASS: 47 of the 91 names have a minus, and these rows belong in the south |
| [J/AJ/150/58](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/150/58), icrf2 | quasars of the list ICRF2 (Fey and others 2015) | 24 of 62 | can't tell | column ICRF2: 31 of the 62 names have a minus. Or the original list I/323 |
| [J/ApJS/228/22](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJS/228/22), table2 | quasars for Korea's radio telescopes (Lee and others 2017) | 12 of 22 | missing there, too | column Name (not IVS ²): 15 of the 24 names have a minus ³ |
| [J/other/PBeiO/17.105](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/other/PBeiO/17.105), table1 | bright stars with precise places (Lu 1990) | 5 of 6 | can't tell | catalog FK5 (I/149A), same star numbers |
| [J/MNRAS/445/2440](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/445/2440), table3 | supernovae (Yershov and others 2014) | 17 of 299 (the table has 858 such rows ¹) | can't tell | supernova list B/sn, same names |
| [J/AJ/139/1051](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/139/1051), CEMPstars | old stars rich in carbon (Placco and others 2010) | 3 of 8 | missing there, too | 2MASS (II/246) by place: on which side is the star? ² |
| [J/A+A/684/A15](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/684/A15), stars | 50 red giants (Nandakumar and others 2024) | 2 of 2 | prints no places | column Star, a minus in both rows |
| [J/ApJ/694/1085](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJ/694/1085), table1 | stars for calibration (van Belle and others 2009) | 2 of 4 | missing there, too | Hipparcos (I/239), by HD number |
| [J/MNRAS/430/2633](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/430/2633), tablea1 | the 295 main quasars of ICRF2 (Xu and others 2013) | 3 of 5 | can't tell | I/323, by column IERS ² |
| [J/MNRAS/400/1962](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/400/1962), tableb | galaxies in groups (Kilborn and others 2009) | 3 of 18 | missing there, too | galaxy lists such as VII/118, by column OName |
| [J/MNRAS/391/1009](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/391/1009), table1 | brightest galaxies of clusters (Loubser and others 2008) | 2 of 2 | missing there, too | galaxy lists VII/118 and VII/26D, same names |

**Places from Simbad, by the table's own description.** The authors may not have added these places themselves. We didn't check whether Simbad's own places have the sign:

| Table in VizieR | What it lists | Star only in the south, of the places asked | Where to get the sign |
|---|---|--:|---|
| [J/A+A/548/A79](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/548/A79), omc-var | variable stars seen by INTEGRAL (Alfonso-Garzón and others 2012) | 61 of 145 | variable star lists B/gcvs and B/vsx, same names |
| [J/MNRAS/486/5785](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/486/5785), sources | supernovae (Siebert and others 2019) | 5 of 29 | supernova list B/sn, same names |
| [J/A+A/709/A35](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/709/A35), sources | stars with planets (Zhang and others 2026) | 3 of 5 | planet list TEPCat, or B/vsx |
| [J/A+A/700/A154](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/700/A154), tablea2 | stars of the Milky Way's halo (Dodd and others 2025) | 2 of 2 | Gaia's third release, by column GaiaDR3 |
| [J/A+A/709/A277](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/709/A277), list | stars behind dust (Siebenmorgen and others 2026) | 2 of 2 | Hipparcos (I/239) or IV/25, by HD number |
| [J/A+A/693/A4](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/693/A4), targets | stars with planets (Osborne and others 2025) | 2 of 3 | IV/25, by HD number |
| [J/A+A/684/A126](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/684/A126), stars | pulsating stars (Bras and others 2024) | 2 of 3 | variable star list B/gcvs, same names |

*The counts are lower limits: we ask for stars, and galaxies, quasars and supernovae often have none at their place. ¹ We asked at most 300 places a table. Of the 18 only this one has more, and all 858 are listed in the north. ² The sign in these names is that of 1950, see below. ³ This table lists two quasars twice, so its 24 rows are 22 places.*

## How to use such a table

- **Look first.** Many rows between 0 and +1 degree, but none between -1 and 0? Then look up at least five of them by name. Two are too few, because about half may really stand in the north. Only rows between 0 and +1 degree can have this fault.
- **Don't turn all rows around.** Many of them really stand in the north: 31 of the 62 in ICRF2, 44 of the 91 in KELT's table.
- **Take the sign from a name or from another list.** A name such as J05261283-0016537 holds the place of 2000 and its sign. The numbers behind the sign are right: in ICRF2 every digit agrees with the original list. If neither a name nor another list tells the side, leave the row out. The table alone can't tell.
- **Beware of names from 1950,** such as 1401+000 or HE 0928+0003. The sky's grid has moved since, and both stand in the south today. In ICRF2 the old name has another sign than the place of 2000 for 7 of the 62: five have a minus and stand in the north, two have a plus and stand in the south.
- **A search around the right place misses these rows,** because the place that VizieR works out has the same fault.
- **If you write programs:** take the sign from the text first, and then the numbers. Or keep places in decimal degrees.

`python3 recount.py J/AJ/150/58` lists the rows of one table that belong in the south, as far as we know them.

## What we asked

For each row within a degree of the equator: does the satellite Gaia see a star at the listed place, or only at the same place on the other side? A table is a suspect if at least two rows have a star only there, and if accident would do that in fewer than 1 of 10,000 tables. We say "our rule could judge" a table if the rule sees the loss once we drop all its minus signs ourselves.

| | Tables asked | Judged | Signs lost |
|---|--:|--:|---|
| **Places delivered with the paper's table,** drawn by lot from 10,636 catalogs | 3,000 | 615 | **11,** or 1.8 in 100 (1.0 to 3.2) |
| of these in degrees, minutes and seconds | | 225 | 11, or 4.9 in 100 (2.8 to 8.5) |
| of these in decimal degrees | | 390 | 0, so below 1 in 100 |
| **Places from Simbad,** all such tables | 350 | 30 | **7** |

The range in brackets holds in 95 of 100 cases. Most other tables have too few stars near the equator, or none.

## Where the sign gets lost

**In all six papers we found that print such places, the sign is missing already:** five of the 18, and the suspect below. One prints a star as "HE 0901-0003 09:03:53.6 +00:15:48", with the minus in the name and a plus in the place. (The name gives the place of 1950. On the sky's grid of 2000 this star stands even farther south.) In the paper of Kilborn and others only the table listed here lacks the signs, another one still has them. So in these six cases the library copied faithfully. We read the free versions on arXiv, not the journals' own. For the other tables we don't know where it happened, and we don't guess.

## How sure is it?

| Test, fixed before a table was judged | Outcome |
|---|---|
| We drop the minus signs of good tables: the rule must see at least 80 in 100 | 558 of 603, or 92.5 in 100 |
| The rule turned around, a minus sign too many: fewer than a third as many suspects | none |
| 60 empty answers of each group asked again: at most 1 may have rows then | none |
| At least 2,700 of the 3,000 and 315 of the 350 tables answered | all |

- **Two more proofs for each of the 18.** The table's own column lacks the sign, not only the place that the library works out from it. And at least two objects stand in the south by a name that carries the place, or by the same name in another list.
- **A check without knowledge.** Another AI agent got 35 groups of objects, 18 from these tables and 17 from good ones, without the declination and without being told why. For 17 of the 18 it found "south", against the table. One it couldn't tell (J/A+A/700/A154, whose names we know from no other list), but there Gaia's own numbers in the table prove it. For all 17 good tables it agreed with the table.
- **Two copies of the library,** at Harvard and in South Africa, hold the same rows. The main service in Strasbourg was out of order, so we couldn't ask it.

## What speaks against it, and what isn't shown

- **One suspect isn't shown:** J/ApJS/168/1, table5 (Kelly and Bechtold 2007). Two of its quasars have a star only on the southern side, and the paper lacks the sign, too. But the table gives no names, so we can't look them up, and two other rows do have their minus sign. With it, it would be 12 of 615: 2.0 in 100 (1.1 to 3.4).
- **The list isn't complete.** We asked 3,000 of 10,636 catalogs and one table of each. That a table isn't in the list doesn't mean that it is right. A second round over more catalogs is under way.
- **We see only some cases:** tables with at least two or three stars just south of the equator that Gaia knows. A single lost sign among many good rows doesn't show. Nor does a sign lost before a place was moved to the year 2000.
- **The 11 aren't all independent.** Three list quasars for radio telescopes and may go back to one source. The range takes them as three.
- **Our guess was wrong.** We had expected 0 to 5 faults in the first group.
- **One of the 7 we knew before,** from practice (J/A+A/709/A35). Without it, it is 6 of 29.

## Who saw it before

- **Carl Heiles** described the fault [in 1999](https://arxiv.org/abs/astro-ph/9910303) in one catalog: "all declinations in the range 0° → −1° were denoted as positive instead of negative". Programmers know the trap, too.
- **On Skydex** Haden Wasserbaech noted that a copy of another star list (Ren and others 2020, from VizieR's mirror in China) had [lost its minus signs](https://github.com/macrogrants/skydex/blob/main/findings/code/gaia-dr4-white-dwarfs-round-orbits/README.md), and described [radio scans of 2016](https://skydex.org/breakthrough-listen-mirrored-comparison-scans) that apparently lost a minus sign. Volynets had listed those scans before, and Bulutoglulari had found from hydrogen's radio line that the telescope really pointed to the wrong side of the equator.
- On 28 and 29 December 2026 we asked the web, Crossref, DataCite, OpenAlex and Skydex. We found no count of tables and no note on the 18.

## What would settle it

The keepers of the tables could put the signs back. The names and other lists show where. We haven't told the authors or the library yet. This is no reproach: only because the tables are open to everybody can such a slip be seen at all.

Made with AI agents. No journal has reviewed it.
