---
parent: j162109-394632-red-giant-at-1600-km-per-s-hendrik
id: giant-in-spherex-not-from-galactic-centre-or-lmc
title: "SPHEREx also sees a giant; the Galactic Centre and the LMC do not fit as its birthplace"
kind: follow-up
author: James Guillochon (@guillochon), with Claude (Anthropic)
date: 2027-01-01
summary: "SPHEREx shows a giant, and the K band gives about 420 kpc. Traced back with gravity and expansion, the path misses the Galactic Centre and the LMC by about 4 sigma. M31 fits, if the star left as a small star and swelled on the way. That may be chance."
reproduce:
  command: cd findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc && python source_all.py
  files:
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/README.txt
      label: "Data sources and commands"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/chart_data.py
      label: "Makes the plot table"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/dist_k.py
      label: "Distance from the K band"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/dist_k.txt
      label: "Output: Distance from the K band"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/dwarf.py
      label: "Giant and dwarf templates in the SDSS spectrum"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/dwarf.txt
      label: "Output: Giant and dwarf templates in the SDSS spectrum"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/epoch.py
      label: "Refit of the Gaia motion"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/epoch.txt
      label: "Output: Refit of the Gaia motion"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/epoch_astrometry.csv
      label: "Gaia DR4 epoch astrometry"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/gc_robust.py
      label: "Centre and LMC with other errors"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/gc_robust.txt
      label: "Output: Centre and LMC with other errors"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/lmc_variables.csv
      label: "LMC variables with 2MASS magnitudes"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/m33_red_stars.csv
      label: "Red stars in M33"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/origin.py
      label: "Companion mass and miss distances"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/origin.txt
      label: "Output: Companion mass and miss distances"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/path.py
      label: "Speed and path"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/path.txt
      label: "Output: Speed and path"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/redctl.py
      label: "Red stars in M33 and M31"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/redctl.txt
      label: "Output: Red stars in M33 and M31"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/source_all.py
      label: "Possible source galaxies"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/source_all.txt
      label: "Output: Possible source galaxies"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/spherex_phot.csv
      label: "SPHEREx photometry of the star and field stars"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/spherex_spectrum.csv
      label: "Plot: binned SPHEREx spectrum and models"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/spxfit.py
      label: "Giant or dwarf in SPHEREx"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/spxfit.txt
      label: "Output: Giant or dwarf in SPHEREx"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/spxget.py
      label: "Gets SPHEREx cutouts"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/spxmerge.py
      label: "Joins photometry parts"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/spxphot.py
      label: "SPHEREx photometry"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/tapjob.py
      label: "Archive query helper"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/vel.py
      label: "Speed per exposure and arm"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/vel_coadd.txt
      label: "Output: speed per coadd"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/vel_exp.txt
      label: "Output: speed per exp"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/backtrace.py
      label: "Path back with gravity and expansion"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/bt_check.py
      label: "Checks of the path code"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/bt_check.txt
      label: "Output: Checks of the path code"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/bt_ctrl.py
      label: "Random directions and M31 hits"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/bt_ctrl.txt
      label: "Output: Random directions and M31 hits"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/bt_far.txt
      label: "Output: Distant bright galaxies"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/bt_far2.py
      label: "Distant galaxies for each distance"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/bt_far2.txt
      label: "Output: Distant galaxies for each distance"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/bt_lg.txt
      label: "Output: Local Group"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/bt_near.txt
      label: "Output: Small galaxies within 11 Mpc"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/bt_run.py
      label: "Path against every galaxy"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/giant_limit.py
      label: "Star size when thrown out"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/giant_limit.txt
      label: "Output: Star size when thrown out"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/mist_unpack.py
      label: "Reads MIST tracks"
  data_inputs: "Gaia DR4 and DR3 (ESA), SPHEREx DR1 and 2MASS (IRSA, Gaia archive), SDSS DR17, IRTF Spectral Library, PyHammer templates, MIST tracks, galaxy catalogues of Kourkchi & Tully 2017 and Karachentsev et al. 2013"
