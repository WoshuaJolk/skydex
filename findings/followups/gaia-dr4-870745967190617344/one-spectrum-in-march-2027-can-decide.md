---
parent: gaia-dr4-870745967190617344
id: one-spectrum-in-march-2027-can-decide
title: "The 2012 speed is -31, not -42 km/s, and still disagrees; one spectrum around 10 March 2027 can decide"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "We measured the 2012 LAMOST spectrum again with 60 sister stars: -31.0 +- 4.4 km/s. Gaia still disagrees, but less. The companion keeps 2.2 to 2.3 suns either way. Around 10 March 2027 the two orbits predict opposite speeds."
reproduce:
  command: cd findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/quad.py
      label: "Helper"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/lit.py
      label: "Helper: companions that shine"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/two.py
      label: "Helper: list of companions"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/plate.py
      label: "LAMOST offset from stars on the same plate"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/plate.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/getlam.py
      label: "Fetches the LAMOST spectra"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/sister.csv
      label: "The 60 sister stars"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/lamrv.py
      label: "Speed from the LAMOST spectrum"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/lamrv.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/pp.py
      label: "All orbits that fit, and their prediction"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/pp.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/why.py
      label: "Possible causes, and speeds for 2027"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/why.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/pts_gaia.csv
      label: "Points of the plot, Gaia only"
    - path: findings/followups/gaia-dr4-870745967190617344/code/one-spectrum-in-march-2027-can-decide/pts_lamost.csv
      label: "Points of the plot, with LAMOST"
  data_inputs: "Gaia DR4 epoch astrometry, epoch speeds and source table; LAMOST DR7 spectra and table (VizieR V/156); Pecaut & Mamajek dwarf table"
plot:
  mode: scatter
  x_label: "Days after 1 January 2027"
  y_label: "Predicted speed (km/s)"
  series:
    - label: "Gaia only"
      color: "#2855A7"
      style: line
      points:
        - [14.0, 8.0]
        - [31.0, -4.0]
        - [40.0, -15.0]
        - [50.0, -16.0]
        - [59.0, 18.0]
        - [63.0, 31.0]
        - [68.0, 35.0]
        - [73.0, 37.0]
        - [78.0, 37.0]
        - [83.0, 37.0]
        - [90.0, 37.0]
        - [104.0, 35.0]
        - [134.0, 30.0]
    - label: "Gaia + LAMOST 2012"
      color: "#C2410C"
      style: line
      points:
        - [14.0, 16.0]
        - [31.0, 6.0]
        - [40.0, -1.0]
        - [50.0, -11.0]
        - [59.0, -24.0]
        - [63.0, -28.0]
        - [68.0, -30.0]
        - [73.0, -25.0]
        - [78.0, -5.0]
        - [83.0, 12.0]
        - [90.0, 28.0]
        - [104.0, 35.0]
        - [134.0, 35.0]
evidence:
  - label: "LAMOST speed, 18 Dec 2012"
    value: "-31.0 +- 4.4 km/s; entry -41.7"
  - label: "Gaia-only prediction"
    value: "-4 km/s (95%: -22 to +8)"
  - label: "Orbits that agree with LAMOST"
    value: "0.5%"
  - label: "Companion, if dark"
    value: "2.23 suns (Gaia), 2.27 (with LAMOST)"
  - label: "Speed on 10 March 2027"
    value: "+35 (Gaia only) or -30 km/s (with LAMOST)"
---

## Findings

The entry has one open problem. Gaia's orbit does not match a speed that LAMOST measured in 2012. We checked both sides of this.

**1. The LAMOST speed in the entry is about 10 km/s too negative.** We measured the spectrum again, against 60 other stars from the same night and the same spectrograph. Gaia knows the speeds of those stars, so any offset cancels out.

| Source | Speed on 18 December 2012 |
|---|---:|
| Entry (LAMOST table) | -41.7 +- 6.3 km/s |
| Kumar, corrected | -31 +- 5 km/s |
| Zhang and others, corrected | -32.4 +- 5.9 km/s |
| **Our measurement** | **-31.0 +- 4.4 km/s** |

