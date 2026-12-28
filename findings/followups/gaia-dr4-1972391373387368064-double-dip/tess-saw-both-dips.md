---
parent: gaia-dr4-1972391373387368064-double-dip
id: tess-saw-both-dips
title: "TESS watched most of the double dip of 2022 almost without a break: a steep first dip, a slow second one, and no quick flicker"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "TESS observed this place from August to September 2022. New light curves show the first dip fall by 15% of the light in one day, a smooth rise to 84%, and the slow start of the second dip. The two dips are not mirror images. The dust colour is normal."
reproduce:
  command: cd findings/followups/gaia-dr4-1972391373387368064-double-dip/code/tess-saw-both-dips && sh fetch.sh && python3 tess.py && python3 clean.py && python3 shape.py
  files:
    - path: findings/followups/gaia-dr4-1972391373387368064-double-dip/code/tess-saw-both-dips/fetch.sh
      label: "Gets the TESS images"
    - path: findings/followups/gaia-dr4-1972391373387368064-double-dip/code/tess-saw-both-dips/tess.py
      label: "Light of the star and of control stars from TESS images"
    - path: findings/followups/gaia-dr4-1972391373387368064-double-dip/code/tess-saw-both-dips/tess.txt
      label: "Output of tess.py"
    - path: findings/followups/gaia-dr4-1972391373387368064-double-dip/code/tess-saw-both-dips/tess_curves.csv
      label: "Raw TESS curves of the star and the control stars"
    - path: findings/followups/gaia-dr4-1972391373387368064-double-dip/code/tess-saw-both-dips/clean.py
      label: "Removes scattered light, compares with ZTF and controls"
    - path: findings/followups/gaia-dr4-1972391373387368064-double-dip/code/tess-saw-both-dips/clean.txt
      label: "Output of clean.py"
    - path: findings/followups/gaia-dr4-1972391373387368064-double-dip/code/tess-saw-both-dips/tess_clean.csv
      label: "TESS curve of the star"
    - path: findings/followups/gaia-dr4-1972391373387368064-double-dip/code/tess-saw-both-dips/shape.py
      label: "Mirror test, colour, other events"
    - path: findings/followups/gaia-dr4-1972391373387368064-double-dip/code/tess-saw-both-dips/shape.txt
      label: "Output of shape.py"
    - path: findings/followups/gaia-dr4-1972391373387368064-double-dip/code/tess-saw-both-dips/g3.csv
      label: "Gaia stars in the field"
    - path: findings/followups/gaia-dr4-1972391373387368064-double-dip/code/tess-saw-both-dips/ztf_dr24_photometry.csv
      label: "ZTF data of the entry"
    - path: findings/followups/gaia-dr4-1972391373387368064-double-dip/code/tess-saw-both-dips/gaia_visits.csv
      label: "Gaia DR4 G, BP, RP visits"
    - path: findings/followups/gaia-dr4-1972391373387368064-double-dip/code/tess-saw-both-dips/z_g.txt
      label: "ZTF g filter"
    - path: findings/followups/gaia-dr4-1972391373387368064-double-dip/code/tess-saw-both-dips/z_r.txt
      label: "ZTF r filter"
  data_inputs: "TESS full-frame images, sectors 55 and 56 (TESScut, MAST); ZTF DR24 light curves (from the entry); Gaia DR4 epoch photometry (ESA, bulk files); Gaia DR3; filter curves (SVO)"
