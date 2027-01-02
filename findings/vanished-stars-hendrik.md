---
id: vanished-stars-hendrik
name: 'Seven stars that vanished or faded by 3 mag or more (lead: a yellow supergiant in NGC 1637)'
batch_count: 7
short_description: A giant star in NGC 1637 that disappeared, plus six Milky Way stars that faded away, one of which came back
claim: 'Candidates from comparisons of archival images. Lead: a yellow supergiant candidate in NGC 1637 (RA 70.37316, Dec -2.86060), seen in 1994 and from February 2001 to September 2002 at V about 23 AB, was gone by February 2010 and in 2024 only a faint source with about 10% of the earlier luminosity is left (at most about 40% if dust of 100 to 400 K is included). Five Milky Way stars faded by about 3 to 5.6 mag in Ks between 1999/2010 and 2015-2022, and a sixth, near the cloud G0.253+0.016, stayed at least 3 mag fainter from 2010 to 2016 and was back to Ks 12.1 in 2022. No supernova was seen at any of them. A failed supernova is possible for the lead but not shown; dust is the likelier cause for the Milky Way stars.'
claim_type: new discovery
status: candidate
kind: vanished-or-obscured-stars
uat:
- Massive stars
- Red giant stars
- Circumstellar dust
- Variable stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-24'
viewer: data-plot
images:
  cutout: findings/assets/vanished-stars-hendrik/ngc1637_2001.webp
  cutouts:
  - src: findings/assets/vanished-stars-hendrik/ngc1637_2001.webp
    label: NGC 1637, HST/WFPC2 2001, 6 arcsec wide (N up, E left)
  - src: findings/assets/vanished-stars-hendrik/ngc1637_2024.webp
    label: NGC 1637, HST/WFC3 August 2024, 6 arcsec wide (N up, E left)
  cutout_label: NGC 1637, HST/WFPC2 2001, 6 arcsec wide (N up, E left)
  crosshair: true
  fov_arcsec: 6
  survey: auto
coords:
  ra_deg: 70.37316
  dec_deg: -2.8606
  epoch_mjd: null
identifiers:
- VIRAC2 13890488010919
- VIRAC2 13394913007565
- VIRAC2 13247465013744
- VIRAC2 16109210004177
- VIRAC2 13509592007932
summary_rows:
- label: 'lead: NGC 1637 star'
  value: V 22.9 AB (Nov 2001) to F555W > 25.8 (Aug 2024)
  dim: last seen V 23.5 (13 Sep 2002) and J 22.2 (19 Dec 2004); absent 10 Feb 2010 (V > 24.25)
- label: 'lead: luminosity'
  value: about 1.0-1.3e5 Lsun before, 1.0-1.3e4 now
  dim: at 11.7 Mpc; up to about 40% of the old value if dust of 100 to 400 K below the F2100W limit is allowed; dust below 80 K is not limited
- label: 263.65298 -32.73967
  value: Ks 14.03 (2010) to > 17.7 (2018, 2022)
  dim: steady fade 2010-2014; also gone in J and H
- label: 267.31703 -27.56164
  value: Ks 14.59 (2010) to > 17.5 (2018)
  dim: K 14.37 in 2007
- label: 267.99279 -26.02088
  value: Ks 14.75 until 2014, 17.67 ± 0.24 in 2022
  dim: K 14.54 in 2007
- label: 205.31931 -63.33741
  value: Ks 14.81 (2010) to 18.34 ± 0.31 (2019)
  dim: colour unchanged (J-Ks 2.00 and 2.04)
- label: 135.01619 -46.57529
  value: Ks 11.47 (1999) to 17.06 (2019)
  dim: mid-infrared minimum early 2016, recovering until 2022
- label: 266.55500 -28.71385
  value: K 12.2 (2000), ~16.5-17 (2010-2016), 12.09 (2022)
  dim: returned; beside the cloud G0.253+0.016 ("Brick")
- label: not done
  value: no spectra
  dim: ''
