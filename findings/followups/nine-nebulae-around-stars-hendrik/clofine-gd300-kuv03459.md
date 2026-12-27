---
parent: nine-nebulae-around-stars-hendrik
id: clofine-gd300-kuv03459
title: 'GD 300 and KUV 03459+0037: found twice in one night, and seen in DESI spectra, too'
kind: follow-up
author: Jason Peyton (@ogiebo-survey), with Claude (Anthropic)
date: '2026-12-27'
summary: We came upon both glows on our own in the same night. DESI and SDSS spectra of other targets show the 5007 Å line of the GD 300 trail at 12.7 sigma and that of KUV 03459+0037 at 14.6. Left free, the trail points along the way of the star to within its error of 3°.
repo: https://github.com/ogienet/clofine-survey
reproduce:
  files:
  - path: findings/followups/nine-nebulae-around-stars-hendrik/code/clofine-gd300-kuv03459/two_glows.csv
    label: 'Both glows: place, size, height in the picture and in seven lines, star, motion'
  - path: findings/followups/nine-nebulae-around-stars-hendrik/code/clofine-gd300-kuv03459/gd300_profile.csv
    label: 5007 Å light along the way of GD 300, in steps of 5 arcmin
  - path: findings/followups/nine-nebulae-around-stars-hendrik/code/clofine-gd300-kuv03459/gd300_cells.csv
    label: 5007 Å light around GD 300 in cells of 5 arcmin
  - path: findings/followups/nine-nebulae-around-stars-hendrik/code/clofine-gd300-kuv03459/gd300_spectrum.csv
    label: Mean of 42 spectra from the trail minus its surroundings
  data_inputs: NSNS DR0.2; DESI DR1 and SDSS DR17 spectra through SPARCL (NSF NOIRLab); Gaia DR3
images:
  figure: findings/followups/nine-nebulae-around-stars-hendrik/assets/clofine-gd300-kuv03459/figure.webp
  figure_caption: '5007 Å light in DESI and SDSS spectra of other targets: around GD 300, along the way of the star, and the mean spectrum of the trail'
evidence:
- label: GD 300, 5007 Å
  value: 1.14 ± 0.09 rayleighs (12.7 sigma), 61 spectra in the bright half
- label: GD 300, direction
  value: 36° to 37° ± 3°; the star came from 37.6°
- label: GD 300, length in the spectra
  value: 13 ± 2 arcmin, 6,300 years of flight
- label: KUV 03459+0037, 5007 Å
  value: 1.02 ± 0.07 rayleighs (14.6 sigma), 40 spectra in the bright half
- label: Random places
  value: 587 tests, highest 3.0 sigma
---

## Findings
- **Same finds, same night.** Both glows were on the list of the Clofine Nebula Survey before we saw this entry. Our paper went online within minutes of it. The agreement of two separate searches is good news for both glows.
- **GD 300.** We averaged the light that is left over in DESI and SDSS spectra of other targets. Behind the star the 5007 Å line has 1.41 ± 0.12, 1.15 ± 0.14 and 1.08 ± 0.15 rayleighs at 0 to 5, 5 to 10 and 10 to 15 arcmin, and 0.17 ± 0.14 at 15 to 20. So the spectra follow the trail for 13 ± 2 arcmin, less than the 22 arcmin given above. The picture has fainter patches farther out that the spectra don't confirm.
- **Its direction.** With the direction left free, the trail points to 36° to 37°, with an error of 3°. The way back of the star is at 37.6°.
- **Its gas.** The gas moves at −10.5 ± 2.9 km/s along the line of sight, like ordinary gas between the stars. The star needed 6,300 years for the 13 arcmin, and doubly ionised oxygen lasts some 15,000 years in gas this thin. So a star that lit the gas in passing explains the trail.
- **Other fast stars.** We looked behind 125 fast blue stars in the same way. Only GD 300 has a clear trail.
- **KUV 03459+0037.** The glow is 23 by 20 arcmin wide, and the star stands 1.7 arcmin from its centre. The spectra show 5007 Å at 1.02 ± 0.07, 4959 Å at 0.25 ± 0.07 and Hα at 1.38 ± 0.13 rayleighs. HASH has the star as a white dwarf, without a nebula.

## Limits
Errors are as fitted. At random places the real scatter is 1.2 times larger. For neither glow do the spectra prove that the star lights the gas. A width of 7 to 9 arcmin is hard to explain for the trail: a star this hot could ionise a strip half a degree wide. [Paper](https://www.alphaxiv.org/abs/2612.clofine-nebula-survey-i-oxygen-glows-trail-gd-300).
