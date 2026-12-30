---
id: millisecond-pulsar-329-hz-sax-j1747-hendrik
name: New 329 Hz accreting millisecond pulsar, probably SAX J1747.0-2853
short_description: A neutron star spinning 329 times per second in a 2.77 hour binary orbit near the Galactic Center
claim: Archival RXTE data from October 2007 contain a coherent X-ray pulsation at 329.0634 Hz (3.04 ms). The pulse frequency follows a circular orbit with a period of 9959 s (2.77 h) and a projected radius of 0.208 light seconds. The companion has at least about 0.12 solar masses. RXTE was pointed at the X-ray burster SAX J1747.0-2853 during an outburst. RXTE has a field of view of about one degree, so the identification with this source is likely but not final. We found no earlier report of this pulsation.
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
discovered_date: '2026-12-28'
viewer: data-plot
images:
  cutout: findings/assets/millisecond-pulsar-329-hz-sax-j1747-hendrik/orbit.webp
  cutouts:
  - src: findings/assets/millisecond-pulsar-329-hz-sax-j1747-hendrik/orbit.webp
    label: Pulse frequency against time, with circular orbit
  - src: findings/assets/millisecond-pulsar-329-hz-sax-j1747-hendrik/profile.webp
    label: Pulse profile after removing the orbit
  - src: findings/assets/millisecond-pulsar-329-hz-sax-j1747-hendrik/field.webp
    label: Position of SAX J1747.0-2853 in 2MASS, 120 arcsec wide
  cutout_label: RXTE
  crosshair: false
  survey: auto
coords:
  ra_deg: 266.7608
  dec_deg: -28.8831
  epoch_mjd: 54381.4
identifiers:
- SAX J1747.0-2853
- GX .2-0.2
summary_rows:
- label: Spin frequency
  value: 329.0634 Hz
  dim: barycentric, orbit removed
- label: Orbital period
  value: 9958.8 s
  dim: from observations over 9 days
- label: a sin i
  value: 0.2078 light seconds
  dim: circular orbit
- label: Ascending node
  value: MJD 54381.2464 TDB
  dim: 8 October 2007
- label: Coherent power
  value: '817'
  dim: 7.9 million photons, 40 random frequencies reach at most 7
- label: Pulse amplitude
  value: 1.4 %
  dim: of all counts, background included; roughly 4 to 11 percent of the light of the source itself
