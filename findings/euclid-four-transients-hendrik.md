---
id: euclid-four-transients-hendrik
name: 'EUCL J040834.6-471302: blue outburst that faded eightfold in 12 days, and three more new sources in Euclid images'
short_description: A very fast blue outburst, a galaxy nucleus caught while rising, and two possible superluminous supernovae
claim: Four sources appeared in public Euclid images of 2024 and 2025. EUCL J040834.6-471302 was blue and faded eightfold in 12 days, like fast blue transients such as AT2018cow. EUCL J040117.1-500622 is a galaxy nucleus that rose by a factor of about 27 within 41 days. EUCL J181756.8+651013 shone for ten months without a visible host galaxy. EUCL J051439.6-301054 reached 19.6 mag where DES shows nothing, with a broad line at 1.518 micron. The last two may be superluminous supernovae at z of about 1.12 and 1.31. No distance is confirmed.
claim_type: new discovery
status: candidate
kind: transient-candidate
uat:
- Transient sources
- Supernovae
- Tidal disruption
- Active galactic nuclei
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/euclid-four-transients-hendrik/euclid-fast-blue-peak.webp
  cutouts:
  - src: findings/assets/euclid-four-transients-hendrik/euclid-fast-blue-peak.webp
    label: Euclid VIS, 26 August 2024, 12 arcsec wide, north up, east left
  - src: findings/assets/euclid-four-transients-hendrik/euclid-fast-blue-before.webp
    label: 'Euclid VIS, 15 August 2024: only the faint galaxy, 12 arcsec wide, north up, east left'
  - src: findings/assets/euclid-four-transients-hendrik/euclid-fast-blue-later.webp
    label: 'Euclid VIS, 7 September 2024: eight times fainter, 12 arcsec wide, north up, east left'
  - src: findings/assets/euclid-four-transients-hendrik/euclid-fast-blue-host.webp
    label: 'Euclid VIS, mean of five visits from December 2024 to January 2025: the faint host galaxy, 12 arcsec wide, north up, east left'
  cutout_label: Euclid VIS, 26 August 2024, 12 arcsec wide, north up, east left
  crosshair: false
  fov_arcsec: 12
  survey: auto
coords:
  ra_deg: 62.14439
  dec_deg: -47.21735
  epoch_mjd: 60548.24
identifiers:
- EUCL J040834.6-471302
- EUCL J040117.1-500622
- EUCL J181756.8+651013
- EUCL J051439.6-301054
summary_rows:
- label: Brightest
  value: VIS 21.1 mag
  dim: 26 August 2024
- label: Rise
  value: within 11 days
  dim: nothing on 15 August
- label: Fading
  value: 2.3 mag in 12 days
  dim: 4.6 mag in 32 days
- label: Host galaxy
  value: VIS 25.7 mag, extended
  dim: redshift unknown
- label: Quiet
  value: July to September 2024
  dim: six visits
- label: First light
  value: 12 December 2024
  dim: VIS 0.28 microjansky
- label: Last visit
  value: 22 January 2025
  dim: VIS 21.7 mag, still rising
- label: Position
  value: galaxy center
  dim: within 0.02 arcsec
- label: First seen
  value: 19 July 2024
  dim: nothing in June 2024
- label: Brightest measured
  value: VIS 22.9 mag
  dim: 29 November 2024
- label: Duration
  value: at least ten months
  dim: until the last visit in May 2025
- label: Host galaxy
  value: none seen
  dim: two visits before the outburst
