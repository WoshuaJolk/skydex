---
id: repeated-outbursts-hendrik
name: 'J065257.8+564141.6, AT 2020xwf and AT 2023nqt: three sources that flared more than once'
short_description: Two galaxy nuclei with two or three outbursts each, and a possible supernova with a warning five months earlier
claim: The galaxy nucleus J065257.8+564141.6 (z = 0.1515) flared in 2019 and 2022 with infrared echoes and more weakly in 2024/25. A star that loses gas at each approach to the black hole could do this, and the next flare would fall between mid-2027 and the end of 2027. The nucleus with AT 2020xwf had three outbursts and has been rising again since late 2025. AT 2023nqt faded within six weeks and returned five times brighter at the same position in December 2023, possibly a massive star that erupted before it exploded.
claim_type: new candidates
status: candidate
kind: repeating-transient
uat:
- Tidal disruption
- Supermassive black holes
- Time domain astronomy
- Transient sources
- Active galactic nuclei
- Supernovae
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/repeated-outbursts-hendrik/repeating-tde-flare2022.webp
  cutouts:
  - src: findings/assets/repeated-outbursts-hendrik/repeating-tde-flare2019.webp
    label: ZTF, autumn 2019, quiet image subtracted, about 33 arcsec wide, nucleus at the centre
  - src: findings/assets/repeated-outbursts-hendrik/repeating-tde-quiet2021.webp
    label: ZTF, 2020/21, quiet image subtracted, about 33 arcsec wide, nucleus at the centre
  - src: findings/assets/repeated-outbursts-hendrik/repeating-tde-flare2022.webp
    label: ZTF, autumn 2022, quiet image subtracted, about 33 arcsec wide, nucleus at the centre
  - src: findings/assets/repeated-outbursts-hendrik/repeating-tde-flare2025.webp
    label: ZTF, early 2025, quiet image subtracted, about 33 arcsec wide, nucleus at the centre
  - src: findings/assets/repeated-outbursts-hendrik/repeating-tde-image2022.webp
    label: ZTF, autumn 2022, direct image, about 33 arcsec wide, nucleus at the centre
  cutout_label: ZTF, autumn 2022, quiet image subtracted, about 33 arcsec wide, nucleus at the centre
  crosshair: false
  fov_arcsec: 33
  survey: auto
coords:
  ra_deg: 103.2409
  dec_deg: 56.6949
  epoch_mjd: null
identifiers:
- J065257.8+564141.6
- ZTF19abqyosy
- AT 2020xwf
- ZTF20aclngyr
- AT 2023nqt
- ZTF23aatfyci
summary_rows:
- label: first flare
  value: +39 µJy in g, August 2019
  dim: rise not covered
- label: second flare
  value: +53 µJy in r, August 2022
  dim: about 1050 days after the first
- label: third, weak
  value: +15 to 20 µJy, early 2025
  dim: 7 sigma in the difference image
- label: infrared, 4.6 µm
  value: x3.57 ± 0.08 (2020.2), x4.81 ± 0.07 (2022.8)
  dim: 0.90 to 1.08 from 2014 to early 2019
- label: redshift
  value: '0.1515'
  dim: DESI DR1, light travelled 2.0 billion years
- label: next flare
  value: roughly mid to end of 2027
  dim: only if the spacing holds
- label: not done
  value: no spectrum during a flare
  dim: TNS not checked directly
- label: Outbursts
  value: 2020, 2022/23, 2023/24
  dim: g and r, ZTF
- label: Latest
  value: rising since late 2025
  dim: last image early 2026
- label: Infrared
  value: up to 65% brighter
  dim: 4.6 micron, 2023
- label: Distance
  value: z about 0.23
  dim: photometric only
- label: First outburst
  value: July 2023
  dim: r = 19.4 to 19.5 mag