viewer_data:
  export_pill: RXTE
  plot:
    mode: scatter
    x_label: Hours since start
    y_label: Pulse frequency (Hz)
    series:
    - label: Measured, 400 s each
      color: '#d98a3d'
      points:
      - - 0.166
        - 329.027
      - - 0.278
        - 329.0224
      - - 0.389
        - 329.02
      - - 0.5
        - 329.0212
      - - 0.611
        - 329.0246
      - - 0.722
        - 329.0308
      - - 0.809
        - 329.0352
      - - 3.278
        - 329.0214
      - - 3.389
        - 329.0244
      - - 3.5
        - 329.031
      - - 3.611
        - 329.038
      - - 3.722
        - 329.0452
      - - 3.834
        - 329.059
      - - 3.945
        - 329.0702
      - - 4.055
        - 329.078
      - - 4.745
        - 329.1028
      - - 4.833
        - 329.0992
      - - 4.944
        - 329.0924
      - - 5.055
        - 329.0848
      - - 5.167
        - 329.0666
      - - 5.278
        - 329.0652
      - - 5.39
        - 329.0512
      - - 5.5
        - 329.038
      - - 5.613
        - 329.0328
      - - 6.306
        - 329.0324
      - - 6.382
        - 329.0402
      - - 6.5
        - 329.0488
      - - 6.611
        - 329.0602
      - - 6.833
        - 329.0814
      - - 6.944
        - 329.0908
      - - 7.055
        - 329.0984
      - - 7.167
        - 329.1032
    - label: Circular orbit
      color: '#e8d5a8'
      points:
      - - 0.0
        - 329.039
      - - 0.125
        - 329.03
      - - 0.25
        - 329.0237
      - - 0.375
        - 329.0206
      - - 0.5
        - 329.0209
      - - 0.625
        - 329.0247
      - - 0.75
        - 329.0315
      - - 0.875
        - 329.0408
      - - 1.0
        - 329.052
      - - 1.125
        - 329.0641
      - - 1.25
        - 329.0761
      - - 1.375
        - 329.0871
      - - 1.5
        - 329.0962
      - - 1.625
        - 329.1027
      - - 1.75
        - 329.106
      - - 1.875
        - 329.1059
      - - 2.0
        - 329.1024
      - - 2.125
        - 329.0957
      - - 2.25
        - 329.0865
      - - 2.375
        - 329.0754
      - - 2.5
        - 329.0633
      - - 2.625
        - 329.0513
      - - 2.75
        - 329.0402
      - - 2.875
        - 329.0309
      - - 3.0
        - 329.0243
      - - 3.125
        - 329.0208
      - - 3.25
        - 329.0207
      - - 3.375
        - 329.024
      - - 3.5
        - 329.0305
      - - 3.625
        - 329.0396
      - - 3.75
        - 329.0506
      - - 3.875
        - 329.0627
      - - 4.0
        - 329.0747
      - - 4.125
        - 329.0859
      - - 4.25
        - 329.0953
      - - 4.375
        - 329.1021
      - - 4.5
        - 329.1058
      - - 4.625
        - 329.1061
      - - 4.75
        - 329.1029
      - - 4.875
        - 329.0966
      - - 5.0
        - 329.0877
      - - 5.125
        - 329.0767
      - - 5.25
        - 329.0648
      - - 5.375
        - 329.0526
      - - 5.5
        - 329.0414
      - - 5.625
        - 329.0319
      - - 5.75
        - 329.0249
      - - 5.875
        - 329.0211
      - - 6.0
        - 329.0206
      - - 6.125
        - 329.0235
      - - 6.25
        - 329.0296
      - - 6.375
        - 329.0384
      - - 6.5
        - 329.0493
      - - 6.625
        - 329.0612
      - - 6.75
        - 329.0734
      - - 6.875
        - 329.0847
      - - 7.0
        - 329.0943
      - - 7.125
        - 329.1014
      - - 7.25
        - 329.1055
      - - 7.375
        - 329.1062
      - - 7.5
        - 329.1035
reproduce:
  command: python3 findings/code/millisecond-pulsar-329-hz-sax-j1747-hendrik/fit_orbit.py
  files:
  - path: findings/code/millisecond-pulsar-329-hz-sax-j1747-hendrik/fit_orbit.py
    label: Orbit fit to the measured frequencies
  - path: findings/code/millisecond-pulsar-329-hz-sax-j1747-hendrik/from_raw_data.py
    label: Coherent pulse power from the public raw data
  - path: findings/code/millisecond-pulsar-329-hz-sax-j1747-hendrik/frequencies.csv
    label: Pulse frequency in 400 s segments
  - path: findings/code/millisecond-pulsar-329-hz-sax-j1747-hendrik/profile.csv
    label: Folded pulse profile
  - path: findings/code/millisecond-pulsar-329-hz-sax-j1747-hendrik/README.md
    label: File contents
  repo: null
  data_inputs: Public RXTE PCA event lists, proposal 93064, observations 93064-01-01-00 to 93064-01-01-06.
credit:
  observed_by: Rossi X-ray Timing Explorer (NASA)
  measured_by: Hendrik (@Ginandstocks) with Claude, from public event lists
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: RXTE PCA
  release: HEASARC public archive
  usage_rules: public data; derived measurements only
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main and pull requests, by position, name and frequency
  - OpenAlex full text, by names and frequency
  - arXiv
  result: SAX J1747.0-2853 is a known X-ray burster. Papers from 2009 (arXiv 0809.0509) and 2019 (burst oscillation search) list it without pulsations. No report of 329 Hz from this source found. SIMBAD and Astronomer's Telegram could not be checked.
reported_to: not yet
---

