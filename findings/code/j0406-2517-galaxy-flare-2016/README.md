# The 2016 flare in J040608.41-251748.7: data and code

`uv run --with numpy python measure.py` rebuilds the numbers (about 10 seconds) and writes `numbers.json`. `uv run --with numpy,matplotlib,pillow python make_figure.py` draws the figure.

| File | Content |
|---|---|
| `gaia_epochs.csv` | Gaia DR4 epoch photometry (Gaia DR4 4890847523891612032): 195 passes that keep at least 3 CCDs and carry no rejection flag; magnitudes (Vega) and fluxes in electrons per second. Times are barycentric MJD on Gaia's own scale (TCB) |
| `gaia_positions.csv` | One row per pass from the epoch astrometry: mean position along the scan, scan angle, Gaia's colour factor |
| `flare_spectra.csv` | Gaia BP/RP spectra on six dates, minus the median of the passes before the flare, corrected for Galactic dust (E(B-V) 0.039), relative flux per nanometre |
| `gaia_passbands.csv` | Gaia DR4 passbands (nm, response) |
| `comparison_epochs.csv` | Gaia passes of SN 2016eay and SN 2017egm (superluminous supernovae), AT 2018fyk and AT 2019azh (tidal disruptions), Gaia16aax (active nucleus) |
| `decam.csv` | NOIRLab Source Catalog DR2, one row per exposure. `change_mag`: magnitude minus the quiet level (before April 2016), after the same change in the 53 to 100 neighbouring objects of the exposure is taken out. `field_galaxy_scatter`: scatter of 29 neighbouring galaxies treated the same way |
| `history.csv` | Pan-STARRS nights, ZTF medians of 60 days (3 or more points), WISE half-years (Legacy Surveys DR10), SkyMapper exposures; microjansky |
| `atlas.csv` | ATLAS forced photometry on difference images, every image from October 2015 to March 2019: MJD, filter (c 533 nm, o 679 nm), flux and error in microjansky, quality of the fit, 5-sigma depth, image name |
| `atlas_check.py` | `uv run --with numpy,scipy python atlas_check.py` prints the ATLAS numbers and writes `atlas_numbers.json` |

## ATLAS
The level before the flare is -30 (c) and -32 (o) microjansky, probably because ATLAS's comparison image contains some of the flare. We subtract it. One exponential with the same time scale in both colours is fitted to the 35 nights from September 2016 to March 2017 (chi-square per degree of freedom 1.7; errors enlarged to match). It falls by a factor e in 126 ± 7 days; a second analysis that left the final level free found 89 ± 17 days. The page therefore says "halved about every three months".

The ratio of cyan to orange is 1.31 ± 0.07 from the fit, and 1.23 to 1.40 (95%: 1.14 to 1.52) when whole nights are drawn again, those before the flare included. That is a black body of about 18,600 K (14,500 to 27,400) as seen from Earth, after Galactic dust and with one wavelength per filter; at 95% it is above 12,000 K with no useful upper limit. The zero level is the weak point: with zero in place of the level before the flare the ratio would be 1.42.

From August 2017 to March 2018 ATLAS still has about 32 microjansky more than before the flare in both colours; Gaia has fewer. We do not use this late light, because ATLAS's zero level is uncertain by about 10 microjansky.

## Temperature of the added light
As seen from Earth, in thousands of K. Multiply by 1.09 to 1.14 for the galaxy's frame.

| Date | G, BP, RP (`measure.py`) | Spectra (`measure.py`) | Second agent, G, BP, RP | Third agent, own calibration, not told the result |
|---|---|---|---|---|
| 2016-06-01 | 23.4 (20.2-28.2) | 27.1 | 23.4 | 29.5 |
| 2016-06-09 | 22.3 (19.6-25.8) | 25.8 | 22.0 | 22.4 |
| 2016-07-23 | 21.6 (18.9-25.3) | 22.9 | 22.0 | 31.2 |
| 2016-08-18 | 29.0 (23.6-38.5) | 23.6 | 29.7 | 31.4 |
| 2016-09-18 | 34.6 (25.8-56.4) | 31.4 | 32.2 | 33.0 |
| 2016-11-14 | 19.2 (15.8-25.3) | 19.0 | 19.5 | 22.2 |

The changes from date to date are not significant. Known hot white dwarfs came out up to 30% too cool in the third analysis. As a power law, f_nu goes as nu^1.2 to nu^1.6, bluer than quasars and blazars usually are. After January 2017 Gaia's colours are not trusted, because the galaxy's own red light is then larger than the flare.

Published disruptions come out too cool in this code: AT 2019azh at 10,000 to 11,000 K. A few single BP or RP readings of the comparison objects are wild (AT 2018fyk day 78, Gaia16aax days 0 and 176); they are left in the table and show up as a large `chi2`. Cool supernovae also have a large `chi2`, because they are not black bodies.

## Other checks
- **Place:** passes are fitted as galaxy centre plus the flare's share of the light times an offset, with and without a colour term. The 95% limits, from drawing whole dates again, are 1.9 and 2.5 mas; the two other analyses gave 1.4 and 2.6 mas. A planted offset of 5 mas in each axis comes back.
- **Lines:** fitted with a width of 10,000 km/s for redshifts 0.09 to 0.14. The largest values are H-alpha 16 ± 8 Å (redshift 0.09) and H-beta 17 ± 6 Å (0.14), neither of them clear after so many trials.
- **Redshift:** Legacy Surveys DR10 0.109 (68%: 0.098 to 0.124), REGALADE 0.094, Gaia DR4 0.095, GLADE+ 0.129. Two of our own estimates from the galaxy's colours gave 0.128.
- **Radio:** no source within 36 arcsec in RACS low, mid and high (typical noise 0.22, 0.16 and 0.16 mJy).
- **X-rays:** no source within 2 arcmin in eROSITA DR2; none within 20 arcmin in 2RXS, the Swift and XMM catalogues or the Chandra Source Catalog.
- **Infrared:** WISE W1 after the flare minus before: -1 ± 4%. AllWISE lists a marginal 12-micron detection (signal to noise 3.3), so weak activity or star formation cannot be ruled out.
