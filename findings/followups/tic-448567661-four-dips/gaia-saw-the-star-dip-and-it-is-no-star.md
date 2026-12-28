---
parent: tic-448567661-four-dips
id: gaia-saw-the-star-dip-and-it-is-no-star
title: "TIC 448567661: Gaia saw a fifth dip on the star itself, and its velocities rule out a stellar companion on this orbit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "Gaia measured this star 0.33% fainter on 1 July 2019, on the 41.29-day clock and as deep as in TESS. The neighbours stay normal. 32 Gaia velocities limit a companion on a circular orbit to 0.05 Suns. The planet idea gets stronger."
reproduce:
  command: cd findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star && sh fetch.sh && python3 visit.py && python3 clock.py && python3 mass.py && python3 half.py && python3 pos2.py
  files:
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/fetch.sh
      label: "Downloads the public data"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/ep.py
      label: "Reads Gaia DR4 visits"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/quad.py
      label: "Helper for ep.py and rv.py"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/target_visits.csv
      label: "Gaia DR4 visits of the star"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/rv.py
      label: "Reads the Gaia DR4 velocities"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/rv.csv
      label: "The 32 Gaia velocities"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/visit.py
      label: "The 2019 visit against 38 quiet stars"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/visit.txt
      label: "Output of visit.py"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/ball.txt
      label: "Gaia numbers of the comparison stars"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/clock.py
      label: "The 41.289-day clock"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/mass.py
      label: "Limit on the companion mass"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/half.py
      label: "Test of shorter periods in TESS"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/tget.py
      label: "TESS cutouts"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/hdr.py
      label: "Sky maps of the cutouts"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/cen.py
      label: "Dip times and star list"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/pos2.py
      label: "Place of the lost light in TESS"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/pos2.txt
      label: "Output of pos2.py"
    - path: findings/followups/tic-448567661-four-dips/code/gaia-saw-the-star-dip-and-it-is-no-star/dips.csv
      label: "TESS points of the entry, used in the plot"
  data_inputs: "Gaia DR4 epoch photometry and epoch velocities, Gaia DR3 star list (IRSA), TESS full-frame cutouts (sectors 11, 12, 38, 39, 65, 99 to 102), official TESS star shapes (MAST), TESS Input Catalog"
