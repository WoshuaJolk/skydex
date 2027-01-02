---
id: x-ray-pulsar-70-ms-sagittarius-hendrik
name: X-ray pulsar with a period of 69.86 ms toward HESS J1813-178
short_description: Found 9 arcmin from PSR J1813-1749 in a NuSTAR observation of October 2025
claim: The X-ray source 4XMM J181333.3-175855 at 273.3887 -17.9822 pulsates with a period of 69.8628 milliseconds in NuSTAR observation 31101010002 of 17 October 2025. Both NuSTAR modules and both halves of the observation show the same period independently. The light is almost completely pulsed. The source lies 9 arcmin from the known 44.7 ms pulsar PSR J1813-1749, the target of the observation. This is probably a young, rotation-powered pulsar that has not been reported before.
claim_type: archival candidate
status: candidate
kind: other-candidate
uat:
- Pulsars
- Rotation powered pulsars
- X-ray sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-28'
viewer: data-plot
images:
  cutout: findings/assets/x-ray-pulsar-70-ms-sagittarius-hendrik/pulsar.webp
  cutouts:
  - src: findings/assets/x-ray-pulsar-70-ms-sagittarius-hendrik/pulsar.webp
    label: Folded light curve and period search, NuSTAR
  - src: findings/assets/x-ray-pulsar-70-ms-sagittarius-hendrik/optical.webp
    label: Visible light, Pan-STARRS, 60 arcsec wide, circle marks the X-ray source
  - src: findings/assets/x-ray-pulsar-70-ms-sagittarius-hendrik/field.webp
    label: Infrared, Spitzer, 20 arcmin wide, north up
  cutout_label: NuSTAR October 2025
  crosshair: false
  survey: auto
coords:
  ra_deg: 273.3887
  dec_deg: -17.9822
  epoch_mjd: 60965.4
identifiers:
- 4XMM J181333.3-175855
- NuSTAR ObsID 31101010002
summary_rows:
- label: Position
  value: 273.3887 -17.9822
  dim: from 4XMM; NuSTAR itself is good to about 20 arcsec here
- label: Period
  value: 69.8628 ms
  dim: 14.313763 Hz on 17 October 2025
- label: Photons
  value: 644 in both modules
  dim: 3 to 40 keV, within 40 arcsec
- label: Significance
  value: Z2 with two harmonics about 189
  dim: noise gives about 4
- label: X-ray flux
  value: about 1.2e-12 erg/cm2/s
  dim: 0.2 to 12 keV, from 4XMM
- label: Period derivative
  value: 1.39e-13
  dim: from -2.84e-11 Hz/s between November 2007 (RXTE) and October 2025 (NuSTAR)
viewer_data:
  export_pill: NuSTAR
  plot:
    mode: scatter
    x_label: Milliseconds within two rotations
    y_label: Photons per bin
    series:
    - label: Both modules, 3 to 40 keV
      color: '#d9a441'
      style: line
      points:
      - - 1.75
        - 13
      - - 5.24
        - 13
      - - 8.73
        - 20
      - - 12.23
        - 18
      - - 15.72
        - 22
      - - 19.21
        - 25
      - - 22.71
        - 33
      - - 26.2
        - 39
      - - 29.69
        - 57
      - - 33.18
        - 79
      - - 36.68
        - 60
      - - 40.17
        - 49
      - - 43.66
        - 53
      - - 47.16
        - 37
      - - 50.65
        - 29
      - - 54.14
        - 19
      - - 57.64
        - 25
      - - 61.13
        - 21
      - - 64.62
        - 17
      - - 68.12
        - 15
      - - 71.61
        - 13
      - - 75.1
        - 13
      - - 78.6
        - 20
      - - 82.09
        - 18
      - - 85.58
        - 22
      - - 89.08
        - 25
      - - 92.57
        - 33
      - - 96.06
        - 39
      - - 99.55
        - 57
      - - 103.05
        - 79
      - - 106.54
        - 60
      - - 110.03
        - 49
      - - 113.53
        - 53
      - - 117.02
        - 37
      - - 120.51
        - 29
      - - 124.01
        - 19
      - - 127.5
        - 25
      - - 130.99
        - 21
      - - 134.49
        - 17
      - - 137.98
        - 15
