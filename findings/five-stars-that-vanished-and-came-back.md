---
id: five-stars-that-vanished-and-came-back
name: Five stars that vanished and came back
batch_count: 5
short_description: Five stars lost all their visible light for up to sixteen months, then came back
claim: 'Candidates: in the public light curves of ZTF (DR23), five stars of about 20th magnitude lost at least 95% of their red light and came back. Two stayed dark for sixteen months, one for a year, one for half a year and one for at least a month. In the infrared one was hardly dimmed, three were dimmed strongly and one brightened, so the veils are of different kinds. No earlier report of any of the five was found.'
claim_type: new candidate
kind: dipper
uat:
- Circumstellar dust
- Eclipses
- Time domain astronomy
- Variable stars
moving: false
discoverer: Misha Sychoff (@misha-sychoff)
discovered_date: '2026-12-30'
viewer: data-plot
images: {cutout: null, figure: null, survey: auto, fov_arcsec: 60}
coords: {ra_deg: 300.143552, dec_deg: 27.539793, epoch_mjd: 59470}
identifiers: [Gaia DR4 2027448864086237312, Gaia DR4 457028122803996160, Gaia DR4 2953460752455463296, Gaia DR4 2020753392332834816, Gaia DR4 375404197783072128, ZTF20abxritj, ZTF22aaaqkul, ZTF19abxwdfh, ZTF19aatujcj, ZTF19abixijb]
summary_rows:
- {label: longest, value: '16 months gone', dim: 'red giant in Vulpecula and a star in Perseus, both 2021 to 2023'}
- {label: light left, value: none measured, dim: 'between -8 ± 3% and 3 ± 4% in ZTF difference images'}
- {label: searched, value: 5 billion light curves, dim: 'works for stars of about 17th to 20th magnitude, seen on every good night'}
- {label: gone for good, value: none found, dim: '530 one-sided losses followed up in one quarter of the ZTF sky'}
reproduce:
  command: null
  files:
  - {path: findings/code/five-stars-that-vanished-and-came-back/light_curves.csv, label: 'The numbers in the chart: 15-day medians of ZTF r, percent of normal'}
  - {path: findings/code/five-stars-that-vanished-and-came-back/stars.csv, label: 'Positions, dates, infrared behaviour and likely cause of each star'}
  repo: null
  data_inputs: 'ZTF DR23 light curves (IRSA, AWS), ZTF alerts (ALeRCE), NEOWISE single exposures (IRSA, AWS), Gaia DR4 (ESA), Pan-STARRS1 DR2, IPHAS DR2, CFHT and SDSS images (CADC)'
credit:
  observed_by: 'Zwicky Transient Facility (Palomar), NEOWISE (NASA), Gaia (ESA), Pan-STARRS1'
  measured_by: 'ZTF pipeline at IPAC; alert, gap and infrared difference photometry by Misha Sychoff with Claude (Anthropic)'
  found_by: Misha Sychoff with Claude (Anthropic)
data:
  survey: 'ZTF, NEOWISE, Gaia, Pan-STARRS1'
  release: 'ZTF DR23, NEOWISE-R 2014-2024, Gaia DR4'
  usage_rules: 'All public. Acknowledge ZTF and IPAC, NASA/JPL-Caltech and IRSA, ESA/Gaia/DPAC.'
known_check:
  date: '2026-12-30'
  sources: ['SIMBAD', 'AAVSO VSX', 'DataCite and Zenodo (Gaia numbers and ZTF names)', 'Skydex (numbers and positions)', 'ZTF and ATLAS variable star catalogues', 'public GitHub dimming lists of A. Pinho and Frostbyrne']
  result: 'None of the five is in them. ZTF alerts of the gaps exist without a report. Not checked: ASAS-SN, the live TNS site, NASA ADS full text.'
