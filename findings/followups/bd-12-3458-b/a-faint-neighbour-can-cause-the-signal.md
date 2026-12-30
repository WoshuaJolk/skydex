---
parent: bd-12-3458-b
id: a-faint-neighbour-can-cause-the-signal
title: "BD-12 3458 B: a faint star 2.4 arcseconds away moves with the star and can cause the whole signal"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The entry says there is no comoving star within 60 arcseconds. Gaia DR2 and DR3 list one at 2.4, and VISTA images of 2011 confirm it. Its orbit fits the data as well as a free planet. The pull needs about 0.15 solar masses, so it may be a close pair."
reproduce:
  command: cd findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/run.sh
      label: "Runs every test"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/gaia_pos.csv
      label: "Gaia DR2 and DR3 positions of both stars"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/ir.py
      label: "Search for the neighbour in the VISTA images"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/ir.txt
      label: "Its output"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/speeds.py
      label: "Joins the speeds"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/speeds.csv
      label: "All speeds"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/orbit.py
      label: "Orbit tools"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/red.py
      label: "Gaia positions, one per visit"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/two.py
      label: "Orbit with the neighbour, wrong angles, fixed masses"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/chains.txt
      label: "Its output"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/post.py
      label: "Free unseen companion"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/null.py
      label: "No companion"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/null.txt
      label: "Its output"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/sum.py
      label: "Summary of all chains"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/sum.txt
      label: "Its output"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/p_ang.csv
      label: "Plot: angles"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/p_null.csv
      label: "Plot: no companion"
    - path: findings/followups/bd-12-3458-b/code/a-faint-neighbour-can-cause-the-signal/p_free.csv
      label: "Plot: free companion"
  data_inputs: "Gaia DR2 and DR3 positions (VizieR); Gaia DR4 epoch astrometry and source table (ESA archive); public VISTA images of June 2011 (ESO archive); HARPS speeds (RVBank through the entry, and DACE); Hipparcos-Gaia catalog of accelerations; 2MASS"
plot:
  mode: scatter
  x_label: "Neighbour turned from its true place (degrees)"
  y_label: "Best ln likelihood"
  series:
    - label: "Orbit of the neighbour"
      color: "#C2410C"
      style: points
      points:
        - [0.0, 210.4]
        - [45.0, 189.6]
        - [90.0, 164.0]
        - [135.0, 159.8]
        - [180.0, 161.0]
        - [225.0, 160.1]
        - [270.0, 166.3]
        - [315.0, 193.4]
    - label: "No companion"
      color: "#7C7C7C"
      style: line
      points:
        - [0.0, 162.2]
        - [315.0, 162.2]
    - label: "Free unseen companion"
      color: "#2855A7"
      style: line
      points:
        - [0.0, 210.7]
        - [315.0, 210.7]
evidence:
  - label: "Neighbour in Gaia DR2 and DR3"
    value: "2.4 arcsec, G = 17.3, no parallax; missing in DR4"
  - label: "Seen in VISTA H images of 2011"
    value: "at the Gaia place, 13 times the scatter elsewhere"
  - label: "Best ln likelihood: no companion, free companion, neighbour"
    value: "162.2, 210.7, 210.4"
  - label: "Neighbour placed at seven wrong angles"
    value: "worse by 17 to 51"
  - label: "Mass from the pull"
    value: "0.11 to 0.21 Msun (95%, two speed sets)"
  - label: "Mass from the brightness, if one star"
    value: "about 0.09 Msun; fits worse by 6 to 10 in ln likelihood"
---

## Findings

**BD-12 3458 has a faint neighbour 2.4 arcseconds away that moves with it. The entry says there is no such star within 60 arcseconds. The neighbour stands in the direction of the pull, and it can cause the whole signal. A mass of 6 to 22 Jupiter masses for the companion is therefore not supported.**

We found this with a check that we now run on all entries with an unseen wide companion: look for Gaia neighbours **without** a parallax. The same check solved HD 17230 b.

**1. The neighbour is in Gaia DR2 and DR3, but not in DR4.** It is source 3585205469094285056, with G = 17.3 in DR3 (16.0 in DR2) and no parallax. The DR4 source table does not list it. So we needed other proof that it is real.

| Gaia release | Date | East of the star (arcsec) | North (arcsec) |
|---|---|---|---|
| DR2 | 2015.5 | 1.69 | 1.64 |
| DR3 | 2016.0 | 1.71 | 1.65 |

On the sky, the star moves by 0.29 arcseconds per year. The offset stayed the same to 0.03 arcseconds.

