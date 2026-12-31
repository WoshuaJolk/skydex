---
id: wdj2010p2126-sudden-drops
name: "WDJ2010+2126: a very hot white dwarf that keeps dropping by about 14%"
short_description: "A hot dead star that keeps switching between two brightness levels, with four sudden 14% drops since 2021"
claim: "The hot white dwarf candidate WDJ201058.62+212600.99 (Gaia DR4 1829649475346614400, G 18.5) switches between two brightness levels about 0.16 mag apart in g and 0.12 in r. It dropped suddenly at the start of November 2021, in November 2022, in early July 2023 and in early June 2024, and climbed back more slowly each time (ZTF). Gaia DR4 shows an earlier rise and fall of about 0.14 mag, ending in spring 2015. Avi Agola found the November 2022 drop, another in July 2013 (Pan-STARRS), and the pattern of two levels. Gaia DR4 already flags the star as variable, without describing how. The cause is unknown."
claim_type: "measurement: new behaviour of a catalogued star (no prior report found as of 2026-12-30)"
status: candidate
kind: white-dwarf
uat: ["White dwarf stars", "Variable stars"]
moving: false
discoverer: "Paul Friend (@paulamihc)"
discovered_date: "2026-12-30"
viewer: data-plot
coords:
  ra_deg: 302.744250
  dec_deg: 21.433587
  epoch_mjd: 57388.0
identifiers:
  - Gaia DR4 1829649475346614400
  - Gaia DR3 1829649475346614400
  - WDJ201058.62+212600.99
  - ZTF22aaswldw
summary_rows:
  - {label: Four sudden drops, value: "November 2021, November 2022, July 2023, June 2024", dim: "0.15 to 0.18 mag in g, 0.12 to 0.15 in r; November 2022 found by Avi Agola"}
  - {label: Two levels, value: "g 18.22 and 18.38, r 18.68 and 18.80", dim: "each repeats to within about 0.02 mag; pattern found by Avi Agola"}
  - {label: Earlier changes, value: "drops in July 2013 and spring 2015", dim: "2013: Pan-STARRS, found by Avi Agola; 2015: Gaia, about 0.14 mag"}
  - {label: Neighbours, value: "at most 2 of 153 to 260 change as much", dim: "stars of similar brightness within 2 arcminutes, same images"}
  - {label: The star, value: "about 37,000 K, 640 parsecs", dim: "from colours and parallax only; no spectrum of its type published that we found"}
reproduce:
  command: "python3 findings/code/wdj2010p2126-sudden-drops/quoted.py"
  files:
    - {path: findings/code/wdj2010p2126-sudden-drops/lightcurve.csv, label: "The numbers in the chart, 10-day averages"}
    - {path: findings/code/wdj2010p2126-sudden-drops/ztf_nights.csv, label: "Every ZTF exposure used, with the neighbour correction"}
    - {path: findings/code/wdj2010p2126-sudden-drops/neighbours.csv, label: "Change of the star and of each neighbour across each drop"}
    - {path: findings/code/wdj2010p2126-sudden-drops/gaia_dr4_transits.csv, label: "Gaia DR4 brightness, 2014 to 2019"}
    - {path: findings/code/wdj2010p2126-sudden-drops/recheck_catalogue.csv, label: "Recheck: change and ZTF fit quality of the star and its nearest neighbours"}
    - {path: findings/code/wdj2010p2126-sudden-drops/recheck_images.csv, label: "Recheck: change in circles of four sizes on the ZTF images"}
    - {path: findings/code/wdj2010p2126-sudden-drops/levels.py, label: "Prints the two levels and the November 2022 drop"}
    - {path: findings/code/wdj2010p2126-sudden-drops/gaia_neighbour_check.csv, label: "Gaia: the star against 58 neighbours, visit by visit"}
    - {path: findings/code/wdj2010p2126-sudden-drops/quoted.py, label: "Prints the numbers for the 2021, 2023 and 2024 drops"}
    - {path: findings/code/wdj2010p2126-sudden-drops/measure.py, label: "How the ZTF table was made"}
  data_inputs: "ZTF DR24 light curves, public HATS files (Norder 6, Npix 13000); Gaia DR4 epoch photometry from the Gaia archive"
