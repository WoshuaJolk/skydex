---
id: vela-x-1-orbit-shrinking
name: "The Orbit of Vela X-1 Has Shrunk Since the 1980s"
short_description: "A neutron star's 9-day orbit now runs almost five hours ahead of its 1980s clock"
claim: "The 8.96-day orbit of the X-ray pulsar Vela X-1 is shrinking, on average by Pdot/P = (-0.77 +/- 0.10) x 10^-6 per year, or Pdot = (-1.89 +/- 0.24) x 10^-8 day per day. This comes from ten published pulse-timing epochs (1975 to 2003) and six new ones that we measured in the Fermi/GBM pulse frequencies (2008 to 2026). Eclipse times from 1972 to 2026 give -0.81 +/- 0.08 on their own. Earlier work to 2009 found -0.1 +/- 0.3, consistent with no change. Whether the change is steady is open."
claim_type: measurement
kind: compact-object-binary
uat:
  - "High mass x-ray binary stars"
  - "Eclipsing binary stars"
  - "Orbital evolution"
  - "Pulsars"
moving: false
coords:
  ra_deg: 135.52856
  dec_deg: -40.55465
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "Vela X-1"
  - "4U 0900-40"
  - "GP Vel"
  - "HD 77581"
  - "Gaia DR4 5620657678322625920"
summary_rows:
  - label: "Change of the orbital period, from pulses"
    value: "-0.77 +/- 0.10 per million years"
    dim: "fraction of the period; 1975 to 2026"
  - label: "The same, from eclipses"
    value: "-0.81 +/- 0.08 per million years"
    dim: "1972 to 2026"
  - label: "Orbit ahead of its 1980 to 1992 clock"
    value: "4.8 hours"
    dim: "mean of 2023 to 2026"
  - label: "Orbital period"
    value: "8.96441 to 8.96420 days"
    dim: "mean of 1980 to 1992, and of 2008 to 2026"
reproduce:
  command: "python3 findings/code/vela-x-1-orbit-shrinking/check.py"
  files:
    - path: findings/code/vela-x-1-orbit-shrinking/chart.csv
      label: The numbers in the chart
    - path: findings/code/vela-x-1-orbit-shrinking/check.py
      label: "Recomputes every number from the tables (Python with numpy, a second)"
    - path: findings/code/vela-x-1-orbit-shrinking/old_epochs.csv
      label: "Published pulse and eclipse times, as collected by Falanga et al. (2015)"
    - path: findings/code/vela-x-1-orbit-shrinking/local_epochs.csv
      label: "Second set of old pulse times, taken from the original papers"
    - path: findings/code/vela-x-1-orbit-shrinking/asm_bat_eclipses.csv
      label: "Eclipse times from RXTE/ASM and Swift/BAT with a second method"
    - path: findings/code/vela-x-1-orbit-shrinking/measure_asm.py
      label: "Makes the second eclipse table (numpy, scipy, astropy, about a minute)"
    - path: findings/code/vela-x-1-orbit-shrinking/gbm_epochs.csv
      label: "Six new pulse-timing epochs from Fermi/GBM"
    - path: findings/code/vela-x-1-orbit-shrinking/bat_eclipses.csv
      label: "Eight new eclipse times from Swift/BAT"
    - path: findings/code/vela-x-1-orbit-shrinking/control_oao1657.csv
      label: "Control: OAO 1657-415, a pulsar with a known shrinking orbit"
    - path: findings/code/vela-x-1-orbit-shrinking/false_periods.csv
      label: "Control: the same fit at 55 wrong periods"
    - path: findings/code/vela-x-1-orbit-shrinking/measure_gbm.py
      label: "Makes the GBM tables (numpy, astropy, under a minute)"
    - path: findings/code/vela-x-1-orbit-shrinking/measure_bat.py
      label: "Makes the BAT table (numpy, under a minute)"
  data_inputs: "Pulse-frequency histories of Vela X-1 and OAO 1657-415 from the Fermi/GBM pulsar pages (files of 2026-12-21), and the Swift/BAT single-pointing light curve of Vela X-1 (file of 2026-10-21); and the RXTE/ASM colour light curve of 1996 to 2011. They are public and not attached."
