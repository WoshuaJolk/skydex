---
id: millisecond-pulsar-432-hz-sax-j1753-hendrik
name: New 432 Hz accreting millisecond pulsar, probably SAX J1753.5-2349
short_description: A neutron star spinning 432 times per second in a 94 minute binary orbit in Sagittarius
claim: Archival RXTE data from March 2010 contain an X-ray pulsation at 431.7010 Hz (2.32 ms) on five consecutive days. The pulse frequency follows one circular orbit with a period of 5655.3 s (94 min) and a projected radius of 0.0741 light seconds. The companion has at least about 0.06 solar masses. RXTE was pointed at the X-ray burster SAX J1753.5-2349 during an outburst. RXTE has a field of view of about one degree, so the identification with this source is likely but not final. We found no earlier report of this pulsation.
claim_type: archival candidate
status: candidate
kind: other-candidate
uat:
- Millisecond pulsars
- Low-mass x-ray binary stars
- X-ray bursters
- Neutron star accretion
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/millisecond-pulsar-432-hz-sax-j1753-hendrik/orbit.webp
  cutouts:
  - src: findings/assets/millisecond-pulsar-432-hz-sax-j1753-hendrik/orbit.webp
    label: Pulse frequency along the orbit, five days
  - src: findings/assets/millisecond-pulsar-432-hz-sax-j1753-hendrik/profile.webp
    label: Pulse profile after removing the orbit
  - src: findings/assets/millisecond-pulsar-432-hz-sax-j1753-hendrik/field.webp
    label: Position of SAX J1753.5-2349 in Pan-STARRS, 40 arcsec wide
  cutout_label: RXTE
  crosshair: false
  survey: auto
coords:
  ra_deg: 268.38279
  dec_deg: -23.82079
  epoch_mjd: 55280.6
identifiers:
- SAX J1753.5-2349
summary_rows:
- label: Spin frequency
  value: 431.70097 Hz
  dim: barycentric, orbit removed; realistic error 0.0002, see Corrections
- label: Orbital period
  value: 5655.35 s
  dim: statistical error 0.09
- label: a sin i
  value: 0.0741 light seconds
  dim: circular orbit; realistic error 0.0005
- label: Ascending node
  value: MJD 55278.91254 TDB
  dim: 23 March 2010
- label: Pulse power
  value: '923'
  dim: noise gives 236, 60 random frequencies reach at most 286
- label: Pulse amplitude
  value: about 3.8 %
  dim: of all counts, background included