viewer_data:
  plot:
    made_from: {"file": "findings/code/five-stars-that-vanished-and-came-back/light_curves.csv", "x": "year", "y": ["percent_of_normal_r"], "by": "star"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Percent of normal red light"
    series:
      - label: "Vulpecula, red giant"
        style: points
        points:
          [[2018.271, 108.7], [2018.374, 101.8], [2018.415, 104.7], [2018.449, 100.4], [2018.485, 102.5], [2018.528, 101.6], [2018.566, 110.7], [2018.614, 98.3],
           [2018.652, 102.7], [2018.693, 109.9], [2018.732, 102.3], [2018.849, 81.8], [2018.883, 128.7], [2019.276, 96.3], [2019.304, 92.4], [2019.339, 99.7],
           [2019.406, 87.6], [2019.433, 99.1], [2019.469, 96.4], [2019.515, 95.5], [2019.553, 97.9], [2019.598, 85], [2019.642, 93], [2019.671, 102.7],
           [2019.836, 106.2], [2019.883, 101.6], [2020.132, 116.1], [2020.338, 104.3], [2020.375, 101.5], [2020.411, 94.8], [2020.454, 106.6], [2020.501, 100.4],
           [2020.543, 96.5], [2020.583, 98.1], [2020.628, 72.8], [2020.662, 69.9], [2020.714, 48.5], [2020.738, 46.1], [2020.793, 42.3], [2021.136, 4],
           [2021.147, -0.2], [2021.21, 8.2], [2021.24, 3], [2021.279, 8.1], [2021.32, 1.5], [2021.358, 3.2], [2021.388, 5.6], [2021.451, 8.2],
           [2021.482, -0.6], [2021.514, 1.4], [2021.549, 2], [2021.617, 3.1], [2021.65, 2.5], [2021.683, 4.4], [2021.746, 4.5], [2021.787, 6.3],
           [2021.861, -5.7], [2022.145, -23.9], [2022.256, 2.3], [2022.356, 7.9], [2022.387, 11.7], [2022.437, 13.1], [2022.48, 12.1], [2022.502, 16.8],
           [2022.551, 25.8], [2022.598, 26], [2022.639, 40.6], [2022.666, 48.5], [2022.728, 66.4], [2022.756, 73.6], [2022.8, 88.2], [2022.827, 94.5],
           [2022.879, 88.1], [2022.937, 97.4], [2023.213, 76.1], [2023.269, 79.1], [2023.299, 60.5], [2023.335, 63.3], [2023.378, 78.5], [2023.422, 76.2],
           [2023.462, 75.7], [2023.491, 72.4], [2023.545, 82.7], [2023.592, 79.2], [2023.616, 83.3], [2023.657, 79], [2023.704, 83.3], [2023.744, 87.4],
           [2023.788, 89.2], [2023.835, 88.5], [2023.862, 88.2], [2023.937, 102.8], [2024.125, 111.4], [2024.235, 100.9], [2024.319, 114.7], [2024.365, 98.8],
           [2024.405, 103.8], [2024.449, 105.1], [2024.48, 100.5], [2024.534, 107], [2024.565, 94.9], [2024.602, 105.2], [2024.651, 104], [2024.689, 115.5],
           [2024.733, 106.5], [2024.778, 108.2], [2024.807, 101.5]]
      - label: "Perseus"
        style: points
        points:
          [[2018.45, 109.7], [2018.498, 95.1], [2018.531, 100], [2018.575, 100], [2018.616, 100.2], [2018.652, 96.9], [2018.694, 98], [2018.731, 99.1],
           [2018.832, 103.4], [2018.852, 92.1], [2018.885, 97.7], [2018.937, 97.8], [2018.982, 99], [2019.017, 96.5], [2019.071, 101.8], [2019.15, 117.9],
           [2019.433, 103.7], [2019.518, 97.7], [2019.554, 94.5], [2019.595, 95.2], [2019.637, 101.1], [2019.688, 97.5], [2019.722, 100.3], [2019.77, 88.9],
           [2019.805, 99.8], [2019.847, 99.5], [2019.879, 92.9], [2019.957, 104.4], [2020.009, 97.6], [2020.042, 91.4], [2020.087, 101.1], [2020.132, 100.2],
           [2020.427, 110.8], [2020.463, 92.7], [2020.498, 101], [2020.545, 93.3], [2020.59, 96.1], [2020.627, 95.4], [2020.662, 100.1], [2020.717, 99.1],
           [2020.747, 98.6], [2020.794, 97.5], [2020.837, 88.1], [2020.873, 94.2], [2020.917, 101.5], [2020.956, 95.5], [2020.996, 93.3], [2021.026, 89.9],
           [2021.108, 94.4], [2021.146, 99.4], [2021.414, 104.2], [2021.446, 98.6], [2021.47, 102.2], [2021.541, 96.7], [2021.578, 96.8], [2021.614, 95.1],
           [2021.652, 93.9], [2021.694, 93.2], [2021.724, 89.4], [2021.785, 103.8], [2021.815, 102.6], [2021.853, 93], [2021.887, 111.1], [2022.118, -11.4],
           [2022.135, -5.4], [2022.165, -10.2], [2022.439, -10.7], [2022.478, -8], [2022.532, -6.4], [2022.562, 5.1], [2022.602, -0.2], [2022.645, 0],
           [2022.669, -2.3], [2022.729, 2.1], [2022.754, 4.2], [2022.798, 3.9], [2022.828, 0.8], [2022.885, 1.4], [2022.904, -8], [2022.97, -8.7],
           [2023.035, 0.6], [2023.409, -12.1], [2023.455, -5.8], [2023.48, -10], [2023.58, 67.6], [2023.619, 50.8], [2023.663, 85.7], [2023.707, 95],
           [2023.743, 95.3], [2023.792, 95.9], [2023.838, 96.8], [2023.865, 95.1], [2023.944, 98.9], [2024, 97.4], [2024.039, 104.3], [2024.12, 102],
           [2024.411, 92.1], [2024.438, 107.2], [2024.572, 96.8], [2024.601, 94.4], [2024.653, 92.6], [2024.681, 99.9], [2024.739, 94.2], [2024.777, 95.2],
           [2024.807, 102.2]]
      - label: "Canis Major, red dwarf"
        style: points
        points:
          [[2018.698, 95.1], [2018.732, 100.9], [2018.832, 90.6], [2018.855, 95], [2018.895, 99.5], [2018.945, 94.7], [2018.978, 92.6], [2019.022, 92.8],
           [2019.064, 96.9], [2019.107, 98.6], [2019.144, 102.5], [2019.189, 91.8], [2019.213, 101.5], [2019.687, 9.5], [2019.721, -1.4], [2019.756, 7.3],
           [2019.806, -8.7], [2019.844, 3.2], [2019.898, 7.7], [2020.062, 68.7], [2020.087, 74.5], [2020.128, 91.2], [2020.747, 96.7], [2020.787, 99],
           [2020.832, 107], [2020.873, 92.1], [2020.91, 100.4], [2020.958, 95.8], [2021.006, 99], [2021.032, 100], [2021.111, 96.5], [2021.149, 106.2],
           [2021.213, 97.3], [2021.242, 101.9], [2021.272, 96.1], [2021.73, 95.7], [2021.785, 98.4], [2021.815, 92.3], [2021.853, 90.8], [2021.885, 91.8],
           [2022.119, 111.2], [2022.144, 95], [2022.256, 92.6], [2022.73, 93.5], [2022.754, 94.6], [2022.806, 92.6], [2022.829, 92.9], [2022.884, 99.1],
           [2022.925, 89.1], [2022.97, 100.6], [2023.059, 92.6], [2023.093, 103.4], [2023.12, 97.2], [2023.207, 101.4], [2023.249, 103.3], [2023.759, 100.6],
           [2023.796, 101.5], [2023.832, 86.4], [2023.863, 101], [2023.946, 93.2], [2024.036, 100.6], [2024.079, 104.8], [2024.118, 102.4], [2024.199, 95.1],
           [2024.254, 97.7], [2024.78, 95.8], [2024.816, 96.3]]
      - label: "Vulpecula, young star"
        style: points
        points:
          [[2018.272, 105.9], [2018.375, 101.3], [2018.417, 94.9], [2018.445, 95.5], [2018.484, 105.8], [2018.53, 99.5], [2018.568, 102.8], [2018.611, 100.6],
           [2018.654, 100.5], [2018.695, 92], [2018.731, 102.5], [2018.846, 100.2], [2019.274, -5], [2019.34, -0.3], [2019.419, 32.4], [2019.486, 52.1],
           [2019.507, 56.3], [2019.559, 66.9], [2019.596, 72.2], [2019.673, 57.8], [2019.732, 66.5], [2019.811, 70.9], [2019.836, 68.2], [2020.298, 95.8],
           [2020.342, 97.9], [2020.375, 93.9], [2020.405, 89.2], [2020.451, 87.3], [2020.512, 91.5], [2020.542, 91.5], [2020.579, 87], [2020.626, 91.8],
           [2020.663, 99.2], [2020.718, 98.7], [2020.738, 109.9], [2020.793, 102.6], [2020.828, 101.1], [2020.87, 100.9], [2021.24, 101.6], [2021.281, 93.1],
           [2021.336, 116.4], [2021.361, 90.6], [2021.407, 82.4], [2021.445, 87.9], [2021.482, 92.8], [2021.519, 100.5], [2021.567, 103.7], [2021.612, 89.5],
           [2021.691, 95.4], [2021.738, 103], [2021.784, 93.9], [2021.847, 98.4], [2022.256, 104.3], [2022.322, 97.2], [2022.354, 93.7], [2022.392, 99.2],
           [2022.431, 94.5], [2022.48, 89.3], [2022.505, 94.6], [2022.559, 92.9], [2022.589, 99.6], [2022.636, 94.2], [2022.666, 91.4], [2022.726, 102.2],
           [2022.751, 96.2], [2022.797, 109], [2022.827, 128.3], [2023.305, 80.4], [2023.321, 76.6], [2023.377, 82.1], [2023.419, 76], [2023.462, 95.6],
           [2023.491, 85.9], [2023.545, 84.6], [2023.589, 86.4], [2023.624, 98.4], [2023.66, 92], [2023.703, 95.8], [2023.742, 87.5], [2023.791, 90.7],
           [2024.229, 126.1], [2024.283, 73], [2024.326, 97.3], [2024.36, 84.1], [2024.41, 89], [2024.449, 100.9], [2024.49, 101.3], [2024.528, 83.2],
           [2024.574, 95.3], [2024.602, 94.4], [2024.654, 93.2], [2024.681, 93.1], [2024.725, 103.6], [2024.777, 101.4], [2024.809, 85.8]]
      - label: "Andromeda"
        style: points
        points:
          [[2018.422, 103.9], [2018.45, 113], [2018.483, 110.8], [2018.535, 94], [2018.573, 123.4], [2018.62, 115.5], [2018.653, 98.7], [2018.694, 110.7],
           [2018.73, 115.7], [2018.834, 120.8], [2018.852, 119.9], [2018.899, 96.2], [2018.925, 96], [2018.967, 125.4], [2019.016, 102.9], [2019.524, 44.8],
           [2019.559, 57.9], [2019.592, 54], [2019.636, 56.9], [2019.682, 51.9], [2019.721, 63.4], [2019.761, 55.8], [2019.803, 61.4], [2019.832, 77.4],
           [2019.89, 61.2], [2020.003, 75.8], [2020.063, 68.5], [2020.089, 87.6], [2020.122, 78.2], [2020.389, 84.6], [2020.411, 81.8], [2020.471, 69.3],
           [2020.513, 92.7], [2020.543, 93.7], [2020.584, 96], [2020.629, 85.5], [2020.665, 91.1], [2020.72, 76.7], [2020.744, 93.6], [2020.791, 63.7],
           [2020.87, 10.4], [2020.927, 9.5], [2020.952, -15.6], [2021.009, -15.1], [2021.042, -8.7], [2021.105, -17.2], [2021.361, -32.1], [2021.41, -10.3],
           [2021.484, -7.8], [2021.514, -3.1], [2021.578, -5.2], [2021.651, 7.7], [2021.703, 2], [2021.724, -12.7], [2021.787, 12], [2021.85, 4],
           [2022.393, 82.5], [2022.415, 72.5], [2022.519, 69.7], [2022.557, 69.8], [2022.606, 67.4], [2022.639, 78.4], [2022.669, 69.3], [2022.729, 48.2],
           [2022.756, 68.8], [2022.804, 70.2], [2022.829, 68.1], [2022.885, 66.8], [2022.908, 64.1], [2023.376, 101.8], [2023.407, 100.7], [2023.503, 102.8],
           [2023.541, 96.8], [2023.578, 98.2], [2023.621, 112.3], [2023.655, 94.4], [2023.704, 92.8], [2023.746, 121], [2023.791, 103.1], [2023.838, 110.9],
           [2023.862, 96.8], [2023.941, 84.7], [2024.121, 118.6], [2024.335, 124.1], [2024.365, 101.7], [2024.394, 72.8], [2024.568, 122.1], [2024.602, 98.9],
           [2024.654, 70.4], [2024.692, 96.8], [2024.73, 105.6], [2024.78, 108.7], [2024.815, 102.4]]
---

## Plain-language summary

Five stars were simply not there for a while, and later came back. Two of them stayed away for sixteen months. Dust can do this, but it rarely hides a star so completely.

## Introduction

A star that vanishes for good could be a supernova that failed, or something stranger ([Villarroel et al. 2020](https://doi.org/10.3847/1538-3881/ab570f)). Most vanishing stars should return, because a dusty disc or cloud passed in front of them. Total eclipses that last a year or more are rare: Gaia17bpp ([Tzanidakis et al. 2023](https://doi.org/10.3847/1538-4357/aceda7)) and TYC 2505-672-1 ([Rodriguez et al. 2016](https://doi.org/10.3847/0004-6256/151/5/123)) are the best known.

## Methods

I searched all 5 billion ZTF DR23 light curves for gaps: a star recorded on almost every good night, then on none for at least 40 days, then again. This works for stars of about 17th to 20th magnitude. A gap counted only if neighbours on the same part of the detector were recorded on the same nights and if ZTF alerts show light missing exactly at the star. Gaps of white dwarfs fed by a companion were left out. The light left comes from the difference images; a small negative value means that the star was a few percent brighter in the reference image than usual. NEOWISE images were subtracted the same way. Pan-STARRS (from 2009) and Gaia (from 2014) cover the earlier years.

## Results

| Gaia DR4 | RA, Dec (deg) | r | BP−RP | Parallax (mas) |
|---|---|---|---|---|
| 2027448864086237312, Vulpecula | 300.14355, +27.53979 | 19.8 | 3.09 | 0.01 ± 0.19 |
| 457028122803996160, Perseus | 33.39621, +56.53864 | 19.9 | 2.33 | −0.13 ± 0.27 |
| 2953460752455463296, Canis Major | 100.34481, −12.00863 | 19.5 | 2.86 | 1.65 ± 0.17 |
| 2020753392332834816, Vulpecula | 296.58119, +24.51309 | 20.3 | 3.13 | 0.52 ± 0.26 |
| 375404197783072128, Andromeda | 12.29009, +42.55508 | 20.2 | 1.27 | −0.63 ± 0.50 |

| Star | Gone in red light | Left in r | At 3.4 µm |
|---|---|---|---|
| Vulpecula, red giant | Feb 2021 to Jun 2022 | 2 ± 2% | lost 69 ± 10% |
| Perseus | Feb 2022 to Jun 2023 | −5 ± 1.5% | lost 10 to 20% |
| Canis Major, red dwarf | May to Nov 2019 | 3 ± 4% | lost 86 ± 4% |
| Vulpecula, young star | by 11 Apr until 13 May 2019 | under 5% | brightened |
| Andromeda | Nov 2020 to Nov 2021 | −8 ± 3% | lost most (rough) |

- **Vulpecula giant.** The fade and the return took three to five months each, 720 days between the half-light points. The i and r filters lost light almost equally, which ordinary interstellar dust does not do, so the grains are large.
- **Perseus.** It dropped within ten weeks and was back to normal in September 2023. Infrared light passed almost freely, so here the dust is fine. The star is distant and reddened, its type is unknown.
- **Canis Major.** Gaia passed over it 14 times between May and November 2019 without seeing it. This search found it a second time, blindly.
- **Young star.** It brightened a little in February 2019, was gone by April, and in the same month shone 2.6 times brighter than normal at 4.6 µm. In the autumn of 2016 it did the same with a shallower fade. It lies near the star-forming region Sh 2-87 and has strong Hα (r−Hα = 1.5 ± 0.2 in IPHAS). It hides behind dust that it throws out itself.
- **Andromeda.** It fell from 60 to 10% within 16 days. It has no measurable motion and no galaxy around it. If it belongs to M31, it is a supergiant of absolute magnitude −4.4. A star that makes soot, like R Coronae Borealis, should go on glowing in the infrared, and this one dimmed there too. The cause is open.

## Discussion

For the first three the natural explanation is a disc or cloud around an unseen companion, as in ε Aurigae ([Kloppenborg et al. 2010](https://doi.org/10.1038/nature08968)). A second two-year eclipse of the giant would have been noticed since 2009, so its period would be longer than eleven years. For the other two a shorter eclipse could have been missed. Similar cases on Skydex are [Gaia19edi](https://skydex.org/giant-stars-hidden-for-months) and [4141117723467635840](https://skydex.org/gaia-dr4-4141117723467635840-nearly-vanished-2026).

In one quarter of the ZTF sky I also followed the 530 stars whose records stop and do not resume. Only 22 of them show missing light in three or more images: 18 fast-moving stars, two supernovae caught in the reference image, one variable and one unclear case. In that quarter, and in this brightness range, I found no star that was gone for good.

A spectrum of each star in its normal state would show what it is.

The search, the measurements and this text were made together with Claude, an AI model by Anthropic.
