---
parent: tic-288263486-planet-candidate
id: a-red-dwarf-is-still-possible
title: "TIC 288263486: the dips are real, but a small red dwarf is still possible; TIC 125287507 does better"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "Our own TESS light curves confirm the dips of both candidates. The mass limit of this entry is too tight: the same fit on 300 wrong orbits scatters by 10 km/s, not 4. A red dwarf of 0.13 solar masses fits size and speeds. For TIC 125287507 the limit holds."
reproduce:
  command: cd findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/lc2.py
      label: "First light curves"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/pix.py
      label: "Missing light in the images"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/pix.txt
      label: "Its output"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/shape.py
      label: "Star-shaped mask, shape of the dip, ZTF"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/shape.txt
      label: "Its output"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/color.py
      label: "Blue and red depth from Gaia"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/color.txt
      label: "Its output"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/rest.py
      label: "Listed speeds, periods, longest dips, hidden stars"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/rest.txt
      label: "Its output"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/spk.py
      label: "Stack of the Gaia spectra"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/spk.txt
      label: "Its output"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/swing.py
      label: "Swing and 300 wrong orbits"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/swing.txt
      label: "Its output"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/limits.py
      label: "Mass limits"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/limits.txt
      label: "Its output"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/prof.py
      label: "Plot points"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/p_a.csv
      label: "Plot: TIC 125287507"
    - path: findings/followups/tic-288263486-planet-candidate/code/a-red-dwarf-is-still-possible/p_b.csv
      label: "Plot: TIC 288263486"
  data_inputs: "TESS full-frame images (TESScut, MAST); Gaia DR4 epoch photometry, epoch speeds and epoch spectra (ESA archive); ZTF light curves (IRSA)"
plot:
  mode: scatter
  x_label: "Hours from the middle of the dip"
  y_label: "Brightness change (%)"
  series:
    - label: "TIC 288263486 (this entry)"
      color: "#C2410C"
      style: points
      points:
        - [-6.0, -0.213]
        - [-5.75, 0.029]
        - [-5.5, 0.23]
        - [-5.25, -0.317]
        - [-5.0, -0.009]
        - [-4.75, -0.169]
        - [-4.5, -0.016]
        - [-4.25, -0.156]
        - [-4.0, -0.22]
        - [-3.75, -0.169]
        - [-3.5, 0.101]
        - [-3.25, -0.049]
        - [-3.0, -0.147]
        - [-2.75, -0.053]
        - [-2.5, 0.053]
        - [-2.25, -0.244]
        - [-2.0, 0.151]
        - [-1.75, 0.055]
        - [-1.5, 0.011]
        - [-1.25, -0.893]
        - [-1.0, -1.7]
        - [-0.75, -1.579]
        - [-0.5, -1.994]
        - [-0.25, -2.006]
        - [0.0, -2.413]
        - [0.25, -2.103]
        - [0.5, -2.02]
        - [0.75, -2.213]
        - [1.0, -1.817]
        - [1.25, -0.652]
        - [1.5, -0.173]
        - [1.75, -0.014]
        - [2.0, -0.19]
        - [2.25, -0.206]
        - [2.5, -0.051]
        - [2.75, -0.141]
        - [3.0, -0.091]
        - [3.25, -0.128]
        - [3.5, 0.06]
        - [3.75, -0.194]
        - [4.0, 0.115]
        - [4.25, -0.127]
        - [4.5, 0.005]
        - [4.75, -0.019]
        - [5.0, 0.116]
        - [5.25, 0.036]
        - [5.5, -0.004]
        - [5.75, -0.176]
        - [6.0, 0.068]
    - label: "TIC 125287507"
      color: "#2855A7"
      style: points
      points:
        - [-6.0, -0.005]
        - [-5.75, 0.038]
        - [-5.5, -0.06]
        - [-5.25, -0.099]
        - [-5.0, -0.009]
        - [-4.75, -0.022]
        - [-4.5, -0.154]
        - [-4.25, 0.09]
        - [-4.0, 0.026]
        - [-3.75, -0.091]
        - [-3.5, -0.1]
        - [-3.25, 0.185]
        - [-3.0, -0.05]
        - [-2.75, -0.001]
        - [-2.5, 0.015]
        - [-2.25, -0.153]
        - [-2.0, -0.024]
        - [-1.75, -0.005]
        - [-1.5, -0.082]
        - [-1.25, -0.322]
        - [-1.0, -0.62]
        - [-0.75, -0.744]
        - [-0.5, -0.679]
        - [-0.25, -0.783]
        - [0.0, -0.725]
        - [0.25, -0.702]
        - [0.5, -0.693]
        - [0.75, -0.737]
        - [1.0, -0.684]
        - [1.25, -0.208]
        - [1.5, -0.103]
        - [1.75, -0.118]
        - [2.0, -0.173]
        - [2.25, 0.094]
        - [2.5, -0.012]
        - [2.75, 0.034]
        - [3.0, 0.034]
        - [3.25, -0.019]
        - [3.5, 0.016]
        - [3.75, -0.123]
        - [4.0, -0.08]
        - [4.25, 0.047]
        - [4.5, 0.015]
        - [4.75, 0.042]
        - [5.0, 0.108]
        - [5.25, -0.096]
        - [5.5, 0.015]
        - [5.75, 0.008]
        - [6.0, 0.046]