viewer_data:
  export_pill: RXTE
  plot:
    mode: scatter
    x_label: Minutes in the 94-minute orbit
    y_label: Pulse frequency (Hz)
    series:
    - label: Measured, 512 s each
      color: '#d98a3d'
      points:
      - - 68.0
        - 431.7071
      - - 76.52
        - 431.6877
      - - 85.07
        - 431.6723
      - - 93.64
        - 431.6657
      - - 7.9
        - 431.6702
      - - 16.41
        - 431.6847
      - - 59.16
        - 431.7253
      - - 67.7
        - 431.7076
      - - 76.29
        - 431.688
      - - 84.79
        - 431.6725
      - - 93.19
        - 431.6657
      - - 7.56
        - 431.6698
      - - 93.75
        - 431.6657
      - - 8.07
        - 431.6705
      - - 16.6
        - 431.6849
      - - 66.25
        - 431.711
      - - 74.73
        - 431.6913
      - - 83.21
        - 431.6746
      - - 91.81
        - 431.6663
      - - 6.08
        - 431.6683
      - - 14.62
        - 431.6808
      - - 57.31
        - 431.7276
      - - 65.91
        - 431.7121
      - - 74.36
        - 431.6924
      - - 82.9
        - 431.6749
      - - 91.45
        - 431.6663
      - - 5.7
        - 431.6682
      - - 14.27
        - 431.6803
    - label: Circular orbit
      color: '#e8d5a8'
      points:
      - - 0.0
        - 431.6654
      - - 1.6
        - 431.6656
      - - 3.2
        - 431.6662
      - - 4.79
        - 431.6672
      - - 6.39
        - 431.6686
      - - 7.99
        - 431.6704
      - - 9.59
        - 431.6724
      - - 11.18
        - 431.6749
      - - 12.78
        - 431.6776
      - - 14.38
        - 431.6805
      - - 15.98
        - 431.6838
      - - 17.57
        - 431.6872
      - - 19.17
        - 431.6907
      - - 20.77
        - 431.6944
      - - 22.37
        - 431.6981
      - - 23.96
        - 431.7019
      - - 25.56
        - 431.7057
      - - 27.16
        - 431.7094
      - - 28.76
        - 431.713
      - - 30.35
        - 431.7165
      - - 31.95
        - 431.7198
      - - 33.55
        - 431.7229
      - - 35.15
        - 431.7258
      - - 36.74
        - 431.7283
      - - 38.34
        - 431.7306
      - - 39.94
        - 431.7325
      - - 41.54
        - 431.7341
      - - 43.13
        - 431.7353
      - - 44.73
        - 431.7361
      - - 46.33
        - 431.7365
      - - 47.93
        - 431.7365
      - - 49.52
        - 431.7361
      - - 51.12
        - 431.7353
      - - 52.72
        - 431.7341
      - - 54.32
        - 431.7325
      - - 55.91
        - 431.7306
      - - 57.51
        - 431.7283
      - - 59.11
        - 431.7258
      - - 60.71
        - 431.7229
      - - 62.3
        - 431.7198
      - - 63.9
        - 431.7165
      - - 65.5
        - 431.713
      - - 67.1
        - 431.7094
      - - 68.69
        - 431.7057
      - - 70.29
        - 431.7019
      - - 71.89
        - 431.6981
      - - 73.49
        - 431.6944
      - - 75.09
        - 431.6907
      - - 76.68
        - 431.6872
      - - 78.28
        - 431.6838
      - - 79.88
        - 431.6805
      - - 81.48
        - 431.6776
      - - 83.07
        - 431.6749
      - - 84.67
        - 431.6724
      - - 86.27
        - 431.6704
      - - 87.87
        - 431.6686
      - - 89.46
        - 431.6672
      - - 91.06
        - 431.6662
      - - 92.66
        - 431.6656
      - - 94.26
        - 431.6654
reproduce:
  command: python3 findings/code/millisecond-pulsar-432-hz-sax-j1753-hendrik/fit_orbit.py
  files:
  - path: findings/code/millisecond-pulsar-432-hz-sax-j1753-hendrik/fit_orbit.py
    label: Orbit fit to the measured frequencies
  - path: findings/code/millisecond-pulsar-432-hz-sax-j1753-hendrik/from_raw_data.py
    label: Pulse power from the public raw data
  - path: findings/code/millisecond-pulsar-432-hz-sax-j1753-hendrik/frequencies.csv
    label: Pulse frequency in 512 s segments
  - path: findings/code/millisecond-pulsar-432-hz-sax-j1753-hendrik/profile.csv
    label: Folded pulse profile
  - path: findings/code/millisecond-pulsar-432-hz-sax-j1753-hendrik/README.md
    label: File contents
  repo: null
  data_inputs: Public RXTE PCA event lists, observations 95085-03-01-00, -01-01, -01-02, -02-00 and -02-01.
credit:
  observed_by: Rossi X-ray Timing Explorer (NASA)
  measured_by: Hendrik (@Ginandstocks) with Claude, from public event lists
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: RXTE PCA
  release: HEASARC public archive
  usage_rules: public data; derived measurements only
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main and pull requests, by position, name and frequency
  - OpenAlex full text, by names and frequency
  - arXiv
  - Web search
  result: SAX J1753.5-2349 is a known X-ray burster, discovered in 1996. Papers from 2010 (arXiv 1001.5410) and 2017 (arXiv 1707.02349) describe it without pulsations or a measured orbital period. No report of a 431.7 Hz signal found. Astronomer's Telegram 1799 (RXTE, 2008) saw no obvious evidence of pulsations, and 2540 (Chandra, April 2010) detected none. SIMBAD could not be checked.
