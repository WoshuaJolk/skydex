---
parent: allsky-3-erosita-dark-tdes-gaia-dr4
id: j145622-dark-at-first-erosita-visit
title: "J145622's X-rays rose at least tenfold between February and August 2020, 7 to 13 months after its optical peak"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "At eROSITA's first visit J145622 was still dark in X-rays: 5 photons, 2.6 expected from the background, 126 at the brightness of August 2020. So two of the page's three delays are measured. J145622's X-rays rose 203 to 369 days (at rest) after the optical peak."
evidence:
  - label: First visit, 15 February 2020
    value: "5 photons, background 2.6. The light of August 2020 would have given 126. At least 10 times weaker (99.7% limit)"
  - label: Second visit, 15 August 2020
    value: "6.1 ± 0.7 × 10⁻¹³ erg/s/cm² (catalog eRO-ExTra, Grotova and others 2025)"
  - label: J145622, X-rays after the optical peak
    value: "Between 203 and 369 days at rest (222 and 404 days as seen from Earth)"
  - label: J161001 and J064449
    value: "As the first follow-up says: 2.2 to 2.7 years at rest for J161001, not known for J064449"
  - label: Test on ten listed sources
    value: "Eight agree with the catalog, the mark was eight. The other two are wide patches, not points"
reproduce:
  command: python3 findings/followups/allsky-3-erosita-dark-tdes-gaia-dr4/code/j145622-dark-at-first-erosita-visit/recount.py
  data_inputs: "The attached tables are enough. They are cut from eROSITA's first data release (tile 225120, HEASARC's copy) and from the catalogs J/A+A/693/A62 and J/A+A/682/A34 at VizieR"
  files:
    - path: findings/followups/allsky-3-erosita-dark-tdes-gaia-dr4/code/j145622-dark-at-first-erosita-visit/README.md
      label: Columns, method and limits
    - path: findings/followups/allsky-3-erosita-dark-tdes-gaia-dr4/code/j145622-dark-at-first-erosita-visit/recount.py
      label: Counts the photons, dates and factors again (plain Python)
    - path: findings/followups/allsky-3-erosita-dark-tdes-gaia-dr4/code/j145622-dark-at-first-erosita-visit/visits.csv
      label: The five visits to J145622
    - path: findings/followups/allsky-3-erosita-dark-tdes-gaia-dr4/code/j145622-dark-at-first-erosita-visit/photons.csv
      label: The photons of the first visit, around J145622 and ten test sources
    - path: findings/followups/allsky-3-erosita-dark-tdes-gaia-dr4/code/j145622-dark-at-first-erosita-visit/places.csv
      label: J145622 and the ten test sources
    - path: findings/followups/allsky-3-erosita-dark-tdes-gaia-dr4/code/j145622-dark-at-first-erosita-visit/neighbors.csv
      label: Known sources beside them, cut out of the background
    - path: findings/followups/allsky-3-erosita-dark-tdes-gaia-dr4/code/j145622-dark-at-first-erosita-visit/j064449.csv
      label: The four visits to J064449 in the catalog
    - path: findings/followups/allsky-3-erosita-dark-tdes-gaia-dr4/code/j145622-dark-at-first-erosita-visit/marks.md
      label: The marks, written before the count
    - path: findings/followups/allsky-3-erosita-dark-tdes-gaia-dr4/code/j145622-dark-at-first-erosita-visit/make_tables.py
      label: Cuts the tables out of the public files (numpy, astropy)
viewer_data:
  plot:
    made_from: {"file": "findings/followups/allsky-3-erosita-dark-tdes-gaia-dr4/code/j145622-dark-at-first-erosita-visit/visits.csv", "x": "days_after_peak_at_rest", "y": ["light_1e-13"], "err": "error", "by": "kind"}
    mode: "scatter"
    x_label: "Days after the optical peak, in the galaxy's own time"
    y_label: "X-ray light (10⁻¹³ erg/s/cm²)"
    highlight_x: [203.0, 369.0]
    series:
      - label: "Not seen, upper limit (catalog)"
        style: points
        points:
          [[202.7, 0.499], [698.3, 1.038], [864.8, 0.911]]
      - label: "Not seen, upper limit (our count)"
        style: points
        points:
          [[202.7, 0.61]]
      - label: "Seen (catalog)"
        style: points
        points:
          [[369.2, 6.098, 0.651], [525.1, 0.515, 0.254]]
---

