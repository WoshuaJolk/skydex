---
id: star-temperatures-filed-under-wrong-star
name: "33 Sun-Like Stars Are Listed With Their Red Dwarf Companion's Temperature in PASTEL"
batch_count: 33
short_description: "All 33 rows taken from one 2017 paper on wide pairs; the paper itself is right"
claim: "In the PASTEL catalogue (VizieR B/pastel, version of 2020-01-30) 33 F, G and K stars carry a temperature measured for their red dwarf companion, 870 to 2,730 K below what other papers give for the star itself. The iron abundance in the same rows does belong to the star named. The cited paper is right and names both stars, and SIMBAD files the same temperatures under the red dwarfs."
claim_type: correction
kind: correction
uat:
  - "Astronomy databases"
  - "Catalogs"
  - "Effective temperature"
  - "Stellar properties"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "VizieR B/pastel"
  - "2017ApJ...851...26V"
summary_rows:
  - label: "PASTEL, companion's temperature"
    value: "33 stars"
    dim: "all 33 rows from one 2017 paper; median 1,650 K too low for the star named"
  - label: "Gaia DR4 colours, PASTEL rows"
    value: "26 of 27"
    dim: "give the temperature to the companion; 27 pairs have both colours"
  - label: "Rows that lead to the same star in both lists"
    value: "99.7%"
    dim: "of 43,825 one-to-one rows in 1,155 papers; 2.5% when shuffled"
  - label: "Kept apart: SIMBAD, one 1994 paper"
    value: "20 stars"
    dim: "values of unrelated stars; outside the count"
reproduce:
  command: "python3 findings/code/star-temperatures-filed-under-wrong-star/check.py"
  files:
    - path: findings/code/star-temperatures-filed-under-wrong-star/chart.csv
      label: The numbers in the chart
    - path: findings/code/star-temperatures-filed-under-wrong-star/rows.csv
      label: "The 33 stars and the 20 SIMBAD stars kept apart: star listed, star measured, name in the paper, temperatures, Gaia DR4 colours and parallaxes"
    - path: findings/code/star-temperatures-filed-under-wrong-star/papers.csv
      label: "Matches between PASTEL and SIMBAD for each paper, as they stand and shuffled"
    - path: findings/code/star-temperatures-filed-under-wrong-star/check.py
      label: "Recomputes the counts (Python standard library)"
  data_inputs: "PASTEL from VizieR (IDIA mirror) and the China-VO copy of its file; SIMBAD tables mesFe_h, ident and basic from the IDIA mirror, the rows of the 1994 paper also from the CfA mirror; Gaia DR4 gaia_source; the two papers. All read 2027-01-01"
credit:
  observed_by: "M. J. Veyette and co-authors (2017); J. W. Glaspey and co-authors (1994)"
  measured_by: "The same authors; compiled by C. Soubiran and co-authors (PASTEL) and the CDS (SIMBAD)"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "PASTEL; SIMBAD; Gaia"
  release: "PASTEL 2020-01-30; SIMBAD as read on 2027-01-01; Gaia DR4"
  usage_rules: "Public catalogues. PASTEL: Soubiran and others (2016). SIMBAD and VizieR are services of the CDS, Strasbourg. Gaia: ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "Web search"
    - "Zenodo search, by catalogue and by 20 of the stars"
    - "DOI records through DataCite"
    - "Skydex findings"
    - "PASTEL ReadMe with its version history; the 2010 and 2016 PASTEL papers and the 2022 comparison with surveys, read on arXiv"
  result: "We found no report of either fault. The ReadMe of PASTEL says that some names in multiple systems were corrected in 2016; the 2017 paper came later. No version after January 2020 was found. NASA ADS was not searched. The main CDS site and PASTEL's own site did not answer."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/star-temperatures-filed-under-wrong-star/chart.csv", "x": "teff_other_papers_K", "y": ["teff_filed_K"], "by": "group"}
    mode: "scatter"
    x_label: "Temperature from other papers (K)"
    y_label: "Temperature filed under the star (K)"
    series:
      - label: "PASTEL: Sun-like star, companion's temperature"
        style: points
        points:
          [[5550, 3386], [5157, 3167], [5272, 3280], [5890, 3454], [6306, 3572], [4994, 3591], [4892, 3697], [5432, 3565],
           [5313, 4060], [4899, 4032], [5124, 3228], [5682, 4075], [6092, 3570], [5242, 3765], [5599, 3642], [6156, 4069],
           [5658, 3602], [5760, 3881], [5448, 3919], [5306, 3993], [5610, 4022], [5464, 3845], [5508, 3664], [4886, 3950],
           [5085, 3435], [5817, 4106], [5191, 3966], [5620, 3314], [4790, 3231], [5726, 3510], [5259, 3829], [4780, 3656],
           [4983, 3709]]
