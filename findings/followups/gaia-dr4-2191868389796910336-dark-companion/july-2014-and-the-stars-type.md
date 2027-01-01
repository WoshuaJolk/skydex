---
parent: gaia-dr4-2191868389796910336-dark-companion
id: july-2014-and-the-stars-type
title: "Black hole candidate holds up: readings Gaia left out fit the orbit, and the star's type and distance agree with the entry"
kind: follow-up
author: "Cătălin (@carpati360), with Claude (Anthropic)"
date: 2027-01-01
summary: "Separate code finds the same orbit. It also predicts 14 passes of July 2014 that Gaia's solution left out. Real neighbouring stars say this is most likely a cool, swollen star, not the hot one Gaia lists. The dark companion has 6.5 Suns (4.3 to 11), at least 2.2."
evidence:
  - label: "July 2014 passes, missed by a straight path / a scan-direction error / the orbit"
    value: "2.4 / 1.6 / 0.2 mas; for 110 neighbours a straight path misses by 0.1, scatter 0.3"
  - label: "Gaia fit, 82 passes"
    value: "chi2 534.8 for a straight path, 240.2 for a scan-direction error, 93.1 for an orbit"
  - label: "Dark companion, all data, both types of star"
    value: "6.5 Suns; 4.3 to 11 (68%); 3-sigma lower limit 2.2; 2.4% chance below 3 (entry: 6.2, 4.0 to 11.0)"
  - label: "The same without any distance, star of 1.0 Sun"
    value: "6.0 Suns; 3.9 to 10 (68%); 3.6% chance below 3"
  - label: "Type of the star, from spectrum, colours and dust"
    value: "about 5,500 K; 11 to 24% chance that it is hotter than 6,000 K (Gaia lists 6,649 K)"
  - label: "Lightest dark object that could pass in front and copy the signal"
    value: "about 8 Suns (chi2 worse by 15; 5 Suns by 25)"
  - label: "One / two / three ordinary stars instead"
    value: "chi2 worse by at least 157 / 57 / 27, their own light included"
