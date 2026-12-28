---
parent: vanished-giant-2022-hendrik
id: still-there-and-equally-faint-from-red-to-infrared
title: "2MASS J17342287-3642504: the giant is still there, and it lost a similar share of light from 0.64 to 2.2 micron"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "Images from after the fade show the giant at about 4 to 10% of its old light from 0.64 to 2.2 micron. Normal dust would hide red light far more than infrared light. Warm dust of about 900 K may add light beyond 3 micron. Hot dust all around the star is ruled out."
reproduce:
  command: cd findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared && sh fetch.sh && python3 cat2.py && python3 spec.py && python3 model.py && python3 dec.py
  files:
    - path: findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared/fetch.sh
      label: "Gets the public data"
    - path: findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared/sph.py
      label: "Gets the SPHEREx cutouts"
    - path: findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared/pack.py
      label: "Keeps image, noise, star shape and wavelength"
    - path: findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared/cat.txt
      label: "2MASS stars: place and J, H, K"
    - path: findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared/cat2.py
      label: "Adds fainter VVV stars"
    - path: findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared/cat2.txt
      label: "Star list used in the fits"
    - path: findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared/vvv.txt
      label: "VVV DR4 stars: place and Z, Y, J, H, Ks"
    - path: findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared/spec.py
      label: "Measures the giant, neighbours and empty places"
    - path: findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared/spec.txt
      label: "Output of spec.py"
    - path: findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared/spec.csv
      label: "Spectrum of the giant after the fade"
    - path: findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared/star.csv
      label: "The giant in each SPHEREx exposure"
    - path: findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared/model.py
      label: "Light lost, dust laws, warm dust, energy"
    - path: findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared/model.txt
      label: "Output of model.py"
    - path: findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared/ccd.py
      label: "Cuts the field out of the DECam files"
    - path: findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared/dec.py
      label: "Measures the DECam images"
    - path: findings/followups/vanished-giant-2022-hendrik/code/still-there-and-equally-faint-from-red-to-infrared/dec.txt
      label: "Output of dec.py"
  data_inputs: "SPHEREx DR1 and QR3 (IRSA); DECam r images (NOIRLab Astro Data Archive); NOIRLab Source Catalog DR2; 2MASS; VVV DR4; Gaia DR3 star list; NEOWISE values of the entry"
