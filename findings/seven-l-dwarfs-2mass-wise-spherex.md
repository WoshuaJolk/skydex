---
id: seven-l-dwarfs-2mass-wise-spherex
name: WISEA J061645.26+332742.4
batch_count: 7
short_description: Seven faint objects 20-45 parsecs away identified as L dwarfs, between the smallest stars and
  brown dwarfs
claim: 'Seven slow-moving infrared sources, four of them in no moving-object list we checked, are candidate L dwarfs
  at about 21 to 45 pc: their public SPHEREx spectra match L templates, and we found no published spectral type
  for any of them. One has a Gaia DR4 parallax (34.2 +- 1.6 pc); none has a classification-grade spectrum.'
claim_type: new discovery
kind: brown-dwarf-candidate
uat:
- L dwarfs
- Brown dwarfs
- Proper motions
- Solar neighborhood
moving: false
discoverer: Franco Ranzoni (@francoranzoni-web)
discovered_date: '2026-12-26'
viewer: data-plot
coords:
  ra_deg: 94.18861
  dec_deg: 33.4618
  epoch_mjd: 55400
identifiers:
- WISEA J061645.26+332742.4
- 2MASS J06164529+3327437
- WISEA J025857.34+595931.5
- 2MASS J02585717+5959326
- WISEA J014848.22-840339.6
- 2MASS J01484701-8403410
- WISEA J045534.38-172517.7
- 2MASS J04553430-1725183
- WISEA J045337.58+140538.4
- 2MASS J04533766+1405381
- WISEA J035209.33+563858.5
- 2MASS J03520943+5638579
- Gaia DR4 469594101898969728
- WISEA J133251.23-495347.2
- 2MASS J13325116-4953464
images:
  cutout: null
  fov_arcsec: 36
  survey: ps1
  blink_surveys:
  - ps1
  - unwise
  scale_label: null
summary_rows:
- label: 'lead: WISEA J0616+3327'
  value: SPHEREx type L5 (L3 to L5), W2 = 13.71, J = 16.44
  dim: moves 0.117 arcsec/yr; 39 to 45 pc from brightness and type
- label: all seven
  value: SPHEREx types L3 to L5, ranges L0.5 to L8
  dim: 29 comparison dwarfs, M7 to T3, measured the same way
- label: only measured distance
  value: 'WISEA J0352+5638: 29.26 +- 1.37 mas (Gaia DR4)'
  dim: fainter in Ks than all 156 M9 to M9.5 dwarfs with good parallaxes in the UltracoolSheet
- label: search control
  value: 927 matches against 351 with the shift reversed
  dim: 'in the higher-scoring part that supplied these seven: 707 against 58'
