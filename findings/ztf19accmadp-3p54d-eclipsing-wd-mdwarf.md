---
id: ztf19accmadp-3p54d-eclipsing-wd-mdwarf
name: "ZTF19accmadp: 3.54-day eclipsing white dwarf + M dwarf candidate"
short_description: "A cool white dwarf candidate hidden for 50 minutes every 3.5 days by its red-dwarf companion"
claim: "ZTF19accmadp (Gaia DR3 2044391857234811776, G = 18.9, about 300 pc) shows a flat-bottomed, 50-minute eclipse every 3.538417 d, 0.64 mag deep in ZTF r and 0.22 mag in ZTF i with no secondary, seen in ZTF (2018-2025) and, in a blind test, in ATLAS (2015-2026). The eclipse depths and Gaia DR4's low-resolution BP/RP spectrum fit a cool white dwarf eclipsed by an M4-5 dwarf; this is a candidate, because no line-resolving spectrum has been found."
claim_type: new discovery
status: candidate
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - White dwarf stars
  - M dwarf stars
  - Close binary stars
moving: false
discoverer: "Mitch Coolican (@fib125), with AI agents (Claude)"
discovered_date: "2026-10-09"
viewer: data-plot
images:
  survey: auto
  fov_arcsec: 60
coords:
  ra_deg: 286.593707
  dec_deg: 34.072949
identifiers:
  - "ZTF19accmadp"
  - "Gaia DR3 2044391857234811776"
  - "TIC 42385720"
  - "2MASS J19062249+3404225"
  - "WISEA J190622.47+340422.6"
summary_rows:
  - label: Ephemeris (BJD_TDB)
    value: "2459464.7846(5) + 3.538417(7) E"
    dim: ZTF 2018-2025, one period across g, r, i
  - label: Eclipse
    value: "49.7 ± 2.3 min first to last contact"
    dim: flat bottom about 37 min; ingress and egress unresolved
  - label: Depth
    value: "r 0.64 ± 0.02, i 0.22 ± 0.04, g at least 0.9 mag"
    dim: g falls below ZTF's detection limit; secondary < 0.06 mag in r
  - label: ATLAS (blind test)
    value: "1.02 ± 0.16 × the depth predicted from ZTF"
    dim: after removing points with χ/N ≥ 10
  - label: Distance
    value: "parallax 3.38 ± 0.11 mas (Gaia DR4)"
    dim: M_G ≈ 11.5, about 3 mag below the main sequence at its colour
reproduce:
  command: "python3 -I -B findings/code/ztf19accmadp-3p54d-eclipsing-wd-mdwarf/verify.py"
  files:
    - path: findings/code/ztf19accmadp-3p54d-eclipsing-wd-mdwarf/eclipse_lightcurve.csv
      label: The numbers in the chart
    - path: findings/code/ztf19accmadp-3p54d-eclipsing-wd-mdwarf/verify.py
      label: Standard-library check that re-measures the eclipse, the BP/RP spectrum fits and the control counts
    - path: findings/code/ztf19accmadp-3p54d-eclipsing-wd-mdwarf/ztf_photometry.csv
      label: ZTF g, r, i light-curve points (catflags = 0), BJD_TDB mid-exposure, with ZTF light-curve IDs
    - path: findings/code/ztf19accmadp-3p54d-eclipsing-wd-mdwarf/atlas_photometry.csv
      label: ATLAS c, o forced photometry after quality cuts and χ/N < 10, with the local 30-day baseline and exposure names
    - path: findings/code/ztf19accmadp-3p54d-eclipsing-wd-mdwarf/eclipses_2027.csv
      label: All 103 eclipses of 2027 (BJD_TDB and UTC, 1σ, contacts) with observability from La Palma, Mauna Kea and McDonald
    - path: findings/code/ztf19accmadp-3p54d-eclipsing-wd-mdwarf/gaia_xp_inputs.csv
      label: Gaia DR4 BP/RP mean spectrum of the star (106 coefficients, covariance) and the M dwarf, white dwarf and F-K star templates
    - path: findings/code/ztf19accmadp-3p54d-eclipsing-wd-mdwarf/gaia_xp_controls.csv
      label: The same fits for 480 single M dwarfs, 750 artificial pairs and 21 known eclipsing pairs
  data_inputs: "ZTF light curves from the IRSA ZTF light-curve service (cone 2 arcsec); ATLAS forced photometry server (difference images, 2015-10 to 2026-12); Gaia DR3 astrometry; Gaia DR4 parallax, epoch photometry and BP/RP mean spectra (ESA Gaia archive and bulk files)"