viewer_data:
  export_pill: J065257.8+564141.6 · 2019, 2022, 2025
  plot:
    mode: timeseries
    x_label: Year
    y_label: 'NEOWISE: flux / quiet level. ZTF: 10 µJy above quiet level'
    series:
    - label: NEOWISE W2 (4.6 µm)
      color: '#c8432b'
      style: points
      points:
      - - 2014.232
        - 1.05
        - 0.06
      - - 2014.757
        - 1.03
        - 0.07
      - - 2015.216
        - 0.99
        - 0.05
      - - 2015.748
        - 0.98
        - 0.08
      - - 2016.199
        - 0.93
        - 0.07
      - - 2016.752
        - 0.9
        - 0.06
      - - 2017.197
        - 1.08
        - 0.07
      - - 2017.75
        - 1.05
        - 0.06
      - - 2018.181
        - 1.0
        - 0.04
      - - 2018.751
        - 1.03
        - 0.04
      - - 2019.178
        - 0.99
        - 0.08
      - - 2019.752
        - 2.94
        - 0.08
      - - 2020.183
        - 3.57
        - 0.08
      - - 2020.749
        - 2.82
        - 0.1
      - - 2021.18
        - 2.06
        - 0.05
      - - 2021.754
        - 1.73
        - 0.03
      - - 2022.178
        - 1.57
        - 0.07
      - - 2022.751
        - 4.81
        - 0.07
      - - 2023.182
        - 4.12
        - 0.07
      - - 2023.749
        - 3.03
        - 0.06
      - - 2024.179
        - 2.6
        - 0.08
    - label: NEOWISE W1 (3.4 µm)
      color: '#b7791f'
      style: points
      points:
      - - 2014.232
        - 1.05
        - 0.03
      - - 2014.757
        - 1.0
        - 0.02
      - - 2015.216
        - 1.01
        - 0.02
      - - 2015.748
        - 1.03
        - 0.03
      - - 2016.199
        - 0.98
        - 0.02
      - - 2016.752
        - 0.97
        - 0.02
      - - 2017.197
        - 1.05
        - 0.03
      - - 2017.75
        - 1.03
        - 0.02
      - - 2018.181
        - 0.97
        - 0.02
      - - 2018.751
        - 0.99
        - 0.03
      - - 2019.178
        - 1.0
        - 0.02
      - - 2019.752
        - 2.36
        - 0.04
      - - 2020.183
        - 2.25
        - 0.05
      - - 2020.749
        - 1.64
        - 0.02
      - - 2021.18
        - 1.39
        - 0.02
      - - 2021.754
        - 1.2
        - 0.02
      - - 2022.178
        - 1.16
        - 0.03
      - - 2022.751
        - 3.32
        - 0.03
      - - 2023.182
        - 2.47
        - 0.04
      - - 2023.749
        - 1.69
        - 0.03
      - - 2024.179
        - 1.52
        - 0.03
    - label: ZTF g / 10
      color: '#2f8f5b'
      style: points
      points:
      - - 2018.313
        - -0.21
        - 0.4
      - - 2018.655
        - -0.18
        - 0.24
      - - 2018.707
        - -0.2
        - 0.1
      - - 2018.786
        - -0.51
        - 0.1
      - - 2018.865
        - -0.27
        - 0.15
      - - 2018.954
        - 0.07
        - 0.31
      - - 2019.13
        - -0.22
        - 0.66
      - - 2019.21
        - -0.48
        - 0.15
      - - 2019.289
        - -0.08
        - 0.16
      - - 2019.64
        - 3.92
        - 0.1
      - - 2019.694
        - 3.63
        - 0.17
      - - 2019.789
        - 3.5
        - 0.2
      - - 2019.854
        - 2.12
        - 0.23
      - - 2019.96
        - 1.91
        - 0.1
      - - 2020.025
        - 1.08
        - 0.31
      - - 2020.108
        - 0.76
        - 0.13
      - - 2020.168
        - 1.02
        - 0.35
      - - 2020.29
        - 0.42
        - 0.22
      - - 2020.329
        - 0.91
        - 0.23
      - - 2020.677
        - 0.48
        - 0.27
      - - 2020.772
        - -0.08
        - 0.1
      - - 2020.85
        - 0.0
        - 0.13
      - - 2020.94
        - 0.18
        - 0.1
      - - 2021.018
        - 0.03
        - 0.1
      - - 2021.112
        - 0.0
        - 0.16
      - - 2021.156
        - 0.44
        - 0.28
      - - 2021.264
        - -0.39
        - 0.14
      - - 2021.693
        - -0.17
        - 0.15
      - - 2021.757
        - -0.07
        - 0.25
      - - 2021.843
        - -0.16
        - 0.18
      - - 2021.895
        - -0.73
        - 0.43
      - - 2022.146
        - 0.14
        - 0.44
      - - 2022.264
        - 0.08
        - 0.29
      - - 2022.309
        - -0.0
        - 0.5
      - - 2022.389
        - 4.32
        - 0.57
      - - 2022.741
        - 3.52
        - 0.26
      - - 2022.813
        - 2.16
        - 0.49
      - - 2022.894
        - 2.04
        - 0.3
      - - 2023.088
        - 1.55
        - 0.18
      - - 2023.287
        - 0.69
        - 0.22
      - - 2023.75
        - -0.22
        - 0.37
      - - 2023.812
        - -0.03
        - 0.32
      - - 2023.863
        - 0.11
        - 0.14
      - - 2023.957
        - 0.3
        - 0.23
      - - 2024.05
        - 0.05
        - 0.22
      - - 2024.133
        - -0.29
        - 0.18
      - - 2024.232
        - 0.48
        - 0.44
      - - 2024.309
        - 0.03
        - 0.33
      - - 2024.714
        - 0.65
        - 0.43
      - - 2024.795
        - 0.47
        - 0.29
      - - 2024.871
        - 1.15
        - 0.33
      - - 2024.958
        - 1.18
        - 0.23
      - - 2025.038
        - 1.52
        - 0.6
      - - 2025.144
        - 0.63
        - 0.29
      - - 2025.218
        - 1.87
        - 0.16
      - - 2025.271
        - 1.31
        - 0.33
      - - 2025.777
        - 0.26
        - 0.3
    - label: ZTF r / 10
      color: '#7a5fc0'
      style: points
      points:
      - - 2018.293
        - 0.09
        - 0.62
      - - 2018.648
        - -0.74
        - 0.25
      - - 2018.707
        - -0.57
        - 0.17
      - - 2018.786
        - 0.32
        - 0.49
      - - 2018.875
        - 0.02
        - 0.23
      - - 2018.938
        - 0.2
        - 0.29
      - - 2019.054
        - -0.16
        - 0.26
      - - 2019.125
        - 0.09
        - 0.4
      - - 2019.21
        - 0.16
        - 0.42
      - - 2019.289
        - -0.72
        - 0.37
      - - 2019.392
        - -0.11
        - 0.72
      - - 2019.644
        - 3.98
        - 0.2
      - - 2019.699
        - 3.89
        - 0.3
      - - 2019.787
        - 3.47
        - 0.62
      - - 2019.864
        - 1.58
        - 0.41
      - - 2019.955
        - 1.68
        - 0.34
      - - 2020.032
        - 1.56
        - 0.33
      - - 2020.107
        - 0.85
        - 0.17
      - - 2020.168
        - 0.83
        - 0.6
      - - 2020.275
        - 0.46
        - 0.25
      - - 2020.362
        - 0.03
        - 0.65
      - - 2020.615
        - -0.05
        - 0.2
      - - 2020.682
        - 0.3
        - 0.45
      - - 2020.769
        - 0.28
        - 0.19
      - - 2020.848
        - 0.07
        - 0.17
      - - 2020.941
        - 0.42
        - 0.15
      - - 2021.018
        - -0.03
        - 0.21
      - - 2021.111
        - 0.2
        - 0.16
      - - 2021.16
        - 0.23
        - 0.25
      - - 2021.261
        - 0.22
        - 0.24
      - - 2021.374
        - 0.2
        - 0.55
      - - 2021.4
        - -0.34
        - 0.35
      - - 2021.619
        - -0.31
        - 0.23
      - - 2021.686
        - -0.12
        - 0.19
      - - 2021.762
        - 0.42
        - 0.35
      - - 2021.84
        - 0.31
        - 0.27
      - - 2021.895
        - -0.73
        - 0.25
      - - 2022.146
        - -0.25
        - 0.53
      - - 2022.266
        - 0.17
        - 0.67
      - - 2022.32
        - 1.81
        - 0.81
      - - 2022.391
        - 2.97
        - 0.36
      - - 2022.611
        - 4.52
        - 0.47
      - - 2022.625
        - 5.25
        - 0.24
      - - 2022.747
        - 3.89
        - 0.4
      - - 2022.811
        - 1.99
        - 0.35
      - - 2022.895
        - 1.48
        - 0.36
      - - 2022.982
        - 1.13
        - 0.57
      - - 2023.073
        - 0.71
        - 0.32
      - - 2023.144
        - -0.22
        - 0.36
      - - 2023.289
        - 0.78
        - 0.1
      - - 2023.389
        - -0.16
        - 0.17
      - - 2023.622
        - 0.18
        - 0.14
      - - 2023.75
        - 0.16
        - 0.34
      - - 2023.812
        - -0.04
        - 0.43
      - - 2023.863
        - -0.43
        - 0.84
      - - 2023.964
        - -0.21
        - 0.4
      - - 2024.055
        - 1.56
        - 0.86
      - - 2024.126
        - -0.11
        - 0.49
      - - 2024.223
        - -0.51
        - 0.58
      - - 2024.406
        - 0.18
        - 0.41
      - - 2024.709
        - 0.36
        - 0.35
      - - 2024.799
        - 1.34
        - 0.43
      - - 2024.88
        - 0.97
        - 0.34
      - - 2024.955
        - 1.08
        - 0.28
      - - 2025.126
        - 0.78
        - 0.61
      - - 2025.209
        - 1.71
        - 0.59
      - - 2025.283
        - 0.39
        - 0.67
      - - 2025.337
        - 1.63
        - 0.22
      - - 2025.713
        - 0.67
        - 0.52
      - - 2025.774
        - 0.36
        - 0.44