reproduce:
  command: cd findings/followups/gaia-dr4-2191868389796910336-dark-companion/code/july-2014-and-the-stars-type && python3 audit.py
  files:
    - path: findings/followups/gaia-dr4-2191868389796910336-dark-companion/code/july-2014-and-the-stars-type/chart.csv
      label: The numbers in the chart
    - path: findings/followups/gaia-dr4-2191868389796910336-dark-companion/code/july-2014-and-the-stars-type/audit.py
      label: The whole analysis (numpy, scipy; about five minutes)
    - path: findings/followups/gaia-dr4-2191868389796910336-dark-companion/code/july-2014-and-the-stars-type/fetch_gaia.py
      label: Downloads Gaia's raw readings and spectra, and lists the archive queries
    - path: findings/followups/gaia-dr4-2191868389796910336-dark-companion/code/july-2014-and-the-stars-type/gaia_passes.csv
      label: 82 Gaia DR4 passes and the 14 of July 2014, from the raw readings
    - path: findings/followups/gaia-dr4-2191868389796910336-dark-companion/code/july-2014-and-the-stars-type/july2014_neighbours.csv
      label: The same test on 110 neighbours
    - path: findings/followups/gaia-dr4-2191868389796910336-dark-companion/code/july-2014-and-the-stars-type/brightness.csv
      label: 99 Gaia brightness readings
    - path: findings/followups/gaia-dr4-2191868389796910336-dark-companion/code/july-2014-and-the-stars-type/star_spectrum.csv
      label: The star's Gaia BP/RP spectrum (first 30 numbers of each half) with its covariance
    - path: findings/followups/gaia-dr4-2191868389796910336-dark-companion/code/july-2014-and-the-stars-type/bright_spectra.csv
      label: The same for 402 brighter neighbours of known type
    - path: findings/followups/gaia-dr4-2191868389796910336-dark-companion/code/july-2014-and-the-stars-type/bright_colours.csv
      label: Pan-STARRS colours of 2,171 brighter neighbours
    - path: findings/followups/gaia-dr4-2191868389796910336-dark-companion/code/july-2014-and-the-stars-type/dust_stars.csv
      label: Dust in front of stars within 12 arcminutes
    - path: findings/followups/gaia-dr4-2191868389796910336-dark-companion/code/july-2014-and-the-stars-type/faint_stars.csv
      label: Parallaxes of 3,749 stars of the same brightness and colour
    - path: findings/followups/gaia-dr4-2191868389796910336-dark-companion/code/july-2014-and-the-stars-type/signal.json
      label: "Output: Is the motion real?"
    - path: findings/followups/gaia-dr4-2191868389796910336-dark-companion/code/july-2014-and-the-stars-type/star.json
      label: "Output: Type and distance of the star"
    - path: findings/followups/gaia-dr4-2191868389796910336-dark-companion/code/july-2014-and-the-stars-type/mass.json
      label: "Output: Mass of the companion, and tests"
  data_inputs: "Gaia DR4 epoch astrometry, epoch photometry, BP/RP spectra, gaiadr4.gaia_source and gaiadr4.ap_xp; Pan-STARRS1 colours from the Gaia archive; 2MASS, Pan-STARRS1 and ZTF positions measured by the author of the entry (findings/code/gaia-dr4-2191868389796910336-dark-companion)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-dr4-2191868389796910336-dark-companion/code/july-2014-and-the-stars-type/chart.csv", "x": "brightness", "y": ["miss_mas"], "by": "group"}
    mode: "scatter"
    x_label: "Brightness (magnitude)"
    y_label: "Missed in July 2014 by (mas)"
    series:
      - label: "Neighbours, straight path"
        style: points
        points:
          [[18.043, 0.089], [18.137, 0.323], [18.068, 0.286], [18.154, 0.087], [17.832, -0.228], [17.886, -0.486], [18.168, -0.215], [17.945, -0.078],
           [18.015, 0.059], [18.2, -0.049], [17.503, -1.018], [18.226, 0.27], [18.209, 0.039], [17.79, -0.506], [17.785, -0.146], [17.482, 0.04],
           [17.962, 0.463], [18.431, -0.974], [17.062, -0.112], [17.168, 0.14], [18.235, 0.137], [18.066, -0.103], [18.081, -0.292], [17.763, -0.046],
           [18.14, 0.084], [18.021, -0.086], [18.319, 0.504], [18.266, 0.03], [17.993, 0.42], [18.285, -0.298], [17.866, -0.169], [17.742, 0.515],
           [18.108, 0.03], [18.026, 0.502], [17.495, 0.159], [18.086, -0.23], [18.33, 0.045], [17.912, 0.198], [18.257, 0.392], [17.908, -0.013],
           [17.804, -0.826], [17.849, 0.065], [17.933, -0.07], [17.413, 0.089], [17.745, 0.116], [17.915, 0.154], [17.722, 0.221], [18.346, 0.659],
           [17.63, 0.038], [18.313, -0.097], [18.189, 0.067], [18.237, -0.375], [18.207, 0.35], [18.299, 0.293], [17.365, 0.113], [18.707, 0.269],
           [18.391, -0.199], [17.525, 0.943], [17.417, 0.108], [18.798, 0.064], [17.548, 0.389], [17.877, 0.085], [18.729, 0.29], [18.327, 0.157],
           [18.023, 0.274], [18.037, -0.068], [18.646, 0.15], [18.785, 0.21], [18.306, -0.078], [17.542, 0.064], [17.151, 0.285], [18.32, 0.3],
           [17.057, 0.087], [17.963, 0.28], [17.797, 0.476], [18.354, -0.18], [17.673, 0.171], [18.508, 0.182], [18.37, 0.476], [18.078, -0.605],
           [18.363, -0.219], [17.476, 0.049], [18.33, 0.428], [17.754, 0.195], [18.083, 1.521], [17.495, 0.586], [18.01, -0.338], [17.948, 0.018],
           [17.64, -0.123], [18.103, -0.628], [17.818, 0.18], [18.24, 0.804], [18.214, 0.077], [17.528, 0.401], [17.766, 0.056], [17.868, 0.183],
           [17.557, 0.002], [17.6, 0.221], [17.489, -0.054], [18.094, -0.214], [18.013, -0.029], [17.703, 0.242], [17.594, -0.087], [17.441, -0.216],
           [18.049, 0.729], [18.339, 0.531], [18.346, -0.188], [17.704, 0.614], [20.018, 4.617]]
      - label: "This star, straight path"
        style: points
        points:
          [[17.908, 2.382]]
      - label: "This star, scan-direction error"
        style: points
        points:
          [[17.908, 1.64]]
      - label: "This star, orbit"
        style: points
        points:
          [[17.908, -0.17]]
---

## What this adds

Andrew Montague (@montnyc) found this star and its dark companion. His page leaves two doubts: Gaia lists the star among its possibly false signals, and the mass depends on what kind of star it is. We reduced Gaia's raw readings again, wrote our own orbit fit, and tested both. For the ground positions we use his measurements.

## The motion is real

**A test with readings the entry did not use.** Gaia passed over this star 14 times within two days in July 2014, during its special start-up scanning. Gaia's own solution left these passes out, for this star and for its neighbours, and so did the entry. We fitted each explanation to the other 82 passes and looked at what it predicts for July 2014.

| Explanation | Chi2, 82 passes | Misses July 2014 by |
| --- | --- | --- |
| Straight path | 534.8 | 2.4 mas |
| Error tied to the scan direction | 240.2 | 1.6 mas |
| Orbit | 93.1 | 0.2 mas |