credit:
  observed_by: "Zwicky Transient Facility (Palomar 48-inch), ATLAS, ESA Gaia"
  measured_by: "Mitch Coolican, with AI agents (Claude)"
  found_by: "Mitch Coolican (@fib125), with AI agents (Claude)"
data:
  survey: "ZTF, ATLAS, Gaia DR3 and DR4"
  release: "ZTF light curves via IRSA (data to 2025-10); ATLAS forced photometry (to 2026-12); Gaia DR3; Gaia DR4"
  usage_rules: "Public archive data; cite ZTF (Bellm et al. 2019; Masci et al. 2019), ATLAS (Tonry et al. 2018; Shingles et al. 2021) and Gaia."
known_check:
  date: "2026-12-29"
  sources:
    - "van Roestel ZTF eclipsing white dwarf catalogue (explorer v0.9)"
    - "AAVSO VSX (live)"
    - "Gaia DR3 variability, eclipsing-binary and non-single-star tables; Gaia Science Alerts"
    - "Gaia DR4 vari_classifier_result, vari_eclipsing_binary, nss_two_body_orbit and ap_class"
    - "About 25 variability catalogues, matched by position, period and epoch"
    - "Gentile Fusillo+2021 white dwarf catalogue"
    - "ExoFOP, SPOC TCEs, Planet Hunters TESS Talk, TNS, ALeRCE"
    - "VizieR (all tables within 4 arcsec)"
    - "arXiv, OpenAlex, Zenodo, GitHub; ADS full text (last checked 2026-12-09)"
    - "SIMBAD (through its mirror simbad.idia.ac.za)"
    - "Skydex (all entries, follow-ups and attached tables)"
    - "Spectra: LAMOST DR5 and DR7-DR12; SDSS DR19 and DR20, including SDSS-V; DESI DR1 tile list; Keck, ESO, MAST and CADC archives"
  result: "No earlier report of the eclipses, the period or a white dwarf was found, apart from our own Zenodo record below. SIMBAD lists no object within 10 arcsec; its nearest entry is another star, 29 arcsec away. Only general catalogues list the position (Gaia DR3, TIC, Pan-STARRS1, ATLAS-REFCAT2, AllWISE), plus the ZTF alert object itself (ALeRCE, classifier label only); NED holds only its automatic AllWISE listing. Gaia DR4 flags the source NON_VARIABLE, gives no variability class, eclipse model or orbit, and its automatic classifier labels it an early M star. Records: novelty-check script runs of 2026-12-09, 2026-12-18, 2026-12-19 and 2026-12-29."
