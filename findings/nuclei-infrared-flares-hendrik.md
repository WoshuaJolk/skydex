---
id: nuclei-infrared-flares-hendrik
name: Eight galaxy nuclei that were quiet for years and then flared 2.5 to 7 times in the infrared
batch_count: 8
short_description: Dust glowing around hidden outbursts at central black holes, among them NGC 34 and four that started in 2023 or later
claim: Eight galaxy nuclei were nearly constant at 4.6 micron in NEOWISE for years and then became 2.5 to 7 times brighter. 2MASX J21540810-6710282, SDSS J094043.59+371538.4, SDSS J233138.01+010457.5 and WISEA J001412.65+125736.4 rose after 2023 with no change from 1.0 to 1.6 micron. WISEA J174315.21-681609.5, CGCG 533-016 and WISEA J115021.04-334344.9 flared between 2017 and 2023, the last one also fivefold in visible light. NGC 34 has been rising since mid 2024. Warm dust heated by an outburst at the central black hole explains all of them best.
claim_type: new candidates
status: candidate
kind: nuclear-transient
uat:
- Tidal disruption
- Active galactic nuclei
- Time domain astronomy
- Infrared galaxies
- Transient sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/nuclei-infrared-flares-hendrik/hidden-nuclei-four-spring2026.webp
  cutouts:
  - src: findings/assets/nuclei-infrared-flares-hendrik/hidden-nuclei-four-spring2026.webp
    label: April and May 2026, same scale
  - src: findings/assets/nuclei-infrared-flares-hendrik/hidden-nuclei-four-apr2025.webp
    label: 2MASX J21540810-6710282 in SPHEREx, 4.2 to 4.95 micron, April 2025, 120 arcsec wide, north up, east left
  - src: findings/assets/nuclei-infrared-flares-hendrik/hidden-nuclei-four-fall2025.webp
    label: September to November 2025, same scale
  - src: findings/assets/nuclei-infrared-flares-hendrik/hidden-nuclei-four-field.webp
    label: 2MASX J21540810-6710282, Legacy Surveys color image, 32 arcsec wide, north up, east left
  - src: findings/assets/nuclei-infrared-flares-hendrik/infrared-echo-j1743-field.webp
    label: WISEA J174315.21-681609.5 in the Digitized Sky Survey, 80 arcsec wide, north up, east left
  - src: findings/assets/nuclei-infrared-flares-hendrik/nucleus-2017-a2.webp
    label: WISEA J115021.04-334344.9, NEOWISE, 2017 to 2019, during the flare
  - src: findings/assets/nuclei-infrared-flares-hendrik/ngc34-flare-field.webp
    label: NGC 34, Legacy Survey DR10 color image, 110 arcsec wide, north up, east left
  cutout_label: April and May 2026, same scale
  crosshair: false
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 328.5335
  dec_deg: -67.1743
  epoch_mjd: 61150.0
identifiers:
- 2MASX J21540810-6710282
- SDSS J094043.59+371538.4
- SDSS J233138.01+010457.5
- WISEA J001412.65+125736.4
- WISEA J174315.21-681609.5
- CGCG 533-016
- WISEA J115021.04-334344.9
- Gaia DR4 3465417658680534144
- NGC 34
- NGC 17
- Mrk 938
summary_rows:
- label: 2MASX J21540810-6710282
  value: 1.11 mJy before 2023, up to 7.42 mJy
  dim: z = 0.097 (GLADE); RA 328.5335, Dec -67.1743
- label: SDSS J094043.59+371538.4
  value: 0.24 mJy before 2023, up to 1.45 mJy
  dim: z = 0.0752 (SDSS); RA 145.1819, Dec 37.2605
- label: SDSS J233138.01+010457.5
  value: 0.27 mJy before 2023, up to 1.65 mJy
  dim: z = 0.0762 (SDSS); RA 352.9086, Dec 1.0825
