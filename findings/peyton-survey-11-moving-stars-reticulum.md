---
id: peyton-survey-11-moving-stars-reticulum
name: Peyton-4257 (Roman J033619.16-633623.2)
batch_count: 271
short_description: 'Half an arcsecond a year: a cool white dwarf candidate, and 270 more faint stars that moved between Euclid 2024 and Roman 2026'
claim: 271 faint stars that move across the sky in one field of 6.07 square degrees in Reticulum, from positions of Euclid (2024) and Roman (2026), each confirmed at a third date in the Dark Energy Survey (about 2016). 255 move by at least 40 mas/yr, 16 slower ones belong to 17 common-motion pairs. None has a motion in Gaia DR3 or DR4. For 169 the NOIRLab Source Catalog DR2 already has a good motion, for the other 102 we know of none. By color and reduced proper motion 50 are white dwarf candidates. The fastest, Peyton-4257 (VIS 21.3, 497 mas/yr), lacks infrared light as very cool white dwarfs do. No spectra.
claim_type: new discovery
status: candidate
kind: proper-motion-catalog
uat:
- Proper motions
- High proper motion stars
- White dwarf stars
- M dwarf stars
- Common proper motion stars
moving: false
discoverer: Jason Peyton (@ogiebo-survey), with Claude (Anthropic)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/peyton-survey-11-moving-stars-reticulum/peyton-4257-2016.webp
    label: Peyton-4257 · 2016 · Dark Energy Survey, it is the bright spot on the right · 12.8" wide, the cross marks its place in 2026 (N up, E left)
  - src: findings/assets/peyton-survey-11-moving-stars-reticulum/peyton-4257-2024.webp
    label: Peyton-4257 · 2024 · Euclid VIS · 12.8" wide, the cross marks its place in 2026 (N up, E left)
  - src: findings/assets/peyton-survey-11-moving-stars-reticulum/peyton-4257-2026.webp
    label: Peyton-4257 · 2026 · Roman F146 · 12.8" wide, the cross marks its place in 2026 (N up, E left)
  - src: findings/assets/peyton-survey-11-moving-stars-reticulum/peyton-4511-4512.webp
    label: 'Peyton-4511 and 4512, twin white dwarf candidates, 6.6" apart · Roman (orange), Euclid (blue) · arrows: motion in 30 years'
  - src: findings/assets/peyton-survey-11-moving-stars-reticulum/peyton-4406.webp
    label: Peyton-4406 (right) with a red dwarf at 498 parsecs · Roman (orange), Euclid (blue)
  - src: findings/assets/peyton-survey-11-moving-stars-reticulum/peyton-4326.webp
    label: Peyton-4326 (left) with a red dwarf at 416 parsecs · Roman (orange), Euclid (blue)
  - src: findings/assets/peyton-survey-11-moving-stars-reticulum/peyton-4484.webp
    label: Peyton-4484 (top) with a halo star at 2,400 parsecs · Roman (orange), Euclid (blue)
  crosshair: false
  fov_arcsec: 12.8
  blink_surveys: []
  scale_label: null
  figure: findings/assets/peyton-survey-11-moving-stars-reticulum/motions-and-kinds.webp
  figure_caption: 'Left: our motions against those of Gaia for ordinary stars of the field. Right: reduced proper motion against color.'
coords:
  ra_deg: 54.079859
  dec_deg: -63.606459
  epoch_mjd: 61355.0
identifiers:
- Peyton-4243 to Peyton-4513
- Peyton-4257 = Roman J033619.16-633623.2
- Peyton-4243 = Roman J033503.67-625802.5
- Peyton-4491 = Roman J035659.35-583252.5
- Peyton-4363 = Roman J034407.18-591000.1
- Peyton-4465 = Roman J035216.01-583710.7
- Peyton-4511 = Roman J040056.09-572631.4
- Peyton-4512 = Roman J040056.89-572633.1
- Peyton-4370 = Roman J034423.77-631710.2
- Peyton-4406 = Roman J034649.79-595843.9
- Peyton-4326 = Roman J034159.26-593104.2
- Peyton-4484 = Roman J035540.53-585312.2
- Peyton-4337 = Roman J034234.13-611650.8
- Peyton-4503 = Roman J035834.12-571315.9
- Peyton-4388 = Roman J034522.61-594649.2
summary_rows:
- label: lead object
  value: Peyton-4257 · 497 ± 4 mas/yr · VIS 21.33, H 21.38
  dim: colors g to z of a body at 3,900 K, but 0.7 magnitudes too faint in H · 170 to 430 km/s across the sky for absolute magnitudes 17 to 15 · motion already in the NOIRLab catalog, not pointed out before as far as we found
