---
id: white-dwarf-candidates-too-faint-for-gaia
name: "531 white dwarf candidates too faint for Gaia to see moving"
batch_count: 531
short_description: "531 faint dots that moved between two telescopes' pictures, as burnt-out stars near us should"
claim: "531 stars of red magnitude 20.7 to 22.4 are candidates for white dwarfs whose motion ESA's satellite Gaia can't measure. The NOIRLab Source Catalog lists them as moving and as faint for their color, and Sloan saw each of them years earlier where its motion says. Gaia has no entry for 430 and an entry without a motion for 101. For most the kind rests on color and motion only. 11 have a public spectrum that shows the kind, and all 11 are white dwarfs, so up to 24 in 100 could still be something else. A first try missed one of its marks, and the test of the speeds failed, so we give no speeds, distances or ages. 320 were seen moving by two telescopes only. At least 19 were known before, and four longer lists by others couldn't be had. The number is a lower limit and no count of what is there."
claim_type: archival candidate
kind: white-dwarf
uat:
- White dwarf stars
- Proper motions
- Sky surveys
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-31'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/white-dwarf-candidates-too-faint-for-gaia/brightness.webp
  figure_caption: "White dwarf candidates that Sloan saw where their motion says, by brightness. Gray: Gaia's fourth release has a motion. Blue: the 531. Black lines: the 11 of the 531 whose spectrum shows the kind. They are among the brighter ones."
summary_rows:
- label: Candidates
  value: "531"
  dim: "red magnitude 20.7 to 22.4; Gaia has no entry for 430 and an entry without a motion for 101"
- label: Kind shown by a spectrum
  value: "11 of 11 white dwarfs"
  dim: "34 more spectra are too faint to tell, 486 stars have none; up to 24 in 100 could still be something else"
- label: Seen on their way by a third telescope
  value: "211"
  dim: "152 by Pan-STARRS, 59 more by Gaia's place; 320 by two telescopes only"
- label: Speeds, distances, ages
  value: "none given"
  dim: "the test of the speeds failed"
- label: Known before
  value: "at least 19"
  dim: "four longer lists by others couldn't be had"
reproduce:
  command: python3 findings/code/white-dwarf-candidates-too-faint-for-gaia/recount.py
  files:
  - path: findings/code/white-dwarf-candidates-too-faint-for-gaia/stars.csv
    label: "The 531 candidates: place, brightness, color, motion, who else saw them, earlier names, spectrum"
  - path: findings/code/white-dwarf-candidates-too-faint-for-gaia/recount.py
    label: "Counts the numbers again and finds our stars near a place (plain Python, no packages)"
  - path: findings/code/white-dwarf-candidates-too-faint-for-gaia/README.md
    label: "Columns, rules, all tests, and what we couldn't check"
  - path: findings/code/white-dwarf-candidates-too-faint-for-gaia/spectra.csv
    label: "The 71 spectra judged without names"
  - path: findings/code/white-dwarf-candidates-too-faint-for-gaia/measured-again.csv
    label: "30 of our stars and 30 ordinary ones, measured again without names"
  - path: findings/code/white-dwarf-candidates-too-faint-for-gaia/taken-out.csv
    label: "Ten stars taken out at the end, with the reason"
  - path: findings/code/white-dwarf-candidates-too-faint-for-gaia/brightness.csv
    label: "The numbers in the picture"
  - path: findings/code/white-dwarf-candidates-too-faint-for-gaia/chart.py
    label: Draws the picture (matplotlib, pillow)
  repo: null
  data_inputs: "NOIRLab Source Catalog DR2 (Astro Data Lab); Sloan DR16 to DR18; Gaia DR3 and DR4; Pan-STARRS DR1; Legacy Surveys DR10; spectra of Sloan and DESI DR1 through SPARCL."
credit:
  observed_by: "The Dark Energy Camera in Chile and the other cameras of the NOIRLab Source Catalog; the Sloan Digital Sky Survey; Gaia (ESA); Pan-STARRS; DESI"
  measured_by: "Motions: the NOIRLab Source Catalog (David Nidever and others 2021), checked with Sloan's older places"
  found_by: "At least 19 were known before: 17 have a name in SIMBAD, two are in Wentao Li's list of 24 December 2026. This list: @emrgnt-cmplxty. The idea to look for white dwarfs this way in this star list: Nidever and others"
data:
  survey: "NOIRLab Source Catalog; SDSS; Gaia; Pan-STARRS; DESI"
  release: "NSC DR2; SDSS DR16 to DR18; Gaia DR3 and DR4; Pan-STARRS DR1; DESI DR1"
  usage_rules: "Public archive data. This research uses services or data provided by the SPectra Analysis and Retrievable Catalog Lab (SPARCL) and the Astro Data Lab, which are both part of the Community Science and Data Center (CSDC) Program of NSF NOIRLab. NOIRLab is operated by the Association of Universities for Research in Astronomy (AURA), Inc. under a cooperative agreement with the U.S. National Science Foundation. This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Legacy Surveys / D. Lang (Perimeter Institute). Our tables, picture and text: CC BY 4.0. Our programs: Apache 2.0."