plot:
  mode: scatter
  x_label: "Hours from the 41.289-day clock"
  y_label: "Brightness change (per mille)"
  series:
    - label: "TESS sector 39"
      color: "#d9b48f"
      style: points
      points:
        - [-12.38, -0.4]
        - [-11.88, 0.923]
        - [-11.38, -1.696]
        - [-10.88, -0.291]
        - [-10.38, 0.435]
        - [-9.88, -1.482]
        - [-9.38, 0.205]
        - [-8.88, 0.929]
        - [-8.38, -2.997]
        - [-7.88, 1.108]
        - [-7.38, -1.99]
        - [-6.88, -0.323]
        - [-6.38, -1.106]
        - [-5.88, -0.959]
        - [-5.38, -1.579]
        - [-4.88, -0.151]
        - [-4.38, -3.991]
        - [-3.88, -3.417]
        - [-3.38, -2.977]
        - [-2.88, -3.927]
        - [-2.38, -4.021]
        - [-1.88, -4.654]
        - [-1.38, -2.831]
        - [-0.88, -4.254]
        - [-0.38, -3.655]
        - [0.12, -1.842]
        - [0.62, -1.719]
        - [1.12, -4.003]
        - [2.12, 1.367]
        - [2.62, 0.939]
        - [3.12, -0.986]
        - [3.62, -1.165]
        - [4.21, -0.055]
        - [4.62, -1.587]
        - [5.12, 1.497]
        - [5.62, 0.953]
        - [6.12, 0.734]
        - [6.62, -0.592]
        - [7.12, 0.453]
        - [7.62, 0.661]
        - [8.12, 1.701]
        - [8.62, 1.157]
    - label: "TESS sector 65"
      color: "#c2571a"
      style: points
      points:
        - [-8.08, -0.715]
        - [-7.58, -1.638]
        - [-7.08, 1.065]
        - [-6.58, 1.871]
        - [-6.08, -1.36]
        - [-5.58, -0.941]
        - [-5.08, -0.359]
        - [-4.58, -1.598]
        - [-4.08, -0.008]
        - [-3.58, 0.903]
        - [-3.08, 1.197]
        - [-2.58, -0.597]
        - [-2.08, 0.034]
        - [-1.58, -1.175]
        - [-1.08, -1.332]
        - [-0.58, -0.822]
        - [-0.08, -3.272]
        - [0.42, -3.016]
        - [0.92, -3.479]
        - [1.42, -3.05]
        - [1.92, -3.371]
        - [2.42, -2.369]
        - [2.92, -3.519]
        - [3.42, -4.193]
        - [3.92, -3.959]
        - [4.42, -4.064]
        - [4.92, -3.778]
        - [5.42, -2.657]
        - [5.92, -0.384]
        - [6.42, 0.383]
        - [6.92, -0.473]
        - [7.42, 0.804]
        - [7.92, 1.32]
        - [8.42, -0.702]
        - [8.92, 1.46]
        - [9.42, -0.472]
        - [9.92, -1.194]
        - [10.42, 0.598]
        - [10.92, -0.9]
        - [11.42, 0.469]
        - [11.92, -0.183]
        - [12.42, -0.573]
        - [12.92, 0.294]
        - [13.42, -1.294]
    - label: "TESS sector 101"
      color: "#7fb8b0"
      style: points
      points:
        - [-9.6, 1.172]
        - [-9.11, 0.136]
        - [-8.61, -1.615]
        - [-8.11, 0.709]
        - [-7.61, 1.053]
        - [-7.11, -1.598]
        - [-6.61, -0.697]
        - [-6.11, -0.455]
        - [-5.61, -0.369]
        - [-5.11, -0.602]
        - [-4.61, 0.714]
        - [-4.11, 0.473]
        - [-3.61, -1.081]
        - [-3.11, -3.754]
        - [-2.61, -3.078]
        - [-2.11, -2.128]
        - [-1.61, -2.093]
        - [-1.11, -3.941]
        - [-0.61, -3.372]
        - [-0.11, -2.921]
        - [0.39, -3.713]
        - [0.89, -3.61]
        - [1.39, -3.514]
        - [1.89, -4.052]
        - [2.39, -2.691]
        - [2.89, -1.564]
        - [3.39, 1.481]
        - [3.89, -0.83]
        - [4.39, 0.107]
        - [4.89, 0.175]
        - [5.39, -0.096]
        - [5.89, -0.241]
        - [6.39, 2.57]
        - [6.89, -1.382]
        - [7.39, 0.9]
        - [7.89, 0.233]
        - [8.39, 0.97]
        - [8.89, -0.025]
        - [9.39, -0.688]
        - [9.89, -0.761]
        - [10.39, -0.753]
    - label: "TESS sector 102"
      color: "#1d4f9e"
      style: points
      points:
        - [-11.37, 1.123]
        - [-10.87, 0.402]
        - [-10.37, -0.535]
        - [-9.87, 0.236]
        - [-9.37, -0.525]
        - [-8.87, -0.358]
        - [-8.37, 1.392]
        - [-7.87, -0.631]
        - [-7.37, 0.125]
        - [-6.87, -0.268]
        - [-6.37, -0.101]
        - [-5.87, 0.309]
        - [-5.37, 0.144]
        - [-4.87, -1.082]
        - [-4.37, 0.961]
        - [-3.87, -2.004]
        - [-3.37, -3.1]
        - [-2.87, -2.695]
        - [-2.37, -4.355]
        - [-1.87, -3.354]
        - [-1.37, -1.792]
        - [-0.87, -1.839]
        - [-0.37, -3.427]
        - [0.13, -3.974]
        - [0.63, -3.901]
        - [1.13, -3.551]
        - [1.63, -3.517]
        - [2.13, -2.134]
        - [2.63, -1.896]
        - [3.13, 1.032]
        - [3.63, -1.115]
        - [4.13, 0.049]
        - [4.63, -0.778]
        - [5.13, -1.185]
        - [5.63, 0.745]
        - [6.13, 0.459]
        - [6.63, -0.005]
        - [7.13, -0.556]
        - [7.63, 0.692]
        - [8.13, -1.269]
        - [8.63, 0.237]
        - [9.13, 0.528]
        - [9.63, 0.107]
        - [10.13, 0.337]
    - label: "Gaia, 1 July 2019 (two visits)"
      color: "#c2513f"
      style: points
      points:
        - [3.53, -3.3]
        - [7.76, 1.23]
evidence:
  - label: "Gaia visit in a dip"
    value: "1 July 2019, 05:56 UTC: 0.33% fainter in G; 4.2 hours later normal"
  - label: "Neighbour 4.8 arcsec away"
    value: "would need a 16% eclipse; Gaia shows 0.2 +- 0.3% at that visit"
  - label: "Clock"
    value: "41.289 days; the dip was 0.2 to 4.5 hours late"
  - label: "Companion mass"
    value: "below 0.047 Suns (49 Jupiters) at 3 sigma, circular orbit, 32 Gaia velocities"
  - label: "Shorter periods"
    value: "one half and one third of 41.289 days are excluded by TESS"
  - label: "Next dips"
    value: "26 Jan 2027 11:20, 8 Mar 18:20 and 19 Apr 01:15 UTC, each +- 3 hours"