evidence:
  - label: "SPHEREx, 0.8 to 3.8 microns"
    value: "M3 giant chi-square 204, best dwarf 364 (161 points)"
  - label: "Distance from the K band"
    value: "about 420 kpc (68%: 360 to 620)"
  - label: "Galactic Centre or LMC as source"
    value: "chi-square 19 and 16 for 2 numbers (about 4 sigma)"
  - label: "M31 as source"
    value: "chi-square 0.8 at 660 kpc, 310 million years ago; about 3% by chance"
  - label: "Size when thrown out of M31"
    value: "about 1.5 to 5 solar radii; today about 230"
  - label: "M87 as source"
    value: "impossible, the star would approach us"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-in-spherex-not-from-galactic-centre-or-lmc/spherex_spectrum.csv", "x": "wavelength_um", "y": ["flux_ujy"], "line": ["giant_m3", "dwarf_m3"], "err": "error_ujy"}
    mode: "scatter"
    x_label: "Wavelength (microns)"
    y_label: "Brightness (microjansky)"
    series:
      - label: "SPHEREx"
        style: points
        points:
          [[0.775, 89.5, 14.9], [0.826, 110.7, 9.7], [0.878, 118.3, 15.1], [0.929, 153.1, 14.2], [0.975, 155, 11.9], [1.024, 175.5, 10.7], [1.074, 187.7, 18.5], [1.132, 177.6, 11.2],
           [1.205, 218.4, 17.7], [1.272, 231.4, 11.3], [1.347, 227.9, 11.7], [1.417, 234.2, 11], [1.477, 254.9, 8.6], [1.55, 283.1, 8.8], [1.628, 296, 12], [1.689, 331.2, 13.5],
           [1.771, 306.3, 18.4], [1.843, 296.5, 14.3], [1.912, 263.7, 14], [1.975, 282, 26.8], [2.048, 289.1, 14.8], [2.116, 262.7, 13.2], [2.184, 272.1, 11.4], [2.252, 224, 16.1],
           [2.327, 185.5, 13.9], [2.38, 162.7, 15.2], [2.47, 149.5, 15.9], [2.582, 147.9, 10], [2.812, 135.5, 7.6], [3.011, 156, 9.8], [3.201, 128.7, 7.8], [3.393, 124, 11.2],
           [3.596, 127, 12]]
      - label: "M3 giant at 1,600 km/s"
        style: line
        points:
          [[0.878, 112.4], [0.929, 127.7], [0.975, 141.3], [1.024, 158.5], [1.074, 170.7], [1.132, 178.5], [1.205, 198], [1.272, 215.6],
           [1.347, 234.7], [1.417, 244.1], [1.477, 256.2], [1.55, 286.9], [1.628, 305], [1.689, 317.1], [1.771, 311.6], [1.975, 279.5],
           [2.048, 271.2], [2.116, 261.5], [2.184, 250.6], [2.252, 238.9], [2.327, 201.9], [2.38, 174.5], [2.47, 160.5], [3.011, 142.4],
           [3.201, 136.5], [3.393, 127.2], [3.596, 116.7]]
      - label: "M3 dwarf at 1,600 km/s"
        style: line
        points:
          [[0.878, 147.3], [0.929, 174.1], [0.975, 188.2], [1.024, 200.8], [1.074, 217.5], [1.132, 227.9], [1.205, 238.9], [1.272, 250],
           [1.347, 255.8], [1.417, 255.1], [1.477, 256.1], [1.55, 267.7], [1.628, 282.8], [1.689, 287.5], [1.771, 267.4], [1.912, 241.8],
           [1.975, 216.8], [2.048, 217.6], [2.116, 215.6], [2.184, 217.2], [2.252, 215.4], [2.327, 203], [2.38, 191.6], [2.47, 169.2],
           [3.011, 119.9], [3.201, 113.9], [3.393, 111.5], [3.596, 108.5]]
---

## Findings

**The star is a real giant at 1,600 km/s, and nothing in the Milky Way can hold it. Its birthplace is unknown.**

### Giant, and far away

SPHEREx observed the star in 236 usable measurements. An M3 giant fits much better than any dwarf, also if the slope is left free (197 against 247). Six field stars treated the same way all come out as dwarfs. The data are too coarse for a speed.

K = 16.04 ± 0.03. Variables with the same period and colour in the Large Magellanic Cloud (LMC) then give about 420 kpc. This uses the 193-day period of the earlier follow-up, so it is not fully independent.

### The sideways motion

- We refitted Gaia's 81 single passes. The motion is the same in both halves of the data, and no motion is excluded at about 4.7 sigma.
- The earlier test used quasars, which are bluer. Of 501 red stars in M33, one shows a false motion like this. In M31 it is 9 of 1,239. Foreground stars explain about half of them.

### The speed

Each of the four exposures gives 1,540 to 1,600 km/s in both arms. If this were an orbit, the partner would need at least 50,000 solar masses.

### Where could it come from?

We traced the star back with the gravity of the Milky Way, M31, M33, the LMC and heavy galaxy groups, and with cosmic expansion. About 15,000 galaxies moved back too. The star's distance was free.

| Source | Chi-square (2 numbers) | Star's distance | Left | Speed there |
|---|---|---|---|---|
| Galactic Centre | 19 | 400 kpc | 210 Myr ago | 2,360 km/s |
| LMC | 16 | 400 kpc | 230 Myr ago | 2,340 km/s |
| M31 | 0.8 | 660 kpc | 310 Myr ago | 3,200 km/s |
| M33 | 1.4 | 550 kpc | 420 Myr ago | 2,780 km/s |
| NGC 1068 | 0.5 | 450 kpc | 4,300 Myr ago | 3,590 km/s |

About 3% of random directions fit M31 as well as this one, and 4% fit M31 or M33. Distant galaxies fit no more often than for random directions. M87 is impossible. We chose these tests after seeing the motion.

### It was probably not a giant when it left

A black hole can throw out one star of a close pair. A giant as large as this one needs a wide pair and would reach only about 600 km/s. If that is how it was thrown out, it left small and swelled on the way.

- **M31** works: a star of about 1.1 to 3.6 solar masses and 1.5 to 5 solar radii.
- **M33 and NGC 205** fail. Their black holes, if any, are too light.
- **Galaxies like NGC 1068** need over 4 billion years. Only stars below about 1.2 solar masses live that long. They get bright enough only within about 240 kpc, or 510 kpc if poor in metals.
- **A supernova in a pair** is far too slow.

The exception: two merging black holes could throw out even a giant ([Guillochon & Loeb 2015](https://arxiv.org/abs/1411.5022)). J. Guillochon is an author of that idea. Nothing here proves it.

## Limits

- All speeds still come from one night.
- The origin tests rest on Gaia's motion alone. M31 needs at least 565 kpc; 18% of the comparison stars allow that.
- Sideways motions of distant galaxies are unknown; we allowed 150 km/s.
- We found no spectrum of the star in DESI DR1 or SDSS DR20, and none of the blue galaxy 11 arcsec away. SDSS and DESI DR1 show no galaxy at 1,300 to 1,900 km/s within 2.4 degrees.
- We found no paper about this star.

Claude did the analysis and wrote the text.