reported_to: not yet
---

## Plain-language summary
A neutron star in the direction of the Milky Way's center spins 432 times per second. It circles a very light companion every 94 minutes and pulls gas from it. This gas has spun it up. The signal sat unnoticed in public X-ray data since 2010. Only about two dozen such fast X-ray pulsars are known.

## Evidence
- **Blind search.** Among all frequencies from 100 to 1000 Hz and all orbits tested, 431.70 Hz is clearly the strongest signal. The second strongest is exactly its double.
- **One orbit for five days.** In 512-second segments, 28 of 29 pulse frequencies lie on a single circular orbit. One segment is dominated by noise.
- **Power.** Fundamental and second harmonic together reach 923. Noise gives 236, and 60 random frequencies nearby reach at most 286.
- **Two detectors.** Both active detectors show the signal separately, at the same phase and with similar amplitude.
- **Prediction.** An orbit from four observations also fits the fifth, which was left out.
- **Other sources.** Four other sources observed in 2010 show nothing with the same orbit size.

Output of the two scripts:
- spin frequency 431.7006 Hz, orbit 5655.5 s, a sin i 0.0730 light seconds
- 28 of 29 segments lie within 0.002 Hz of the curve, scatter 0.20 mHz
- 1149608 photons in 59 segments, expected from noise 118 each
- power at the pulse frequency and its double [457.5 465.8]
- the same without orbit [122.5 109.5]
- the same with the period of the satellite, 5642.3 s [207.  247.2]
- highest sum of both at 60 random frequencies nearby 287.7

## Not the satellite
The RXTE orbit takes 5642 s, only 0.2 percent less than the pulsar's orbit. This needs care, so we tested it. With the satellite's period the signal drops to 454. The satellite's own motion toward the source spans about 0.023 light seconds, and it was removed. The pulsar's motion spans 0.148 light seconds.

## Limits
- Because both periods are so close, every observation covers the same part of the orbit. About 30 percent of it was never observed. A circular orbit is assumed.
- The pulse phase cannot be connected with certainty from one day to the next. All values come from short segments.
- RXTE does not make images. A neighbor within about one degree is not fully excluded.
- Three weaker RXTE observations from 2008 show no pulse.
- A 2017 study of infrared images favors a longer orbital period for SAX J1753.5-2349, but did not measure one.

## Confidence
- **Real pulsation from a neutron star in a binary:** very high.
- **It is SAX J1753.5-2349:** likely.
- **Not reported before:** likely, with the gaps named above.

## What would help now
An observation with NICER or another fast X-ray telescope during the next outburst could confirm the source and cover the missing part of the orbit.

## Corrections

- **2026-12-30:** Ricardo Pinho published an independent recalculation of four pulsars from the same public raw data (Zenodo, doi 10.5281/zenodo.25773559). Its report confirms this pulse at 431.70077 Hz. Significance there: 21.55 sigma; it calls the source "probable pending imaging confirmation". It uses the same data, so it is not a detection with another telescope.
- **2026-12-30:** We measured the signal again with separate code. It holds, with 431.7008 Hz and an orbit size of 0.0738 light seconds. Phase noise makes the first errors too small; 0.0002 Hz and 0.0005 light seconds are realistic.
- **2026-12-30:** Two earlier searches added. RXTE in October 2008 showed no "obvious evidence of pulsations" (Astronomer's Telegram 1799), and Chandra detected none in April 2010 (Astronomer's Telegram 2540). Neither gives a limit. With artificial pulses we estimate that the Chandra observation (ObsID 11076, 562 photons) only excludes amplitudes above about 20 percent, so it does not contradict the RXTE signal. In favor of the identification, INTEGRAL saw a burst from SAX J1753.5-2349 on 24 March 2010 (Astronomer's Telegram 2505).