plot:
  mode: scatter
  x_label: "Modified Julian Date (59796 = 5 August 2022)"
  y_label: "Light (1 = normal)"
  series:
    - label: "TESS, 6-hour means, scaled to ZTF"
      color: "#2563eb"
      style: points
      points:
        - [59796.68, 0.915]
        - [59796.88, 0.912]
        - [59797.13, 0.886]
        - [59797.38, 0.899]
        - [59797.63, 0.905]
        - [59797.88, 0.887]
        - [59798.13, 0.88]
        - [59798.38, 0.882]
        - [59798.63, 0.861]
        - [59798.88, 0.85]
        - [59799.13, 0.851]
        - [59799.38, 0.853]
        - [59799.63, 0.845]
        - [59799.88, 0.857]
        - [59800.13, 0.848]
        - [59800.38, 0.87]
        - [59800.63, 0.862]
        - [59800.88, 0.853]
        - [59801.13, 0.847]
        - [59801.38, 0.84]
        - [59801.63, 0.858]
        - [59801.88, 0.855]
        - [59802.13, 0.871]
        - [59802.38, 0.882]
        - [59802.63, 0.881]
        - [59802.87, 0.878]
        - [59803.14, 0.869]
        - [59803.38, 0.873]
        - [59803.63, 0.845]
        - [59803.88, 0.838]
        - [59804.13, 0.856]
        - [59804.38, 0.853]
        - [59804.63, 0.85]
        - [59804.88, 0.827]
        - [59805.13, 0.838]
        - [59805.38, 0.826]
        - [59805.63, 0.816]
        - [59805.88, 0.819]
        - [59806.13, 0.826]
        - [59806.38, 0.821]
        - [59806.63, 0.816]
        - [59806.88, 0.835]
        - [59807.13, 0.841]
        - [59807.38, 0.847]
        - [59807.63, 0.814]
        - [59807.88, 0.848]
        - [59808.13, 0.845]
        - [59808.38, 0.853]
        - [59808.63, 0.857]
        - [59808.88, 0.859]
        - [59809.13, 0.89]
        - [59809.36, 0.877]
        - [59810.44, 0.817]
        - [59810.63, 0.827]
        - [59810.88, 0.831]
        - [59811.13, 0.84]
        - [59811.38, 0.842]
        - [59811.63, 0.835]
        - [59811.88, 0.846]
        - [59812.13, 0.85]
        - [59812.38, 0.842]
        - [59812.63, 0.841]
        - [59812.88, 0.831]
        - [59813.13, 0.819]
        - [59813.38, 0.815]
        - [59813.63, 0.805]
        - [59813.88, 0.799]
        - [59814.13, 0.808]
        - [59814.38, 0.768]
        - [59814.63, 0.784]
        - [59814.88, 0.779]
        - [59815.13, 0.778]
        - [59815.38, 0.779]
        - [59815.63, 0.768]
        - [59815.88, 0.78]
        - [59816.13, 0.764]
        - [59816.38, 0.774]
        - [59816.63, 0.74]
        - [59816.88, 0.738]
        - [59817.14, 0.746]
        - [59817.38, 0.723]
        - [59817.63, 0.696]
        - [59817.88, 0.674]
        - [59818.13, 0.629]
        - [59818.38, 0.585]
        - [59818.63, 0.554]
        - [59818.88, 0.53]
        - [59819.13, 0.521]
        - [59819.38, 0.477]
        - [59819.63, 0.472]
        - [59819.88, 0.453]
        - [59820.13, 0.434]
        - [59820.38, 0.434]
        - [59820.63, 0.43]
        - [59820.88, 0.409]
        - [59821.13, 0.446]
        - [59821.38, 0.469]
        - [59821.63, 0.478]
        - [59821.88, 0.505]
        - [59822.13, 0.495]
        - [59822.38, 0.536]
        - [59822.63, 0.547]
        - [59822.88, 0.553]
        - [59823.13, 0.557]
        - [59823.38, 0.57]
        - [59823.63, 0.597]
        - [59823.76, 0.6]
        - [59824.88, 0.588]
        - [59825.12, 0.58]
        - [59825.38, 0.593]
        - [59825.62, 0.592]
        - [59825.88, 0.59]
        - [59826.12, 0.595]
        - [59826.38, 0.619]
        - [59826.62, 0.623]
        - [59826.88, 0.631]
        - [59827.12, 0.636]
        - [59827.38, 0.644]
        - [59827.62, 0.655]
        - [59827.88, 0.652]
        - [59828.12, 0.66]
        - [59828.38, 0.656]
        - [59828.62, 0.679]
        - [59828.88, 0.675]
        - [59829.12, 0.675]
        - [59829.38, 0.682]
        - [59829.62, 0.692]
        - [59829.88, 0.692]
        - [59830.12, 0.703]
        - [59830.38, 0.72]
        - [59830.62, 0.73]
        - [59830.88, 0.733]
        - [59831.11, 0.71]
        - [59831.47, 0.709]
        - [59831.62, 0.709]
        - [59831.88, 0.695]
        - [59832.12, 0.686]
        - [59832.38, 0.706]
        - [59832.62, 0.718]
        - [59832.88, 0.702]
        - [59833.12, 0.704]
        - [59833.38, 0.743]
        - [59833.62, 0.739]
        - [59833.88, 0.736]
        - [59834.12, 0.717]
        - [59834.38, 0.749]
        - [59834.62, 0.771]
        - [59834.88, 0.754]
        - [59835.12, 0.772]
        - [59835.38, 0.761]
        - [59835.62, 0.791]
        - [59835.88, 0.784]
        - [59836.12, 0.783]
        - [59836.38, 0.785]
        - [59836.62, 0.765]
        - [59836.88, 0.793]
        - [59837.12, 0.821]
        - [59837.38, 0.814]
        - [59837.62, 0.816]
        - [59837.88, 0.816]
        - [59838.13, 0.842]
        - [59838.38, 0.841]
        - [59838.62, 0.819]
        - [59838.88, 0.85]
        - [59839.12, 0.814]
        - [59839.38, 0.818]
        - [59839.62, 0.795]
        - [59839.88, 0.818]
        - [59840.12, 0.818]
        - [59840.38, 0.822]
        - [59840.62, 0.789]
        - [59840.88, 0.792]
        - [59841.12, 0.799]
        - [59841.38, 0.809]
        - [59841.62, 0.804]
        - [59841.88, 0.788]
        - [59842.12, 0.794]
        - [59842.38, 0.801]
        - [59842.62, 0.8]
        - [59842.88, 0.78]
        - [59843.12, 0.757]
        - [59843.38, 0.781]
        - [59843.62, 0.79]
        - [59843.88, 0.787]
        - [59844.12, 0.756]
        - [59844.38, 0.773]
        - [59844.62, 0.746]
        - [59844.88, 0.743]
        - [59845.12, 0.749]
        - [59845.32, 0.742]
        - [59845.67, 0.711]
        - [59845.88, 0.707]
        - [59846.12, 0.701]
        - [59846.38, 0.695]
        - [59846.62, 0.706]
        - [59846.88, 0.691]
        - [59847.12, 0.691]
        - [59847.38, 0.668]
        - [59847.62, 0.654]
        - [59847.88, 0.681]
        - [59848.12, 0.632]
        - [59848.38, 0.652]
        - [59848.62, 0.636]
        - [59848.88, 0.624]
        - [59849.12, 0.632]
        - [59849.38, 0.62]
        - [59849.62, 0.612]
        - [59849.88, 0.597]
        - [59850.12, 0.602]
        - [59850.38, 0.613]
        - [59850.62, 0.593]
        - [59850.88, 0.574]
        - [59851.12, 0.602]
        - [59851.38, 0.584]
        - [59851.62, 0.551]
        - [59851.88, 0.578]
        - [59852.12, 0.553]
        - [59852.38, 0.552]
        - [59852.57, 0.567]
    - label: "ZTF r, nightly median"
      color: "#dc2626"
      style: points
      points:
        - [59773.38, 0.904]
        - [59775.41, 0.924]
        - [59778.39, 0.917]
        - [59782.39, 0.895]
        - [59784.32, 0.909]
        - [59786.4, 0.904]
        - [59788.42, 0.91]
        - [59790.28, 0.904]
        - [59795.37, 0.892]
        - [59798.35, 0.86]
        - [59801.35, 0.863]
        - [59807.3, 0.829]
        - [59809.29, 0.801]
        - [59811.35, 0.808]
        - [59813.27, 0.753]
        - [59815.28, 0.716]
        - [59821.26, 0.411]
        - [59823.34, 0.469]
        - [59825.35, 0.483]
        - [59827.34, 0.568]
        - [59842.27, 0.729]
        - [59844.29, 0.669]
        - [59847.24, 0.641]
        - [59849.15, 0.616]
        - [59851.19, 0.53]
        - [59853.25, 0.466]
        - [59857.22, 0.345]
        - [59859.25, 0.371]
        - [59865.14, 0.457]
        - [59867.18, 0.512]
        - [59870.22, 0.638]
        - [59874.16, 0.731]
        - [59877.18, 0.774]
        - [59879.27, 0.783]
        - [59880.17, 0.757]
        - [59881.25, 0.821]
        - [59883.14, 0.843]
        - [59888.14, 0.86]
        - [59894.12, 0.791]
        - [59896.14, 0.839]
        - [59898.25, 0.867]
        - [59900.12, 0.847]
        - [59902.14, 0.877]
        - [59904.12, 0.9]
        - [59906.16, 0.924]
        - [59908.16, 0.906]
        - [59910.12, 0.901]
        - [59913.16, 0.911]
        - [59922.2, 0.915]
        - [59924.18, 0.942]
