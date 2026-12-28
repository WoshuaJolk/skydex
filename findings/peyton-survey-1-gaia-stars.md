---
id: peyton-survey-1-gaia-stars
name: Peyton-1 (Gaia DR4 4379409552792501376)
batch_count: 15
short_description: An unseen object at least as heavy as the Sun bent a star's light in 2017, and 14 more stars that changed
claim: 'The 35% brightening of Peyton-1 in September 2017, first listed by J. J. Kim, and the odd motion of this star are one microlensing event: Gaia''s positions give an Einstein radius of 2.89 (2.77 to 3.01) mas and a candidate lens of about 2.0 (1.5 to 3.1) solar masses, above 1.2 at 97.5% confidence, with at least 0.8 of them dark. Of the 14 other stars, eight (six candidate lensing events and two stars that dimmed) are on no earlier list that we could find; the others are credited to those who had them first.'
claim_type: new discovery
status: candidate
kind: gravitational-microlensing
uat:
- Gravitational microlensing
- Compact objects
- Variable stars
- Time domain astronomy
moving: false
discoverer: Jason Peyton (@ogiebo-survey), with Claude (Anthropic)
discovered_date: '2026-12-24'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys:
  - ps1
  - dss2
  scale_label: null
  figure: findings/assets/peyton-survey-1-gaia-stars/peyton-1.webp
  figure_caption: 'Peyton-1: (a) light, (b) shift of its position, (c) a lens on other dates and beside other stars, (d) allowed masses of the lens.'
coords:
  ra_deg: 253.64526
  dec_deg: -1.22839
  epoch_mjd: null
identifiers:
- Gaia DR4 4379409552792501376 = Peyton-1
- Gaia DR4 2995576720721521280 = Peyton-2
- Gaia DR4 5580352296461827584 = Peyton-4
- Gaia DR4 4106769770557398016 = Peyton-16
- Gaia DR4 5961558745953829504 = Peyton-17
- Gaia DR4 1788288253067533056 = Peyton-20
- Gaia DR4 5979317993343609600 = Peyton-21
- Gaia DR4 5207607890321466368 = Peyton-23
- Gaia DR4 4097064823734357504 = Peyton-25
- Gaia DR4 4093364009403975424 = Peyton-28
- Gaia DR4 5349835281354726656 = Peyton-29
- Gaia DR4 1824373984240966528 = Peyton-30
- Gaia DR4 476266041536036864 = Peyton-33
- Gaia DR4 4060643711567349888 = Peyton-34
- Gaia DR4 4121020502040420864 = Peyton-36
- TYC 5360-1167-1 = Peyton-2
summary_rows:
- label: event
  value: peak Sep 17, 2017 ± 1 day · Einstein time 72.5 ± 1.6 d · closest approach 0.99 Einstein radii
  dim: seen by Gaia, ASAS-SN, ATLAS and NEOWISE · the same rise in all colors
- label: positions
  value: 69 passes · chi-square 525 without a lens, 34 with it
  dim: the positions alone give Sep 18, 2017 ± 10 days
- label: lens
  value: Einstein radius 2.89 (2.77 to 3.01) mas · mass 2.0 (1.5 to 3.1) Suns
  dim: if every parallax vector is equally likely; the parallax is not clearly seen, so there is no firm upper limit
- label: lens, second study
  value: 3.3 (2.3 to 5.6) Suns with the same assumption, up to 5.4 with others
  dim: Exploring the Universe, December 22, 2026, independent of ours and two days earlier
- label: Peyton-2
  value: TYC 5360-1167-1 · dips in 2001 and 2005, again and again since September 2018, and four of 9 to 27% since October 2026
  dim: the last four began 13, 26 and 26 days apart, perhaps by chance; if not, the next begin around December 28, 2026 and January 10, 2027
- label: on no earlier list
  value: '6 lens-like rises: Peyton-4, 16, 23, 25, 28, 29 · 2 that dimmed: Peyton-30, 34'
  dim: automatic catalogs had flagged three of them (16, 25 and 30)
- label: listed by others first
  value: 'Peyton-17 and 21: Alan Shortz (October 31, 2026) · Peyton-20: Medford et al. (January 2022) · Peyton-33 and 36: Yuriy Kochenin (December 12, 2026)'
  dim: our first version had missed these five
- label: Peyton-4
  value: lens of 1.01 (0.82 to 1.21) Suns if dark · Einstein radius 1.71 (1.41 to 2.02) mas · June 2019
  dim: probably too faint for an ordinary star of that mass
- label: paper
  value: alphaXiv 2612.peyton-survey-unseen-lens-dusty-star-oddities
  dim: version 5 of December 27 · not peer reviewed · written by Claude, an AI model