reproduce:
  command: python3 findings/code/repeated-outbursts-hendrik/analyze.py
  files:
  - path: findings/code/repeated-outbursts-hendrik/analyze.py
    label: Runs all parts
  - path: findings/code/repeated-outbursts-hendrik/output.txt
    label: All measured numbers
  - path: findings/code/repeated-outbursts-hendrik/README.md
    label: What each folder contains
  - path: findings/code/repeated-outbursts-hendrik/repeating-tde/analyze.py
    label: 'repeating-tde: Prints flare strengths and the forecast'
  - path: findings/code/repeated-outbursts-hendrik/repeating-tde/photometry.csv
    label: 'repeating-tde: All light-curve points used'
  - path: findings/code/repeated-outbursts-hendrik/repeating-tde/catalog.csv
    label: 'repeating-tde: Machine-readable object entry'
  - path: findings/code/repeated-outbursts-hendrik/repeating-tde/pipeline/fetch_neowise.py
    label: 'repeating-tde: Rebuilds the infrared light curve'
  - path: findings/code/repeated-outbursts-hendrik/repeating-tde/pipeline/targets.csv
    label: 'repeating-tde: Position for fetch_neowise.py'
  - path: findings/code/repeated-outbursts-hendrik/repeating-tde/pipeline/neowise_visits.csv
    label: 'repeating-tde: Output of fetch_neowise.py'
  - path: findings/code/repeated-outbursts-hendrik/repeating-tde/pipeline/ztf_bins.py
    label: 'repeating-tde: Rebuilds the visible light curve'
  - path: findings/code/repeated-outbursts-hendrik/repeating-tde/pipeline/ztf_bins.csv
    label: 'repeating-tde: Output of ztf_bins.py'
  - path: findings/code/repeated-outbursts-hendrik/repeating-nucleus-2020xwf/analyze.py
    label: 'repeating-nucleus-2020xwf: Mean fluxes per period and infrared change (needs numpy)'
  - path: findings/code/repeated-outbursts-hendrik/repeating-nucleus-2020xwf/ztf_lightcurve.csv
    label: 'repeating-nucleus-2020xwf: ZTF light curve in g and r'
  - path: findings/code/repeated-outbursts-hendrik/repeating-nucleus-2020xwf/neowise.csv
    label: 'repeating-nucleus-2020xwf: NEOWISE flux per visit'
  - path: findings/code/repeated-outbursts-hendrik/double-outburst-2023nqt/analyze.py
    label: 'double-outburst-2023nqt: Mean fluxes and peak ratio (needs numpy)'
  - path: findings/code/repeated-outbursts-hendrik/double-outburst-2023nqt/lightcurve.csv
    label: 'double-outburst-2023nqt: ZTF light curve in g and r'
  repo: null
  data_inputs: ZTF light curves and images (IRSA), NEOWISE single exposures (IRSA on AWS), DESI DR1 spectrum. ZTF difference images from IRSA, ZTF alerts from ALeRCE, NEOWISE single exposures from IRSA. ZTF difference images from IRSA, ZTF alerts from ALeRCE.
