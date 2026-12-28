---
id: euclid-j030225-560935-lensed-arc-candidate
name: "Euclid J030225.4-560935"
batch_count: null
short_description: "A long thin streak beside a cluster's main galaxy, possibly a lensed distant galaxy; it did not pass a later bend test"
claim: "Euclid DR1 VIS shows a thin tangential streak about 6 arcsec long, 9.3 arcsec from the galaxy at RA 45.60565, Dec -56.15966 near the X-ray cluster eRASS1 J030223.4-560950; its photometric redshift (1.24) is well above that of the galaxy (0.47), but it did not pass a later test of its bend and the cluster is light, so it is a weak strong-lens candidate with no spectrum and no earlier report found."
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
  figure: findings/assets/euclid-j030225-560935-lensed-arc-candidate/figure.webp
  figure_caption: "Left: DESI Legacy Surveys DR10. Middle: Euclid VIS, 32 arcsec wide. Right: Euclid VIS, 10 arcsec around the streak; the dotted line is a circle centred on the galaxy. North up, east left."
coords:
  ra_deg: 45.60565
  dec_deg: -56.15966
  epoch_mjd: null
identifiers:
  - "eRASS1 J030223.4-560950"
summary_rows:
  - label: "Shape test in Euclid VIS"
    value: "Not passed: 0 of 3 cuts"
    dim: "at least 2 of 3: 32% of expert arcs, 1% of control streaks"
  - label: "Cluster mass M500"
    value: "1.05 x 10^14 Suns"
    dim: "lighter than all 66 matched clusters with expert arcs"
  - label: "Central galaxy"
    value: "z_phot 0.47"
    dim: "cluster eRASS1 J030223.4-560950, z 0.48 in NED, is centred 29 arcsec away"
  - label: "Main streak"
    value: "6.3 arcsec long, 9.1 to 9.6 arcsec from the galaxy"
    dim: "z_phot 1.24"
  - label: "Bend of the main streak"
    value: "0.05 to 0.07 +- 0.02 per arcsec"
    dim: "a circle centred on the galaxy gives 0.107"
  - label: "Second streak"
    value: "about 3 arcsec long, 10.2 arcsec from the galaxy"
    dim: "similar but not identical colours; no measurable bend"
reproduce:
  command: null
  files:
    - path: findings/code/euclid-j030225-560935-lensed-arc-candidate/catalog.csv
      label: "Positions, photometric redshifts and aperture fluxes"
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
    - "lenscat (nearest entry 37 arcmin away)"
    - "Euclid DR1 cluster-lens candidates (arXiv:2612.39596); its nearest screened image does not reach this galaxy"
    - "Euclid DR1 faint-lens candidate lists"
    - "Legacy Surveys cluster-lens list (arXiv:2601.11054)"
    - "SIMBAD within 1.8 arcmin and NED within 1.5 arcmin"
    - "arXiv and web search by cluster name"
    - "Skydex findings and attached data tables"
  result: "No earlier report of this streak found. A full-text search of journals was not done."
reported_to: "not yet"
---

## Plain-language summary
A cluster of galaxies bends light passing by it, so a galaxy far behind can look stretched into a curved streak. This looks like one of those: a long thin streak wrapped partly around a big galaxy, with colours that put it much further away. A later test could not show that it really curves around the galaxy, so it is now a weak candidate.

## Introduction
Lensed arcs show how much mass a cluster holds, including its dark matter, and magnify distant galaxies.

## Methods
An automatic search of known cluster centres flagged a thin object lying sideways to the central galaxy, with a higher photometric redshift. I then traced the streak in the sharper Euclid VIS image and measured its bend by fitting a parabola along its length.

## Results
The main streak spans about 39 degrees around the galaxy at a nearly constant distance. It has a bright northern part and a faint southern tail. Fitted over its whole length, the bend is 0.054 +- 0.024 per arcsec, or 0.070 +- 0.024 when a compact knot is left out. It is on the side expected for lensing, but shallower than a circle. The bright part alone is too short to show a bend (0.043 +- 0.057).

A second thin streak lies next to the tail, tilted by about 17 degrees from the first. Its Euclid and DECam colours are similar, but its g-r is redder by about 0.16 mag, so the two may or may not be the same source.

### Shape and mass tests, added 27 December 2026
These tests were run after the page went up, and the streak does not pass the shape test. I measured the length, width and bend of each streak in Euclid VIS with one script, at three brightness cuts (2.8, 5 and 9 sigma). The bend is given relative to a circle centred on the galaxy: 1 matches that circle, 0 is straight. To pass a cut, a streak must bend the right way by 0.4 to 1.9 at more than 2.5 sigma, be at least 3.5 arcsec long and be at least 6 times longer than wide.

| Comparison group | Streaks | Pass at least 2 of 3 cuts |
|---|---|---|
| Arcs graded A by experts, 6 to 16 arcsec from the lens (arXiv 2612.39596) | 60 | 32% |
| Streaks from my own search that point at the galaxy, so they cannot be arcs | 99 | 1% |
| Tangential streaks from my own search, picked at random | 59 | 0 |

About two thirds of the expert arcs fail, so a fail does not show that a streak is not an arc. The pass marks were set after a first look at the measurements, including those of my own candidates, so this is not a blind test.

At the lowest cut the two streaks merge into one object, with a bend of 0.19 +- 0.28. At the higher cuts they separate, and the main streak gives 0.45 +- 0.31 and 0.76 +- 0.37. It curves the right way each time, but never clearly enough to pass. Its length and thinness are similar to those of the expert arcs. The measurements are in the file shape_test.csv on the page five-cluster-lensed-arc-candidates.

A heavier cluster bends light further out. In the Wen & Han cluster catalogue (J/ApJS/272/39), this cluster has M500 = 1.05 x 10^14 Suns. The 66 expert arcs whose clusters are in the same list all sit in clusters of 1.27 or more. The expert search covered very few clusters lighter than about 1.35, so this comparison is weak for light clusters. Among 5,782 screened clusters of 1.35 to 2, only 3 have an expert arc beyond 8.5 arcsec.

## Discussion
The two tests make this a weaker candidate than when it was posted. There is no spectrum, so this is not confirmed. An edge-on or disturbed background galaxy could give a similar shape, and the bend is measured at only about two to three sigma. The faint tail could also belong to the second streak. Both redshifts of the galaxy and the streak are photometric. A spectrum showing the streak well behind the cluster would settle it.
