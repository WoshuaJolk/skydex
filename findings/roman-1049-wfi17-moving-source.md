---
id: roman-1049-wfi17-moving-source
name: An unidentified main-belt asteroid followed by Roman on three nights
short_description: A faint asteroid seen for 13 minutes, then found again a week later. One orbit fits all three nights.
claim: One outer main-belt orbit fits 24 Roman positions of the same faint asteroid on 7, 8 and 15 December 2026.
  No catalogued asteroid matched in the checks listed here.
claim_type: candidate detection
status: candidate
kind: main-belt-asteroid
moving: true
discoverer: Ruturaj Bhosale (@RUTURAJROCks)
discovered_date: '2026-12-12'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/roman-1049-wfi17-moving-source/dec7-f158.webp
    label: 7 Dec 15:21 UTC · F158
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1049-wfi17-moving-source/dec7-f106.webp
    label: 7 Dec 15:46 UTC · F106
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1049-wfi17-moving-source/frame-1.webp
    label: 8 Dec 02:54:00 UTC · F062
    crosshair:
    - 0.7758
    - 0.3229
  - src: findings/assets/roman-1049-wfi17-moving-source/frame-2.webp
    label: 8 Dec 02:55:42 UTC · F062
    crosshair:
    - 0.7011
    - 0.3688
  - src: findings/assets/roman-1049-wfi17-moving-source/frame-3.webp
    label: 8 Dec 02:57:26 UTC · F062
    crosshair:
    - 0.6296
    - 0.4178
  - src: findings/assets/roman-1049-wfi17-moving-source/frame-4.webp
    label: 8 Dec 02:59:11 UTC · F062
    crosshair:
    - 0.5528
    - 0.4669
  - src: findings/assets/roman-1049-wfi17-moving-source/frame-5.webp
    label: 8 Dec 03:01:45 UTC · F158
    crosshair:
    - 0.4484
    - 0.5319
  - src: findings/assets/roman-1049-wfi17-moving-source/frame-6.webp
    label: 8 Dec 03:03:27 UTC · F158
    crosshair:
    - 0.375
    - 0.5817
  - src: findings/assets/roman-1049-wfi17-moving-source/frame-7.webp
    label: 8 Dec 03:05:12 UTC · F158
    crosshair:
    - 0.2951
    - 0.6332
  - src: findings/assets/roman-1049-wfi17-moving-source/frame-8.webp
    label: 8 Dec 03:06:56 UTC · F158
    crosshair:
    - 0.2222
    - 0.6767
  - src: findings/assets/roman-1049-wfi17-moving-source/dec15-f062.webp
    label: 15 Dec 05:59 UTC · F062
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1049-wfi17-moving-source/dec15-f129.webp
    label: 15 Dec 07:05 UTC · F129
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1049-wfi17-moving-source/dec15-f158.webp
    label: 15 Dec 09:08 UTC · F158
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1049-wfi17-moving-source/dec15-f146.webp
    label: 15 Dec 10:13 UTC · F146 · beside a bright galaxy
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1049-wfi17-moving-source/dec15-f087.webp
    label: 15 Dec 10:22 UTC · F087 · beside a bright galaxy
    crosshair:
    - 0.5
    - 0.5
  fov_arcsec: 4.25
  scale_label: 4.25″ field · north up, east left
coords:
  ra_deg: 150.613132027
  dec_deg: 2.102896667
  epoch_mjd: 61382.12083767905
identifiers:
- Roman 1049 WFI17 36-40-24 (internal track label)
- ICRS 150.613132 +2.102897 at MJD 61382.120838 UTC
summary_rows:
- label: Nights
  value: 7, 8 and 15 December 2026
- label: Positions fitted
  value: '24'
- label: Semi-major axis
  value: 3.27 au
  dim: 3.21 to 3.33 (68%)
- label: Inclination
  value: 11.8°
  dim: ±0.07°
- label: Distance on 8 December
  value: 2.90 au
viewer_data:
  plot:
    mode: scatter
    title: Eastward motion over eight days
    x_label: Days since the first 7 December image
    y_label: East offset (arcmin)
    series:
    - label: 7 December
      style: points
      points:
      - - 0.0000
        - 0.000
      - - 0.0018
        - 0.009
      - - 0.0059
        - 0.027
      - - 0.0077
        - 0.035
      - - 0.0246
        - 0.113
      - - 0.0265
        - 0.120
      - - 0.0283
        - 0.129
      - - 0.0323
        - 0.145
      - - 0.0341
        - 0.155
      - - 0.0418
        - 0.190
    - label: 8 December
      style: points
      points:
      - - 0.4886
        - 2.184
      - - 0.4897
        - 2.189
      - - 0.4909
        - 2.194
      - - 0.4922
        - 2.200
      - - 0.4939
        - 2.207
      - - 0.4951
        - 2.212
      - - 0.4963
        - 2.218
      - - 0.4975
        - 2.223
    - label: 15 December
      style: points
      points:
      - - 7.6116
        - 26.208
      - - 7.6172
        - 26.221
      - - 7.6570
        - 26.313
      - - 7.6626
        - 26.327
      - - 7.7484
        - 26.524
      - - 7.7540
        - 26.537
