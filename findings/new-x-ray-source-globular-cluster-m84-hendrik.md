---
id: new-x-ray-source-globular-cluster-m84-hendrik
name: New bright X-ray source in a globular cluster of the galaxy M84
short_description: Absent in 895 ks of Chandra data from 2000 to 2019, about 2.6e39 erg/s in April 2025
claim: A bright X-ray source appeared in a globular cluster of the elliptical galaxy M84 in the Virgo cluster. Chandra did not see it in 29 observations between 2000 and 2019. On 7 and 14 April 2025 it shone with about 2.6e39 erg/s, roughly seven times the steady limit of a neutron star. It lies within 0.1 arcsec of the cluster. Gas falling onto a black hole is the likely explanation, a very bright neutron star remains possible. We found no earlier report.
claim_type: archival candidate
status: candidate
kind: transient
uat:
- X-ray transient sources
- Globular star clusters
- Stellar mass black holes
- Ultraluminous x-ray sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/new-x-ray-source-globular-cluster-m84-hendrik/before-after.webp
  cutouts:
  - src: findings/assets/new-x-ray-source-globular-cluster-m84-hendrik/before-after.webp
    label: X-ray images before and after (44 arcsec), Hubble image (15 arcsec) and all count rates
  - src: findings/assets/new-x-ray-source-globular-cluster-m84-hendrik/hubble.webp
    label: The star cluster with Hubble, 25 arcsec wide
  - src: findings/assets/new-x-ray-source-globular-cluster-m84-hendrik/m84.webp
    label: M84 and the position in the Legacy Surveys, 6 arcmin wide
  cutout_label: Chandra and Hubble
  crosshair: false
  survey: auto
coords:
  ra_deg: 186.25892
  dec_deg: 12.86649
  epoch_mjd: 60772.24
identifiers:
- M84
- NGC 4374
- VCC 763
summary_rows:
- label: 2000 to 2019
  value: not detected
  dim: 23 counts, 32 expected from the background, 895 ks
- label: April 2025
  value: 90 and 79 counts
  dim: 20 ks each, one week apart
- label: Luminosity
  value: about 2.6e39 erg/s
  dim: 0.5 to 7 keV at 16.5 Mpc, good to 30 to 40 percent
- label: Offset from the cluster
  value: 0.1 arcsec
  dim: cluster of g = 22.9 mag in the ACS Virgo Cluster Survey
viewer_data:
  export_pill: Chandra
  plot:
    mode: scatter
    x_label: Year
    y_label: Counts per ks, 0.5 to 7 keV
    series:
    - label: Chandra ACIS-S
      color: '#e08a3c'
      points:
      - - 2000.3
        - -0.064
      - - 2000.39
        - -0.067
      - - 2005.34
        - -0.022
      - - 2005.85
        - -0.012
      - - 2019.13
        - 0.03
      - - 2019.14
        - -0.039
      - - 2019.15
        - 0.001
      - - 2019.16
        - -0.004
      - - 2019.17
        - 0.01
      - - 2019.17
        - -0.033
      - - 2019.2
        - -0.033
      - - 2019.21
        - -0.032
      - - 2019.21
        - -0.035
      - - 2019.21
        - 0.054
      - - 2019.22
        - -0.007
      - - 2019.23
        - -0.035
      - - 2019.24
        - 0.005
      - - 2019.25
        - -0.012
      - - 2019.25
        - -0.004
      - - 2019.26
        - -0.013
      - - 2019.27
        - -0.008
      - - 2019.28
        - -0.03
      - - 2019.28
        - -0.014
      - - 2019.28
        - 0.001
      - - 2019.29
        - -0.021
      - - 2019.29
        - 0.046
      - - 2019.32
        - -0.014
      - - 2019.33
        - 0.022
      - - 2019.35
        - -0.033
      - - 2025.27
        - 4.46
      - - 2025.29
        - 3.945
reproduce:
  command: python3 findings/code/new-x-ray-source-globular-cluster-m84-hendrik/measure.py
  files:
  - path: findings/code/new-x-ray-source-globular-cluster-m84-hendrik/measure.py
    label: Limits and count rates
  - path: findings/code/new-x-ray-source-globular-cluster-m84-hendrik/observations.csv
    label: All 31 Chandra observations
  - path: findings/code/new-x-ray-source-globular-cluster-m84-hendrik/photons.csv
    label: Photons of April 2025
  repo: null
  data_inputs: Public Chandra ACIS event files of all 31 observations of M84.
credit:
  observed_by: NASA Chandra, NASA/ESA Hubble
  measured_by: Hendrik (@Ginandstocks) with Claude, from public event files
  found_by: Hendrik (@Ginandstocks) with Claude, by checking about 28,000 globular clusters of nearby galaxies in 768 Chandra observations
data:
  survey: Chandra
  release: public archive
  usage_rules: public data; small extracts only
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main and pull requests, by position
  - NED
  - OpenAlex
  - arXiv
  result: No report found, NED only lists the star cluster. The 2025 observations belong to a Chandra program on M84 (PI Ford), so its team may already know the source. SIMBAD, TNS and Astronomer's Telegram could not be checked.
reported_to: not yet
---

## Plain-language summary
Globular clusters are dense balls of old stars. In one of them, in the galaxy M84 about 54 million light-years away, something began to shine brightly in X-rays between 2019 and 2025. An ordinary neutron star can hardly be that bright for long. So a black hole swallowing gas from a companion star is the likely explanation. Black holes in globular clusters are hard to find because they are usually dark.

## Evidence
- **New.** All 31 Chandra observations were measured the same way, in a circle of 1.5 arcsec after aligning each of them. See the output below.
- **On the cluster.** The X-ray images were aligned with each other by 14 and 17 common sources, and with Hubble by eight clusters seen in X-rays. The source lies within about 0.1 arcsec of a cluster of 22.9 mag. A chance match within 0.3 arcsec has a probability of about 0.25 percent.
- **Steady over a week.** Both observations of 2025 show nearly the same brightness.
- **Not a supernova.** The cluster kept its infrared brightness within 0.1 mag in Webb images of 2024 and 2026.

Output of measure.py:
- 29 observations 2000 to 2019: 23 counts, 32.3 expected from the background, 896 ks, source below 0.0084 counts/ks (95 percent)
- 2025-04-07, observation 30780: 90 counts, 0.4 from the background, 4.46 +- 0.47 counts/ks, at least 530 times the old limit
- median energy 1.99 keV, 0.5 to 2 keV 45, 2 to 7 keV 45
- 2025-04-14, observation 30781: 79 counts, 0.5 from the background, 3.95 +- 0.45 counts/ks, at least 468 times the old limit
- median energy 2.14 keV, 0.5 to 2 keV 38, 2 to 7 keV 41

## Limits
- No fast flickering could be measured. It would have excluded several fainter sources adding up.
- A neutron star far above its usual limit cannot be ruled out.
- A distant active galaxy exactly behind the cluster is unlikely but possible.
- Nothing is known about the source after 14 April 2025.
- The luminosity assumes a simple spectrum.

## Confidence
- **A new X-ray source appeared:** very high.
- **It belongs to the globular cluster:** high.
- **It is a black hole:** possible, not proven.

## What would help now
A new X-ray observation of M84 to see whether the source still shines, and a longer one to look for fast changes.
