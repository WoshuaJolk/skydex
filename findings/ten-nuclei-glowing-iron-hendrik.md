---
id: ten-nuclei-glowing-iron-hendrik
name: 'DESI J170056.1+340315: torn star with extreme iron lines, and nine more galaxy nuclei with glowing iron'
short_description: Iron stripped of 6 to 13 electrons in DESI spectra, in nine of ten cases after a flare of the nucleus
claim: DESI J170056.1+340315 (z = 0.2564) flared in autumn 2021. A DESI spectrum half a year later shows [Fe X] at 15.6 sigma and [Fe XIV] at 6.9 sigma, with [Fe X] about three times as strong as [O III]. This is an extreme coronal line emitter, most likely a star torn apart by the central black hole. Nine more nuclei in DESI DR1 show [Fe VII] or [Fe X]. Eight of them flared 2- to 7-fold at 4.6 micron between 2016 and 2023, and in the ninth, J2242+1243, [Fe X] appeared after 2002.
claim_type: new discovery
status: candidate
kind: tidal-disruption-event
uat:
- Tidal disruption
- Supermassive black holes
- Emission line galaxies
- Active galactic nuclei
- Infrared astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/ten-nuclei-glowing-iron-hendrik/tde-j1700-ztf_flare.webp
  cutouts:
  - src: findings/assets/ten-nuclei-glowing-iron-hendrik/tde-j1700-ztf_quiet.webp
    label: ZTF g and r, quiet years, 33 arcsec wide, box around the nucleus (N up, E left)
  - src: findings/assets/ten-nuclei-glowing-iron-hendrik/tde-j1700-ztf_flare.webp
    label: ZTF g and r, autumn 2021, 33 arcsec wide, box around the nucleus (N up, E left)
  - src: findings/assets/ten-nuclei-glowing-iron-hendrik/tde-j1700-ztf_difference.webp
    label: Difference, flare minus quiet, 33 arcsec wide, box around the nucleus (N up, E left)
  cutout_label: ZTF g and r, autumn 2021, 33 arcsec wide, box around the nucleus (N up, E left)
  crosshair: false
  fov_arcsec: 33.0
  survey: auto
coords:
  ra_deg: 255.233564
  dec_deg: 34.054138
  epoch_mjd: null
identifiers:
- DESI J170056.1+340315
- DESI 39632961930269432
- ZTF21abxisqc
- J0853+7429
- J0905-0156
- J1348+0249
- J1447+4358
- J1536+3151
- J1638+4137
- J1654+1933
- J2242+1243
- J2250+0909
summary_rows:
- label: '[Fe X] 6375'
  value: 44.6 ± 2.9 (15.6 sigma)
  dim: 1e-17 erg/s/cm², DESI, 10 April 2022
- label: '[Fe XIV] 5303'
  value: 21.8 ± 3.1 (6.9 sigma)
  dim: same spectrum
- label: '[O III] 5007'
  value: 13.8 ± 5.7 (2.4 sigma)
  dim: '[Fe X] is 3.2 times stronger, at least 1.8 times at 2 sigma'
- label: optical flare, g
  value: 1.12 ± 0.07 mag brighter in 2021.7
  dim: ZTF
- label: infrared, 4.6 µm
  value: x1.81 ± 0.04 in 2022.6
  dim: lower limit, a star 3 arcsec away adds light
- label: redshift
  value: '0.2564'
  dim: light travelled 3.1 billion years
- label: not done
  value: no earlier spectrum, no X-ray data
  dim: TNS checked only through the Lasair broker
- label: J0853+7429
  value: 2.9 times brighter in 2021.8
  dim: 133.42655 +74.48511, z 0.0724
- label: J0905-0156
  value: 5.0 times brighter in 2017.9
  dim: 136.31291 -1.93428, z 0.1549
- label: J1348+0249
  value: 3.3 times brighter in 2022.0
  dim: 207.08914 +2.82077, z 0.0854
- label: J1447+4358
  value: 1.9 times brighter in 2022.5
  dim: 221.81754 +43.98315, z 0.181
