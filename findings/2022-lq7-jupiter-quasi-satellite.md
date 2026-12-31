---
id: 2022-lq7-jupiter-quasi-satellite
name: "A candidate quasi-moon of Jupiter: 2022 LQ7"
short_description: "A known asteroid turns out to loop around Jupiter while it orbits the Sun"
claim: "The asteroid 2022 LQ7, already known, is a candidate current quasi-satellite of Jupiter. All 200 covariance clones are in the state now and stay in it until the 10,000-year runs end. Older sightings found by Owen Colegrove stretch its track back to October 2011, and with them all copies have been in the state for at least about 3,700 years."
claim_type: new dynamical classification
kind: co-orbital body of Jupiter
uat:
  - Asteroid dynamics
  - Orbital resonances
moving: true
discoverer: "Paul Friend (@paulamihc)"
discovered_date: "2026-12-28"
viewer: figure
images:
  cutout: null
  figure: "findings/assets/2022-lq7-jupiter-quasi-satellite/figure.webp"
  figure_caption: "150 years of the path from 2022, turning with Jupiter so that Jupiter stays put."
coords:
  ra_deg: null
  dec_deg: null
identifiers: ["2022 LQ7"]
summary_rows:
  - label: Quasi-satellite now
    value: "200 of 200 orbit copies"
    dim: "Same with the orbit errors made ten times larger"
  - label: Angle from Jupiter
    value: "-52 to +55 deg"
    dim: "Best orbit, about 1,500 years either side of now"
  - label: Been there for
    value: "At least about 3,700 yr"
    dim: "All copies of Owen Colegrove's longer orbit; gravity only"
  - label: Nearest to Jupiter
    value: "1.6 au"
    dim: "Best orbit, within 3,000 years either side"
  - label: Tracked for
    value: "October 2011 to October 2022"
    dim: "2011, and probably May 2021, found by Owen Colegrove"
viewer_data:
  export_pill: "2022 LQ7, candidate quasi-moon of Jupiter"
  orbits:
    - { a: 5.168622, e: 0.578773, i: 19.5598, node: 332.6887, peri: 345.7774, label: "2022 LQ7", color: "#2a78d6" }
reproduce:
  command: "python3 findings/code/2022-lq7-jupiter-quasi-satellite/analyze.py"
  files:
    - path: findings/code/2022-lq7-jupiter-quasi-satellite/analyze.py
      label: "Clone runs, second integrator, no-Jupiter control and figure"
    - path: findings/code/2022-lq7-jupiter-quasi-satellite/qs_screen.py
      label: "Catalogue screen and quasi-satellite test"
    - path: findings/code/2022-lq7-jupiter-quasi-satellite/results.json
      label: "Every number from the clone runs"
    - path: findings/code/2022-lq7-jupiter-quasi-satellite/inner_planets.py
      label: "The state's age with the inner planets as separate bodies, for three orbits"
    - path: findings/code/2022-lq7-jupiter-quasi-satellite/inner_planets.json
      label: "Its results"
    - path: findings/code/2022-lq7-jupiter-quasi-satellite/2022_LQ7.json
      label: "JPL orbit and covariance, 2022 LQ7"
  data_inputs: "JPL Small-Body Database (query and orbit APIs, 28 December 2026); JPL DE440"
credit:
  observed_by: "Pan-STARRS 2 and the follow-up observers listed at the Minor Planet Center; CFHT, Pan-STARRS 1 and the Dark Energy Camera for the older pictures"
  measured_by: "Paul Friend, with AI help (Claude)"
  found_by: "The asteroid: its discoverers. Its quasi-satellite motion: Paul Friend, with AI help (Claude). The sightings of 2011 and 2021, and the slip in our program: Owen Colegrove (@emrgnt-cmplxty)"
data:
  survey: "JPL Small-Body Database; Minor Planet Center"
  release: "28 December 2026"
  usage_rules: "Public data; no survey pixels shown"
