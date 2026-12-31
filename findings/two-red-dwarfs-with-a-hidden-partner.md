---
id: two-red-dwarfs-with-a-hidden-partner
name: "Two red dwarfs that seem to circle a hidden partner every 4.9 and 3.4 hours"
batch_count: 2
short_description: "J1150+5218 and J1734+1347 race, spin and flicker in one rhythm. Most likely a white dwarf. One speed each so far"
claim: "Two faint red dwarfs, J1150+5218 and J1734+1347, seem to circle a hidden partner every 4.883 and 3.379 hours. In DESI's spectra they race away from us at 233 and 213 km/s but hardly move across the sky, their lines are smeared about as much as one turn per orbit should smear them, and their light in Gaia and ZTF goes up and down twice per orbit. The partner has at least about 0.8 Suns in J1150+5218 and 0.6 to 0.9 Suns in J1734+1347 if the pair as a whole moves like an average star near the Sun. With the most careful assumptions it is only 0.42 and 0.23 Suns. Most likely it is a white dwarf, and in J1734+1347 we see its blue light. A neutron star isn't ruled out. Each star has a single measured speed; the swing back is not measured. They are two of seven such stars among 213,312 red dwarfs in DESI Data Release 1. The other five were published before by others, which checks the method. Gaia DR4 gives neither star a final class. But of its scores the highest is 'pulled out of shape by a partner', with 0.88 for J1150+5218 and 0.52 for J1734+1347. Next comes 'spots or flares' with 0.33 and 0.30. We found nobody who has followed that up with a speed, an orbit or the kind of partner, and no list of pairs we asked on 31 December 2026 holds them. Our part is the high speed, the smeared lines and the light on one orbit, the least weight of the partner, and the white dwarf's blue light in J1734+1347."
claim_type: archival candidate
kind: red dwarf with a hidden partner
uat:
- Close binary stars
- Ellipsoidal variable stars
- M dwarf stars
- White dwarf stars
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-31'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/two-red-dwarfs-with-a-hidden-partner/light-over-one-orbit.webp
  figure_caption: "Pale: single measurements by Gaia and ZTF. Blue: their averages. Each star brightens twice per orbit, as if we saw an egg from the side, then from its end. Orange: DESI's exposure"
coords:
  ra_deg: 177.538018
  dec_deg: 52.316251
identifiers:
- "J1150+5218 = Gaia DR3 792194455618063616 (RA 177.538018, Dec 52.316251)"
- "J1734+1347 = Gaia DR3 4542489388005637376 (RA 263.598195, Dec 13.799516)"
summary_rows:
- label: Speed away from us
  value: "233 km/s and 213 km/s"
  dim: "one moment each (J1150+5218, then J1734+1347)"
- label: Orbit
  value: "4.883 hours and 3.379 hours"
  dim: "twice the cycle of the light, the same in Gaia and ZTF"
- label: Partner at least
  value: "0.8 Suns; 0.6 to 0.9 Suns"
  dim: "most careful value 0.42 and 0.23. The red stars have 0.44 and 0.2 to 0.3"
- label: What it may be
  value: "most likely a white dwarf"
  dim: "its blue light is seen in J1734+1347. A neutron star isn't ruled out"
- label: Gaia DR4 before us
  value: "scores of 0.88 and 0.52 for 'pulled out of shape by a partner'"
  dim: "the highest of its scores for both, but no final class. Of the 213,312 only 24 have 0.5 or more"
- label: How many like them
  value: "7 of 213,312 red dwarfs"
  dim: "five of the seven were known before"
- label: Tests
  value: "48 of 60 made-up pairs found"
  dim: "0 of 1,241 red dwarfs that race sideways passed, and 0 of 3,000 ordinary ones"
- label: Open
  value: "does the speed swing back?"
