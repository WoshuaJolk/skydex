---
id: pulsar-31-7-hz-grs-1747-312-terzan-6-hendrik
name: X-ray pulsations at 31.67 Hz from GRS 1747-312 in the globular cluster Terzan 6
short_description: Intermittent pulsar in a 12.4 hour orbit, RXTE data of 2001 and 2006
claim: The eclipsing neutron star binary GRS 1747-312 in the globular cluster Terzan 6 shows X-ray pulsations at 31.670 Hz (31.58 ms) in archival RXTE data. In 2001, with the orbital phase left free, the pulse signal returns the phase known from the eclipses to within 0.001 cycles. The projected orbit is 2.230 light seconds, so the companion has at least about 0.55 solar masses. The pulse returned at the same frequency on 31 July 2006. The amplitude is up to 0.9 percent in 2001 and 3.8 percent in 2006. We found no earlier report of pulsations from this source.
claim_type: archival candidate
status: candidate
kind: other-candidate
uat:
- Millisecond pulsars
- Low-mass x-ray binary stars
- Eclipsing binary stars
- Globular star clusters
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/pulsar-31-7-hz-grs-1747-312-terzan-6-hendrik/search-orbit-pulse.webp
  cutouts:
  - src: findings/assets/pulsar-31-7-hz-grs-1747-312-terzan-6-hendrik/search-orbit-pulse.webp
    label: Frequency search, free orbital phase and pulse profile
  - src: findings/assets/pulsar-31-7-hz-grs-1747-312-terzan-6-hendrik/orbit-removed.webp
    label: Signal without and with the orbital correction
  - src: findings/assets/pulsar-31-7-hz-grs-1747-312-terzan-6-hendrik/terzan-6.webp
    label: Terzan 6 with the Dark Energy Camera, 90 arcsec wide
  cutout_label: RXTE
  crosshair: false
  survey: auto
coords:
  ra_deg: 267.69525
  dec_deg: -31.27469
  epoch_mjd: 52212.2
identifiers:
- GRS 1747-312
- Terzan 6
summary_rows:
- label: Spin frequency
  value: 31.6702 Hz
  dim: barycentric, orbit removed
- label: Orbital period
  value: 12.36 h
  dim: from eclipses, in 't Zand et al. 2003
- label: a sin i
  value: 2.230 light seconds
  dim: uncertainty about 0.005
- label: Summed power
  value: '211'
  dim: 46 expected from noise for 23 observations
- label: Companion
  value: at least about 0.55 solar masses
  dim: for a neutron star of 1.4 solar masses
- label: Pulse amplitude
  value: up to 0.9 % in 2001, 3.8 % in 2006
  dim: not seen in every observation
