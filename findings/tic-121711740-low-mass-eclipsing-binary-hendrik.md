---
id: tic-121711740-low-mass-eclipsing-binary-hendrik
name: 'TIC 121711740: two very small stars that eclipse every 45 days'
short_description: Two stars of about a tenth of a solar mass eclipse each other every 45 days, 38.5 parsec away
claim: TIC 121711740 (Gaia DR4 2974599073952568448, 38.5 pc) is an eclipsing pair of very low-mass stars with a period of 44.991 days. TESS shows seven eclipses in two series, 13.24 days apart, about 2 hours long and up to about 25 % deep. Gaia DR4 lists an independent astrometric orbit of 44.986 ± 0.100 days. From brightness alone each star has about 0.1 solar masses. The next eclipse is due on 7 January 2027 near 06:00 UTC.
claim_type: new discovery
status: candidate
kind: eclipsing-binary
uat:
- Eclipsing binary stars
- Low mass stars
- M dwarf stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/tic-121711740-low-mass-eclipsing-binary-hendrik/colour.webp
  cutouts:
  - src: findings/assets/tic-121711740-low-mass-eclipsing-binary-hendrik/colour.webp
    label: Colour image, the pair is the orange star at the centre, north up
  - src: findings/assets/tic-121711740-low-mass-eclipsing-binary-hendrik/outside.webp
    label: TESS image before and after the eclipses, sector 98
  - src: findings/assets/tic-121711740-low-mass-eclipsing-binary-hendrik/during.webp
    label: TESS image during the eclipses, sector 98
  - src: findings/assets/tic-121711740-low-mass-eclipsing-binary-hendrik/difference.webp
    label: missing light during the eclipses, 3 times amplified, sector 98
  cutout_label: Colour image, the pair is the orange star at the centre, north up
  crosshair: false
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 73.1174
  dec_deg: -19.914255
  epoch_mjd: null
identifiers:
- TIC 121711740
- Gaia DR4 2974599073952568448
summary_rows:
- label: period
  value: 44.991 days
  dim: 'Gaia orbit: 44.986 ± 0.100 days'
- label: eclipse A
  value: BTJD 4309.528, 22 to 25 % at the centre
  dim: sectors 98, 107, 108
- label: eclipse B
  value: BTJD 4322.767, 25 to 27 % at the centre
  dim: sectors 98, 107, 109
- label: duration
  value: about 2 hours
  dim: ''
- label: eccentricity
  value: at least 0.32
  dim: from the spacing of the two series
- label: masses
  value: about 0.1 solar masses each
  dim: from brightness only, not measured
- label: next eclipses
  value: 7 Jan 2027 06:00 UTC, 8 Feb 2027 00:00 UTC
  dim: to within half an hour
viewer_data:
  export_pill: TIC 121711740 · 44.991 days
  plot:
    mode: timeseries
    x_label: Hours from the middle of the eclipse
    y_label: Brightness (percent, eclipse B shifted down by 10)
    series:
    - label: Eclipse A, 3 events
      color: '#c8432b'
      style: points
      points:
      - - -4.875
        - 99.95
        - 0.41
      - - -4.625
        - 99.58
        - 0.37
      - - -4.375
        - 100.38
        - 0.41
      - - -4.125
        - 99.89
        - 0.37
      - - -3.875
        - 99.36
        - 0.41
      - - -3.625
        - 100.36
        - 0.37
      - - -3.375
        - 99.88
        - 0.41
      - - -3.125
        - 100.72
        - 0.37
      - - -2.875
        - 100.21
        - 0.41
      - - -2.625
        - 100.29
        - 0.37
      - - -2.375
        - 100.53
        - 0.41
      - - -2.125
        - 100.0
        - 0.37
      - - -1.875
        - 100.39
        - 0.41
      - - -1.625
        - 100.58
        - 0.37
      - - -1.375
        - 100.03
        - 0.41
      - - -1.125
        - 98.27
        - 0.37
      - - -0.875
        - 93.76
        - 0.41
      - - -0.625
        - 88.43
        - 0.37
      - - -0.375
        - 81.63
        - 0.41
      - - -0.125
        - 76.78
        - 0.37
      - - 0.125
        - 76.11
        - 0.41
      - - 0.375
        - 81.07
        - 0.37
      - - 0.625
        - 88.17
        - 0.41
      - - 0.875
        - 93.49
        - 0.37
      - - 1.125
        - 98.52
        - 0.41
      - - 1.375
        - 99.83
        - 0.37
      - - 1.625
        - 100.69
        - 0.41
      - - 1.875
        - 100.24
        - 0.37
      - - 2.125
        - 99.53
        - 0.41
      - - 2.375
        - 99.56
        - 0.37
      - - 2.625
        - 99.29
        - 0.41
      - - 2.875
        - 99.72
        - 0.37
      - - 3.125
        - 99.83
        - 0.41
      - - 3.375
        - 100.02
        - 0.37
      - - 3.625
        - 100.25
        - 0.41
      - - 3.875
        - 100.95
        - 0.37
      - - 4.125
        - 99.9
        - 0.41
      - - 4.375
        - 99.98
        - 0.37
      - - 4.625
        - 99.24
        - 0.41
      - - 4.875
        - 100.14
        - 0.37
    - label: Eclipse B, 2 events, minus 10
      color: '#7a5fc0'
      style: points
      points:
      - - -4.875
        - 91.3
        - 0.74
      - - -4.625
        - 90.6
        - 0.77
      - - -4.375
        - 89.1
        - 0.74
      - - -4.125
        - 88.62
        - 0.77
      - - -3.875
        - 89.4
        - 0.74
      - - -3.625
        - 89.08
        - 0.77
      - - -3.375
        - 91.2
        - 0.74
      - - -3.125
        - 90.61
        - 0.77
      - - -2.875
        - 88.32
        - 0.74
      - - -2.625
        - 88.42
        - 0.77
      - - -2.375
        - 88.92
        - 0.74
      - - -2.125
        - 90.45
        - 0.77
      - - -1.875
        - 88.63
        - 0.74
      - - -1.625
        - 90.12
        - 0.77
      - - -1.375
        - 89.73
        - 0.74
      - - -1.125
        - 88.2
        - 0.77
      - - -0.875
        - 83.99
        - 0.74
      - - -0.625
        - 78.44
        - 0.77
      - - -0.375
        - 70.63
        - 0.74
      - - -0.125
        - 64.46
        - 0.77
      - - 0.125
        - 64.69
        - 0.74
      - - 0.375
        - 71.79
        - 0.77
      - - 0.625
        - 78.37
        - 0.74
      - - 0.875
        - 85.69
        - 0.77
      - - 1.125
        - 90.15
        - 0.74
      - - 1.375
        - 90.66
        - 0.77
      - - 1.625
        - 89.22
        - 0.74
      - - 1.875
        - 89.96
        - 0.77
      - - 2.125
        - 90.19
        - 0.74
      - - 2.375
        - 91.29
        - 0.77
      - - 2.625
        - 90.59
        - 0.74
      - - 2.875
        - 90.6
        - 0.77
      - - 3.125
        - 90.48
        - 0.74
      - - 3.375
        - 90.18
        - 0.77
      - - 3.625
        - 90.28
        - 0.74
      - - 3.875
        - 90.69
        - 0.77
      - - 4.125
        - 90.11
        - 0.74
      - - 4.375
        - 90.78
        - 0.77
      - - 4.625
        - 90.39
        - 0.74
      - - 4.875
        - 90.55
        - 0.77