- label: sample
  value: 271 stars · 255 at 40 mas/yr or more · 16 slower members of pairs
  dim: 50 white dwarf candidates, 205 red stars, 12 very red ones, 4 unclear · 843 more at 25 to 40 mas/yr in a table
- label: field
  value: 6.07 square degrees in Reticulum, right ascension 53.6 to 60.7, declination −64.0 to −56.9 degrees
  dim: Euclid Data Release 1, June and July 2024 · Roman commissioning program 1023, November 11, 2026, filter F146
- label: test on Gaia
  value: slope 0.994, scatter 1.2 mas/yr for 12,915 Gaia DR4 stars at three dates
  dim: 4 mas/yr from the two space telescopes alone, so a third date was required
- label: pairs
  value: 17 pairs with one motion
  dim: chance should give 0.125 pairs as good as the weakest · Peyton-4511 and 4512 are twin white dwarf candidates (115 and 112 mas/yr)
- label: already listed
  value: Peyton-4370, posted by Craig Vander Galien on Skydex on December 15, 2026, as a partner of a white dwarf
  dim: 169 of the 271 have a good motion in the NOIRLab Source Catalog DR2
- label: paper
  value: alphaXiv 2612.peyton-survey-11-moving-stars-new-lights
  dim: not peer reviewed · written by Claude, an AI model
