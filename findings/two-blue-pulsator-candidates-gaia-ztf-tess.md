---
id: two-blue-pulsator-candidates-gaia-ztf-tess
name: 2 blue pulsator candidates with a 55-minute pulse and three shorter cycles
short_description: TESS sees a sharp pulse every 55 minutes in one star. Both ZTF colours recover three close periods in the other field.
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
viewer: data-plot
images:
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/two-blue-pulsator-candidates-gaia-ztf-tess/folds.webp
  figure_caption: A shows one cycle in each survey, with separate phase origins. B shows each signal in ZTF g and r after
    subtracting the other two. Lines connect bin medians.
reproduce:
  command: python3 findings/code/two-blue-pulsator-candidates-gaia-ztf-tess/check.py
  files:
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
viewer_data:
  # graph drawn from findings/code/two-blue-pulsator-candidates-gaia-ztf-tess/photometry.csv
  plot:
    mode: "phase"
    x_label: "Phase"
    y_label: "Relative brightness (mag)"
    series:
    - label: "ZTF red (binned)"
      color: "#1d4ed8"
      style: "points"
      points: [[-0.48605147, 0.0221772, 0.00359], [-0.4622943, 0.00267745, 0.00551], [-0.4370516, -0.00386045, 0.004], [-0.40979022, -0.0103573, 0.00388], [-0.38290164, -0.0108805, 0.0049], [-0.3614758, -0.0120254, 0.00397], [-0.33645627, -0.0152793, 0.00543], [-0.31225611, -0.00510355, 0.00462], [-0.2868988, -0.0154772, 0.00385], [-0.26058366, -0.00754405, 0.00451], [-0.23643569, -0.026711, 0.00398], [-0.21301436, -0.0189747, 0.00477], [-0.18806752, -0.019483, 0.00409], [-0.16276772, -0.0195871, 0.00466], [-0.13888435, -0.0210595, 0.00374], [-0.11435017, -0.0154948, 0.0045], [-0.08879886, -0.0200395, 0.00363], [-0.062639934, -0.02488, 0.00372], [-0.036588939, -0.0075412, 0.0054], [-0.011186248, -0.0171738, 0.00326], [0.010297414, -0.0192041, 0.00352], [0.038196319, -0.0210766, 0.00362], [0.063228892, -0.0109315, 0.00333], [0.085367614, -0.00427865, 0.00364], [0.11248357, -0.0042491, 0.00455], [0.13786314, 0.0078387, 0.00442], [0.16343911, 0.0212465, 0.00592], [0.18620571, 0.018951, 0.00545], [0.21252318, 0.0350418, 0.00479], [0.23772084, 0.0680721, 0.00588], [0.26372249, 0.0813003, 0.00507], [0.28731637, 0.100955, 0.00473], [0.31355911, 0.128666, 0.00537], [0.33442669, 0.146681, 0.0042], [0.36084291, 0.149398, 0.00574], [0.3868256, 0.152626, 0.00633], [0.41215591, 0.12068, 0.00538], [0.43871294, 0.0830865, 0.00624], [0.46435387, 0.0495705, 0.00413], [0.48922368, 0.0335407, 0.00448]]
---
## Plain-language summary

One star brightens sharply every 55 minutes. In the second field, three cycles overlap. Green and red observations recover the same three periods, although they disagree on which is strongest.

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

## Methods and prior records

We used floating-mean Lomb–Scargle searches from 1 to 100 cycles per day for Gaia and ZTF and from 1 to just below each TESS sector’s cadence Nyquist frequency. We refitted amplitudes and phases at all previous frequencies at each subtraction. Extra digits reproduce folds. We checked Gaia variability fields, archived VSX searches and Skydex reports.

## Corrections

2026-12-28. The observations do not establish a steady period decrease in A. Unresolved close frequencies could affect the apparent amplitudes in B.

2026-12-30. The report now presents the independent period searches and folded light curves for both fields.
