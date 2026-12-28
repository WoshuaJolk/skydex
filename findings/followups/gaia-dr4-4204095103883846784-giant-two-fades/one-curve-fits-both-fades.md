---
parent: gaia-dr4-4204095103883846784-giant-two-fades
id: one-curve-fits-both-fades
title: "The 2014 and 2020 fades have the same length, depth and shape, half that interval is excluded, and small dust grains fit the colours"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "Moved by 2,336 days, the 2020 fade matches the 2014 data in six colours. ZTF excludes that interval divided by 2 to 8. The fade is much weaker in the infrared, so the dust grains are small. The next fade is due in early 2027."
reproduce:
  command: cd findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades && python3 same.py && python3 period.py && python3 laws.py && python3 next.py && sh fetch.sh && python3 neigh.py
  files:
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/same.py
      label: "Fit of one curve to both fades"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/same.txt
      label: "Output of same.py"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/laws.py
      label: "Dust laws, gaps, leave-one-out"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/laws.txt
      label: "Output of laws.py"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/period.py
      label: "Shorter periods, length, ASAS-SN"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/period.txt
      label: "Output of period.py"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/next.py
      label: "Expected fade in 2027"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/next.txt
      label: "Output of next.py"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/neigh.py
      label: "WISE against neighbour stars"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/neigh.txt
      label: "Output of neigh.py"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/fetch.sh
      label: "Gets the WISE table"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/ztf_dr24_photometry.csv
      label: "ZTF data of the entry"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/gaia_visits.csv
      label: "Gaia DR4 G, BP, RP visits"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/ps1.csv
      label: "Pan-STARRS1 detections"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/asassn.csv
      label: "ASAS-SN light curve"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/f_G.txt
      label: "Gaia G filter"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/f_Gbp.txt
      label: "Gaia BP filter"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/f_Grp.txt
      label: "Gaia RP filter"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/z_r.txt
      label: "ZTF r filter"
    - path: findings/followups/gaia-dr4-4204095103883846784-giant-two-fades/code/one-curve-fits-both-fades/z_g.txt
      label: "ZTF g filter"
  data_inputs: "ZTF DR24 (from the entry); Gaia DR4 epoch photometry G, BP, RP (ESA, bulk files); Pan-STARRS1 DR2 detections (MAST); NEOWISE and 2MASS (IRSA); ASAS-SN V and g; filter curves (SVO)"
