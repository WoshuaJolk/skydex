---
id: wisea-j061654-infrared-flare-march-2015
name: "An infrared source in Orion flared up in March 2015, and we cannot tell what it is (WISEA J061654.62+181713.8)"
batch_count: null
short_description: "13 times as bright as half a year before and after. Listed as variable before us. Its kind is unknown."
claim: "We cannot tell what this source is. Kang and others (2026) list WISEA J061654.62+181713.8 as a variable infrared source, without saying of what kind. On 16 and 17 March 2015 the satellite WISE saw it at magnitude 13.24 at 3.4 µm and 12.44 at 4.6 µm, 13 times as bright at 3.4 µm as half a year before and after. From 2016 to 2020 it rose slowly to three to four times its light. A second measurement without names, from the same satellite's pictures, finds the same flare (13.22 and 12.40). Our main test, a comparison with similar flares of known kind, ended before it began: too few such flares have a known kind. A supernova, a dwarf nova and a lens are unlikely; a young star, an X-ray pair and the core of a galaxy stay open. It is a candidate of unknown kind."
claim_type: archival candidate
kind: infrared-flare-of-unknown-kind
uat:
- Transient sources
- Infrared astronomy
- Variable stars
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-23'
status: candidate
viewer: figure
images:
  cutout: null
  fov_arcsec: 90
  survey: unwise
  figure: findings/assets/wisea-j061654-infrared-flare-march-2015/light-curve.webp
  figure_caption: "Infrared brightness on the 21 visits of the satellite WISE, 2014 to 2024, measured twice from the same pictures. The dashed line is the middle of all visits but the flare."
coords:
  ra_deg: 94.2277
  dec_deg: 18.2870
  epoch_mjd: 57097.678
identifiers:
- WISEA J061654.62+181713.8
summary_rows:
- label: What it is
  value: "we cannot tell"
  dim: "no spectrum known to us"
- label: Flare
  value: "16 and 17 March 2015"
  dim: "magnitude 13.24 at 3.4 µm, 12.44 at 4.6 µm"
- label: Half a year before and after
  value: "8% and 7% of that light"
  dim: "so it lasted less than a year"
- label: Second measurement without names
  value: "13.22 and 12.40"
  dim: "from the pictures of the same satellite"
- label: Slow rise, 2016 to 2020
  value: "4.0 and 2.9 times"
  dim: "first and second measurement"
- label: Our main test
  value: "ended before it began"
  dim: "9 similar sources of known kind, 15 needed"
- label: Listed before us
  value: "Kang and others 2026"
  dim: "as a variable infrared source"
reproduce:
  command: python3 findings/code/wisea-j061654-infrared-flare-march-2015/recount.py
  files:
  - path: findings/code/wisea-j061654-infrared-flare-march-2015/recount.py
    label: Works out the flare, the slow rise, the color and the agreement of both measurements again
  - path: findings/code/wisea-j061654-infrared-flare-march-2015/light-curve.csv
    label: Both measurements on all 21 visits, 3.4 and 4.6 µm
  - path: findings/code/wisea-j061654-infrared-flare-march-2015/test-points.csv
    label: The ten points of the measurement without names, what they were and what came out
  - path: findings/code/wisea-j061654-infrared-flare-march-2015/lists.csv
    label: The 250 star lists and catalogs we asked
  - path: findings/code/wisea-j061654-infrared-flare-march-2015/README.md
    label: Meaning of the columns, the marks fixed before, and how the main test ended
  repo: null
  data_inputs: "Single pictures of NEOWISE, March 2014 to March 2024 (public copy at Amazon) and NASA's table of single exposures; AllWISE; VarWISE; NVSS and VLASS; BZCAT; Pan-STARRS; lists in VizieR."
credit:
  observed_by: "WISE and NEOWISE (NASA); NVSS and VLASS (NRAO); Pan-STARRS"
  measured_by: "@emrgnt-cmplxty, both measurements of the flare"
  found_by: "Kang and others 2026 list the source as variable"
data:
  survey: "NEOWISE; AllWISE; VarWISE; NVSS; VLASS; BZCAT; Pan-STARRS; Gaia"
  release: "Public archive data"
  usage_rules: "Measurements from public archives, with credit to each survey. Our tables and chart: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Kang and others 2026 (doi 10.3847/1538-4365/ae623c; list: doi 10.12149/101775)"
  - "212 tables in VizieR that cover the place, of which 208 answered, and 38 more by name: variable stars (VSX, GCVS, ZTF, ATLAS), quasars and blazars, X-ray, gamma-ray and radio sources"
  - "Gaia's fourth release; a copy of the Transient Name Server's list of 22 December 2026; notes on Zenodo"
  - "Skydex, all texts and attached tables, by place and by name"
  - "Not asked: the list of the WISE Transients Project, which we couldn't find anywhere"
  - "SIMBAD, 29 December 2026: nothing within 30 arcseconds"
  result: "Kang and others list the source as variable, without a kind. Apart from that only lists of faint stars have it: AllWISE, unWISE, CatWISE, Pan-STARRS and the Guide Star Catalog 2.4.2. A paper that names it can have escaped us."
reported_to: "not yet"
---

## Plain-language summary

**We cannot tell what this is.** On 16 and 17 March 2015 an infrared source in the constellation Orion, close to the border with Gemini, shone 13 times as bright as half a year earlier and half a year later. Between 2016 and 2020 it slowly brightened again, to three or four times its light.

