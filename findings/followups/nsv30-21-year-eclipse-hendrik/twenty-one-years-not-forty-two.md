---
parent: nsv30-21-year-eclipse-hendrik
id: twenty-one-years-not-forty-two
title: "NSV 30: three independent checks support 21.25 years, not 42.5, and the next eclipse should start in late 2039"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The entry could not fully exclude 42.5 years. Good plates never miss this star outside eclipses (0 of 532), so the plate of 1912 without it counts. The NSVS catalogue has the star 0.35 mag too faint in 1999/2000, with 5 times its normal amplitude. Both need the 21-year eclipses."
reproduce:
  command: cd findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two && sh fetch.sh && python3 dfetch.py && python3 praw.py && python3 nights.py && python3 shallow.py && python3 clock.py && python3 each.py && python3 pick.py && xargs -P 6 -L 1 sh cal.sh < cal.txt && python3 nsvs.py
  files:
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/fetch.sh
      label: "Gets the ASAS-SN and NSVS data"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/asn.py
      label: "ASAS-SN nights"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/dfetch.py
      label: "Gets the plate data of the comparison stars"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/praw.py
      label: "Gets all plates of the star"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/nights.py
      label: "Star and comparison stars on each plate"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/plates_used.csv
      label: "Output table of nights.py"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/shallow.py
      label: "How often the star is missing outside eclipses"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/shallow.txt
      label: "Output of shallow.py"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/clock.py
      label: "Eclipse shape from ASAS-SN laid over all plates; period search"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/clock.txt
      label: "Output of clock.py"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/each.py
      label: "Time of each old eclipse alone"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/each.txt
      label: "Output of each.py"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/pick.py
      label: "Chooses the NSVS calibration stars"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/cal.sh
      label: "Gets Gaia brightness of one calibration star"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/nsvs.py
      label: "Expected NSVS brightness without an eclipse"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/nsvs.txt
      label: "Output of nsvs.py"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/e_gaia.csv
      label: "Gaia points of the entry, used again"
    - path: findings/followups/nsv30-21-year-eclipse-hendrik/code/twenty-one-years-not-forty-two/e_ztf_g.csv
      label: "ZTF points of the entry, used again"
  data_inputs: "DASCH DR7 Harvard plates (Starglass); ASAS-SN Sky Patrol V3; NSVS red variable catalogue (Wozniak et al. 2004); Gaia DR3 (IRSA copy); Gaia and ZTF points of the entry"
