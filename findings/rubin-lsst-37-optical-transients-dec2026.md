---
id: rubin-lsst-37-optical-transients-dec2026
name: "37 optical transients from the Rubin alert stream"
batch_count: 37
short_description: "37 newly named cosmic flares and likely supernovae found in the Rubin Observatory's nightly alerts"
claim: "37 previously unreported optical transients from public Rubin/LSST alerts now have official Transient Name Server names: AT 2026aqms to AT 2026aqnw, and AT 2026aqrt to AT 2026aqry. Their brightest detections run from 21.40 to 23.34 AB mag. All are unclassified candidates, and none has a spectrum."
claim_type: new discovery
kind: optical transient candidates
uat:
  - Transient sources
  - Supernovae
  - Time domain astronomy
  - Sky surveys
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  cutout: findings/assets/rubin-lsst-37-optical-transients-dec2026/during.webp
  cutout_label: "AT 2026aqmy · Rubin r+i · Jun 26 to Jul 14, 2026 (N up, E left)"
  cutouts:
    - src: findings/assets/rubin-lsst-37-optical-transients-dec2026/during.webp
      label: "AT 2026aqmy during the event · Rubin r+i · Jun 26 to Jul 14, 2026 (N up, E left)"
    - src: findings/assets/rubin-lsst-37-optical-transients-dec2026/before.webp
      label: "Same field before the event · Rubin template r+i, same brightness scale (N up, E left)"
    - src: findings/assets/rubin-lsst-37-optical-transients-dec2026/host_euclid.webp
      label: "The host galaxy, sharper · Euclid DR1 VIS, own brightness scale (N up, E left)"
  fov_arcsec: 5.0
  figure: findings/assets/rubin-lsst-37-optical-transients-dec2026/before_during_grid.webp
  figure_caption: "All 37 before (left) and during (right). Rubin alert images, 5.6 arcsec wide, lightly smoothed."
coords:
  ra_deg: 63.675671
  dec_deg: -48.035194
  epoch_mjd: 61217.42218
identifiers:
  - "AT 2026aqms"
  - "AT 2026aqmt"
  - "AT 2026aqmu"
  - "AT 2026aqmv"
  - "AT 2026aqmw"
  - "AT 2026aqmx"
  - "AT 2026aqmy"
  - "AT 2026aqmz"
  - "AT 2026aqna"
  - "AT 2026aqnb"
  - "AT 2026aqnc"
  - "AT 2026aqnd"
  - "AT 2026aqne"
  - "AT 2026aqnf"
  - "AT 2026aqng"
  - "AT 2026aqnh"
  - "AT 2026aqni"
  - "AT 2026aqnj"
  - "AT 2026aqnk"
  - "AT 2026aqnl"
  - "AT 2026aqnm"
  - "AT 2026aqnn"
  - "AT 2026aqno"
  - "AT 2026aqnp"
  - "AT 2026aqnq"
  - "AT 2026aqnr"
  - "AT 2026aqns"
  - "AT 2026aqnt"
  - "AT 2026aqnu"
  - "AT 2026aqnv"
  - "AT 2026aqnw"
  - "AT 2026aqrt"
  - "AT 2026aqru"
  - "AT 2026aqrv"
  - "AT 2026aqrw"
  - "AT 2026aqrx"
  - "AT 2026aqry"
  - "Rubin diaObject 170587117745864799 (AT 2026aqmy)"
  - "doi:10.5281/zenodo.25665029"
summary_rows:
  - label: named transients
    value: "37"
    dim: "498 detections above 5 sigma, 2026-06-26 to 2026-12-30"
  - label: brightest detection
    value: "21.40 to 23.34 AB mag"
    dim: "range across the 37; difference images, g, r, i or z"
  - label: setting
    value: "11 no host · 14 off-centre · 11 central · 1 unclear"
    dim: "position relative to the nearest galaxy in Euclid, DES or Legacy Surveys images"
  - label: shown here
    value: "AT 2026aqmy, i = 21.52 at first detection"
    dim: "0.21 arcsec from the centre of a faint spiral galaxy"
  - label: its fade in i
    value: "8.94 +/- 0.19 to 0.56 +/- 0.12 microJy"
    dim: "about 16 times, 26 June against the 30 Oct to 11 Nov average"
viewer_data:
  export_pill: "AT 2026aqmy, one of 37 Rubin transients · 140-day fade in four bands"
  plot:
    made_from: {"file": "findings/code/rubin-lsst-37-optical-transients-dec2026/lead_light_curve.csv", "x": "day", "y": ["flux_ujy"], "err": "err_ujy", "by": "band"}
    mode: timeseries
    x_label: "Days since first detection of AT 2026aqmy (2026-06-26 10:07 UTC)"
    y_label: "Extra light (microJy, nightly mean, Rubin difference images)"
    y_ref: 0
    legend_pos: top-right
    series:
      - label: "g"
        color: "#2563eb"
        style: points
        points: [[0.00, 3.510, 0.099], [9.99, 3.776, 0.398], [17.99, 3.133, 0.166], [125.72, 1.047, 0.201], [131.73, 0.631, 0.125], [133.83, 0.664, 0.164], [135.79, 0.746, 0.115], [137.82, 0.567, 0.097], [139.81, 0.677, 0.133]]
      - label: "i"
        color: "#d97706"
        style: points
        points: [[0.00, 8.939, 0.194], [2.01, 7.806, 0.502], [10.00, 6.607, 0.258], [18.00, 5.595, 0.270], [125.72, 0.256, 0.273], [131.81, 0.910, 0.333], [135.80, 0.605, 0.225], [137.83, 0.558, 0.194]]
      - label: "r"
        color: "#059669"
        style: points
        points: [[13.00, 6.736, 0.123], [126.76, 0.756, 0.184], [131.74, 1.050, 0.164], [133.89, 0.155, 0.315], [134.90, 0.576, 0.144], [138.80, 0.587, 0.106]]
      - label: "z"
        color: "#dc2626"
        style: points
        points: [[13.00, 6.041, 0.411], [126.77, 0.639, 0.359], [132.81, 1.014, 0.373], [134.91, 0.579, 0.440], [138.80, -0.548, 0.313]]