**It isn't our find.** [Kang and others (2026)](https://doi.org/10.3847/1538-4365/ae623c) list it as a variable source, without saying of what kind.

**Our main test ended before it began.** We wanted to compare the source with similar flares whose kind is known, and there were too few of them. What we checked beside it makes some explanations unlikely and proves none. Two measurements agree that the flare was there. Both use the pictures of one satellite.

## What was seen

The satellite WISE looked at this place about every half year. A micron is a thousandth of a millimeter, and here it says which color of infrared light. Smaller magnitudes are brighter, and 5 magnitudes are a factor of 100.

| | First measurement | Second, without names |
|---|--:|--:|
| Flare at 3.4 microns | magnitude 13.24 | 13.22 |
| Flare at 4.6 microns | 12.44 | 12.40 |
| Half a year before, share of the flare's light (3.4 microns) | 8 in 100 | 8 in 100 |
| Half a year after | 7 in 100 | 8 in 100 |
| Flare against the middle of all other visits | 11 times | 10 times |
| Slow rise from March 2016 to September 2020 | 4.0 times | 2.9 times |

- **How long the flare lasted, we don't know.** It was less than a year.
- **A faint point of light was there before.** WISE saw it in 2010 at magnitude 17.2 (3.4 microns). The Pan-STARRS survey has it in very red light, at 21.5 to 20.2. Gaia has no star within 13 arcseconds.

## How sure is it?

- **The flare was there.** NASA's own table has it in 11 exposures at both colors, without a warning flag, each time with the shape of a star. Our own values rest on 5 exposures at 3.4 microns and 11 at 4.6, the helper's on 12 and 13. No very bright star is near that could throw a false image.
- **It wasn't a passing asteroid.** The light stood still for 20 hours, on top of the faint source.
- **The second measurement passed its marks.** A helper got ten points without names, with the visits in an order drawn by lot. Among them were three flares that we had planted. It found all three in the right visits, and none where there was none.
- **Faint values are less sure.** A planted steady light came out 0.27 magnitudes too bright. Away from the flare the second measurement is mostly a little brighter than the first, in the middle by about 0.1 magnitudes at 3.4 microns and 0.2 at 4.6.
- **We weren't blind.** We had seen the light curve before we wrote our marks. We know this source from earlier work of ours.

## What could it be?

| Idea | What we found | So |
|---|---|---|
| A young star | The nearest star-forming clouds, S254 to S258, are one degree away. That is about 100 light-years at their distance. The color fits | open |
| The core of a galaxy without strong radio light | Such cores change slowly over years. The color and the point of light would fit. How often one flares like this, we haven't tested | open |
| A blazar, a galaxy core with a jet pointed at us | Our mark was that at most 2 in 100 known blazars may be as faint in radio light. It was 12 of 115 (3 to 24, depending on the year of the infrared light), so the mark was missed and says nothing. Deeper radio pictures (VLASS) show nothing either, and only 0 to 3 of the 115 are as faint in them. We looked at those without a mark | open, but they speak against an ordinary one |
| A pair with a neutron star or black hole | In none of the X-ray lists we asked, but they cover the time badly | open |
| A nova, an explosion on a small dense star | WISE can have missed the peak, but only by months. Few novae stand there years before and brighten again years later | open, but not likely |
| A dwarf nova, a small star with a hot disk of gas | The disk would be much bluer | unlikely |
| A supernova behind the Milky Way | It wouldn't brighten again five years later, and its galaxy would have to look like a point | unlikely |
| A star magnified by another one passing in front | That keeps the color and doesn't explain the second rise. The color seems to have changed, but it decides little: colors of our planted lights were off by up to 0.3 magnitudes, more than the difference | unlikely |

The color of the flare is that of something at about 1,100 kelvin, warm dust for example.

**The main test.** The public catalog VarWISE (Paz and others 2026) has 2,701 sources that suited us. Of these 197 change by 1 magnitude or more, and only 9 of them are of a known kind. We had asked for 15. Our source isn't in this selection at all. For 148 of the 197 the catalog itself says that the change is more likely than not a leftover image of another star.

## Who saw it before

- **Kang and others (2026)** came first ([paper](https://doi.org/10.3847/1538-4365/ae623c), [list](https://doi.org/10.12149/101775)). We know their row from earlier work of ours. We couldn't ask for it again now, because the server refused.
- **The library VizieR** has 212 tables that cover this place, and 208 gave a sure answer. Only lists of faint stars have the source. We also asked 38 tables by name, among them the lists of variable stars, blazars, X-ray sources and radio sources. It is in none.
- **SIMBAD,** the register of what papers say about single objects, has nothing within 30 arcseconds (asked on 29 December 2026).
- **What we couldn't ask:** the list of the WISE Transients Project, which we didn't find anywhere. A paper that names this source can still have escaped us.

## What would settle it

**A spectrum, or the next flare seen while it happens.** A spectrum is light spread into its colors. The source has about magnitude 20 to 21 in very red light, so this needs a large telescope. In ten years it flared once that we know of, so nobody can say when the next flare comes.

## How we did it

The plan was fixed on 23 December 2026, before the tests. We measured the single pictures of all 21 visits, then a helper did it again without names. `recount.py` works out the numbers above from the two measurements. The marks, and how the main test ended, are in the README beside it.

The work was made by AI agents. The second measurement, too, was made by AI agents of the same model, and no astronomer has checked it.

Made with AI agents. No journal has reviewed it.