plot:
  mode: scatter
  x_label: "Wavelength (micron)"
  y_label: "Light lost (magnitudes)"
  series:
    - label: "SPHEREx, 2025 to 2026"
      color: "#2563eb"
      style: points
      points:
        - [0.782, 2.94]
        - [0.871, 2.96]
        - [1.026, 3.51]
        - [1.18, 3.51]
        - [1.649, 3.27]
        - [1.909, 3.22]
        - [2.212, 3.17]
        - [2.594, 2.96]
        - [2.967, 2.73]
        - [3.438, 2.61]
        - [3.939, 2.36]
        - [4.408, 1.86]
        - [4.8, 1.92]
    - label: "DECam, 2024 and 2025"
      color: "#dc2626"
      style: points
      points:
        - [0.642, 2.79]
        - [0.642, 2.49]
    - label: "4.4% of the starlight plus 890 K dust"
      color: "#111827"
      style: line
      points:
        - [0.689, 3.38]
        - [0.714, 3.38]
        - [0.74, 3.38]
        - [0.767, 3.38]
        - [0.794, 3.38]
        - [0.823, 3.38]
        - [0.852, 3.38]
        - [0.883, 3.38]
        - [0.915, 3.38]
        - [0.948, 3.38]
        - [0.982, 3.38]
        - [1.017, 3.38]
        - [1.054, 3.38]
        - [1.092, 3.38]
        - [1.131, 3.38]
        - [1.172, 3.38]
        - [1.214, 3.38]
        - [1.258, 3.37]
        - [1.303, 3.37]
        - [1.35, 3.37]
        - [1.399, 3.36]
        - [1.449, 3.36]
        - [1.502, 3.35]
        - [1.556, 3.35]
        - [1.612, 3.34]
        - [1.67, 3.33]
        - [1.73, 3.32]
        - [1.792, 3.31]
        - [1.857, 3.29]
        - [1.924, 3.27]
        - [1.993, 3.25]
        - [2.065, 3.23]
        - [2.139, 3.21]
        - [2.216, 3.18]
        - [2.296, 3.14]
        - [2.378, 3.1]
        - [2.464, 3.06]
        - [2.553, 3.01]
        - [2.645, 2.96]
        - [2.74, 2.91]
        - [2.839, 2.86]
        - [2.941, 2.8]
        - [3.047, 2.74]
        - [3.157, 2.69]
        - [3.27, 2.63]
        - [3.388, 2.57]
        - [3.51, 2.49]
        - [3.636, 2.42]
        - [3.767, 2.34]
        - [3.903, 2.27]
        - [4.044, 2.2]
        - [4.189, 2.12]
        - [4.34, 2.05]
        - [4.496, 1.98]
        - [4.658, 1.93]
        - [4.826, 1.92]
        - [5.0, 1.9]
    - label: "Normal dust, matched at 2.2 micron"
      color: "#9ca3af"
      style: line
      points:
        - [1.172, 8.76]
        - [1.214, 8.28]
        - [1.258, 7.82]
        - [1.303, 7.39]
        - [1.35, 6.98]
        - [1.399, 6.6]
        - [1.449, 6.24]
        - [1.502, 5.89]
        - [1.556, 5.57]
        - [1.612, 5.26]
        - [1.67, 4.97]
        - [1.73, 4.7]
        - [1.792, 4.44]
        - [1.857, 4.2]
        - [1.924, 3.96]
        - [1.993, 3.75]
        - [2.065, 3.54]
        - [2.139, 3.35]
        - [2.216, 3.16]
        - [2.296, 2.99]
        - [2.378, 2.82]
        - [2.464, 2.67]
        - [2.553, 2.52]
        - [2.645, 2.38]
        - [2.74, 2.25]
        - [2.839, 2.13]
        - [2.941, 2.01]
        - [3.047, 1.9]
        - [3.157, 1.79]
        - [3.27, 1.7]
        - [3.388, 1.6]
        - [3.51, 1.51]
        - [3.636, 1.43]
        - [3.767, 1.35]
        - [3.903, 1.28]
        - [4.044, 1.21]
        - [4.189, 1.14]
        - [4.34, 1.08]
        - [4.496, 1.02]
        - [4.658, 0.96]
        - [4.826, 0.91]
        - [5.0, 0.86]
evidence:
  - label: "Red light left (0.64 micron, DECam)"
    value: "about 8% in April 2024, 10% in June 2025"
  - label: "Infrared light left (SPHEREx, 2025 to 2026)"
    value: "3.9% at 1.2, 4.9% at 1.65, 5.4% at 2.2, 9.0% at 3.4, 17% at 4.8 micron"
  - label: "Loss at 1.2 micron divided by loss at 2.2 micron (magnitudes)"
    value: "1.11 +- 0.08; normal dust gives 2.5 to 3"
  - label: "Best simple picture"
    value: "4.4% of the starlight plus dust at 770 to 1070 K"
  - label: "Energy seen now"
    value: "about 7% of the light before the fade, up to 5 micron plus warm dust"
  - label: "Change from August 2025 to September 2026"
    value: "none clear"
---

The entry reports a red giant that lost over 90% of its infrared light in 2022 and 2023. It says no visible or near-infrared data after 2020 were found, and asks for J, H and K. **Such data exist. The giant is still there at about one tenth to one twentieth of its light, and it lost a similar share at every colour from red to 2.2 micron.** Normal dust does not do that.

## Findings

**1. The star is still visible.** DECam took r images on 11 April 2024 and 22 June 2025. A sharp point sits at the exact place of the giant. So the star did not vanish.

| Date | r light (April 2017 = 1) |
|---|---|
| 18 June 2014 | 0.73 |
| 30 April 2017 | 1.00 |
| 2 May 2019 | 0.60 |
| 11 April 2024 | **0.056** |
| 22 June 2025 | **0.073** |

The giant already varied before the fade. Against the middle one of the three older values, 8% and 10% are left. Against the lowest one, it is 9% and 12%.