- label: WISEA J001412.65+125736.4
  value: 0.24 mJy before 2023, up to 1.27 mJy
  dim: no redshift known to us; RA 3.5527, Dec 12.9601
- label: WISEA J174315.21-681609.5 (265.8133 -68.2693)
  value: 2.44 to 16.9 mJy at 4.6 micron
  dim: peak March 2022, 8.35 mJy in March 2024
- label: CGCG 533-016 (355.0956 +43.2534)
  value: 1.59 to 8.31 mJy at 4.6 micron
  dim: steps in 2018 and 2021, highest value December 2023
- label: Quiet scatter before
  value: 1.7%
  dim: 15 and 8 epochs
- label: Visible light
  value: G 20.49 to 18.71 in July 2017
  dim: Gaia DR4, constant from 2014 to early 2017
- label: Infrared
  value: 6.6 times at 3.4 micron, 7.3 times at 4.6 micron
  dim: NEOWISE, peak in 2018 and 2019
- label: Distance
  value: z about 0.136
  dim: two hydrogen lines in low-resolution Gaia spectra, not confirmed by a proper spectrum
- label: 2013 to 2023
  value: 28.6 mJy
  dim: NEOWISE 4.6 micron, constant
- label: June 2024
  value: 40 mJy
  dim: NEOWISE 4.6 micron