credit:
  observed_by: "NASA Fermi/GBM; NASA Swift/BAT; RXTE/ASM; the earlier missions listed in old_epochs.csv"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "GBM pulse frequencies and the 2021 orbit are by the GBM Accreting Pulsars Program (P. A. Jenke; Malacaria et al. 2020, arXiv:2004.00051). The older times were collected by Falanga et al. (2015, arXiv:1502.07126). Fit by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Fermi/GBM; Swift/BAT; RXTE/ASM"
  release: "GBM pulsar histories of 2026-12-21; BAT transient monitor of 2026-10-21"
  usage_rules: "Public NASA data."
known_check:
  date: "2027-01-01"
  sources:
    - "arXiv by name and by topic, 2027-01-01 (10 searches)"
    - "SIMBAD paper list for Vela X-1 since 2016 (351 papers, mirror simbad.idia.ac.za), by title"
    - "Zenodo by name; one general web search"
    - "Skydex list of findings and full text of the entries"
    - "Full text of Falanga et al. (2015), Kretschmar et al. (2021), Schaefer (2025), Kreykenbohm et al. (2008) and the Fermi/GBM page; the original papers of Rappaport (1976, 1980), van der Klis and Bonnet-Bidaud (1984), Deeter et al. (1987) and Bildsten et al. (1997)"
    - "arXiv abstracts of the 86 papers since 2015 that name the system, 2027-01-01"
    - "Gaia DR4 table nss_masses: no row"
  result: "We found no measured shrinking of this orbit. Falanga et al. (2015) give Pdot/P = (-0.1 +/- 0.3) x 10^-6 per year from eclipses to 2009. An early report of a growing period, (+21 +/- 6) x 10^-6 per year for 1975 to 1982 (van der Klis and Bonnet-Bidaud 1984), was not borne out by Deeter et al. (1987), who give +9.0 +/- 5.3. Kretschmar et al. (2021) call the orbit very stable with no sign of decay, and Schaefer (2025) uses the 2015 result. The GBM page lists a preliminary orbit of 2021 with a shorter period and Pdot set to zero. NASA ADS and conference abstracts could not be searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/vela-x-1-orbit-shrinking/chart.csv", "x": "year", "y": ["pulses", "eclipses"], "line": ["curve", "constant"], "err": "error"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Arrival against the 1980 to 1992 clock (days)"
    series:
      - label: "Pulse timing"
        style: points
        points:
          [[1975.86, 0.0466, 0.024], [1976.6, -0.0077, 0.019], [1979.81, -0.0367, 0.021], [1980.11, 0, 0.0036], [1983.2, -0.0065, 0.013], [1992.75, 0, 0.0012], [2003.91, -0.0179, 0.008], [2009.8, -0.061, 0.0039],
           [2012.5, -0.0776, 0.0046], [2015.47, -0.0983, 0.0048], [2018.52, -0.1176, 0.0038], [2021.49, -0.1536, 0.0046], [2025, -0.1985, 0.0041]]
      - label: "Swift/BAT eclipses"
        style: points
        points:
          [[2006.27, -0.0622], [2008.7, -0.0646], [2011.47, -0.0667], [2014.49, -0.0906], [2017.41, -0.1227], [2019.99, -0.142], [2022.42, -0.1528], [2025.71, -0.186]]
      - label: "Shrinking orbit"
        style: line
        points:
          [[1975.86, -0.0159], [1976.6, -0.0135], [1979.07, -0.0065], [1979.81, -0.0047], [1981.53, -0.0012], [1983.2, 0.0014], [1984, 0.0024], [1986.46, 0.0042],
           [1988.93, 0.0044], [1991.39, 0.0029], [1992.75, 0.0013], [1993.85, -0.0004], [1996.32, -0.0053], [1998.78, -0.012], [2001.25, -0.0203], [2003.71, -0.0304],
           [2006.18, -0.0421], [2008.7, -0.0559], [2009.8, -0.0625], [2011.47, -0.0731], [2013.57, -0.0875], [2014.49, -0.0943], [2015.47, -0.1018], [2017.41, -0.1173],
           [2018.5, -0.1264], [2019.99, -0.1395], [2021.49, -0.1533], [2022.42, -0.1622], [2023.42, -0.172], [2025, -0.188], [2025.89, -0.1973]]
      - label: "Constant period of 1980 to 1992"
        style: line
        points:
          [[1975.86, 0], [2025.89, 0]]
