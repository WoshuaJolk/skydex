---
id: two-blue-pulsator-candidates-gaia-ztf-tess
name: 2 blue pulsator candidates with a 55-minute pulse and three shorter cycles
short_description: Eight ZTF seasons show a shift in pulse timing in one star and a switch in the strongest cycle in the other.
claim: We recover a 55.18165-minute signal in Gaia DR4 4291239234350458624. In Gaia DR4 1617269522992413696, separate
  searches of ZTF g and r recover 36.7653, 38.4361 and 40.8240 minutes.
claim_type: candidate sample
kind: short-period pulsator candidates
uat:
- Periodic variable stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
batch_count: 2
coords:
  ra_deg: 294.0994111
  dec_deg: 5.08405072
identifiers:
- Gaia DR4 4291239234350458624
- Gaia DR4 1617269522992413696
- 2MASS J19362387+0505026
- 2MASS J14440455+5936070
summary_rows:
- label: A   One sharp pulse
  value: 55.18165 min
  dim: The second harmonic reaches 58% of the fundamental in TESS sector 81.
- label: B   Three candidate periods
  value: 36.7653, 38.4361, 40.8240 min
  dim: The strongest peak changes between ZTF g and r. Both recover the same three cycles.
- label: B   TESS sectors 48 and 76
  value: 38.423 and 38.439 min
  dim: Both favour the middle period. Sector 50 does not recover it.
- label: A   Pulse timing
  value: Early, then late, then early
  dim: Both ZTF bands show shifts relative to a fixed 55.18165-minute cycle.
- label: B   Stronger cycle since 2021
  value: 38.44 min
  dim: It exceeds the 36.77-minute signal in both filters in all five later seasons.
viewer: figure
images:
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/two-blue-pulsator-candidates-gaia-ztf-tess/folds.webp
  figure_caption: A shows one cycle in each survey, with separate phase origins. B shows each signal in ZTF g and r after
    subtracting the other two. Lines connect bin medians.
reproduce:
  command: python3 findings/code/two-blue-pulsator-candidates-gaia-ztf-tess/check.py
  files:
  - path: findings/code/two-blue-pulsator-candidates-gaia-ztf-tess/seasons.csv
    label: Eight years of pulse arrival times, amplitudes and fit errors in ZTF g and r
  - path: findings/code/two-blue-pulsator-candidates-gaia-ztf-tess/seasons.py
    label: Refit each year and redraw the timing and amplitude figure
  - path: findings/code/two-blue-pulsator-candidates-gaia-ztf-tess/check.py
    label: Search each light curve and recover the three signals separately
  - path: findings/code/two-blue-pulsator-candidates-gaia-ztf-tess/plot.py
    label: Redraw the phase folds with the same time origins
  - path: findings/code/two-blue-pulsator-candidates-gaia-ztf-tess/photometry.csv
    label: Gaia G and ZTF relative brightnesses and errors for both sources
  - path: findings/code/two-blue-pulsator-candidates-gaia-ztf-tess/gaia.csv
    label: Gaia DR4 positions, colours and catalogue frequencies in cycles per day
  - path: findings/code/two-blue-pulsator-candidates-gaia-ztf-tess/README.md
    label: Data selection, time systems and extraction details
  - path: findings/code/two-blue-pulsator-candidates-gaia-ztf-tess/s54.csv
    label: TESS sector 54 relative aperture flux for A
  - path: findings/code/two-blue-pulsator-candidates-gaia-ztf-tess/s81.csv
    label: TESS sector 81 relative aperture flux for A
  - path: findings/code/two-blue-pulsator-candidates-gaia-ztf-tess/s48.csv
    label: TESS sector 48 relative aperture flux for B
  - path: findings/code/two-blue-pulsator-candidates-gaia-ztf-tess/s50.csv
    label: TESS sector 50 relative aperture flux for B
  - path: findings/code/two-blue-pulsator-candidates-gaia-ztf-tess/s76.csv
    label: TESS sector 76 relative aperture flux for B
  data_inputs: Attached relative photometry. Python 3, NumPy, SciPy and Astropy. The optional figure uses Matplotlib
    and Pillow.
credit:
  observed_by: ESA Gaia / DPAC, Zwicky Transient Facility and NASA TESS
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia, ZTF and TESS
  release: Gaia DR4 epoch photometry, ZTF public light curves and TESS full-frame images via MAST TESScut
  usage_rules: Derived light curves and fits with credit to the survey teams and archives.
known_check:
  date: '2026-12-28'
  sources:
  - Gaia DR4 variability fields and the short-timescale table
  - Archived VizieR VSX queries within 4 arcseconds
  - Skydex repository and pull requests, Gaia IDs and coordinate aliases
  result: Gaia lists a different short-timescale frequency for A. We found no earlier report of these specific period
    patterns in the material checked. SIMBAD and OpenAlex checks were incomplete.
reported_to: not yet
---
## Plain-language summary