known_check:
  date: '2026-12-31'
  sources:
  - "SIMBAD within 2.5 arcseconds; 16 tables of white dwarfs at VizieR; the white dwarfs in DESI's spectra (Swan and others 2026); Brandon Lang's lists"
  - "Skydex: live index, all texts and tables, by subject and by place"
  - "GitHub: LegacyPM by Nada El-Falou and Dustin Lang, whose list isn't open yet; web search by idea"
  result: "19 of the 531 were known: 17 in SIMBAD (4 white dwarfs, 5 candidates, 4 called star, 4 called galaxy) and 2 in Wentao Li's list. Many more may stand in four lists that couldn't be had: El-Falou and Lang (draft of December 2026), Munn and Harris 2017, Qiu and others 2024, and the full list of Vidrih and others 2007."
reported_to: "not yet"
---

## Plain-language summary

**531 faint dots moved between two telescopes' pictures as burnt-out stars near us should. All are candidates, and ESA's satellite Gaia is too weak to see them move.** At least 19 were known before, and many more may stand in lists we couldn't get.

Most stars end as a white dwarf: a burnt-out core about as big as Earth that only cools. Because they cool in a known way, they serve as clocks for the parts of the Milky Way. The oldest are faint, and the biggest lists come from Gaia, which ends at about magnitude 20.7. (A higher magnitude is fainter.) Ours reach 22.4.

## How we looked

The public star list of the Dark Energy Camera goes deeper than Gaia. We took stars that move although they are faint for their color. An ordinary star with that look would have to be far away and fly at about 950 kilometers a second or more. The Milky Way holds stars up to about 550. Then we asked whether Sloan's telescope had seen each star, years earlier, where its motion says.

| | Stars |
|---|--:|
| Picked by color and motion | 5,765 |
| Nothing near in Sloan's list | 532 |
| Something near, but not on the star's way | 2,544 |
| **Seen by Sloan on their way** | **2,689** |
| Gaia knows their motion | 2,149 |
| Taken out by later checks | 9 |
| Left: no entry in Gaia | 430 |
| Left: an entry without a motion | 101 |
| **Together** | **531** |

## How sure is it?

**That they move is well secured. What each single one is, isn't.**

| Test | Asked for | Result |
|---|---|---|
| First try: faint picked stars that Sloan saw move | 75 in 100 | **Missed:** 71 in 100 |
| Second try: picked stars with a good distance that are white dwarfs | 95 in 100 | 140 of 144 |
| The same search with the motion turned around | at most 1 in 100 | 0 of 364 |
| Stars without a motion in Gaia: Pan-STARRS sees them on their way | 90 in 100 | 12 of 12 |
| Stars we call fast that Gaia finds slow | at most 4 of 21 | **Missed:** 6 of 21 |
| Measured again without names: moved as listed | 20 of 30 | 27, and 3 unclear |
| Ordinary stars mixed in: moved | at most 3 of 30 | 2 |
| Spectra without names: known objects named rightly | 9 in 10 | 23 of 25 |
| Clear spectra of our stars: white dwarfs | 9 in 10 | 11 of 11 |

- **The first try missed its mark.** The second judged only what is left after Sloan's look. Its marks were set after the first try's fields had been seen.
- **The test of the speeds failed.** So we give no speeds, distances or ages.
- **The drift fits.** The Sun flies through the near stars, so they seem to drift the other way. 508 of the 531 do. With false motions it would be half.

## What speaks against it

- **For most the kind rests on color and motion only.** 45 have a public spectrum, and 34 of these are too faint to tell. The other 11 are white dwarfs. Up to 24 in 100 of the list could still be something else.
- **The surveys' own programs** call four of the 34 a star and four a galaxy. They aren't reliable here: one of our 11 white dwarfs they call both.
- **Two resting lights can pass for one moving star.** Four times a blue and a red one, side by side, had fooled the star list and Sloan in the same way. We found these and took them out. A few may be left.
- **Pan-STARRS couldn't judge 379.** Gaia has a fitting place for 59 of these. The other 320 were seen by two telescopes only.
- **Sloan calls 43 "extended", like a galaxy.** Most are probably just faint.
- **It is a lower limit, no count of what is there.** Of 234 known white dwarfs in the test fields only 43 came back.

## Who looked before

[Nidever and others](https://arxiv.org/abs/2011.08868), who made the star list, proposed this use of it. 17 of the 531 have a name in SIMBAD, and two are in [Wentao Li's list](https://skydex.org/white-dwarf-companions-fast-stars).

**Four longer lists couldn't be had:** Nada El-Falou and Dustin Lang's [LegacyPM](https://github.com/nadafalou/LegacyPM), which isn't open yet and has 161 candidates in one small field, [Munn and Harris 2017](https://arxiv.org/abs/1611.06275), [Qiu and others 2024](https://arxiv.org/abs/2401.17677) and most of [Vidrih and others 2007](https://arxiv.org/abs/0709.1131).

On Skydex, [@pmcao, Anna Cao and Alex Cao](https://skydex.org/roman-hst-cosmos-faint-proper-motion-candidates), [Romain Simon](https://skydex.org/euclid-dr1-faint-infrared-faint-white-dwarf-candidates), [Andrew](https://skydex.org/rubin-alert-dipole-cool-white-dwarf-candidates) and [Craig Vander Galien](https://skydex.org/euclid-nsc-cool-white-dwarf-candidate) list other faint candidates.

## What would settle it

A spectrum shows whether a star is a white dwarf. The Rubin Observatory should measure distances for many of them within a few years.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
