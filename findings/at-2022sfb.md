---
id: at-2022sfb
name: AT 2022sfb
short_description: 'A quasar that brightened 2.7 times in 2022, lines and light alike, as if a star had passed in front (candidate)'
claim: 'The quasar AT 2022sfb rose to 2.7 times its normal brightness in August 2022 and fell back within about 100 days. Two public spectra show that its broad lines rose by the same factor as its light (1.07 +/- 0.10; a flare of the quasar itself would give about 0.4), as expected if a star of the Milky Way passed in front and magnified it. We found no earlier report of a brightening of this kind for which this has been shown. This is a candidate: the star has not been seen.'
claim_type: new candidate
kind: microlensing-candidate
uat:
- Gravitational microlensing
- Quasar microlensing
- Quasars
- Time domain astronomy
moving: false
discoverer: Danielius Stasiulis (@xndanius)
discovered_date: '2026-12-25'
viewer: figure
images:
  cutout: null
  cutouts:
  - src: findings/assets/at-2022sfb/before.webp
    label: '10 September 2021, normal'
  - src: findings/assets/at-2022sfb/bright.webp
    label: '24 August 2022, near the maximum'
  - src: findings/assets/at-2022sfb/after.webp
    label: '24 June 2025, normal again'
  fov_arcsec: 41
  survey: auto
  figure: findings/assets/at-2022sfb/figure.webp
  figure_caption: 'Seven years of brightness, three pictures, the event, the two spectra, and the same test on 290 ordinary quasars.'
coords:
  ra_deg: 313.31256
  dec_deg: 9.20393
  epoch_mjd: 59818.7
identifiers:
- AT 2022sfb
- ZTF22aavqjqd
- SDSS J205315.01+091214.0
- Gaia DR4 1750315446477250432
summary_rows:
- label: 'lines against light, 2022 / 2025'
  value: '1.07 +/- 0.10'
  dim: '1 if a star magnified everything, about 0.4 if the quasar flared'
- label: 'the same, measured blind'
  value: '1.11 +/- 0.20'
  dim: 'by another AI system that was not told the object or our result'
- label: 'brightest'
  value: '2.7 times normal'
  dim: 'on 27 August 2022, give or take 2 days'
- label: 'the same in three colours'
  value: 'red/green 1.06 +/- 0.07'
  dim: 'infrared/green 1.02 +/- 0.07'
- label: 'redshift'
  value: '2.36'
  dim: 'its light travelled for about 11 billion years'
- label: 'our own estimate'
  value: 'about 80%'
  dim: 'that something in front magnified it; a fair range is 65 to 90%'
reproduce:
  command: python3 findings/code/at-2022sfb/line_test.py
  files:
  - path: findings/code/at-2022sfb/line_test.py
    label: Compares the two spectra and prints every number of the test
  - path: findings/code/at-2022sfb/light_curve.py
    label: Fits the brightness and compares the colours
  - path: findings/code/at-2022sfb/ztf_nights.csv
    label: 'Brightness per night in green, red and infrared, 2018 to 2025'
  - path: findings/code/at-2022sfb/keck_2025-06-20_our_reduction.csv
    label: 'Keck spectrum of the quiet quasar, our reduction'
  - path: findings/code/at-2022sfb/keck_2025-06-20_pypeit.csv
    label: 'The same Keck spectrum, reduced with PypeIt'
  - path: findings/code/at-2022sfb/liverpool_2022-08-24_our_extraction.csv
    label: 'Liverpool Telescope spectrum near the maximum, our extraction'
  - path: findings/code/at-2022sfb/liverpool_2022-08-24_published.csv
    label: 'The same spectrum as published by the SGLF group (2022TNSCR2479); the errors are our estimate'
  - path: findings/code/at-2022sfb/control_quasars_ren2024.csv
    label: 'Ordinary quasars for comparison, from Ren et al. 2024 (CC BY 4.0)'
  repo: https://doi.org/10.5281/zenodo.25766954
  data_inputs: 'ZTF data release 24; Liverpool Telescope SPRAT spectrum of 24 August 2022; Keck LRIS spectrum of 20 June 2025 (Keck Observatory Archive, programme C357); Ren et al. 2024'
credit:
  observed_by: 'Zwicky Transient Facility; Liverpool Telescope spectrum: SGLF group (F. Poidevin, I. Pérez-Fournon and colleagues); Keck spectrum: programme of M. Graham (Caltech)'
  measured_by: Danielius Stasiulis with Claude (Anthropic)
  found_by: 'Brightening: SGLF group, from a ZTF alert sorted by ALeRCE. Comparison of the spectra: Danielius Stasiulis with Claude (Anthropic)'
