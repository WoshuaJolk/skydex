---
id: andromeda-x-ray-pulsar-394-ms
name: "0.394-second X-ray pulsar in the Andromeda galaxy (RX J0043.1+4112)"
short_description: "A neutron star in Andromeda that turns 2.5 times a second and has been speeding up since at least 2000"
claim: "The dipping X-ray source RX J0043.1+4112 in M31, known since 2004 for its 107-minute orbit, pulses every 0.394443 s (January 2017) and is therefore an accreting neutron star, the third in M31 with a known spin. XMM-Newton and Chandra photons of 2000 to 2024 follow one circular orbit of 0.130 ± 0.002 light-seconds and one steady spin-up of (1.761 ± 0.009)e-12 Hz/s, and the orbital period grows on a time scale of about 3 million years."
claim_type: new discovery
status: candidate
kind: neutron-star
uat:
  - Pulsars
  - Low-mass x-ray binary stars
  - Neutron stars
  - Andromeda Galaxy
moving: false
discoverer: "Franco Ranzoni (@francoranzoni-web)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: "findings/assets/andromeda-x-ray-pulsar-394-ms/cutout.webp"
  cutout_label: "XMM-Newton X-ray picture, ten visits of 2009 to 2013 added (red 0.5-1, green 1-2, blue 2-12 keV)"
  fov_arcsec: 780
coords:
  ra_deg: 10.786029
  dec_deg: 41.213350
  epoch_mjd: null
identifiers:
  - "RX J0043.1+4112"
  - "XMMU J004308.6+411247"
  - "CXOM31 J004308.6+411248"
summary_rows:
  - label: Spin period
    value: "0.394443 ± 0.000001 s"
    dim: "21 January 2017; 0.394584 s in mid-2000 and 0.394374 s in 2024 on the trend"
  - label: Spin-up
    value: "(1.761 ± 0.009)e-12 Hz/s"
    dim: "44 visits, 2000 to 2024; time scale 46,000 years"
  - label: Orbital period
    value: "6432.931 ± 0.001 s (107.2 min)"
    dim: "At MJD 57774.5; growing by (5.3 ± 0.6)e-11 s/s from the pulse and (7.0 ± 0.6)e-11 s/s from the dips"
  - label: Ascending node
    value: "MJD 57774.5291 ± 0.0004"
    dim: "Terrestrial Time at the centre of the Solar System; circular orbit"
  - label: Size of the orbit
    value: "0.130 ± 0.002 light-seconds"
    dim: "Projected; mass function (4.3 ± 0.2)e-4 solar masses"
  - label: Companion
    value: "0.10 to 0.21 solar masses"
    dim: "For an orbit seen edge on to one tilted 30 degrees, and an assumed neutron star of 1.4 solar masses"
  - label: Pulsed swing
    value: "53% of the mean brightness"
    dim: "XMM-Newton, 0.2 to 12 keV"
  - label: X-ray luminosity
    value: "About 1.4e37 erg/s"
    dim: "Mean XMM-Newton pipeline flux 1.9e-13 erg/cm²/s (0.2 to 12 keV) at 776 kpc"
