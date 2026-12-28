# Files for IRAS 17421-2659

`uv run --with numpy,pandas,scipy python check_numbers.py` works out the numbers on the page from the tables here. It needs no downloads and takes about 20 seconds.

| File | What it is |
|---|---|
| `check_numbers.py` | the numbers on the page |
| `make_figure.py` | the figure |
| `measure_images.py` | brightness of the star and of comparison stars on the VVV and VVVX images (needs the images) |
| `images.csv` | the 121 images, with ESO product names |
| `nir_J.csv`, `nir_H.csv`, `nir_Ks.csv` | result of `measure_images.py`: raw magnitudes, one row per image, one column per star |
| `comparison_stars.csv` | places and 2MASS magnitudes of the comparison stars |
| `gaia_visits.csv` | Gaia DR4 visits of the star and its two bright neighbours |
| `ztf_r.csv` | ZTF r light curves of the same three stars (SNAD copy) |
| `panstarrs_i.csv` | Pan-STARRS i images with seeing below 1.1 arcsec, star and eight comparison stars |
| `neowise.csv` | 3.4 and 4.6 micron, three separate measurements |
| `spherex.csv` | SPHEREx brightness, image by image: the star in three separate reductions (A, B, C) and three ordinary giants in the same images |
| `band_shapes.csv` | optical depth of the 3 micron band in ten carbon stars and two icy objects (ISO, atlas of Sloan et al. 2003), and of water ice from laboratory optical constants (Warren & Brandt 2008; Hudgins et al. 1993) |

## The VVV images, measured four times
The core of the star is burnt out in H and Ks, so its outer light was used there. The recipes were written separately. Changes in magnitudes, 2010 to 2015 and 2015 to 2018-19:

| Recipe | J | H | Ks |
|---|---|---|---|
| 1. this folder: J within 0.8 arcsec; H, Ks in half a ring of 1.2 to 2.0 arcsec, away from the neighbours | 0.82, 0.46 | 0.64, 0.34 | 0.37, 0.16 |
| 2. J fitted together with the neighbours; H, Ks in a full ring | 0.84, 0.48 | 0.52, 0.23 | 0.31, 0.13 |
| 3. star and neighbours fitted together, cores masked in H and Ks | 0.81, 0.47 | 0.55, 0.27 | 0.28, 0.12 |
| 4. J within 0.75 arcsec; H, Ks in half a ring of other radii | 0.82, 0.47 | 0.58, 0.31 | 0.38 to 0.40, 0.15 to 0.23 |

The J zero points differ by up to 0.12 mag between recipes; the changes do not depend on them. The 2010 level in J and H comes from a single night. In recipe 3 the star has the same centre in J, H (outer light) and Ks (outer light) to within 0.05 arcsec, less than 0.1 arcsec from the Gaia place; the comparison stars scatter by about 0.02 arcsec. The WISE place is 0.3 arcsec from the Gaia place, on the side of the bright neighbours.

## 1998
2MASS lists J 11.95 and H 10.25 for 2 July 1998, brighter than anything in VVV. Both are flagged as upper limits, because the two bright neighbours are blended in. Two separate fits of all stars together on the 2MASS J image give J 13.8 and 13.9 (uncertain by about 0.3); the second also gives H 11.3 and Ks 9.1. All are close to the level of 2010.

## NEOWISE
The star is saturated at 3.4 and 4.6 micron, so only its outer light can be used. None of the three measurements shows a brightening after 2017. They put the light of 2020 to 2024 below that of 2014 to 2017 by 0.06, 0.07 and 0.28 mag (3.4 micron) and by 0.14, 0.14 and 0.30 mag (4.6 micron). The spread of like stars is 0.04 to 0.18 mag, so we claim no fade there.

## The band at 3.1 micron
`check_numbers.py` fits every band shape to the three SPHEREx reductions, with a smooth continuum, a free depth and some constant light from neighbours. S Cephei, SS Virginis and R Sculptoris, all carbon stars, fit best in all three reductions. The best water-ice shape (crystalline) has 1.5 to 2.1 times their misfit, but it beats some other carbon stars. The misfits assume 4% errors, so only their order counts.

The C2 band at 1.77 micron does not show in the star: the points between 1.75 and 1.83 micron lie at 0.91 to 1.06 of a line through their surroundings in reduction A. The known carbon star CGCS 3857 (IRAS 17370-2432), measured the same way, lies at 0.82 to 0.93 there and also shows the 3.1 micron band. Light of the neighbours and warm dust may hide a weaker C2 band.

All three reductions use the light within 12 to 16 arcsec, which takes in both bright neighbours. Together these give about 0.08 jansky at 3.1 micron (our estimate, from Ks 9.9 and 10.2 in a fit of the 2MASS images and 0.04 jansky at 3.6 micron for the one 4.8 arcsec away in GLIMPSE). Next to the band we measure 0.6 to 0.75 jansky, and the band takes away 0.4 to 0.5.

## Does dust explain the rise?
From 2010 to 2013 Ks rose by 0.25 to 0.35 mag in the four recipes, and Pan-STARRS i rose by 0.26 mag. Behind ordinary interstellar dust a change in i would be 5 to 6 times the change in Ks (law of Cardelli et al. 1989), so more than 1 mag.

## Other catalogues at this place
MIPSGAL: 3.2 Jy at 24 micron, 0.2 arcsec away. Herschel Hi-GAL: 5.6 Jy at 70 micron (1.4 arcsec away), 1.5 Jy at 160 micron (3.2 arcsec), 0.7 Jy at 250 micron (4.0 arcsec). IRAS itself detected the source only at 12 micron (2.3 Jy); its place is 8 arcsec from the star. Between star and infrared source the link is the agreement of the J, H and Ks centres in the VVV images, not the IRAS place.

With MSX and AKARI the infrared light rises steadily: 1.7 Jy at 8 to 9 micron, 1.8 at 12, 2.4 at 15, 2.6 at 18, 3.0 at 21, 3.2 at 24 and 5.6 at 70 micron, measured in different years. Of 715 IRAS sources with a carbon-star spectrum (class C in Kwok et al. 1997) only 2 have a 25 to 12 micron ratio of 1.4 or more, as this star has. Rising light of this kind is common among young stars with much dust.