credit:
  observed_by: ZTF, NEOWISE and DESI teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: ZTF; NEOWISE; DESI, ZTF, NEOWISE
  release: ZTF public light curves; NEOWISE 2014-2024; DESI DR1; IRSA public archives, ALeRCE alerts; IRSA public archive, ALeRCE alerts
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main and pull requests
  - Flaires dust-echo catalogue (Necker et al. 2025)
  - 'papers on repeating events: arXiv 2606.06578, 2601.12691, 2310.03782'
  - Rochester supernova lists 2018-2025
  - Fink broker
  - web search
  - Skydex main, by position
  - OpenAlex full text
  - arXiv
  result: 'J065257.8+564141.6: The galaxy is in the Flaires catalogue as a single dust echo, and ZTF issued automatic alerts (ZTF19abqyosy). No report that the flare repeats was found. TNS could not be reached. AT 2020xwf: The first outburst is reported as AT 2020xwf. No publication on it or on the later outbursts was found. TNS and SIMBAD could not be queried, so a later classification there is possible. AT 2023nqt: The first outburst is reported as AT 2023nqt. No publication on it or on the second outburst was found. TNS and SIMBAD could not be queried, so a later classification there is possible.'
reported_to: not yet
batch_count: 3
---

## Plain-language summary
Most outbursts in the sky happen once. These three came back. In one galaxy a black hole may be tearing gas from the same star every few years. In another the center flares at irregular intervals and is getting brighter again. The third may be a massive star that threw off gas and exploded five months later.

