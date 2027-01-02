---
id: wrong-host-positions-open-exoplanet-catalogue
name: "47 Wrong Star Positions in the Open Exoplanet Catalogue"
short_description: "Planet systems listed more than an arcminute from their host star"
claim: "In the Open Exoplanet Catalogue as read on 2027-01-01, 47 planet systems have positions more than 60 arcsec from the host star in both the NASA Exoplanet Archive and SIMBAD. In 25, the arcminutes of the listed and the true declination add to 60, as a line in an import script of the project would produce."
claim_type: audit
kind: literature-correction
batch_count: 47
uat:
  - "Astronomy databases"
  - "Catalogs"
  - "Exoplanet catalogs"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "HATS-43"
  - "TOI-905"
  - "HIP 3206"
  - "HD 213472"
summary_rows:
  - label: "Systems counted"
    value: "47"
    dim: "of 3652 matched in both the archive and SIMBAD"
  - label: "Arcminutes add to 60"
    value: "25"
    dim: "southern declinations"
  - label: "Off by more than 1 degree"
    value: "12"
    dim: "5 of them by more than 10 degrees"
  - label: "Control"
    value: "50 of 50"
    dim: "random systems agree within the limit"
reproduce:
  command: "python3 findings/code/wrong-host-positions-open-exoplanet-catalogue/check.py"
  files:
    - path: findings/code/wrong-host-positions-open-exoplanet-catalogue/rows.csv
      label: "Every flagged system: both sources, offset and status"
    - path: findings/code/wrong-host-positions-open-exoplanet-catalogue/check.py
      label: "Recomputes the numbers in the text (Python, standard library only)"
    - path: findings/code/wrong-host-positions-open-exoplanet-catalogue/host_checks.csv
      label: "2MASS, Gaia DR4 and proper motion checks of the 47"
    - path: findings/code/wrong-host-positions-open-exoplanet-catalogue/control.csv
      label: "The 50 random systems"
    - path: findings/code/wrong-host-positions-open-exoplanet-catalogue/totals.csv
      label: "How many systems were compared"
    - path: findings/code/wrong-host-positions-open-exoplanet-catalogue/chart.csv
      label: "The numbers in the chart"
    - path: findings/code/wrong-host-positions-open-exoplanet-catalogue/build.py
      label: "How rows.csv was made (needs the network)"
  data_inputs: "Open Exoplanet Catalogue systems.xml.gz (github.com/OpenExoplanetCatalogue/oec_gzip); the XML files of its main repository; exoplaneteu.py in its repository oec_external; NASA Exoplanet Archive table pscomppars; SIMBAD; Gaia DR4"
credit:
  observed_by: "The observers behind the catalogues compared"
  measured_by: "The Open Exoplanet Catalogue community, the NASA Exoplanet Archive and the CDS (SIMBAD)"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Open Exoplanet Catalogue; NASA Exoplanet Archive; SIMBAD"
  release: "as read on 2027-01-01"
  usage_rules: "Public catalogues; the Open Exoplanet Catalogue is under an MIT license."
known_check:
  date: "2027-01-01"
  sources:
    - "Skydex index, 2027-01-01"
    - "Zenodo searches, and the planet texts and code inside record 25760120 (Old Light), 2027-01-01"
    - "One arXiv query, 2027-01-01"
    - "The catalogue's README, the commit history of 13 system files, and the issue titles of its sister repositories"
    - "Not opened: NASA ADS"
  result: "We found no list of these positions. Record 25760120 compares planet values and distances; it matches by name and position and lists no position errors. The main repository shows no issues or pull requests."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/wrong-host-positions-open-exoplanet-catalogue/chart.csv", "x": "x", "y": ["y"], "by": "kind", "log": "y"}
    mode: "scatter"
    x_label: "Declination of the host star (deg)"
    y_label: "Offset of the catalogue position (arcsec)"
    y_log: true
    series:
      - label: "Other declination"
        style: points
        points:
          [[60.01, 32400], [6.87, 600], [-22.56, 720], [-24.43, 600], [-8.55, 5129], [-16.96, 2322], [-33.57, 75], [40.72, 28799],
           [11.06, 660], [39.49, 4119], [45.98, 10800], [42.93, 600], [-71.36, 194400]]
      - label: "Both coordinates"
        style: points
        points:
          [[5.76, 99635], [-54.89, 245660], [-12.17, 17614]]
      - label: "Right ascension"
        style: points
        points:
          [[23.94, 823], [40.18, 326155], [16.49, 81917], [-68.31, 2660], [-82.56, 1043]]
      - label: "Arcminutes add to 60"
        style: points
        points:
          [[-50.07, 3115], [-46.59, 632], [-49.14, 2602], [-59.94, 3186], [-55.33, 1223], [-62.47, 220], [-63.57, 472], [-30.97, 3390],
           [-27.97, 3402], [-21.91, 2958], [-56.32, 1324], [-70.9, 2904], [-61.59, 625], [-74.41, 646], [-39.9, 2886], [-41.42, 570],
           [-54.47, 251], [-13.73, 1668], [-50.66, 1146], [-42.48, 178], [-46.16, 2453], [-41.3, 1425], [-35.55, 356], [-70.15, 2500]]
      - label: "Sign lost"
        style: points
        points:
          [[-0.06, 452], [-0.52, 3727]]
---

## Plain-language summary

The catalogue gives a sky position for each planet system. For these 47 the position points away from the star, so matching by position fails or finds another object.

## Introduction

The Open Exoplanet Catalogue is a community catalogue, rebuilt nightly as a single file that programs can read.

## Methods

Each system was matched by its names to the NASA Exoplanet Archive and to SIMBAD. A system is counted only if every match in both lies more than 60 arcsec from the catalogue position (plus 30 years of proper motion), and the two sources agree with each other. Binary companions that match another listed name therefore do not count.

## Results

47 systems are counted. All 47 are also more than 60 arcsec from the 2MASS position, a measurement that does not use Gaia, and no proper motion between 1950 and 2027 closes the gap.

In 25 southern systems, the minutes and seconds of the listed declination and of the true one add to 60 arcmin within 3 arcsec. Chance would give about 0.06. HATS-43 is listed at -30 01 45 and lies at -30 58 15.

These 25 were imported from exoplanet.eu, with entries dated March 2016 to July 2017. An import script in the project's repository oec_external takes the minutes as `dec % 1 * 60`. For a negative number, Python then returns one minus the fraction. Run on the true declinations, those lines give all 25 listed values within 3 arcsec. The newer import script handles the sign correctly.

Other large cases:

| System | In the catalogue | In SIMBAD |
|---|---|---|
| TOI-905 | Dec -17 21 42 | Dec -71 21 41 |
| HIP 3206 | RA 09 48 49 | RA 00 40 49 |
| HD 213472 | Dec +48 43 19 | Dec +40 43 19 |
| BD+60 1417 | Dec +69 00 52 | Dec +60 00 53 |
| HATS-29 | RA 09 00 23 | RA 19 00 23 |

K2-164 and K2-204 are listed north of the equator and lie south of it.

## Discussion

### Limits

The catalogue is run by volunteers, asks for corrections, and agrees with both sources in nearly every case: the same comparison agrees for 3593 of 3652 systems matched in both, and for 50 of 50 random ones. 13 systems found by one source only stay open (HATS-19, HATS-20 and HATS-21 among them show the same pattern), and 13 where another listed name agrees are not counted. Systems with neither match were not tested, and offsets under 60 arcsec were not looked at. The data file lists every flagged system.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: Added batch_count: 47, the number of objects that carry the finding. Nothing else changed.