viewer_data:
  export_pill: RXTE
  plot:
    mode: line
    x_label: Orbital phase minus eclipse prediction (cycles)
    y_label: Summed power of 23 observations
    series:
    - label: Highest power near 31.67 Hz
      color: '#e08a3c'
      points:
      - - -0.5
        - 85.1
      - - -0.4944
        - 68.9
      - - -0.4889
        - 72.6
      - - -0.4833
        - 75.3
      - - -0.4778
        - 62.8
      - - -0.4722
        - 70.0
      - - -0.4667
        - 69.7
      - - -0.4611
        - 90.0
      - - -0.4556
        - 72.4
      - - -0.45
        - 72.1
      - - -0.4444
        - 70.9
      - - -0.4389
        - 68.7
      - - -0.4333
        - 72.6
      - - -0.4278
        - 73.4
      - - -0.4222
        - 69.8
      - - -0.4167
        - 74.5
      - - -0.4111
        - 78.3
      - - -0.4056
        - 68.8
      - - -0.4
        - 71.7
      - - -0.3944
        - 66.6
      - - -0.3889
        - 72.1
      - - -0.3833
        - 71.7
      - - -0.3778
        - 71.1
      - - -0.3722
        - 69.1
      - - -0.3667
        - 68.0
      - - -0.3611
        - 74.5
      - - -0.3556
        - 69.6
      - - -0.35
        - 78.6
      - - -0.3444
        - 76.9
      - - -0.3389
        - 73.6
      - - -0.3333
        - 76.3
      - - -0.3278
        - 92.7
      - - -0.3222
        - 72.6
      - - -0.3167
        - 77.1
      - - -0.3111
        - 73.3
      - - -0.3056
        - 76.7
      - - -0.3
        - 78.1
      - - -0.2944
        - 73.9
      - - -0.2889
        - 87.3
      - - -0.2833
        - 80.5
      - - -0.2778
        - 77.4
      - - -0.2722
        - 82.5
      - - -0.2667
        - 84.7
      - - -0.2611
        - 66.8
      - - -0.2556
        - 67.6
      - - -0.25
        - 68.0
      - - -0.2444
        - 71.1
      - - -0.2389
        - 77.6
      - - -0.2333
        - 83.1
      - - -0.2278
        - 81.3
      - - -0.2222
        - 73.0
      - - -0.2167
        - 91.2
      - - -0.2111
        - 73.0
      - - -0.2056
        - 83.2
      - - -0.2
        - 99.4
      - - -0.1944
        - 95.0
      - - -0.1889
        - 80.7
      - - -0.1833
        - 77.2
      - - -0.1778
        - 83.2
      - - -0.1722
        - 73.6
      - - -0.1667
        - 80.3
      - - -0.1611
        - 80.5
      - - -0.1556
        - 76.7
      - - -0.15
        - 79.6
      - - -0.1444
        - 91.1
      - - -0.1389
        - 92.0
      - - -0.1333
        - 76.7
      - - -0.1278
        - 81.1
      - - -0.1222
        - 81.9
      - - -0.1167
        - 88.7
      - - -0.1111
        - 71.6
      - - -0.1056
        - 76.0
      - - -0.1
        - 80.7
      - - -0.0944
        - 82.2
      - - -0.0889
        - 90.9
      - - -0.0833
        - 85.9
      - - -0.0778
        - 96.0
      - - -0.0722
        - 81.2
      - - -0.0667
        - 83.5
      - - -0.0611
        - 78.5
      - - -0.0556
        - 84.0
      - - -0.05
        - 81.1
      - - -0.0444
        - 89.6
      - - -0.0389
        - 86.3
      - - -0.0333
        - 91.4
      - - -0.0278
        - 109.1
      - - -0.0222
        - 101.9
      - - -0.0167
        - 115.9
      - - -0.0111
        - 108.7
      - - -0.0056
        - 122.7
      - - 0.0
        - 211.1
      - - 0.0056
        - 137.4
      - - 0.0111
        - 103.2
      - - 0.0167
        - 105.4
      - - 0.0222
        - 91.8
      - - 0.0278
        - 102.6
      - - 0.0333
        - 94.4
      - - 0.0389
        - 89.8
      - - 0.0444
        - 81.8
      - - 0.05
        - 88.0
      - - 0.0556
        - 81.6
      - - 0.0611
        - 99.5
      - - 0.0667
        - 93.0
      - - 0.0722
        - 80.9
      - - 0.0778
        - 90.9
      - - 0.0833
        - 99.4
      - - 0.0889
        - 72.7
      - - 0.0944
        - 81.8
      - - 0.1
        - 80.4
      - - 0.1056
        - 80.9
      - - 0.1111
        - 74.9
      - - 0.1167
        - 80.5
      - - 0.1222
        - 83.7
      - - 0.1278
        - 92.7
      - - 0.1333
        - 88.7
      - - 0.1389
        - 82.8
      - - 0.1444
        - 88.4
      - - 0.15
        - 83.3
      - - 0.1556
        - 80.5
      - - 0.1611
        - 82.5
      - - 0.1667
        - 77.7
      - - 0.1722
        - 85.5
      - - 0.1778
        - 76.6
      - - 0.1833
        - 86.3
      - - 0.1889
        - 74.6
      - - 0.1944
        - 72.2
      - - 0.2
        - 82.0
      - - 0.2056
        - 84.6
      - - 0.2111
        - 77.4
      - - 0.2167
        - 83.5
      - - 0.2222
        - 80.8
      - - 0.2278
        - 78.5
      - - 0.2333
        - 79.6
      - - 0.2389
        - 77.1
      - - 0.2444
        - 85.2
      - - 0.25
        - 84.7
      - - 0.2556
        - 93.3
      - - 0.2611
        - 81.5
      - - 0.2667
        - 88.6
      - - 0.2722
        - 80.0
      - - 0.2778
        - 74.8
      - - 0.2833
        - 91.9
      - - 0.2889
        - 82.5
      - - 0.2944
        - 82.0
      - - 0.3
        - 79.4
      - - 0.3056
        - 75.4
      - - 0.3111
        - 81.6
      - - 0.3167
        - 75.6
      - - 0.3222
        - 88.2
      - - 0.3278
        - 73.9
      - - 0.3333
        - 77.3
      - - 0.3389
        - 72.5
      - - 0.3444
        - 84.8
      - - 0.35
        - 84.9
      - - 0.3556
        - 76.3
      - - 0.3611
        - 73.1
      - - 0.3667
        - 76.6
      - - 0.3722
        - 72.1
      - - 0.3778
        - 74.6
      - - 0.3833
        - 84.7
      - - 0.3889
        - 69.6
      - - 0.3944
        - 79.7
      - - 0.4
        - 73.3
      - - 0.4056
        - 76.2
      - - 0.4111
        - 83.4
      - - 0.4167
        - 77.1
      - - 0.4222
        - 79.6
      - - 0.4278
        - 81.6
      - - 0.4333
        - 83.0
      - - 0.4389
        - 76.1
      - - 0.4444
        - 72.2
      - - 0.45
        - 78.3
      - - 0.4556
        - 66.6
      - - 0.4611
        - 74.3
      - - 0.4667
        - 76.1
      - - 0.4722
        - 70.4
      - - 0.4778
        - 67.1
      - - 0.4833
        - 70.3
      - - 0.4889
        - 73.3
      - - 0.4944
        - 73.8
      - - 0.5
        - 85.1
