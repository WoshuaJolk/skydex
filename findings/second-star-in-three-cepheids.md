---
id: second-star-in-three-cepheids
name: "Three Cepheids among 2,082 distance yardstick stars share their point of light with a second star"
batch_count: 4
short_description: "Three Cepheids are two lights in one. A fourth such star is probably not the RR Lyrae star it was taken for."
claim: "In the small pictures of Gaia's fourth data release we looked for a second light inside 2,082 bright stars listed as Cepheids or RR Lyrae stars. Three Cepheids show one 0.25 to 0.33 arcseconds away: RW Camelopardalis, EF Tauri and V1077 Cygni. It makes them look 0.05 to 0.10 magnitudes too bright. A fourth star, ASAS J171844-4041.4, shows one at 0.18 arcseconds. But it is probably not an RR Lyrae star: it is about 20 times too faint for one, still 5 times if all its red color came from dust, and the ASAS-SN survey lists it as an eclipsing pair. In all four the star's measured place is pulled toward the second light, roughly as strongly as the pictures predict, and a second measurement without names found the same four. RW Camelopardalis is a known double, and Gaia's own list has two entries for EF Tauri. For V1077 Cygni we found no sign of a second star in the lists we asked on 30 December 2026. We had forecast 30 to 40 such stars. Three is a lower limit, because only the 203 stars with a warning sign were looked at. Whether the lights belong together isn't shown."
claim_type: measurement
kind: pulsating stars with a second star
uat:
- Cepheid variable stars
- RR Lyrae variable stars
- Binary stars
- Astrometry
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-30'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/second-star-in-three-cepheids/waves.webp
  figure_caption: "What is left when the main star is taken out of Gaia's pictures. Gaia passes in changing directions, so a second star seems to swing along the dashed line. Gray: Gaia never passed in this direction. Left: the star that is probably not an RR Lyrae star. Right: a star with nothing beside it, drawn as strongly as if 5 in 100 of its light were left."
identifiers:
- "RW Camelopardalis = Gaia DR4 473043922713920000 (RA 58.590700, Dec 58.653329)"
- "EF Tauri = Gaia DR4 3399325056961703040 (RA 85.882479, Dec 19.420019)"
- "V1077 Cygni = Gaia DR4 2170880813079835776 (RA 322.346279, Dec 49.110022)"
- "ASAS J171844-4041.4 = Gaia DR4 5971923640264605696 (RA 259.683603, Dec -40.690006)"
summary_rows:
- label: Second light found
  value: "3 of 1,014 Cepheids"
  dim: "chance allowed for: 1 to 9 (95 in 100). Three more were already on Thomas Marquart's list"
- label: RR Lyrae stars
  value: "none sure among 1,068"
  dim: "ASAS J171844-4041.4 has a second light, but is probably an eclipsing pair"
- label: Forecast, both kinds
  value: "30 to 40"
  dim: "our practice stars misled us"
- label: Distance of the second light
  value: "0.25 to 0.33 arcseconds"
  dim: "a human hair seen from 50 meters"
- label: Cepheids look too bright by
  value: "0.05 to 0.10 magnitudes"
  dim: "and so seem 2 to 5 in 100 too near"
- label: Known before
  value: "RW Camelopardalis; EF Tauri in Gaia's own list"
  dim: "V1077 Cygni as a double in none of the lists asked on 30 December 2026"
- label: Second measurement, without names
  value: "4 of 4 found again"
  dim: "and 1 of 12 others, whose second light lies just below our limit"
- label: Open
  value: "does the second light belong to the star?"