A brightens sharply every 55 minutes. Its pulses arrived late in 2021 and about 100 seconds early in 2025. In B, two of three overlapping cycles traded places. The 36.77-minute cycle led in 2018 and 2019. The 38.44-minute cycle led in both colours every year from 2021 through 2025.

## Candidate periods

| Star | Gaia DR4 source ID | RA and Dec (degrees) | G (mag) | Candidate cycles (min) |
| --- | --- | --- | --- | --- |
| A | 4291239234350458624 | 294.0994111, +5.0840507 | 15.16 | 55.18165 |
| B | 1617269522992413696 | 221.0189398, +59.6019928 | 16.81 | 36.7653, 38.4361, 40.8240 |

## A sharp 55-minute pulse

Gaia lists a short-timescale frequency of 42.00452042 cycles per day for A, equivalent to 34.28202 minutes. The strongest peak in the full Gaia light curve is instead at 55.18177 minutes. The same pulse appears in two ZTF filters and two TESS sectors.

| A data | Points | Strongest period (min) |
| --- | ---: | ---: |
| Gaia G | 75 | 55.181774 |
| ZTF g | 498 | 55.181619 |
| ZTF r | 1089 | 55.181647 |
| TESS sector 54 | 1767 | 55.182099 |
| TESS sector 81 | 8219 | 55.181308 |

All four ZTF half-series recover the pulse. The later Gaia half favours 36.30 minutes. A sinusoid spans 0.152 mag in Gaia G. In TESS sector 81 the second, third and fourth harmonics reach 58%, 32% and 13% of the fundamental amplitude.

TESS blends A with a neighbour 3.34 arcseconds away, 3.8 G magnitudes fainter. Resolving the pulse would test its origin.

## Three cycles in the second star

Each ZTF filter chose its own peaks as we removed successive signals.

| B data | Points | First peak (min) | Second (min) | Third (min) |
| --- | ---: | ---: | ---: | ---: |
| ZTF g | 1081 | 38.436131 | 36.765312 | 40.823964 |
| ZTF r | 1153 | 36.765281 | 38.436116 | 40.823962 |
| ZTF i | 432 | 38.436102 | 36.765274 | 38.473262 |

Both g and r recover 40.824 minutes after fitting the two stronger cycles. Only those two recur in i. Gaia G favours 36.765334 minutes, with a competing peak near 38.4735 minutes after subtraction. TESS sectors 48 and 76 favour 38.42293 and 38.43858 minutes. Sector 50 does not. Whether all three signals come from one star remains open.

## What changed over eight ZTF seasons?

![Pulse timing in A and the difference between the two strongest semi-amplitudes in B](findings/assets/two-blue-pulsator-candidates-gaia-ztf-tess/trends.webp)

**A · Pulse timing.** Positive offsets indicate late arrivals relative to a 55.18165-minute template.

| Season | ZTF g offset (s) | ZTF r offset (s) |
| --- | ---: | ---: |
| 2018 | −44 ± 15 | −41 ± 8 |
| 2021 | +57 ± 7 | +38 ± 11 |
| 2025 | −102 ± 9 | −94 ± 17 |

Relative to the fixed template, pulses arrived early in 2018, late in 2021 and early again in 2025. A quadratic fit gives an apparent shortening of about 2 ms per year. That coefficient depends on the assumed model. These timing offsets alone do not establish a steady intrinsic period change. A light-travel-time explanation would predict a common delay across harmonics and radial velocities consistent with the time derivative of that delay. Changes in pulse shape and timing systematics also merit checks.

**B · Which cycle dominates?** In 2018 the shorter cycle led by 13.0 ± 2.7 millimagnitudes in g and 12.5 ± 2.0 in r, comparing semi-amplitudes. In 2021 the longer cycle led by 17.1 ± 3.0 and 8.7 ± 2.7 respectively. The last r season has only 26 points. We fitted the three resolved cycles together each season. The amplitude reversal concerns the 36.77- and 38.44-minute components. Additional unresolved frequencies very close to either component could produce slow beating that mimics intrinsic amplitude changes.

## Methods and prior records

We used floating-mean Lomb–Scargle searches from 1 to 100 cycles per day for Gaia and ZTF and from 1 to just below each TESS sector’s cadence Nyquist frequency. We refitted amplitudes and phases at all previous frequencies at each subtraction. Extra digits reproduce folds. We checked Gaia variability fields, archived VSX searches and Skydex reports.

**28 December 2026 update.** For A, each year has a free shift, scale and baseline against a five-harmonic template per filter. A separate quadratic phase fit to all individual measurements gives the apparent drift. For B, we fitted three fixed periods together each year. Formal errors omit template uncertainty and shared systematics.

Run `python3 findings/code/two-blue-pulsator-candidates-gaia-ztf-tess/seasons.py` to reproduce the seasonal table and figure. The original period searches and observations are unchanged.

## Corrections

2026-12-28 — I replaced the implied steady period decrease in A with the measured pattern of timing offsets. For B, I clarified that slow beating would require additional close frequencies. The period measurements are unchanged.