- label: J1536+3151
  value: 4.1 times brighter in 2019.5
  dim: 234.22123 +31.85438, z 0.1167
viewer_data:
  export_pill: J170056.1+340315 · flare 2021
  plot:
    mode: timeseries
    x_label: Year
    y_label: Flux relative to quiet level
    highlight_x: 2022.27
    series:
    - label: NEOWISE W2 (4.6 µm)
      color: '#c8432b'
      style: points
      points:
      - - 2014.164
        - 0.98
        - 0.04
      - - 2014.653
        - 1.11
        - 0.05
      - - 2015.154
        - 1.06
        - 0.04
      - - 2015.64
        - 1.05
        - 0.03
      - - 2016.153
        - 1.01
        - 0.03
      - - 2016.627
        - 0.98
        - 0.04
      - - 2017.157
        - 0.99
        - 0.03
      - - 2017.614
        - 1.08
        - 0.04
      - - 2018.154
        - 1.03
        - 0.07
      - - 2018.6
        - 1.06
        - 0.05
      - - 2019.154
        - 1.0
        - 0.03
      - - 2019.601
        - 1.0
        - 0.03
      - - 2020.156
        - 0.94
        - 0.04
      - - 2020.603
        - 1.09
        - 0.04
      - - 2021.154
        - 1.03
        - 0.03
      - - 2021.599
        - 1.05
        - 0.05
      - - 2022.158
        - 1.6
        - 0.05
      - - 2022.601
        - 1.81
        - 0.04
      - - 2023.155
        - 1.71
        - 0.04
      - - 2023.601
        - 1.47
        - 0.06
      - - 2024.154
        - 1.5
        - 0.04
    - label: NEOWISE W1 (3.4 µm)
      color: '#b7791f'
      style: points
      points:
      - - 2014.164
        - 1.04
        - 0.02
      - - 2014.653
        - 1.05
        - 0.02
      - - 2015.154
        - 1.0
        - 0.01
      - - 2015.64
        - 1.04
        - 0.02
      - - 2016.153
        - 1.03
        - 0.02
      - - 2016.627
        - 0.98
        - 0.02
      - - 2017.157
        - 1.01
        - 0.02
      - - 2017.614
        - 1.01
        - 0.02
      - - 2018.154
        - 1.0
        - 0.02
      - - 2018.6
        - 0.99
        - 0.02
      - - 2019.154
        - 1.01
        - 0.01
      - - 2019.601
        - 1.0
        - 0.01
      - - 2020.156
        - 1.01
        - 0.02
      - - 2020.603
        - 0.98
        - 0.02
      - - 2021.154
        - 1.01
        - 0.02
      - - 2021.599
        - 1.03
        - 0.03
      - - 2022.158
        - 1.45
        - 0.02
      - - 2022.601
        - 1.5
        - 0.02
      - - 2023.155
        - 1.31
        - 0.02
      - - 2023.601
        - 1.21
        - 0.02
      - - 2024.154
        - 1.14
        - 0.02
    - label: ZTF g
      color: '#2f8f5b'
      style: points
      points:
      - - 2018.383
        - 1.01
        - 0.07
      - - 2018.465
        - 0.95
        - 0.09
      - - 2019.272
        - 1.03
        - 0.11
      - - 2019.632
        - 0.97
        - 0.14
      - - 2021.416
        - 0.92
        - 0.11
      - - 2021.506
        - 0.8
        - 0.08
      - - 2021.643
        - 2.02
        - 0.15
      - - 2021.716
        - 2.79
        - 0.18
      - - 2022.384
        - 1.29
        - 0.06
      - - 2022.494
        - 1.19
        - 0.09
      - - 2022.605
        - 1.13
        - 0.13
      - - 2023.493
        - 1.19
        - 0.09
      - - 2024.422
        - 0.97
        - 0.1