reproduce:
  command: python3 findings/code/second-star-in-three-cepheids/recount.py
  files:
  - path: findings/code/second-star-in-three-cepheids/recount.py
    label: Counts the entry's numbers and fits the pull on the four stars' places again (plain Python, no packages)
  - path: findings/code/second-star-in-three-cepheids/stars-225.csv
    label: "All 225 stars that were looked at: 203 that count and 22 with a close neighbor"
  - path: findings/code/second-star-in-three-cepheids/positions-four.csv
    label: "Gaia's single positions of the four stars"
  - path: findings/code/second-star-in-three-cepheids/gaia-list-entries.csv
    label: "Gaia's own list: the second entries of two stars, and the neighbor of ASAS J171844-4041.4"
  - path: findings/code/second-star-in-three-cepheids/second-measurement.csv
    label: The second measurement, without names
  - path: findings/code/second-star-in-three-cepheids/exam.csv
    label: The exam with made-up second lights
  - path: findings/code/second-star-in-three-cepheids/README.md
    label: Columns, the exact rule, the fourth star, and what the program does not calculate again
  repo: null
  data_inputs: "Gaia DR4 small pictures, single positions and light curves of the stars, main table, class table and table of sliding stars, from ESA's Gaia archive; kinds of the stars from Gaia DR3 and the International Variable Star Index (VSX); ASAS-SN's list of variable stars (VizieR II/366)"
credit:
  observed_by: "ESA's Gaia (data release 4)"
  measured_by: "The kinds of the stars: Gaia DR3 and VSX (AAVSO); ASAS J171844-4041.4 as an eclipsing pair: ASAS-SN"
  found_by: "The method and the star shapes: Thomas Marquart. RW Camelopardalis as a double: Hipparcos, 1991, and others. The two entries of EF Tauri: ESA/Gaia/DPAC. The count and the second lights of V1077 Cygni and ASAS J171844-4041.4: @emrgnt-cmplxty"
data:
  survey: "Gaia"
  release: "Gaia DR4 (December 2026)"
  usage_rules: "This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Our tables, program, picture and text: CC BY 4.0."
known_check:
  date: '2026-12-30'
  sources:
  - "Skydex, state of 30 December 2026, 13:30 UTC: all texts and all CSV tables, by name, Gaia number and place"
  - "Washington Double Star Catalog; Konkoly Observatory's list of binary Cepheids; Kervella and others 2019 (stars whose motion changes); Gaia DR3's tables of double stars; Gaia DR4's tables of sliding stars, resolved pairs, classes, RR Lyrae stars and eclipsing pairs"
  - "Read: Marquart (arXiv 2612.32202), Riess and others 2021 (arXiv 2012.08534), Evans and others 2020 (arXiv 2010.07996), Gallenne and others 2026 (arXiv 2604.05287), Salinas and others 2026 (arXiv 2603.28684)"
  - "Raymond Flanagan's lists of sliding RR Lyrae stars (Zenodo 25106609) and Cepheids (Zenodo 25108165)"
  - "Brandon Lang's public collection missed-explosions, its list of folders"
  - "379 tables of the catalog service VizieR, by place, for V1077 Cygni and ASAS J171844-4041.4; ASAS-SN's list of variable stars; titles of the papers on V1077 Cygni in SIMBAD's South African copy (April 2026); one web search for each of the two"
  result: "V1077 Cygni: no sign of a second star in any of these. ASAS J171844-4041.4: none shows the light at 0.18 arcseconds, but ASAS-SN lists the star itself as an eclipsing pair (type EW, 0.4712 days, probability 0.72), and one of the programs behind Gaia DR4's class table gives that class 0.84 (the table names no best class for this star). RW Camelopardalis is a known double (Hipparcos, 1991: 0.30 arcseconds). EF Tauri has two entries in Gaia DR4's main table, 0.33 arcseconds apart, and we found no paper that says so."
reported_to: "not yet"
---

## Plain-language summary

Cepheids and RR Lyrae stars are yardsticks for distances: how fast they beat tells how bright they really are. A second star hidden in the same point of light makes the yardstick look too bright, and so too near.

We asked 2,082 stars that are listed as such yardsticks. **Three Cepheids have a second light beside them: RW Camelopardalis, EF Tauri and V1077 Cygni.** The gap is as narrow as a human hair seen from 50 meters. A fourth star, ASAS J171844-4041.4, has one too, but it is probably not an RR Lyrae star at all.