reproduce:
  command: python3 findings/code/pulsar-31-7-hz-grs-1747-312-terzan-6-hendrik/measure.py
  files:
  - path: findings/code/pulsar-31-7-hz-grs-1747-312-terzan-6-hendrik/measure.py
    label: Pulse search on the known orbit
  - path: findings/code/pulsar-31-7-hz-grs-1747-312-terzan-6-hendrik/observations.csv
    label: List of the 23 observations
  - path: findings/code/pulsar-31-7-hz-grs-1747-312-terzan-6-hendrik/sums.csv
    label: Photon sums in steps of 8 s
  - path: findings/code/pulsar-31-7-hz-grs-1747-312-terzan-6-hendrik/profile.csv
    label: Folded pulse profile
  - path: findings/code/pulsar-31-7-hz-grs-1747-312-terzan-6-hendrik/july_2006.csv
    label: Photon sums of 31 July 2006
  repo: null
  data_inputs: Public RXTE PCA event lists (E_500us_64M_0_1s) of proposal 60038, June to November 2001, and GoodXenon data of observation 92046-02-01-11, 31 July 2006.
credit:
  observed_by: Rossi X-ray Timing Explorer (NASA)
  measured_by: Hendrik (@Ginandstocks) with Claude, from public event lists
  found_by: Hendrik (@Ginandstocks) with Claude, by searching neutron star binaries with known orbits
data:
  survey: RXTE PCA
  release: HEASARC public archive
  usage_rules: public data; derived measurements only
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main and pull requests, by position and name
  - OpenAlex, by names
  - arXiv
  result: No report of pulsations from GRS 1747-312 found. NICER proposal 6239 (Homan, cycle 5) mentions indications of X-ray pulsations from another source in the cluster, X2, without a frequency. A radio pulsar in Terzan 6 published in 2024 (doi 10.3847/2041-8213/ad7a69) is a different object with a period of 5.33 ms. SIMBAD and the Astronomer's Telegram could not be checked.
reported_to: not yet
---

## Plain-language summary
GRS 1747-312 is a neutron star that pulls gas from a companion in a dense cluster of old stars. Every 12.4 hours the companion passes in front of it. Nobody seems to have found out how fast the neutron star spins. The data of 2001 contain its beat, 31.67 turns per second, and in 2006 it shows up again. That is slow for such a pair. Most of them spin several hundred times per second. The falling gas may have started to speed it up only recently.