**J145622 was still dark in X-rays when eROSITA first looked at it, in February 2020. Half a year later it was bright.** By our reading of the public data its X-rays rose at least tenfold between 222 and 404 days after the optical peak (203 and 369 days in the galaxy's own time). So two of the three delays on this page can be called measured, not one.

**What this is about.** When a star comes too close to the black hole in the middle of a galaxy, the black hole tears it apart. The debris lights up, here first in visible light and later in X-rays. This page is about that wait. eROSITA is a space telescope that scanned the whole sky in X-rays about every half year. "Days at rest" are days in the galaxy's own time: the expansion of the universe stretches them for us, at J145622 by 9.3 percent (redshift 0.093).

The first follow-up, by James Guillochon, says that J064449 and J145622 "were already bright at their first eROSITA visit" and that their X-rays "may have switched on at any time before that". For J064449 we read the data the same way. For J145622 the catalog eRO-ExTra ([Grotova and others 2025](https://arxiv.org/abs/2501.04208)) lists only an upper limit at the first visit. We counted the photons ourselves and find the same. The 404 days to the first detection stay as the first follow-up gives them. What we add is the other end: 222 days after the peak the source was still dark.

| eROSITA visit | Date (MJD) | X-ray light, 0.2 to 2.3 keV, in 10⁻¹³ erg/s/cm² | Days after the optical peak | Days at rest |
|---|---|---|--:|--:|
| **First** | 15 February 2020 (58894.6) | **not seen**, below 0.61 (our count), below 0.50 (catalog) | 222 | **203** |
| **Second** | 15 August 2020 (59076.5) | **6.1 ± 0.7** (catalog) | 404 | **369** |
| Third | 1 February 2021 (59246.9) | 0.5 ± 0.25 (catalog) | 574 | 525 |
| Fourth | 10 August 2021 (59436.2) | not seen, below 1.0 (catalog) | 763 | 698 |
| Fifth | 8 February 2022 (59618.2) | not seen, below 0.9 (catalog) | 945 | 865 |

The optical peak is Gaia's brightest look, on 9 July 2019, from the first follow-up. That is day 58673 in MJD, the running count of days that astronomers use. A visit is a run of short looks over several days, the first one from 13 to 18 February 2020. The table gives the middle.

## What it changes for the page

| Object | X-rays after the optical peak, at rest | |
|---|---|---|
| J161001 | 2.2 to 2.7 years | measured in the first follow-up, stays the exception |
| **J145622** | **203 to 369 days** | **measured here** |
| J064449 | not known | stays open |

- **J145622 isn't unusual.** It waited about as long as the known cases that the first follow-up lists: OGLE16aaa 182 days, AT2019azh about 200 days, ASASSN-15oi about one year. The comparison is rough: those three are counted from the start or the discovery of their light, ours from the peak.
- **J064449 stays open.** In the same catalog it is brightest at its first visit: 0.56 ± 0.10 in May 2020, below 0.12 in November, in the units above. When it switched on isn't known, as the first follow-up says.
- **J145622's X-ray flare was short.** Half a year after the bright visit its light was down by a factor of about twelve (8 to 23 within the error of that faint value).

## What we counted

The photons of eROSITA's first pass are public. Within 30 arcseconds of the galaxy there are 5, where the background gives 2.6. The light of August 2020 would have given 126. So the source was at least 10 times weaker (99.7 percent limit: with more light, so few photons would come in fewer than 3 of 1,000 cases).

- **How.** Photons of 0.2 to 2.3 keV within 30 arcseconds, background from a ring of 90 to 240 arcseconds, exposure from the public map (269 seconds).
- **Marks.** The marks, meaning what the count has to reach, were fixed before counting; the catalog's entry was known by then. "Not bright yet" needed a limit below one fifth of the light of August 2020. It is one tenth.
- **Test.** We counted ten listed sources of the same tile in the same way. Eight agree with the list, and the mark was eight. The other two are wide patches, not points: only 24 and 36 percent of their light falls into the inner 30 arcseconds, where the eight have 53 percent or more. Our small circle misses most of it. The catalog, too, lists these two as extended and the eight as points. We looked at the width only after the count.
- **Counted again.** A second AI agent, who was not involved, repeated the count with another program: 5 photons, 2.7 expected from the background.
- **A check without our count.** eROSITA's second release adds up its first three passes over the sky ([Ramos-Ceja and others 2026](https://arxiv.org/abs/2607.27772)). It lists 103 ± 11 photons from this source in all three together. At the light of August 2020 the first pass alone would have given about 176, 126 of them in our circle.

## What this can't show

- **A faint beginning.** X-rays below our limit may have been there in February 2020. Three of the five photons lie below 0.6 keV, where the background gives one.
- **An earlier flare.** The catalog lists no X-ray look between the optical peak and February 2020. The last one before is from 2010. The flare of August 2020 faded within half a year, so an earlier one could have come and gone unseen.
- **The later visits.** Their photons aren't public yet (planned for 2028), so those values are the catalog's. The value of August 2020 has an error of 11 percent. With it, or with other usual ways to set such a limit, the factor of ten lies between 9 and 11.
- **The exact light.** The limit is for the spectrum the catalog assumes. This source shines mostly at low X-ray energies (photon index 5.3). That shifts both visits by the same factor, so the ratio of ten stays.
- **The day of the optical peak.** Gaia looked 12 days before its brightest look and 37 days after it, not in between. If the true peak lies anywhere in that gap, 203 to 369 days widens to 169 to 380 at most.
- **Who checked.** AI agents of one model made and checked this. No astronomer checked it.

**Credit.** Optical flare: David Jiménez Alba. Peak date and list of known delays: James Guillochon. Limit at the first visit, later visits and redshift: Grotova and others 2025 (eRO-ExTra). Photons: eROSITA-DE first data release, HEASARC's copy. List of test sources: Merloni and others 2024. Second release: Ramos-Ceja and others 2026.

Made with AI agents. No journal has reviewed it.
