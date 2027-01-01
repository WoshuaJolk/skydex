---
# Copyright (c) 2026 Mars Projects LLC. Text, tables and pictures: CC BY 4.0. Code: MIT.
id: 145480-2005-tb190-moon-candidate
name: "A candidate moon of (145480) 2005 TB190"
short_description: "A faint dot beside a far-off icy world, in Hubble pictures of 2008 and Webb pictures of 2022: perhaps its moon"
claim: "Candidate moon, seen on two dates by two telescopes: a faint point with about 2% of the light of the trans-Neptunian object (145480) 2005 TB190 stands 0.25 arcsec northwest of it in all four Webb exposures of 28 November 2022 and 0.19 arcsec southeast of it in all four Hubble exposures of 5 May 2008. On 4 August 2010 Hubble showed no such point beyond 0.20 arcsec; closer in, at 0.12 arcsec, there is light of about the same brightness, perhaps the moon, perhaps leftover light of the world itself. Alone, the Hubble point of 2008 is weak evidence. No orbit is known yet."
claim_type: candidate
kind: trans-neptunian-satellite
uat: ["Trans-Neptunian objects", "Natural satellites (Solar system)"]
moving: true
discoverer: "Eric Magvas (@ericmagvas)"
discovered_date: "2026-12-16"
viewer: data-plot
images:
  cutout: "findings/assets/145480-2005-tb190-moon-candidate/webb-2022.webp"
  cutout_label: "Webb, 28 Nov 2022. The world stood at the center; its own light is taken away. Full red: 36 times the noise"
  cutouts:
    - src: "findings/assets/145480-2005-tb190-moon-candidate/webb-2022.webp"
      label: "Webb, 28 Nov 2022. The world stood at the center; its own light is taken away. Full red: 36 times the noise"
      crosshair: [0.663, 0.270]
    - src: "findings/assets/145480-2005-tb190-moon-candidate/hubble-2008.webp"
      label: "Hubble, 5 May 2008, made the same way. Full red: 10 times the noise"
      crosshair: [0.379, 0.674]
    - src: "findings/assets/145480-2005-tb190-moon-candidate/hubble-2010.webp"
      label: "Hubble, 4 Aug 2010, made the same way: the light that is not counted. Full red: 8 times the noise"
      crosshair: [0.371, 0.456]
  crosshair: [0.663, 0.270]
  fov_arcsec: 0.9
  scale_label: "0.9 arcsec field, north up, east left"
coords:
  ra_deg: 358.92946
  dec_deg: -0.24729
  epoch_mjd: 59911.75589
identifiers:
  - "(145480) 2005 TB190"
  - "145480"
  - "2005 TB190"
summary_rows:
  - label: "Webb, 28 November 2022"
    value: "0.25 arcsec northwest"
    dim: "in all four exposures, moving with the world, 2.0% of its light"
  - label: "Hubble, 5 May 2008"
    value: "0.19 arcsec southeast"
    dim: "in all four exposures, moving with the world, 1.6 to 2.3% of its light"
  - label: "Hubble, 4 August 2010"
    value: "no such point beyond 0.20 arcsec"
    dim: "closer in, at 0.12 arcsec, light of about 2%, perhaps the moon, perhaps leftover light of the world itself; 41% of the round orbits that fit put the moon inside 0.20 arcsec"
  - label: "Other worlds with such a point, 2008"
    value: "1 to 3 of 22"
    dim: "similarly bright, without a known companion; 5 of the 22 show stronger light (see the Discussion)"
  - label: "Distance on the sky"
    value: "8,500 km in 2022, 6,500 km in 2008"
    dim: "on a round orbit probably 8,600 to 11,400 km from the world; not measured yet"