**2. It is visible in infrared images from 2011.** The ESO archive has public VISTA images of this field from 15 June 2011. We removed the light of the star with other bright stars of the same images, and mapped what is left between 1.9 and 4.5 arcseconds.

| Images | Brightest place left (east, north) | Light at the Gaia place | Brightest far from it | Scatter far from it |
|---|---|---|---|---|
| H, 3 images | 1.4, 1.4 | 0.91 | 0.17 | 0.07 |
| Ks, 3 images | 1.4, 1.4 | 0.61 | 0.53 | 0.17 |

The H images show it clearly. A background star would have been 0.4 east and 1.3 north of BD-12 3458 in 2011, inside the glare. So the neighbour moves with the star. The two best H images give H = 12.3 and 12.5. At 30.25 pc this is a red dwarf of about 0.09 solar masses (absolute G about 14.9, absolute H about 10).

**3. It pulls in the right direction, and hard enough.** We fitted one orbit with the neighbour as the only companion, with its mass free. The data are the Gaia epochs, the motion since Hipparcos and the speeds of the entry.

| Model | Best ln likelihood |
|---|---|
| No companion | 162.2 |
| Free unseen companion (P < 200 yr, e < 0.45) | 210.7 |
| The neighbour at its measured place | 210.4 |

The motion of the star changed towards position angle 38 degrees since Hipparcos. The neighbour is at 46 degrees.

**4. The pull needs about 0.15 solar masses.** The 95% range is 0.12 to 0.21 with the speeds of the entry, and 0.11 to 0.19 with the DACE speeds. This is more than the brightness suggests:

| Mass fixed at (Msun) | ln likelihood below the best, entry speeds | DACE speeds |
|---|---|---|
| 0.09 | 9.5 | 6.4 |
| 0.10 | 7.1 | 4.4 |
| 0.12 | 3.3 | 1.4 |
| 0.15 | 0.3 | 0 |

So one dwarf of 0.09 solar masses does not carry the full pull. A simple way out is that the neighbour is itself a close pair: two dwarfs of about 0.08 would have both the right brightness and the right mass. Missing Gaia solutions are common for close pairs. We did not prove this. Another body near the star could also add to the pull.

**5. A HARPS speed from 2021 fits the trend.** The entry asks for one or two modern speeds. One exists: 18 May 2021, public since 2022, in the DACE archive. It is 23 m/s below the mean of 2006 to 2008, or 31 after a correction of 8 ± 8 m/s for the new fibre of HARPS. We used it in the DACE fit. One point does not separate the models.

## Controls

**Neighbour at a wrong angle.** We turned it around the star and fitted again.

| Turned by | Best ln likelihood |
|---|---|
| 0° (true place) | 210.4 |
| 45° | 189.6 |
| 90° | 164.0 |
| 135° | 159.8 |
| 180° | 161.0 |
| 225° | 160.1 |
| 270° | 166.3 |
| 315° | 193.4 |

Every wrong place is worse by 17 or more. Four of them (90°, 135°, 180°, 225°) are about as bad as no companion at all.

**The mass range of the entry without the neighbour.** The entry gives the best mass at each period. When mass, period and shape vary together (P < 200 yr, e < 0.45), the 95% range is 6.8 to 40 Jupiter masses, not 6.4 to 21.9. With periods up to 10,000 years it reaches stars.

## Limits

- The infrared detection rests mostly on two of the six images. In one Ks image, four other angles are brighter. The Y and J images were too uneven after the star was removed, and we left them out. A sharp image from a large telescope would settle the matter.
- The place in the VISTA map differs by about 0.4 arcseconds from Gaia. The steps are 0.2 arcseconds, and the glare of the star pulls the peak inwards.
- The Gaia positions of the neighbour come from solutions without parallax. We used errors of 30 mas (DR2) and 10 mas (DR3). Its two G magnitudes differ by 1.3, so the brightness is uncertain.
- The mass from the pull depends on the speeds. Other stellar effects in the 11 speeds are not modelled.
- We do not exclude a planet or brown dwarf in addition to the neighbour. The data do not ask for one if the neighbour has 0.15 solar masses.
- The first set of fixed-mass fits had not converged. We repeated them from better starting points. The table shows the second set.

## Next steps

- Take one adaptive optics image: is the neighbour one star or two?
- Change the entry: list the neighbour, and call the mass open until its part of the pull is known.
- We found no earlier paper on this neighbour. The Washington Double Star catalog gave no match, but SIMBAD was not available on the day of the test.
