---
id: lost-minus-signs-18-star-tables
name: '38 star tables list stars on the wrong side of the sky''s equator, because the minus sign of "-00" is gone'
short_description: "Objects just south of the sky's equator are listed north of it in 38 tables. The list, and how to repair them."
claim: "In 38 tables of the library VizieR, stars, galaxies and quasars that stand less than one degree south of the sky's equator are listed north of it, because the minus sign of \"-00\" degrees is gone. At least 1,174 rows are wrong, each by up to two degrees, among them at least 565 of 1,497 galaxies in a list made for gravitational-wave searches. Of 3,000 tables drawn by lot our rule could judge 615, and 11 of these have lost their signs: 1.8 in 100, range 1.0 to 3.2. All 11 write places in degrees, minutes and seconds. Two further groups, chosen in other ways, gave 7 and 20 tables. In all eleven papers we read that print such places the sign is missing already. We don't know who lost the signs. Carl Heiles described the fault in one catalog in 1999."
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
- "J/ApJ/675/1459"
- "J/AJ/149/53"
- "J/AJ/142/188"
- "J/A+A/548/A79"
- "J/AJ/157/12"
- "J/ApJS/247/44"
- "J/ApJ/872/199"
- "J/AJ/150/58"
- "J/A+A/630/A101"
- "J/MNRAS/445/2440"
- "J/ApJS/228/22"
- "J/A+A/479/865"
- "J/AJ/159/167"
- "J/MNRAS/431/2"
- "J/A+AS/121/243"
- "J/ApJS/194/29"
- "J/A+A/691/A181"
- "J/other/PBeiO/17.105"
- "J/ApJ/961/172"
- "J/MNRAS/486/5785"
- "J/MNRAS/421/1897"
- "J/AJ/126/2421"
- "J/A+A/635/A46"
- "J/MNRAS/430/2633"
- "J/A+A/709/A35"
- "J/AJ/125/3311"
- "J/AJ/139/1051"
- "J/MNRAS/447/3856"
- "J/MNRAS/400/1962"
- "J/A+A/684/A15"
- "J/MNRAS/391/1009"
- "J/A+A/700/A154"
- "J/A+A/709/A277"
- "J/A+A/603/A3"
- "J/A+A/693/A4"
- "J/A+A/684/A126"
- "J/ApJ/694/1085"
- "J/A+A/478/321"
- "J/A+A/376/441"
- "J/AJ/124/1190"
summary_rows:
- label: What to do
  value: "put the minus signs back before you use one of the 38 tables"
  dim: "not on every row: many really stand in the north. The lists below say where to get the sign"
- label: Rows on the wrong side
  value: "at least 1,174, in 38 tables"
  dim: "nearly half of them in the galaxy list J/ApJ/675/1459"
- label: The biggest cases
  value: "565 of 1,497 galaxies, 96 stars of the cluster M 2, 90 of 182 old stars, 58 of 150 star clusters"
  dim: "rows within one degree of the equator"
- label: How often, drawn by lot
  value: "11 of the 615 tables that our rule could judge"
  dim: "1.8 in 100, range 1.0 to 3.2. This is the number to use for tables in general"
- label: How the places are written
  value: "degrees, minutes and seconds: 11 of 225. Decimal degrees: none of 390"
  dim: "tables drawn by lot"
- label: Tables with places from Simbad
  value: "7 of the 30 that our rule could judge"
  dim: "another kind of group, not to be added"
- label: Second round
  value: "20 of the 551 further tables that our rule could judge"
  dim: "only tables with degrees, minutes and seconds; a list, not a sample"
- label: In the papers
  value: "the sign is missing already in all eleven that print such places"
  dim: "ten of the 38 and the suspect, read in their free versions"