reproduce:
  command: "python3 findings/code/145480-2005-tb190-moon-candidate/measure_moon.py FOLDER_WITH_THE_PUBLIC_FILES"
  files:
    - path: findings/code/145480-2005-tb190-moon-candidate/README.md
      label: "What the files are and how to repeat the measurement"
    - path: findings/code/145480-2005-tb190-moon-candidate/measure_moon.py
      label: "Measures the point from the public files"
    - path: findings/code/145480-2005-tb190-moon-candidate/output.txt
      label: "Output of measure_moon.py"
    - path: findings/code/145480-2005-tb190-moon-candidate/epochs.csv
      label: "Place and brightness of the point at each date"
    - path: findings/code/145480-2005-tb190-moon-candidate/controls.csv
      label: "The same test on other worlds"
    - path: findings/code/145480-2005-tb190-moon-candidate/webb_other_worlds.csv
      label: "The 47 other bright worlds seen by Webb, from a separate analysis"
    - path: findings/code/145480-2005-tb190-moon-candidate/hubble_2008_other_worlds.csv
      label: "The 22 similarly bright worlds seen with the same Hubble camera and filter, from a separate analysis"
    - path: findings/code/145480-2005-tb190-moon-candidate/chart.csv
      label: "The numbers in the chart"
    - path: findings/code/145480-2005-tb190-moon-candidate/blind_searches.csv
      label: "Twenty blind searches of the raw pixels, ten for each telescope; seventeen of them cover this world"
    - path: findings/code/145480-2005-tb190-moon-candidate/output_reach120.txt
      label: "The Hubble parts of output.txt again, with all other worlds found"
  data_inputs: "Public files from MAST: Webb program 2418, observation 25 (NIRSpec IFU, prism); Hubble program 11113, U9YZ3001M to U9YZ3004M (WFPC2); Hubble program 11644, IB2K23QTQ, IB2K23QUQ, IB2K23QVQ, IB2K23QWQ (WFC3/UVIS)"
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope, program 2418, \"DiSCo-TNOs: Discovering the composition of the trans-Neptunian objects, icy embryos for planet formation\" (principal investigator Noemí Pinilla-Alonso). NASA/ESA Hubble Space Telescope, program 11113, \"Binaries in the Kuiper Belt: Probes of Solar System Formation and Evolution\" (Keith S. Noll), and program 11644, \"A dynamical-compositional survey of the Kuiper belt: a new window into the formation of the outer solar system\" (Michael E. Brown). Comparison worlds and stars: Webb programs 1231 (Guilbert-Lepoutre), 1364 (Bentz), 1538 (Gordon), 2550 (Markwardt), 3991 (Grundy), 4665 (Holler), 5940 (Wong) and 8976 (Belyakov); Hubble program 10800 (Noll)"
  measured_by: "Eric Magvas"
  found_by: "Eric Magvas. The idea came from Krishiv Thakuria's candidate moon of 2004 NT33; Thakuria's public programs had listed this world as one to look at again on 15 December 2026"
data:
  survey: "JWST NIRSpec IFU, HST WFPC2 and HST WFC3/UVIS"
  release: "Public MAST data: Webb jw02418-o025; Hubble U9YZ30 and IB2K23"
  usage_rules: "Public archive data. Credit NASA, ESA, CSA, STScI and the observing teams. Only measurements and small processed pictures are included."
known_check:
  date: "2026-12-29"
  sources:
    - "Johnston's Archive, asteroids with satellites: 662 objects with 685 companions, state of 24 December 2026"
    - "JPL's list of small-body satellites, 537 entries, 29 December 2026"
    - "Central Bureau Electronic Telegrams, list to no. 5797, 29 December 2026"
    - "49 papers, theses, talks and data sets that use Webb program 2418: 32 read in full, 17 in summary only (29 December 2026)"
    - "arXiv: 1,409 titles of its section on planets (astro-ph.EP), September to December 2026, and the 60 newest abstracts with the words trans-Neptunian or Kuiper belt"
    - "Skydex, all 3,414 entries of 29 December 2026"
    - "By name, right before publication on 29 December 2026: arXiv, Crossref, Zenodo and SIMBAD. ADS, OpenAlex and the list of binaries at Lowell Observatory could not be searched"
    - "Krishiv Thakuria's public repository wonder on GitHub, 29 December 2026"
  result: "None names a companion of this world, and none of the 32 papers read in full gives a limit for one. Krishiv Thakuria's public programs of 15 December 2026 already single this world out, among six, for a second look; they state no result and claim no moon. Not found means not found in these places."