## Evidence

### J065257.8+564141.6
The nucleus of a galaxy at z = 0.1515 (RA 103.2409, Dec +56.6949) flared twice in much the same way, in mid-2019 and mid-2022, and returned to its quiet level in visible light in between. Each flare was followed by an infrared echo: 3.57 and 4.81 times the quiet flux at 4.6 µm, after five steady years. A weaker third brightening followed in 2024/25. The likely explanation is a repeating partial tidal disruption, in which a star on a long orbit loses part of its envelope at each approach. If the spacing of about 900 to 1050 days holds, the next flare falls roughly between mid-2027 and the end of 2027.

- **Two similar flares.** Both fade in just under 100 days and stay blue. ZTF sees nothing above the quiet level in between.
- **Two dust echoes.** NEOWISE was steady from 2014 to early 2019, then rose after both flares. Supernovae rarely produce infrared light this strong.
- **In the nucleus.** In difference images both flares lie within 0.12 arcsec of the centre (11 and 18 sigma).
- **A quiet galaxy.** The DESI spectrum, taken between the flares, shows no [O III].

### AT 2020xwf
AT 2020xwf, reported in late 2020, was the first of three outbursts of the same galaxy nucleus. ZTF shows a second one in December 2022 to January 2023 and a third in December 2023 to January 2024. After a quiet winter 2024/25 the nucleus has been brightening again since late 2025. NEOWISE shows a delayed infrared response of up to 65 percent. The spacing of about two, one and two years is not periodic.

- **Two bands.** All three outbursts and the new rise appear in both g and r.
- **Infrared.** NEOWISE measured nearly constant light from 2010 to early 2020 and a clear rise after the first outburst and again after the second. That fits dust heated by the outbursts.
- **Alerts.** The ZTF alert stream contains the first two outbursts, independently of our photometry. The third one and the new rise come from our own measurement of the difference images only.