plot:
  mode: scatter
  x_label: "Modified Julian Date (2014 points moved by 2,336 days)"
  y_label: "Fade in ZTF r (mag)"
  series:
    - label: "2020: ZTF r"
      color: "#dc2626"
      style: points
      points:
        - [59064.3, 0.045]
        - [59065.3, 0.026]
        - [59087.2, 0.826]
        - [59124.2, 2.356]
        - [59126.2, 2.499]
        - [59150.1, 3.225]
        - [59154.1, 3.169]
        - [59172.1, 3.398]
        - [59174.1, 3.343]
        - [59182.1, 2.752]
        - [59253.6, 1.808]
        - [59255.6, 1.769]
        - [59262.6, 1.704]
        - [59263.6, 1.67]
        - [59264.5, 1.658]
        - [59269.5, 1.633]
        - [59270.5, 1.537]
        - [59272.5, 1.469]
        - [59300.5, 0.788]
        - [59305.5, 0.706]
        - [59310.5, 0.632]
        - [59314.5, 0.608]
        - [59329.4, 0.237]
        - [59339.5, 0.105]
        - [59341.4, 0.133]
    - label: "2020: smooth curve"
      color: "#9ca3af"
      style: line
      points:
        - [59040.0, 0.038]
        - [59045.0, 0.038]
        - [59050.0, 0.037]
        - [59055.0, 0.037]
        - [59060.0, 0.036]
        - [59065.0, 0.036]
        - [59070.0, 0.044]
        - [59075.0, 0.202]
        - [59080.0, 0.712]
        - [59085.0, 0.82]
        - [59090.0, 0.826]
        - [59095.0, 0.826]
        - [59100.0, 0.832]
        - [59105.0, 1.447]
        - [59110.0, 2.386]
        - [59115.0, 2.408]
        - [59120.0, 2.417]
        - [59125.0, 2.427]
        - [59130.0, 2.439]
        - [59135.0, 2.509]
        - [59140.0, 3.023]
        - [59145.0, 3.201]
        - [59150.0, 3.2]
        - [59155.0, 3.195]
        - [59160.0, 3.22]
        - [59165.0, 3.322]
        - [59170.0, 3.326]
        - [59175.0, 3.239]
        - [59180.0, 3.072]
        - [59185.0, 2.902]
        - [59190.0, 2.806]
        - [59195.0, 2.77]
        - [59200.0, 2.758]
        - [59205.0, 2.719]
        - [59210.0, 2.542]
        - [59215.0, 2.365]
        - [59220.0, 2.188]
        - [59225.0, 2.012]
        - [59230.0, 1.835]
        - [59235.0, 1.798]
        - [59240.0, 1.794]
        - [59245.0, 1.788]
        - [59250.0, 1.775]
        - [59255.0, 1.744]
        - [59260.0, 1.695]
        - [59265.0, 1.644]
        - [59270.0, 1.598]
        - [59275.0, 1.561]
        - [59280.0, 1.534]
        - [59285.0, 1.404]
        - [59290.0, 0.834]
        - [59295.0, 0.762]
        - [59300.0, 0.737]
        - [59305.0, 0.7]
        - [59310.0, 0.66]
        - [59315.0, 0.624]
        - [59320.0, 0.532]
        - [59325.0, 0.321]
        - [59330.0, 0.21]
        - [59335.0, 0.157]
        - [59340.0, 0.13]
        - [59345.0, 0.123]
        - [59350.0, 0.123]
        - [59355.0, 0.124]
        - [59360.0, 0.126]
        - [59365.0, 0.127]
    - label: "2014: Gaia BP and RP, Pan-STARRS z and y, scaled to r"
      color: "#2563eb"
      style: points
      points:
        - [59123.8, 2.673]
        - [59123.8, 2.653]
        - [59113.8, 2.441]
        - [59138.8, 3.137]
        - [59144.8, 3.437]
        - [59144.8, 3.374]
        - [59138.8, 3.159]
        - [59166.8, 3.398]
        - [59253.4, 1.618]
        - [59253.4, 1.83]
        - [59287.8, 1.289]
        - [59287.8, 1.115]
evidence:
  - label: "Interval"
    value: "2,336 days, real error about 10 days"
  - label: "Depth 2014 / depth 2020"
    value: "1.06 +- 0.03 (1.01 +- 0.06 without WISE)"
  - label: "Length 2014 / length 2020"
    value: "1.00 to 1.10"
  - label: "Half the interval (1,168 d)"
    value: "excluded: ZTF r shows 0.1 mag in early 2024, 2.9 expected"
  - label: "Fade at 3.4 microns in 2014"
    value: "0.33 +- 0.09 mag, after removing a neighbour star"
  - label: "Next fade, if it repeats"
    value: "January to September 2027, deepest about April"
---

The entry found two deep fades of this red giant, in 2014 and 2020, and says that they match when moved by about 2,340 days. I tested this with new data: the blue and red Gaia light, and the infrared light from WISE. **The match holds.** The entry says correctly that two events do not prove a period.

## Findings

**1. One curve fits both fades.** I made a smooth curve from the ZTF r data of 2020. Then I moved it in time and scaled it for each colour. The fit has three free numbers: the time shift, the depth, and how fast the fade gets weaker towards red light.

| Night (MJD) | Colour | Measured fade (mag) | 2020 curve, moved |
|---|---|---|---|
| 56777.6 | z | 1.81 | 1.89 |
| 56787.6 | y | 1.77 | 1.71 |
| 56802.6 | z | 2.33 | 2.26 |
| 56808.6 | z | 2.52 | 2.51 |
| 56830.6 | z | 2.52 | 2.62 |
| 56917.3 | BP / RP | 1.81 / 1.43 | 2.09 / 1.46 |
| 56951.6 | BP / RP | 1.44 / 0.87 | 1.24 / 0.87 |

The shift is 2,336 days. The 2014 fade was as deep as the 2020 fade (ratio 1.06 +- 0.03). It also lasted as long (ratio between 1.00 and 1.10).