reproduce:
  command: python3 findings/code/tic-121711740-low-mass-eclipsing-binary-hendrik/analyze.py
  files:
  - path: findings/code/tic-121711740-low-mass-eclipsing-binary-hendrik/analyze.py
    label: Eclipse depths, period, next eclipses
  - path: findings/code/tic-121711740-low-mass-eclipsing-binary-hendrik/photometry.csv
    label: TESS points around five eclipses
  - path: findings/code/tic-121711740-low-mass-eclipsing-binary-hendrik/catalog.csv
    label: Machine-readable object entry
  - path: findings/code/tic-121711740-low-mass-eclipsing-binary-hendrik/pipeline/tess_eclipses.py
    label: Measures the eclipses in the public TESS cubes
  - path: findings/code/tic-121711740-low-mass-eclipsing-binary-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: TESS full-frame image cubes (MAST on AWS), Gaia DR4 non-single-star orbit.
credit:
  observed_by: TESS and Gaia teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: TESS; Gaia
  release: TESS sectors 98, 107, 108, 109; Gaia DR4
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main
  - TOI and CTOI lists
  - TESS eclipsing binary catalogue
  - AAVSO VSX (mirror copy, not up to date)
  - NASA Exoplanet Archive
  - OpenAlex and web search
  result: No entry found. The Gaia DR4 orbit is public, but no report of eclipses was found. The catalogue of 1291 M-dwarf pairs by Oddo et al. was not checked. SIMBAD could not be reached.
reported_to: not yet
---

## Plain-language summary
Two of the smallest kind of star circle each other every 45 days. Seen from Earth they pass in front of each other twice per orbit, and up to a quarter of the light goes missing for about two hours. Pairs like this allow a direct measurement of size and mass. Most known ones are much closer together and disturb each other. These two should behave like single stars.

## Evidence
- **Seven eclipses.** They fall in two series with the same period in sectors 98, 107, 108 and 109. Five were measured a second time from the raw image cubes.
- **On target.** The missing light sits within 0.4 pixels of the star.
- **Independent orbit.** Gaia finds 44.986 ± 0.100 days from the motion on the sky.

## Measured
Second measurement, mean loss within 43 minutes of the middle:

| Eclipse | Sector | BTJD | Mean loss |
|---|---|---|---|
| A | 98 | 3994.59 | 18.3 ± 0.3 % |
| B | 98 | 4007.83 | 20.1 ± 0.4 % |
| A | 98 | 4039.58 | 19.5 ± 0.3 % |
| A | 107 | 4264.54 | 17.0 ± 0.3 % |
| B | 107 | 4277.78 | 18.2 ± 0.5 % |

## Inferred
- **Eccentric orbit.** The two series are 13.24 days apart instead of 22.5, so the eccentricity is at least 0.32.
- **Small stars.** Brightness and distance point to about 0.1 solar masses each. The fitted radii are about 0.11 and 0.12 solar radii and depend strongly on each other (± 0.06 to 0.08).

## Limits
- Masses are not measured. One of the two could be a brown dwarf.
- Neighbours add light to the TESS aperture. This changes the depth from sector to sector.
- The Gaia inclination is 73 ± 10 degrees, 1.7 sigma from edge-on.

## Confidence
Judgment calls, not computed probabilities.
- **The eclipses belong to this star:** very high.
- **Both bodies are very low-mass stars or brown dwarfs:** high.
- **The next eclipse time:** high.

## Open questions
- **Velocities of both stars** would give their masses.
- **An eclipse at higher resolution**, for example on 7 January 2027, would give clean radii.

## Reproduce
- `python3 findings/code/tic-121711740-low-mass-eclipsing-binary-hendrik/analyze.py` prints depths, period and the next eclipses.

## Corrections
- None yet.