plot:
  mode: scatter
  x_label: "Years from the middle of the eclipse (period 21.28 years)"
  y_label: "Blue magnitude on the plates (down = fainter); ASAS-SN g moved by 0.85"
  series:
    - label: "ASAS-SN g, 2018 to 2022"
      color: "#16a34a"
      style: points
      points:
        - [-1.37, 13.94]
        - [-1.337, 13.95]
        - [-1.281, 14.04]
        - [-1.239, 14.22]
        - [-1.167, 14.75]
        - [-1.123, 14.93]
        - [-1.069, 15.25]
        - [-1.003, 15.39]
        - [-0.955, 15.58]
        - [-0.901, 16.5]
        - [-0.841, 17.44]
        - [-0.797, 17.91]
        - [-0.727, 17.83]
        - [-0.674, 17.77]
        - [-0.625, 17.65]
        - [-0.388, 16.83]
        - [-0.332, 17.34]
        - [-0.294, 17.44]
        - [-0.229, 17.54]
        - [-0.174, 17.56]
        - [-0.128, 17.58]
        - [-0.069, 17.4]
        - [0.005, 17.61]
        - [0.044, 17.57]
        - [0.092, 17.6]
        - [0.163, 17.43]
        - [0.214, 17.48]
        - [0.258, 17.39]
        - [0.603, 17.14]
        - [0.67, 16.87]
        - [0.709, 16.87]
        - [0.77, 17.23]
        - [0.826, 17.3]
        - [0.885, 17.26]
        - [0.934, 16.91]
        - [0.994, 16.11]
        - [1.046, 15.7]
        - [1.105, 14.89]
        - [1.159, 14.66]
        - [1.21, 14.44]
        - [1.27, 14.33]
        - [1.322, 14.28]
        - [1.373, 14.08]
        - [1.421, 14.15]
        - [1.596, 13.83]
        - [1.657, 13.85]
        - [1.715, 13.9]
        - [1.77, 13.86]
        - [1.827, 13.71]
        - [1.879, 13.68]
        - [1.936, 13.77]
        - [1.995, 13.75]
        - [2.046, 13.7]
        - [2.103, 13.7]
        - [2.156, 13.68]
        - [2.214, 13.72]
        - [2.29, 13.83]
        - [2.33, 13.77]
        - [2.382, 13.72]
        - [2.418, 13.79]
        - [2.6, 13.75]
        - [2.663, 13.74]
        - [2.71, 13.77]
        - [2.772, 13.76]
        - [2.828, 13.7]
        - [2.878, 13.74]
        - [2.942, 13.74]
        - [2.996, 13.79]
        - [3.049, 13.72]
        - [3.107, 13.62]
        - [3.161, 13.7]
    - label: "Harvard plates, star seen"
      color: "#6b7280"
      style: points
      points:
        - [-3.036, 14.07]
        - [-2.925, 13.59]
        - [-2.838, 13.85]
        - [-2.62, 14.12]
        - [-2.619, 13.76]
        - [-2.556, 13.57]
        - [-2.4, 13.41]
        - [-2.376, 13.49]
        - [-2.373, 13.48]
        - [-2.31, 13.76]
        - [-2.239, 13.86]
        - [-2.231, 14.0]
        - [-2.203, 13.67]
        - [-2.157, 14.14]
        - [-2.132, 13.77]
        - [-2.047, 13.74]
        - [-1.874, 13.6]
        - [-1.866, 13.65]
        - [-1.702, 14.01]
        - [-1.565, 13.68]
        - [-1.497, 13.41]
        - [-1.497, 13.8]
        - [-1.469, 14.06]
        - [-1.346, 14.01]
        - [-1.346, 14.06]
        - [-1.254, 13.82]
        - [-1.253, 13.98]
        - [-1.169, 14.27]
        - [-1.095, 14.04]
        - [-1.024, 14.1]
        - [-0.823, 15.34]
        - [-0.818, 15.32]
        - [1.115, 14.86]
        - [1.118, 15.07]
        - [1.134, 14.96]
        - [1.214, 14.77]
        - [1.287, 14.56]
        - [1.288, 13.9]
        - [1.29, 14.4]
        - [1.29, 14.49]
        - [1.329, 13.92]
        - [1.332, 14.07]
        - [1.375, 14.06]
        - [1.435, 14.15]
        - [1.499, 14.01]
        - [1.501, 13.8]
        - [1.564, 14.29]
        - [1.567, 14.25]
        - [1.606, 13.92]
        - [1.668, 13.91]
        - [1.668, 14.04]
        - [1.734, 13.74]
        - [1.762, 13.87]
        - [1.789, 13.76]
        - [1.789, 13.89]
        - [1.791, 14.21]
        - [1.797, 13.72]
        - [1.8, 13.9]
        - [1.805, 13.73]
        - [1.806, 13.67]
        - [1.806, 13.7]
        - [1.811, 13.68]
        - [1.819, 13.7]
        - [1.819, 13.73]
        - [1.819, 13.81]
        - [1.819, 13.83]
        - [1.821, 13.89]
        - [1.822, 13.72]
        - [1.835, 13.67]
        - [1.841, 13.63]
        - [1.849, 13.73]
        - [1.849, 13.77]
        - [1.849, 13.8]
        - [1.849, 14.03]
        - [1.852, 13.8]
        - [1.852, 14.05]
        - [1.882, 13.67]
        - [1.969, 13.57]
        - [2.101, 13.71]
        - [2.109, 13.89]
        - [2.117, 13.55]
        - [2.161, 13.59]
        - [2.172, 13.59]
        - [2.188, 13.52]
        - [2.191, 13.36]
        - [2.191, 13.51]
        - [2.191, 13.53]
        - [2.191, 13.69]
        - [2.194, 13.49]
        - [2.194, 13.56]
        - [2.197, 13.44]
        - [2.238, 13.72]
        - [2.249, 14.19]
        - [2.426, 13.45]
        - [2.457, 13.75]
        - [2.471, 13.71]
        - [2.547, 13.76]
        - [2.558, 13.88]
        - [2.566, 13.72]
        - [2.674, 13.66]
        - [2.782, 13.78]
        - [2.853, 13.97]
        - [2.927, 13.86]
        - [3.013, 13.85]
        - [3.078, 13.48]
        - [3.177, 13.56]
        - [3.182, 13.57]
    - label: "Harvard plates, star missing (limit)"
      color: "#7c3aed"
      style: points
      points:
        - [-0.984, 13.95]
        - [-0.891, 14.84]
        - [-0.793, 15.05]
        - [-0.78, 13.78]
        - [-0.694, 14.54]
        - [-0.662, 15.38]
        - [-0.607, 14.64]
        - [-0.524, 14.91]
        - [-0.506, 15.26]
        - [-0.503, 15.43]
        - [-0.445, 14.69]
        - [-0.443, 14.83]
        - [-0.443, 14.94]
        - [-0.424, 14.48]
        - [-0.424, 14.97]
        - [-0.369, 15.0]
        - [-0.363, 14.46]
        - [-0.298, 15.3]
        - [-0.219, 14.77]
        - [-0.053, 14.13]
        - [0.053, 13.96]
        - [0.059, 14.71]
        - [0.086, 15.11]
        - [0.132, 14.41]
        - [0.149, 14.29]
        - [0.149, 15.17]
        - [0.157, 14.73]
        - [0.225, 15.19]
        - [0.231, 15.09]
        - [0.261, 14.41]
        - [0.291, 14.29]
        - [0.291, 14.36]
        - [0.335, 15.73]
        - [0.365, 14.26]
        - [0.387, 14.31]
        - [0.395, 15.62]
        - [0.398, 15.49]
        - [0.461, 14.31]
        - [0.461, 14.99]
        - [0.472, 14.69]
        - [0.493, 14.34]
        - [0.516, 14.78]
        - [0.597, 14.56]
        - [0.598, 14.99]
        - [0.62, 14.46]
        - [0.666, 14.11]
        - [0.694, 14.84]
        - [0.756, 14.69]
        - [0.764, 14.43]
        - [0.838, 14.2]
        - [0.971, 14.49]
        - [0.976, 14.49]
        - [0.995, 14.32]
        - [1.036, 14.62]
        - [1.074, 14.51]
        - [1.099, 14.2]
        - [1.113, 14.4]
        - [1.115, 14.63]
        - [1.118, 14.94]
        - [1.148, 14.33]
        - [1.148, 14.75]
        - [1.178, 14.69]
        - [1.192, 14.86]
        - [1.214, 14.06]
        - [1.23, 14.4]
        - [1.23, 14.54]
        - [2.038, 14.18]
    - label: "Plate of 1912, star missing (limit)"
      color: "#dc2626"
      style: points
      points:
        - [-0.414, 14.48]