viewer_data:
  export_pill: '7 vanished or faded stars · lead: NGC 1637 supergiant'
  plot:
    mode: timeseries
    x_label: Year
    y_label: mag relative to bright state (larger = fainter)
    invert_y: true
    legend_pos: bottom-left
    series:
    - label: NGC 1637 star, V/F555W
      color: '#c8432b'
      style: points
      points:
      - - 2001.131
        - 0.15
        - 0.11
      - - 2001.668
        - 0.32
        - 0.07
      - - 2001.69
        - 0.25
        - 0.07
      - - 2001.717
        - 0.14
        - 0.07
      - - 2001.734
        - 0.06
        - 0.07
      - - 2001.742
        - 0.09
        - 0.07
      - - 2001.753
        - 0.07
        - 0.07
      - - 2001.778
        - 0.04
        - 0.07
      - - 2001.794
        - 0.09
        - 0.07
      - - 2001.81
        - 0.07
        - 0.07
      - - 2001.83
        - 0.04
        - 0.07
      - - 2001.884
        - 0.0
        - 0.06
      - - 2002.033
        - 0.25
        - 0.16
      - - 2002.126
        - 0.35
        - 0.08
      - - 2002.698
        - 0.6
        - 0.22
    - label: 263.653 -32.740, Ks
      color: '#2b6cc8'
      style: points
      points:
      - - 2010.4
        - 0.0
        - 0.03
      - - 2010.6
        - 0.03
        - 0.02
      - - 2011.6
        - 0.17
        - 0.02
      - - 2011.7
        - 0.22
        - 0.02
      - - 2012.2
        - 0.49
        - 0.02
      - - 2012.4
        - 0.51
        - 0.03
      - - 2012.5
        - 0.52
        - 0.03
      - - 2012.6
        - 0.64
        - 0.02
      - - 2012.8
        - 0.76
        - 0.03
      - - 2013.5
        - 1.75
        - 0.07
      - - 2013.6
        - 1.73
        - 0.05
      - - 2013.7
        - 1.7
        - 0.04
      - - 2013.8
        - 1.78
        - 0.07
      - - 2014.2
        - 2.25
        - 0.09
      - - 2014.4
        - 2.34
        - 0.05
      - - 2014.5
        - 2.59
        - 0.11
      - - 2014.6
        - 2.71
        - 0.13
    - label: 267.317 -27.562, K/Ks
      color: '#2f8f5b'
      style: points
      points:
      - - 2007.33
        - 0.0
      - - 2010.62
        - 0.22
        - 0.04
      - - 2011.65
        - 0.5
        - 0.05
      - - 2012.2
        - 0.72
        - 0.06
      - - 2012.61
        - 1.1
        - 0.09
      - - 2013.23
        - 1.55
        - 0.05
      - - 2013.51
        - 1.71
        - 0.06
      - - 2013.78
        - 2.01
        - 0.16
      - - 2014.58
        - 2.83
        - 0.18
      - - 2014.76
        - 2.74
        - 0.27
    - label: 267.993 -26.021, K/Ks
      color: '#b7791f'
      style: points
      points:
      - - 2007.34
        - 0.0
      - - 2010.27
        - 0.19
        - 0.05
      - - 2011.63
        - 0.2
        - 0.04
      - - 2012.07
        - 0.21
        - 0.04
      - - 2012.58
        - 0.15
        - 0.05
      - - 2013.21
        - 0.19
        - 0.04
      - - 2013.66
        - 0.24
        - 0.04
      - - 2013.78
        - 0.27
        - 0.04
      - - 2014.48
        - 0.27
        - 0.04
      - - 2014.77
        - 0.35
        - 0.05
      - - 2015.68
        - 0.43
        - 0.04
      - - 2016.6
        - 0.68
        - 0.05
      - - 2018.54
        - 2.49
        - 0.32
      - - 2019.22
        - 2.18
        - 0.23
      - - 2019.63
        - 2.12
        - 0.35
      - - 2022.48
        - 3.13
        - 0.24
    - label: 205.319 -63.337, Ks
      color: '#7a4bb5'
      style: points
      points:
      - - 2010.18
        - 0.0
        - 0.03
      - - 2011.56
        - 0.28
        - 0.04
      - - 2012.2
        - 0.56
        - 0.05
      - - 2012.36
        - 0.6
        - 0.04
      - - 2013.21
        - 0.94
        - 0.1
      - - 2013.39
        - 1.0
        - 0.07
      - - 2014.41
        - 1.37
        - 0.07
      - - 2015.31
        - 1.87
        - 0.13
      - - 2016.58
        - 2.82
        - 0.28
      - - 2019.51
        - 3.53
        - 0.31
    - label: 135.016 -46.575, Ks
      color: '#0f8a8a'
      style: points
      points:
      - - 1999.2
        - 0.0
      - - 2019.23
        - 5.59
        - 0.1
    - label: 266.555 -28.714 (returned), K/Ks
      color: '#c2417a'
      style: points
      points:
      - - 2000.77
        - 0.0
      - - 2006.54
        - 0.73
      - - 2013.23
        - 4.33
        - 0.12
      - - 2013.51
        - 4.17
        - 0.11
      - - 2013.78
        - 4.32
        - 0.25
      - - 2014.54
        - 4.27
        - 0.14
      - - 2015.59
        - 4.9
        - 0.17
      - - 2017.49
        - 2.72
        - 0.06
      - - 2018.24
        - 1.69
        - 0.06
      - - 2018.64
        - 1.03
        - 0.04
      - - 2019.67
        - 0.49
        - 0.03
      - - 2022.42
        - -0.11
        - 0.03
    - label: NGC 1637 star, V/F555W 3-sigma limits (star fainter)
      color: '#555555'
      style: points
      points:
      - - 2010.11
        - 1.35
      - - 2024.589
        - 2.94