![Legacy Survey color image, 25 arcsec wide, north up, east left. The host galaxy is at the center](findings/assets/repeated-outbursts-hendrik/repeating-nucleus-2020xwf-host.webp)

![ZTF median difference image, g and r combined, 2018 to 2020, before the first outburst, 41 arcsec wide](findings/assets/repeated-outbursts-hendrik/repeating-nucleus-2020xwf-quiet.webp)

![ZTF median difference image, g and r combined, late 2020, first outburst, 41 arcsec wide](findings/assets/repeated-outbursts-hendrik/repeating-nucleus-2020xwf-flare1.webp)

### AT 2023nqt
AT 2023nqt, reported in July 2023, was the first of two outbursts at the same position. It faded within six weeks, brightened slowly again from September and reached a much brighter second outburst by 17 December 2023, at an r-band absolute magnitude near -18.6. The two positions agree within 0.1 arcsec. This looks like activity of a massive star months before it exploded, but no spectrum confirms that.

- **Same position.** The median positions of both outbursts agree within 0.1 arcsec.
- **Never fully gone.** Between the outbursts the flux stayed well above the level before July, which argues against two unrelated stars.
- **Two bands.** The first outburst and the fading of the second are seen in g and r.

![Legacy Survey color image of the host galaxy, 21 arcsec wide, north up, east left](findings/assets/repeated-outbursts-hendrik/double-outburst-2023nqt-host.webp)

![ZTF r band difference image, April to July 2023, before the first outburst, 41 arcsec wide](findings/assets/repeated-outbursts-hendrik/double-outburst-2023nqt-before.webp)

![ZTF r band difference image, July 2023, first outburst, 41 arcsec wide](findings/assets/repeated-outbursts-hendrik/double-outburst-2023nqt-first.webp)

## Limits

### J065257.8+564141.6
- The third brightening is weak, and NEOWISE had ended by then.
- The rise of the first flare was not covered, so its start is uncertain.
- Weak broad Halpha (about 1800 km/s) in the DESI spectrum may point to a faintly active nucleus that flares by itself.
- No spectrum exists from any of the flares. Errors are statistical only.

### AT 2020xwf
- There is no spectrum. The redshift is photometric.
- The infrared color before 2020 (W1-W2 = 0.46 mag) leaves room for a weak active nucleus.
- Our last ZTF image is from early 2026. What happened since is not known to us.
- NEOWISE data end in 2024.

### AT 2023nqt
- There is no spectrum, so the type of the event is unknown.
- All data come from one telescope.
- There are no images between 3 November and 17 December 2023. The true maximum may lie there.
- The flux before July 2023 is slightly above zero, about 8 microjansky. That may be a residual of the galaxy core, 1.1 arcsec away.

## Confidence

### J065257.8+564141.6
Judgment calls, not computed probabilities.
- **Two separate flares in the nucleus:** very high.
- **The third brightening is real:** high.
- **The same star each time:** probable, not proven.
- **The forecast:** low.

### AT 2020xwf
Judgment calls, not computed probabilities.
- **Three separate outbursts of the same nucleus:** very high.
- **New rise since late 2025:** high.

### AT 2023nqt
Judgment calls, not computed probabilities.
- **Two outbursts at the same position:** very high.
- **Precursor of a supernova:** medium.

## What would help

### J065257.8+564141.6
- **Did it flare before 2014?** Older surveys may show it.
- **2027:** monitoring in g and r, and a spectrum as soon as it brightens.

### AT 2020xwf
- **Is the fourth outburst real and how bright did it get?** More recent images would settle it.
- **What does a spectrum show?** Broad lines or strong helium would separate the two explanations.

### AT 2023nqt
- **Did any telescope take a spectrum** in December 2023 or January 2024?
- **Is there infrared light today** from dust or surrounding gas?

## Reproduce
- `python3 findings/code/repeated-outbursts-hendrik/analyze.py` prints all measured numbers. They are also in `output.txt`.