viewer_data:
  export_pill: Euclid light curve, host subtracted
  plot:
    mode: timeseries
    x_label: MJD
    y_label: Flux (microjansky)
    series:
    - label: VIS
      color: '#c8432b'
      style: points
      points:
      - - 60537.06
        - -0.036
      - - 60548.24
        - 12.598
      - - 60560.37
        - 1.579
      - - 60567.2
        - 0.678
      - - 60580.42
        - 0.19
      - - 60657.82
        - 0.011
      - - 60667.98
        - -0.021
      - - 60677.68
        - 0.027
      - - 60690.77
        - 0.001
      - - 60698.37
        - -0.018
    - label: Y
      color: '#d08a3c'
      style: points
      points:
      - - 60537.06
        - 0.077
      - - 60548.24
        - 6.283
      - - 60560.37
        - 0.944
      - - 60567.2
        - 0.499
      - - 60580.42
        - 0.063
      - - 60657.82
        - -0.055
      - - 60667.98
        - 0.048
      - - 60677.68
        - -0.042
      - - 60690.77
        - 0.05
    - label: J
      color: '#3f8f5a'
      style: points
      points:
      - - 60537.06
        - -0.033
      - - 60548.24
        - 4.744
      - - 60560.37
        - 0.837
      - - 60567.2
        - 0.282
      - - 60580.42
        - 0.095
      - - 60657.82
        - -0.074
      - - 60667.98
        - -0.071
      - - 60677.68
        - 0.109
      - - 60690.77
        - 0.036
    - label: H
      color: '#8a5fb0'
      style: points
      points:
      - - 60537.06
        - -0.181
      - - 60548.24
        - 3.009
      - - 60560.37
        - 0.552
      - - 60567.2
        - 0.193
      - - 60580.42
        - 0.052
      - - 60657.82
        - 0.069
      - - 60667.98
        - -0.03
      - - 60677.68
        - -0.108
      - - 60690.77
        - 0.07
reproduce:
  command: python3 findings/code/euclid-four-transients-hendrik/analyze.py
  files:
  - path: findings/code/euclid-four-transients-hendrik/analyze.py
    label: Runs all parts
  - path: findings/code/euclid-four-transients-hendrik/output.txt
    label: All measured numbers
  - path: findings/code/euclid-four-transients-hendrik/README.md
    label: What each folder contains
  - path: findings/code/euclid-four-transients-hendrik/euclid-fast-blue/analyze.py
    label: 'euclid-fast-blue: Decline and color (needs numpy)'
  - path: findings/code/euclid-four-transients-hendrik/euclid-fast-blue/lightcurve.csv
    label: 'euclid-fast-blue: Light curve in four bands'
  - path: findings/code/euclid-four-transients-hendrik/euclid-nuclear-rise/analyze.py
    label: 'euclid-nuclear-rise: Rise and color (needs numpy)'
  - path: findings/code/euclid-four-transients-hendrik/euclid-nuclear-rise/lightcurve.csv
    label: 'euclid-nuclear-rise: Light curve in four bands'
  - path: findings/code/euclid-four-transients-hendrik/euclid-long-transient/analyze.py
    label: 'euclid-long-transient: Rise, decline and color (needs numpy)'
  - path: findings/code/euclid-four-transients-hendrik/euclid-long-transient/lightcurve.csv
    label: 'euclid-long-transient: Light curve in four bands'
  - path: findings/code/euclid-four-transients-hendrik/euclid-new-source/analyze.py
    label: 'euclid-new-source: Brightening limit and line fit (needs numpy, scipy)'
  - path: findings/code/euclid-four-transients-hendrik/euclid-new-source/photometry.csv
    label: 'euclid-new-source: Aperture photometry'
  - path: findings/code/euclid-four-transients-hendrik/euclid-new-source/spectrum.csv
    label: 'euclid-new-source: Euclid spectrum'
  repo: null
  data_inputs: Euclid DR1 mosaics of single visits to the Euclid Deep Field South. Euclid DR1 mosaics of single visits to the Euclid Deep Field North. NISP single-exposure spectra of the same field. Euclid DR1 mosaics and combined spectra, DES mosaics from the Euclid DR1 release.