known_check:
  date: "2026-12-28"
  sources: ["Greenstreet et al. (arXiv:2309.06609)", "Pan & Gallardo (arXiv:2410.20015)", "Di Ruzza et al. (arXiv:2209.05219)", "Wajer & Krolikowska (arXiv:1206.0557)", "Shober et al. (arXiv:2405.08224)", "MNRAS stab063, staa1069, stad2697, stad3603", "Zenodo 24554629 (record page)", "Minor Planet Mailing List search", "Skydex", "web search"]
  result: "Not found named as a co-orbital of Jupiter. MNRAS stad2697 counts 22 compound cases at Jupiter without naming them in the article, and we could not open its supplementary data, so 2022 LQ7 could be listed there."
reported_to: "not yet"
---

## Plain-language summary

Quasi-moons orbit the Sun, but keep in step with a planet so closely that they seem to circle it. The known asteroid 2022 LQ7 appears to be doing this with Jupiter, and has been for at least about 3,700 years.

## Introduction

Jupiter already has more than a dozen published quasi-satellites, including comets such as 295P and P/2012 US27. New orbits are added all the time, so we screened the current catalogue again.

## Methods

We followed 17,464 catalogued bodies with orbits between 4.6 and 5.8 au for 1,500 years each way. A body was flagged if its mean longitude, measured from Jupiter's, was swinging back and forth through zero. For 2022 LQ7 we then ran 200 copies drawn from JPL's orbit errors for 10,000 years each way, and checked the best orbit with a second integrator (IAS15). The screen also flagged the eight quasi-satellites in Greenstreet et al.'s Table 2.

## Results

| | Orbit of 2022 | Longer orbit, 2011 only | Longer orbit, 2011 and 2021 |
|---|---|---|---|
| Copies that are quasi-satellites now | 200 of 200 | 200 of 200 | 200 of 200 |
| Shortest time in the state so far | 3,570 yr | 3,686 yr | 3,909 yr |
| Middle copy | 5,514 yr | 4,012 yr | 8,700 yr |

All copies stay in the state until the 10,000-year runs end. The longer orbits are [Owen Colegrove's](https://skydex.org/2022-lq7-jupiter-quasi-satellite#followup-older-sightings), and we ran them ourselves with the inner planets as separate bodies. Many copies were already in the state 10,000 years ago, so its full age is open.

With the orbit of 2022, it swings through Jupiter's longitude 27 times in 2,950 years. With Jupiter's gravity off, it does so once.

![150 years of the path, turning with Jupiter](findings/assets/2022-lq7-jupiter-quasi-satellite/figure.webp)

## Discussion

With Jupiter's gravity off, 2022 LQ7 still passes the simple flag, because its year is so close to Jupiter's that it only drifts slowly. The regular swinging, 27 passes against 1, is what shows Jupiter's hold.

Our first version rested on 147 days of sightings in 2022, and asked for older ones. Colegrove found them: a clear one in a CFHT picture of 24 October 2011, backed by Pan-STARRS pictures of that autumn, and a probable one of 2 May 2021. We measured the CFHT picture ourselves. There is a light at the stated place, about 8 times stronger than the noise. We haven't measured the others. Colegrove also finds that the asteroid probably moved like a Trojan behind Jupiter before this. We haven't checked that part.

Ding et al. (2023, MNRAS 526, 600) counted 22 bodies that switch between quasi-satellite and Trojan motion at Jupiter. The article does not name them and we could not open its supplementary data, so 2022 LQ7 may already be on that list.

A specialist's own integration would settle the classification.

## Corrections

- 2026-12-31: updated after Owen Colegrove's [follow-up](https://skydex.org/2022-lq7-jupiter-quasi-satellite#followup-older-sightings). Added the older sightings. Changed the time in the state from "at least 4,000 years" to "at least about 3,700 years". Fixed a slip in our program that Colegrove found: it set the starting speed with the inner planets' mass added to the Sun's, which made it three millionths too high. The main result is unchanged.