A second way gives the same. The LAMOST table reads 10.4 +- 0.5 km/s too low for 154 stars on this spectrograph. Corrected for that, -41.7 becomes -31.3.

**2. The disagreement is smaller, but still there.** We looked at all orbits that fit the Gaia data. They predict -4 km/s for that day, with a wide range (95%: -22 to +8). Only 0.5% of them agree with our LAMOST speed. Adding it to the fit costs 6.7 in chi2. With the entry's value it costs 10.5.

**3. The heavy companion does not depend on this.**

| | Gaia only | Gaia + LAMOST |
|---|---:|---:|
| Period (days) | 190.96 (190.5 to 191.5) | 192.12 (191.8 to 192.4) |
| Eccentricity | 0.68 (0.62 to 0.73) | 0.56 (0.50 to 0.61) |
| Companion, if dark (suns) | 2.23 (2.04 to 2.45) | 2.27 (2.12 to 2.45) |

Ranges are 68%. The visible star has 0.98 suns here. Both orbits put the companion above 1.38 suns in every sample.

**4. One spectrum in March 2027 can decide.** The two orbits place the next closest approach three weeks apart: about 22 February or about 15 March 2027. Around 10 March they predict opposite speeds:

| Date | Gaia only | Gaia + LAMOST |
|---|---:|---:|
| 10 February | -15 (-27 to -5) | -1 (-7 to +3) |
| 1 March | +18 (-25 to +39) | -24 (-34 to -14) |
| 5 March | +31 (-17 to +39) | -28 (-37 to -19) |
| **10 March** | **+35 (0 to +39)** | **-30 (-35 to -21)** |
| 15 March | +37 (+26 to +39) | -25 (-31 to -3) |
| 1 April | +37 (+34 to +38) | +28 (+12 to +34) |

Speeds are in km/s, with 68% ranges. The plot shows both curves. A small telescope with an error of 5 km/s is enough.

## How we did it

- We compared the LAMOST spectrum with each of the 60 sister spectra and added the Gaia speed of the sister. The result is the middle value. We used the range from 4,000 to 5,700 angstrom.
- We fitted one orbit to 50 raw Gaia passes and the 9 valid Gaia speeds. Random walks through all orbits that fit gave the ranges.
- The parallax correction is 0.055 mas. We measured about this value from other binaries in an earlier audit. Gaia's table has 0.062.

## Controls

- **Sister stars.** We measured each of the 60 sisters in the same way. The results are 0.1 km/s off on average, with a scatter of 4.4. We use that scatter as our error. None is more than 20 km/s off.
- **Other parts of the spectrum.** Blue gives -28 +- 7, green -32 +- 4, red -27 +- 6, near-infrared -24 +- 7. All are negative. The last one costs only 3.8.
- **One bad Gaia point?** Leaving out one pass at a time, the cost stays between 4.7 and 8.4. Leaving out one speed at a time, it stays between 4.4 and 9.3. No single point causes the problem.
- **Chance?** We planted the combined orbit 200 times with fresh noise. The LAMOST point never cost 6.7 or more.
- **A companion that shines?** Two or three equal normal stars, or a normal star with a white dwarf of up to 1.0 suns, fit worse by 28 or more. So light does not explain it.

## Limits

- We do not know the cause. Errors in the Gaia data that are larger than listed, or a third body that slowly turns the orbit, are both possible. We did not test a third body.
- LAMOST has only one spectrum of this star in the table that we used.
- Our four spectral ranges come from one exposure, so they share its errors.
- We tested white dwarfs up to 1.0 suns together with a normal star. Heavier white dwarfs, or two of them, remain possible. The entry says this too.

## Next steps

- Take a spectrum between 5 and 12 March 2027. Then take a second one in April to fix the mean speed.
- Replace -41.7 km/s by about -31 km/s in the entry.