---

The entry found four dips of 0.3% in TESS. It left two questions open. Which star gets fainter: this one or a faint neighbour? And is it a planet or a pair of eclipsing stars? Gaia DR4 helps with both.

## Findings

**1. Gaia saw a dip on the star itself.** Gaia measured the star 110 times. One good visit is clearly low:

| Gaia visit (UTC) | G | BP | RP |
|---|---|---|---|
| 1 July 2019, 05:56 | **-0.33 +- 0.07%** | -0.28 +- 0.14% | -0.20 +- 0.12% |
| 1 July 2019, 10:10 | +0.12 +- 0.09% | -0.03 +- 0.14% | +0.04 +- 0.12% |

- **The depth fits.** TESS gave 0.32 to 0.35%.
- **The time fits.** A straight clock through the four TESS dips has a period of 41.289 days. Counted back 59 periods from sector 101, the visit lies 3.5 hours after the expected middle. A dip lasts 6.6 hours, so its middle was 0.2 to 4.5 hours late. The TESS dips are 1.6 hours early to 2.6 hours late on the same clock.
- **Gaia separates the stars.** The neighbour 4.8 arcsec away (G 16.7) would need an eclipse of about 16% to copy the dips. At this visit it was 0.2 +- 0.3% below normal. The one 7.9 arcsec away (G 18.1) would need about 70%. It was 0.7 +- 0.4% below normal.

So the star itself gets fainter.

**2. The companion is not a normal star.** Gaia DR4 has 32 single velocities of this star. They scatter by 2.6 km/s, which is less than their typical error. I fitted an orbit of 41.289 days with the dip at the right phase:

| Orbit | Upper limit (3 sigma) |
|---|---|
| Circular | 2.7 km/s, or 0.047 Suns (49 Jupiters) |
| Long, e up to 0.6 | 4.5 km/s, or 0.06 Suns |

The lightest normal stars have about 0.08 Suns. So an eclipsing star on this orbit is ruled out. A planet or a brown dwarf is still possible.

**3. The period is not one half or one third of 41.289 days.** TESS has data at six dates for one half (20.64 days). Five of them show no dip: 0.07% or less, while the known dips give 0.14 to 0.27% with the same simple method. The sixth date, in sector 65, is unclear. For one third, eight of ten dates show 0.08% or less.

**4. The dip length fits this star.** With the radius and mass from the TESS Input Catalog (1.39 and 1.09 Suns), a planet on a circular 41.289-day orbit would need 9.0 hours for a central crossing. The measured 6.6 hours fits a path at about 0.7 radii from the middle.

**5. The dips still do not keep steady time.** The entry is right about this. The Gaia visit fits the same spread of a few hours. Another planet that pulls on this one could cause it. This is not shown yet.

## Controls

- **Was the Gaia visit bad?** 29 quiet stars of similar brightness have the same visit. Their middle value is +0.06% and the lowest is -0.18%. So the visit was good.
- **How often is a good visit this low by chance?** For 38 quiet stars, 12 of 3943 good visits (0.3%) are 0.28% or more below normal. With 110 visits, about one star in three would show such a value somewhere. But only 1% of all times lie within 5 hours of the clock. Together, a chance hit has odds of about 1 in 300.
- **Other low visits of the star.** There are two. One was bad for many stars (29 August 2014). The other has an error of 0.7%.
- **Velocities.** I added made-up companions of 0.1, 0.2 and 0.3 Suns to the shuffled velocities. All were found.

## What the TESS images say

I also measured the place of the lost light in the TESS images, with the official TESS star shapes. **This does not decide between the stars.** The average place of the four dips is 6 arcsec east and 1 arcsec south of the star, with an error of about 2 arcsec. The star itself also comes out 1 to 4 arcsec too far east in these images. After I removed small image movements, both this star and the neighbour fit (made-up dips are this far off in 12% and 43% of the cases). The entry says that its image check favours this star. My check does not confirm that. The proof comes from Gaia.

## Limits

- The Gaia dip is a single visit.
- A faint pair of eclipsing stars that is bound to this star and closer than about 1 arcsec could still copy the dips. The velocity limit does not apply to such a pair.
- The velocity limit assumes the mass of 1.09 Suns from the catalogue.
- The radius of about 9 Earths is from the entry. I did not measure it again.

## Next steps

Next dips by the 41.289-day clock, each with an error of about 3 hours:

| Middle (UTC) |
|---|
| 26 January 2027, 11:20 |
| 8 March 2027, 18:20 |
| 19 April 2027, 01:15 |
| 30 May 2027, 08:10 |

- Follow one of these dips from the ground. The depth is only 0.3%, so a stable camera is needed.
- Precise velocities (about 10 m/s) would give the mass.
- A sharp image would look for a close faint companion.