**2. A spectrum after the fade.** SPHEREx took images in many narrow colours from August 2025 to September 2026. I measured the giant in 327 of them.

| Wavelength (micron) | Before (mJy) | Now (mJy) | Light left |
|---|---|---|---|
| 0.78 | 7.0 | 0.5 +- 0.3 | 7 +- 4% |
| 1.03 | 66 | 2.6 +- 0.5 | 3.9% |
| 1.18 | 108 | 4.3 +- 0.7 | 3.9% |
| 1.65 | 264 | 12.9 +- 1.2 | 4.9% |
| 2.21 | 287 | 15.5 +- 1.5 | 5.4% |
| 3.44 | 181 | 16.4 +- 1.0 | 9.0% |
| 3.94 | 142 | 16.2 +- 1.1 | 11.4% |
| 4.80 | 107 | 18.3 +- 1.1 | 17.0% |

"Before" comes from DECam, 2MASS and NEOWISE.

**3. Normal dust alone does not fit.** Small dust grains hide 1.2 micron light 2.5 to 3 times more (in magnitudes) than 2.2 micron light. Here the ratio is only 1.11 +- 0.08. Three simple pictures against the 13 points:

| Picture | Misfit (chi2) |
|---|---|
| Normal dust only | 252 |
| Fixed share of starlight + very thick normal dust | 10.4 |
| Fixed share of starlight + warm dust that glows | **5.0** |

So about 4 to 5% of the infrared starlight reaches us without much change of colour. In red light the share is even a little higher, not lower. It may pass through gaps, it may be reflected by dust, or the grains may be large (about 1 micron or more). These data cannot tell which.

**4. Extra light beyond 3 micron.** It fits dust of 770 to 1070 K. That dust carries only about 2.4% of the old light of the star. The entry saw the colour W1-W2 change, and this explains it.

**5. No hot shell around the star.** The hidden light must go somewhere. Dust all around the star would absorb it and glow. At 500 K it would give about 320 mJy at 4.6 micron. I see 18 mJy. If the giant had thrown out a full shell in 2022 at 20 km/s, the shell would be about 6 AU away in early 2024 and still hotter than 500 K. **So a fresh shell on all sides is ruled out.** A cloud or a disk in front of the star is still possible, and so is a clump thrown out toward us. A shell colder than about 200 K would not show in these data.

**6. It has not changed for at least a year.** From 2025 to 2026 the SPHEREx light beyond 2.4 micron stays the same within about 15%. The 3.4 and 4.6 micron values (16 and 18 mJy) also match NEOWISE of August 2023 and March 2024 (16 to 17 and 17 to 18 mJy).

## Controls

- **Neighbours.** The same fit gives the 2MASS light of the brighter neighbours (K 10 to 11.6, not too close) within about 20%. Neighbours nearer than 25 arcsec come out up to 50% too low, because they are crowded.
- **Empty places.** I measured 14 places without a bright star. They give about zero, with a scatter of 0.3 to 1 mJy. The giant has 13 to 21 mJy beyond 1.5 micron.
- **Place.** The light beyond 2.4 micron sits within about 0.3 arcsec of the giant.
- **DECam.** About 140 field stars keep their light between the images within 1 to 2.5%. The star 2.5 arcsec away does too, within 1% of the old light of the giant.

## Limits

- The giant varied before the fade, by 0.4 mag in Gaia G and up to 0.55 mag in r. "Before" and "after" were also not measured with the same camera. This adds about 10% to the infrared values and up to 30% to the red ones.
- SPHEREx pixels are 6 arcsec wide. Below 1 micron the giant is hardly above the noise there. DECam does not have this problem.
- DECam has only r after the fade.
- The temperature assumes that the warm dust glows like a simple black body.
- Statements on the shell assume a distance of 6 to 8 kpc (the entry gives 6) and no foreground dust.

## Next steps

- A near-infrared spectrum. The star has K near 11.6 now, which is easy for many telescopes. Scattered starlight and direct starlight would look different.
- Polarisation would show whether the light is reflected.
- Watch for the return of the star. A return after some years would favour a disk around a companion.