reported_to: "AAVSO VSX: submitted, pending moderation (December 2026). First listed, with an earlier period of 3.53844 d now superseded, in Zenodo doi:10.5281/zenodo.24842129 (2026-12-04)."
viewer_data:
  plot:
    made_from: {"file": "findings/code/ztf19accmadp-3p54d-eclipsing-wd-mdwarf/eclipse_lightcurve.csv", "x": "minutes", "y": ["mag_change"], "err": "mag_err", "by": "band"}
    mode: "scatter"
    x_label: "Minutes from predicted mid-eclipse"
    y_label: "Magnitudes fainter than normal"
    invert_y: true
    highlight_x: [-24.9, 24.9]
    series:
      - label: "ZTF r"
        style: points
        points:
          [[-147.7, 0.015, 0.065], [-146.4, 0.029, 0.058], [-145.7, -0.036, 0.062], [-141.5, -0.076, 0.061], [-141.4, -0.076, 0.061], [-139.7, -0.094, 0.06], [-138.1, -0.047, 0.054], [-133.8, -0.094, 0.06],
           [-128.8, 0.104, 0.069], [-128.2, -0.104, 0.059], [-125.6, 0.008, 0.065], [-125.2, -0.05, 0.062], [-123, -0.055, 0.062], [-117.7, 0, 0.064], [-105, -0.039, 0.062], [-100.2, -0.056, 0.062],
           [-95.8, 0.036, 0.066], [-93.1, 0.019, 0.065], [-93, -0.04, 0.055], [-91.7, 0.002, 0.064], [-91.2, -0.07, 0.054], [-91, 0.073, 0.068], [-89.8, 0.041, 0.066], [-74, 0.001, 0.056],
           [-66.9, 0.021, 0.057], [-64.1, -0.047, 0.062], [-62, 0.017, 0.065], [-61.4, -0.016, 0.056], [-61.2, -0.061, 0.054], [-60.5, 0.091, 0.069], [-53.9, 0.025, 0.065], [-53.2, 0.025, 0.057],
           [-51.9, 0.05, 0.058], [-51.2, -0.096, 0.06], [-43.3, 0.005, 0.064], [-37.6, -0.022, 0.055], [-36.9, -0.014, 0.056], [-35.7, 0.028, 0.058], [-35.1, -0.025, 0.063], [-34.1, -0.032, 0.063],
           [-29.4, 0.08, 0.068], [-27.6, 0.036, 0.066], [-18.1, 0.704, 0.094], [-10.8, 0.713, 0.109], [-10.1, 0.579, 0.086], [-9.4, 0.747, 0.111], [-5.5, 0.529, 0.095], [8.3, 0.526, 0.082],
           [9.4, 0.659, 0.091], [10.6, 0.624, 0.102], [12.2, 0.581, 0.086], [13.1, 0.666, 0.105], [13.4, 0.64, 0.089], [14.6, 0.715, 0.109], [17, 0.904, 0.108], [17.6, 0.554, 0.097],
           [17.8, 0.685, 0.106], [18.7, 0.697, 0.093], [22.8, 0.152, 0.063], [27, -0.055, 0.062], [27.4, 0.003, 0.056], [30.7, -0.079, 0.053], [31.2, -0.04, 0.055], [31.3, 0.074, 0.059],
           [31.7, -0.003, 0.064], [33.1, -0.007, 0.064], [39.4, -0.012, 0.064], [43.4, -0.018, 0.056], [44.1, -0.047, 0.062], [46.2, -0.069, 0.061], [47.6, 0.072, 0.059], [48.3, 0.029, 0.066],
           [48.6, -0.034, 0.055], [50.4, -0.03, 0.063], [54.4, 0.1, 0.069], [56.2, 0.022, 0.057], [57.5, -0.053, 0.062], [63.7, 0.101, 0.069], [68.3, -0.04, 0.055], [69.7, -0.075, 0.053],
           [71, 0.01, 0.057], [72.4, -0.018, 0.056], [73.7, -0.049, 0.054], [75, 0.041, 0.058], [75.5, -0.024, 0.055], [76.4, 0.006, 0.057], [77.7, 0.123, 0.061], [79.1, -0.014, 0.056],
           [80.4, -0.022, 0.055], [81.8, -0.02, 0.056], [83, 0.074, 0.068], [83.1, -0.032, 0.063], [83.1, 0.035, 0.058], [84.5, -0.08, 0.053], [85.8, 0.058, 0.059], [87.2, -0.027, 0.055],
           [88.5, -0.025, 0.055], [89.7, -0.011, 0.056], [89.8, -0.055, 0.054], [90.4, 0.05, 0.067], [91.2, -0.143, 0.051], [92.5, -0.144, 0.051], [92.5, -0.057, 0.054], [93.9, 0.009, 0.057],
           [95.2, -0.037, 0.055], [95.4, -0.048, 0.054], [95.6, -0.006, 0.056], [96, -0.129, 0.058], [96.6, -0.029, 0.055], [98.3, 0.052, 0.067], [98.8, -0.152, 0.057], [99.4, -0.112, 0.059],
           [99.5, 0.073, 0.068], [101.8, -0.064, 0.061], [102.3, -0.037, 0.062], [104.1, -0.051, 0.062], [104.5, -0.008, 0.064], [106.9, 0.073, 0.059], [107, -0.008, 0.056], [107.7, 0.048, 0.067],
           [108.3, -0.081, 0.053], [109.6, -0.008, 0.056], [110.3, 0.134, 0.071], [111, -0.019, 0.056], [112.3, 0.016, 0.057], [113.7, -0.036, 0.055], [115, -0.013, 0.056], [116.3, -0.037, 0.055],
           [117.7, 0.001, 0.056], [119, 0.015, 0.057], [119.5, -0.037, 0.062], [119.7, 0.041, 0.058], [120.3, -0.078, 0.053], [121.7, -0.055, 0.054], [123.1, -0.003, 0.056], [123.5, -0.001, 0.064],
           [124.4, -0.067, 0.054], [125.8, -0.086, 0.053], [127.3, 0.013, 0.057], [129, -0.051, 0.054], [129.5, 0.119, 0.061], [129.9, -0.076, 0.061], [130.4, -0.072, 0.053], [130.5, 0.055, 0.067],
           [131.2, 0.068, 0.068], [131.8, -0.033, 0.063], [132.2, 0.06, 0.059], [132.5, -0.012, 0.064], [132.8, 0.002, 0.056], [133, -0.086, 0.06], [133.1, -0.119, 0.059], [133.1, 0.036, 0.066],
           [133.8, -0.049, 0.062], [134, 0.017, 0.057], [134.5, 0.073, 0.068], [135.1, -0.017, 0.063], [135.8, -0.022, 0.063], [136, -0.028, 0.055], [136.1, -0.008, 0.064], [136.4, -0.003, 0.064],
           [137.1, 0.021, 0.065], [137.7, -0.04, 0.062], [137.9, -0.076, 0.053], [138.1, -0.018, 0.056], [138.4, 0.153, 0.072], [139.1, -0.108, 0.059], [139.7, -0.069, 0.061], [140.3, -0.008, 0.056],
           [140.4, 0.052, 0.067], [141, 0.015, 0.065], [141.7, 0.072, 0.068], [142, -0.004, 0.064], [142.3, 0.15, 0.072], [142.5, -0.054, 0.054], [143, 0.13, 0.071], [143.7, -0.012, 0.064],
           [144.3, -0.081, 0.06], [144.7, 0.059, 0.059], [144.9, -0.087, 0.06], [145, 0.076, 0.068], [145.6, -0.036, 0.062], [146.3, -0.051, 0.062], [146.9, -0.01, 0.064], [146.9, -0.006, 0.056],
           [147, 0.113, 0.07], [147.6, 0.117, 0.07], [148.3, -0.075, 0.061], [148.9, -0.053, 0.062], [149.1, -0.031, 0.055], [149.6, -0.125, 0.059], [150, -0.013, 0.064]]
      - label: "ZTF g"
        style: points
        points:
          [[-143.5, -0.162, 0.074], [-142.8, 0.109, 0.116], [-142.1, 0.035, 0.085], [-141.4, -0.028, 0.107], [-136.3, -0.144, 0.099], [-136.2, 0.156, 0.12], [-130.5, 0.141, 0.119], [-128.2, 0.013, 0.084],
           [-127.6, 0.107, 0.116], [-124, 0.06, 0.113], [-123.3, 0.099, 0.116], [-120.1, 0.124, 0.091], [-119.4, 0.049, 0.112], [-117.9, -0.008, 0.083], [-116.7, 0.056, 0.113], [-114.1, 0.056, 0.113],
           [-111.7, -0.07, 0.104], [-108.9, 0.195, 0.122], [-108.2, 0.064, 0.087], [-103.9, -0.055, 0.08], [-99.2, -0.029, 0.107], [-97.2, -0.122, 0.076], [-95.9, -0.031, 0.081], [-95, -0.204, 0.095],
           [-91.9, 0.065, 0.113], [-83.3, 0.242, 0.126], [-82.1, 0.038, 0.085], [-70.6, -0.069, 0.104], [-66.4, 0.077, 0.088], [-55.7, 0.128, 0.118], [-55.1, -0.038, 0.081], [-52.6, -0.142, 0.099],
           [-51.5, 0.061, 0.087], [-42.7, 0.013, 0.11], [-41.4, -0.195, 0.072], [-39.9, 0.065, 0.087], [-38.2, 0.029, 0.085], [-19.3, 0.563, 0.123], [-18.6, 1.023, 0.179], [6.2, 1.068, 0.154],
           [12.4, 1.559, 0.215], [16.3, 0.569, 0.123], [25.4, 0.143, 0.119], [25.4, -0.095, 0.102], [25.5, -0.21, 0.095], [32.4, -0.055, 0.08], [33.6, -0.032, 0.106], [35.2, 0.049, 0.086],
           [42.8, -0.092, 0.102], [51.5, -0.064, 0.104], [57.2, -0.204, 0.095], [57.9, -0.193, 0.072], [58.9, 0.085, 0.088], [59.2, -0.287, 0.09], [65.3, 0.126, 0.118], [66, 0.022, 0.085],
           [66.4, 0.141, 0.092], [67.1, -0.042, 0.081], [69.2, 0.218, 0.124], [69.8, -0.134, 0.1], [71.8, 0.036, 0.085], [72.5, 0.155, 0.12], [72.9, -0.202, 0.072], [74.1, 0.009, 0.084],
           [74.7, 0.127, 0.118], [75, 0.033, 0.111], [75.7, -0.008, 0.083], [76.4, -0.034, 0.106], [87.4, -0.123, 0.1], [92.7, 0.068, 0.114], [92.9, -0.004, 0.108], [93.3, -0.036, 0.081],
           [94.3, -0.03, 0.107], [96.4, -0.161, 0.098], [97.1, -0.027, 0.082], [97.5, 0.123, 0.091], [100, 0.176, 0.094], [100.6, -0.033, 0.106], [114.9, -0.353, 0.086], [124.1, -0.04, 0.081],
           [126.8, 0.17, 0.121], [128.2, 0.087, 0.088], [133.8, 0.059, 0.113], [134.5, -0.018, 0.082], [141.8, 0.152, 0.119], [142.7, -0.016, 0.108], [144.9, 0.023, 0.11]]
      - label: "ZTF i"
        style: points
        points:
          [[-124.8, -0.024, 0.037], [4.7, 0.284, 0.045], [12.9, 0.169, 0.042], [21, 0.131, 0.041], [85.5, 0.072, 0.039], [89.8, -0.017, 0.037], [100.2, -0.04, 0.037]]
