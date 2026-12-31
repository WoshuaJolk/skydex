---
id: radio-sources-of-1986-beside-sun-like-stars
name: "Radio sources named in 1986 beside sun-like stars: two didn't move with their star"
short_description: "Once thought of as possible alien industry. Two of four stars moved on and left their radio source behind"
claim: "In 1986 A. V. Arkhipov named four sun-like stars, each with a strong radio source close beside it, as promising places to look for other civilizations. Industry around a star has to travel with it, a far galaxy stays where it is. From the 1990s to 2021 HD 100623 moved 27.6 arcseconds and its source 1.7, HD 187691 moved 7.2 and its source 2.3, both within the error of standing still. That these sources went along is excluded by 21 and 6.5 errors. This is what the planned test decided. Two more answers rest on looks added later: the source beside HD 187923 is a far galaxy, the one beside HD 21899 leans to standing still and is open. The planned check with a pulsar missed its mark. Of 2,803 sun-like stars 6 have so strong a source so close, where chance gives about 5.5."
claim_type: audit
kind: technosignature search
uat:
- Technosignatures
- Search for extraterrestrial intelligence
- Radio continuum emission
- Proper motions
- Solar neighborhood
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2027-01-01'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/radio-sources-of-1986-beside-sun-like-stars/share-of-the-way.webp
  figure_caption: "How far did each radio source go along with its star? Left line: it stood still. Right line: it went with the star. Orange: a pulsar, a star that shines in radio and really moves. The source beside HD 187923 is almost a minute of arc wide, and two telescopes put its middle in different places. Movement sideways to the star's path isn't shown"
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- HD 100623
- HD 187691
- HD 21899
- HD 187923
- MRC 1132-325
- MRC 1948+102
- MRC 0328-415
- MRC 1949+115
summary_rows:
- label: Stayed behind
  value: "2 of 4 sources, beside HD 100623 and HD 187691"
  dim: "the planned test: 21 and 6.5 errors from going along with the star, more than 5 asked"
- label: A far galaxy
  value: "1, beside HD 187923"
  dim: "a look added after the first results"
- label: Open
  value: "1, beside HD 21899, leans to standing still"
  dim: "a look added after the first results"
- label: Check with a pulsar
  value: "missed its mark"
  dim: "it moved as it should, but was twice as bright as before. Our rule allows half as much again"
- label: Stars with so strong a source so close
  value: "6 of 2,803, chance gives about 5.5"
  dim: "sun-like stars within 163 light-years, source within 130 arcseconds"
reproduce:
  command: python3 findings/code/radio-sources-of-1986-beside-sun-like-stars/check.py
  files:
  - path: findings/code/radio-sources-of-1986-beside-sun-like-stars/check.py
    label: Counts the steps, the errors and the chance again (plain Python, no packages)
  - path: findings/code/radio-sources-of-1986-beside-sun-like-stars/README.md
    label: "Method, rules, all tests, and what the program doesn't count again"
  - path: findings/code/radio-sources-of-1986-beside-sun-like-stars/places.csv
    label: "Measured places of the sources with years, errors and brightness"
  - path: findings/code/radio-sources-of-1986-beside-sun-like-stars/stars.csv
    label: Places, motions and distances of the stars
  - path: findings/code/radio-sources-of-1986-beside-sun-like-stars/chart.py
    label: Draws the picture (needs matplotlib)
  repo: null
  data_inputs: "Radio lists MRC, Texas Survey, NVSS, SUMSS, ATPMN, TGSS and RACS-low (NASA's HEASARC and VizieR), RACS-mid (CSIRO ASKAP Science Data Archive), Gaia DR3"
credit:
  observed_by: "Molonglo Cross and MOST (University of Sydney), Texas Interferometer, Very Large Array (NRAO), Australia Telescope Compact Array and ASKAP (CSIRO), GMRT (NCRA-TIFR), Gaia (ESA)"
  measured_by: "MRC: Large and others 1981. Texas Survey: Douglas and others 1996. NVSS: Condon and others 1998. SUMSS: Mauch and others 2003. ATPMN: McConnell and others 2012. TGSS: Intema and others 2017. RACS-low: Hale and others 2021. RACS-mid: Duchesne and others 2024. Distance of the galaxy: Macri and others 2019. Motion of the pulsar: Brisken and others 2002. The four stars: Arkhipov 1986 and 1988"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "NVSS, SUMSS, RACS-mid, RACS-low, Texas Survey, MRC, ATPMN, TGSS, VLASS"
  release: "RACS-mid first release, RACS-low DR1, Gaia DR3"
  usage_rules: "About 30 places are quoted from public lists, with credit. RACS: CC BY 4.0 (CSIRO). Gaia: ESA/Gaia/DPAC. Our text, tables and picture: CC BY 4.0. Our programs: Apache 2.0."
