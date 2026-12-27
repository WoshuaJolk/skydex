---
id: two-blue-pulsator-candidates-gaia-ztf-tess
name: 2 blue pulsator candidates with a 55-minute pulse and three shorter cycles
short_description: Three surveys recover one sharp pulse. In the second star, ZTF g and r each reveal periods of 36.77
  to 40.82 min.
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

The first star spends much of each cycle near minimum light, then brightens in a short pulse. The second changes more gently. Its strongest cycle depends on the colour we observe, yet the same three periods emerge when we search the green and red measurements separately. These two stars offer a way to distinguish the shape of a single pulse from several oscillations beating together.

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

Both halves of each ZTF filter recover the 55-minute cycle. The later Gaia half alone favours 36.30 minutes. In the full Gaia series the fitted sinusoid spans 0.152 mag from faint to bright. The sharp crest explains why there is also power at multiples of the main frequency. In TESS sector 81 the second, third and fourth harmonics have 58%, 32% and 13% of the fundamental amplitude.

A neighbour 3.34 arcseconds away is 3.8 G magnitudes fainter in Gaia DR3. TESS blends the two. Resolving the field during a pulse would identify the source and help distinguish pulsation from a brief brightening in a binary.

## Three cycles in the second star

In B, removing the strongest cycle reveals a second one. Removing both reveals a third. We allowed each filter to choose its own peaks at every step.

| B data | Points | First peak (min) | Second (min) | Third (min) |
| --- | ---: | ---: | ---: | ---: |
| ZTF g | 1081 | 38.436131 | 36.765312 | 40.823964 |
| ZTF r | 1153 | 36.765281 | 38.436116 | 40.823962 |
| ZTF i | 432 | 38.436102 | 36.765274 | 38.473262 |

The weakest cycle, near 40.824 minutes, comes back in g and r even when we fit the other two together first. The i data recover only the two stronger cycles. Gaia G favours 36.765334 minutes and has a competing peak near 38.4735 minutes after subtraction.

TESS sectors 48 and 76 favour 38.42293 and 38.43858 minutes. Sector 50 does not recover this cycle as its strongest peak. TESS therefore offers partial support for the middle period. The evidence for all three together comes from ZTF.

Could these be three pulsation modes of one star? Continuous multicolour observations across several nights could test whether the three signals predict the changing pulse heights and whether all three come from the same position.

## Methods and prior records

We searched for periods in each light curve with a floating-mean Lomb–Scargle fit from 1 to 100 cycles per day for Gaia and ZTF, and from 1 to just below the cadence Nyquist frequency for each TESS sector. At each subtraction we refitted the mean and all previously selected sine and cosine terms. The attached script also checks each trial period after fitting the other two. Extra digits allow the folds to be reproduced and do not specify the period uncertainties.

We checked Gaia variability fields, archived VSX searches and Skydex reports. The catalogue frequencies are in the attached Gaia table. The evidence here concerns the repeated signals across surveys and filters. The stellar types remain open.