data:
  survey: ZTF; Liverpool Telescope; Keck Observatory
  release: ZTF data release 24; Keck Observatory Archive, public since December 2026
  usage_rules: Public data; the acknowledgements that the archives ask for are in the Zenodo package
known_check:
  date: '2026-12-30'
  sources:
  - Transient Name Server, the official page of the object
  - arXiv, Zenodo, GitHub and Skydex, by name
  - The flare catalogue of He et al. 2026 (doi:10.3847/1538-4365/ae1d64)
  - 'Papers on quasars magnified by stars: Wang and Smith 2011, Lawrence et al. 2016, Bruce et al. 2017, Graham et al. 2017, Wang, Shu and Shangguan 2026'
  - The table of microlensing events in Gaia data release 4
  result: 'The brightening is known: it was reported by the SGLF group in August 2022, and He et al. 2026 list it among 28,504 flares of active galaxies. Nobody was found who says that a star caused it, or who compares the two spectra. Wang, Shu and Shangguan 2026 write that no quasar magnified by a star of our Galaxy has yet been confirmed. Not readable: SIMBAD (closed since 25 December 2026), NASA ADS and one index table of VizieR (B/assocdata/obscore).'
reported_to: 'Zenodo doi:10.5281/zenodo.25766954; Transient Name Server: not yet'
---

## Plain-language summary
A quasar is the bright core of a distant galaxy, where a huge black hole swallows gas. In August 2022 this one became almost three times brighter, and within about a hundred days it was back to normal. Two public spectra suggest that it did not flare by itself. More likely a star of our own Galaxy passed in front of it, and the gravity of the star worked as a magnifying glass.

## Introduction
When a star passes almost exactly in front of a more distant source, its gravity magnifies the light of that source for some weeks. This has been seen many thousands of times in front of other stars. For quasars it has been expected for decades (Wang and Smith 2011), but no case with a star of the Milky Way has been confirmed.

The brightening of 2022 was found by the SGLF group (F. Poidevin, I. Pérez-Fournon and colleagues). They took a spectrum near the maximum and recognised a quasar at redshift 2.36. He et al. 2026 list it among 28,504 flares of active galaxies.

## Methods
A star in front magnifies the whole quasar, so its broad lines and its light grow by the same factor. In a flare of the quasar itself the lines stay behind, because the gas that makes them lies about 60 to 160 light-days from the centre (Grier et al. 2019, Kaspi et al. 2021).

We compared the spectrum of 24 August 2022 (Liverpool Telescope, 2 m) with one of the quiet quasar of 20 June 2025 (Keck I, 10 m), which became public in December 2026. The quiet spectrum was multiplied by a smooth curve, and one number was left free: the strength of the broad lines relative to the light, 2022 divided by 2025. We reduced the raw Keck frames twice, with our own program and with PypeIt. The Liverpool spectrum holds only about two thirds of the light of that night, but what is lost at the slit does not change this number.

## Results
| Lines | Strength relative to the light, 2022 / 2025 |
| --- | --- |
| Si IV, C IV, He II and C III] together | 1.07 ± 0.10 |
| C IV alone | 1.08 ± 0.11 |
| C III] alone | 0.99 ± 0.17 |
| Strongest lines, measured blind by another AI system (Codex, OpenAI) | 1.11 ± 0.20 |
| Expected if a star magnified everything | 1 |
| Expected if the quasar flared and the light of the lines did not change | 0.37 |
| 34 other quasars whose light changed by a factor of 2.0 to 3.6 | middle value 0.57 |

None of 300 artificial spectra of a flare came out above 0.55. The light rose by the same factor in green, red and infrared, and there was no second peak from 2018 to October 2025. In the last ten days before the first spectrum, counted in the quasar's own time, the light almost doubled. Gas so far out could have followed by 13% at most.

## Discussion
This is a candidate, and nobody outside this project has checked it. The star has not been seen: a typical one would be roughly 200 times fainter than the quasar in red light and only about 0.024 arcseconds away from it in 2027. Such events should be rare, and we expect only 0.05 to 0.5 of them in all ZTF data. There is one spectrum near the maximum, from one night. From 52 to 126 days after the maximum the light lies 11% below the curve of a passing star (2 sigma). The Keck spectrum shows gas in the way at redshift 2.05, but a star there would need decades to pass and could not magnify the lines. Three of the 34 other quasars also reach 1.0 or more, but their two spectra lie two to four years apart, not weeks.

One more spectrum from July to November 2022 would settle the test, if anybody has one. Later, very sharp pictures could show the star itself.
