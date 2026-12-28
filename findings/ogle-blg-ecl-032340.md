---
id: ogle-blg-ecl-032340
name: 'OGLE-BLG-ECL-032340: dips every 65 days that lasted 9 to 11 days in 2010-11 and 22 to 27 in 2017'
short_description: 'This star dims every 65 days: for about 10 days in 2010-11, for 22 to 27 in 2017, for about 19 in spring 2024'
claim: 'OGLE-BLG-ECL-032340 (I = 16.8), listed by OGLE as an eclipsing star with a period of 64.907 days, dims once per period, and the length of that dip changes. At half light it lasted 9 to 11 days in 2010 and 2011, 14 to 15 in spring 2015, 22 to 27 in 2017, 23 to 25 in 2022-23 and about 19 in spring 2024. The change is irregular: two dips in a row in 2016 lasted 14 and 23 days. The four short dips of 2010-11 were seen by OGLE alone and were also shallower. DECam images of 2023 to 2025 separate the star from a neighbour 1.2 arcsec away: the star itself fades, to about a tenth of its near-infrared light, and the neighbour stays constant. What dims the star is not known. We found no earlier report of the change.'
claim_type: new behaviour of a catalogued variable star
kind: star with a periodic dip of changing length
uat:
- Eclipsing binary stars
- Variable stars
- Galactic bulge
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  fov_arcsec: 7
  scale_label: '7 arcsec fields, north up, east left. The star is in the centre, its neighbour on the left.'
  cutouts:
  - src: findings/assets/ogle-blg-ecl-032340/cutout1.webp
    label: DECam z, 4 May 2025, before the dip
  - src: findings/assets/ogle-blg-ecl-032340/cutout2.webp
    label: DECam z, 25 May 2025, in the dip
  - src: findings/assets/ogle-blg-ecl-032340/cutout3.webp
    label: DECam z, 27 June 2025, after the dip
  figure: findings/assets/ogle-blg-ecl-032340/figure.webp
  figure_caption: 'Top: DECam images in near-infrared z light around the dip of May 2025; north is up, east is left. Middle: OGLE light around the dip in 2010-11 and in 2017; the middle of the 2017 dips has no points, most likely because the star was too faint for OGLE. Bottom: length of each dip at half light. Vertical lines: uncertainty from the gaps between nights.'
coords:
  ra_deg: 263.496113
  dec_deg: -28.459436
  epoch_mjd: null
identifiers:
- OGLE-BLG-ECL-032340
- Gaia DR4 4060399684359090688
summary_rows:
- label: Period
  value: 64.907 days
  dim: OGLE catalogue
- label: Length of the dip in 2010 and 2011
  value: 9 to 11 days
  dim: four dips, seen by OGLE alone, at half light
- label: Length in 2017
  value: 22 to 27 days
  dim: three dips
- label: Length in spring 2024
  value: about 19 days
  dim: OGLE 18.6; DECam 18.6 to 18.8
- label: Light left in the middle of the dip
  value: 9 to 11% in z, at most about 10% in r
  dim: DECam, 2023 to 2025
