---
parent: tess-decam-dtn0002
id: dtn0002-sdss-2002-ps1-2011-2014-precovery
title: "DTN0002 precovered in SDSS (2002) and Pan-STARRS1 (2011-2014): arc grows from 6 to 23 years"
kind: follow-up
author: Frank Liao (@AMongolNamedFrank, ORCID 0009-0006-5192-8716, Independent Researcher)
date: 2026-12-17
summary: "SDSS frames of 2002-02-08 (g, r, i) and Pan-STARRS1 nightly stacks on 11 nights in 2011-2014 show DTN0002. An orbit fitted to DTN0002's own 18 DECam positions alone predicts all 14 to within 0.7 arcsec. D. Stasiulis found and reported it first."
reproduce:
  command: "python3 findings/followups/tess-decam-dtn0002/code/dtn0002-sdss-2002-ps1-2011-2014-precovery/heldout_check.py findings/code/tess-decam-dtn0002/astrometry.psv findings/followups/tess-decam-dtn0002/code/dtn0002-sdss-2002-ps1-2011-2014-precovery/sdss_2002_645.psv findings/followups/tess-decam-dtn0002/code/dtn0002-sdss-2002-ps1-2011-2014-precovery/ps1_2011_2014_F51_nightly_stacks.psv findings/followups/tess-decam-dtn0002/code/dtn0002-sdss-2002-ps1-2011-2014-precovery/decam_11_exposures_W84.psv out.json"
  files:
    - path: findings/followups/tess-decam-dtn0002/code/dtn0002-sdss-2002-ps1-2011-2014-precovery/sdss_2002_645.psv
      label: "SDSS (645) positions, 2002-02-08, g r i, ADES PSV. Forced measurements at a predicted position, S/N 6-8"
    - path: findings/followups/tess-decam-dtn0002/code/dtn0002-sdss-2002-ps1-2011-2014-precovery/ps1_2011_2014_F51_nightly_stacks.psv
      label: "Pan-STARRS1 (F51) positions, 11 nights 2011-01-16 to 2014-01-19, ADES PSV. Each row is a stack of 1-2 warps of one night (notes=K)"
    - path: findings/followups/tess-decam-dtn0002/code/dtn0002-sdss-2002-ps1-2011-2014-precovery/decam_11_exposures_W84.psv
      label: "Our own measurements of 11 DECam exposures that DTN0002 also measured, ADES PSV"
    - path: findings/followups/tess-decam-dtn0002/code/dtn0002-sdss-2002-ps1-2011-2014-precovery/heldout_vs_dtn0002_decam_orbit.csv
      label: "Held-out test: SDSS and Pan-STARRS positions minus the prediction of an orbit fitted to DTN0002's DECam positions only, with the prediction's 1-sigma"
    - path: findings/followups/tess-decam-dtn0002/code/dtn0002-sdss-2002-ps1-2011-2014-precovery/same_exposure_vs_dtn0002.csv
      label: "Same DECam exposures: our position minus DTN0002's, arcsec"
    - path: findings/followups/tess-decam-dtn0002/code/dtn0002-sdss-2002-ps1-2011-2014-precovery/heldout_check.py
      label: "Refits DTN0002's DECam positions (N-body) and predicts the SDSS and Pan-STARRS times; uses nbfit.py, bary.py, geom.py (planet positions from JPL Horizons)"
    - path: findings/followups/tess-decam-dtn0002/code/dtn0002-sdss-2002-ps1-2011-2014-precovery/nbfit.py
      label: "N-body orbit fit and prediction (Sun with inner planets, Jupiter, Saturn, Uranus, Neptune)"
    - path: findings/followups/tess-decam-dtn0002/code/dtn0002-sdss-2002-ps1-2011-2014-precovery/bary.py
      label: "Observer positions and site constants"
    - path: findings/followups/tess-decam-dtn0002/code/dtn0002-sdss-2002-ps1-2011-2014-precovery/geom.py
      label: "JPL Horizons vector queries"
  data_inputs: "SDSS DR17 corrected frames, run 2960 camcol 4 field 66 (data.sdss.org); Pan-STARRS1 DR2 single-epoch warps and stacks (MAST); DECam InstCal and Legacy Surveys DR11 (NSF NOIRLab); JPL Horizons"
images:
  figure: findings/followups/tess-decam-dtn0002/assets/dtn0002-sdss-2002-ps1-2011-2014-precovery/sdss_2002_gri_precovery.webp
  figure_caption: "Top: SDSS g, r, i, 2002-02-08 (54 s each). Middle: the same after removing the halo of a 15 mag star 7 arcsec away, as S/N maps (peaks 7.0, 7.7, 6.1). Bottom: Pan-STARRS1 stacks of 2010-2014, the same sky empty. Red circle (radius 2.5 arcsec): position predicted before the frames were opened. Rows 1-2 in SDSS detector orientation; row 3 north up, east left."
  crosshair: false