credit:
  observed_by: Euclid mission
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: Euclid, Euclid; DES
  release: Euclid DR1
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main and pull requests, by position
  - Rochester supernova list
  - Gaia alerts
  - ASAS-SN
  - AAVSO VSX (mirror copy, not up to date)
  - arXiv, OpenAlex and web search
  - ALeRCE
  - arXiv and web search
  result: 'EUCL J040834.6-471302: Nothing found at this position. TNS and SIMBAD could not be queried, so a report there is possible. EUCL J040117.1-500622: Nothing found at this position. TNS and SIMBAD could not be queried, so a report there is possible. EUCL J181756.8+651013: Nothing found at this position. TNS and SIMBAD could not be queried, so a report there is possible. EUCL J051439.6-301054: Nothing found at this position. TNS, SIMBAD and NED could not be queried, so a report there is possible.'
reported_to: not yet
batch_count: 4
---

## Plain-language summary
The Euclid space telescope looks at some fields again and again. We found four points of light that were not there before. One flashed up and was almost gone after a month, far too fast for a normal supernova. One sits in the center of a galaxy and was still rising. The other two may be among the brightest stellar explosions known.

## Evidence

### EUCL J040834.6-471302
A blue point source appeared in Euclid deep images between 15 and 26 August 2024 at 21.1 mag. It was eight times fainter 12 days later and 60 times fainter after 32 days. It lies 0.07 arcsec from the center of an extended galaxy of 25.7 mag. The speed and color resemble fast blue optical transients such as AT2018cow. The redshift is unknown, so the luminosity and this classification are not confirmed.

- **Seen repeatedly.** The source is in four visits and four bands, and absent before and after.
- **Not an asteroid.** Six exposures over 53 minutes show it at the same place and brightness.
- **In a galaxy.** The object below it is extended. A point source fits it clearly worse (chi-square 528 instead of 155 for 201 pixels).

### EUCL J040117.1-500622
The nucleus of this galaxy was constant in six Euclid visits from July to September 2024. From December 2024 it brightened in every visit, by a factor of about 27 within 41 days, and was still rising in the last visit on 22 January 2025. The new light is blue and lies within 0.02 arcsec of the galaxy center. A star torn apart by the central black hole or a supernova close to the center could explain it.

- **Seen repeatedly.** The new light is in five visits and rises each time.
- **Four bands.** VIS, Y, J and H show the same rise.
- **Quiet before.** Six visits from 28 July to 26 September 2024 show no change.
- **Central.** The centroid of the new light and of the galaxy agree within 0.02 arcsec.

![Euclid VIS, 22 January 2025, the last visit, 12 arcsec wide, north up, east left](findings/assets/euclid-four-transients-hendrik/euclid-nuclear-rise-latest.webp)

![Euclid VIS, mean of six visits before the outburst: the quiet galaxy, 12 arcsec wide, north up, east left](findings/assets/euclid-four-transients-hendrik/euclid-nuclear-rise-before.webp)

### EUCL J181756.8+651013
A point source appeared in Euclid deep images in July 2024, reached 22.9 mag in VIS and was still visible in May 2025. It turned steadily redder. No host galaxy is seen in the images before the outburst. A single weak emission line at 1.394 micron suggests z = 1.12 if it is H-alpha, which would make this a superluminous supernova. That distance is not confirmed.

- **Seen repeatedly.** The source is in eight visits and four bands, and absent in June 2024.
- **Smooth evolution.** It rises, then fades slowly and turns redder in every visit.
- **No host galaxy.** The mean of the two June 2024 VIS visits shows no light at the position (three-sigma limit about 26.5 mag).

![Euclid VIS, 29 November 2024, 12 arcsec wide, north up, east left](findings/assets/euclid-four-transients-hendrik/euclid-long-transient-peak.webp)

![Euclid VIS, mean of two visits in June 2024: nothing, 12 arcsec wide, north up, east left](findings/assets/euclid-four-transients-hendrik/euclid-long-transient-before.webp)