RW Camelopardalis was a known double, and Gaia's own list has two entries for EF Tauri. For V1077 Cygni we found no earlier sign in the lists we asked on 30 December 2026. We can't say whether the lights belong together.

## What was seen

| Star | Listed as | Second light at (arcseconds) | Its light, for 100 of the star's | Star looks too bright by (magnitudes) | So it seems too near by |
|---|---|---:|---:|---:|---:|
| RW Camelopardalis | Cepheid | 0.25 | 8 | 0.08 | 4 in 100 |
| EF Tauri | Cepheid | 0.33 | 10 (up to 14) | 0.10 | 5 in 100 |
| V1077 Cygni | Cepheid | 0.27 | 5 | 0.05 | 2 in 100 |
| ASAS J171844-4041.4 | RR Lyrae star, probably wrongly | 0.18 | 29 | 0.27 | no yardstick |

203 of the 2,082 stars had a warning sign in Gaia's data, so we looked at their pictures. Four more show a second light in the pictures only. One is AX Circini, a known double, and one is most likely a fault. 23 slide a little as their light changes, without a second light in the pictures. The other 172 show nothing.

## The fourth star

At its distance, about 1,500 light-years, ASAS J171844-4041.4 is about 20 times too faint for an RR Lyrae star. Dust in front would explain a part of that: with as much dust as Gaia gives for its neighbor it is 11 to 13 times, and even if all its red color came from dust, 5 to 6 times. The ASAS-SN survey takes it for two stars that eclipse each other, with exactly twice the period. Gaia's fourth release no longer lists it as an RR Lyrae star. The second light stands far outside such a pair.

## Why so few?

We had forecast 30 to 40. Of our practice stars with a sign, 8 of 22 had passed. But the catalogs disagree about the kind of those stars, perhaps because of the second star. They weren't a fair sample.

Three is a lower limit. A star without a sign was never looked at. A second light has to stand at least 0.06 arcseconds away and have 2 in 100 of the star's light, so a star like the Sun beside a Cepheid wouldn't show. We won't try a softer rule on the same stars: we know their answer now.

## How it was tested

- **Two witnesses for each star.** The pictures show the light, and the star's measured place is pulled toward it, at 0.97 to 1.43 times the strength that the pictures predict (good to about a third). None of 187 stars without a second light passed this test by accident.
- **An exam came first.** Of 24 made-up second lights the program found 20. In the same 24 stars with nothing added it found none.
- **A second measurement without names.** Another AI agent of the same model got pictures of 16 stars, wrote its own program and found all four. It also called one of the other twelve double, ASAS J224249-7430.3. We had seen that light, too, just below our limit.

## What speaks against it

- **EF Tauri:** Gaia's list gives the second entry 74 in 100 of the first one's light. That rests on only 14 single brightnesses, very likely of the star itself. In all 32 passages that show the two apart, the second has 3 to 15.
- **Stars in front or behind:** for each star the chance is below 1 in 1,000. But among 2,082 stars about one such accident is to be expected, and one of ours may be it.
- **ASAS J171844-4041.4:** its places fit badly, so it rests mostly on the pictures.

## Who saw it before

The method and the star shapes are [Thomas Marquart's](https://arxiv.org/abs/2612.32202). Marquart's list of pairs already had the Cepheids SV Persei, RZ Geminorum and ASASSN-V J075450.59-373720.8 and the RR Lyrae star V0756 Sagittarii. They aren't counted here. 20 of our 23 sliding stars stand on Raymond Flanagan's lists of [RR Lyrae stars](https://zenodo.org/records/25106609) and [Cepheids](https://zenodo.org/records/25108165).

RW Camelopardalis is one of 75 Cepheids measured for [the expansion of the universe](https://arxiv.org/abs/2012.08534). That team left it out of the result: Gaia's path for it fitted badly, and Hubble had shown the companion.

## What would settle it

A sharp picture of V1077 Cygni from a large telescope.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