viewer_data:
  export_pill: 4 nuclei · infrared flux
  plot:
    mode: timeseries
    x_label: Year
    y_label: Brightness near 4.6 micron (quiet level = 1)
    series:
    - label: 2MASX J21540810-6710282
      color: '#b8862b'
      style: points
      points:
      - - 2014.31
        - 0.982
      - - 2014.8
        - 1.0
      - - 2015.3
        - 0.946
      - - 2015.79
        - 1.0
      - - 2016.3
        - 1.009
      - - 2016.77
        - 1.0
      - - 2017.3
        - 0.973
      - - 2017.76
        - 0.937
      - - 2018.3
        - 0.919
      - - 2018.75
        - 0.964
      - - 2019.3
        - 1.0
      - - 2019.75
        - 1.0
      - - 2020.3
        - 1.072
      - - 2020.75
        - 1.072
      - - 2021.3
        - 1.081
      - - 2021.75
        - 1.09
      - - 2022.3
        - 1.036
      - - 2022.75
        - 0.982
      - - 2023.3
        - 1.009
      - - 2023.75
        - 1.018
      - - 2024.3
        - 1.676
      - - 2025.32
        - 2.15
      - - 2025.76
        - 4.52
      - - 2026.28
        - 6.68
    - label: SDSS J094043.59+371538.4
      color: '#c2513f'
      style: points
      points:
      - - 2014.33
        - 0.875
      - - 2014.86
        - 1.0
      - - 2015.32
        - 1.0
      - - 2015.85
        - 0.875
      - - 2016.3
        - 0.917
      - - 2016.85
        - 1.0
      - - 2017.29
        - 1.0
      - - 2017.85
        - 1.042
      - - 2018.28
        - 0.958
      - - 2018.85
        - 1.042
      - - 2019.28
        - 1.0
      - - 2019.85
        - 0.958
      - - 2020.28
        - 0.833
      - - 2020.85
        - 0.917
      - - 2021.28
        - 1.0
      - - 2021.85
        - 1.042
      - - 2022.28
        - 1.125
      - - 2022.85
        - 0.958
      - - 2023.28
        - 0.917
      - - 2023.85
        - 1.5
      - - 2024.28
        - 2.958
      - - 2025.35
        - 4.18
      - - 2025.84
        - 5.81
      - - 2026.32
        - 6.05
    - label: SDSS J233138.01+010457.5
      color: '#4f7f5f'
      style: points
      points:
      - - 2014.46
        - 1.037
      - - 2014.95
        - 0.926
      - - 2015.45
        - 1.0
      - - 2015.93
        - 1.259
      - - 2016.45
        - 1.185
      - - 2016.92
        - 0.963
      - - 2017.45
        - 1.0
      - - 2017.91
        - 1.259
      - - 2018.45
        - 0.926
      - - 2018.9
        - 1.0
      - - 2019.45
        - 1.0
      - - 2019.9
        - 0.963
      - - 2020.45
        - 1.185
      - - 2020.9
        - 1.222
      - - 2021.45
        - 1.074
      - - 2021.9
        - 0.963
      - - 2022.45
        - 0.889
      - - 2022.9
        - 0.963
      - - 2023.46
        - 1.074
      - - 2023.9
        - 1.185
      - - 2024.45
        - 1.037
      - - 2025.45
        - 3.22
      - - 2025.93
        - 6.11
    - label: WISEA J001412.65+125736.4
      color: '#7a5a9a'
      style: points
      points:
      - - 2013.99
        - 1.125
      - - 2014.5
        - 1.0
      - - 2014.99
        - 1.042
      - - 2015.49
        - 1.083
      - - 2015.98
        - 1.083
      - - 2016.5
        - 0.917
      - - 2016.96
        - 0.792
      - - 2017.49
        - 1.0
      - - 2017.95
        - 0.958
      - - 2018.49
        - 1.125
      - - 2018.93
        - 1.042
      - - 2019.5
        - 0.958
      - - 2019.94
        - 1.208
      - - 2020.49
        - 0.958
      - - 2020.94
        - 0.958
      - - 2021.49
        - 1.208
      - - 2021.93
        - 0.833
      - - 2022.5
        - 1.167
      - - 2022.94
        - 0.792
      - - 2023.49
        - 1.375
      - - 2023.94
        - 1.583
      - - 2024.49
        - 2.75
      - - 2025.5
        - 4.93
      - - 2025.97
        - 5.3
    - label: WISEA J174315.21-681609.5
      color: '#8a8a3a'
      style: points
      points:
      - - 2014.22
        - 1.016
      - - 2014.71
        - 0.988
      - - 2015.21
        - 1.016
      - - 2015.7
        - 0.984
      - - 2016.21
        - 1.008
      - - 2016.68
        - 0.996
      - - 2017.21
        - 0.996
      - - 2017.67
        - 0.996
      - - 2018.21
        - 1.0
      - - 2018.66
        - 1.0
      - - 2019.21
        - 0.988
      - - 2019.66
        - 1.02
      - - 2020.21
        - 1.02
      - - 2020.66
        - 0.955
      - - 2021.21
        - 1.016
      - - 2021.66
        - 5.607
      - - 2022.21
        - 6.918
      - - 2022.66
        - 6.254
      - - 2023.21
        - 5.225
      - - 2023.66
        - 4.311
      - - 2024.21
        - 3.422
    - label: CGCG 533-016
      color: '#a0603a'
      style: points
      points:
      - - 2014.01
        - 1.013
      - - 2014.52
        - 1.0
      - - 2015.01
        - 1.031
      - - 2015.52
        - 0.987
      - - 2016.0
        - 1.025
      - - 2016.52
        - 1.0
      - - 2016.98
        - 1.0
      - - 2017.52
        - 0.981
      - - 2017.97
        - 1.239
      - - 2018.52
        - 1.78
      - - 2018.96
        - 2.05
      - - 2019.52
        - 1.943
      - - 2019.96
        - 1.849
      - - 2020.51
        - 1.969
      - - 2020.96
        - 1.969
      - - 2021.52
        - 2.396
      - - 2021.96
        - 3.73
      - - 2022.52
        - 3.409
      - - 2022.96
        - 3.836
      - - 2023.52
        - 4.679
      - - 2023.96
        - 5.226
      - - 2024.52
        - 4.189
    - label: WISEA J115021.04-334344.9
      color: '#5f7f8f'
      style: points
      points:
      - - 2014.014
        - 0.888
      - - 2014.496
        - 1.186
      - - 2015.012
        - 1.023
      - - 2015.488
        - 0.892
      - - 2016.009
        - 0.993
      - - 2016.47
        - 1.037
      - - 2017.008
        - 1.029
      - - 2017.456
        - 2.424
      - - 2018.006
        - 6.647
      - - 2018.443
        - 7.135
      - - 2019.009
        - 7.513
      - - 2020.006
        - 5.503
      - - 2021.006
        - 3.899
      - - 2021.442
        - 3.596
      - - 2022.009
        - 2.688
      - - 2022.447
        - 2.37
      - - 2023.005
        - 1.995
      - - 2023.443
        - 1.639
      - - 2024.009
        - 1.491
    - label: NGC 34
      style: points
      points:
      - - 2013.959
        - 1.026
      - - 2014.473
        - 1.015
      - - 2014.959
        - 1.016
      - - 2015.464
        - 1.012
      - - 2015.942
        - 1.019
      - - 2016.462
        - 1.012
      - - 2016.925
        - 1.008
      - - 2017.464
        - 1.002
      - - 2017.921
        - 1.009
      - - 2018.464
        - 0.984
      - - 2018.908
        - 1.004
      - - 2019.461
        - 0.982
      - - 2019.907
        - 0.992
      - - 2020.466
        - 0.97
      - - 2020.91
        - 0.995
      - - 2021.463
        - 0.963
      - - 2021.907
        - 1.0
      - - 2022.462
        - 0.977
      - - 2022.905
        - 1.001
      - - 2023.465
        - 1.01
      - - 2023.91
        - 1.007
      - - 2024.462
        - 1.402
      - - 2025.486
        - 2.343
      - - 2025.941
        - 2.552
      color: '#b05a80'