evidence:
  - label: "Period"
    value: "21.25 +- 0.04 yr"
  - label: "Good plates outside eclipses without the star"
    value: "0 of 532 (0 of 148 in the series of the 1912 plate)"
  - label: "NSVS brightness, April 1999 to March 2000"
    value: "11.71 mag; 11.36 +- 0.14 expected without an eclipse"
  - label: "Calibration stars as faint as that"
    value: "1 of 134"
  - label: "Change in one year"
    value: "NSVS 2.17 mag; at most 0.43 mag in Gaia G outside eclipses"
  - label: "Next eclipse, half of the g light gone and back"
    value: "about October 2039 and early 2042, +- 2 months"
---

The entry shows that a warm star in NSV 30 is hidden for more than two years, about every 21 years. But the clear eclipses (1934, 1977 and 2019) are 42.5 years apart. The ones between them rest on one plate from 1912 and one catalogue number from 1999/2000. **I tested how strong these two hints are. Both are good. A period of 21.25 years is now clearly favoured.**

## Findings

**1. The plate of 1912 counts.** I took 21 comparison stars of about the same blue brightness. For each plate I counted how many of them are seen.

| Comparison stars seen on the plate | NSV 30 missing, outside eclipses |
|---|---|
| 80% or more | **0 of 532 plates** |
| 65 to 80% | 9 of 114 |
| 50 to 65% | 10 of 106 |
| 35 to 50% | 44 of 130 |