reproduce:
  command: python3 findings/code/ten-nuclei-glowing-iron-hendrik/analyze.py
  files:
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/analyze.py
    label: Runs all parts
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/output.txt
    label: All measured numbers
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/README.md
    label: What each folder contains
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/tde-j1700/analyze.py
    label: 'tde-j1700: Prints the light-curve range and the line ratios'
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/tde-j1700/photometry.csv
    label: 'tde-j1700: All light-curve points used'
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/tde-j1700/catalog.csv
    label: 'tde-j1700: Machine-readable object entry'
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/tde-j1700/pipeline/desi_lines.py
    label: 'tde-j1700: Measures the lines in the DESI spectrum'
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/tde-j1700/pipeline/desi_lines.csv
    label: 'tde-j1700: Output of desi_lines.py'
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/tde-j1700/pipeline/fetch_neowise.py
    label: 'tde-j1700: Rebuilds the infrared light curve'
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/tde-j1700/pipeline/targets.csv
    label: 'tde-j1700: Position for fetch_neowise.py'
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/tde-j1700/pipeline/neowise_visits.csv
    label: 'tde-j1700: Output of fetch_neowise.py'
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/tde-j1700/pipeline/ztf_bins.py
    label: 'tde-j1700: Rebuilds the optical light curve'
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/tde-j1700/pipeline/ztf_bins.csv
    label: 'tde-j1700: Output of ztf_bins.py'
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/coronal-nine/analyze.py
    label: 'coronal-nine: Line strengths and flare size (needs numpy)'
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/coronal-nine/spectra.csv
    label: 'coronal-nine: Spectra around the lines'
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/coronal-nine/neowise.csv
    label: 'coronal-nine: WISE 4.6 micron visits'
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/coronal-nine/catalog.csv
    label: 'coronal-nine: Machine-readable list'
  - path: findings/code/ten-nuclei-glowing-iron-hendrik/coronal-nine/pipeline/fetch_neowise.py
    label: 'coronal-nine: Rebuilds the WISE visits'
  repo: null
  data_inputs: DESI DR1 coadded spectra, NEOWISE single exposures (IRSA on AWS), ZTF light curves (IRSA). DESI DR1 and SDSS spectra, NEOWISE single exposures (IRSA).
credit:
  observed_by: DESI, ZTF and NEOWISE teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: DESI; ZTF; NEOWISE, DESI; SDSS; NEOWISE
  release: DESI DR1; ZTF public light curves; NEOWISE 2014-2024; DESI DR1; SDSS DR17; NEOWISE single exposures
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main (position) and pull requests
  - 'Coronal-line papers: Clark et al. (arXiv 2601.20964), Kynoch et al. (2606.04090), 2607.09871, Callow et al. (2501.14022)'
  - DESI Transients Survey papers (2601.12611, 2612.01044)
  - lists of known tidal disruption events
  - TNS through the Lasair broker
  - Fink, Milliquas, Gaia alerts
  - Skydex main and pull requests, by position
  - arXiv 2601.20964, 2606.04090, 2501.14022, 2607.09871, 2307.16667, 2612.10806
  - manyTDE
  - MIRONG
  - NED
  - ALeRCE
  - Milliquas
  result: 'DESI J170056.1+340315: ZTF issued automatic alerts (ZTF21abxisqc, 14 detections from 28 August 2021). Lasair shows no TNS report for it. No publication on the flare or the iron lines was found. Nine galaxy nuclei with glowing iron, eight of them after an infrared flare: The infrared flares of J0853+7429, J1348+0249 and J1536+3151 are published (Flaires, Necker 2025); their iron lines are not. For the other six neither lines nor flares were found. TNS and SIMBAD could not be queried.'
reported_to: not yet
batch_count: 10
---

## Plain-language summary
In these ten galaxies iron glows that has lost between 6 and 13 electrons. That takes very energetic radiation. Nine of the nuclei were quiet for years and then flared. This is what a star torn apart by a black hole looks like. In the tenth, the iron light was missing twenty years ago.

## Evidence

### DESI J170056.1+340315
The nucleus of a galaxy at z = 0.2564 (RA 255.23356, Dec +34.05414) was quiet until mid-2021, then brightened by 1.12 mag in g in autumn 2021 and by a factor of 1.8 at 4.6 µm by mid-2022. A DESI spectrum from 10 April 2022 shows the coronal lines [Fe X] 6375 (15.6 sigma) and [Fe XIV] 5303 (6.9 sigma), broad Halpha and Hbeta, and almost no [O III]. [Fe X] is about three times as strong as [O III]. This makes it an extreme coronal line emitter, most likely caused by a star torn apart by the central black hole.