- label: Another fault of the sign
  value: "two tables: signs turned around for the star cluster Collinder 70, and four stars with a minus too many"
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
    label: Counts the numbers of the entry again, and lists the rows to repair in any of the tables
  - path: findings/code/lost-minus-signs-18-star-tables/catalogs.csv
    label: "The 38 tables, the two with another fault and the suspect: rows, proof, what the paper prints, where to get the sign"
  - path: findings/code/lost-minus-signs-18-star-tables/galaxies.csv
    label: "The 1,497 galaxies of J/ApJ/675/1459 near the equator, and on which side each one stands"
  - path: findings/code/lost-minus-signs-18-star-tables/signs-in-names.csv
    label: Eight tables whose own names carry the sign, row by row
  - path: findings/code/lost-minus-signs-18-star-tables/galactic-places.csv
    label: Three tables that give the place a second time, in Galactic coordinates
  - path: findings/code/lost-minus-signs-18-star-tables/rows.csv
    label: "All 815 rows where a star stands only on the other side of the equator"
  - path: findings/code/lost-minus-signs-18-star-tables/all-tables.csv
    label: "Every table with two places or more near the equator: judged or not, suspect or not"
  - path: findings/code/lost-minus-signs-18-star-tables/nameless-check.csv
    label: The check of the first 18 tables by an agent that didn't know what it was for
  - path: findings/code/lost-minus-signs-18-star-tables/README.md
    label: Columns, rule, tests, and what the program does not calculate again
  repo: null
  data_inputs: "Tables of papers in VizieR, through its copies at Harvard and in South Africa. Stars of Gaia's third release, through ESA's archive. Loaded on 28 and 29 December 2026."
credit:
  observed_by: "The authors of the tables and the observers behind them; ESA's satellite Gaia, third release"
  measured_by: "ESA/Gaia/DPAC (places of the stars that serve as judge); HyperLEDA (places of the galaxies)"
  found_by: "The 38 tables and the shares: @emrgnt-cmplxty. The same fault in one catalog before: Carl Heiles 1999"
data:
  survey: "VizieR, tables of papers; Simbad; Gaia; HyperLEDA"
  release: "VizieR as served on 28 and 29 December 2026; Gaia DR3; HyperLEDA as VizieR VII/237; all public"
  usage_rules: "This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, France (Ochsenbein and others 2000), of the HyperLeda database (Paturel and others 2003), and of data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium. Our tables, picture and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Carl Heiles 1999, 9286 Stars: An Agglomeration of Stellar Polarization Catalogs (arXiv astro-ph/9910303)"
  - "Searches of the web and Crossref, 28 and 29 December 2026; for the first 18 tables also DataCite and OpenAlex"
  - "Skydex: all texts, tables and programs, searched by the names of the 41 tables and for lost minus signs, copy of 29 December 2026, 15:58 UTC"
  - "VizieR's own descriptions of the 41 tables and their columns, copy at Harvard, 29 December 2026"
  - "Akarsh Simha 2022, report 187 on the program KStars (invent.kde.org)"
  result: "Heiles describes the fault in one catalog. We found no count of tables and no note on the 38. Related cases: Akarsh Simha reported wrong signs for NGC 5750, NGC 5651 and others around them in the star map program KStars (2022). On Skydex, Haden Wasserbaech mentions a copy of another star list without its minus signs (README of the programs of gaia-dr4-white-dwarfs-round-orbits) and describes telescope scans that apparently lost a minus sign, listed before by Volynets and tested by Bulutoglulari (breakthrough-listen-mirrored-comparison-scans). Wentao Li shows that 2,400 asteroid timings at NASA have another sign of longitude than an older release, and 4,430 another one than the archive of the observers' association IOTA (pds-occultation-longitudes and its follow-up)."
reported_to: "not yet"
---

## Plain-language summary

*The address of this page still says 18, the count on its first day, 29 December 2026.*

**In 38 tables of stars, galaxies and quasars, objects just south of the sky's equator are listed north of it, because the minus sign of "-00" is gone. At least 1,174 rows are wrong, and each points up to two degrees away from the object. If you use one of these tables, put the signs back first. The two lists below say where to get them.**

The height of a star above the sky's equator is written like a latitude, and a star just below it has -00° 12'. A computer reads "-00" as the number 0, and 0 has no sign. If a program then writes the place again, +00° 12' comes out. The trap is old and known. We asked how often it really happens in [VizieR](https://vizier.cds.unistra.fr), the big library of tables from astronomy papers.

**In a sample drawn by lot it happened in 11 of the 615 tables that our rule could judge.** We saw it only where places are written in degrees, minutes and seconds.

We don't know who lost the signs, and we blame nobody. AI agents of one model made and checked this, no astronomer has.

## The biggest case: a list of galaxies