reproduce:
  command: python3 findings/code/nuclei-infrared-flares-hendrik/analyze.py
  files:
  - path: findings/code/nuclei-infrared-flares-hendrik/analyze.py
    label: Runs all parts
  - path: findings/code/nuclei-infrared-flares-hendrik/output.txt
    label: All measured numbers
  - path: findings/code/nuclei-infrared-flares-hendrik/README.md
    label: What each folder contains
  - path: findings/code/nuclei-infrared-flares-hendrik/hidden-nuclei-four/analyze.py
    label: 'hidden-nuclei-four: Size and course of the flares (needs numpy)'
  - path: findings/code/nuclei-infrared-flares-hendrik/hidden-nuclei-four/objects.csv
    label: 'hidden-nuclei-four: Positions of galaxies and controls'
  - path: findings/code/nuclei-infrared-flares-hendrik/hidden-nuclei-four/neowise.csv
    label: 'hidden-nuclei-four: NEOWISE single exposures'
  - path: findings/code/nuclei-infrared-flares-hendrik/hidden-nuclei-four/spherex_photometry.csv
    label: 'hidden-nuclei-four: SPHEREx fluxes per image'
  - path: findings/code/nuclei-infrared-flares-hendrik/infrared-echo-j1743/analyze.py
    label: 'infrared-echo-j1743: Flare factors and temperatures (standard library only)'
  - path: findings/code/nuclei-infrared-flares-hendrik/infrared-echo-j1743/neowise.csv
    label: 'infrared-echo-j1743: NEOWISE epochs'
  - path: findings/code/nuclei-infrared-flares-hendrik/infrared-echo-j1743/spherex.csv
    label: 'infrared-echo-j1743: SPHEREx visits'
  - path: findings/code/nuclei-infrared-flares-hendrik/nucleus-2017/analyze.py
    label: 'nucleus-2017: Brightness relative to the quiet level (standard library only)'
  - path: findings/code/nuclei-infrared-flares-hendrik/nucleus-2017/gaia.csv
    label: 'nucleus-2017: Gaia DR4 epoch photometry'
  - path: findings/code/nuclei-infrared-flares-hendrik/nucleus-2017/neowise.csv
    label: 'nucleus-2017: NEOWISE single exposures'
  - path: findings/code/nuclei-infrared-flares-hendrik/ngc34-flare/analyze.py
    label: 'ngc34-flare: Brightening and added luminosity (needs numpy)'
  - path: findings/code/nuclei-infrared-flares-hendrik/ngc34-flare/neowise.csv
    label: 'ngc34-flare: NEOWISE single exposures'
  - path: findings/code/nuclei-infrared-flares-hendrik/ngc34-flare/spherex_photometry.csv
    label: 'ngc34-flare: SPHEREx fluxes per image'
  repo: null
  data_inputs: NEOWISE single exposures and SPHEREx DR1 level 2 images from IRSA; redshifts from SDSS and GLADE. NEOWISE single exposure catalog and SPHEREx cutouts from IRSA. Gaia DR4 epoch photometry from the public LSDB mirror, NEOWISE single exposures from IRSA, unWISE images from the Legacy Surveys viewer. NEOWISE single exposures and SPHEREx DR1 level 2 images from IRSA.
