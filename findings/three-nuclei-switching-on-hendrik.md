---
id: three-nuclei-switching-on-hendrik
name: Three galaxy nuclei that switched on, one of them after switching off
batch_count: 3
short_description: AT 2024wyz brightened for seven years, J0035-0049 went off and on again, J1434+4634 has flared since 2021
claim: Three galaxy nuclei brightened strongly within a few years. AT 2024wyz (z = 0.706) was quiet from 2010 to 2017 and then rose 3.5-fold at 3.4 micron until 2024. The broad H-alpha line of J0035-0049 (z = 0.187) fell to a quarter between 2001 and 2009 and was stronger than ever in 2021. J1434+4634 (z = 0.035) showed little broad H-alpha in 2005 and six times more in 2022, during an outburst of several years. More gas falling onto the central black holes is the likely cause.
claim_type: new analysis of a known object
status: candidate
kind: changing-look-agn
uat:
- Active galactic nuclei
- Quasars
- Time domain astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/three-nuclei-switching-on-hendrik/at2024wyz.webp
  cutouts:
  - src: findings/assets/three-nuclei-switching-on-hendrik/at2024wyz.webp
    label: AT 2024wyz in August 2024, Euclid, 16 arcsec wide
  - src: findings/assets/three-nuclei-switching-on-hendrik/j0035.webp
    label: J0035-0049 at the center, Legacy Survey color image
  - src: findings/assets/three-nuclei-switching-on-hendrik/j1434.webp
    label: J1434+4634 at the center, Legacy Survey color image
  cutout_label: AT 2024wyz in August 2024, Euclid, 16 arcsec wide
  crosshair: false
  fov_arcsec: 16
  survey: auto
coords:
  ra_deg: 70.20551
  dec_deg: -56.43777
  epoch_mjd: null
identifiers:
- AT 2024wyz
- SDSS J003511.48-004917.9
- SDSS J143429.19+463459.1
summary_rows:
- label: AT 2024wyz
  value: 3.5 times brighter at 3.4 micron
  dim: 70.20551 -56.43777, z 0.706
- label: J0035-0049
  value: on, off and on again
  dim: 8.79784 -0.82166, z 0.1865
- label: J1434+4634
  value: outburst from 2021 to 2025
  dim: 218.62165 +46.58309, z 0.0353
viewer_data:
  export_pill: Infrared light of AT 2024wyz
  plot:
    mode: timeseries
    x_label: Year
    y_label: Flux (microjansky)
    series:
    - label: 3.4 micron
      color: '#b7791f'
      style: points
      points:
      - - 2010.06
        - 153.4
      - - 2010.58
        - 148.6
      - - 2011.06
        - 135.4
      - - 2014.07
        - 152.3
      - - 2014.59
        - 130.8
      - - 2015.06
        - 156.3
      - - 2015.58
        - 123.7
      - - 2016.05
        - 148.6
      - - 2016.58
        - 139.7
      - - 2017.04
        - 124.5
      - - 2017.58
        - 146.1
      - - 2018.03
        - 182.8
      - - 2018.58
        - 157.4
      - - 2019.01
        - 179.0
      - - 2019.58
        - 172.6
      - - 2020.02
        - 202.3
      - - 2020.58
        - 237.0
      - - 2021.02
        - 278.9
      - - 2021.58
        - 369.6
      - - 2022.01
        - 406.0
      - - 2022.58
        - 432.6
      - - 2023.02
        - 458.3
      - - 2023.58
        - 477.7
      - - 2024.01
        - 502.7
      - - 2024.58
        - 483.5
    - label: 4.6 micron
      color: '#c8432b'
      style: points
      points:
      - - 2010.06
        - 175.5
      - - 2010.58
        - 166.7
      - - 2011.06
        - 131.2
      - - 2014.07
        - 132.0
      - - 2014.59
        - 175.5
      - - 2015.06
        - 116.5
      - - 2015.58
        - 144.1
      - - 2016.05
        - 171.0
      - - 2016.58
        - 143.8
      - - 2017.04
        - 150.2
      - - 2017.58
        - 164.3
      - - 2018.03
        - 144.5
      - - 2018.58
        - 172.3
      - - 2019.01
        - 164.7
      - - 2019.58
        - 222.9
      - - 2020.02
        - 207.3
      - - 2020.58
        - 252.1
      - - 2021.02
        - 310.3
      - - 2021.58
        - 396.0
      - - 2022.01
        - 467.3
      - - 2022.58
        - 507.4
      - - 2023.02
        - 522.1
      - - 2023.58
        - 585.9
      - - 2024.01
        - 615.8
      - - 2024.58
        - 619.7