evidence:
  - label: "Dips in our own light curves"
    value: "39 (TIC 288263486) and 52 (TIC 125287507), depths 2.09% and 0.71%"
  - label: "Swing of TIC 288263486"
    value: "6 km/s; 300 wrong orbits scatter by 10.4 (entry 3.6 ± 3.8)"
  - label: "Mass limit of TIC 288263486, 3 sigma"
    value: "about 286 Jupiter masses (entry 107)"
  - label: "Mass limit of TIC 125287507, 3 sigma"
    value: "about 116 Jupiter masses (entry 100)"
  - label: "Size of the companion"
    value: "1.5 Jupiter radii, like a red dwarf of 0.13 solar masses"
  - label: "Refined period"
    value: "1.990652 ± 0.000002 d"
---

## Findings

**The dips of TIC 288263486 are real and on the star. But the mass limit of the entry is too tight. With an honest error, Gaia's spectra still allow a small red dwarf, and at this size a red dwarf is a natural explanation. The sister candidate TIC 125287507 of the same author passes the same tests better.**

**1. Both dips are confirmed.** We made our own light curves from the TESS images, with a star-shaped mask.

| | TIC 288263486 (this entry) | TIC 125287507 |
|---|---|---|
| Dips | 39 | 52 |
| Depth (%) | 2.09 (1.93 to 2.29) | 0.71 (0.65 to 0.78) |
| Full length (h) | 2.9 (2.7 to 3.3) | 3.0 (2.4 to 3.7) |
| Longest possible for the star on a round orbit (h) | 2.76 | 3.27 |
| Odd and even dips (%) | 2.14 ± 0.10 and 2.03 ± 0.07 | 0.70 ± 0.05 and 0.73 ± 0.05 |
| Half an orbit later (%) | −0.04 ± 0.06 | 0.00 ± 0.03 |
| Period (days) | 1.990652 ± 0.000002 | 1.757204 ± 0.000003 |
| Middle of a dip (BJD) | 2460665.8903 ± 0.0013 | 2459967.9509 ± 0.0019 |

(Ranges are 95%.) The missing light of TIC 288263486 is the same in sectors 6, 33, 87 and 111: 1.4 to 1.6% of the light of the star in a plain aperture. In sector 110 the star is at the edge of the detector, and the data are not usable.

**2. The mass limit needs a larger error.** The stars are faint for the spectra of Gaia. Of the single speeds that Gaia lists, 5 of 36 are marked valid for TIC 125287507, and none of 40 for TIC 288263486. So the spectra must be added up along a trial orbit, as the entry did. We did the same with our own code. The stack gives the right mean speeds: 62 and 50 km/s (Gaia lists 60.2 and 48.8).

To find the true error, we repeated the fit for 300 **wrong** orbits of each star.

| | TIC 288263486 | TIC 125287507 |
|---|---|---|
| Swing, entry (km/s) | 3.6 ± 3.8 | −1.2 ± 4.4 |
| Swing, ours (km/s) | 6 | −3 |
| Scatter of 300 wrong orbits (km/s) | 10.4 | 5.9 |
| Mass limit of the entry, 3 sigma (Jupiter masses) | 107 | 100 |
| Our limit, 95% | 174 | 66 |
| Our limit, 3 sigma | 286 | 116 |

For TIC 125287507 we agree with the entry. A star of 80 Jupiter masses or more has a chance of about 2%. For TIC 288263486 the error is 2.7 times larger than in the entry, and that chance is about 40%, if all swings are equally likely before the test.

**3. A red dwarf fits TIC 288263486.** The depth gives a radius of 1.5 Jupiter radii (entry: 1.4). A red dwarf of about 0.13 solar masses has this size. It would swing the star by 20 km/s, which is 1.3 errors from our value. A hot giant planet can also be this large, but only a part of them are.

**4. A hidden pair of stars.** The entry names this as an open risk.

- The start and the end of the dip are short. With our best shape, the eclipsed star must give at least 33% of the light for TIC 288263486 (11% at the edge of the errors), and 11% (4%) for TIC 125287507. A very faint hidden pair is therefore not possible.
- Gaia measured the dip in blue and red light. For TIC 288263486 the depths are 1.35 ± 0.25% and 1.58 ± 0.26%, for TIC 125287507 they are 0.78 ± 0.26% and 1.04 ± 0.25%. They agree. A hidden pair of a very different colour would show a difference, but the errors are too large to exclude all cases.

## Controls

- **Wrong orbits.** Periods within 20% of the true one, with random times. This includes all noise of the spectra, also noise that we do not understand.
- **Mean speeds.** The correct mean speed is the clear best value in both stars. A second trial with the speed of the Earth added or subtracted fits worse, so the spectra are already corrected for it.
- **First try.** Our first light curve of TIC 288263486 showed dips of only 0.1 to 0.7%, because bright stars nearby add light. We then measured the missing light itself, and found the full depth.

## Limits

- We used the star sizes of the entries (1.07 and 1.44 solar radii). A larger star makes the companion larger.
- The template of the spectra has only the three strong calcium lines. A better template could reduce the error. The method of the wrong orbits would show this.
- The share of 40% depends on the assumption that all swings are equally likely before the test.
- ZTF shows both dips, but the scatter at other phases is 0.4 to 0.5%, so it does not help with the colours.

## Next steps

- Two spectra of TIC 288263486 at the quarter points decide between planet and red dwarf. The largest difference (40 km/s for the red dwarf) is easy for a small telescope. Times: 0.498 and 1.493 days after the middle of a dip.
- TIC 125287507 is the better planet candidate of the two and deserves precise speeds.
- For stars this faint in Gaia, take the error of a swing from wrong orbits, not from the shape of the likelihood.