reported_to: "Central Bureau for Astronomical Telegrams (CBAT), by e-mail, 29 December 2026"
viewer_data:
  plot:
    made_from: {"file": "findings/code/145480-2005-tb190-moon-candidate/chart.csv", "x": "east_mas", "y": ["north_mas"], "err": "error_mas", "by": "shown_as"}
    mode: "scatter"
    x_label: "East of the world, in thousandths of an arcsecond (east is left)"
    y_label: "North of the world, in thousandths of an arcsecond"
    invert_x: true
    series:
      - label: "Webb, 28 Nov 2022, four exposures (one of the analyses)"
        style: points
        points:
          [[-154.6, 213.2, 10], [-147.2, 211, 10], [-146.9, 211.3, 10], [-147.7, 209.1, 10]]
      - label: "Hubble, 5 May 2008, four exposures together"
        style: points
        points:
          [[109, -157, 10]]
      - label: "The world itself"
        style: points
        points:
          [[0, 0]]
      - label: "A background star would have moved like this for Webb"
        style: points
        points:
          [[-281.1, 93.1], [-194.5, 170.4], [-105.5, 249.6], [-18.9, 326.9]]
      - label: "Hubble, 4 Aug 2010: no point of 2% outside this circle"
        style: points
        points:
          [[0, 200], [52, 193], [100, 173], [141, 141], [173, 100], [193, 52], [200, 0], [193, -52],
           [173, -100], [141, -141], [100, -173], [52, -193], [0, -200], [-52, -193], [-100, -173], [-141, -141],
           [-173, -100], [-193, -52], [-200, 0], [-193, 52], [-173, 100], [-141, 141], [-100, 173], [-52, 193]]
      - label: "Hubble, 4 Aug 2010: light that is not counted"
        style: points
        points:
          [[116, 40, 11]]
---

## Plain-language summary
Beside an icy world about 460 km wide, 46 times as far from us as the Sun, a faint dot shows in Webb pictures of 2022 and, on the opposite side, in Hubble pictures of 2008. It may be its moon. The Hubble dot of 2008 alone is weak evidence, in 2010 Hubble showed only doubtful light closer in, and no astronomer has checked it yet, so it is a candidate.

