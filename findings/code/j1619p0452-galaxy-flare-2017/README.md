# The 2017 flare in WISEA J161927.93+045242.2: data and code

`uv run --with numpy python measure.py` rebuilds the quoted numbers in a few seconds and writes `numbers.json` and `series.csv`. `uv run --with numpy,matplotlib,pillow python make_figure.py` draws the figure.

| File | Content |
|---|---|
| `gaia_epochs.csv` | Gaia DR4 epoch photometry of source 4436986372537571456, 77 passes, Vega magnitudes. Times are barycentric MJD on Gaia's own scale (TCB). `clean_BP`, `clean_RP`: no blending or rejection flag. The RP value of 29 August 2017 (16.54) holds light of another object, seen as a sharp spike in that visit's spectrum, and is not used |
| `gaia_passbands.csv` | Gaia DR4 passbands (v3.5), averaged in steps of 4 nm |
| `gaia_positions.csv` | One row per pass from the epoch astrometry: mean position along the scan, its error, scan angle |
| `comparison_positions.csv` | The same for 42 Gaia sources without motion, as bright (G 19.8 to 20.6) and about as extended as this galaxy |
| `decam.csv` | Brightness of the galaxy, field stars and field galaxies in 23 public DECam images (19 g, 4 r), after smoothing all images to the same sharpness. Aperture radius 8 pixels = 2.1 arcsec. Only differences between objects in the same image mean something |
| `ztf.csv` | ZTF DR24 light curves, fields 482 and 1528, from the SNAD copy; times already corrected to the Sun |
| `ztf_alerts.csv` | The 638 detections in ZTF's public alerts under ZTF19aapvtgw, from ALeRCE. `sign` -1: fainter than the comparison image. All are -1 |
| `ztf_references.csv` | ZTF's comparison ("reference") images here, with the dates of the first and last exposure in each (IRSA). Those of field 482, the main one, hold light of the flare |
| `colour_controls.csv` | g - r of the added light 150 to 400 days after the peak (own frames, dust of our Galaxy removed) for published events, same method. Empty: too faint. Types, peak dates and redshifts of the supernovae: ZTF Bright Transient Survey (Fremling et al. 2020, ApJ 895, 32; Perley et al. 2020, ApJ 904, 35). Those of the disruptions: manyTDE (Mummery et al. 2024, MNRAS 527, 2452); discovery papers: van Velzen et al. 2021 (ApJ 908, 4), Hammerstein et al. 2023 (ApJ 942, 9) |
| `desi_spectrum.csv` | DESI DR1 spectrum of 2022-04-23 (target 39627909542973985), three stretches |
| `series.csv` | What the figure shows |

## The same quantities from separate analyses

| | `measure.py` | First agent | Second agent | Third agent, not told the result |
|---|---|---|---|---|
| Light on 2 August 2017 (times the quiet level) | 9.18 | 9.2 | 9.2 | 9.2 |
| DECam, 25 April 2017 against April 2016 (mag brighter) | g 0.04, r 0.03 | g 0.01 to 0.03, r 0.00 | g 0.03 to 0.05, r 0.02 to 0.03 | g 0.02, r 0.02 |
| DECam, June 2021 (mag brighter in g) | 0.14 against 2016, 0.11 against 2017 | 0.12 to 0.15 against 2016 | 0.12 to 0.13 and 0.07 to 0.08 | about 0.1, called tentative |
| Black body, galaxy's frame, August 2017 (K) | 10,500 (9,500 to 11,600) | 10,300 | 10,500 (9,400 to 11,800) | 10,400 from colours, 12,000 from spectra |
| The same, January 2018 (K) | 14,700 (10,500 to 27,000) | 15,300 (12,400 to 20,800) | | 14,800 (12,600 to 18,100), January to March |
| The same, August to October 2018 (K) | 9,700 (7,700 to 13,500) | 9,800 (7,500 to 14,600) | 9,500 (7,200 to 15,100) | 9,200 from spectra, 11,200 from colours |
| Luminosity on 2 August 2017 (erg/s, black body of 10,000 to 12,000 K) | 0.9 to 1.1e44 | | | 0.9 to 1.1e44 |
| Energy until January 2020 (erg) | 1.2e51 | 1.2e51 (corrected for a missing factor pi) | | at least 1.5e51 |
| Offset from the quiet centre (mas) | 7.3 | 7.3 | | 7.0 |
| ZTF g - r of the added light, 150 to 400 days later | -0.11 +- 0.04 | -0.15 +- 0.05 | -0.05 to -0.27 in three periods | |

## Limits of the tests
- **Rules set before the tests** for a disruption candidate: (1) over 12,000 K at the peak and over 10,000 K at 100 to 400 days: not met; (2) at the centre: met; (3) a single flare in Gaia and ZTF: met; (4) no active nucleus: not shown; (5) the spectra near the peak fit a plain hot body better than every supernova type: not met, hydrogen-rich young supernovae fit as well. Types Ia, Ib and Ic and a quasar fit clearly worse.
- **Heat:** the numbers are colour temperatures, corrected only for dust in our own Galaxy (E(B-V) = 0.057). The 30 disruptions of Hammerstein et al. (2023, table 6; fits with ultraviolet data) had 12,600 to 36,000 K at their peak. Dust in the host with E(B-V) = 0.1 or 0.2 would raise 10,500 K to about 13,000 or 17,000 K. ZTF's g - r of -0.11 +- 0.04 (150 to 400 days later) is that of a black body of about 12,000 K (11,400 to 12,900 K) in the galaxy's frame, taken at 478.3 and 641.7 nm, the pivot wavelengths of ZTF's filters. From 2019 on the added light is too faint for a colour.
- **Colour comparison:** chosen after the colours had been seen. "Best measured" means an error under 0.15 mag: 12 of 22 type IIn supernovae, 5 of 9 disruptions. Among the others, two supernovae lie at -0.64 +- 0.32 and -0.13 +- 0.18, and four disruptions between +0.1 and +0.9. Published disruptions were partly selected for being blue. Only one superluminous supernova was bright enough (+0.10 +- 0.19). Days are counted from the peak for the comparison events, from 2 August 2017 for this flare.
- **ZTF** began in March 2018, so its zero level is the time since August 2021. If some of the flare's light was still there, ZTF's added light is a lower limit.
- **DECam in 2016 and 2018:** the galaxy lies 26 to 50 pixels from the edge of the detector, and there is one image per band. In the r image of 2016 the outer ten columns are faulty. An early check that counted them as sky read the galaxy too faint in 2016, and so 0.09 and 0.14 mag brighter in r in April 2017. Without them, the middle value of the April 2017 images is 0.03 to 0.05 mag brighter in g and 0.03 in r, for every aperture radius from 1.6 to 3.7 arcsec. Single g images give 0.01 to 0.06, one of them 0.10 at the widest radius, with only seven comparison stars.
- **Place:** in the third agent's fit, false or real offsets of 0.1 to 30 mas came out for 14 published disruptions. Gaia alone cannot place such a flare better than about 0.01 to 0.02 arcsec.
- **Galaxy:** in the DESI spectrum [N II] is 0.8 to 0.9, [S II] 0.9 to 1.2 and [O I] 0.2 to 0.25 times as strong as H-alpha. Strong H-delta absorption (4 to 7 A) shows stars formed within about the last billion years. A broad H-alpha line of 7 +- 4 A is not significant.
- **Not used:** NEOWISE shows no infrared brightening that we can claim.