viewer_data:
  export_pill: SPHEREx DR1 spectrum of WISEA J0616+3327 with scaled L5 and M9 dwarfs
  plot:
    mode: spectrum
    x_label: Wavelength (um)
    y_label: Flux density (uJy)
    series:
    - label: WISEA J0616+3327 (SPHEREx, this work)
      style: points
      color: '#f59e0b'
      points:
      - [1.0, 152.5, 18.9]
      - [1.1, 316.3, 17.8]
      - [1.2, 400.3, 30.5]
      - [1.3, 560.2, 19.7]
      - [1.4, 276.4, 20.9]
      - [1.5, 542.2, 48.8]
      - [1.6, 767.6, 21.7]
      - [1.7, 874.2, 59.2]
      - [1.8, 607.9, 23.6]
      - [1.9, 573.5, 25.9]
      - [2.0, 607.6, 37.1]
      - [2.1, 944.9, 53.2]
      - [2.2, 1025.8, 57.4]
      - [2.3, 935.1, 32.7]
      - [2.4, 854.3, 50.3]
      - [2.53, 595.1, 41.7]
      - [2.69, 513.5, 30.6]
      - [2.85, 565.1, 19.3]
      - [3.01, 670.3, 23.7]
      - [3.17, 786.6, 24.2]
      - [3.33, 929.0, 31.4]
      - [3.49, 998.3, 42.6]
      - [3.65, 1165.7, 41.2]
      - [3.81, 1145.3, 27.6]
      - [3.97, 1094.8, 32.4]
      - [4.13, 944.9, 41.0]
      - [4.29, 798.1, 38.5]
      - [4.45, 661.2, 45.9]
      - [4.61, 515.9, 44.2]
      - [4.77, 488.1, 76.1]
      - [4.93, 338.1, 53.3]
    - label: L5 dwarf 2MASS J2137+0808, scaled
      style: points
      color: '#38bdf8'
      points:
      - [1.0, 147.7]
      - [1.1, 287.2]
      - [1.2, 383.1]
      - [1.3, 459.1]
      - [1.4, 321.4]
      - [1.5, 499.8]
      - [1.6, 793.6]
      - [1.7, 862.8]
      - [1.8, 596.7]
      - [1.9, 547.4]
      - [2.0, 635.7]
      - [2.1, 890.1]
      - [2.2, 1051.8]
      - [2.3, 806.3]
      - [2.4, 779.3]
      - [3.17, 835.1]
      - [3.81, 1258.2]
      - [4.13, 995.6]
      - [4.29, 924.6]
      - [4.45, 584.4]
      - [4.93, 388.7]
    - label: M9 dwarf LHS 2065, scaled, maximum dust
      style: points
      color: '#94a3b8'
      points:
      - [1.0, 265.3]
      - [1.1, 443.0]
      - [1.2, 518.2]
      - [1.4, 606.1]
      - [1.5, 758.5]
      - [1.6, 946.6]
      - [1.7, 1032.4]
      - [1.8, 940.9]
      - [2.1, 1041.7]
      - [2.2, 1150.7]
      - [2.3, 1025.5]
      - [2.4, 900.8]
      - [3.33, 690.4]
      - [3.49, 765.3]
      - [3.65, 815.2]
      - [3.81, 795.5]
      - [3.97, 756.6]
      - [4.13, 661.1]
      - [4.29, 578.0]
      - [4.45, 472.8]
      - [4.61, 448.7]
      - [4.77, 446.6]
      - [4.93, 421.2]
reproduce:
  command: 'python3 findings/code/seven-l-dwarfs-2mass-wise-spherex/type_spectra.py && python3 findings/code/seven-l-dwarfs-2mass-wise-spherex/blend_fit.py   #
    types from the binned spectra'
  files:
  - path: findings/code/seven-l-dwarfs-2mass-wise-spherex/catalog.csv
    label: 'The seven: positions, motions, magnitudes, types, distances, earlier listings'
  - path: findings/code/seven-l-dwarfs-2mass-wise-spherex/binned_spectra.csv
    label: Binned SPHEREx spectra of the seven and of 29 comparison dwarfs
  - path: findings/code/seven-l-dwarfs-2mass-wise-spherex/type_spectra.py
    label: Template comparison, with and without dust
  - path: findings/code/seven-l-dwarfs-2mass-wise-spherex/blend_fit.py
    label: Refit of the three targets close to a background star
  - path: findings/code/seven-l-dwarfs-2mass-wise-spherex/allwise_scan.py
    label: Scan of the public AllWISE table for sources displaced from 2MASS
  - path: findings/code/seven-l-dwarfs-2mass-wise-spherex/motion_test.py
    label: 2MASS shift against CatWISE motion, with the reversed control
  - path: findings/code/seven-l-dwarfs-2mass-wise-spherex/spherex_photometry.py
    label: Forced photometry on SPHEREx DR1 images
  repo: null
  data_inputs: AllWISE parquet copy on AWS; IRSA cone searches (CatWISE2020, Gaia DR3, 2MASS); SPHEREx DR1 level-2
    cutouts (IRSA); Gaia DR4 (ESA archive); Pan-STARRS1 DR2 (MAST)
credit:
  observed_by: WISE/NEOWISE (NASA), 2MASS, SPHEREx (NASA), Gaia (ESA), Pan-STARRS1
  measured_by: CatWISE2020 (motions, W1, W2); 2MASS (J, H, Ks); Gaia DR4 (parallax of J0352+5638); this work (SPHEREx
    spectra and types)
  found_by: Franco Ranzoni, with Claude (Anthropic) used for the search, measurements and write-up
data:
  survey: AllWISE, CatWISE2020, 2MASS, SPHEREx DR1, Gaia DR4, Pan-STARRS1 DR2
  release: AllWISE; CatWISE2020; 2MASS PSC; SPHEREx DR1; Gaia DR4; PS1 DR2
  usage_rules: Public archive data; no survey images are redistributed here