The plate ac13526 of 1 December 1912 (UT) shows 90% of the comparison stars. NSV 30 is not on it. That never happens outside an eclipse on plates this good. In the same plate series it is 0 of 148. So the chance that the star was just missed is below about 2%. Two more plates, from December 1913, also lack the star. But they are weak and prove little alone.

**2. The star was too faint in 1999/2000.** The entry used only the amplitude from the NSVS catalogue. The catalogue also gives a brightness.

| April 1999 to March 2000 | NSVS | Expected without an eclipse |
|---|---|---|
| Brightness (mag) | 11.71 | 11.36 +- 0.14 |
| Change (mag) | 2.17 | at most about 0.43 |

I got the expected value from 134 other red variables in the same catalogue, compared with Gaia. Only one of them is as faint for its Gaia brightness. With 21.25 years, half of the blue light came back in about August or September 1999, in the middle of this survey. So a star that is a bit too faint and changes a lot is just what we expect.

**3. The same shape fits all plates.** I took the shape of the last eclipse from ASAS-SN and ZTF and laid it over 876 plates, for every period from 15 to 60 years. Only 21.28 and 42.55 years fit. The next best period is far worse (113 units in log-likelihood). The plates alone cannot decide strongly between the two. Only the plate of 1912 differs.

**4. The clock is good, but not perfect.**

| Eclipse | Before the one of 2018 to 2020 | Per turn |
|---|---|---|
| 1933 to 1935 | 85.11 +- 0.01 yr (4 turns) | 21.28 yr |
| 1976 to 1978 | 42.41 +- 0.03 yr (2 turns) | 21.21 yr |

The eclipse of 1976 to 1978 came about 50 days later than an exact clock says. So I give 21.25 +- 0.04 years.

**5. The next eclipse.** Half of the g light should be gone in about October 2039 and back in early 2042. Each date can be off by about two months. The last time these moments were in July 2018 and December 2020.

## Controls

- **Comparison stars on every plate.** I do not trust the plate limit alone. A plate counts by the share of similar stars that are really seen on it.
- **Inside the known eclipses** the star is missing or faint on 64 of 77 good plates. The others lie at the edges, or up to 0.2 years outside.
- **Red variables as calibration.** The NSVS stars I used vary too. That is part of the 0.14 mag scatter.

## Limits

- The evidence for the eclipses between the clear ones is one good plate and one catalogue line. Each has a small chance to mislead. Together this is unlikely, but it is not a direct light curve.
- I chose calibration stars with an NSVS amplitude below 0.9 mag, so that their brightness is stable.
- There are no useful plates from 1953 to 1961. The eclipse of 1954 to 1957 is not checked. The Palomar plates of 1952, 1984 and 1992 to 1994 all fall outside eclipses.
- The NSVS light curve itself is still not reachable (the server did not answer).

## Next steps

- The NSVS light curve would settle it. With 21.25 years it must show the star rising through late 1999.
- Plates from Sonneberg or other archives from 1955 and 1956 should not show the star in blue light.