reproduce:
  command: python3 findings/code/two-red-dwarfs-with-a-hidden-partner/check.py
  files:
  - path: findings/code/two-red-dwarfs-with-a-hidden-partner/check.py
    label: Works out the main numbers again (plain Python, no packages)
  - path: findings/code/two-red-dwarfs-with-a-hidden-partner/README.md
    label: "The rule, all tests, columns, and what the program doesn't count again"
  - path: findings/code/two-red-dwarfs-with-a-hidden-partner/seven.csv
    label: "All values of the seven stars"
  - path: findings/code/two-red-dwarfs-with-a-hidden-partner/light-two-stars.csv
    label: "Light of the two stars, Gaia and ZTF"
  - path: findings/code/two-red-dwarfs-with-a-hidden-partner/exams.csv
    label: "The 4,301 stars of the three tests"
  - path: findings/code/two-red-dwarfs-with-a-hidden-partner/second-red-dwarf-test.csv
    label: "Would a second red dwarf have been seen?"
  - path: findings/code/two-red-dwarfs-with-a-hidden-partner/chart.py
    label: Draws the picture
  repo: null
  data_inputs: "DESI Data Release 1 spectra (through SPARCL, NOIRLab), Gaia DR3 and DR4 (ESA Gaia archive), ZTF light curves (IRSA), Legacy Surveys brightnesses"
credit:
  observed_by: "DESI, Gaia (ESA), Zwicky Transient Facility, DESI Legacy Imaging Surveys"
  measured_by: "Sizes and weights of red dwarfs: Mann and others 2015 and 2019. Speeds of J1041+5004 used as a test: Raymond Flanagan 2026, from the Sloan survey"
  found_by: "'Pulled out of shape by a partner' as the highest score of both stars: Gaia DR4. Speed, spin and light on one orbit, the partner's least weight and likely kind: @emrgnt-cmplxty. Five known stars: Raymond Flanagan 2026 (two), Parsons and others 2015, Ren and others 2018, Xinghang Yu 2026. The cycle of J1150+5218: Gaia DR3, 2022"
data:
  survey: "DESI, Gaia, ZTF"
  release: "DESI Data Release 1. Gaia DR3 and DR4"
  usage_rules: "DESI Data Release 1 is CC BY 4.0. This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). ZTF: public data. Our tables, text and picture: CC BY 4.0. Our programs: Apache 2.0."
known_check:
  date: '2026-12-31'
  sources:
  - "Gaia DR3 and DR4: fast variables, spotted stars, eclipsing pairs, stars with a dark partner, class table"
  - "Gaia DR4: 18 tables of pairs and orbits (solutions for non-single stars, from places and from spectra), and its flag for them"
  - "VSX, SIMBAD, periodic stars of ZTF (Chen and others 2020), ATLAS variable stars, Ritter and Kolb's tight pairs, white dwarfs with red dwarfs in Sloan and LAMOST, Gaia's tidally stretched pairs (Gomel and others 2023)"
  - "DESI's list of white dwarfs and their partners (Swan and others 2026, arXiv 2609.04314)"
  - "Skydex, texts and tables of all entries; tables of Raymond Flanagan's notes at Zenodo; 5,780 collected texts of other groups"
  - "Web search, by idea and by name"
  result: "Gaia DR4 gives neither star a final class. But of its scores the highest is 'pulled out of shape by a partner', with 0.88 for J1150+5218 and 0.52 for J1734+1347. Next comes 'spots or flares' with 0.33 and 0.30. We found nobody who has followed that up with a speed, an orbit or the kind of partner. No list of pairs we asked holds either star, and Gaia DR4 has no orbit for them. The raw pieces were public: Gaia has listed the cycle of J1150+5218 since 2022 without a cause, and DESI's tables hold both speeds. Gaia also lists both as spotted stars with longer cycles. The other five of the seven were known: Flanagan 2026 (https://zenodo.org/records/25795595), Parsons and others 2015 (arXiv 1502.05723), Ren and others 2018 (MNRAS 477, 4641), Xinghang Yu 2026 (https://skydex.org/short-cycles-in-three-red-stars). We didn't ask NASA ADS or all tables of VizieR."
reported_to: "not yet"
---

## Plain-language summary

**Two faint red dwarfs, J1150+5218 and J1734+1347, seem to circle a hidden partner every 4.9 and 3.4 hours.** Most likely the partner is a white dwarf, the burnt-out core of a star. **They are candidates: each has only one measured speed, and its swing back isn't measured.** Gaia DR4 gives neither star a final class. But of its scores the highest is "pulled out of shape by a partner", with 0.88 for J1150+5218 and 0.52 for J1734+1347. Next comes "spots or flares" with 0.33 and 0.30. We found nobody who has followed that up with a speed, an orbit or the kind of partner.

**Our part:** three things fit one orbit. Both stars race away from us, but hardly move across the sky. Their spin smears their lines about as much as one turn per orbit should. And they brighten twice per orbit, as if pulled into an egg shape. We add the partner's least weight and, in J1734+1347, the white dwarf's blue light.