## Plain-language summary
A neutron star near the center of the Milky Way spins 329 times per second. It circles a small companion star every 2.77 hours and pulls gas from it. This gas has spun it up over a very long time. The signal was hidden in X-ray data from 2007. Only about thirty such fast X-ray pulsars are known.

## Evidence
- **Orbital motion.** In 400-second segments the pulse frequency moves smoothly between 329.02 and 329.11 Hz. 31 of 34 segments lie on one circular orbit. The other three are too weak.
- **Coherent signal.** With the orbit removed, 7.9 million photons add up to a power of 817. Pure noise gives 2. At 40 random frequencies the highest value is 7.
- **All detectors.** The active detectors show the pulse separately, with amplitudes of 1.3 to 1.5 percent.
- **More days.** Seven further data sets from 7 and 8 October show the same pulse on the same orbit, with powers from 70 to 241. The full search finds it on every observed day from 6 to 15 October 2007.
- **Second harmonic.** The profile has a weaker signal at exactly twice the frequency.
- **Not the satellite.** The RXTE orbit takes 1.6 hours, not 2.77 hours. Its motion was removed.

Output of fit_orbit.py and from_raw_data.py:
- spin frequency 329.0635 Hz, orbit 9955 s, a sin i 0.208 light seconds
- 31 of 34 segments lie within 0.005 Hz of the curve, scatter 1.2 mHz
- 7886918 photons, power at the pulse frequency 817.4
- highest power at 40 random frequencies nearby 7.4

## Which source is it?
RXTE was pointed at SAX J1747.0-2853, which was in outburst. The Earth moves around the Sun, so the arrival times over nine days depend on the direction of the source. The best direction lies about 1 to 4 arcmin from SAX J1747.0-2853 in ecliptic longitude, depending on the method. Other known X-ray sources nearby fit worse, but 1E 1743.1-2843, 13 arcmin away, is not excluded by this test. SAX J1747.0-2853 was also the only known source in the field that brightened strongly in October 2007. Phase noise makes this test uncertain, and weaker solutions exist about 5 and 40 arcmin away.

## Limits
- RXTE does not make images. A neighbor in this crowded region is not fully excluded.
- The orbit is assumed to be circular.
- The orbital period from one day alone is 9953 s, slightly shorter than from nine days. Small changes of the pulse shape can cause this.
- RXTE data from outbursts in 2000, 2001, 2004 and 2011 show no pulse. In 2007 it was also missing on 5 October. Such pulses are known to come and go.
- NICER observed the source almost alone in 2022 and 2025. It shows no pulse, with a limit of about 1.5 percent in 2022 and 3 percent in 2025. That is well below the 4 to 11 percent estimated for the source itself in 2007 and is the strongest argument against the identification. Either the pulse is intermittent, or it belongs to another source.
- 4U 1702-429 has burst oscillations near 329 Hz. It lies more than ten degrees away.

## Confidence
- **Real pulsation from a neutron star in a binary:** very high.
- **It is SAX J1747.0-2853:** likely.
- **Not reported before:** likely, with the gaps named above.

## What would help now
An observation with NICER or another fast X-ray telescope during the next outburst could confirm the source. The orbit measured here makes such a search much more sensitive.

## Corrections

- **2026-12-30:** Ricardo Pinho published an independent recalculation of four pulsars from the same public raw data (Zenodo, doi 10.5281/zenodo.25773559). Its report confirms this pulse at 329.06355 Hz. Significance there: 12.35 sigma across 3 observations; it calls the source "probable rather than final". It uses the same data, so it is not a detection with another telescope.
- **2026-12-30:** We tested the pulse again with separate code. It holds in a blind search from 200 to 500 Hz, in all five detectors and in 17 of 18 observations from 6 to 15 October 2007. The identification is weaker than first written, roughly 90 percent: the position test is less sharp, and other steady sources add most of the counts, so the pulse amplitude of the source itself is higher than 1.4 percent. In favor: a Swift image of 9 October 2007 shows SAX J1747.0-2853 as the only bright source within 12 arcmin.
