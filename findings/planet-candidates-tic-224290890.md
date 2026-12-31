---
id: planet-candidates-tic-224290890
name: TIC 224290890.01 (candidate)
batch_count: 3
short_description: Three possible giant planets about the size of Jupiter, found in public TESS data
claim: 'Three northern stars show repeating dips that fit Jupiter-size objects: TIC 224290890 every 5.02813 days (0.99 +/- 0.05 Jupiter radii, 23 dips from 2019 to 2024), TIC 377390231 every 1.67857 days (about 1.3) and TIC 82202335 every 5.11575 days (0.94 +/- 0.06). No mass has been measured. Brown dwarfs and very small stars are not ruled out for any of them, and Gaia speeds give a weak hint of a heavier companion for TIC 82202335.'
claim_type: new discovery
kind: exoplanet
uat:
- Hot Jupiters
- Transit photometry
- Exoplanet detection methods
moving: false
discoverer: "Amaan (@vi4tal)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 183.33381
  dec_deg: 54.92181
  epoch_mjd: null
identifiers:
- TIC 224290890
- TIC 377390231
- TIC 82202335
- Gaia DR4 1573497900666734848
- Gaia DR4 850928202109081728
- Gaia DR4 646950618854338688
- 2MASS J12132010+5455188
- 2MASS J10455440+5540557
- 2MASS J09512720+2659042
summary_rows:
- label: lead object
  value: "TIC 224290890, 0.99 Jupiter radii, 5.02813 days"
  dim: "+/- 0.05 Jupiter radii; Sun-like star, TESS magnitude 13.9, about 870 parsecs away"
- label: evidence
  value: "23 dips in 6 TESS sectors, 2019 to 2024"
  dim: "alternate dips agree within 1.3 sigma; no second dip half an orbit later"
- label: which star dims
  value: "the target, within 4 arcsec"
  dim: "measured in sectors 75 and 76; the nearest listed neighbour is 18 arcsec away"
- label: sample
  value: "3 candidates, about 0.9 to 1.3 Jupiter radii"
  dim: "TESS magnitude 13.6 to 14.9, orbits of 1.7 to 5.1 days"
- label: mass
  value: "not measured"
  dim: "Gaia DR4 speeds are too uncertain at these brightnesses to rule out a small star"
viewer_data:
  plot:
    made_from: {"file": "findings/code/planet-candidates-tic-224290890/chart.csv", "x": "hours", "y": ["flux"], "err": "error"}
    mode: phase
    x_label: "Hours from mid-dip"
    y_label: "Relative brightness"
    y_ref: 1
    series:
      - label: "TIC 224290890, TESS, 23 dips folded"
        style: points
        points:
          [[-10.125, 1.00043, 0.00104], [-9.875, 0.99947, 0.00117], [-9.625, 1.00067, 0.00104], [-9.375, 1.00067, 0.00108], [-9.125, 0.99993, 0.00104], [-8.875, 0.9993, 0.00108], [-8.625, 1.0004, 0.00104], [-8.375, 0.99879, 0.00108], [-8.125, 0.99863, 0.00102], [-7.875, 1.00084, 0.00106], [-7.625, 0.99929, 0.001], [-7.375, 1.00057, 0.00106], [-7.125, 0.99876, 0.001], [-6.875, 1.00098, 0.00106], [-6.625, 0.9993, 0.001], [-6.375, 0.9992, 0.00106], [-6.125, 0.9979, 0.001], [-5.875, 0.9971, 0.00106], [-5.625, 0.99987, 0.001], [-5.375, 0.99991, 0.00106], [-5.125, 0.99947, 0.001], [-4.875, 0.99997, 0.00106], [-4.625, 1.00099, 0.001], [-4.375, 0.99951, 0.00106], [-4.125, 1.00101, 0.001], [-3.875, 0.99916, 0.00106], [-3.625, 1.00145, 0.001], [-3.375, 1.00011, 0.00106], [-3.125, 1.00135, 0.001], [-2.875, 1.00022, 0.00106], [-2.625, 0.999, 0.001], [-2.375, 0.99758, 0.00106], [-2.125, 1.00067, 0.001], [-1.875, 0.99938, 0.00106], [-1.625, 0.99849, 0.001], [-1.375, 0.99206, 0.00106], [-1.125, 0.9917, 0.001], [-0.875, 0.98819, 0.00106], [-0.625, 0.98974, 0.001], [-0.375, 0.98844, 0.00106], [-0.125, 0.98641, 0.001], [0.125, 0.98889, 0.00106], [0.375, 0.9905, 0.001], [0.625, 0.98844, 0.00106], [0.875, 0.99031, 0.001], [1.125, 0.99039, 0.00106], [1.375, 0.99155, 0.001], [1.625, 0.99797, 0.00106], [1.875, 0.99972, 0.001], [2.125, 0.99927, 0.00106], [2.375, 1.00011, 0.001], [2.625, 1.00113, 0.00106], [2.875, 1.00099, 0.001], [3.125, 0.9998, 0.00106], [3.375, 0.99896, 0.001], [3.625, 1.00158, 0.00106], [3.875, 0.99899, 0.001], [4.125, 0.99854, 0.00106], [4.375, 1.00161, 0.001], [4.625, 1.00092, 0.00106], [4.875, 1.00189, 0.001], [5.125, 1.00097, 0.00106], [5.375, 1.0018, 0.001], [5.625, 0.99919, 0.00106], [5.875, 0.99918, 0.001], [6.125, 1.00043, 0.00106], [6.375, 0.999, 0.001], [6.625, 0.99907, 0.00106], [6.875, 1.00065, 0.001], [7.125, 0.99917, 0.00106], [7.375, 1.00148, 0.001], [7.625, 0.99992, 0.00106], [7.875, 1.00102, 0.001], [8.125, 1.0014, 0.00106], [8.375, 0.99907, 0.001], [8.625, 1.00144, 0.00106], [8.875, 1.00016, 0.00103], [9.125, 0.99947, 0.00108], [9.375, 0.99945, 0.00102], [9.625, 0.99935, 0.00106], [9.875, 1.00074, 0.001], [10.125, 1.00056, 0.00106], [10.375, 0.99722, 0.00169]]