viewer_data:
  export_pill: Peyton-1 · Sep 2017
  plot:
    mode: timeseries
    title: 'Peyton-1: light in 2017 and the lens model'
    x_label: Days from September 17, 2017
    y_label: Brightness, normal = 1
    y_ref: 1
    series:
    - label: Model of a gravitational lens
      color: '#94a3b8'
      style: line
      points:
      - [-188.6, 1.022]
      - [-182.3, 1.024]
      - [-176.0, 1.026]
      - [-169.7, 1.029]
      - [-163.5, 1.032]
      - [-157.2, 1.036]
      - [-150.9, 1.04]
      - [-144.6, 1.044]
      - [-138.3, 1.049]
      - [-132.0, 1.055]
      - [-125.7, 1.061]
      - [-119.5, 1.068]
      - [-113.2, 1.076]
      - [-106.9, 1.086]
      - [-100.6, 1.096]
      - [-94.3, 1.107]
      - [-88.0, 1.12]
      - [-81.7, 1.134]
      - [-75.4, 1.15]
      - [-69.2, 1.167]
      - [-62.9, 1.186]
      - [-56.6, 1.206]
      - [-50.3, 1.227]
      - [-44.0, 1.249]
      - [-37.7, 1.271]
      - [-31.4, 1.292]
      - [-29.3, 1.299]
      - [-27.2, 1.305]
      - [-25.1, 1.312]
      - [-23.1, 1.318]
      - [-21.0, 1.323]
      - [-18.9, 1.328]
      - [-16.8, 1.333]
      - [-14.7, 1.338]
      - [-12.6, 1.341]
      - [-10.5, 1.345]
      - [-8.4, 1.347]
      - [-6.3, 1.35]
      - [-4.2, 1.351]
      - [-2.1, 1.352]
      - [0.0, 1.352]
      - [2.1, 1.352]
      - [4.2, 1.351]
      - [6.3, 1.35]
      - [8.4, 1.347]
      - [10.5, 1.345]
      - [12.6, 1.341]
      - [14.7, 1.338]
      - [16.8, 1.333]
      - [18.9, 1.328]
      - [21.0, 1.323]
      - [23.1, 1.318]
      - [25.1, 1.312]
      - [27.2, 1.305]
      - [29.3, 1.299]
      - [31.4, 1.292]
      - [37.7, 1.271]
      - [44.0, 1.249]
      - [50.3, 1.227]
      - [56.6, 1.206]
      - [62.9, 1.186]
      - [69.2, 1.167]
      - [75.4, 1.15]
      - [81.7, 1.134]
      - [88.0, 1.12]
      - [94.3, 1.107]
      - [100.6, 1.096]
      - [106.9, 1.086]
      - [113.2, 1.076]
      - [119.5, 1.068]
      - [125.7, 1.061]
      - [132.0, 1.055]
      - [138.3, 1.049]
      - [144.6, 1.044]
      - [150.9, 1.04]
      - [157.2, 1.036]
      - [163.5, 1.032]
      - [169.7, 1.029]
      - [176.0, 1.026]
      - [182.3, 1.024]
      - [188.6, 1.022]
    - label: Gaia, visible light
      color: '#3b82f6'
      style: points
      points:
      - [-44.5, 1.249, 0.0023]
      - [-44.4, 1.2459, 0.0019]
      - [-21.9, 1.3145, 0.0034]
      - [8.5, 1.3429, 0.0019]
      - [8.6, 1.3493, 0.001]
      - [133.8, 1.0518, 0.0038]
      - [185.1, 1.0223, 0.0022]
      - [185.3, 1.02, 0.0019]
    - label: ASAS-SN, medians of several days
      color: '#9ca3af'
      style: points
      points:
      - [-166.1, 0.974]
      - [-159.5, 1.092]
      - [-151.0, 1.037]
      - [-146.2, 1.03]
      - [-134.8, 1.043]
      - [-122.1, 1.039]
      - [-115.2, 1.03]
      - [-110.7, 1.045]
      - [-105.3, 1.126]
      - [-83.2, 1.102]
      - [-69.2, 1.206]
      - [-56.4, 1.237]
      - [-52.2, 1.216]
      - [-38.6, 1.28]
      - [-32.8, 1.27]
      - [-27.3, 1.323]
      - [-22.3, 1.3]
      - [-12.8, 1.279]
      - [-10.8, 1.399]
      - [148.9, 1.04]
      - [127.6, 1.129]
      - [134.4, 1.08]
      - [147.8, 1.024]
      - [153.8, 1.069]
      - [159.8, 1.024]
      - [164.7, 0.998]
      - [176.1, 1.017]
      - [183.1, 1.024]
    - label: WISE, 3.4 micrometers
      color: '#f97316'
      style: points
      points:
      - [-198.3, 1.003, 0.03]
      - [-31.3, 1.318, 0.029]
      - [166.5, 0.965, 0.03]
