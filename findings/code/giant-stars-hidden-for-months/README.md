# Two giant stars hidden for months: what each file is

Times are MJD (UT; the Gaia times are TCB at the spacecraft, which makes no difference here). Magnitudes: Gaia, NEOWISE, AllWISE, Spitzer and 2MASS in the Vega system, ZTF in AB, ATLAS on its own scale (Gaia RP plus 0.35 times BP - RP).

| File | Content |
|---|---|
| stars.csv | names, positions, quiet brightness, temperature and gravity from Gaia DR3, classes in VSX and Gaia DR4 |
| gaia.csv | G magnitudes from the pages of Gaia Science Alerts, without the points marked untrusted or null |
| neowise.csv | single exposures of good quality without artefact flags; visit = the days of one pass, half a year apart; w1sat = share of saturated pixels at 3.4 micrometres |
| atlas.csv | 694 images in the orange filter: 297 of Gaia19edi (March 2016 to October 2026), 397 of Gaia20ees (September 2015 to October 2026) |
| ztf.csv | g and r magnitudes of Gaia20ees from the public light curves at IRSA, without flagged images. ZTF does not reach Gaia19edi |
| verify.py | recomputes the quoted numbers (standard library) |
| atlas_photometry.py | from the ATLAS cutouts, which are public but not in this folder, to atlas.csv |
| make_figure.py | draws the figure |
| searches.json | log of the searches |

## How the quoted numbers come about
- **Gaia19edi, 3.4 micrometres.** In normal light the star (7.18 in AllWISE, 7.15 in Spitzer's 3.6-micrometre band) saturates NEOWISE, which gives 6.85. The smaller depth uses AllWISE and the brighter faint visit, the larger one NEOWISE's own normal value and the fainter visit. The comparison with G from the faint visits to August 2020 needs no normal value: no pixel is saturated in those three visits. G at the times of NEOWISE is interpolated between the neighbouring Gaia points.
- **At the bottom.** Gaia19edi: from the first to the last ATLAS image fainter than 16.05 on the ATLAS scale; no image in between is brighter. Gaia20ees: from the first ATLAS image at the floor to the last one before the rise. The images before and after are 28 days earlier and 6 days later, so the true floor may be longer.
- **Fall and rise of Gaia19edi.** G 14.08 on 11 March 2019 and 14.10 on 15 February 2021 are 58 and 57 percent of the normal light; the days are counted from there to the first and from the last ATLAS image at the bottom.
- **Dust, not another star.** Where something opaque covers the giant (3,551 K), only its own glow is left. At 1,300 K that would be 9 percent of the giant's light at 3.4 micrometres; 5 to 7 percent were measured.
- **Errors for Gaia20ees.** At 3.4 and 4.6 micrometres: scatter of the 19 other visits. In g and r: 0.05 mag, set by the star's own pulse, because ZTF has only 6 and 12 clean images at the floor.
- **Pulse at the bottom.** ATLAS scatters by 8 percent there, against 6 to 13 percent in other years, and follows ZTF r with a correlation of 0.86 (12 images). Waves in late May and August 2020: 0.18 +- 0.03 and 0.12 +- 0.03 mag in ATLAS. If a pulsing giant had hidden a steady star that gave two thirds of the light, its pulse would have looked about three times as strong at the bottom.
- **Interstellar dust.** Absorption at 3.4 micrometres 0.039 and in G 0.789 of that in V (Wang & Chen 2019, ApJ 877, 116).

## Limits
- Both stars are behind the Sun from about November to January. The deepest months of Gaia19edi (October 2019 to February 2020) and the start of the fading of Gaia20ees fall into such gaps.
- ATLAS cannot separate Gaia19edi from a star 2.45 arcseconds away (Pan-STARRS r 16.75, i 16.21). It is negligible in normal light but gives most of the light ATLAS sees at the bottom; ATLAS shows the course and the dates, not the full depth. Gaia separates the two in G. Gaia's BP and RP light at the bottom is mixed and is not used. NEOWISE does not separate them either, but in its two faint visits the light that is left is centred 0.2 arcseconds from the giant, on the side away from the neighbour; so the neighbour gives little of it.
- The types come from colours, brightness and Gaia's coarse spectra. We know of no published classification spectrum.
- With one event each, any repeat must take more than about six years.

## Acknowledgements
We acknowledge ESA Gaia, DPAC and the Photometric Science Alerts Team (http://gsaweb.ast.cam.ac.uk/alerts). This work uses NEOWISE and AllWISE (NASA, JPL-Caltech, UCLA), ZTF (Caltech, IPAC, NSF), ATLAS (University of Hawaii, NASA; images from the PDS Small Bodies Node) and VizieR (CDS; mirror at the Center for Astrophysics).