## Introduction
(145480) 2005 TB190 is 464 ± 62 km wide ([Santos-Sanz et al. 2012](https://doi.org/10.1051/0004-6361/201118541)) and never comes closer to the Sun than 46 au. The idea for this search came from [Krishiv Thakuria's candidate moon of 2004 NT33](https://skydex.org/2004-nt33-companion). Thakuria's [public programs](https://github.com/Krishiv-Thakuria/wonder/blob/af7c13ef9b4f1c0a0c35fb416c132de10667e20c/discover-a-previously-unknown-moon-orbiting-a-dwarf-planet-o/leads.py) of 15 December 2026 already single out this world, among six, for a second look; they state no result and claim no moon.

## Methods
The pictures are public, planned by other teams: Webb program 2418 (Noemí Pinilla-Alonso; NIRSpec prism, four exposures of 350 s), Hubble program 11113 (Keith S. Noll; WFPC2, four of 260 s) and Hubble program 11644 (Michael E. Brown; WFC3, four of 129 s). From each exposure the world's own light, modeled on other worlds, was taken away, and the rest was searched.

**Webb.** On 16 December 2026 a blind search of 92 coded visits gave 13 finds: eleven of the 19 worlds with a known moon, Thakuria's candidate and this one, the weakest. A dozen more analyses of the same four exposures followed. One tried only to refute the moon: none of 16 other explanations written down first fits, but one visit cannot exclude a rare reflection that follows the world, or a flaw nobody thought of. Twelve more blind searches of these exposures (29 December 2026) all find the point again, within 0.05 arcsec. In ten, 0 to 12% of the other worlds without a known or claimed companion show light as strong (flawed pictures left out), so strength alone doesn't make a moon.

**Hubble 2008.** Before these pictures were opened, a rule was fixed for the point's place, strength and brightness. The allowed zone, worked out as if the faint light of 2010 were the moon, covered 61% of the ring searched, so the place alone proves little. Then a search looked at this world under code among 59 others, 41 of them with an artificial moon. It marked the point, 37 of the 41 artificial moons and one of the 18 worlds without. Of seven more (29 December 2026), five find the point again; in two, the strongest light is within 0.05 arcsec of the world itself.

## Results
| | Webb, 28 November 2022 | Hubble, 5 May 2008 |
|---|---|---|
| Place beside the world (± 0.01) | 0.147 arcsec west, 0.207 north | 0.109 arcsec east, 0.157 south |
| Share of the world's light | 2.0% (4.2 magnitudes fainter); 1.6 to 3.6% over 26 analyses | 1.6 to 2.3% over eleven analyses (4.1 to 4.5 magnitudes fainter) |
| Strength | 11 to 22 times the noise in each of four colors | 6 to 10 times the noise |
| Other worlds | 47 bright ones, same offset in the telescope's frame: 0.33% of their light at most (weighted mean) | 22 from half to twice as bright: five reach this strength |

What speaks for a moon is the point itself, in all eight exposures of 2008 and 2022 (Webb 8.6 to 10.9 times the noise, Hubble 2.6 to 4.8). It moves with the world and not with the stars, by 0.35 arcsec during Webb's visit and 0.6 during Hubble's. In Webb's pictures it is as sharp as the world itself and stays at the same distance at every wavelength from 1 to 2.3 microns, while a trick of the light would move outward. Two more blind analyses of 2008 have their strongest point at the same place, but call it weak to moderate: it ranks 21st and 31st among 156 visits.

On the sky it stood 8,500 km from the world in 2022 and 6,500 km in 2008. If it is a moon on a round orbit, it is probably 8,600 to 11,400 km from the world; orbit, period and mass are not known yet. It would be about 66 km wide if it reflects light as well as the world does (47 to 105 km if twice or 0.4 times as well).

## Discussion
What speaks against it:

- On 4 August 2010 Hubble showed no such point beyond 0.20 arcsec; 41% of the round orbits that fit put the moon closer in, and 25 to 30% would have escaped Hubble. At 0.12 arcsec all four exposures show light: about 2% of the world's, 7 to 9 times the noise (the point of 2008: 6.5 in the same program). It may be the moon. But this close in, six of 24 other worlds show about 2%, too, one at 10 times the noise, five at 3 to 5. At the distance of the 2008 point, 2 of 21 do. So I don't count it. In one analysis the world's image was stretched, but allowing for that leaves the light.
- One more public visit exists: Gemini North with adaptive optics, 23 June 2007. A first analysis gave no usable answer.
- 90 worlds were searched with Webb; among so many, one may show a false point by chance. And the place of 2022 was known when the pictures of 2008 were searched.
- Program 11113 looked for companions and found several, but reported none for this world.
- Of 22 similarly bright worlds without a known companion, seen with the same Hubble camera and filter (programs 11113 and 10800), five show stronger light in the strictest analysis; in three it keeps its place, and in one it is as sharp (a rule added after seeing the pictures). So 1 to 3 of 22 show such a point; another analysis finds none. In the five blind searches that find the point again, 10 to 21% of all worlds without a known companion show light as strong. So alone it is weak evidence.
- In Webb's pictures the point has the world's color within the errors, as a reflection inside the telescope would. But none of the 47 bright worlds shows light at that offset in all four exposures: at most 0.04% in the weakest, here 1.7%. Single exposures can be flawed (up to 9%). Six test stars, one of them in the same camera mode, show 0.6% at most. Three much fainter targets show more, but broad or unsteady.
- No astronomer has checked the result yet.

What would settle it: two new looks 7 to 10 days apart. About four pictures within a month would weigh this world.

## Corrections
- 1 January 2027: The light of 2010 is now in the claim, summary, chart and pictures (was: not seen). On a round orbit the distance is probably 8,600 to 11,400 km (was: 7,500 to 12,000). Alone, the Hubble point of 2008 is weak evidence. Added: nineteen blind searches, a printout with all other worlds found. README: `measure_moon.py` missed other worlds in 28 of 109 Hubble visits and read excerpts of Webb's files; its error for Webb's places is too small. The places and the 2% stay.
- 1 January 2027: my name now stands without the middle name.