reproduce:
  command: See data_release_1/README.md in the repository; joint3.py fits light and positions together, and the notebook holds every step
  files:
  - path: findings/code/peyton-survey-1-gaia-stars/fifteen_stars.csv
    label: 'The 15 stars: position, what happened, lens fit, mass and who listed what first'
  - path: findings/code/peyton-survey-1-gaia-stars/peyton2_dips.csv
    label: The dips of Peyton-2 since September 2018
  - path: findings/code/peyton-survey-1-gaia-stars/peyton1_positions.csv
    label: Gaia DR4's position measurements of Peyton-1, as the archive gives them
  - path: findings/code/peyton-survey-1-gaia-stars/lens_fits.csv
    label: The lens fits of all 28 rises of the survey, known ones included
  - path: findings/code/peyton-survey-1-gaia-stars/lens_masses.csv
    label: Einstein radii and masses of seven lenses
  - path: findings/code/peyton-survey-1-gaia-stars/infrared_visits.csv
    label: Light of the stars on each visit of WISE, from the unTimely catalog
  - path: findings/code/peyton-survey-1-gaia-stars/ulens.py
    label: The model of light and positions
  - path: findings/code/peyton-survey-1-gaia-stars/joint3.py
    label: The joint fit
  - path: findings/code/peyton-survey-1-gaia-stars/README.md
    label: What the files and columns mean
  repo: https://github.com/ogienet/peyton-survey/tree/ba5ac375ec2354a4fcce1ee5f4966b05d7398a0b/data_release_1
  data_inputs: 'Public archives: Gaia DR4 epoch photometry and epoch astrometry (ESA), ASAS-SN Sky Patrol V3, ZTF, NEOWISE and unTimely (IRSA), ASAS-3; the ATLAS measurements of Peyton-1 are from Kim (2026), Zenodo 25308510, CC BY 4.0'
credit:
  observed_by: ESA Gaia; ASAS-SN; ATLAS; Zwicky Transient Facility; NASA WISE and NEOWISE; NASA TESS; ASAS-3
  measured_by: Claude (Anthropic, Claude Opus 5.6)
  found_by: 'Peyton-1 first listed by J. J. Kim (December 13, 2026); Peyton-2 noticed by two volunteers of Planet Hunters TESS (2021) and first studied by J. J. Kim (December 19, 2026); Peyton-17 and 21 first listed by Alan Shortz, Peyton-20 by Medford et al. and Peyton-33 and 36 by Yuriy Kochenin; the other eight by The Peyton Survey, started by Jason Peyton; search, code and text by Claude (Anthropic)'
data:
  survey: Gaia
  release: Gaia Data Release 4 (December 2, 2026)
  usage_rules: Public archive data; please acknowledge ESA Gaia, DPAC and the other surveys as they ask
known_check:
  date: '2026-12-25'
  sources:
  - Lists of lensing events and alerts of Gaia, OGLE, KMTNet, VVV and ASAS-SN and the MOA catalog of 2013, more than 110,000 entries
  - The Transient Name Server, and OGLE's list of eclipsing and other double stars of November 2026
  - The International Variable Star Index (VSX), and the ASAS-3 and Gaia lists of variable stars
  - All Skydex findings up to 2026-12-24, with the tables of the entries on these topics
  - 2,847 Zenodo records on such topics, 1,018 of them with their files
  - The full text of 48 recent papers
  - Projects on GitHub that search the same data, as far as we know of them
  - SIMBAD, within 5 arcseconds of every find (December 26, 2026, through its copy at Harvard)
  - 'Not checked: the alerts of MOA, which did not answer; one of three ZTF lists was read only in part'
  result: Peyton-1 was first listed by J. J. Kim (Zenodo, December 13, 2026) as a lensing event from its light, with the position record named as the next test; B. Jordan (Skydex, December 22, 2026) tested its positions for an unseen companion and flagged the orbit as a runaway of the fit; Exploring the Universe (GitHub, December 22, 2026) made a full study of the lens. J. J. Kim weighed it, too, in version 1.3 of the report (Zenodo, December 26, 2026), and finds it probably above 1.3 solar masses. Two volunteers of Planet Hunters TESS noticed dips of Peyton-2 in 2021, Carson Olafson and Yuriy Kochenin had it in lists of December 2026, and J. J. Kim (Zenodo, December 19, 2026) studied it first. Peyton-17 and 21 are among 50 infrared events of Alan Shortz (October 31, 2026), Peyton-20 is ZTF19aacmpke of Medford et al. (posted in January 2022), and Peyton-33 and 36 are in a list of Yuriy Kochenin (December 12, 2026). For the other eight we found no earlier report, though Gaia's classifier marks Peyton-16 and 25 as possible lensing, VSX lists Peyton-16 as a variable of unknown type, and a ZTF catalog lists Peyton-30 as semiregular.
