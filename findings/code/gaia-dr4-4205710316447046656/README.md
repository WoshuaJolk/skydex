# Gaia DR4 4205710316447046656: files

`check_numbers.py` rebuilds the quoted numbers from the tables here in a few seconds: `uv run --with numpy,pandas python check_numbers.py`. The other scripts need the public images, which are not attached.

| File | What it is |
|---|---|
| `gaia_visits.csv` | Gaia DR4 epoch photometry of the star and of the neighbour (Gaia DR4 4205710320763031424). Kept: visits with 3 or more CCDs and no quality flag on them. `jd` is Gaia's barycentric time (TCB). BP and RP mix some light of the two stars and are not used on the page |
| `gaia_field_changes.csv` | Change in G of 209 field stars (G 17.3 to 18.9, within 2 arcmin) from before 24 August 2018 to after August 2019 |
| `panstarrs.csv` | Pan-STARRS1 DR2 detections of both stars, each adjusted by the median shift of the stars around it |
| `ztf_images.csv` | Brightness of both stars on 736 ZTF images, in microjansky (magnitude = 23.9 - 2.5 log10), made by `star_fit.py` |
| `ztf_control_stars.csv` | Medians of a year for the control stars of the same fits |
| `field_stars.csv` | Positions, motions and magnitudes (Gaia, Pan-STARRS) of the stars in the fits |
| `planted_copies.csv` | Eight copies of the star, with its measured fade, planted next to other stars in a third of the images and measured the same way |
| `other_fits.csv` | Loss per year from two other fits of 99 ZTF images, written separately |
| `aperture_seasons.csv` | Result of `aperture_sum.py` |
| `unwise_periods.csv` | Result of `infrared_pair.py` |

## How the ZTF numbers are made
One exposure a night at most, field 385, CCD 15, quadrant 2, seeing below 3.2 arcsec, airmass below 1.8. All Gaia stars to G 20.6 are fitted together, with places fixed from Gaia. Steady stars set the zero point of each image, tied to Pan-STARRS with a colour term. The loss is counted from the level before 24 August 2018 (21 images in r, 12 in g).

When the fade began depends on the assumed shape. A constant level followed by a straight decline, fitted to Gaia G and ZTF r and g up to October 2018, starts best on 23 July 2018 (2 sigma: 26 June to 7 August); a curved decline starts earlier. The dip of 0.05 mag in r on five images of 4 to 18 August is not proof by itself: ZTF's own catalogue shows only 0.02 there. So the page says "mid-2018".

The program was first written by an AI agent that was asked to measure the star but was not given our numbers. Its result and our first fit agree to 0.05 mag in r in every year.

## How well it works
- The planted copies come back with an r loss of 1.07 to 1.32 mag for 2025, where 1.19 was planted, and with a ratio of the g loss to the r loss of 1.01 to 1.26, where 1.07 was planted. So a single star next to a neighbour is good to about 0.1 mag, and the ratio tends to come out a little high.
- `aperture_sum.py` adds up all light within 4.5 arcsec of the star, neighbour included. The light missing from that circle is 71 +- 3% of the star's red light in 2025 and 57 +- 3% in 2026; the star-by-star fit gives 67% and 60%.

## Infrared
The unWISE coadds are cumulative, so single periods come from differences. The star and its neighbour are one spot to WISE. The pair fell by 31 +- 4% at 3.4 micron. If the star gives 71% of the pair's light, as it does at 2.1 micron in the VISTA Hemisphere Survey (Ks 14.79 and 15.76), its own loss is 0.6 mag. Three other ways of separating the two stars gave 0.4 to 0.5 mag. The 31% is for a circle of 2.5 pixels and a sky ring of 6 to 11 pixels; circles of 1.5 to 3.5 pixels (`R` in `infrared_pair.py`) and other rings give 25 to 35%, which is 0.3 to 0.7 mag for the star. The page therefore says "roughly 0.3 to 0.7". At 4.6 micron the pair fell too, by 48 +- 8%, but the 2018 value there is already 22 +- 9% low, so we quote no number on the page.

SPHEREx observed the pair in 2025 and 2026. Between 0.7 and 3.3 micron the star is fainter than expected, but single comparison stars are off by as much beyond 1 micron. At 3.3 to 3.8 micron the light left is 1.0 +- 0.3 of normal, about one standard deviation from the WISE value. The SPHEREx measurements are not attached.

## Expected from dust
Cardelli, Clayton & Mathis (1989) at 0.485, 0.645 and 3.35 micron, for R_V 3.1 and 5.5.

## Kind of star
Inferred only. Pan-STARRS g - i is 1.69 and the reddening on this line of sight is about E(B-V) = 0.3. A dwarf of that colour and brightness would be about 1.3 kpc away and have a parallax near 0.7 mas; Gaia DR4 gives 0.09 +- 0.12 mas. The Gaia DR4 table ap_xp, from the coarse BP and RP spectra, lists 5,095 K, log g 3.19, 4.2 solar radii and 7.5 kpc, but with E(B-V) = 0.64, twice the reddening used here.

## Earlier listings
Chen et al. (2020, ApJS 249, 18, table of suspected variables; ZTF data release 2) list ZTFJ190341.28-063055.8 with an amplitude of 0.61 mag in g and 0.13 in r and two different formal periods (2.0 and 0.026 days), neither of them significant (log false-alarm probability -0.7 and 0.0). ZTF has sent alerts for it since 9 April 2019 (ZTF19aapqujk; 581 at the ALeRCE broker by 20 October 2026, every one fainter than the reference image).