Of 213,312 red dwarfs in Data Release 1 of the DESI survey, seven do all three. Others had published five of them, a check of the method.

AI agents of one model made and checked this. No astronomer has checked it.

## What we measured

| | J1150+5218 | J1734+1347 |
|---|--:|--:|
| Speed away from us, at one moment | 233 km/s | 213 km/s |
| Speed across the sky | about 20 km/s | about 40 km/s |
| Orbit | 4.883 hours | 3.379 hours |
| Lines smeared by (expected) | 100 (110) km/s | 80 (88) km/s |
| Light goes up and down by | 7% | 6% |
| Weight of the red star | 0.44 Suns | 0.2 to 0.3 Suns |
| **Partner at least** | **0.8 Suns** | **0.6 to 0.9 Suns** |
| The same, most careful value | 0.42 Suns | 0.23 Suns |
| Distance | 1,800 light-years | 1,300 light-years |

*Bold: counts in where on its orbit DESI caught the star. Most careful: DESI caught its fastest moment, and the pair itself drifts like an old star.*

**Tests:** the program found 48 of 60 made-up pairs. None of 1,241 red dwarfs that race sideways passed, and none of 3,000 ordinary ones.

| Known before | Orbit in hours | Who had it before |
|---|--:|---|
| J1041+5004 | 2.240 | [Raymond Flanagan 2026](https://zenodo.org/records/25795595) |
| J1618+5604 | 2.445 | Raymond Flanagan 2026 |
| J0308-0054 | 4.463 | [Parsons and others 2015](https://arxiv.org/abs/1502.05723) |
| J1248+5408 | 3.577 | Ren and others 2018 (MNRAS 477, 4641) |
| J1021+0753 | 2.295 | [Xinghang Yu 2026](https://skydex.org/short-cycles-in-three-red-stars), the light cycle |

## What could the partner be?

- **Hardly a second red dwarf.** Put into the real spectra, as light as it could be, it gives 238 and 510 in our test. The real ones give 3 and 1, and 25 counts as a second star. We added this test after the answer. A fainter one fits only if the whole pair races at 120 km/s or more.
- **A white dwarf:** J1734+1347 shows blue light with broad hydrogen lines, about as much as a white dwarf of 8,000 to 10,000 K gives. J1150+5218 shows none clearly, so a white dwarf there must be cooler than about 8,000 K.
- **A neutron star isn't ruled out.** A tilted orbit makes the partner heavier.
- **No partner at all?** Old halo stars are as fast, and spots on a spinning star make cycles, too. But spots wander, and both lights kept their beat from 2014 to 2025.

## What speaks against it

- **One speed per star.** The swing back isn't measured.
- **By the words fixed beforehand, six of the seven, with these two, are only "close pair, kind of partner open".** The most careful weight isn't clearly above the red star's own.
- **J1734+1347 passed one step narrowly.** DESI had to look within 0.25 of a cycle from the brightest moment. It was 0.20 to 0.25, depending on telescope and program.
- **Gaia lists other cycles,** as for spotted stars: 13 hours for J1734+1347, 10 to 12 for J1150+5218. In its light neither stands out once the short cycle is taken out.
- **All seven move away from us.** Luck does that once in 64 tries.
- **Our program broke down once,** before any result was seen, and was repaired.
- **Flanagan's note lay among our files before the plan was fixed.** We overlooked it.

## Who looked before

**Only 24 of the 213,312 red dwarfs have a score of 0.5 or more for "pulled out of shape" in Gaia DR4, five of our seven among them.** It uses the same light as we do, so this is no separate proof. It gives no orbit, and no list of pairs we asked holds our two. Gaia has listed J1150+5218's cycle since 2022, and DESI's tables hold both speeds. The idea: [Mu and others 2022](https://arxiv.org/abs/2209.14023), [Qi and others 2024](https://arxiv.org/abs/2406.17340), [Brian Jordan](https://skydex.org/desi-dr1-gaia-dr4-compact-binary-survey), and Xinghang Yu's page, which led us to it.

## What would settle it

Six to eight short spectra in one night, with a 4-meter telescope. If the speed swings by 250 km/s or more to each side in step with the light, it is a pair. If it stays the same, we are wrong.

Made with AI agents. No journal has reviewed it.