viewer_data:
  plot:
    made_from: {"file": "findings/code/andromeda-x-ray-pulsar-394-ms/spin_history.csv", "x": "year", "y": ["xmm_newton_ms", "chandra_ms"], "line": ["line_ms"], "err": "error_ms"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Time for one turn (ms)"
    series:
      - label: "XMM-Newton, single visits"
        style: points
        points:
          [[2000.48, 394.5853, 0.0013], [2001.49, 394.5744, 0.0013], [2002.02, 394.5704, 0.0013], [2004.54, 394.5477, 0.0014], [2004.55, 394.5474, 0.0018], [2004.55, 394.5489, 0.0014], [2007, 394.5262, 0.0015], [2007.99, 394.5187, 0.0014],
           [2008.02, 394.519, 0.0013], [2008.1, 394.5193, 0.0015], [2008.54, 394.515, 0.0015], [2009, 394.5103, 0.0015], [2009.02, 394.5109, 0.0015], [2009.1, 394.5112, 0.0014], [2009.99, 394.5, 0.0015], [2010.04, 394.5016, 0.0018],
           [2010.98, 394.4926, 0.0013], [2011.01, 394.4926, 0.0013], [2011.04, 394.4926, 0.0014], [2011.07, 394.4923, 0.0014], [2011.09, 394.4926, 0.0014], [2011.99, 394.4857, 0.0016], [2012.02, 394.4848, 0.0017], [2012.04, 394.4835, 0.0015],
           [2012.06, 394.4832, 0.0016], [2012.6, 394.481, 0.0014], [2016.04, 394.4527, 0.0014], [2016.11, 394.4543, 0.0028], [2017.06, 394.4428, 0.0013]]
      - label: "Chandra, visits of a few years added"
        style: points
        points:
          [[2004.43, 394.5496], [2007.5, 394.5234], [2009.29, 394.5085], [2011.65, 394.4887], [2024.06, 394.3784]]
      - label: "Trend from XMM-Newton alone"
        style: line
        points:
          [[2000, 394.5874], [2025, 394.3741]]
reproduce:
  command: "python3 findings/code/andromeda-x-ray-pulsar-394-ms/analyze.py"
  files:
    - path: findings/code/andromeda-x-ray-pulsar-394-ms/spin_history.csv
      label: The numbers in the chart
    - path: findings/code/andromeda-x-ray-pulsar-394-ms/analyze.py
      label: One script for the orbit, the spin, the controls and the chart (numpy only)
    - path: findings/code/andromeda-x-ray-pulsar-394-ms/README.md
      label: What each table holds
    - path: findings/code/andromeda-x-ray-pulsar-394-ms/xmm_photons_a.csv
      label: XMM-Newton photons, 2000 to January 2009
    - path: findings/code/andromeda-x-ray-pulsar-394-ms/xmm_photons_b.csv
      label: XMM-Newton photons, after January 2009 to 2017
    - path: findings/code/andromeda-x-ray-pulsar-394-ms/chandra_photons.csv
      label: Chandra photons, 2001 to 2024
    - path: findings/code/andromeda-x-ray-pulsar-394-ms/nustar_photons.csv
      label: NuSTAR photons, 2015 to 2018
    - path: findings/code/andromeda-x-ray-pulsar-394-ms/visits.csv
      label: The 113 visits with observation numbers
    - path: findings/code/andromeda-x-ray-pulsar-394-ms/orbit_clock.csv
      label: Timing of the orbit from the pulse and from the dips
  repo: null
  data_inputs: "Public event files of XMM-Newton, Chandra and NuSTAR at NASA's HEASARC, by the observation numbers in visits.csv"
credit:
  observed_by: "ESA XMM-Newton (programmes of W. Pietsch, M. Henze, R. Barnard, N. Schartel, M. Watson, K. Mason, A. Hornschemeier and M. Yukita); NASA Chandra (programmes of W. Pietsch, P. Predehl, J. Irwin, M. Garcia and P. Kaaret); NASA NuSTAR"
  measured_by: "Franco Ranzoni, with Claude (Anthropic), from the public event files"
  found_by: "Franco Ranzoni, with Claude (Anthropic) used for the search, measurements and write-up"
data:
  survey: "XMM-Newton; Chandra; NuSTAR"
  release: "XMM-Newton Science Archive pipeline products, Chandra Data Archive level 2 events and NuSTAR cleaned events, read through HEASARC on 2 January 2027"
  usage_rules: "Public archive data. Based on observations obtained with XMM-Newton, an ESA science mission with instruments and contributions directly funded by ESA Member States and NASA, and on data from the Chandra Data Archive and the NuSTAR mission."
known_check:
  date: "2027-01-02"
  sources: ["SIMBAD (18 papers on the source)", "arXiv, listings to 1 January 2027", "ATNF Pulsar Catalogue 2.9.0", "Zenodo", "GitHub code search", "Skydex, by position and name", "web search"]
  result: "The source, its dips and its 107-minute orbit have been known since 2004 (Mangano, Israel and Stella). No earlier report of a pulsation or spin period was found; a list of September 2026 (arXiv:2609.10699) still has two accreting pulsars in M31, neither of them this one. Not checked: the full list of beats of the EXTraS project, which we could not open, and unpublished work."
reported_to: "not yet"
---
## Plain-language summary
In the Andromeda galaxy, a neutron star, the crushed core of a dead star, turns 2.5 times a second while it pulls gas off a small companion that circles it every 107 minutes. The orbit smears the pulse and so hid it in public data since 2000; once the orbit is taken out, the pulse shows the star turning steadily faster for 24 years.

## Introduction
RX J0043.1+4112 has been known since 2004 for dips in its X-ray light every 107 minutes (Mangano, Israel and Stella, astro-ph/0401299), the sign of a tight pair of stars, but no spin was reported. M31 had two known accreting pulsars, with spins of 1.2 s (Esposito et al., arXiv:1512.00467) and 3.0 s (Rodríguez Castillo et al., arXiv:1804.10858).

## Methods
The source came up in a search of the whole XMM-Newton archive for regular pulses. We moved the photons of 49 XMM-Newton visits to the centre of the Solar System, gave each photon its chance of coming from this source, and fitted one circular orbit and one steadily changing spin to all visits. This result alone then fixed the pulse and the orbit for a test on 59 Chandra visits, with nothing adjusted; 600 wrong frequencies, and the right one with the orbit left in, served as controls.

## Results
Chandra confirms the prediction. The strengths of its visits add up to 327 where noise gives 118 (chance about 10⁻²¹); the best wrong frequency reaches 166, and the right one with the orbit left in 122. In the 11 visits of 2021 to 2024, years after our last XMM-Newton visit, the sum is 63 where noise gives 22. NuSTAR shows the pulse in January 2017 and January 2018 (4 and 0 of 2,000 wrong frequencies do as well); its other three visits hold too few photons. A white dwarf cannot turn this fast. The spin-up needs an infall that shines with at least 1.6e37 erg/s, close to the 1.4e37 erg/s seen at Andromeda's distance, so the star feeds on its companion and is not a nearer one in front of the galaxy.

| | Growth of the orbital period | Time scale |
|---|---|---|
| From the pulse | (5.3 ± 0.6)e-11 s/s | 3.9 million years |
| From the dips | (7.0 ± 0.6)e-11 s/s | 2.9 million years |

## Discussion
The spin wanders by about 10 microhertz around the straight trend. A distant third star could imitate the growth of the orbit, and the mass of the neutron star is assumed, not measured. Twenty of the 49 XMM-Newton visits are too short or too faint to show the pulse by themselves. The closest known relative is 4U 1822-37 in our own galaxy, with a 0.59-second spin and a growing 5.6-hour orbit (arXiv:1007.1731). One new XMM-Newton or NuSTAR visit of a full day would test everything at once: the trend predicts the spin period to about two microseconds.
