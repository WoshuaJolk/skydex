# Files

`verify.py` recomputes the quoted numbers from the tables here (numpy only, seconds). `make_figure.py` draws the figure.

| File | Content |
|---|---|
| `stars.csv` | The stars, positions, Gaia's redshifts and quasar probabilities in DR3 and DR4 |
| `spectra.csv` | Spectra of three stars, air wavelengths in angstroms. MUSE: light in a circle of 0.8 arcsec radius minus the surroundings (ring from 1.6 to 3 arcsec); the column `surroundings` is what was subtracted. SDSS: the public spectrum as it is |
| `line_test_empty_positions.csv` | Line strengths of the stars in NGC 253 and NGC 300, measured by a second program, with the same measurement at 24 empty positions beside each star |
| `ngc300_2013_spectrum.csv` | Three pieces of the reduced GIRAFFE spectra of the star in NGC 300, target `024_NGC300_00_54_49.93__37_40` of ESO programme 091.D-0015 (1 and 5 August 2013). The sky and the gas in the fibre are not subtracted. H alpha was not covered |
| `hubble_ngc1313.csv` | The star in NGC 1313 (`target` = 1) and its field stars, Hubble Source Catalog v3, AB magnitudes in a small circle, point-like sources only |
| `hubble_ngc1313_star.csv` | All Hubble Source Catalog measurements of that star |
| `hubble_gaia_ngc1313.csv` | The star and 30 others within 0.25 arcsec of a Hubble source: Gaia DR3 G and BP-RP, Hubble in 2003, 2004 and 2016 |
| `gaia_ngc5023.csv` | The star in NGC 5023, Gaia DR4 epoch photometry, G band, one row per passage |

# How the stars were chosen

Gaia's table of quasar candidates (`qso_candidates`), column `redshift_qsoc`, DR3 4.345 to 4.380, at places inside nearby galaxies. Then public spectra and Hubble images at their places. Down to magnitude 20.3, 40 of these sources had no published type in the lists and papers we had checked, the four reported here included. The others are not finished. The table is built to be complete, not pure: see the quasar probabilities in `stars.csv`.

# Checks

- H alpha heights from several extractions: NGC 253 11.4 to 13.5; NGC 300 10.6 to 11.6; NGC 5023 13.8 to 16.5 times the starlight.
- The place of each MUSE spectrum was checked by matching the image to Gaia stars; the sky coordinates stored with the cubes are off by up to 3 arcsec.
- Nebula test. The star in NGC 300 lies in the large nebula Deharveng 76, so gas had to be tested as the source of the hydrogen light. The H alpha image of each star is centred on it and as sharp as its starlight. [N II] 6583 is 3 to 4% of H alpha in NGC 300 (gas beside it 19 to 20%), 4 to 6% in NGC 253 (gas 50 to 55%) and 1 to 3% in NGC 5023. [S II] 6716 and 6731, 20% and 12% of H alpha in the gas in NGC 300, are at most 0.5% in the star. H alpha is broader than in the gas: 270 to 290 against 125 km/s in NGC 300, 145 to 170 against 130 km/s in NGC 253, where 15% of its light lies 250 to 500 km/s from the centre. In NGC 253 and NGC 300 weak doubly ionised oxygen proves nothing by itself: the gas beside both stars lacks it too. In NGC 5023 no gas beside the star was measured; there [O III] 5007 is 0.12 +- 0.02 of H beta, while metal-poor nebulae with [N II] as weak as this normally show [O III] stronger than H beta.
- Ionised iron in NGC 253: Fe II at 4924, 5018, 5169, 5317 and 6456 angstroms, fitted one by one in a third extraction, stand 4 to 10 times above their errors at +50 to +90 km/s. In `line_test_empty_positions.csv` the lines at 5018, 5169 and 5317 stand 22, 7 and 6 times above the scatter of the empty positions. The extraction in `spectra.csv` shows them less clearly.
- NGC 300: no Fe II emission. A feature at [Fe II] 5158 (4 times its own noise, 11 times the scatter of the empty positions) has no partner at 5262, so it is not claimed. In the peak pixel H alpha stands at +209 km/s; the fit of the whole line gives +177 to +180.
- The star in NGC 300 is variable no. 82 of Mennickent, Pietrzynski and Gieren (2004), 0.39 arcsec from Gaia's position: mean V 18.62, B-V 0.46, scatter 0.10 mag in 86 pairs of images from July 1999 to January 2000.
- A Wolf-Rayet candidate of Schild et al. (2003, no. 10) lies 5 arcsec from the star in NGC 300 and is about 1 mag fainter: another star.
- NGC 1313, brightening: 0.78 mag as measured, 0.75 to 0.77 after correcting for the different filters (F555W in 2003, F547M in 2016). The scatter of 0.06 mag of the field stars is a robust value; the plain standard deviation is 0.20 because one star faded by 1.06 mag. A star of about the same brightness 9.5 arcsec away went from 18.73 (December 2004) to 18.70 (February 2016). Circles of 0.12 to 0.5 arcsec on the images themselves give 0.67 to 0.77 mag for the star from 2004 to 2016 without a correction for the filters.
- NGC 1313, quasar: all light below 490 nm would be absorbed at redshift 4.37, but the star has magnitude 19.55 at 435 nm (2003), 20.10 at 336 nm and 21.58 at 275 nm (2014).
- NGC 1313, foreground star: Gaia DR3 gives a parallax of 0.05 +- 0.11 mas and a motion of 0.14 mas per year.
- NGC 1313, star clusters: Larsen (2004, A&A 416, 537) lists the object as n1313-317, 0.24 arcsec from Gaia's position, type 1 (likely or certain cluster). From one WFPC2 image he measured a full width at half maximum of 0.68 +- 0.61 parsecs; he calls objects below 0.5 parsecs essentially unresolved. The light added from 2003 to 2016 (19.37 to 18.59) is itself of magnitude 19.3, absolute -8.7. The nearest entry in the later list of Silva-Villa and Larsen (2011) is 4 arcsec away. That list is shifted by about 1.2 arcsec against Hubble's catalogue, away from the star.
- Journal tables in VizieR that hold one of the four, within 1.5 arcsec and by brightness the same star: NGC 300: Mennickent et al. 2004, Khan et al. 2010 and 2015 (mid-infrared sources, no type), Maravelias et al. 2026. NGC 1313: Larsen 2004, Khan et al. 2017 (mid-infrared sources, no type), Tranin et al. 2025, Maravelias et al. 2026. NGC 5023: D'Abrusco et al. 2009 (quasar candidates by colour), Vasconcellos et al. 2011 (classed as point-like), Tranin et al. 2025. NGC 253: none. Large lists made from Gaia or all-sky photometry are left out.
- A different star, in the nucleus of NGC 1313, is the supergiant candidate of Menezes and Steiner (2017).

# Data

ESA Gaia DR3 and DR4 (DPAC), CC BY-NC 3.0 IGO. MUSE cubes ADP.2016-11-18T15:51:58.329 (programme 098.B-0193) and ADP.2022-07-29T17:54:55.707 (programme 108.2289), GIRAFFE spectra ADP.2019-04-30T12:08:31.224, ADP.2019-04-30T12:08:31.448 and ADP.2019-04-30T12:14:37.856 (programme 091.D-0015, Mehner, Humphreys and de Wit), all from the ESO Science Archive Facility, CC BY 4.0. SDSS DR17 spectrum, plate 8377, MJD 57783, fibre 778. Hubble Source Catalog v3 (MAST), programmes 5446, 9774, 9796, 13364 and 13773.
