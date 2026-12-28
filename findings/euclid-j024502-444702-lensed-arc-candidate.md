---
id: euclid-j024502-444702-lensed-arc-candidate
name: "Euclid J024502.2-444702"
batch_count: null
short_description: "A thin curved streak wrapped around the main galaxy of a cluster, probably a distant galaxy stretched by gravity"
claim: "Euclid DR1 VIS shows a thin curved streak about 5.7 arcsec long, 9.0 arcsec from the central galaxy of the cluster WH J024502.2-444702 (RA 41.25932, Dec -44.78386); its photometric redshift (1.06 to 1.31) is well above that of the galaxy (0.31 to 0.42) and of the cluster (0.44), so it is a strong-lens candidate with no confirmed spectrum and no earlier report found; it passed a later shape test, but the cluster is light for an arc this far out."
claim_type: new discovery
status: candidate
kind: strong-lens-candidate
uat:
  - Strong gravitational lensing
  - Galaxy clusters
moving: false
discoverer: "Siddharth Bansal (@Sidsolegend)"
discovered_date: "2026-12-27"
viewer: figure
images:
  cutout: null
  fov_arcsec: 45
  survey: legacy
  figure: findings/assets/euclid-j024502-444702-lensed-arc-candidate/figure.webp
  figure_caption: "Left: DESI Legacy Surveys DR10. Middle: Euclid VIS, 32 arcsec wide. Right: Euclid VIS, 12 arcsec around the streak; the dotted line is a 9 arcsec circle centred on the galaxy. North up, east left."
coords:
  ra_deg: 41.25932
  dec_deg: -44.78386
  epoch_mjd: null
identifiers:
  - "WH J024502.2-444702"
summary_rows:
  - label: "Shape test in Euclid VIS"
    value: "Passed: 3 of 3 cuts"
    dim: "at least 2 of 3: 32% of expert arcs, 1% of control streaks"
  - label: "Cluster mass M500"
    value: "1.15 x 10^14 Suns"
    dim: "lighter than all 66 matched clusters with expert arcs"
  - label: "Central galaxy"
    value: "z_phot 0.42 (Legacy DR10), 0.31 (Euclid DR1)"
    dim: "cluster z 0.44 in J/ApJS/272/39, 16 member galaxies"
  - label: "Main streak"
    value: "5.7 arcsec long, 8.6 to 9.5 arcsec from the galaxy"
    dim: "z_phot 1.06 (Legacy DR10), 1.31 (Euclid DR1)"
  - label: "Bend of the main streak"
    value: "circle of radius 8.7 arcsec (68%: 6.6 to 10.8)"
    dim: "fitted freely, its centre falls 1.4 arcsec from the galaxy"
  - label: "Short streak"
    value: "9.3 arcsec from the galaxy, next to the main one"
    dim: "z_phot 1.20 (Legacy DR10), 1.18 (Euclid DR1)"
reproduce:
  command: null
  files:
    - path: findings/code/euclid-j024502-444702-lensed-arc-candidate/catalog.csv
      label: "Positions and photometric redshifts"
  repo: null
  data_inputs: "Euclid DR1 VIS mosaic, MER catalogue and photometric redshifts; DESI Legacy Imaging Surveys DR10"
credit:
  observed_by: "ESA Euclid; DESI Legacy Imaging Surveys (DECam)"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "Euclid Wide Survey, DESI Legacy Imaging Surveys"
  release: "Euclid DR1, Legacy DR10"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-27"
  sources:
    - "lenscat (includes MasterLens), Euclid DR1 lens catalogue (ECLIPSE) and other lens lists; nearest entry 4.3 arcmin away"
    - "VizieR lens lists J/ApJS/243/17, J/A+A/668/A73, J/ApJ/909/27, J/ApJS/259/27"
    - "SIMBAD within 30 arcsec"
    - "NED within 1.5 arcmin"
    - "Web search by cluster name"
    - "Skydex findings"
  result: "No earlier report of this streak found. A full-text search of journals was not done."