plot:
  mode: timeseries
  x_label: Year
  y_label: "Offset from DTN0002 DECam-only orbit (arcsec)"
  series:
    - label: "SDSS 2002 (g, r, i)"
      color: "#dc2626"
      style: points
      points:
        - [2002.104, 0.66]
        - [2002.104, 0.64]
        - [2002.104, 0.70]
    - label: "Pan-STARRS1 nightly stacks"
      color: "#1d4ed8"
      style: points
      points:
        - [2011.041, 0.14]
        - [2011.975, 0.22]
        - [2012.011, 0.07]
        - [2012.082, 0.24]
        - [2012.805, 0.20]
        - [2012.977, 0.23]
        - [2013.162, 0.21]
        - [2013.178, 0.06]
        - [2013.192, 0.04]
        - [2013.983, 0.38]
        - [2014.049, 0.44]
    - label: "Prediction 1-sigma"
      color: "#6b7280"
      style: line
      points:
        - [2002.104, 2.43]
        - [2011.041, 0.76]
        - [2012.011, 0.60]
        - [2012.977, 0.46]
        - [2013.983, 0.35]
        - [2014.049, 0.38]
evidence:
  - label: "Who was first"
    value: "Danielius Stasiulis (with Claude) found DTN0002 on 2026-12-10 and reported it to the MPC on 2026-12-11. We found the same body later, in TESS on 2026-12-16 (our working notes, not public). The discovery is his; this follow-up adds earlier epochs only"
  - label: "SDSS 2002"
    value: "2002-02-08 02:04-02:09 UTC, run 2960/4/66: star-like source in g, r, i at S/N 7.0, 7.7, 6.1 (about 12 sigma combined), g 22.76, r 22.18, i 22.04. The spot is empty in deeper Pan-STARRS1 stacks and in two later DECam exposures"
  - label: "Pan-STARRS1 2011-2014"
    value: "11 nights, 2011-01-16 to 2014-01-19, 4.6-10.2 sigma in nightly warp stacks along the motion (deep stack subtracted). Stacking all 33 usable exposures along the orbit gives 28.3 sigma"
  - label: "Held-out test"
    value: "An N-body orbit fitted only to DTN0002's 18 DECam positions (rms 0.035\" RA, 0.093\" Dec) predicts the 11 Pan-STARRS positions to 0.04-0.44\" (prediction 1-sigma 0.35-0.76\") and the 3 SDSS positions to 0.64-0.70\" (1-sigma 2.4\")"
  - label: "Same DECam exposures"
    value: "On the 11 DECam exposures both of us measured, our positions are within 0.03\" of DTN0002's, except 2021-01-22 (0.15\")"
  - label: "Orbit, 2002-2025"
    value: "53 positions (SDSS, Pan-STARRS1, DECam, ZTF, TESS), N-body: a 49.9221 +- 0.0020 AU, e 0.426617 +- 0.000020, q 28.6245 AU, i 33.948577 deg, node 227.259561 deg, peri 287.23539 deg (heliocentric osculating, J2000 ecliptic, epoch JD 2458503.85 TDB)"
---

## Findings

- **Same body, found first by D. Stasiulis.** DTN0002 was found and reported to the MPC before our work. We found the same body
  independently in TESS images, then in DECam, Pan-STARRS1 and SDSS. On the 11 DECam exposures we both measured, the positions
  agree to 0.03" or better (one exposure, 2021-01-22, differs by 0.15"). What this follow-up adds is the earlier epochs.
- **SDSS, 2002-02-08.** One 54 s drift-scan exposure per filter (run 2960, camcol 4, field 66). A star-like source lies about
  0.3" from the position our 2011-2025 orbit predicted, in each of g, r and i (S/N 7.0, 7.7, 6.1). Its magnitudes are within
  0.1-0.3 mag of those expected from the DECam brightness scaled to the 2002 distance (34.2 AU from the Sun). A 15 mag star is
  7.1" away. The S/N values are after removing its halo. Before removal, 33 other points on the same ring around the star reach
  at most 4.9 sigma. Nothing static is at the spot in the Pan-STARRS1 stacks (about 1 mag deeper) or in DECam exposures of
  2020-11-19 (g) and 2022-12-27 (r).
- **Pan-STARRS1, 2011-2014.** Single-epoch warps, with the deep stack subtracted and the exposures of each night co-added along
  the motion: 11 nights at 4.6-10.2 sigma. Two further nights were rejected (an artefact on MJD 56709, and 4.5 sigma but 3.5
  sigma off the fit on MJD 56737). These are stacked positions (ADES notes=K), not single-exposure detections.
- **Held-out test against DTN0002's own data.** We refitted DTN0002's 18 DECam positions alone with an N-body model. The fit
  reproduces the page's residuals (0.035" and 0.093" rms) and predicts our 14 earlier positions to 0.04-0.70". No coordinate is
  off by more than 1.7 sigma once our 0.2" measurement error is added to the prediction uncertainty.
- **What it changes.** The arc grows from 6 years (2019-2025) to 23 years (2002-2025). The orbit's uncertainties shrink, and the
  elements agree with the page's within the expected differences between heliocentric two-body and N-body fits.

## Caveats

- The SDSS and Pan-STARRS measurements were made at positions predicted from our orbit, which uses DECam exposures that
  DTN0002 also measured. The held-out test shows that the measurements agree with DTN0002's orbit. It is not a blind detection.
- Each SDSS filter alone is a 6-8 sigma detection next to a bright star. The case rests on three filters agreeing at the
  predicted place and on later, deeper images showing nothing there. The halo subtraction assumes the star's halo is round.
  The ring test does not depend on that.
- Pan-STARRS rows are nightly stacks of 1-2 exposures. Under the MPC's archive rules (December 2026), stacked positions are not
  detections, so they are offered as supporting astrometry.
- The TESS and ZTF positions in our orbit fit come from stacks and are not listed here.