viewer_data:
  export_pill: 271 moving stars · Euclid 2024 and Roman 2026
  plot:
    mode: scatter
    title: Reduced proper motion against color
    x_label: VIS − H (AB magnitudes)
    y_label: VIS + 5 log(motion in arcseconds a year) + 5
    invert_y: true
    series:
    - label: Red stars (205)
      color: '#f59e0b'
      style: points
      points:
      - [1.38, 20.56]
      - [1.53, 21.64]
      - [1.98, 19.99]
      - [2.15, 19.64]
      - [2.23, 20.15]
      - [1.68, 21.44]
      - [1.1, 19.95]
      - [1.83, 19.16]
      - [3.69, 22.31]
      - [3.37, 22.65]
      - [2.79, 21.56]
      - [2.37, 19.87]
      - [2.33, 21.84]
      - [2.16, 19.39]
      - [1.77, 21.99]
      - [3.23, 20.55]
      - [3.1, 22.06]
      - [1.23, 20.27]
      - [0.82, 21.78]
      - [2.31, 19.31]
      - [1.89, 19.79]
      - [3.17, 19.88]
      - [1.24, 19.5]
      - [2.17, 19.64]
      - [3.39, 22.25]
      - [1.83, 20.79]
      - [1.18, 20.58]
      - [1.53, 22.67]
      - [3.03, 21.61]
      - [1.93, 18.94]
      - [1.37, 20.18]
      - [2.36, 22.7]
      - [1.01, 19.14]
      - [1.19, 20.19]
      - [1.6, 19.86]
      - [1.2, 19.85]
      - [0.84, 19.65]
      - [1.42, 19.08]
      - [3.02, 19.52]
      - [3.27, 22.49]
      - [3.74, 25.41]
      - [2.06, 19.55]
      - [2.53, 19.58]
      - [1.83, 21.84]
      - [2.4, 20.17]
      - [2.77, 23.07]
      - [3.34, 20.81]
      - [1.7, 19.5]
      - [2.49, 22.54]
      - [3.01, 20.64]
      - [1.79, 21.26]
      - [1.19, 20.36]
      - [2.75, 21.78]
      - [1.57, 21.22]
      - [1.12, 21.02]
      - [3.13, 21.9]
      - [2.47, 19.86]
      - [2.86, 21.75]
      - [1.86, 20.26]
      - [3.32, 21.39]
      - [1.76, 19.36]
      - [1.89, 22.29]
      - [3.22, 20.51]
      - [2.93, 21.53]
      - [1.65, 19.12]
      - [3.77, 22.69]
      - [2.32, 21.7]
      - [3.28, 19.49]
      - [1.1, 19.84]
      - [2.14, 20.03]
      - [1.1, 19.36]
      - [2.7, 22.2]
      - [2.12, 19.94]
      - [1.64, 22.52]
      - [0.94, 19.88]
      - [3.57, 21.21]
      - [2.19, 17.92]
      - [3.26, 21.32]
      - [1.29, 19.97]
      - [2.86, 21.77]
      - [3.37, 23.02]
      - [2.38, 19.57]
      - [2.54, 19.78]
      - [0.91, 19.0]
      - [1.33, 19.58]
      - [0.94, 19.52]
      - [1.51, 21.69]
      - [1.03, 19.96]
      - [1.22, 20.11]
      - [2.12, 19.74]
      - [2.77, 20.5]
      - [3.18, 20.92]
      - [2.25, 19.72]
      - [1.66, 21.04]
      - [1.46, 20.11]
      - [1.62, 19.52]
      - [1.38, 20.16]
      - [2.27, 19.94]
      - [2.41, 19.72]
      - [1.44, 19.53]
      - [1.58, 21.88]
      - [1.08, 19.1]
      - [2.32, 20.52]
      - [1.75, 20.79]
      - [2.05, 22.9]
      - [1.49, 21.68]
      - [1.21, 19.53]
      - [2.12, 21.18]
      - [2.46, 19.79]
      - [3.03, 22.42]
      - [3.16, 23.08]
      - [1.58, 19.12]
      - [2.63, 23.2]
      - [3.79, 23.26]
      - [1.68, 20.72]
      - [1.37, 20.33]
      - [3.72, 22.93]
      - [1.34, 20.72]
      - [2.28, 20.15]
      - [2.16, 21.2]
      - [2.25, 20.82]
      - [2.71, 22.67]
      - [1.55, 20.42]
      - [2.4, 19.72]
      - [3.25, 22.33]
      - [2.46, 21.64]
      - [2.95, 22.1]
      - [1.72, 19.55]
      - [3.06, 21.43]
      - [1.21, 19.67]
      - [2.9, 20.57]
      - [1.08, 20.99]
      - [0.97, 19.81]
      - [3.75, 22.81]
      - [2.39, 20.55]
      - [2.19, 20.04]
      - [1.32, 20.55]
      - [2.28, 19.0]
      - [1.17, 19.38]
      - [2.41, 20.83]
      - [2.39, 20.5]
      - [2.19, 21.41]
      - [2.27, 21.04]
      - [1.14, 19.26]
      - [1.84, 19.94]
      - [2.59, 19.16]
      - [1.02, 19.17]
      - [3.76, 22.58]
      - [2.82, 21.03]
      - [1.92, 21.19]
      - [2.21, 19.5]
      - [2.81, 20.95]
      - [2.35, 19.53]
      - [2.23, 19.56]
      - [2.43, 19.58]
      - [0.94, 19.24]
      - [2.59, 23.34]
      - [1.02, 19.77]
      - [2.09, 19.03]
      - [1.15, 21.46]
      - [2.1, 20.0]
      - [3.74, 21.84]
      - [3.15, 20.96]
      - [2.08, 19.32]
      - [2.36, 20.75]
      - [1.9, 19.47]
      - [3.71, 22.05]
      - [0.98, 19.97]
      - [1.4, 19.7]
      - [1.71, 19.2]
      - [1.54, 20.28]
      - [0.95, 20.08]
      - [1.4, 20.28]
      - [1.51, 19.88]
      - [2.41, 20.75]
      - [1.53, 19.14]
      - [3.78, 22.32]
      - [3.35, 24.9]
      - [3.62, 22.08]
      - [2.5, 20.44]
      - [3.59, 23.25]
      - [1.06, 19.53]
      - [1.04, 20.37]
      - [2.23, 20.52]
      - [1.38, 19.38]
      - [1.06, 19.88]
      - [2.01, 20.1]
      - [2.99, 23.61]
      - [0.96, 20.34]
      - [2.04, 19.11]
      - [1.2, 20.55]
      - [2.02, 20.02]
      - [2.65, 20.14]
      - [2.03, 18.97]
      - [3.23, 20.74]
      - [1.63, 22.32]
      - [1.56, 18.26]
      - [2.88, 23.65]
      - [1.53, 19.61]
      - [2.18, 20.99]
      - [1.02, 19.75]
      - [2.88, 22.96]
      - [3.61, 19.95]
      - [2.8, 20.39]
      - [1.74, 20.68]
    - label: Very red stars (12)
      color: '#d0587e'
      style: points
      points:
      - [4.16, 22.1]
      - [4.71, 23.48]
      - [3.93, 21.55]
      - [3.94, 22.56]
      - [3.83, 22.84]
      - [4.0, 21.63]
      - [3.91, 23.26]
      - [4.06, 23.41]
      - [3.87, 23.16]
      - [4.12, 24.64]
    - label: Unclear (4)
      color: '#8a93a3'
      style: points
      points:
      - [0.76, 20.98]
      - [0.8, 19.37]
      - [0.55, 19.5]
      - [0.72, 20.25]
    - label: White dwarf candidates (50)
      color: '#6f8fd8'
      style: points
      points:
      - [0.03, 24.72]
      - [-0.05, 24.81]
      - [0.04, 22.77]
      - [-0.28, 20.8]
      - [0.12, 22.21]
      - [-0.42, 20.82]
      - [-0.09, 22.97]
      - [-0.09, 21.84]
      - [0.01, 20.2]
      - [-0.74, 20.41]
      - [-0.09, 19.6]
      - [-0.64, 19.66]
      - [0.19, 21.74]
      - [-0.2, 21.11]
      - [-0.87, 21.35]
      - [0.12, 21.81]
      - [-0.06, 21.07]
      - [-0.78, 20.28]
      - [-0.07, 23.93]
      - [-0.25, 21.19]
      - [0.06, 20.86]
      - [-0.33, 21.4]
      - [0.13, 20.96]
      - [0.34, 21.65]
      - [0.17, 21.38]
      - [-0.72, 20.62]
      - [0.15, 21.97]
      - [-0.33, 21.0]
      - [-0.04, 22.58]
      - [0.07, 21.94]
      - [0.02, 20.19]
      - [-0.93, 20.28]
      - [0.0, 20.15]
      - [0.13, 23.07]
      - [-0.56, 21.39]
      - [-0.0, 22.8]
      - [-0.3, 20.96]
      - [0.19, 22.46]
      - [-0.12, 20.1]
      - [0.12, 22.47]
      - [-0.08, 21.13]
      - [0.03, 23.8]
      - [0.05, 20.45]
      - [-0.16, 21.95]
      - [-0.28, 24.01]
      - [-0.02, 20.56]
      - [-0.17, 21.53]
      - [-0.06, 22.19]
      - [0.07, 21.66]
      - [0.15, 21.65]
