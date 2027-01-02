# AT 2022czy: third-flare window, flare comparison, XMM-Newton test

`python3 flares.py` (numpy only) recomputes the start dates, the interval, the comparison of the two flares, the limits on a third flare, the ultraviolet glow and the X-ray rates, and writes `aligned.csv` (the chart) and `third_flare_limits.csv`.

| File | What it is |
|---|---|
| images.csv | the galaxy in single ATLAS images (October 2019 to July 2020, 2022 to 2024, 2026) and Catalina images (2026), with a neighbouring galaxy, two check stars and blank sky measured the same way |
| flares_host_subtracted.csv | both flares with the galaxy taken off: ATLAS, Swift, ZTF, DECam |
| autumn_2026_extra.csv | ZTF on 29 October 2026 and ASAS-SN, above the quiet level |
| swift_ultraviolet.csv, swift_xrays.csv | every Swift visit, galaxy included |
| third_flare_limits.csv | 95% limits on a third flare for each start date |
| forecast.py | next start for two assumptions about the spread of the interval, weighed with the images |
| blackbody.py | temperature, luminosity and size of both flares |
| mosfit_summary.csv | MOSFiT `tde_shock` fits, five seeds per flare: 5, 16, 50, 84, 95% points of each parameter, and the evidence (lnZ). The seeds disagree: do not use one alone |
| galaxy_spectrum.py | stellar velocity dispersion and narrow lines from the public X-shooter spectrum |
| measure_images.py | photometry of the cutouts |
| xmm_9jan.py, xmm_predictions.json | measurement of XMM-Newton observation 0991802401 and the predictions, written before the data are public. The script asks for nothing before 9 January 2027 |

How the numbers come about
- Fluxes are in microjansky (AB) in a circle of 4.5 arcsec radius; each image is calibrated on Pan-STARRS stars. Check stars are never used for calibration.
- Galaxy light taken off: ATLAS from quiet months; DECam from images of 2014 to 2021; 225 nm from GALEX in 2010 (3.8 microjansky); 203 nm from Swift in early 2025 (4.4); 260 nm interpolated (6.5); 350 nm from SDSS (17.7).
- A third flare is compared with the orange light curve of the first or the second flare, with free size. Negative sizes count as zero. Other filters are assumed to rise by the same amount (cyan 0.8, ASAS-SN g 1.3 times).
- The quiet level for 2026 is that of January to early July 2026.
- XMM-Newton rates: the Swift spectrum (black body of 0.105 keV plus a weak steep tail, Galactic absorption) folded through the public EPIC-pn response. The script was tested on the public observation 0831790201 of AT 2018fyk: 0.194 counts per second from 0.5 to 2 keV against 0.201 in the ESA source list, and nothing at three empty places.

- MOSFiT 2.2.0, model `tde_shock` (the star is assumed to fall in on a parabola), dynesty with 20 live points per parameter, run until the remaining evidence is below 0.1. Slow-fading ATLAS points were averaged first. Flare 1: lnZ -11.6, -19.9, -11.9, -11.0, -8.4; flare 2: -11.4, -18.0, -9.5, -17.9, -18.6, each with an error of about 0.2. An earlier batch had stopped at a step limit and was thrown away.
- The rule for the fits was written after seeds 1 and 2 and before seeds 3 to 5: settled only if a second seed is within 1 of the best lnZ and its 68% ranges of black-hole and star mass overlap. Neither flare passed. Rows with seed "all" weigh the seeds by evidence and are given only for completeness.

Chosen after seeing the data: the three rise shapes, the flare templates, the error floors (4 microjansky per night for ATLAS, 8 and 5 for Catalina, 12 for ZTF).