credit:
  observed_by: SPHEREx, NEOWISE
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by comparing SPHEREx with NEOWISE over the whole sky
data:
  survey: SPHEREx, NEOWISE, Gaia
  release: SPHEREx DR1; NEOWISE-R 2014 to 2024; NEOWISE 2024 release, SPHEREx quick release; Gaia DR4 epoch photometry, NEOWISE single exposures; SPHEREx DR1; NEOWISE-R 2013 to 2024
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main, by position
  - OpenAlex, by name
  - ALeRCE for ZTF and Rubin alerts, within 3 arcsec
  - Flaires catalog of infrared flares (Necker et al. 2025)
  - Infrared tidal disruption list of Masterson et al. 2024
  - NED
  - Milliquas
  - OpenAlex
  - ZTF via ALeRCE
  - HEASARC observation logs of Swift, XMM-Newton, Chandra and NuSTAR
  - Transient Name Server (mirror copy)
  - Gaia alerts
  - Infrared flare catalogs MIRONG and Flaires
  - AAVSO VSX (mirror copy, not up to date)
  - OpenAlex and Zenodo
  - web search
  - HEASARC observation logs of Swift, XMM-Newton, Chandra, NuSTAR and NICER
  - Skydex main, by position and name
  - ALeRCE (ZTF alerts), by position
  - OpenAlex, papers since 2025 by name
  result: 'Four quiet galaxy nuclei with steep infrared flares and hardly any change below 1.6 micron: No report of these flares found. No ZTF alerts for the three galaxies in its footprint and no Rubin alerts. TNS, SIMBAD and NED could not be queried. Two nearby galaxy nuclei with large infrared flares, 7 and 5 times brighter at 4.6 micron: Neither flare is listed, and no satellite of the HEASARC archives was pointed at the galaxies. SIMBAD lists CGCG 533-016 as a normal galaxy. TNS could not be queried. WISEA J115021.04-334344.9: No report of the flare found. SIMBAD and NED could not be queried. NGC 34: No report of this flare found. ZTF has three alerts since 2018 and none after November 2023. TNS, SIMBAD and ATel could not be queried directly.'
reported_to: not yet
---

## Plain-language summary
The centers of these eight galaxies did nothing special for years. Then their infrared light rose steeply. The black hole in the middle most likely swallowed a star or suddenly got a lot of gas, and the flash heated the dust around it. In most of them the dust hides the flash itself, so nobody noticed.

## Evidence

### Four quiet galaxy nuclei with steep infrared flares and hardly any change below 1.6 micron
The nuclei of 2MASX J21540810-6710282, SDSS J094043.59+371538.4, SDSS J233138.01+010457.5 and WISEA J001412.65+125736.4 were flat at 4.6 micron in NEOWISE until 2023 or later and then rose to 5 to 7 times their earlier flux by 2025 and 2026 in SPHEREx. Between the SPHEREx visits the flux from 1.0 to 1.6 micron stayed the same. This points to hot dust around an outburst that is mostly hidden from view, such as a tidal disruption event or a black hole switching on.