- **Iron lines.** [Fe X] and [Fe XIV] lie within 80 km/s of the redshift of the galaxy.
- **Not an ordinary active nucleus.** There [O III] is normally far stronger than [Fe X]. Here [Fe X] is about three times stronger.
- **The flare.** ZTF (visible light) peaks in autumn 2021, NEOWISE (infrared) in mid-2022. Dust heated by the flash explains the delay.

### Nine galaxy nuclei with glowing iron, eight of them after an infrared flare
Nine galaxy nuclei in DESI DR1 show coronal lines of [Fe VII] or [Fe X]. Eight of them were quiet for years and then flared 2- to 7-fold at 4.6 micron between 2016 and 2023. In the ninth, J2242+1243, [Fe X] is missing in SDSS spectra of 2001 and 2002 and present in 2021 at unchanged [O III]. Stars torn apart by black holes are the likely cause for the flares; outbursts of active nuclei are not excluded.

- **Lines found first.** The spectra were selected for their iron lines. The flares turned up afterwards in separate data.
- **Quiet before.** The eight flaring nuclei stayed close to one level from 2014 until the flare.
- **J2242+1243 changed.** [Fe X] has a flux of 1 ± 8 in 2001, 6 ± 3 in 2002 and 28 ± 3 in 2021 (1e-17 erg/s/cm²). [O III] and H-alpha stay the same within the errors.
- **Measured twice.** Lines and light curves were measured with two separate scripts.

![J0905-0156 at the centre, Legacy Surveys colour image, 60 arcsec wide, north up](findings/assets/ten-nuclei-glowing-iron-hendrik/coronal-nine-j0905.webp)

![J1536+3151 at the centre, Legacy Surveys colour image, 60 arcsec wide, north up](findings/assets/ten-nuclei-glowing-iron-hendrik/coronal-nine-j1536.webp)

![J2250+0909 at the centre, Legacy Surveys colour image, 60 arcsec wide, north up](findings/assets/ten-nuclei-glowing-iron-hendrik/coronal-nine-j2250.webp)

## Limits

### DESI J170056.1+340315
- A brighter star about 3 arcsec away adds light, so the infrared factor is a lower limit and the ZTF magnitudes are less certain.
- There is no spectrum from before the flare. An outburst of a faint active nucleus is not strictly excluded.
- ZTF issued automatic alerts at the time (ZTF21abxisqc). ALeRCE marks the source as star-like, probably because of the neighbouring star.
- Errors are statistical only.

### Nine galaxy nuclei with glowing iron, eight of them after an infrared flare
- Each of the eight flaring nuclei has one spectrum with the lines, so fading is not shown.
- J2250+0909: [Fe X] lies in a region disturbed by the atmosphere. Fibres next to it show no excess there.
- J1447+4358 brightened in 2018 and has not faded, which is unusual for a single event.
- Outbursts of hidden active nuclei are not excluded.

## Confidence

### DESI J170056.1+340315
Judgment calls, not computed probabilities.
- **The iron lines are real:** very high.
- **They come from a tidal disruption:** high.
- **Not reported before:** medium to high.

### Nine galaxy nuclei with glowing iron, eight of them after an infrared flare
Judgment calls, not computed probabilities.
- **The infrared flares are real:** very high.
- **The iron lines are real:** high, J2250+0909 medium.
- **Torn stars are the cause:** medium.

## What would help

### DESI J170056.1+340315
- **A new spectrum** should show weaker [Fe X] and [Fe XIV], and possibly stronger [Fe VII] and [O III].
- **X-ray data** would show whether the black hole is still active.

### Nine galaxy nuclei with glowing iron, eight of them after an infrared flare
- **New spectra** would show whether the iron lines fade.
- **X-ray observations** would test for a remaining disc.

## Reproduce
- `python3 findings/code/ten-nuclei-glowing-iron-hendrik/analyze.py` prints all measured numbers. They are also in `output.txt`.