reproduce:
  command: 'cd findings/code/ogle-blg-ecl-032340/ && uv run --no-project --with numpy python dip_lengths.py && uv run --no-project --with numpy python colour.py && uv run --no-project --with numpy python other_telescopes.py'
  files:
  - path: findings/code/ogle-blg-ecl-032340/README.md
    label: What each file is, how the images were measured, the open doubts
  - path: findings/code/ogle-blg-ecl-032340/dip_lengths.py
    label: Downloads the OGLE light curve (31 KB) and measures every dip
  - path: findings/code/ogle-blg-ecl-032340/dips.csv
    label: The 25 dips with both sides seen
  - path: findings/code/ogle-blg-ecl-032340/colour.py
    label: 'Light left in the dip, the neighbour, and red against near-infrared light'
  - path: findings/code/ogle-blg-ecl-032340/decam_nights.csv
    label: DECam brightness night by night, from four separate programs
  - path: findings/code/ogle-blg-ecl-032340/other_telescopes.py
    label: 'Gaia against OGLE, and the light between dips in OGLE and VISTA'
  - path: findings/code/ogle-blg-ecl-032340/gaia_g.csv
    label: Gaia DR4 brightness, 36 visits
  - path: findings/code/ogle-blg-ecl-032340/vista_ks.csv
    label: VISTA brightness of the star and the neighbour
  - path: findings/code/ogle-blg-ecl-032340/fit_images.py
    label: Measures the star and all its neighbours in a DECam image
  - path: findings/code/ogle-blg-ecl-032340/combine.py
    label: Puts the measured images on one scale
  - path: findings/code/ogle-blg-ecl-032340/frames.csv
    label: The DECam images used, with the result of each
  - path: findings/code/ogle-blg-ecl-032340/gaia_stars.csv
    label: Gaia DR4 stars around the target, for fit_images.py
  - path: findings/code/ogle-blg-ecl-032340/make_figure.py
    label: Draws the figure
  - path: findings/code/ogle-blg-ecl-032340/pictures.csv
    label: The three image cut-outs of the figure
  repo: null
  data_inputs: Public data. dip_lengths.py downloads one file from the OGLE server. DECam images are not attached; their archive names are in frames.csv.
credit:
  observed_by: 'OGLE (Las Campanas Observatory); DECam, mostly for the DECam Faint Source Microlensing Survey (programmes 2024A-496962 and 2025A-697040, proposer Newman-Penny); ESA Gaia (DPAC); ESO VISTA (VVV and VVVX)'
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'The variable star and its period: OGLE (Soszynski et al. 2016 and 2026). The changing length of the dip: Haden Wasserbaech, working with Claude AI agents.'
data:
  survey: OGLE-IV; DECam; Gaia DR4; VVV and VVVX
  release: 'OGLE Collection of Variable Stars, I band, 2010 to 2024, read on 27 December 2026; DECam images from the NOIRLab archive, 2023 to 2025; Gaia DR4 epoch photometry; VIRAC2 light curves'
  usage_rules: 'Public data. OGLE: Soszynski et al. 2026, Acta Astronomica 76, 1 (arXiv:2611.25024); Soszynski et al. 2016, Acta Astronomica 66, 405; Udalski et al. 2015. DECam: NOIRLab Astro Data Archive; Dark Energy Camera, Cerro Tololo Inter-American Observatory. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). VISTA: ESO public surveys VVV and VVVX (Minniti et al. 2010; Saito et al. 2024), catalogue VIRAC2 (Smith et al. 2025) from the ESO Science Archive Facility (CC BY 4.0).'
known_check:
  date: '2026-12-27'
  sources:
  - 'OGLE: remarks file of the catalogue, the papers of 2016 and 2026, and the list of 30 candidates for stars behind discs (Urbanowicz et al. 2026)'
  - NASA ADS full text and arXiv, by OGLE name, OGLE field number and Gaia number
  - AAVSO VSX, all VizieR tables at the position, and the variable-star and orbit tables of Gaia DR4
  - Skydex entries and pull requests; GitHub code; a local index of Zenodo records; the SCI archive on GitHub (ag8)
  result: 'No earlier report of a changing dip found. OGLE lists the star as eclipsing, with the remark "uncertain classification"; VSX has it as an eclipsing star. Three automatic catalogues on VizieR also hold it: Bodi and Hajdu 2021 (shape of OGLE eclipses), Mowlavi et al. 2021 (large-amplitude variables in Gaia) and Molnar et al. 2022 (as a type II Cepheid). It is not among the 30 OGLE candidates. Gaia DR4 lists the star as a long-period variable, without giving a period, and has no orbit for it. Not checked: SIMBAD, offline.'
reported_to: not yet
---

## Plain-language summary
Every 65 days this star fades for a while, as if something passed in front of it. In 2010 and 2011 that lasted about 10 days, in 2017 more than three weeks, and in spring 2024 less than three. When one star eclipses another, it takes about the same time every time, so that alone cannot explain this star. What dims it is not known.