reproduce:
  command: python3 findings/code/vanished-stars-hendrik/analyze.py
  files:
  - path: findings/code/vanished-stars-hendrik/analyze.py
    label: Per-object summary of all measurements
  - path: findings/code/vanished-stars-hendrik/photometry.csv
    label: All measurements used, with limits and sources
  - path: findings/code/vanished-stars-hendrik/catalog.csv
    label: Machine-readable list of the objects
  - path: findings/code/vanished-stars-hendrik/README.md
    label: Column meanings and origin of each number
  repo: null
  data_inputs: MAST HST 5446, 9042, 9155, 17502 and JWST NIRCam/MIRI 2024 images of NGC 1637; ESO archive FORS, EFOSC2, WFI, VVV/VVVX tiles and raw VISTA frames of 2022; Gemini/NIRI 2004-12-19; VIRAC2, UKIDSS, 2MASS, DENIS, NEOWISE catalogues.
credit:
  observed_by: HST, JWST, ESO VLT/NTT/WFI/VISTA, Gemini, Pan-STARRS, DECam, UKIDSS, 2MASS, DENIS, NEOWISE teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: HST/JWST archives (MAST); ESO VVV/VVVX (VIRAC2); 2MASS; UKIDSS; NEOWISE
  release: public archive products as of 24 December 2026
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-25'
  sources:
  - Skydex main and all pull-request heads (positions and names)
  - SIMBAD (mirror)
  - NED (all seven)
  - VSX, VIVACE, SPICY, OGLE and Gaia alerts (Milky Way stars)
  - Lucas et al. 2024, Guo et al. 2024 and Contreras Pena et al. 2017/2024 lists
  result: None of the seven events was found. For the NGC 1637 star the nearest NED source is the X-ray source 2CXO J044129.3-025139 at 2.5 arcsec. SIMBAD lists [FPF2021] 78 8 1 about 3 arcsec from the star at 266.55500 -28.71385, without a report of the dimming. In NGC 1637, SN 1999em (37 arcsec) and SN 2025pht (about 19 arcsec) are different objects. Similar but separate dimming stars near the Galactic Centre are on Skydex (two-galactic-centre-stars-dimmed-and-returning). TNS was checked on 2026-12-30 through its public daily copy; only SN 2025pht is listed nearby, 20 arcsec away. For the star in NGC 253, a detailed study by Varun Mathur (Zenodo 25774646, December 2026) confirms that it vanished and notes earlier catalog entries of the star.
reported_to: not yet
---

## Evidence
- **NGC 1637 star.** It is present in both 1994 HST exposures, in ten F555W and seven F814W HST visits of August-October 2001, and in four VLT nights from February 2001 to February 2002. That is at least eight years of brightness, not a short outburst. A second, separate HST-against-JWST search found the same star with nearly the same magnitudes.
- **Its absence is not a depth effect.** Artificial stars of the old brightness are all recovered in the 2024 HST images. No other star nearby has a motion that could explain the change.
- **Milky Way stars.** Each fade is followed over several seasons with local-background photometry, and neighbouring stars stay constant. For the stars at 263.65, 267.32, 267.99 and 266.56 deg, 2022 raw VISTA frames were reduced separately.
- **Known-object control.** The searches recovered the known fader in NGC 3621, more than 45 variables from Lucas et al. (2024) and several novae without prior input.
- **Null control.** In time-reversed searches, appearing sources are as common as vanishing ones or more so. The searches therefore show no statistical excess, and every star rests on its own light curve.

## Measured
| Star | RA, Dec (ICRS) | Bright | Faint |
|---|---|---|---|
| NGC 1637 | 70.37316 -2.86060 | V 22.90, I 22.38 AB (2001-11-20) | V > 24.25 (2010-02-10); F814W 25.68 ± 0.29, F555W > 25.84 AB (2024-08-03) |
| VIRAC2 13890488010919 | 263.65298 -32.73967 | Ks 14.03 (2010.4) | Ks 16.74 (2014.6), > 17.7 (2018.6 and 2022.5); H > 18.56, J > 20.8 (2018.6) |
| VIRAC2 13394913007565 | 267.31703 -27.56164 | K 14.37 (2007), Ks 14.59 (2010) | Ks 17.2 ± 0.18 (2014.6), > 17.5 (2018.6), > 17.3 (2022) |
| VIRAC2 13247465013744 | 267.99279 -26.02088 | Ks 14.7-14.8 (2010-2014) | Ks 17.03 ± 0.32 (2018.5), 17.67 ± 0.24 (2022.5) |
| VIRAC2 16109210004177 | 205.31931 -63.33741 | Ks 14.81 (2010.2) | Ks 18.34 ± 0.31 (2019.5) |
| star in Vela | 135.01619 -46.57529 | Ks 11.47 (2MASS 1999), 11.55 (DENIS) | Ks 17.06 ± 0.10 (2019.2); H > 19.05, J > 20.57 (2018) |
| VIRAC2 13509592007932 | 266.55500 -28.71385 | K 12.2 (2000), 12.93 (2006), Ks 12.09 (2022.4) | Ks 17.10 ± 0.17 (2015.6) |

