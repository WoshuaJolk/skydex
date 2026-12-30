# Four stars at the hearts of nebulae: what each file is

| File | Content |
|---|---|
| stars.csv | one row per star: position, names, what was seen, by which telescopes, size |
| hen270_decam_i.csv | 17 DECam images in i: time, seeing, brightness on the common scale of 470 to 870 comparison stars, photon error, scatter and number of these stars, and the same for a steady star 7.5 arcsec away |
| hen270_wise.csv | WISE and NEOWISE, median of each visit, Vega magnitudes |
| hen270_gaia.csv, ppa1809_gaia.csv | Gaia DR4 light curves (year, G, BP, RP and errors) |
| uvqs1847_dupont_spectrum.csv | public UVQS spectrum (du Pont 2.5 m, 7 August 2014, 3 minutes), not flux-calibrated |
| uvqs1847_gaia_lowres.csv | Gaia DR3 low-resolution spectrum, used as flux scale for the lines |
| uvqs1847_spherex.csv | brightness in SPHEREx QR3 images, 31 August to 13 October 2026; rows with flagged_pixels > 0 are not used |
| uvqs1847_photometry.csv | GALEX, SkyMapper and WISE magnitudes for the temperature and the dust |
| ppa1809_decam_r.csv | 14 DECam images in r; the two with comparison scatter above 0.025 mag are not used for the slope |
| ppa1809_decam_comparison_slopes.csv | slope and brightness of 536 comparison stars in the same images |
| v886her_plates.csv | Harvard plate magnitudes (DASCH DR7, APASS scale, blue plates), one row per plate |
| v886her_control_stars.csv | the same two changes in ordinary stars, separately for the cameras ac and ai |
| v886her_other_telescopes.csv | Tycho-2 B_T, yearly medians of the photoelectric B of Arkhipova et al. 2007 (VizieR J/PAZh/33/679), APASS B |
| decam_photometry.py | from the DECam images to the two DECam tables |
| make_figure.py, verify.py | draw the figure; recompute the quoted numbers |
| results.json, searches.json | numbers that verify.py does not recompute; log of the searches |

The images themselves are public (NOIRLab Astro Data Archive) but not in this folder.

## How the numbers come about
- **Hen 2-70:** fade = magnitude minus the median before 2017.5 (DECam) or 2017.6 (WISE). Errors are 0.02 to 0.04 mag, larger when the star is faint, because it stands in the nebula. The WISE beam also holds a steady star 7 arcsec to the east, so the true infrared fade is deeper (1.3 to 1.7 mag). SkyMapper shows the fading too (1.18 +- 0.11 mag in i in April 2021), less deep than DECam at that time (1.5 mag); its images are shallower and blurrier.
- **UVQS J1847:** each line is fitted with a Gaussian on a straight continuum; strengths times the Gaia continuum give the line ratio. Density from the usual three-level model of O++ for gas at 10,000 to 20,000 K. Size: the gas mass that gives the H-beta light at that density and 6 kpc, as an even ball. Clumpy gas would fill a larger space. Temperature and light of the star: black body with dust of E(B-V) 0.04 to 0.15; the best fits lie at 40,000 to 65,000 K for E(B-V) up to 0.10. The density rests on the du Pont spectrum alone; SPHEREx shows the knot's lines of helium (1.083 micron, one image) and hydrogen (Brackett alpha, two dates).
- **PPA J1809-3233:** straight lines by least squares. The quoted Gaia error 0.002 allows for groups of close observations (0.0012 without). In the Gaia data 3 of 335 field stars have a slope as large, up or down. In DECam 51 of 536 comparison stars fade by as much or more, mostly stars brighter than PPA J1809-3233; none brightens as fast. We give no period for this star; the Skydex entry gaia-dr4-ztf-pn-binary-central-stars lists 0.083308 days from Gaia, not claimed there.
- **V886 Her:** medians of single plates; error of a median 0.01 to 0.02 mag. A camera counts in the control test when it has at least 15 plates in both periods. There are no plates between 1955 and 1967.

## Limits
- Whether the red star belongs to Hen 2-70 is not known. No spectrum was available to us. In DECam pictures in r and g the nebula looks the same after half a turn about a point 1.5 to 2.7 arcsec east of the star. Red stars this bright (G < 15.7, BP-RP > 1.8) would by chance stand within 2 to 2.5 arcsec of 10 to 20 of 3,070 nebulae (star counts around 24 of them); 8 of 2,427 red stars within 25 arcmin of Hen 2-70 vary by 20 per cent or more in Gaia DR3, all of them much redder.
- The fading of V886 Her on old plates was reported before us: Arkhipova et al. 1996 (Astronomy Letters 22, 470) found it almost 1.5 mag brighter on Moscow plates of the first half of the century.
- The infrared hydrogen lines of UVQS J1847 are 2 to 3 times stronger than H-beta of 2014 predicts: a second, denser part of the gas, or a change since 2014.
- V886 Her: the rise before 1930 rests on Harvard plates alone. Early plates may see colours slightly differently; the control stars show no such change.