known_check:
  date: '2026-12-26'
  sources:
  - SIMBAD (live, CfA mirror, 60 arcsec cones, two known brown dwarfs recovered as controls)
  - UltracoolSheet
  - more than 130 VizieR tables
  - source files of twelve papers, most from 2026, including arXiv 2612.08216 and 2604.22012
  - Gaia DR3 ultracool-dwarf temperatures
  - Zenodo full-text search and GitHub code search by name
  - macrogrants/skydex code and pull-request search by name
  result: No spectral type found for any of the seven. SIMBAD has no object at four positions; it lists J0258+5959,
    J0148-8403 and J0455-1725 as high-proper-motion objects without a type, from Kirkpatrick et al. 2016 (AllWISE
    motion survey). J0148-8403 and J0455-1725 are also in the input list of Gagne et al. 2015. For these three only
    the L-dwarf identification is claimed.
reported_to: not yet
---

## Plain-language summary

L dwarfs sit at the boundary between the smallest stars and brown dwarfs, and many slow-moving ones near the Sun have never been labelled. We found seven by their small shift across the sky over about a decade, and public spectra from NASA's SPHEREx mission show that each looks like an L dwarf about 70 to 150 light-years away.

## Introduction

Motion searches favour fast objects, so slow L dwarfs inside 45 pc can sit in public catalogues without a type. Three of these seven were already published as moving sources; four were not in any list we checked.

## Methods

We scanned about 750 million AllWISE sources for red objects displaced from their 2MASS position, removed ordinary stars with Gaia (49,417 left), and required the shift to agree with the CatWISE2020 motion. 927 passed, against 351 when the shift was reversed; in the higher-scoring part used here it was 707 against 58. We then measured SPHEREx DR1 spectra by forced photometry and compared them with 29 known M7 to T3 dwarfs measured the same way, allowing dust up to the full Galactic column (Schlafly and Finkbeiner 2011).

## Results

The reduced chi-square is 0.9 to 2.2 for the best dust-free L template of each object. For six of them the best M dwarf, even with all the dust on the sightline, gives 13 or more. The type range covers templates within 1 of the best reduced chi-square, with or without dust.

| Object | Type (range) | Motion (arcsec/yr) | W2 | Distance (pc) | Listed before |
|---|---|---|---|---|---|
| J061645.26+332742.4 | L5 (L3 to L5) | 0.117 | 13.71 | 39 to 45 | no |
| J025857.34+595931.5 | L5 (L3 to L5) | 0.150 | 12.72 | 25 to 29 | motion list, no type |
| J014848.22-840339.6 | L4 (L3 to L5) | 0.252 | 13.27 | 32 to 37 | motion lists, no type |
| J045534.38-172517.7 | L5 (L4 to L8) | 0.122 | 13.20 | 21 to 35 | motion lists, no type |
| J045337.58+140538.4 | L4 (L3 to L8) | 0.053 | 13.24 | 22 to 36 | no |
| J035209.33+563858.5 | L3 (L0.5 to L6) | 0.053 | 13.22 | 34.2 ± 1.6 (Gaia DR4) | no |
| J133251.23-495347.2 | L4 (L2.5 to L6) | 0.081 | 13.31 | 27 to 40 | no |

J0352+5638 is the exception: a dusty M9 fits its spectrum nearly as well (1.7 against 1.1). Its Gaia DR4 parallax settles the class, because at 34 pc it is fainter in Ks than all 156 M9 to M9.5 dwarfs with good parallaxes in the UltracoolSheet.

## Discussion

These remain candidates: SPHEREx resolution is low, the same method applied to the comparison dwarfs has a scatter of about 2 subtypes, and all distances but one are estimates from W2 and type that carry a further 20% or so. J0258+5959, J0352+5638 and J0453+1405 lie 0.7, 1.6 and 3.0 arcsec from unrelated background stars; fitting that starlight explicitly still gives an L type for each. Left out are 25 further objects with matching motion and colours but no spectrum, and J0758-1252, an L3 that Gaia DR3 already flags as ultracool. The search recovers 87 of 124 known L3 to L9 dwarfs within 40 pc that move 0.04 to 0.25 arcsec/yr. A near-infrared classification spectrum of each object is the decisive test.