- **Smooth rises after a flat decade.** Three of the four already rise in the last NEOWISE visits of 2023 and 2024, SPHEREx continues the rise.
- **Only long wavelengths change.** From 1.0 to 1.6 micron the visits agree, so calibration errors are unlikely.
- **No optical flare seen.** ZTF sent no alerts for the three galaxies it can see.
- **Quiet before.** SDSS lists SDSS J094043.59+371538.4 and SDSS J233138.01+010457.5 as plain galaxies without a subclass for activity.

### Two nearby galaxy nuclei with large infrared flares, 7 and 5 times brighter at 4.6 micron
Two quiet nuclei in nearby galaxies flared in NEOWISE data. WISEA J174315.21-681609.5 (z = 0.0408) rose 6.9 times at 4.6 micron in 2021 and 2022 and fades smoothly since. Its extra light cooled steadily, as expected for the dust echo of a tidal disruption event. CGCG 533-016 (z = 0.050) rose in two steps, in 2018 and 2021, to 5.2 times by late 2023. That could also be a black hole that is waking up.

- **Quiet before.** 15 and 8 epochs before the flares agree within about 2%.
- **Smooth flare.** WISEA J174315.21-681609.5 shows a fast rise, one peak and a steady decline in both bands.
- **Cooling.** Its extra light turns redder with time. The color temperature fell from about 960 to 710 K.
- **Nuclear position.** For WISEA J174315.21-681609.5, the added light in unWISE images lies within 0.3 arcsec of the nucleus.
- **Still elevated.** SPHEREx measured twice the quiet level near 4.6 micron in 2025 and early 2026.

![WISEA J174315.21-681609.5 in the Digitized Sky Survey, 80 arcsec wide, north up, east left](findings/assets/nuclei-infrared-flares-hendrik/infrared-echo-j1743-field.webp)

### WISEA J115021.04-334344.9
The nucleus of the compact galaxy WISEA J115021.04-334344.9 was constant in Gaia until early 2017, rose to five times its light by July 2017 and faded smoothly for more than two years. The infrared followed, reached seven times the quiet level at 4.6 micron in 2018 and 2019, and was almost back to normal by 2024. No earlier report was found. This is most likely an outburst at the central black hole, such as a torn star or a sudden feeding episode.

- **Two space telescopes** see the outburst independently.
- **Position.** The extra light sits in the center of the galaxy to within about 2 milliarcseconds, from Gaia single positions. This was measured in a separate analysis and is not part of the script.
- **Hydrogen.** Low-resolution Gaia spectra of the extra light show a strong line at 746 nm and a weaker one near 550 nm. Read as H alpha and H beta, both give z of about 0.136.
- **Too bright in the infrared for a supernova.** At that distance the 4.6 micron peak is near absolute magnitude -26 (Vega).

![NEOWISE, 2017 to 2019, during the flare](findings/assets/nuclei-infrared-flares-hendrik/nucleus-2017-a2.webp)

![WISE 3.4 and 4.6 micron, until 2016, 110 arcsec wide](findings/assets/nuclei-infrared-flares-hendrik/nucleus-2017-a1.webp)

### NGC 34
The nucleus of the merger galaxy NGC 34 (Mrk 938, z = 0.0196) stayed constant at 4.6 micron from 2013 to 2023. In June 2024 all 13 NEOWISE exposures show it 40 percent brighter, and SPHEREx measured about 2.5 times the old flux in December 2025. The added light at 4.6 micron alone reaches about 2e43 erg/s, more than expected from a single supernova. A tidal disruption event or renewed accretion behind dust could explain it.

- **Ten quiet years.** The half-year medians from 2013 to 2023 scatter by less than 2 percent.
- **Two telescopes.** NEOWISE shows the start, SPHEREx the bright phase in two visits half a year apart.
- **Same method, same aperture in 2024.** The step of 40 percent in June 2024 is measured with NEOWISE alone and does not depend on SPHEREx.