### EUCL J051439.6-301054
Euclid imaged a 19.6 mag point source on 10 September 2024 at a place where DES shows nothing in g, r, i and z between 2014 and 2018. It is at least 5.7 mag brighter than the DES r limit. The NISP spectrum has one broad line at 1.518 micron. As H-alpha it gives z about 1.31 and an absolute magnitude near -24.4, about 100 times a normal supernova. A nearby supernova at z about 0.18 is not excluded.

- **Empty before.** Four DES bands show no flux, with 3 sigma limits near 25.3 mag in r.
- **Clear in Euclid.** The source is a point in VIS, Y, J and H.
- **Not an asteroid.** Six VIS exposures show no motion above 0.005 arcsec per hour.
- **The line is real.** It is at the same wavelength in all four single dithers, with 6 to 9 sigma each.

![Euclid VIS, 10 September 2024: the new source at the centre, red star to the southeast, 16 arcsec wide, north up, east left](findings/assets/euclid-four-transients-hendrik/euclid-new-source-vis.webp)

![DES r, 2014 to 2018: nothing at the centre, 16 arcsec wide, north up, east left](findings/assets/euclid-four-transients-hendrik/euclid-new-source-des_r.webp)

## Limits

### EUCL J040834.6-471302
- There is no spectrum. The photometric redshifts of the host contradict each other (0.31 to 4.54).
- The true maximum may lie between 15 and 26 August and is unknown.
- A dwarf nova in front of the galaxy is very unlikely but not strictly excluded.
- The errors in the table are statistical. Two methods differ by up to 12 percent.

### EUCL J040117.1-500622
- The images end before maximum light, although the rise was slowing down.
- There is no usable spectrum of the outburst. The distance is not known. Galaxy colors suggest z of about 0.4.
- There are no visits between 26 September and 12 December 2024, so the start of the rise is not dated.
- The errors in the table are statistical. A second measurement gave fluxes about 10 percent higher.

### EUCL J181756.8+651013
- The distance rests on one weak line. Calcium at z = 0.62 is unlikely but not strictly excluded.
- There are no visits between 22 August and 29 November 2024. The true maximum may lie there.
- The errors in the table are statistical. Two methods differ by up to 14 percent.
- The line measurement is not part of the attached code.

### EUCL J051439.6-301054
- The redshift rests on a single line.
- There is one epoch only, so the duration is unknown.
- No host galaxy is visible.
- A red star lies 4.6 arcsec away. No connection is apparent.

## Confidence

### EUCL J040834.6-471302
Judgment calls, not computed probabilities.
- **A real new source:** very high.
- **A luminous fast blue transient like AT2018cow:** medium.

### EUCL J040117.1-500622
Judgment calls, not computed probabilities.
- **A real outburst in the center of the galaxy:** very high.
- **A tidal disruption event:** low to medium.

### EUCL J181756.8+651013
Judgment calls, not computed probabilities.
- **A real new source:** very high.
- **A superluminous supernova:** medium.

### EUCL J051439.6-301054
Judgment calls, not computed probabilities.
- **A real new source:** very high.
- **Far away and extremely luminous:** medium.

## What would help

### EUCL J040834.6-471302
- **What is the redshift of the host galaxy?** A spectrum would settle the luminosity.
- **Were X-rays or radio waves recorded** in late August 2024?

### EUCL J040117.1-500622
- **How bright did it get?** Images from February 2025 onwards, from any survey, would tell.
- **What is the redshift?** A spectrum of the galaxy is enough.

### EUCL J181756.8+651013
- **What is the redshift?** A deep spectrum or a detection of the host galaxy would settle it.
- **Is the source still visible** in later Euclid visits?

### EUCL J051439.6-301054
- **A deep image today** would show whether it has faded and whether there is a host galaxy.
- **A spectrum in visible light** would settle the redshift.

## Reproduce
- `python3 findings/code/euclid-four-transients-hendrik/analyze.py` prints all measured numbers. They are also in `output.txt`.