reproduce:
  command: python3 findings/code/three-nuclei-switching-on-hendrik/analyze.py
  files:
  - path: findings/code/three-nuclei-switching-on-hendrik/analyze.py
    label: All numbers in the text (needs numpy)
  - path: findings/code/three-nuclei-switching-on-hendrik/halpha_spectra.csv
    label: Spectra around H-alpha
  - path: findings/code/three-nuclei-switching-on-hendrik/wise_at2024wyz.csv
    label: Infrared light curve
  - path: findings/code/three-nuclei-switching-on-hendrik/euclid_spectrum_at2024wyz.csv
    label: Euclid spectrum
  - path: findings/code/three-nuclei-switching-on-hendrik/ztf_alerts_j1434.csv
    label: ZTF alerts
  - path: findings/code/three-nuclei-switching-on-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: SDSS DR17 and DESI DR1 spectra, WISE and NEOWISE single exposures, Euclid DR1, ZTF alerts (ALeRCE).
credit:
  observed_by: SDSS, DESI, WISE, Euclid, ZTF and MASTER teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: MASTER (AT 2024wyz as a transient); the changes noted by Hendrik (@Ginandstocks) with Claude
data:
  survey: SDSS; DESI; NEOWISE; Euclid; ZTF
  release: SDSS DR17; DESI DR1; NEOWISE single exposures; Euclid DR1; ALeRCE alerts
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main, by position
  - OpenAlex full text
  - arXiv
  - web search
  - Rochester transient list
  result: AT 2024wyz is a reported transient without a type. J0035-0049 is a known active galaxy, and a brightening in 2026 was reported as AT 2026ojr. The changes described here were not found in the literature. TNS and SIMBAD could not be queried. NED could only be queried for AT 2024wyz and lists it as an infrared source.
reported_to: not yet
---

## Plain-language summary
Most large galaxies have a giant black hole at their center. It shines only while gas falls in. In these three galaxies the light changed a lot within a few years, which is fast for such large objects. One was quiet for years and then grew brighter for seven years. One nearly went out and came back stronger. One nearby galaxy began a long outburst.

## Evidence
- **AT 2024wyz.** Two infrared bands rise together, and the position is about six times brighter in visible light than in 2014 to 2018. Lines in the Euclid spectrum fit z = 0.706.
- **J0035-0049.** Four spectra from 2000 to 2021 show the broad line strong, strong, weak and strong.
- **J1434+4634.** The broad line grew sixfold between 2005 and 2022, and ZTF recorded repeated flares at the nucleus.

## Measured
From `analyze.py`:
- J0035-0049 2000.68 SDSS: broad H-alpha 893 ± 18 (1e-17 erg/s/cm2)
- J0035-0049 2001.96 SDSS: broad H-alpha 848 ± 16 (1e-17 erg/s/cm2)
- J0035-0049 2009.96 SDSS: broad H-alpha 240 ± 9 (1e-17 erg/s/cm2)
- J0035-0049 2021.8 DESI: broad H-alpha 1234 ± 16 (1e-17 erg/s/cm2)
- J1434+4634 2005.26 SDSS: broad H-alpha 110 ± 19 (1e-17 erg/s/cm2)
- J1434+4634 2022.35 DESI: broad H-alpha 660 ± 15 (1e-17 erg/s/cm2)
- AT 2024wyz W1: 140 microjansky in 2010 to 2017, 497 in 2024, factor 3.5
- AT 2024wyz W2: 147 microjansky in 2010 to 2017, 617 in 2024, factor 4.2
- AT 2024wyz O I 0.845 micron at z = 0.706: 7.4 sigma
- AT 2024wyz Pa 9 0.923 micron at z = 0.706: 3.4 sigma
- AT 2024wyz Pa delta 1.005 micron at z = 0.706: 6.3 sigma
- AT 2024wyz He I 1.083 micron at z = 0.706: 10.3 sigma
- J1434+4634: 121 ZTF alerts from 2021.5 to 2025.9

## Inferred
- **More gas reaches the black hole** in all three cases.
- **J1434+4634 could also be a star torn apart very slowly.** One spectrum cannot decide this.

## Limits
- There is no spectrum of AT 2024wyz from before the rise. It may already have been weakly active.
- A dust cloud moving out of the way is not excluded for AT 2024wyz. The strong infrared rise argues against it.
- SDSS and DESI use fibers of different width, 2 to 3 and 1.5 arcsec. That can change fluxes, but not by factors of four to six in a point-like nucleus.
- The errors are statistical only. The choice of continuum changes the broad H-alpha flux by up to 10 percent.

## Confidence
Judgment calls, not computed probabilities.
- **The nuclei really changed:** very high.
- **Changing gas supply as the cause:** high for J0035-0049 and AT 2024wyz, medium for J1434+4634.

## Open questions
- **What do new spectra show?** All three are bright enough for a medium-size telescope.
- **Is J0035-0049 brightening a third time** since 2026?

## Reproduce
- `python3 findings/code/three-nuclei-switching-on-hendrik/analyze.py` prints all values above.

## Corrections
- None yet.