---

## Plain-language summary
A faint star in Lyra, about 300 parsecs away, loses about half of its red light for 50 minutes every 3.54 days. The light that disappears looks like a cool white dwarf passing behind a small red dwarf. In the image, the pair is the faint star at the centre, not the brighter star 15 arcseconds to its south-west.

## Introduction
White dwarf + M dwarf binaries that eclipse are post-common-envelope systems, and most known ones have periods under a day. ZTF19accmadp stood out in a census of ZTF alerts because all 14 of its alerts (2021-2025) are fades at one orbital phase.

## Methods
ZTF g, r and i light curves (2018-2025) were searched for the period that puts every faint point at one phase; daily aliases, P/2 to P/10 and 2P were ruled out, and a trapezoid eclipse gave the ephemeris, with errors from a bootstrap and a season jackknife.

ATLAS forced photometry (2015-2026) was the independent check, without points of χ/N ≥ 10 (about 9%); two of those are bright artefact exposures inside the eclipse window, which hide the dip if kept. A separate AI agent, shown 12 disguised slices (this star, 3 injected fakes, 2 controls, 6 decoys), found this star's dip 3.6 min (1.1σ) before the predicted time and called no decoy at the predicted time.

Gaia DR4's mean BP/RP spectrum was fitted with real Gaia spectra of M dwarfs, alone or with a second star giving the share of r light lost in eclipse, under rules fixed before it was read. The same test picked out 21 of 21 known eclipsing pairs, 250 of 250 artificial ones and 0 of 480 single M dwarfs.