J/ApJ/675/1459 is a list of 38,757 galaxies, made for the searches of the detector LIGO. Neutron stars or black holes may merge in these galaxies and send out gravitational waves. **At least 565 of its 1,497 galaxies within a degree of the equator are on the wrong side,** for example NGC 4666 and NGC 5584. If a signal comes from such a galaxy, the list puts it up to two degrees away, and a telescope sent to the listed place looks past it. We don't know whether that ever happened. The list was made above all to work out from LIGO's searches how often such mergers happen, and for that two degrees hardly matter, as far as we can judge. For pointing telescopes, the teams of LIGO and Virgo used [a newer list](https://arxiv.org/abs/1103.0695), published in 2011, which we didn't test. And users may have had another copy.

The 565 were counted with an older galaxy list, HyperLEDA. It has 568 others where the table says. Of the rest, 44 have a minus in their own name, such as SDSSJ024623.93-002955.1, and 3 have a star only in the south. That makes 612. **For 276 we can't tell the side. Leave them out.**

## The 38 tables

In 36 of the 38 the loss is complete: not one row within a degree of the equator is listed in the south. Only these rows count here. "≥" means at least, because we found them by their stars or couldn't tell for every row. **"By place" in the last column means on both sides:** at the listed place and at the same place with a minus. Leave out every row whose side nothing tells.

**Ten wrong rows or more: 16 tables**

| Table in VizieR | What it lists | Rows on the wrong side | Where to get the sign |
|---|---|--:|---|
| [J/ApJ/675/1459](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJ/675/1459), table1 | 38,757 galaxies for gravitational-wave searches (Kopparapu and others 2008) | ≥ 565 of 1,497 | our galaxies.csv says south, north or open for each of the 1,497. Or galaxy list HyperLEDA (VII/237), by the number in column Name |
| [J/AJ/149/53](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/149/53), table5 | stars of globular clusters (Kimmig and others 2015) | 96 of 96 | all 96 rows belong to the cluster M 2 at -00° 49', so all go south |
| [J/AJ/142/188](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/142/188), table5 | old stars rich in carbon (Placco and others 2011) | 90 of 182 | column HESID: in HE005125m005148 the m means minus, a p means plus. Not column HE ² |
| [J/A+A/548/A79](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/548/A79), omc-var | variable stars seen by INTEGRAL (Alfonso-Garzón and others 2012) ˢ | ≥ 61 of 145 | variable star lists B/gcvs and B/vsx, same names |
| [J/AJ/157/12](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/157/12), table3 | 10,978 star clusters and candidates (Bica and others 2019) | ≥ 58 of 150 | its own columns GLON and GLAT, a second place in Galactic coordinates |
| [J/ApJS/247/44](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJS/247/44), table2 | variable stars of the KELT survey (Arnold and others 2020) | 47 of 91 | minus sign in column 2MASS |
| [J/ApJ/872/199](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJ/872/199), table4 | pictures of white dwarfs for calibration (Calamida and others 2019) | 40 of 157 | minus sign in column Name |
| [J/AJ/150/58](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/150/58), icrf2 | quasars of the list ICRF2 (Fey and others 2015) | 31 of 62 | minus sign in column ICRF2, or the original list I/323 |
| [J/A+A/630/A101](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/630/A101), combkxka | quasars of a radio reference frame (Karbon and Nothnagel 2019) | ≥ 24 of 75 | the list I/323 by place, not by name ³ |
| [J/MNRAS/445/2440](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/445/2440), table3 | supernovae (Yershov and others 2014) | ≥ 17 of 299 ¹ | supernova list B/sn, same names |
| [J/ApJS/228/22](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJS/228/22), table2 | quasars for Korea's radio telescopes (Lee and others 2017) | 15 of 24 | minus sign in column Name. Not column IVS ² |
| [J/A+A/479/865](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/479/865), table3 | double stars seen by CoRoT (Loeillet and others 2008) | ≥ 15 of 25 | star list B/corot by CoRoT number, or 2MASS (II/246) by place. 8 other rows have their sign |
| [J/AJ/159/167](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/159/167), table3 | galaxies with outflows (López-Cobá and others 2020) | ≥ 12 of 36 | HyperLEDA (VII/237) or 2MASS (VII/233) by column Gal or by place |
| [J/MNRAS/431/2](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/431/2), fluxes | planetary nebulae (Frew and others 2013) | 11 of 19 | column PNG: 215.6+03.6 is a place in Galactic coordinates |
| [J/A+AS/121/243](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+AS/121/243), table2 | stars with precise motions (Rybka and Yatsenko 1997) | ≥ 10 of 15 | Hipparcos (I/239) by column HIC |
| [J/ApJS/194/29](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJS/194/29), table4 | quasars watched by a radio telescope (Richards and others 2011) | 10 of 22 | minus sign in column Name |

**Fewer than ten: 22 tables**

| Table in VizieR | What it lists | Rows on the wrong side | Where to get the sign |
|---|---|--:|---|
| [J/A+A/691/A181](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/691/A181), tabled1 | flashes of light without a galaxy (Pessi and others 2024) | ≥ 8 of 41 | the place that the alert service ALeRCE gives for column ZTFname. Or SDSS (V/147) or quasar list VII/294, by place |
| [J/other/PBeiO/17.105](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/other/PBeiO/17.105), table1 | bright stars with precise places (Lu 1990) | ≥ 5 of 6 | catalog FK5 (I/149A), same star numbers |
| [J/ApJ/961/172](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJ/961/172), sample | galaxies with an active center (Ward and others 2024) | ≥ 5 of 11 | SDSS (V/147) or quasar list VII/294, by place |
| [J/MNRAS/486/5785](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/486/5785), sources | supernovae (Siebert and others 2019) ˢ | ≥ 5 of 29 | supernova list B/sn, same names |
| [J/MNRAS/421/1897](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/421/1897), tablea1 | groups of three galaxies (O'Mill and others 2012) | ≥ 5 of 32 | SDSS (V/147) by place and redshift |
| [J/AJ/126/2421](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/126/2421), lis | cool dwarf stars nearby (Cruz and others 2003) | 4 of 4 | 2MASS (II/246) by place ² |
| [J/A+A/635/A46](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/635/A46), table7 | stars for measurements of polarization (Piirola and others 2020) | 4 of 5 | its own columns GLON and GLAT, or Hipparcos (I/239) |
| [J/MNRAS/430/2633](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/430/2633), tablea1 | the 295 main quasars of ICRF2 (Xu and others 2013) | ≥ 3 of 5 | I/323 by column IERS ² |
| [J/A+A/709/A35](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/709/A35), sources | stars with planets (Zhang and others 2026) ˢ | ≥ 3 of 5 | planet list TEPCat, or B/vsx |
| [J/AJ/125/3311](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/125/3311), table2 | stars for infrared calibration (Kidger and Martín-Luis 2003) | ≥ 3 of 6 | Hipparcos (I/239) by HD number. HR 5107 is HD 118098 |
| [J/AJ/139/1051](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/139/1051), CEMPstars | old stars rich in carbon (Placco and others 2010) | ≥ 3 of 8 | 2MASS (II/246) by place ² |
| [J/MNRAS/447/3856](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/447/3856), table1 | pairs of a quasar and a galaxy (Straka and others 2015) | ≥ 3 of 12 | SDSS (V/147) or quasar list VII/258, by place and redshift. Not its own names: they lost the sign, too. 4 other rows have it |
| [J/MNRAS/400/1962](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/400/1962), tableb | galaxies in groups (Kilborn and others 2009) | ≥ 3 of 18 | galaxy lists such as VII/118, by column OName |
| [J/A+A/684/A15](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/684/A15), stars | 50 red giants (Nandakumar and others 2024) | 2 of 2 | minus sign in column Star |
| [J/MNRAS/391/1009](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/391/1009), table1 | brightest galaxies of clusters (Loubser and others 2008) | 2 of 2 | galaxy lists VII/118 and VII/26D, same names |
| [J/A+A/700/A154](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/700/A154), tablea2 | stars of the Milky Way's halo (Dodd and others 2025) ˢ | 2 of 2 | Gaia's third release, by column GaiaDR3 |
| [J/A+A/709/A277](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/709/A277), list | stars behind dust (Siebenmorgen and others 2026) ˢ | 2 of 2 | Hipparcos (I/239) or IV/25, by HD number |
| [J/A+A/603/A3](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/603/A3), tablea1 | young stars searched for planets (Vigan and others 2017) | 2 of 2 | Hipparcos (I/239) by column Target |
| [J/A+A/693/A4](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/693/A4), targets | stars with planets (Osborne and others 2025) ˢ | ≥ 2 of 3 | IV/25, by HD number |
| [J/A+A/684/A126](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/684/A126), stars | pulsating stars (Bras and others 2024) ˢ | ≥ 2 of 3 | variable star list B/gcvs, same names |
| [J/ApJ/694/1085](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJ/694/1085), table1 | stars for calibration (van Belle and others 2009) | ≥ 2 of 4 | Hipparcos (I/239) by HD number |
| [J/A+A/478/321](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/478/321), table6 | quasars seen by Hubble (Borguet and others 2008) | ≥ 2 of 6 | quasar list VII/258, by name |

*ˢ Places added from the database Simbad, by the table's own description. The authors may not have added them themselves. We didn't check whether Simbad's own places have the sign. ¹ We asked 299 places. The table has 858 such rows, all listed in the north. ² The names there give places of 1950, see below. ³ Don't use the names in this table: in 4,442 of its 4,617 rows they belong to another place. Of its 93 rows near the equator (75 places, some listed twice) 64 are in I/323: 34 in the south, 30 in the north. Leave out the other 29.*

## Two tables with another fault of the sign

- **[J/A+A/376/441](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/376/441), stars of open clusters (Dias and others 2001):** for the cluster Collinder 70 the signs are turned around. 131 stars with a plus belong in the south, and 142 with a minus in the north. Turn the sign around in the 273 rows that rows.csv names, and look up the other 13 of this cluster in Tycho-2 (I/259). The stars of NGC 2301 in the same table are right.
- **[J/AJ/124/1190](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/124/1190), table4, fast stars (Lépine and others 2002):** four stars have a minus too many. Take the sign from their names: 0527+0019 is listed at -00° 19'. The paper prints it that way, too.

They aren't among the 38.

## How to use such a table

- **Look first.** Many rows between 0 and +1 degree, but none between -1 and 0? Then look up at least five of them by name. Two are too few, because about half may really stand in the north. Only rows between 0 and +1 degree can have lost their sign.
- **Don't turn all rows around.** Many of them really stand in the north: 31 of the 62 in ICRF2, 44 of the 91 in KELT's table.
- **Take the sign from a name, from a second place in the table or from another list.** A name such as J05261283-0016537 holds the place of 2000 and its sign. The numbers behind the sign are right: in ICRF2 every digit agrees with the original list.
- **Beware of names from 1950,** such as 1401+000 or HE 0928+0003. The sky's grid has moved since, and both stand in the south today. In J/AJ/142/188 the old name has another sign than the place of 2000 for 29 of 182 stars, in both directions.
- **"By place" means on both sides.** Search the other list at the listed place and at the same place with a minus. The object stands where the other list has it. If it has something on both sides, compare the brightness. If that doesn't settle it, or if it has nothing on either side, leave the row out. A search around the right place in VizieR misses these rows, because the place that VizieR works out has the same fault.
- **If you write programs:** take the sign from the text first, and then the numbers. Or keep places in decimal degrees.

`python3 recount.py J/AJ/150/58` lists the rows of one table that have the wrong sign, as far as we know them.

## How often it happens

For each row within a degree of the equator we asked whether the satellite Gaia sees a star at the listed place, or only at the same place on the other side. A table is a suspect if at least two rows have a star only there, and if accident would do that in fewer than 1 of 10,000 tables. "Our rule could judge" a table if it sees the loss once we drop all minus signs ourselves.

| | Tables asked | Judged | Signs lost |
|---|--:|--:|---|
| **Drawn by lot,** places delivered with the paper's table | 3,000 | 615 | **11,** or 1.8 in 100 (1.0 to 3.2) |
| of these in degrees, minutes and seconds | | 225 | 11, or 4.9 in 100 (2.8 to 8.5) |
| of these in decimal degrees | | 390 | 0, so below 1 in 100 |
| **Places from Simbad,** all such tables | 350 | 30 | **7** |
| **Second round,** further tables with degrees, minutes and seconds | 3,922 | 551 | **20,** a list and no sample |

The range in brackets holds in 95 of 100 cases. Most other tables have too few stars near the equator, or none.

**The three numbers can't be added. The clean one is the one from the lot.** The second round asked only the kind of table that can have the fault, so compare it with the 11 of 225: its 20 of 551 (3.6 in 100, 2.4 to 5.5) fit. Before the count we wrote down what the first round lets expect: about 30 suspects, 17 to 52. It gave 21, the 20 and the table with Collinder 70.

## Where the sign gets lost

**In all eleven papers we read that print such places, the sign is missing there already:** ten of the 38 and the suspect below (catalogs.csv says which). So there the library copied faithfully. For the other tables we don't know where it happened, and we don't guess. We read the free versions on arXiv, not the journals' own, and six papers of the second round not at all.

The star cluster list J/AJ/157/12 isn't printed in its paper. In [VizieR's own file of May 2019](https://github.com/tlrh314/supaharris/tree/main/data/MW_StarClusters_Bica2019), made from the journal's electronic version, the field for the sign is already empty in all 150 rows with 0 degrees, while 6,553 other rows have their minus.

## How sure is it?

- **Two more proofs for each of the 38.** The table's own column lacks the sign, not only the place that the library works out from it. And at least two objects stand in the south by a name that carries the place, by a second place in the table, or in another list.
- **The tests fixed before a table was judged were passed.** When we dropped the minus signs of 603 good tables ourselves, the rule saw it in 558. Turned around, to look for a minus too many, it found only the two tables with the other fault. Two of the four tests weren't repeated for the second round (README of the code folder).
- **A check without knowledge, only for the first 18.** Another AI agent got 18 groups of objects from these tables and 17 from good ones, without the declination and without being told why. It agreed with us on all but one, which it couldn't tell. **The 20 of the second round had no such check.**

## What speaks against it, and what isn't shown

- **One suspect isn't shown:** J/ApJS/168/1, table5 (Kelly and Bechtold 2007). Two of its quasars have a star only on the southern side. But the table gives no names to look up, and two other rows do have their minus sign. With it, it would be 12 of 615: 2.0 in 100 (1.1 to 3.4).
- **The list isn't complete.** We asked only the longest table of each catalog, mostly only if it has 20 rows or more. We left out 3,419 catalogs with decimal degrees only, and 295 that we had used for practice. That a table isn't in the list doesn't mean that it is right.
- **We see only some cases:** tables with at least two or three stars just south of the equator that Gaia knows. A single lost sign among many good rows doesn't show. Nor does a sign lost before a place was moved to the year 2000.
- **Not all are independent.** Several list quasars for radio telescopes and may go back to one source. The ranges take them as separate.
- **Our guesses were wrong.** We had expected 0 to 5 faults in the first group, and 25 to 60 in the second round, without a calculation.
- **One of the 7 we knew before,** from practice (J/A+A/709/A35). Without it, it is 6 of 29.

## Who saw it before

- **Carl Heiles** described the fault [in 1999](https://arxiv.org/abs/astro-ph/9910303) in one catalog: "all declinations in the range 0° → −1° were denoted as positive instead of negative".
- **Akarsh Simha** reported [in 2022](https://invent.kde.org/education/kstars/-/issues/187) that the star map program KStars had the wrong sign for the galaxies NGC 5750, NGC 5651 and others around them. NGC 5750 is one of the 565 above, too. We don't know whether the cause was the same.
- **Haden Wasserbaech** noted on Skydex that a copy of another star list (Ren and others 2020) had [lost its minus signs](https://github.com/macrogrants/skydex/blob/main/findings/code/gaia-dr4-white-dwarfs-round-orbits/README.md), and described [radio scans of 2016](https://skydex.org/breakthrough-listen-mirrored-comparison-scans) that apparently lost one. Volynets had listed those scans before, and Bulutoglulari had found that the telescope really pointed to the other side of the equator.
- **Wentao Li** wrote on Skydex, an hour before this entry, that 2,400 asteroid timings in NASA's archive have [another sign of longitude](https://skydex.org/pds-occultation-longitudes) than in an older release. "The pattern is consistent with a sign lost in formatting. We have not identified where the change occurred." Li's follow-up of 13:23 UTC the same day counts 4,430 such timings against the archive of the observers' association IOTA.
- **Two later papers looked closely at these lists and don't mention it:** [a star cluster catalog](https://arxiv.org/abs/2308.04546) that names other faults of J/AJ/157/12, and [the next galaxy list](https://arxiv.org/abs/1103.0695) (White and others 2011), which compares itself with J/ApJ/675/1459.
- We found no count of tables and no note on the 38, in the web, Crossref, Skydex and VizieR's own descriptions, on 28 and 29 December 2026.

## What would settle it

The keepers of the tables could put the signs back. The names and other lists show where. We haven't told the authors or the library yet. This is no reproach: only because the tables are open to everybody can such a slip be seen at all.

## Corrections

- 2026-12-29: A second round over 3,922 more catalogs adds 20 tables, now 38, and two tables with another fault of the sign. The share from the lot, 11 of 615, stays.

Made with AI agents. No journal has reviewed it.