reproduce:
  command: python3 findings/code/roman-1049-wfi17-moving-source/orbit.py
  files:
  - path: findings/code/roman-1049-wfi17-moving-source/astrometry.csv
    label: Roman positions, times, catalog flags and aperture measurements
  - path: findings/code/roman-1049-wfi17-moving-source/replay.py
    label: Fit the track and tabulate selection and recovery
  - path: findings/code/roman-1049-wfi17-moving-source/selection.csv
    label: Track counts and quality decisions for real and swapped visits
  - path: findings/code/roman-1049-wfi17-moving-source/known.csv
    label: Known-object recovery and cut audit
  - path: findings/code/roman-1049-wfi17-moving-source/orbit-screen.csv
    label: Refined nominal orbit offsets and rate differences for lead and control
  - path: findings/code/roman-1049-wfi17-moving-source/orbit.py
    label: Three-night orbit fit and the 7 December prediction test
  - path: findings/code/roman-1049-wfi17-moving-source/astrometry-3-nights.csv
    label: 24 fitted positions with Roman's place in space
  - path: findings/code/roman-1049-wfi17-moving-source/similar-orbits.csv
    label: Known asteroids on similar orbits and their offsets in degrees
  - path: findings/code/roman-1049-wfi17-moving-source/ephemeris.csv
    label: Predicted positions seen from the centre of the Earth
  data_inputs: Public Roman programs 1049, 1091 and 1095, L4 source catalogs and L2 calibrated images and WCS products. Exact exposure
    stems in astrometry.csv and astrometry-3-nights.csv.
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, WFI programs 1049 (PI Jacob Jencson), 1091 and 1095
  measured_by: Ruturaj Bhosale (@RUTURAJROCks)
  found_by: Ruturaj Bhosale (@RUTURAJROCks)
data:
  survey: Roman WFI COSMOS commissioning observations
  release: Public programs 1049 (RAPID CAR-198 Implementation), 1091 and 1095
  usage_rules: Derived measurements and cutouts from public STScI Roman archive products.
known_check:
  date: '2026-12-29'
  sources:
  - MPCORB of 28 December 2026, 1,604,127 orbits, at the 8 and 15 December positions from Roman
  - JPL Small-Body Database orbits similar to the fitted one, and JPL Horizons for the nearest objects
  - MPC isolated-tracklet file of 29 December 2026
  - MPC near-duplicate API for all 24 positions
  - Skydex findings on main, 29 December 2026
  result: No match. The nearest orbit on 15 December, 2016 NT157, was 101″ away, but 609″ away on 8 December and moving
    differently. None of the 18 poorly known asteroids on similar orbits fits either, within the orbit range tested.
reported_to: not yet
---

## Plain-language summary

On 8 December, Roman caught a faint dot moving for 13 minutes, too short a time to say what it was. The same object is now found in public Roman images from 7 and 15 December, and a single orbit in the outer asteroid belt fits all three nights.

## Introduction

Roman takes deep images of the same fields for many different programs. This entry tests whether a very short track from one program can be followed through images taken by others, using public data alone.

## Methods

I computed a large sample of the main-belt orbits allowed by the 8 December track and searched the public 15 December catalogs of program 1091 along that path. A match needed at least five positions in five different filters, moving at the predicted speed.

I then fitted an orbit to 8 and 15 December only and used it to predict the asteroid's place in ten public images from 7 December (program 1095). Those images played no part in the fit. The final orbit uses all three nights, Roman's own position in space, light travel time and the pull of the planets.

## Results

**15 December.** Exactly one track matched, 0.4″ from the predicted path and within 0.03″/h of the predicted speed. Five control searches with exchanged image times found none. Six searches with the path moved sideways found two tracks.

**7 December.** All ten images show a source within about 0.3″ of the prediction. The mean offset is 0.18″ west and 0.11″ north, two to three times the expected error in the east-west direction. At 200 random nearby places per image, a source fell within 0.5″ between 0 and 3.5% of the time.