![Legacy Survey DR10 color image, 110 arcsec wide, north up, east left](findings/assets/nuclei-infrared-flares-hendrik/ngc34-flare-field.webp)

![NEOWISE 4.6 micron, mid 2022](findings/assets/nuclei-infrared-flares-hendrik/ngc34-flare-n2022.webp)

## Limits

### Four quiet galaxy nuclei with steep infrared flares and hardly any change below 1.6 micron
- SPHEREx has pixels of 6 arcsec, so a position in the nucleus is likely but not proven.
- SDSS J233138.01+010457.5 has no suitable control star. Its own constant flux at short wavelengths serves instead.
- The first SPHEREx visits of 2MASX J21540810-6710282 and SDSS J094043.59+371538.4 rest on only 4 and 3 images.
- WISEA J001412.65+125736.4 has no redshift known to us.
- NEOWISE at 4.6 micron and SPHEREx from 4.3 to 4.9 micron are not identical bands.

### Two nearby galaxy nuclei with large infrared flares, 7 and 5 times brighter at 4.6 micron
- We know of no spectrum of either nucleus from the time of the flare. A sudden start of ordinary activity remains possible, most of all for CGCG 533-016.
- NEOWISE and SPHEREx use different apertures, so their values are only roughly comparable for these extended galaxies.
- The full list of transients (TNS) could not be queried.

### WISEA J115021.04-334344.9
- The redshift needs a proper spectrum. Gaia's spectra are very coarse.
- The peak falls between two Gaia visits, so the true maximum may have been higher.
- We cannot tell a torn star from a nucleus that switched on for another reason.

### NGC 34
- SPHEREx pixels are 6 arcsec wide. Light from the inner galaxy adds to the SPHEREx values, so the factor of 2.5 is uncertain. The host does not explain it all: at 4.6 micron the old total was only 29 mJy.
- There are no data between June 2024 and mid 2025.
- There is no new spectrum, X-ray or radio measurement.
- The nucleus was already known as an obscured active nucleus with strong star formation. The flare may be a strong variation of it.

## Confidence

### Four quiet galaxy nuclei with steep infrared flares and hardly any change below 1.6 micron
Judgment calls, not computed probabilities.
- **Real infrared flares:** very high.
- **Outbursts near the central black hole:** high.
- **Torn star rather than a longer active phase:** open.

### Two nearby galaxy nuclei with large infrared flares, 7 and 5 times brighter at 4.6 micron
- **The flares are real:** very high.
- **Dust echo of a torn star:** likely for WISEA J174315.21-681609.5, possible for CGCG 533-016.

### WISEA J115021.04-334344.9
- **Outburst in the nucleus:** very high.
- **Caused by the central black hole:** high.
- **Torn star:** open.

### NGC 34
Judgment calls, not computed probabilities.
- **A real brightening since mid 2024:** very high.
- **Powered by the black hole:** high.
- **A torn star:** possible.

## What would help

### Four quiet galaxy nuclei with steep infrared flares and hardly any change below 1.6 micron
- **What happened in the centers?** Optical and infrared spectra could show new emission lines, X-ray or radio data hidden activity.
- **When is the peak?** 2MASX J21540810-6710282 was still rising in spring 2026.

### Two nearby galaxy nuclei with large infrared flares, 7 and 5 times brighter at 4.6 micron
Optical spectra with a search for iron coronal lines, and an X-ray observation of both nuclei.

### WISEA J115021.04-334344.9
A spectrum of the galaxy, and visible light curves from ASAS-SN or ATLAS for mid 2017.

### NGC 34
- **Is it still rising?** Any new image near 4 micron would tell.
- **What started it?** X-ray and radio observations, and an infrared spectrum with coronal lines, could separate a torn star from renewed accretion.

## Reproduce
- `python3 findings/code/nuclei-infrared-flares-hendrik/analyze.py` prints all measured numbers. They are also in `output.txt`.
