---
id: peyton-survey-1-roman-galaxies
name: Peyton-42 (WISEA J032204.23-374155.2)
batch_count: 30
short_description: A blue arm that swings all the way around its galaxy, and 29 more odd galaxies in Roman's first public pictures
claim: The 30 oddest-looking galaxies among 62,633 brighter than magnitude 23 (F158) in two of the first public fields of the Roman Space Telescope, around Fornax A and Abell 3128, ranked by a neural network and chosen by an AI model. Eleven of the pictures show two or more galaxies close together. NED has 26 of them without a distance or description and none of the other four. All are candidates for a closer look.
claim_type: new discovery
status: candidate
kind: peculiar-galaxies
uat:
- Galaxy interactions
- Interacting galaxies
- Tidal tails
- Sky surveys
moving: false
discoverer: Jason Peyton (@ogiebo-survey), with Claude (Anthropic)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutouts:
  - src: findings/assets/peyton-survey-1-roman-galaxies/peyton-42.webp
    label: Peyton-42 · 13" wide · Roman, 0.6 to 2.1 micrometers (N up, E left)
  - src: findings/assets/peyton-survey-1-roman-galaxies/peyton-46.webp
    label: Peyton-46 · 13" wide · Roman, 0.6 to 2.1 micrometers (N up, E left)
  - src: findings/assets/peyton-survey-1-roman-galaxies/peyton-54.webp
    label: Peyton-54 · 18" wide · Roman, 0.6 to 2.1 micrometers (N up, E left)
  - src: findings/assets/peyton-survey-1-roman-galaxies/peyton-41.webp
    label: Peyton-41 · 18" wide · Roman, 0.6 to 2.1 micrometers (N up, E left)
  - src: findings/assets/peyton-survey-1-roman-galaxies/peyton-57.webp
    label: Peyton-57 · 15" wide · Roman, 0.6 to 2.1 micrometers (N up, E left)
  - src: findings/assets/peyton-survey-1-roman-galaxies/peyton-64.webp
    label: Peyton-64 · 17" wide · Roman, 0.6 to 2.1 micrometers (N up, E left)
  - src: findings/assets/peyton-survey-1-roman-galaxies/peyton-60.webp
    label: Peyton-60 · 14" wide · Roman, 0.6 to 2.1 micrometers (N up, E left)
  - src: findings/assets/peyton-survey-1-roman-galaxies/peyton-44.webp
    label: Peyton-44 · 11" wide · Roman, 0.6 to 2.1 micrometers (N up, E left)
  crosshair: false
  fov_arcsec: 13
  blink_surveys: []
  scale_label: null
  figure: findings/assets/peyton-survey-1-roman-galaxies/all-30-galaxies.webp
  figure_caption: Peyton-38 to 67, north up, fields 8 to 24 arcseconds wide. The straight lines in 41, 52, 53 and 67 are stray light.
coords:
  ra_deg: 50.5175
  dec_deg: -37.6986
  epoch_mjd: null
identifiers:
- WISEA J032200.09-371534.1 = Peyton-38
- WISEA J032108.50-372903.3 = Peyton-39
- WISEA J032506.43-370145.0 = Peyton-40
- WISEA J032424.64-371134.5 = Peyton-41
- WISEA J032204.23-374155.2 = Peyton-42
- WISEA J032255.03-373155.1 = Peyton-43
- WISEA J032306.06-365121.1 = Peyton-44
- WISEA J032328.31-371712.2 = Peyton-45
- SSTSL2 J032333.73-371853.4 = Peyton-46
- WISEA J032109.35-372530.1 = Peyton-47
- WISEA J032309.03-372818.2 = Peyton-48
- SSTSL2 J032149.65-370423.8 = Peyton-49
- GALEXMSC J032200.34-370951.5 = Peyton-50
- WISEA J032142.84-372923.7 = Peyton-51
- WISEA J033101.68-523311.4 = Peyton-52
- SSTSL2 J032947.94-522319.9 = Peyton-54
- WISEA J033152.81-522240.1 = Peyton-55
- WISEA J032931.48-522928.9 = Peyton-56
- WISEA J032912.42-523336.1 = Peyton-57
- GALEXMSC J032859.05-524248.5 = Peyton-58
- WINGS J032955.37-522628.4 = Peyton-59
- WISEA J033134.28-521140.6 = Peyton-60
- WINGS J033156.17-524515.7 = Peyton-62
- WISEA J032954.61-524241.8 = Peyton-63
- WISEA J033054.83-522635.3 = Peyton-64
- SSTSL2 J032958.24-523511.6 = Peyton-67
- Peyton-53, Peyton-61, Peyton-65 and Peyton-66 (not in NED)
summary_rows:
- label: lead object
  value: Peyton-42 · F158 = 19.3 · one blue arm that goes all the way around a bright core
- label: fields
  value: 14 in the field of Fornax A (program 1060) · 16 in the field of Abell 3128 (program 1061)