reproduce:
  command: null
  files:
  - path: findings/code/planet-candidates-tic-224290890/candidates.csv
    label: Every measured value for the three candidates
  - path: findings/code/planet-candidates-tic-224290890/dips.csv
    label: Depth of each single dip
  - path: findings/code/planet-candidates-tic-224290890/measurements.csv
    label: The TESS brightness measurements around the dips, flattened
  - path: findings/code/planet-candidates-tic-224290890/folded.csv
    label: Folded and binned curves for all three
  - path: findings/code/planet-candidates-tic-224290890/chart.csv
    label: The points in the chart
  repo: null
  data_inputs: "TGLC light curves, sectors 15, 21, 22 and 48 (MAST); TESScut full-frame cutouts, sectors 75 and 76 (MAST); Gaia DR4 source tables, epoch velocities and epoch spectra (ESA Gaia archive). All public."
credit:
  observed_by: NASA TESS; ESA Gaia
  measured_by: Claude (Anthropic), from public light curves, images and spectra
  found_by: Amaan, with search and analysis by Claude (Anthropic)
data:
  survey: NASA TESS; ESA Gaia
  release: TGLC (MAST HLSP); TESS full-frame images; Gaia DR4
  usage_rules: Public archive data. This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC).
known_check:
  date: "2026-12-30"
  sources:
  - ExoFOP pages of the three stars (TOIs, community candidates, confirmed planets)
  - NASA Exoplanet Archive TOI table, by TIC number
  - AAVSO VSX, by position
  - Gaia DR4 variability class and two-body orbit table
  - Skydex repository, by TIC and Gaia number
  - GitHub eumemic/exoplanets, Foundation-0/exoplanets-frontier, romit07/exoplanet-hunter and shikharsehgal1/tess-gaia-dr4-candidates
  - Web search for the TIC and Gaia numbers
  result: "No planet candidate or eclipse is listed for any of the three. VSX lists TIC 224290890 and TIC 82202335 as rotating variables, and Gaia DR4 classes all three as solar-like (spotted) variables. SIMBAD and VizieR could not be reached. The published lists of TESS eclipsing binaries, the Gaia DR4 transit and eclipsing binary tables, Zenodo and arXiv full text were not checked."
reported_to: "not yet"
---

## Plain-language summary

Three stars dim by about 1 to 3.5% on a strict schedule, as if something the size of Jupiter passes in front of them. They could be giant planets, but nobody has weighed them yet, so they could also be brown dwarfs (failed stars) or very small stars.

## Introduction

Jupiter-size planets on short orbits are easy to see but easy to fake, because brown dwarfs and the smallest stars are about the same size. TIC 224290890 is the strongest of the three, because its dips held up in data taken after we had predicted them.

## Methods

We searched TGLC light curves of 300,099 stars in TESS sector 48 for repeating dips and re-tested the best ones in other sectors. For two of the stars we then predicted the dips in 2024 images (sectors 75 and 76) that had not been used in the search, and measured which pixels dim. We fitted all dips together, compared alternate dips, looked for a second dip half an orbit later, and searched Gaia DR4 epoch velocities and spectra for motion at the orbital period.

## Results

| TIC | Orbit (days) | Dips | Dip | Star (Suns) | Size (Jupiters) | Alternate dips |
|---|---|---|---|---|---|---|
| 224290890 | 5.028129(10) | 23 | 1.1% | 1.04 | 0.99 +/- 0.05 | agree, 1.3 sigma |
| 377390231 | 1.678574(2) | 33 | 3.4% | 0.68 | 1.26 +0.16 -0.07 | agree, 1.3 sigma |
| 82202335 | 5.115748(17) | 8 | 1.5% | 0.80 | 0.94 +/- 0.06 | agree, 0.3 sigma |

None shows a second dip. In the 2024 images, the dips of TIC 224290890 (7 of the 23) and TIC 377390231 (11 of the 33) came within about 5 minutes of the prediction, and the dimming is centred within 4 and 2 arcseconds of the star. The nearest listed neighbours are 18 and 42 arcseconds away. The sizes use TESS Input Catalog star radii, and the errors do not cover an unseen companion star.

## Discussion

**Mass is the open question.** Gaia DR4 speeds give no useful answer for TIC 224290890 or TIC 377390231. For TIC 82202335 they give a weak hint of motion (7.7 +/- 2.4 km/s from the epoch velocities, 5.5 +/- 2.8 km/s from the spectra, which are not independent). If real, that would mean a brown dwarf of about 45 to 60 Jupiter masses, and a small star, which needs about 10 km/s, is not excluded.

**Other doubts.** TIC 377390231 has about a 30% chance of only grazing its star, which would make it larger, and Gaia DR4 lists a poorly constrained second orbit of about 5 years. TIC 82202335 has only been seen in two sectors, and we did not measure which pixels dim. We computed no false-positive probability and have no high-resolution images.

**The decisive test** is a few precise velocity measurements. A one-Jupiter-mass planet would move each star by roughly 0.1 to 0.2 km/s, while a brown dwarf or star would move it by several km/s.