reproduce:
  command: python3 findings/code/x-ray-pulsar-70-ms-sagittarius-hendrik/analyze.py
  files:
  - path: findings/code/x-ray-pulsar-70-ms-sagittarius-hendrik/analyze.py
    label: Period search
  - path: findings/code/x-ray-pulsar-70-ms-sagittarius-hendrik/arrival_times_fpma.txt
    label: Photon arrival times, FPMA
  - path: findings/code/x-ray-pulsar-70-ms-sagittarius-hendrik/arrival_times_fpmb.txt
    label: Photon arrival times, FPMB
  - path: findings/code/x-ray-pulsar-70-ms-sagittarius-hendrik/ring_fpma.txt
    label: Photons from a ring around the source, FPMA
  - path: findings/code/x-ray-pulsar-70-ms-sagittarius-hendrik/ring_fpmb.txt
    label: Photons from a ring around the source, FPMB
  - path: findings/code/x-ray-pulsar-70-ms-sagittarius-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: NuSTAR cleaned event lists and orbit file of ObsID 31101010002, 4XMM catalog, Pan-STARRS and Spitzer images.
credit:
  observed_by: NASA NuSTAR, ESA XMM-Newton, Pan-STARRS, NASA Spitzer
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching public NuSTAR observations for periodic sources
data:
  survey: NuSTAR
  release: ObsID 31101010002, public event lists
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main, by position and name
  - ATNF pulsar catalogue
  - arXiv
  - OpenAlex
  - Zenodo
  - Web search
  result: We found no report of this period or of a pulsar at this position. arXiv 2609.00176 uses the same NuSTAR observation for PSR J1813-1749 and does not mention this source. SIMBAD could not be reached and the Astronomer's Telegram archive could not be searched.
reported_to: not yet
---

## Plain-language summary
A pulsar is the core of an exploded star, a ball of neutrons about the size of a city. This one spins 14 times per second. It appeared by chance near the edge of a NuSTAR image that was taken to study another pulsar. Pulsars that spin this fast and shine in hard X-rays are usually young, at most some ten thousand years old.

## Evidence
- **Both modules agree.** NuSTAR has two separate telescopes. Each one finds the same frequency on its own.
- **It lasts.** The period shows in both halves of the observation, which spans more than ten hours.
- **It belongs to this source.** Photons from a ring around the source do not show the period.
- **Two methods agree.** A separate analysis of the raw events, with its own correction to the center of the solar system, gives the same frequency.
- **The source is real and lasting.** It is listed in the 4XMM catalog with a hard, strongly absorbed spectrum.

Output of the script:
- Both modules: 644 photons in 37521 s, frequency 14.313762 Hz, period 69.8628 ms, Z2 with two harmonics 188
- FPMA alone: 371 photons, frequency 14.313762 Hz, Z2 80
- FPMB alone: 273 photons, frequency 14.313764 Hz, Z2 119
- Half 1: 289 photons, frequency 14.313766 Hz, Z2 70
- Half 2: 354 photons, frequency 14.313762 Hz, Z2 122
- Ring around the source: 4613 photons, Z2 at the same frequency 2.1
- Pulse profile in 20 bins: 26 37 45 76 67 60 46 50 24 34 18 25 13 19 16 9 20 17 21 21

## Limits
- NuSTAR has only one observation with good enough time resolution. The slowdown rests on RXTE data from 2007, see Corrections.
- The source lies far from the center of the image. NuSTAR measures its position only to about 20 arcsec there. 4XMM J181333.3-175855 is the only 4XMM source within 60 arcsec.
- The distance is unknown. A link to the gamma-ray source HESS J1813-178 or to the star cluster in this region is possible but not shown.
- A slowly accreting neutron star with this period is unlikely, because the slowdown is large and Chandra saw the same brightness in 2006 and 2016.

## Confidence
- **The pulsation is real:** very high.
- **Rotating neutron star:** very high.
- **Young, rotation-powered pulsar:** likely.
- **Not known before:** likely, with the gaps named above.

## What would help now
A new observation with NICER or XMM-Newton in fast mode, pointed at the source, would confirm the slowdown. A radio search at this period and a gamma-ray search in the Fermi data could follow.

## Corrections

- **2026-12-30:** The pulse is also in RXTE data of 16 to 20 November 2007 (proposal 93022, 134,000 s, field center 0.36 degrees away). A search from 14.3 to 14.8 Hz finds 14.329824 Hz, power 63.9, chance about 4e-8. My own separate code finds the same frequency as the strongest signal of that range, power 49.
- **2026-12-30:** The frequency fell by 2.84e-11 Hz per second between 2007 and 2025. The four days of 2007 alone give (2.9 +- 0.4)e-11, independently. With the usual assumptions this means a characteristic age of about 8000 years, a spin-down power of 1.6e37 erg/s and a magnetic field of 3e12 gauss: a young, energetic pulsar.
- **2026-12-30:** Against it: in 23 RXTE epochs of 2009 to 2011 the pulse is weaker than expected (75.5 where 46 is noise and about 145 was expected). The reason is unknown. RXTE cannot locate the pulse, so the link between both observations rests on frequency and slowdown.