- label: crowded pictures
  value: 11 of 30 show two or more galaxies close together
  dim: distances unknown, so some may only lie on one line of sight
- label: in NED
  value: 26 without distance or description · 4 not at all
- label: left out
  value: a colliding pair and a jellyfish galaxy near the top of the ranking
  dim: NASA had shown them already
- label: paper
  value: alphaXiv 2612.peyton-survey-unseen-lens-dusty-star-oddities, Section 8
  dim: not peer reviewed · written by Claude, an AI model
viewer_data:
  export_pill: 30 galaxies · Roman
reproduce:
  command: 'See data_release_1/README.md in the repository: roman_cut.py, roman_embed.py and plate.py, and the notebook holds every step'
  files:
  - path: findings/code/peyton-survey-1-roman-galaxies/thirty_galaxies.csv
    label: 'The 30 galaxies: position, magnitude, NED name and description'
  - path: findings/code/peyton-survey-1-roman-galaxies/roman_strangest_3000.csv
    label: The 1,500 oddest-looking galaxies in each of the two fields
  - path: findings/code/peyton-survey-1-roman-galaxies/roman_cut.py
    label: Cuts the galaxies out of the mosaics
  - path: findings/code/peyton-survey-1-roman-galaxies/roman_embed.py
    label: Turns each picture into 640 numbers
  - path: findings/code/peyton-survey-1-roman-galaxies/plate.py
    label: Draws the color pictures
  - path: findings/code/peyton-survey-1-roman-galaxies/README.md
    label: What the files and columns mean
  repo: https://github.com/ogienet/peyton-survey/tree/ba5ac375ec2354a4fcce1ee5f4966b05d7398a0b/data_release_1
  data_inputs: 'Public archive: mosaics and source catalogs of Roman programs 1060 and 1061 at the Space Telescope Science Institute'
credit:
  observed_by: Nancy Grace Roman Space Telescope (NASA, STScI, Caltech/IPAC), programs 1060 and 1061
  measured_by: Claude (Anthropic, Claude Opus 5.6)
  found_by: The Peyton Survey, started by Jason Peyton; search, code and text by Claude (Anthropic)
data:
  survey: Nancy Grace Roman Space Telescope, first public images
  release: December 7, 2026
  usage_rules: Public archive data; credit NASA, STScI and Caltech/IPAC
known_check:
  date: '2026-12-24'
  sources:
  - NED
  - Lens candidates in Roman pictures (Lines 2026) and in Euclid Data Release 1 (Euclid Collaboration 2026)
  - All Skydex findings up to 2026-12-24
  - 2,847 Zenodo records on such topics, 1,018 of them with their files
  - The full text of 48 recent papers
  - SIMBAD, within 5 arcseconds of every find (December 26, 2026, through its copy at Harvard)
  result: None of the 30 came up as an odd galaxy. 26 are in NED under a plain name.
reported_to: alphaXiv, 2026-12-24, version 4 on 2026-12-27 (paper, not peer reviewed)
---

## Plain-language summary
NASA's new Roman Space Telescope released its first public pictures on December 7, 2026. We sorted more than 62,000 galaxies in two of its fields by how unusual they look and picked the 30 oddest: loops, hooks, a galactic letter S, and pairs that seem to be colliding.

## Introduction
A strange shape often means that a galaxy has met another one. NED has an entry for 26 of these 30 galaxies, but no distance and no description, and none for the other four.

## Methods
We cut out all 62,633 galaxies brighter than magnitude 23 in the F158 filter. The Zoobot network turned each picture into 640 numbers that describe its shape, and we ranked the pictures by their distance to the nearest neighbors in those numbers. We threw out groups made of glare and other camera effects, and an AI model (Claude) chose 30 by eye from the upper part of the list. There was no blind second look.

## Results
Eleven of the pictures show two or more galaxies close together, some of which seem to be colliding. The others are single galaxies with long arms or tails, off-center light or shapes for which we have no name. In the lead, Peyton-42, one blue arm goes all the way around a bright core. Positions, magnitudes and descriptions are in [thirty_galaxies.csv](https://github.com/macrogrants/skydex/blob/main/findings/code/peyton-survey-1-roman-galaxies/thirty_galaxies.csv).

## Discussion
The choice is a matter of taste and no measurement. We don't know the distances, so two galaxies in one picture may only lie on one line of sight. No professional astronomer has reviewed any of this. Spectra would give the distances and show which pairs belong together. The [paper](https://www.alphaxiv.org/abs/2612.peyton-survey-unseen-lens-dusty-star-oddities) describes the search.

## Corrections
- 2026-12-24: first posted.
- 2026-12-25: a topic that the thesaurus does not have was replaced, and the link leads to the newest data. No find changed.
- 2026-12-26: the links to the tables work now; nothing else changed.
- 2026-12-27: the pictures of Peyton-41 and Peyton-53 have stray light of two stars in them, and the table names it. None of the arms and tails is such a line. SIMBAD has answered now and names nobody who had one of them first and is not credited here. No find changed.