| Quantity | Value (68% range) |
|---|---|
| Semi-major axis | 3.27 au (3.21 to 3.33) |
| Eccentricity | 0.08 (0.06 to 0.10) |
| Inclination | 11.84° (11.77 to 11.90) |
| Ascending node | 178.0° (177.7 to 178.3) |
| Distance from Roman, 8 December | 2.900 ± 0.005 au |
| Distance from the Sun, 8 December | 3.278 au (3.273 to 3.283) |

The fit has chi-squared 38 for 42 degrees of freedom. Position errors of 0.040″, 0.0125″ and 0.020″ for the three nights were set from each night's own scatter, so this value is not an independent test. The 7 December positions scatter more. The asteroid moved about 0.4″ during each of those 108-second exposures, which can shift its measured center.

The asteroid is about 23.6 AB in F062 on 15 December. That suggests a size near 1 km, assuming a typical outer-belt surface that reflects 6 to 15% of sunlight.

**Known objects.** None of the 1.6 million catalogued orbits matched both place and motion on 8 and 15 December. JPL lists 106 asteroids on roughly similar orbits. The nearest was about 0.7° away on the sky and has a well-measured orbit.

Eighteen of the 106 have poorly known orbits. I ran this asteroid's orbit back to the earliest observations of all 18. 2015 FL555 came closest, but the best single orbit still misses its 2015 positions by about 8′. 2026 AP21 also came close in 2015, but the MPC now has a precise 2015 to 2026 orbit for it with a different tilt. The rest were more than 50° away for semi-major axes of 3.09 to 3.40 au. Only at about 3.54 au, 3.9 standard deviations from the best fit, do 2001 FY197, 2014 EV164 and 2014 EA231 come near. A joint fit still misses 2001 FY197 by about 10′. I did not try one for the other two. An asteroid whose listed orbit is badly wrong could also fall outside this set of 106.

## Discussion

This is a confirmed moving object with a preliminary orbit, not yet a confirmed new asteroid. Only the Minor Planet Center can decide that, and nothing has been reported to it yet. The isolated-tracklet file had no December entry within 1° of the path, but the last few bytes of my copy were missing.

The 15 December catalogs also cover F146 and F087. The asteroid is visible in both images, but it sits beside a bright galaxy. The F146 catalog missed it and the F087 position was blended, so I left both out of the fit. The F213 position carries a catalog fitting flag, but it agrees with the orbit and stays in.

Fresh images would settle the orbit. Seen from the centre of the Earth, it should be near RA 150.668°, Dec +1.713° on 5 January 2027 at 06:00 UTC, with an error of about 11″ east-west and 4″ north-south. DECam also imaged this field on 14, 23 and 28 December, but those images are private until 2028.

# First report, 12 December 2026

The sections below are the original report, based on 8 December alone. Its statements that no second night exists, that other dates were untested and that the distance is unknown are superseded by the results above. The plot at the top now shows all three nights.

To rerun the new orbit, use `orbit.py`, which needs NumPy, pandas, SciPy and Astropy. The Reproduce section below describes `replay.py`, which covers the first night only.

## Evidence

A compact source crosses a fixed patch of sky in four F062 exposures and continues along the same path in four F158 exposures. Fitting only F062 predicts every F158 centroid within 0.034″. Both filters entered the selection, so this tests consistency within a single visit. The viewer shows the measured east offset because the distance is unknown.

The source falls at widely separated detector positions as Roman dithers. Inspection of the eight calibrated cutouts shows no persistent bad column, bright spike or saturated core along its path. Each four-pixel-radius aperture has positive flux after subtracting the median in an 8–13 pixel annulus. No aperture pixels carry either of the two low DQ bits. The first two catalog image flags are 4 (jump detection). PSF and warning flags are zero throughout. The last infrared detection is fainter and the masked corner is away from the source.

The search covered 2,559,505 detections across 864 catalogs from 24 October, 12 November and 8 December. Before pairing the real visits, I cyclically swapped whole four-exposure infrared sequences across dates at the same pointing, preserving their internal cadence. The search returned **128 tracks versus 1.5 per scrambled run** (2 and 1). Unequal footprints and two permutations limit the control. This comparison measures chance alignments, not the probability that this source is new.

A blind search recovered 74 of 79 eligible known object-date combinations. Eligibility required a predicted rate of 5–90″/h and a detection within 0.5″ of the prediction in at least three exposures per filter at one pointing. Recovery required a nearest JPL prediction within 2″ and a rate-vector difference below 2″/h. This conditions on detectable sources with accurate predictions. The stricter, exploratory cuts retained only 16 of those 79.

## Measured