evidence:
  - label: "TESS against ZTF"
    value: "correlation 0.982 (sector 55) and 0.917 (sector 56)"
  - label: "Control stars with the same behaviour"
    value: "0 of 41 and 0 of 46"
  - label: "Steepest fall"
    value: "15% of the light per day, 27 August 2022"
  - label: "Random changes from one 6-hour point to the next"
    value: "about 0.5% of the light"
  - label: "Fade in g / fade in r"
    value: "1.36 +- 0.04 (normal interstellar dust 1.38)"
  - label: "Shallow dimming around the dips"
    value: "about 3 years, 2021 to 2023"
---

The entry found a star that was steady for years and then had two dips 36 days apart in 2022. It used ZTF, with one point every two days or so, and a gap between the dips. TESS looked at the same place from 5 August to 30 September 2022. The entry does not mention this. **I made new light curves from the TESS images. They confirm both dips and fill the gap.**

## Findings

**1. TESS sees the event.** The star is faint for TESS, but no brighter neighbour is closer than 27 arcsec. I fitted the star in every image and averaged over 6 hours. The TESS light follows ZTF.

| | Sector 55 (first dip) | Sector 56 (between the dips, start of the second) |
|---|---|---|
| Nights with ZTF | 9 | 7 |
| Correlation with ZTF r | **0.982** | **0.917** |
| Size of the change of the star (e/s) | 5.8 | 3.1 |
| Same for control stars, middle value (e/s) | 1.7 | 1.4 |