## What was known
OGLE found the star and its period (Soszynski et al. 2016, 2026) and lists it as eclipsing, with the remark "uncertain classification". Some pairs of stars are covered once per orbit by a dusty disc, and in several the time this takes changes over the years. KH 15D is the best known, and Urbanowicz et al. (2026, Acta Astronomica 76, 83, arXiv:2605.08470) list 30 candidates from OGLE. This star is not among the 30, and whether it is of that kind is open. New here are the changing length of its dip and the check that the star itself fades.

## Results
| Years | Length of each dip at half light, in days (OGLE) |
|---|---|
| 2010, 2011 | 10.4, 10.7, 9.1, 10.7 |
| 2012 | 12.4, 16.5 |
| 2013, 2014 | 18.1, 19.9, 20.3 |
| 2015 | 15.2, 13.8 |
| 2016 | 19.4, 14.2, 22.7 |
| 2017 | 22.6, 22.1, 26.8 |
| 2018, 2019 | 23.0, 18.8, 19.4, 21.5, 20.9 |
| 2022, 2023 | 23.1, 25.0 |
| 2024 | 18.6 |

Half light means half of the star's normal light in that year. Gaps between nights give each number a typical error of up to about 2.5 days; at worst, the second dip of 2011 could have lasted anything from 5 to 16 days. OGLE's zero point, which is off for this star, could shift all of them the same way, by up to 1.3 days down or 3.4 days up.

In the middle of the 2017 dips OGLE has no brightness for this star: none on the 29 images taken from 5 days before to 8 days after its time of minimum, although another star of the same detector was measured on all of them. The star was most likely too faint, so the lengths of 2017 rest on the two edges of each dip.

The dips of 2010-11 were shallower: about a third of the light was left, against at most about a fifth in 2019. But the dips of 2017 are on average 1.8 to 3 times as long at every level from 40 to 70% of the light.

- DECam gives 18.6 to 18.8 days for the 2024 dip of the table.
- In mid-dip 9 to 11% of the star's near-infrared z light is left, and no more than about 10% of its red (r) light.
- In magnitudes, the star loses 1.1 to 1.2 times as much in r as in z while it fades, and 1.3 to 1.5 times as much while it returns. Ordinary interstellar dust would give 1.7 to 1.9.
- Between dips the star was about 0.3 mag fainter in I in 2017 to 2023 than in 2010-11. In the infrared (VISTA, 2.15 microns) it stayed within 0.1 mag from 2011 to 2015, while I fell by 0.27.

DECam ranges: four separate programs, by separate AI agents, on the same images.

## Ruled out
| Idea | Why not |
|---|---|
| The neighbour, 1.2 arcsec away, changes | DECam shows the two apart. The neighbour stays the same within about 3%; the star nearly vanishes |
| OGLE measured wrongly | Gaia, which lists the two separately, follows OGLE on 31 visits (19 separate dates) from 2014 to 2019 (correlation 0.99, scatter 3%). Ten of eleven other stars on the same OGLE detector kept their yearly level within 0.06 mag |
| Too few nights | The 2016 dips of 14 and 23 days followed each other. Each of their four edges lies between nights at most 2.7 days apart |
| Eclipses by another star, and nothing else | Their length does not go from 14 to 23 days in one orbit |

## Limits
- The cause is not known. The edge of a disc and a cloud of coarse dust both remain possible. Two automatic catalogues class the star as pulsating instead: Molnar et al. 2022 as a type II Cepheid, Gaia DR4 as a long-period variable. Between dips the light changes by only 0.25 to 0.3 mag within a cycle, which speaks against that but does not rule it out. We found no spectrum of the star in SDSS DR20 or the ESO archive.
- The short dips of 2010 and 2011 rest on OGLE alone: four dips, with 2 to 6 days between the nights at their edges. If every gap and the zero point err the worst way, the longest of them and the shortest of 2017 would both last about 18 days.
- The change is irregular, so we do not predict the next length. By OGLE's period the next dips reach half light around 25 February and 1 May 2027.
- DECam saw two more dips, each with a gap of 9 to 15 days at its start: about 21 days long in July 2024 and about 18 in May 2025.