reproduce:
  command: 'See data_release_11/README.md in the repository: the notebook holds the matching, the tests and the search for pairs'
  files:
  - path: findings/code/peyton-survey-11-moving-stars-reticulum/moving_stars.csv
    label: 'The 271 stars: position, motion, magnitudes, kind, partner, entries in other catalogs'
  - path: findings/code/peyton-survey-11-moving-stars-reticulum/pairs.csv
    label: The 17 pairs with the number of equally good chance pairs
  - path: findings/code/peyton-survey-11-moving-stars-reticulum/slower_stars.csv
    label: 843 stars that passed the same tests at 25 to 40 mas/yr
  - path: findings/code/peyton-survey-11-moving-stars-reticulum/cat11.py
    label: Matches Roman's list of sources with Euclid's catalog
  - path: findings/code/peyton-survey-11-moving-stars-reticulum/gaia4.py
    label: Fetches the comparison stars from Gaia DR4
  repo: https://github.com/ogienet/peyton-survey/tree/12beae3/data_release_11
  data_inputs: 'Public archives: Roman Wide Field Instrument commissioning mosaics and source lists (MAST); Euclid Data Release 1 catalogs and mosaics through the NASA/IPAC Infrared Science Archive; Dark Energy Survey DR2 and NOIRLab Source Catalog DR2 (Astro Data Lab); Gaia DR4 (ESA archive)'
credit:
  observed_by: Euclid (ESA, Euclid Consortium), VIS and NISP; Nancy Grace Roman Space Telescope (NASA), Wide Field Instrument, commissioning program 1023, served by the Space Telescope Science Institute; Dark Energy Survey (NSF NOIRLab, DECam)
  measured_by: Claude (Anthropic, Claude Opus 5.6)
  found_by: The Peyton Survey, started by Jason Peyton; search, code and text by Claude (Anthropic). Peyton-4370 was first posted by Craig Vander Galien. The same method was used first by @pmcao, Anna Cao and Alex Cao in Euclid Deep Field South
