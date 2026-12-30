# Files

| File | What it is |
|---|---|
| `measure.py` | Prints the measured numbers of the page from the tables below; writes `results.json` |
| `results.json` | Those numbers |
| `field_stars.csv` | The star (first row) and 1,114 comparison stars: Pan-STARRS1 mean magnitudes, and their values in the SDSS, IGAPS and VPHAS+ exposures that hold the star. A value is blank when the star was measured in another exposure |
| `plates.csv` | The star and its neighbours on the red Palomar plate of 1955 (USNO-B1.0) and a red plate of 1991 (GSC 2.3). It agrees with its level of 2010 to 2014 on both, within their errors (0.2 and 0.1 mag) |
| `gaia_visits.csv` | Gaia DR4 brightness of the star per visit (`jd` in TCB) |
| `gaia_halfyears.csv` | Half-year medians of the star and 218 comparison stars |
| `ztf_release.csv` | ZTF light curve of the star (clean images only, to 20 October 2025), with the colour term of each image |
| `ztf_alerts.csv` | ZTF alerts, one row per image, 7 September 2019 to 28 December 2026. `magpsf_corr` is the total brightness, `reference` the magnitude of the reference image it was added to. Two rows with an empty band are i images |
| `ztf_comparison_seasons.csv` | Season medians (July to June) of 110 comparison stars, on the Pan-STARRS scale |
| `catalogue_values.csv` | Single catalogue values, with their sources |
| `allwise_field.csv` | AllWISE sources with W4 below 7.5 within 15 arcmin |
| `colour_models.csv` | How much more g dims than r, and r than i, for dust, for a cooling star and for a grey screen |
| `colour_models.py` | How these were computed; also prints the test of star against power law. Needs model spectra and filter curves that are not attached |
| `make_figure.py` | Draws the figure |
| `build_tables.py` | How the tables were cut out of the raw downloads (not needed for the check) |

Run: `uv run --with numpy,pandas python measure.py`

# Method

- **Scale.** Every change is counted from the star's mean Pan-STARRS magnitudes of 2010 to 2014 (g 18.464, r 17.604, i 17.138).
- **Older surveys and Gaia.** For stars of like colour and brightness in the same exposure, the survey magnitude minus the Pan-STARRS magnitude is fitted as a straight line in g-r and r-i. The star's distance from that fit is its change. The error is the scatter of one comparison star, not a formal error.
- **ZTF.** Magnitudes are moved to the Pan-STARRS scale with ZTF's own colour terms, using the star's colour in the same half year, and corrected by the small mean offset of the comparison stars. In ZTF's own filters, without this step, the star dims about 1.55 times as much in g as in r; the page quotes the Pan-STARRS scale.
- **Alerts** give the light missing against a reference image. One constant per filter ties them to the data release, from images that both contain (226 in r, 34 in g). After that, single r values of the two agree to 0.03 mag.
- **Errors** of ZTF values on the page are those of the median, rounded up. The spread between the data release and the alerts for the same months is 0.01 to 0.03 mag in r. In deep half years the data release misses the faintest g images, so g is taken from the alerts there. The errors of g against r on the page (1.47 ± 0.03, 1.52 ± 0.05, and 1.43 ± 0.03 for the four alert half years beyond 1.4 mag) are those under `ratio_shared_zero_point` in results.json. They are larger than those under `ratio_alerts` and `ratio_release`, because the zero-point error of the star is the same in every half year and does not average out.
- **Dust of its own.** The star without dust is assumed 0.1 mag brighter at 12 and 22 micron than in K, on the Vega scale. The chance of a stranger counts the 14 other sources within 15 arcmin that are as red (W2-W3 above 3) and bright (W4 below 7.2), and a circle of 1 arcsec. The distances of the 12 and 22 micron sources from the star (0.6 and 0.7 arcsec) were measured on unWISE images.
- **Star or galaxy.** Eight magnitudes from u to H before the fade, with any amount of foreground dust: chi-square 6 to 16 for stars of 5,900 to 6,500 K, 83 or more for any power law.

# Separate analyses

A first analysis, a hostile re-reading, a blind re-measurement and this one (all by AI agents) agree on the course of the fade. They differ in detail:

- Depth in r at the deepest: 1.63, 1.52 (median of July 2022 to June 2023, in ZTF's own filter) and 1.60 (September to December 2022).
- g against r: 1.46, 1.55 (ZTF's own filters) and 1.47 from alerts or 1.52 from the data release of 2018 to 2021.
- Comparison stars in Gaia: none of the 218 used here changed by 0.3 mag between 2014-15 and 2019. In the first analysis' own set of 136 one did, in G only, with flat BP and RP: a fault of that star's G data.
- r on 6 January 2016: two images, 0.07 and 0.09; g 0.10 to 0.13.

# Left out

- **NEOWISE.** At 3.4 micron the star became 0.09 mag fainter between 2014-17 and 2021-24, at 3 to 5 sigma depending on the seasons chosen; nothing is seen at 4.6 micron. This leans towards dust, but it assumes that the dust's own light stayed constant.
- **SPHEREx.** One exposure each in J and H (November 2025) suggests a smaller fade in the infrared, but the comparison star nearest in brightness reads low as well.
- **Which dust law.** The value of R_V that fits depends on the published formula (2.0 to 2.7), so none is quoted.
- **Gaia's own low-resolution spectra.** Between the visits before mid-2016 and those after September 2018 the star lost about 0.9 mag at 440 nm, 0.5 mag at 650 nm and 0.3 mag at 945 nm. A grey screen and a star that cools at fixed size fit badly (chi-square 164 to 180 and 34 to 48 for 16 values); dust (8 to 12) and a star that cools and swells (7 to 11) both fit. The ranges cover several dust laws (R_V 2.3 to 3.1), model spectra and error estimates.