## Evidence
- **The pulse knows the orbit.** The eclipses tell where the neutron star is on its orbit. With this phase left completely free, the pulse signal finds the same place.
- **Two programs.** The search and the check were written separately and share no code. Both give the same frequency and orbit.
- **Same frequency for months.** The signal adds up over 23 observations between June and November 2001 at one frequency.
- **Back in 2006.** On 31 July 2006 the pulse is there again on the same orbit. It is the strongest signal between 20 and 1000 Hz, with a power of 44 against 27 for the next. Both active detectors and both halves of the observation show it.
- **All energies, several detectors.** The pulse appears in five separate channel ranges and in detectors 0, 1 and 2, which contributed most of the photons.

Output of measure.py:
- 23 observations, 22.2 million photons, noise alone gives 46 +- 10
- Orbital phase left free: best at 0.000 cycles from the eclipse prediction, summed power 205
- Best at any phase more than 0.05 cycles away: 102
- Best fit: 31.6702 Hz, a sin i 2.227 light seconds, summed power 211
- 60038-01-05-00_e07e2db: power 36, amplitude 0.91 percent
- 60038-01-07-02_eb96820: power 29, amplitude 0.65 percent
- 60038-01-07-01_eba7800: power 23, amplitude 0.70 percent
- 60038-01-08-00_ebd6b60: power 20, amplitude 0.67 percent
- 60038-01-07-03_ebaa720: power 19, amplitude 0.71 percent
- 60038-01-07-00_eb3ff73: power 17, amplitude 0.53 percent
- 31 July 2006, same orbit: power 45 at 31.6700 Hz, amplitude 3.9 percent
- Companion at least 0.55 solar masses for a neutron star of 1.4

## Limits
- All detections come from one instrument.
- The pulse of 2001 is weak. No single observation of that year would be convincing alone, the strongest has a power of 36.
- The pulse is intermittent. In 23 million RXTE photons of February 2000 it is absent. We have not securely seen it in other years, nor with NICER up to 2025 or XMM-Newton in 2023.
- The field of view of RXTE is wide. The match with the eclipses ties the pulse to GRS 1747-312.
- The circular orbit is an assumption.
- Terzan 6 hosts a second eclipsing neutron star (Terzan 6 X2, arXiv 2401.00727) that RXTE cannot separate. The orbital phase still ties the pulse to GRS 1747-312.
- The 2006 observation lasts only 12 minutes. It limits a change of the spin to about 0.0005 Hz in five years.

## Confidence
- **Real pulsation:** very high.
- **It comes from GRS 1747-312:** very high, because of the orbital phase.
- **Not reported before:** likely, with the gaps named above.

## What would help now
A search on the same fixed orbit in newer data, and during the next outburst. The source flares up every few months.

## Corrections

- **2026-12-30:** An independent analysis with newly written code used all 33 RXTE observations of 2001 instead of the 23 selected here. With orbit and frequency fixed, the summed power is 291, noise alone gives 116 +- 15. With the phase left free, the best value again matches the eclipses, and nothing more than 0.06 cycles away exceeds 169. In the data of 31 July 2006, 31.670 Hz is the highest peak between 20 and 125 Hz.
- **2026-12-30:** A further independent check from the raw data finds the pulse in the summer and in the autumn of 2001 separately, and again on 31 July 2006. It adds a limit: in February 2000 the pulse is absent, weaker than about half of its mean amplitude of 2001. Averaged over all data of 2001 the amplitude is about 0.25 percent; the 0.9 percent in the claim is the strongest single observation.
- **2026-12-30:** Added an earlier hint. The accepted NICER cycle 5 proposal 6239 by Jeroen Homan (2022) says that indications of X-ray pulsations were seen in a very short RXTE observation of Terzan 6 during an outburst state. It assigns them to X2, a candidate transitional millisecond pulsar, and gives no frequency. Whether it is the same signal is open. The pulsation reported here follows the orbit of GRS 1747-312.