data:
  survey: Roman commissioning field in Reticulum, with Euclid Data Release 1
  release: 'Roman: first public data, December 7, 2026. Euclid: Data Release 1. Dark Energy Survey: Data Release 2'
  usage_rules: 'Roman: public archive data; please acknowledge NASA and the Space Telescope Science Institute. The pictures contain Euclid data, which are free for noncommercial use with the credit "Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026" (CC BY-NC 3.0 IGO)'
known_check:
  date: '2026-12-27'
  sources:
  - Gaia DR3 and DR4
  - NOIRLab Source Catalog DR2
  - All Skydex findings and their tables as of 2026-12-27, and our own earlier finds
  - 'White dwarf and brown dwarf papers from Euclid Data Release 1: Chen et al. (2026), Pérez-Couto et al. (2026), Kiwy (2026), Zheng & Gu (2026)'
  - 'Not checked: SIMBAD, which did not answer, and the list of 9,407 faint white dwarf candidates behind euclid-dr1-faint-infrared-faint-white-dwarf-candidates by Romain Simon, which may hold some of our stars'
  result: Peyton-4370 was already on Skydex. No star has a motion in Gaia DR3 or DR4. 169 have a motion of at least five times its error in the NOIRLab Source Catalog DR2 that agrees with ours.
reported_to: alphaXiv, 2026-12-27 (paper, not peer reviewed)
---

## Plain-language summary
Stars drift across the sky, but so slowly that one needs sharp pictures from different years to see it. Two space telescopes have now photographed the same field in the southern constellation Reticulum: ESA's Euclid in 2024 and NASA's Roman in 2026. We compared the two, checked each star in older pictures from around 2016, and list 271 faint stars that moved. The fastest looks like a very cool, old white dwarf, the cooling core of a dead star.

## Introduction
Gaia measures motions down to about magnitude 21. Euclid and Roman see stars about 25 times fainter. The first to compare the two telescopes for this were @pmcao, Anna Cao and Alex Cao, who found [ten faint moving stars](https://skydex.org/roman-euclid-edfs-faint-proper-motion-candidates) in another field of 0.62 square degrees. We did nearly the same in a field ten times as large.

## Methods
We matched 99,621 star-like sources of Roman's lists (F146 brighter than 24.5) with Euclid's catalog within 1.2 arcseconds and took off the mean shift of all sources in each small cell of the sky, most of which are galaxies. For stars without a motion in Gaia DR4 that seemed to move by more than 25 mas/yr, we looked in the Dark Energy Survey where they should have been around 2016. A star passed if a source was there within 0.45 arcseconds and the motions over two and over ten years agree. The final motion is their weighted mean. For pairs we searched for a second star within 15 arcseconds with nearly the same motion, and repeated the search 400 times with shifted positions to count chance pairs. Kinds are guesses from the color VIS − H and the reduced proper motion.

## Results
Peyton-4257 moves by 497 ± 4 mas/yr. It has the colors of a body at about 3,900 K from g to z but is 0.7 magnitudes too faint for that in H, as very cool white dwarfs with hydrogen are. Peyton-4243, 4491, 4363 and 4465 are fainter and move by 94 to 127 mas/yr. Peyton-4511 and Peyton-4512 look like twin white dwarfs, 6.6 arcseconds apart. Peyton-4406 and Peyton-4326 travel with red dwarfs whose Gaia distances give them absolute magnitudes of 15.2 and 16.1. Peyton-4484 and its bright partner cross the sky at 464 km/s. All stars are in [moving_stars.csv](https://github.com/macrogrants/skydex/blob/main/findings/code/peyton-survey-11-moving-stars-reticulum/moving_stars.csv).

## Discussion
On 12,915 stars that Gaia has measured, our motions agree with Gaia's with a scatter of 1.2 mas/yr. Our stars are fainter, so their errors in the table are the better guide (2 to 4 mas/yr). Peyton-4388 and Peyton-4281 hardly show in the pictures of 2016, and their motions are the least certain. No star has a spectrum, only those with a partner in Gaia have a distance, and parallax was not taken into account. Stars faster than about half an arcsecond a year fall outside our match. No professional astronomer has reviewed any of this. The [paper](https://www.alphaxiv.org/abs/2612.peyton-survey-11-moving-stars-new-lights) shows more and says what could be wrong.

## Corrections
- 2026-12-27: first posted.