reported_to: alphaXiv, 2026-12-24, version 5 on 2026-12-27 (paper, not peer reviewed)
---

## Plain-language summary
In September 2017 a faint blue star grew 35% brighter for some weeks, because something unseen passed in front of it and its gravity bent the star's light. The star also wobbled on the sky at that time, just as such a lens would make it do, which puts the weight of the unseen object at about two Suns: perhaps a neutron star, a black hole or a pair with a white dwarf in it.

## Introduction
Gaia Data Release 4 gives the brightness and position records behind its catalog. J. J. Kim listed the event of Peyton-1 first, from its light, and named the position record as the next thing to check. We make that check here, as Exploring the Universe did two days before us and Kim two days after our first version, and add 14 more stars from the same search.

## Methods
We looked for single rises and dips in Gaia's light curves and compared each star with a second telescope. We fitted a point lens to the light and, for Peyton-1, to its 69 position measurements. As controls we let the lens pass on other dates and fitted ten neighboring stars, which show nothing, and a second copy of the AI model measured Peyton-1 again from the raw data with programs of its own.

## Results
Steady motion fits the positions of Peyton-1 badly, with a chi-square of 525 for 64 degrees of freedom. The lens known from the light brings it down to 34, and the positions alone give the same date to within 10 days. An ordinary star as heavy as the lens would outshine everything seen there, and at least 0.8 solar masses must be dark. Peyton-2, a star with warm dust that Kim studied first, had also dimmed in 2001 and 2005. Eight of the other 13 stars are on no earlier list that we could find:

![The other thirteen stars. Others had listed Peyton-17, 20, 21, 33 and 36 first](findings/assets/peyton-survey-1-gaia-stars/thirteen-stars.webp)

## Discussion
The mass of Peyton-1 assumes a single lens, and because the parallax is not clearly seen it has a lower limit and no firm upper one. The best value also leans on the light of ZTF: without it a second fit gives 3.0 (2.0 to 5.3) solar masses. Some of the nine other rises rest on a few measurements, for Peyton-21, 25 and 28 the shape of the curve can't tell a lens from an outburst, and the colors of Peyton-29 would also fit an outburst. No professional astronomer has reviewed any of this. In 2027 the lens and Peyton-1 will be about 0.13 arcseconds apart, and a picture by Hubble or with adaptive optics would show whether the lens shines at all. The [paper](https://www.alphaxiv.org/abs/2612.peyton-survey-unseen-lens-dusty-star-oddities) has every test, and 22 more stars that others listed first. Of the 37 stars in all, 29 had been listed by others.

## Corrections
- 2026-12-24: first posted.
- 2026-12-25: credit added for Peyton-1 (Exploring the Universe), Peyton-2 (volunteers of Planet Hunters TESS, C. Olafson, Y. Kochenin), Peyton-17 and 21 (A. Shortz), Peyton-20 (Medford et al.), and Peyton-33 and 36 (Y. Kochenin), so eight stars and not 13 are on no earlier list. Peyton-2: version 1 had set aside real low nights as bad data; its dips since 2018 and the forecast are corrected. Grades: Peyton-17 and 25 are strong now, Peyton-16, 23 and 29 fair. The list of MOA that was read is the catalog of 2013, not its alerts.
- 2026-12-26: the table says that Peyton-36 stands in a second list of Y. Kochenin, of 5,229 stars, that Peyton-29 may be an outburst, and that a table of Kochenin's project has the infrared rise of Peyton-2, too. The mass of the lens of Peyton-1 leans on the light of ZTF, and the discussion says so now. SIMBAD was not down since December 20: its home has given only limited access since a security incident before that day. No find and no grade changed.
- 2026-12-27: the table names the infrared visit of Peyton-4 in October 2018 that does not fit the lens model, and says that the small share of magnified light of Peyton-23 comes from one fit. SIMBAD has answered now and names nobody who had one of them first and is not credited here. No find and no grade changed.
- 2026-12-27, later: J. J. Kim, too, has weighed the lens of Peyton-1, in version 1.3 of the report, of December 26 (doi:10.5281/zenodo.25662480), and is credited for it here. Version 5 of the paper says so. No find, no grade and no measured value changed.