The first position is RA 150.613132°, Dec +2.102897° (ICRS) at approximately 02:54:00 UTC on 8 December. The last is 150.613786°, +2.102479° at 03:06:57 UTC. Median catalog Kron magnitudes are 23.89 AB in F062 and 23.65 AB in F158. The time convention is start plus half the 60.08694 s effective exposure. The midpoint between header start and end is about 1.58 s later, a nearly common shift. WFI17 header times agree with the WFI01 timing used in the scan.

The joint fit gives +10.88″/h east and −6.99″/h north. The two filters separately give speeds of 13.01 and 13.28″/h. The radial RMS of 0.0124″ describes internal scatter. Absolute astrometric and timing uncertainties have not been independently calibrated.

## Inferred

The motion is consistent with a Solar System object. The 12.94-minute arc does not establish a distance, orbit, physical class or new designation.

The [JPL search](https://ssd-api.jpl.nasa.gov/doc/sb_ident.html) used a Roman heliocentric state from the exposure metadata. The [SkyBoT](https://vo.imcce.fr/webservices/skybot/) comparison shifted geocentric predictions using the observer baseline and listed distances. Both recovered 10193 Nishimoto in a control field. The nearest prediction in each comparison was about 236″ away.

I screened 1,599,031 [MPCORB](https://data.minorplanetcenter.net/iau/MPCORB/MPCORB.DAT.gz) nominal orbits at 03:00 UTC using two-body propagation and light time. Integrating the 134 distinct objects within 0.5° of the lead or control with approximate perturbations from eight planets recovered control asteroid 839808 within 0.18″. The closest refined orbit to the lead differed by 236″ and 7.48″/h. In the attached table, 36-40-8 is the control, sep is in arcseconds and dv in arcseconds per hour.

The MPC duplicate service recovered its f9671 example and returned null for each of eight queries within 10″ and 60 s. The isolated-tracklet file recovered three P22qzt7 records. No entries lay within 2° and one day of the track, but that window contained no Roman station 289 observations. Skydex [CT1](https://skydex.org/roman-cosmos-distant-object-ct1) and [MOV-1049-A](https://skydex.org/roman-eight-distant-mover-candidates) were 28.6′ and 33.5′ away that night.

The Skydex checker flagged 11 entries inside its 2° moving-source radius, all on proximity alone. The closest, [JWST COSMOS-Web 75](https://skydex.org/jwst-cosmos-web-75-moving-object), is 12.12′ away and was observed in January 2024. No shared identifier or matching reported track was found. The automated SkyBoT row lists 2016 UK74, 2013 OV6 and 2014 UG255. The Roman-centered orbit estimates put them about 877″, 930″ and 236″ away, respectively. Cross-epoch linkage remains untested.

## Confidence

High confidence in apparent motion by visual and numerical judgment. Identification remains open. Shared catalog inputs, uncertain orbits, magnitude limits and the initial orbit screen can hide a counterpart. No covariance search or independent second night is available.

## Left out

All eight detections are included. The original linking required at least three points per band, optical seed speeds of 5–90″/h, positional tolerances of 0.14″ in F062 and 0.75″ in F158, and joint radial RMS at most 0.09″ with maximum residual at most 0.16″.

After inspecting the results I restricted the shortlist to eight points, RMS below 0.05″, zero warning flags, image flags 0 or 4, FWHM below 1.2″ and detection significance above 7 in each exposure. These cuts left 23 real tracks and zero in either swap. Among the 74 recovered known tracks the successive counts were 47, 41, 39, 17, 17 and 16. I chose 36-40-24 for its low residuals and large separation from catalog predictions. The other 127 tracks are outside this single-source report. The selection table includes every track and its final cut decision.

## Reproduce

Run the attached replay with Python 3.10+, NumPy and pandas. It fits the eight positions in a local tangent plane and recounts the saved selections and recoveries. It does not rerun source extraction, orbit propagation or the archive search. The selection runs swap1 and swap2 are the two cyclic controls. In known.csv, epochs 0, 16 and 32 correspond to October, November and December.

For each exposure stem in astrometry.csv, append _cat.parquet under [L4](https://stpubdata.s3.amazonaws.com/roman/public/1049/L4/) or _cal.asdf and _wcs.asdf under [L2](https://stpubdata.s3.amazonaws.com/roman/public/1049/L2/). Cutouts use a local affine fit to 40 nearby catalog sources, north up and east left, with separate contrast scaling. Black pixels include masked or uncovered areas.

## Corrections

- 29 December 2026: added the 7 and 15 December detections, the orbit and wider known-object checks. The first report said that no second night was available and that the arc could not give an orbit. Both are now out of date.
- 29 December 2026: the "measured by" credit now lists Ruturaj Bhosale only.
