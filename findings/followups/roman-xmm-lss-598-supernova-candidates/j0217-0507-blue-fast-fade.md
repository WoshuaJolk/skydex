---
parent: roman-xmm-lss-598-supernova-candidates
id: j0217-0507-blue-fast-fade
title: 'J021759.24-050749.94, the fastest fader: hot, very blue, and possibly in a galaxy at redshift 1.3 to 1.8'
kind: follow-up
author: Hendrik (@Ginandstocks)
date: '2026-12-30'
summary: 'Very blue, fading by 0.12 mag per day. The nearest galaxy, 0.27 arcsec away, has photometric redshifts of 1.3 to 1.8, not 0.19. If it is the host, this could be an AT 2018cow-like event; a halo dwarf nova is also possible. A spectrum is urgent.'
images:
  figure: findings/followups/roman-xmm-lss-598-supernova-candidates/assets/j0217-0507-blue-fast-fade/before_after.webp
  figure_caption: 'Left: the place in Webb F150W in 2023, with nothing in the circle and a compact galaxy beside it. Then Roman F146 on two dates and the light lost in between. North up, east left'
reproduce:
  command: uv run --with numpy --with scipy --with astropy python findings/followups/roman-xmm-lss-598-supernova-candidates/code/j0217-0507-blue-fast-fade/reproduce.py
  files:
    - path: findings/followups/roman-xmm-lss-598-supernova-candidates/code/j0217-0507-blue-fast-fade/reproduce.py
      label: Fade, temperature, luminosity and the rough rate comparison
    - path: findings/followups/roman-xmm-lss-598-supernova-candidates/code/j0217-0507-blue-fast-fade/lightcurve.csv
      label: Aperture and point source photometry of 30 Roman exposures
    - path: findings/followups/roman-xmm-lss-598-supernova-candidates/assets/j0217-0507-blue-fast-fade/fade.webp
      label: Light curve in five filters
  data_inputs: 'Roman programme 1400 calibrated exposures of 23 to 27 December 2026 (MAST)'
evidence:
  - label: Fade
    value: '0.119 +/- 0.008 mag per day in F146 (aperture), 0.127 +/- 0.008 (point source fit), 23 to 27 December 2026'
  - label: Color
    value: 'F087 - F213 = -1.6 mag at one moment, corrected for the fade'
  - label: Temperature
    value: '16,000 +/- 2,200 K as observed, about 40,000 K if the redshift is 1.5'
  - label: Nearest galaxy
    value: '0.27 arcsec northwest; photometric redshifts 1.33 (MINERVA), 1.62 (HSC), 1.68 (3D-HST), 1.83 (CANDELS)'
  - label: Chance alignment
    value: 'about 1.3 percent for a galaxy this close'
  - label: Before
    value: 'nothing in Webb images of 2023 down to about magnitude 28.6; nothing in Rubin on 15 and 17 December 2026 (i 23.5 and 22.6)'
  - label: Luminosity at redshift 1.5
    value: 'absolute magnitude about -21.5 in F087'
---

## Findings

- **It is hot and fades fast.** Two photometry methods give the same rate. All 30 exposures in five filters show a point at a fixed place.
- **The host is probably another galaxy than the one in the list.** The table gives a photometric redshift of 0.19 for a host 1.25 arcsec away. We find no galaxy at that redshift within 3 arcsec in the deep Webb and Hubble catalogs. A compact galaxy lies much closer, at 0.27 arcsec, and four catalogs put it at redshift 1.3 to 1.8.
- **At that distance it would be a rare event.** Luminosity, temperature and fade would then resemble AT 2018cow. Only a small number of such luminous fast blue transients are known.
- **It is not in the center of the galaxy,** so ordinary quasar variability does not fit well.

## What speaks against it

- There is no spectrum, and all redshifts are estimates from colors.
- A dwarf nova in the Milky Way halo matches color and fade equally well. By our rough rates, both kinds are about equally likely in this field. Only the close galaxy favors the distant event, by a factor of about 6 to 500.
- A young supernova in a very faint nearby galaxy is not excluded.
- The images cover four days, and the peak was not seen.

The source and its fade were found by Wentao Li. Only the color analysis, the closer galaxy and the interpretation are new here. We found no newer Roman exposure and no second Rubin alert as of 30 December.