- NGC 1637 magnitudes are AB, all others Vega.
- **NGC 1637, late infrared (JWST 2024):** F444W 23.51, F770W 22.7 ± 0.3, F2100W > 21.1 AB. Fluxes are good to about 30%.
- **Vela star:** NEOWISE W1 went from 12.3 (2010) to 15.1 (early 2016) and 11.1 (2022). It is recovering in the mid-infrared.
- **Star at 266.555:** H-Ks fell from 4.05 (2018) to about 3.4 (H from 2021, Ks from 2022), so it became bluer as it returned. JWST/NIRCam detects it in August and September 2022 in six filters.

## Inferred
- **NGC 1637 star.** For A_V 0.1-0.5 and 11.7 Mpc, the 2001 colours give 5000-5500 K and 1.0-1.3e5 Lsun. The remaining source emits 1.0-1.3e4 Lsun between 0.55 and 7.7 µm, which is 8-13% of that. Cool dust allowed by the F2100W limit raises this to at most about 40%; still colder dust is not limited. Published ratios for the failed-supernova candidates N6946-BH1 and M31-2014-DS1 are similar (about 7-25%).
- **What it could be.** A collapse without a supernova, a merger hidden by dust, or a surviving star behind dust all fit. None is proven.
- **Milky Way stars.** The fades resemble the "dipping giants" of Lucas et al. (2024). VIRAC2 13890488010919 has the colours of a reddened red giant, but would be 4-6 mag less luminous than those giants. Obscuration by dust is the simplest reading for all six and is not proven.

## Confidence
Judgment calls, not computed probabilities.
- **The brightness changes are real:** high for all seven.
- **Not reported before:** medium to high.
- **A failed supernova in NGC 1637:** open.

## Left out
- A star in NGC 253 from the same search (RA 11.95492, Dec -25.23592) is already on Skydex as `ngc-253-hsc-73317313-fade`.
- A red supergiant in NGC 7713 that is probably only dust-covered, two more faders of lower confidence, and a pair of stars 5 arcmin apart (266.98439 -28.37436 and 267.07080 -28.41999) that dimmed together in 2017-2019 and were bright again in 2022; UKIRT data confirm that pair, which is not part of this entry.

## Open questions
- **NGC 1637:** no usable image from 2005 to 2009 was found, so an outburst then would have been missed. Longer-wavelength JWST imaging would test for cold dust.
- **Milky Way stars:** sharp 3-5 µm images would show whether the stars still shine behind dust. The star at 205.319 has no measurement before 2010, so the tail of a missed nova is possible.
- **Star at 266.555:** nothing covers 2007-2009, so the start of the dimming is only known to lie between 2006 and 2010. Whether the dust belongs to the star or to the cloud is open.
- Spectra are missing for all seven.

## Reproduce
- `python3 findings/code/vanished-stars-hendrik/analyze.py` prints the brightest and faintest value and the deepest limit per star and band from `photometry.csv`.
- `pipeline/` holds the measurement scripts as provenance.

## Corrections

- **2026-12-30:** An independent check of 36 single Hubble images of 2001 confirms the star in NGC 1637 and its loss: in 2024, 5% (V) and 7% (I) of the light remain, while 22 comparison stars are still at 91 to 121%.
- **2026-12-30:** The limit on hidden dust was too strict. It is now about 40% of the old luminosity for dust of 100 to 400 K instead of 25%, and the F2100W limit is 21.1 instead of 22.0 AB. Dust below 80 K is not limited.
- **2026-12-30:** JWST shows a red source 0.015 arcsec from the old place (chance about 0.04%). It is very likely what remains of the star or a direct neighbor, so a living star behind cold dust stays possible.
- **2026-12-30:** TNS checked; no transient at this place.
- **2026-12-30:** Added for the star in NGC 253 (HSC 73317313): Varun Mathur (Zenodo 25774646, 30 December 2026) confirms that it vanished and notes that the star is listed in earlier catalogs (Williams and Bonanos 2016; Maravelias et al. 2026). That study measures 2.6 +- 0.7 times more light in 2003 than in 2006 and gives an earlier, missed outburst more weight than a collapse to a black hole.