---

## Plain-language summary
Vela X-1 is a neutron star that circles a giant star every nine days. Its pulses and its eclipses both show that the orbit is getting shorter: the neutron star now arrives almost five hours earlier than the timing of the 1980s predicts.

## Introduction
Several massive X-ray binaries have measurably shrinking orbits, among them SMC X-1, Cen X-3 and OAO 1657-415. Vela X-1 was the well-known exception: data up to 2009 were consistent with a constant period (Falanga et al. 2015), and a 2021 review called the orbit very stable.

## Methods
GBM removes one fixed orbit from every pulse frequency it publishes. Where the true orbit runs early or late, a wave with the orbital period stays behind, and its size gives the timing error. We fitted this wave in six intervals, together with a straight spin trend in every 27 days. We then fitted a parabola to these six times and the ten older ones. Separately, we measured eclipse centres in the Swift/BAT light curve and fitted them with 14 published eclipse times, leaving a free offset between the two sets.

Two controls used the same pulse code. At 55 wrong periods the fitted shifts scatter as their errors predict (ratio 0.93). For OAO 1657-415 it gives Pdot = (-11.0 +/- 3.8) x 10^-8 day per day; the published value is -9.74 x 10^-8 (Jenke et al. 2012, arXiv:1112.5190).

## Results
The pulses give Pdot/P = -0.77 x 10^-6 per year. A constant period fails (chi-square 493 for 14 degrees of freedom), and the parabola gives 30 for 13. The fitted error is 0.05. We adopt 0.10, which comes from adding 0.01 day to the error of every time and keeps the result at 8 sigma. Leaving out any one time gives -0.69 to -0.87.

The eclipses give -0.81 +/- 0.08, or -0.77 +/- 0.09 without the influential 1975 Copernicus eclipse. The BAT eclipses alone follow the curve fitted to the pulses (chi-square 8 for 7 degrees of freedom, one free offset). Against the 1980 to 1992 period they give 183. We also measured eclipses with a second method in RXTE/ASM (1996 to 2011) and BAT (2005 to 2026). Used alone, with a free offset between the instruments, these give -1.1 +/- 0.3 (chi-square 12 for 15 degrees of freedom; 29 for a constant period). The BAT eclipses come 0.224 day after the pulse reference time, close to the 0.22 to 0.23 day expected from the orbit's shape.

## Discussion
The period divided by its rate of change is 1.3 million years. The commonly used 2008 clock (Kreykenbohm et al.) now predicts eclipses about 0.11 day late.

**Limits.** GBM measures each orbit in about three pieces, so its times depend on the assumed shape of the orbit. Using the 1997 shape gives -0.81, a free offset for GBM -0.79, and a slow turn of the orbit of 0.41 degrees per year -0.72. The older times come from the 2015 collection, where one averaged epoch shares data with others; a second set from the original papers, with each observation used once, also gives -0.77. A clock error of 0.006 day in them (the largest effect of an uncorrected Earth position) changes the result by 0.06 at most. The result needs both old and new data: the old pulse times alone give -0.32 +/- 0.21. GBM alone gives -1.85 +/- 0.40, which is steeper by 2.7 sigma, so the change may not be steady. With 0.01 day added to the errors, a single drop of the period near 2000 to 2005 fits the pulses as well as the parabola; the rate is then only an average.

We do not identify the cause. A motion of the whole system toward us that grew by about 7 km/s in 30 years would look the same. A third body pulling sideways as strongly would have changed the star's motion on the sky by about 0.30 mas per year between the Hipparcos-Gaia average and Gaia; the catalogue of Brandt (2021) shows 0.03 +/- 0.03. Such a body would have to pull almost along our line of sight, which is unlikely but not excluded. Flares in the BAT data were cut at a level chosen after a first, noisier run; with no cut or other cuts the second method gives the same drift.

A new fit to the GBM pulse phases, with the shape of the orbit left free, would be the best next test.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic; other models for separate checks) under the author's direction; the author takes responsibility for all claims.*