reproduce:
  command: "python3 findings/code/rubin-lsst-37-optical-transients-dec2026/recompute.py --live"
  files:
    - path: findings/code/rubin-lsst-37-optical-transients-dec2026/catalog.csv
      label: "All 37 transients: official names, positions, discovery and brightest magnitudes, setting and caveats"
    - path: findings/code/rubin-lsst-37-optical-transients-dec2026/detections.csv
      label: "The 498 Rubin detections above 5 sigma"
    - path: findings/code/rubin-lsst-37-optical-transients-dec2026/lead_light_curve.csv
      label: "Nightly brightness of AT 2026aqmy, as plotted"
    - path: findings/code/rubin-lsst-37-optical-transients-dec2026/lead_light_curve_excluded.csv
      label: "The one g-band night left off the plot: its two exposures disagree"
    - path: findings/code/rubin-lsst-37-optical-transients-dec2026/recompute.py
      label: "Recomputes the catalogue from the detections, or from the live public alerts with --live"
  repo: null
  data_inputs: "Fink LSST broker public API (sources, fp and cutouts endpoints), read 2026-12-31. Zenodo record 10.5281/zenodo.25665029 holds the first 31 objects."
credit:
  observed_by: "Vera C. Rubin Observatory, LSSTCam (public alert stream); Euclid DR1 for the host image"
  measured_by: "Rubin alert pipeline photometry served by the Fink broker; analysis by Brian Jordan with AI assistance"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Rubin LSST alert stream"
  release: "Public alerts, 2026-06-26 to 2026-12-30"
  usage_rules: "Rubin alerts, including their image stamps, are public. Euclid DR1 images are public."
known_check:
  date: "2026-12-27"
  sources:
    - "Transient Name Server, live position search at 10 arcsec for 31 objects (2026-12-26) and 5 arcsec for six (2026-12-27), just before reporting"
    - "AAVSO VSX, Milliquas and Gaia DR3; CatWISE2020 or AllWISE for infrared colours typical of active nuclei"
    - "Rubin alerts read again on 2026-12-31: the six objects with alerts since naming carry their AT names and no class"
    - "SkyDex main branch, 4,036 pages (2026-12-31): one overlap, AT 2026aqnu on the page rubin-long-plateau-hendrik"
  result: "No earlier report was found for any of the 37 when they were submitted. SIMBAD was unavailable for the last six. AT 2026aqnu was also found independently by Hendrik (@Ginandstocks), whose page appeared on 2026-12-27, the day after our registry report."
reported_to: "IAU TNS (Reports 302518, 302519, 302553, Dec 2026)"
---

## Plain-language summary
The Rubin Observatory photographs the southern sky every clear night and publishes an alert for everything that changes. We searched those alerts for new points of light that nobody had reported, and 37 of them now have official names; most are probably distant exploding stars.

## Introduction
Rubin sends far more alerts than anyone can check by eye, so real events can go unreported. Naming them early gives other telescopes a chance to follow the ones that are still bright.

## Methods
We kept stationary sources detected on at least two nights, then removed known variables, asteroids and likely active galaxies, and inspected the image stamps. In the first searches, the selection kept 61 of 67 and 61 of 68 known transients from largely the same test set. Of 42 finalists there, 31 were reported, 7 were held back and 4 were rejected (a known dwarf nova and three active galaxies). A late-December search kept only 31 of 46 known supernovae, below its 90% goal, so its six objects were each checked individually.

## Results
The attached catalogue lists all 37. The one shown here, AT 2026aqmy, was already at its brightest in i when Rubin first detected it on 26 June 2026. By late October to mid-November it had faded about 16 times in i, 10 times in r and 5 times in g.

The figure shows all 37, each from its alert with the highest signal-to-noise. The filter and magnitude printed there belong to that image, so they can differ from the brightest values in the catalogue. The "before" image of AT 2026aqru already contains the transient.

| Setting | Objects |
| --- | --- |
| No host galaxy seen | 11 |
| Off-centre in or near a galaxy | 14 |
| At the centre of a galaxy | 11 |
| Host unclear | 1 |

## Discussion
None of the 37 has a spectrum, so none is a confirmed supernova. The 11 central objects could instead be flares from a galaxy's black hole, and a distant dwarf nova is possible for some without a host. Five were seen on only two nights. The list is incomplete and should not be used to work out event rates.

AT 2026aqmy was not observed for 108 days in the middle of its fade. One g-band night is left off the plot because its two exposures disagree. The Zenodo record covers the first 31 objects only. That record and the registry remark give the wrong direction for AT 2026aqni, which lies south-west of its galaxy, not east. AT 2026aqnu was also found independently by Hendrik, whose [SkyDex page](https://skydex.org/rubin-long-plateau-hendrik) shows its flat light curve in more detail.

A spectrum of any object that is still bright would settle its type.

## Corrections
- 2026-12-31: added a figure with before and during images of all 37 transients. No measurement or claim changed.