---

## Plain-language summary
Astronomers look up a star's temperature in lists that gather values from thousands of papers. PASTEL is one of them. For 33 Sun-like stars it holds one temperature that belongs to the small red star travelling with them. All come from one 2017 paper, which names both stars of each pair.

## Methods
We compared PASTEL with SIMBAD, which gathers the same kind of values. For each paper in both we matched rows with the same temperature, gravity and iron abundance, and kept those with one candidate on each side: 43,825 rows from 1,155 papers. Of these, 99.7% lead to the same star. We then read the papers behind the two largest groups among the rest.

The 33 rows had been seen before the rule and its controls were written, and they prompted the comparison. So they are not a blind result of it. They rest on the paper's own table, read row by row.

## The companion's temperature under the primary
[Veyette and others (2017)](https://arxiv.org/abs/1710.10259) studied red dwarfs that travel with a Sun-like star. Their table of 33 pairs has one column headed "M dwarf" temperature and one headed "FGK" iron abundance. PASTEL puts both numbers under the Sun-like star in all 33 rows, so the iron value is in its place and the temperature is not. The rows give no gravity.

- 55 Cancri (rho1 Cnc) is listed once at 3,280 K. The other 40 rows have a median of 5,272 K.
- Other papers put the 33 stars 867 to 2,734 K higher, with a median of 1,650 K.
- In Gaia DR4, 27 pairs have colours for both stars. In 26 the companion's colour gives the filed temperature within 6% and the listed star is more than 8% hotter. The exception, BD+13 2777, is metal-poor and 7% off.

**Could it be deliberate?** A pair shares its iron abundance, so filing that value under the primary is sound. The temperature is different. PASTEL's ReadMe describes the column as effective temperature, beside the star's name, and has no flag or note for a companion's value. The column may be left blank. At least five of these red dwarfs also have entries of their own in PASTEL, and for two of them those entries give a temperature. In two other papers on such pairs all the compared PASTEL rows lead to the right star (49 of 49 and 180 of 180), so this is one batch and no habit of the catalogue.

## Who is affected
- Anyone who averages PASTEL temperatures. HD 233688 has two rows, 5,259 K and 3,829 K, with a mean of 4,544 K, which is 715 K too low. For the 16 stars with at most three other rows the mean falls by 331 to 715 K, for the rest by 48 K or more.
- The median, which PASTEL's authors advise for iron, is safer: it moves by 106 K or less for 29 stars. The other four have one other row, and there it falls by 434 to 715 K.
- Anyone who takes cool stars from PASTEL as a sample of red dwarfs: these 33 have the brightness, colour and position of Sun-like stars.

Until the list is updated, leave out the temperature, and keep the iron value, in rows with reference 2017ApJ...851...26V.

## Kept apart: 20 stars in SIMBAD
The same comparison turned up a group where PASTEL is right. Our rule counted PASTEL rows only, so these stars are not in the count.

[Glaspey and others (1994)](https://articles.adsabs.harvard.edu/pdf/1994AJ....108..271G) measured lithium in A and F stars. Their Table 3 lists 20 stars by number, with the note "SAO numbers unless otherwise indicated". In SIMBAD's table of stellar parameters the temperature, gravity and iron stand under the HD stars with the same numbers. SIMBAD's list of objects in the paper has the right stars.

- HD 203949, a giant with a planet, has 6,720 K from this paper beside values near 4,700 K. It belongs to SAO 203949, which is HD 112327.
- HD 74088, an orange giant, has 7,500 K. It belongs to SAO 74088, which is BD+23 74.
- For seven of the 20 stars this is the only temperature in the table.
- Gaia DR4 colours agree with the filed temperature within 10% for all 20 SAO stars and for one HD star, a reddened B star.

Another entry covers [other references in SIMBAD's tables](https://skydex.org/simbad-measurement-table-faults).

## Limits
- All 33 PASTEL rows with this reference were checked. For other papers only rows with one match on each side were compared, and only papers in both lists, so there may be more.
- Another 69 rows lead to differently named objects. Many are names for a pair against names for one of its stars; we did not settle all of them and do not count them. Two of them, under HD 97334B (5,905 and 5,906 K), belong to HD 97334 in the cited papers' tables.
- SIMBAD was read on two mirrors, which agree for the 20 stars. The main site did not answer on 1 January 2027. The 2020 version of PASTEL is the latest we found.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