**2. The period cannot be shorter.** Two events 2,336 days apart also fit a period of 1,168 days, 779 days, and so on. I tested the interval divided by 2, 3, 4, 5, 6, 7 and 8. Each one predicts deep fades on many nights when the star was normal. For 1,168 days, 38 points contradict it. For example, ZTF r should show 2.9 mag in February 2024 and shows 0.1. So if the fades repeat regularly, the period is 2,336 days (6.4 years).

**3. The dust has small grains.** The fade is much weaker in the infrared.

| WISE visit | 3.4 microns | 4.6 microns |
|---|---|---|
| October 2014 | 0.33 +- 0.09 mag | 0.32 +- 0.07 mag |
| September 2020 | 0.23 +- 0.09 mag | 0.18 +- 0.07 mag |

In all colours together, the fade is proportional to 1 / wavelength to the power 1.10 +- 0.08. Fine soot has a power of about 1. Large grains, or a solid body, would dim all colours equally, about 1 mag or more at these WISE visits. That does not fit. Normal interstellar dust fits less well than a power of 1.

**4. The size is reasonable for a dusty disk around a companion.** The 2020 fade was over 0.5 mag for about 242 days, which is 10% of the period. For a circular orbit and a total mass of 2 Suns (a guess), the orbit is 4.3 au wide, and the star and the cloud together are about 2.8 au across. A large part of that can be the giant itself.

## The next fade

If the 2020 curve repeats:

| Date | Expected fade in r |
|---|---|
| mid January 2027 | 0.1 to 0.8 mag (the star is behind the Sun) |
| 1 March 2027 | 2.4 to 2.9 mag |
| 1 April 2027 | about 3.2 mag |
| 1 May 2027 | about 3 mag |
| 15 July 2027 | about 1.6 mag |
| 15 September 2027 | 0.1 to 0.6 mag |

The star was normal in ASAS-SN until late November 2026. This is expected, because the fade should start in January. **A normal star (r near 14.6) in March or April 2027 would disprove the period.**

## Controls

- **Leave one night out.** I removed each 2014 night in turn and predicted it from the others. The shift stays between 2,335.7 and 2,337.4 days. Six of the seven nights are predicted within 0.3 mag. The last one is 0.4 mag off in BP.
- **Wrong curves.** The 2020 curve reversed in time fits badly (chi2 156 instead of 5 for 12 points). So do curves that are 0.7 or 1.3 times as long.
- **Without WISE** the result is the same: shift 2,336.0, depth ratio 1.01 +- 0.06, power 0.90 +- 0.21.
- **WISE neighbours.** I compared the star with 39 steady stars around it. They scatter by 0.004 to 0.009 mag. None of them faded at the two visits in the table.
- **A second star in the WISE light.** Another red giant (Gaia DR3 4204095103883844864) lies 5.2 arcsec to the south, and WISE sees both as one source. From 2MASS K, our star gives 57% of the light. I corrected the fades for this. The WISE position moves to the south in both fades, so the star that fades is the right one.

## Limits

- **Two events are still only two events.** I cannot give a chance for a lucky match, because I have no set of similar stars to compare with.
- The fit gives an error of 0.5 days for the shift, but this is too small. ZTF has gaps in the 2020 fade, the longest from MJD 59182 to 59253, and there the curve is a guess. With only the 2014 points that have a ZTF night within 7 days, the shift is 2,347 days. So I use about 10 days.
- The star pulsates by about 0.2 mag in r (0.05 to 0.1 in WISE), and this is mixed into every point. I used errors of 0.09 to 0.19 mag for this.
- I set the normal level in z and y from a few Pan-STARRS nights before 2014. I used only detections with a good quality flag (psfQfPerfect above 0.85).
- Without WISE, the colours cannot clearly separate soot from interstellar dust or even from equal dimming. The grain size depends on the two WISE visits and on the 57% share.
- ASAS-SN has large pixels and sees many stars together. The fade of 2020 is only 0.35 mag there, so I did not use it to exclude periods.

## Next steps

- Observe from late February 2027, low in the morning sky. One image in r per week is enough to test the period.
- Take a spectrum in April or May 2027 and one after September. Gas around a companion would show extra lines only in the fade.
- Measure the radial velocity over the next years. A companion on a 6.4-year orbit should move the giant by several km/s.