credit:
  observed_by: "Zwicky Transient Facility (ZTF); Gaia (ESA/DPAC)"
  measured_by: "Claude (Anthropic), from public ZTF and Gaia light curves"
  found_by: "Paul Friend, with search and analysis by Claude (Anthropic). The drops of July 2013 and November 2022, and the pattern of two fixed levels, were found by Avi Agola (@Phytonking), with Claude (Anthropic). The white dwarf itself was catalogued by Gentile Fusillo et al. 2021"
data:
  survey: "ZTF, Gaia"
  release: "ZTF Data Release 24; Gaia DR4 epoch photometry"
  usage_rules: "Public data. ZTF: Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation (AST-1440341, AST-2034437), via the NASA/IPAC Infrared Science Archive"
known_check:
  date: "2026-12-30"
  sources:
    - "SIMBAD, South African mirror (data to April 2026), AAVSO VSX, ALeRCE, VizieR"
    - "van Roestel et al. 2026 (arXiv:2609.08923), by name and position"
    - "Stasiulis 2026 (Zenodo 25646995); C. Vander Galien, wd-fading-gaia-dr4"
    - "UoA-eResearch white dwarf list (GitHub) and other white dwarf projects; GitHub code search by name and number"
    - "Skydex entries and data files, including the hot white dwarf follow-up on MCT 0413-4029"
  result: "No earlier report of these changes found. Gaia DR4 flags the star as variable (class WD). It appears in several projects only as a comparison star or in lists of white dwarfs searched. ALeRCE has one unclassified ZTF alert. NED and the Transient Name Server were not checked."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/wdj2010p2126-sudden-drops/lightcurve.csv", "x": "year", "y": ["pct_of_normal"], "err": "error", "by": "band"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Brightness, % of its 2018 to 2019 level"
    series:
      - label: "Green light (g)"
        style: points
        points:
          [[2018.242, 100.12, 1.93], [2018.315, 99.63, 2.94], [2018.402, 96.64, 1.22], [2018.432, 99.48, 1.03], [2018.457, 101.57, 0.94], [2018.5, 100.73, 1.23], [2018.538, 99.9, 1.2], [2018.561, 105.18, 3.18],
           [2018.591, 99.14, 1.29], [2018.626, 99.26, 1.49], [2018.671, 100.67, 1.2], [2018.7, 100.89, 1.04], [2018.728, 101.27, 2.02], [2018.841, 99.95, 1.21], [2019.438, 98.77, 1.22], [2019.463, 101.05, 2.32],
           [2019.491, 99.17, 0.82], [2019.529, 99.85, 1.02], [2019.552, 101.4, 1.19], [2019.578, 100.11, 0.67], [2019.604, 99.65, 0.65], [2019.634, 102.09, 3.42], [2019.654, 98.41, 2.32], [2019.687, 99.16, 1.47],
           [2019.773, 100.44, 1.47], [2019.8, 95.22, 1.68], [2019.822, 103.23, 1.47], [2020.315, 101.74, 1.21], [2020.345, 104.33, 3.49], [2020.368, 108.74, 1.72], [2020.401, 110.78, 2.36], [2020.445, 112.09, 3.51],
           [2020.506, 111.28, 3.61], [2020.535, 116.43, 1.2], [2020.565, 114.89, 1.78], [2020.589, 114.44, 1.34], [2020.651, 113.97, 1.61], [2020.664, 112.92, 1.85], [2020.73, 113.17, 0.8], [2020.746, 115.9, 2.53],
           [2020.784, 114.53, 0.96], [2020.805, 117.06, 1.19], [2020.834, 114.1, 1.85], [2020.893, 116.78, 1.1], [2021.253, 113.81, 3.32], [2021.273, 112.83, 1.12], [2021.305, 113.69, 1.94], [2021.336, 113.08, 1.13],
           [2021.352, 115.46, 0.88], [2021.388, 117.27, 1.11], [2021.415, 117.46, 2.72], [2021.44, 113.41, 1.13], [2021.466, 110.85, 2.15], [2021.496, 114.6, 1.49], [2021.515, 116.86, 1.11], [2021.546, 118.73, 1.67],
           [2021.578, 116.43, 1.44], [2021.602, 116.55, 1.11], [2021.627, 117.8, 3.88], [2021.654, 115.82, 1.62], [2021.682, 116.65, 2.37], [2021.71, 114.16, 2.37], [2021.743, 116.71, 2.15], [2021.79, 117.14, 1.47],
           [2021.817, 115.57, 1.11], [2021.848, 100.68, 1.29], [2022.263, 110.41, 2.93], [2022.313, 114.48, 1.55], [2022.332, 113.81, 1.61], [2022.363, 114.66, 1.11], [2022.398, 120.49, 1.28], [2022.428, 118.34, 1.43],
           [2022.45, 117.66, 1.09], [2022.48, 115.87, 1.6], [2022.509, 118.49, 1.63], [2022.521, 117.66, 1.35], [2022.56, 117.96, 0.78], [2022.59, 118.53, 1.86], [2022.619, 118.49, 0.95], [2022.644, 118.13, 1.19],
           [2022.668, 119.08, 2.18], [2022.71, 121.08, 2.15], [2022.725, 118.41, 1.32], [2022.753, 117.21, 1.35], [2022.775, 116.13, 2.72], [2022.833, 115.02, 3.65], [2022.863, 106.34, 3.63], [2022.89, 99.88, 1.49],
           [2023.302, 116.03, 1.2], [2023.36, 116.86, 1.63], [2023.384, 116.24, 2.6], [2023.471, 117.03, 1.65], [2023.488, 113.06, 2.03], [2023.526, 98.88, 1.22], [2023.545, 99.45, 1.6], [2023.569, 99.16, 1.33],
           [2023.598, 100.43, 1.39], [2023.622, 99.18, 1.55], [2023.655, 99.36, 1.46], [2023.682, 100.89, 1.7], [2023.709, 100.89, 1.05], [2023.738, 97.14, 2.26], [2023.765, 102.7, 1.04], [2023.794, 102.55, 1.35],
           [2023.823, 106.69, 2.39], [2023.846, 104.16, 1.95], [2024.307, 114.09, 2.69], [2024.372, 116.6, 1.11], [2024.402, 117.98, 2.08], [2024.421, 112.93, 3.3], [2024.452, 102.34, 1.04], [2024.498, 101.65, 1.9],
           [2024.525, 100.9, 1.21], [2024.561, 98.48, 1.51], [2024.585, 104.15, 1.18], [2024.613, 102.73, 2.32], [2024.646, 101.58, 2.36], [2024.67, 103.82, 0.92], [2024.696, 102.79, 2.13], [2024.778, 103.9, 1.75],
           [2024.806, 100.23, 1.08], [2024.916, 101.11, 1.81], [2024.938, 96.7, 2.46], [2025.268, 97.08, 1.51], [2025.329, 93.95, 3.63], [2025.354, 98.6, 2.28], [2025.384, 101.57, 1.57], [2025.408, 102.49, 2.83],
           [2025.434, 102.28, 1.2], [2025.463, 103.32, 1.12], [2025.494, 103.74, 2.08], [2025.519, 108.37, 0.9], [2025.548, 106.89, 2.37], [2025.571, 110.6, 0.89], [2025.606, 109.62, 2.19], [2025.626, 114.82, 1.12],
           [2025.654, 109.9, 1], [2025.68, 113.22, 0.96], [2025.71, 114.04, 1.38], [2025.739, 113.69, 3.15], [2025.76, 112.97, 2.9], [2025.79, 115.37, 2.15]]
      - label: "Red light (r)"
        style: points
        points:
          [[2018.27, 98.16, 2.05], [2018.376, 100.61, 1.78], [2018.402, 98.09, 3.07], [2018.431, 100.48, 1.66], [2018.454, 99.61, 1.44], [2018.499, 97.14, 1.37], [2018.565, 98.8, 1.43], [2018.586, 105.1, 1.43],
           [2018.615, 100.28, 0.19], [2018.648, 102.82, 1.39], [2018.669, 104.65, 1.65], [2018.7, 102.74, 1.42], [2018.73, 99.49, 1.42], [2018.841, 97.43, 2.07], [2019.001, 96.02, 1.86], [2019.281, 98.78, 2.04],
           [2019.301, 99.13, 1.66], [2019.414, 98.49, 1.85], [2019.439, 99.35, 1.66], [2019.467, 96.02, 2.3], [2019.49, 100.49, 2.24], [2019.528, 100.32, 0.51], [2019.544, 99.74, 0.5], [2019.579, 99.66, 0.97],
           [2019.607, 100.83, 0.5], [2019.625, 98.91, 0.85], [2019.693, 98.03, 0.66], [2019.709, 100.3, 0.99], [2019.768, 100, 1.94], [2019.843, 97.94, 1.65], [2019.991, 94.43, 1.72], [2020.007, 98.21, 2.91],
           [2020.341, 105.93, 3.62], [2020.367, 107.73, 1.92], [2020.402, 108.84, 1.76], [2020.453, 110.57, 1.34], [2020.478, 115.24, 1.71], [2020.506, 112.39, 1.53], [2020.536, 114.56, 1.37], [2020.563, 113.69, 0.96],
           [2020.587, 114.97, 1.78], [2020.617, 117.01, 1.25], [2020.649, 116.11, 2.37], [2020.67, 112.02, 1.16], [2020.752, 110.24, 2.51], [2020.788, 114.27, 1.73], [2020.804, 108.81, 1.91], [2020.833, 114.75, 2.02],
           [2020.869, 112.15, 1.53], [2020.891, 116.22, 1.91], [2020.917, 117.55, 1.83], [2021.114, 112.63, 3.76], [2021.136, 106.07, 2.65], [2021.17, 108.87, 2.13], [2021.183, 110.43, 1.53], [2021.273, 111.9, 2.27],
           [2021.299, 109.89, 1.55], [2021.336, 116.77, 3.21], [2021.352, 114.43, 1.08], [2021.392, 111.74, 2.02], [2021.412, 116.95, 1.5], [2021.44, 114.58, 1.74], [2021.492, 114.06, 2.22], [2021.523, 110.48, 1.89],
           [2021.546, 111.49, 1.99], [2021.602, 117.15, 1.49], [2021.683, 114.98, 1.18], [2021.717, 111.74, 2.4], [2021.738, 114.46, 2.43], [2021.846, 100.33, 2.72], [2021.874, 101.66, 2.01], [2021.895, 100.12, 2.17],
           [2022.125, 103.22, 2.63], [2022.138, 102.66, 2.22], [2022.259, 106.99, 2.24], [2022.349, 110.3, 1.94], [2022.367, 107.34, 1.36], [2022.394, 115.82, 1.41], [2022.427, 114.98, 1.75], [2022.45, 117.44, 1.46],
           [2022.479, 111.42, 2.24], [2022.505, 116.09, 1.83], [2022.536, 113.43, 1.85], [2022.565, 114.78, 1.31], [2022.614, 115.35, 1.5], [2022.644, 116.71, 1.5], [2022.67, 115.65, 3.23], [2022.73, 117.21, 1.82],
           [2022.753, 117.66, 1.14], [2022.774, 117.17, 2.13], [2022.808, 115.4, 1.72], [2022.827, 111.33, 1.88], [2022.871, 102.51, 1.99], [2022.894, 99.17, 1.66], [2022.939, 105.73, 3.51], [2022.969, 107.3, 1.52],
           [2023.137, 113.22, 2.25], [2023.269, 110.37, 1.88], [2023.306, 114.76, 1.5], [2023.36, 112.05, 1.53], [2023.384, 114.89, 1.78], [2023.467, 115.31, 1.5], [2023.485, 114.02, 2.93], [2023.523, 103.09, 1.41],
           [2023.547, 101.5, 1.27], [2023.598, 101.46, 1.42], [2023.622, 94.99, 2.87], [2023.655, 104.67, 1.95], [2023.685, 100.12, 2.46], [2023.712, 101.85, 1.66], [2023.736, 101.79, 2.14], [2023.765, 102.84, 3.22],
           [2023.795, 101.08, 1.21], [2023.843, 101.12, 2.17], [2023.956, 105.37, 1.83], [2024.121, 108.4, 1.9], [2024.159, 109.7, 2.45], [2024.263, 118, 1.81], [2024.306, 112.41, 1.85], [2024.333, 113.71, 3.6],
           [2024.372, 113.34, 1.53], [2024.397, 111.24, 1.53], [2024.421, 108.67, 3.28], [2024.452, 100.61, 1.43], [2024.48, 101.83, 1.61], [2024.509, 102.37, 0.15], [2024.532, 101.4, 1.52], [2024.561, 103.25, 1.53],
           [2024.585, 102.48, 2.01], [2024.645, 101.45, 1.54], [2024.67, 101.21, 1.52], [2024.696, 106.23, 1.93], [2024.723, 98.64, 3.07], [2024.781, 99.49, 1.72], [2024.81, 100.78, 3.9], [2024.859, 99.52, 2.53],
           [2024.886, 104.06, 1.95], [2025.143, 100.61, 3.63], [2025.153, 101.04, 2.42], [2025.223, 101.22, 1.62], [2025.268, 96.84, 2.07], [2025.354, 101.85, 1.91], [2025.401, 100.58, 2.4], [2025.432, 105.22, 2.66],
           [2025.464, 102.72, 1.41], [2025.488, 105.42, 1.71], [2025.519, 107.05, 1.82], [2025.546, 104.41, 3.37], [2025.571, 109.46, 1.22], [2025.6, 106.94, 2.33], [2025.626, 109.11, 2.96], [2025.654, 106.97, 1.77],
           [2025.677, 110.25, 1.68], [2025.709, 110.19, 1.8], [2025.735, 111.97, 2.91], [2025.76, 113.18, 1.71], [2025.798, 111.3, 2.68]]