The chart shows that these passes can be trusted: for 110 neighbours, a straight path misses them by 0.1 mas, with a scatter of 0.3. (Three neighbours are off by more than 1.3 mas; one of them, by 14 mas, is outside the chart.)

- **Why Gaia flags it.** With these scans, an orbit of this shape looks much like a scan-direction error. About half of the similar orbits we simulated look at least as suspicious. In 100 simulated false signals, an orbit never fits better than the scan-direction error; here it is better by 180 in chi2.
- **Not a dark object passing in front.** The entry found that such an object fits the positions almost as well, and could not get Gaia's brightness readings. They can be downloaded now. The star did not brighten: an object passing within 3 Einstein radii would add at least 0.018 magnitudes, and we see 0.06 ± 0.12 of that. With its own yearly parallax included, nothing lighter than about 8 Suns fits. So this way out needs a black hole too.
- **What the test does not show.** Smooth curves of fifth and seventh order, with more free numbers than an orbit, also predict July 2014. Gaia has not seen the orbit repeat.

## The star is probably cool and swollen

The entry takes the star as slightly evolved, cool and of about 1.0 Sun. Gaia's own estimate, which the entry does not mention, is a hotter star of 6,649 K behind much more dust. We compared the star with real neighbours whose types are better known.

| Evidence | Points to |
| --- | --- |
| Gaia's BP/RP spectrum, against 402 brighter stars | Two options, about 5,300 or 7,000 K; leans hot |
| Pan-STARRS colours, against 2,171 stars | Cool, about 5,400 K |
| Dust in front of 180 stars within 8 arcminutes, at similar distances | Cool: 3% have as much dust as the hot option needs |

- **Together:** about 5,500 K, with an 11 to 24% chance of more than 6,000 K, depending on how much of the spectrum we use. Gaia's type is probably wrong, but not ruled out. This supports the entry.
- **Swollen, not an ordinary dwarf.** This matters more than hot or cool, because a dwarf would be nearer and its companion lighter. A cool dwarf fits the spectrum worse than a cool swollen star. Given the same noise, real dwarfs look this swollen in 1 to 2% of tries (29 stars), and real swollen stars in 13 to 31% (74 stars).
- **Distance:** 8,900 light-years (7,600 to 10,500). Stars of this brightness and colour are spread so widely that the orbit itself still decides.

## Mass of the dark companion

| The star | Mass in Suns (68%) | 3-sigma lower limit | Chance below 3 Suns |
| --- | --- | --- | --- |
| Cool | 6.4 (4.2 to 11) | 2.2 | 2.9% |
| Hot | 7.3 (4.9 to 12) | 2.7 | 0.5% |
| **Both, weighted** | **6.5 (4.3 to 11)** | **2.2** | **2.4%** |
| Cool and certainly swollen | 6.8 (4.6 to 11) | 2.6 | 0.6% |
| Ordinary cool dwarf | 3.2 (2.5 to 4.6) | 1.7 | 41% |

Ranges assume that all masses are equally likely on a log scale. "Weighted" gives the hot star a 15% chance before its distance is compared with the orbit; 5% or 35% changes the mass by 0.2 Suns at most.

- **Light companions fit badly.** Holding the companion at 1.4, 2 or 3 Suns costs 27, 12 and 4 in chi2. One, two or three ordinary stars cost at least 157, 57 and 27.
- **If heavy companions are very rare, 3 Suns is not safe.** If those above 3 Suns were 100 times rarer than lighter ones, an extreme test, the chance of less than 3 Suns would be 75% for a cool star, and 38% for one that is certainly swollen.
- **Gaia's two telescopes disagree.** Each alone gives 27 (11 to 104) or 3.7 (2.5 to 6.6) Suns, because the parallax comes out at 0.25 or 0.47 mas. The ranges overlap, but this shows how steeply the mass depends on the distance.
- **One day matters.** On 27 April 2019 the star looks oddly faint in one of two passes. Without that day the mass is 4.9 (3.3 to 7.9), with a 10% chance below 3.

## Limits

- **There is no speed yet,** so this stays a candidate.
- The star's type rests on Gaia's types for the brighter neighbours. The Pan-STARRS comparison uses one patch of sky, 1.5 degrees to the north.
- Two other AI models worked blind on anonymous copies of the data, with their own code. With all data and no distance they found 5.9 and 6.0 Suns, and with the star's type 6.1 and 6.6. They also showed that our first masses were up to 15% too heavy at the upper end, because of a poor sampling method; the numbers here come from a better one. This is a check of our calculation, not an independent confirmation. They have not seen this final version, and no outside astronomer has.

## Next steps

- **One good spectrum** would tell whether the star is hot or cool, swollen or not, and so its distance and the companion's mass.
- **The star's speed**, measured at least twice over the next two years, as the entry asks.