reported_to: "not yet"
---

## Plain-language summary
A cluster of galaxies bends light passing by it, so a galaxy far behind can look stretched into a curved streak. This looks like one of those: a thin curved streak wrapped partly around the main galaxy of a known cluster, with colours that put it much further away.

## Introduction
Lensed arcs show how much mass a cluster holds, including its dark matter, and magnify distant galaxies.

## Methods
An automatic search of galaxies in cluster centres flagged a thin object lying sideways to the central galaxy, with a higher photometric redshift. A shape test on the Euclid VIS image then measured how long, thin and curved it is. On galaxies graded beforehand, that test in its strict form passed 2 of 22 expert-graded lenses and none of 20 ordinary galaxies. I fitted a circle to the streak with its centre and radius left free.

## Results
The streak spans about 35 degrees around the galaxy. Its freely fitted circle has a radius of 8.7 arcsec and is centred 1.4 arcsec from the galaxy, close to what lensing predicts for a streak 9.0 arcsec away. A shorter streak at almost the same distance from the galaxy has a similar photometric redshift. The streak is also visible in the DECam image, where it is much bluer than the galaxy (g-r 0.38 against 1.54).

I looked for a matching image on the opposite side of the galaxy after subtracting a copy of the photo turned by 180 degrees. No clear one is seen. An object 6.1 arcsec north of the galaxy has a photometric redshift of 0.92 to 0.99, but it is about 54 degrees away from the opposite direction and its colours differ, so I do not claim it.

### Shape and mass tests, added 27 December 2026
These tests were run after the page went up. The streak passes the shape test, but its cluster is light. I measured the length, width and bend of each streak in Euclid VIS with one script, at three brightness cuts (2.8, 5 and 9 sigma). The bend is given relative to a circle centred on the galaxy: 1 matches that circle, 0 is straight. To pass a cut, a streak must bend the right way by 0.4 to 1.9 at more than 2.5 sigma, be at least 3.5 arcsec long and be at least 6 times longer than wide.

| Comparison group | Streaks | Pass at least 2 of 3 cuts |
|---|---|---|
| Arcs graded A by experts, 6 to 16 arcsec from the lens (arXiv 2612.39596) | 60 | 32% |
| Streaks from my own search that point at the galaxy, so they cannot be arcs | 99 | 1% |
| Tangential streaks from my own search, picked at random | 59 | 0 |

About two thirds of the expert arcs fail, so a fail does not show that a streak is not an arc. The pass marks were set after a first look at the measurements, including those of my own candidates, so this is not a blind test.

This streak passes all three cuts, with bends of 1.66 +- 0.28, 1.61 +- 0.23 and 1.61 +- 0.19. That is more curved than a circle centred on the galaxy, and more than most of the expert arcs. The measurements are in the file shape_test.csv on the page five-cluster-lensed-arc-candidates.

A heavier cluster bends light further out. In the Wen & Han cluster catalogue (J/ApJS/272/39), this cluster has M500 = 1.15 x 10^14 Suns. The 66 expert arcs whose clusters are in the same list all sit in clusters of 1.27 or more. The expert search covered very few clusters lighter than about 1.35, so this comparison is weak for light clusters. Among 5,782 screened clusters of 1.35 to 2, only 3 have an expert arc beyond 8.5 arcsec. A single spiral galaxy without a heavy cluster around it would bend light only about 1 arcsec out.

## Discussion
The shape test supports an arc, and the cluster mass counts against it. My search looked at thousands of streaks, so even a 1% rate of false passes would leave dozens of chance ones. There is no confirmed spectrum, so this is a candidate. No counter-image was found, and a curved or disturbed background galaxy could give a similar shape. The central galaxy has spiral arms, which is unusual for the main galaxy of a cluster, and its two photometric redshifts differ. The Euclid DR1 automatic spectrum gives 1.38 for the streak, but the same pipeline gives a wrong value for the central galaxy, so it is not used here. A spectrum showing the streak well behind the cluster would settle it.