## Results
All 25 ZTF points in the 50-minute window (22 nights) are faint; outside it, 4 of 4,003 are faint by more than 4σ, each with a normal or brighter exposure within 10 minutes. The eclipse has a flat bottom of about 37 min and is 0.64 ± 0.02 mag deep in r, 0.22 ± 0.04 in i and at least 0.9 in g, where most flat-bottom exposures have no detection. No secondary is deeper than 0.06 mag in r, and ATLAS shows 1.02 ± 0.16 times the depth predicted from ZTF.

At the Gaia DR4 distance, the light that disappears has M_r ≈ 12.8 and g−r ≲ 0.34, a cool white dwarf; the light that remains has M_r ≈ 12.6 and r−i ≈ 1.59, an M4-5 dwarf. The BP/RP spectrum is consistent with that pair (χ² = 128 for 106 coefficients), but not with any single M dwarf (895 at best) or an F-K star in place of the white dwarf (159).

## Discussion
No line-resolving spectrum was found in the LAMOST, SDSS, Keck, ESO, MAST or CADC archives, DESI DR1 did not observe this field, and the BP/RP spectrum does not fix the white dwarf's temperature. Ingress and egress are unsampled and there are no radial velocities, so the white dwarf's radius and the masses are unmeasured; a geometric estimate (not a fit) gives an M dwarf velocity semi-amplitude of about 90-110 km/s. None of 100 Gaia DR4 epoch transits falls in eclipse (0.35 expected), Pan-STARRS1 and PTF have no epoch near one, and the star (T = 17.9) is too faint for TESS to test.