known_check:
  date: '2026-12-31'
  sources:
  - "Skydex: live list of 4,031 entries, the 28 open hunts, and all texts and tables of 29 December, by place and by name"
  - "12,989 collected texts of other groups"
  - "SIMBAD's lists of papers on the four sources. GitHub, three searches without a hit. Web, seven searches"
  - "Read: the summary of Arkhipov's paper of 1988, the report from Argentina, a history of the search in Russia, the lists of searches by the SETI Institute and by Penn State. Not read: Arkhipov's preprint of 1986"
  result: "We found nobody who tested these four by their motion. SIMBAD names two to five papers for each source, we didn't read them all. F. R. Colomb and others listened to HD 21899 and HD 100623 in May 1988, without a signal. D. L. Kaplan and others (2000) have the source beside HD 187691 among 74 that fade steeply toward short waves."
reported_to: "not yet"
---

## Plain-language summary

**No, as far as we can decide. Two of the four stars moved on and left their radio source behind.** One source is a far galaxy, one is open.

In 1986 the radio astronomer Alexey V. Arkhipov looked for radio waves that leak from other civilizations, as ours leak from Earth. Four sun-like stars had a strong radio source close beside them. Perhaps [industry in space](https://technosearch.seti.org/wp-content/uploads/node/3697.html), was the thought. Arkhipov [called these stars](https://doi.org/10.1007/978-94-009-2959-3_49) "promising objects" for a search, not a find.

**Industry has to travel with its star. A far galaxy stays where it is.** Near stars cross the sky fast enough to tell, so we compared radio lists of the 1990s with one of 2021.

## What happened

| Star | It moved | Its source moved | Answer | Rests on |
|---|--:|--:|---|---|
| **HD 100623**, 31 light-years | 27.6″ | 1.7″ | **stayed behind** | planned test |
| **HD 187691**, 64 light-years | 7.2″ | 2.3″ | **stayed behind** | planned test |
| HD 187923, 88 light-years | 12.5″ | 7.2″, the other way | a far galaxy | later look |
| HD 21899, 113 light-years | 3.3″ | 1.7″ | open, leans to standing still | later look |

*1″ is 1/3600 of a degree. HD 21899: from about 2002.*

**The planned test:** 1.7″ and 2.3″ are within the error. "It went with the star" is off by 21 and 6.5 errors, and we had asked for more than 5. A second pair of lists (about 1979 and 2020), looked at later, agrees: HD 187691 moved about 11″, its source less than 1″.

**Added after the first results:**

- **HD 187923:** our circle missed its source by 4″. A sharp radio picture shows two bent jets. The spot between them sits on a galaxy [more than a billion light-years away](https://doi.org/10.3847/1538-4365/ab465a).
- **HD 21899** moves too slowly for our rule. A sharp place of 1993 fits standing still (1 error) better than going along (4.5).

## How sure is it?

- **The planned check with a pulsar missed its mark.** This star shines in radio itself. It had moved as it should, but was twice as bright as before, and our rule allows half as much again. So the answer was "can't tell". Read strictly, our plan then doesn't count motion at all, and HD 100623 would be open. We kept the rule, because it can't turn a source that travels into one that stays.
- **Twenty other sources came out right:** all as standing still, and all as moving when shifted by 10″ on paper.
- **HD 187691 passes with little room.** The map of 2021 lies 1.2″ too far north there. Taken out, "went with the star" is off by 5.7 errors; counted fully as error, by 4.6 to 4.9, just under the 5 we asked for. Two later pairs of lists agree that the source stayed.
- **How far away the sources are,** we know only for HD 187923.
- **Part of a source's light could still travel:** up to about a tenth at HD 100623, a third at HD 187691.
- **Not covered:** narrow signals, weak sources, or anything farther than 130″ from a star.

## Is it more than chance?

**No.** Of 2,803 sun-like stars within 163 light-years, 6 have so strong a source within 130″. Chance gives about 5.5. Three of the six are Arkhipov's (the fourth lies 4″ outside). The paper of 1988 gives "only one chance per several hundred". For a single star we get the same, about 1 in 500. But among thousands of stars a few such pairs have to turn up.

## Who looked before

- [F. R. Colomb and others](https://doi.org/10.1016/0094-5765%2892%2990098-4) listened to HD 21899 and HD 100623 in 1988: no signal.
- [D. L. Kaplan and others (2000)](https://doi.org/10.1086/308307) list the source beside HD 187691 among 74 unusual ones, most of them probably far galaxies.
- We found no earlier test by motion. The preprint of 1986 we couldn't read.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