---

## Plain-language summary

This is the hot core left behind by a dead star. It keeps switching between the same two brightness levels. Four times since 2021 it has lost about a seventh of its light within days or a few weeks, then climbed back more slowly. Nobody knows for certain why a few very hot white dwarfs do this.

## Introduction

van Roestel et al. (2026) described three very hot white dwarfs whose light wanders over months and years. Others have since found that similar stars drop suddenly and recover slowly ([MCT 0413-4029](https://skydex.org/mct-0413-4029), [KUV 21168+7338](https://skydex.org/kuv-21168-7338), and Stasiulis 2026 on Zenodo). We think this star belongs with them.

## Methods

We searched ZTF light curves of about 10,700 white dwarfs for fades seen in both green and red light. We then compared this star with neighbours of similar brightness in the same images, because ZTF's calibration can drift by up to 0.1 mag over a small patch of sky for months. That check removed three other candidates.

It isn't enough by itself. On 30th December Avi Agola [showed](https://skydex.org/wdj0239p2656-fade-2024-2025#followup-the-fade-is-a-camera-effect-a-neighbour-shares-it) that a fade we'd posted for another star was a camera effect, limited to a spot too small for that check to notice. So we've since tested this star in three stricter ways: against its closest neighbours whatever their brightness, by ZTF's own fit score, and by measuring its light directly on the images.

## Results

| Drop | Green (g) | Red (r) |
| --- | --- | --- |
| About 2nd November 2021 | 0.17 ± 0.03 mag | 0.12 ± 0.03 mag |
| Between 7th and 14th November 2022 | 0.18 ± 0.01 | 0.15 ± 0.02 |
| Early July 2023 | 0.17 ± 0.01 | 0.14 ± 0.02 |
| Early June 2024 | 0.15 ± 0.01 | 0.12 ± 0.01 |

We missed the November 2022 drop. Avi Agola found it, and our own measurements show it too. It was shorter than the others: by late December the star was already part of the way back in red.

**The star moves between two levels.** Agola's [follow-up](https://skydex.org/wdj2010p2126-sudden-drops#followup-two-fixed-levels-and-two-more-drops) pointed this out, and our data agree. In the five bright spells since 2020 it was at about 18.22 in green and 18.68 in red. In the five faint ones since 2018 it was at about 18.38 and 18.80. Each level repeats to within about 0.02 mag. The latest climb, in 2025, had brought it back to the bright level by the time the data end that October.

**The 2015 change was a rise and then a fall.** Gaia caught the star brightening from October 2014, to a peak about 0.14 mag above its later level in February 2015. By 18th April it had dropped again, and it stayed low until Gaia's data end in 2019. We'd first given the size as 0.17 mag. That was too big, because a faint source beside the star adds some light when Gaia scans in certain directions.

Agola also reports a drop in July 2013, from Pan-STARRS images. We haven't checked that one ourselves.

**The stricter tests agree that the drops are real.** The four nearest stars brighter than magnitude 18.5, all within 22″, change by less than 0.02 mag in every drop. About 25″ away, one star varies all the time and a close pair gets muddled together on some nights, but neither follows this star's drops. The fit score doesn't rise in the 2023 and 2024 drops. In 2021 it rises in green (0.78 to 1.05, from only seven images) but hardly in red. On the images, the star is fainter by about the same amount in circles of 1.5, 2.5 and 4 pixels, while a smeared star would look normal in the larger ones. ZTF also saw the star on a different part of its camera (field 1637), which shows the same faint level in 2018 and 2019, the same bright level in 2020 and 2021, and the same faint level after the 2023 and 2024 drops.

The 2015 change is real too. We compared the star with 58 neighbours in Gaia's data. Of the 52 steady ones, none was more than 0.02 mag brighter on average over the five visits when this star was up by 0.11 mag. Agola found the same with 118 neighbours.

## Discussion

Clumps of rubble crossing the star, or a change on its own surface, could both explain this. We can't tell which. The drops are shallower in red, at about 0.8 times their depth in green. Agola points out that something blocking all colours equally doesn't fit that, and that random clumps of rubble wouldn't easily give the same depth every time.

The temperature comes from colours, so it's uncertain, and the only published spectral type is an unsure one. A Gaia source of G 22.1 lies 0.39″ away, but it's too faint to cause a 14% change. A spectrum is the obvious next step.

## Corrections

- 2026-12-30: added stricter checks for camera effects, after Avi Agola's follow-up on another of our pages. The results on this page are unchanged.
- 2026-12-31: updated after Avi Agola's [follow-up](https://skydex.org/wdj2010p2126-sudden-drops#followup-two-fixed-levels-and-two-more-drops). Added the November 2022 drop, which we'd missed, the two brightness levels and the July 2013 drop, all found by Agola. Corrected the size of the 2015 change from about 0.17 to about 0.14 mag, and the distance of the faint neighbour from 0.6″ to 0.39″. Added our own check of the 2015 change against neighbouring stars.