**2. The shape of the event.**

| Date (2022) | What TESS shows |
|---|---|
| 5 to 25 August | 91% of the light, slowly down to about 75% |
| 26 to 28 August | steep fall, from 75% to 52% in two days; the fastest part is 15% per day |
| 29 August | lowest point of the first dip, about 41% |
| 30 August to 16 September | slow, smooth rise to 84% |
| 19 to 30 September | slow, smooth fall into the second dip, at most 5% per day |

So the star got back to about 84% between the dips. The lowest point of the first dip was about half a day before the ZTF night that the entry uses.

**3. The two dips are not mirror images.** The first dip starts about three times faster than the second one. I also turned the ZTF curve around in time, with every possible centre. The best case still leaves differences of 0.18 mag, and the errors are about 0.02 mag. A flat, even ring or disk around a companion that passes in front would give two equal halves in the simplest case. That simple case is excluded. A tilted or uneven disk is still possible, and also separate dust clouds.

**4. No quick flicker.** The 6-hour points stay within about 0.5% of a smooth curve. So there are no small clumps that change the light within hours. The edge that caused the steep fall moved at 1.9 km/s or more for each solar radius of the star.

**5. The dust is normal.** The entry gives a g / r ratio of 1.32 +- 0.04. I get 1.36 +- 0.04 with free errors in both colours. For a reddened star with the real filters, normal interstellar dust gives 1.38 and fine soot 1.32. Both fit. Equal dimming (1.0) does not.

**6. The shallow dimming lasted about three years.** The entry says "a year or more". In steps of 60 days, the r fade is already 0.02 to 0.03 mag in spring 2021. It is still 0.03 to 0.09 mag in 2023, and it is back to zero by the middle of 2024.

**7. No other event of this kind.** Outside the event, none of 678 ZTF r nights is fainter by 0.15 mag. With the Gaia visits, a repeat with a period between 200 and 1,000 days is excluded. Between 1,000 and 2,000 days, 95% of the periods are excluded.

## Controls

- **Control stars.** I made TESS curves of 41 and 46 other stars in the same images, with the same steps. None of them follows the ZTF curve of our star with the same strength.
- **Scattered light.** The Earth and the Moon make the TESS sky brighter at times. I removed this only with quick changes between neighbouring 6-hour points. ZTF was not used for it. Before this step, the correlation in sector 55 was only 0.79.
- **Two instruments.** ZTF and TESS are independent. Both show the same dips, so the event is not an error of one camera or one field. The entry named this as a worry.

## Limits

- The TESS scale (percent of light) is fitted to ZTF in each sector. The shape is independent, but the depth is not. I assumed that the fade in TESS is 0.8 times the fade in r.
- Bumps of a few percent between 5 and 25 August can be left over from scattered light. The steep fall is much larger than this.
- TESS moved to another field before the lowest point of the second dip.
- The star type is not known, so I cannot turn the speed into a distance from the star.
- The search for other events needs two nights in the 57 days of the dips. A shorter event could be missed.

## Next steps

- Take a spectrum to learn the type of the star. The entry asks for it too.
- Check TESS for other dips in the Skydex list that happened since 2018. Isolated stars down to G = 17 can work.
