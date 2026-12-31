---
parent: gaia-dr4-5626179528799058176-dark-companion
id: cfht-position-remeasured
title: "Black hole candidate holds up: our own CFHT measurement finds the star where a heavy dark companion would have moved it"
kind: follow-up
author: "Cătălin (@carpati360), with Claude (Anthropic)"
date: 2026-12-31
summary: "Separate code on Gaia's raw readings and on the two CFHT images finds the same orbit and the same shift. Without ATLAS the dark companion has 17 Suns (9 to 36), at least 3.3. The mass falls quickly if the star is nearer, and less than one turn has been seen."
evidence:
  - label: "Shift east of Gaia's straight path in the CFHT images"
    value: "6.7 and 8.6 mas, mean 7.6 (entry: 7.4 and 8.8, mean 8.1)"
  - label: "The same for 102 ordinary stars without a close neighbour"
    value: "scatter 1.2 mas, largest 4.9 mas"
  - label: "Dark companion, Gaia and our CFHT position"
    value: "17 Suns; 9.4 to 36 (68%); 3-sigma lower limit 3.3 (entry, with Las Cumbres: 17, 8.9 to 36, limit 3.1)"
  - label: "Dark companion, all images"
    value: "20 Suns; 12 to 35 (68%); 3-sigma lower limit 4.8 (entry: 19, 11 to 33, limit 4.3)"
  - label: "Gaia fit, 108 passes"
    value: "chi2 769.9 for a straight path, 97.7 for an orbit"
  - label: "One / two / three ordinary stars instead, all images"
    value: "chi2 worse by at least 142 / 72 / 46, their own light included"
  - label: "If the parallax is 0.40 mas instead of about 0.29"
    value: "9.3 Suns; 6.3 to 15 (68%); 3-sigma lower limit 3.0 (all images)"
reproduce:
  command: cd findings/followups/gaia-dr4-5626179528799058176-dark-companion/code/cfht-position-remeasured && python3 audit.py
  files:
    - path: findings/followups/gaia-dr4-5626179528799058176-dark-companion/code/cfht-position-remeasured/chart.csv
      label: The numbers in the chart
    - path: findings/followups/gaia-dr4-5626179528799058176-dark-companion/code/cfht-position-remeasured/audit.py
      label: The whole analysis (numpy, scipy, pandas; about three minutes)
    - path: findings/followups/gaia-dr4-5626179528799058176-dark-companion/code/cfht-position-remeasured/fetch_and_measure.py
      label: Makes the tables from the Gaia archive and the CFHT images (needs astropy)
    - path: findings/followups/gaia-dr4-5626179528799058176-dark-companion/code/cfht-position-remeasured/gaia_passes.csv
      label: 108 Gaia DR4 passes, from the raw readings
    - path: findings/followups/gaia-dr4-5626179528799058176-dark-companion/code/cfht-position-remeasured/cfht_stars.csv
      label: Every star measured in the two CFHT images, two ways
    - path: findings/followups/gaia-dr4-5626179528799058176-dark-companion/code/cfht-position-remeasured/hidden_star_search.csv
      label: Search for a faint star beside this one and beside two known close pairs
    - path: findings/followups/gaia-dr4-5626179528799058176-dark-companion/code/cfht-position-remeasured/similar_stars.csv
      label: Gaia DR4 stars of the same colour, temperature and dust within 3 degrees
    - path: findings/followups/gaia-dr4-5626179528799058176-dark-companion/code/cfht-position-remeasured/position.json
      label: "Output: The star's place in the CFHT images"
    - path: findings/followups/gaia-dr4-5626179528799058176-dark-companion/code/cfht-position-remeasured/orbit.json
      label: "Output: The orbit, and smooth curves instead"
    - path: findings/followups/gaia-dr4-5626179528799058176-dark-companion/code/cfht-position-remeasured/mass.json
      label: "Output: Mass of the companion, tests, and ordinary stars instead"
  data_inputs: "Gaia DR4 epoch astrometry, gaiadr4.gaia_source and gaiadr4.ap_xp; CFHT MegaCam images 2867281 and 2867282 (CADC); Las Cumbres and ATLAS positions and the brightness table measured by the author of the entry (findings/code/gaia-dr4-5626179528799058176-dark-companion)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-dr4-5626179528799058176-dark-companion/code/cfht-position-remeasured/chart.csv", "x": "east_mas", "y": ["north_mas"], "by": "group"}
    mode: "scatter"
    x_label: "Distance east of the place Gaia predicts (mas)"
    y_label: "Distance north (mas)"
    series:
      - label: "Ordinary stars"
        style: points
        points:
          [[0.484, 2.825], [-0.078, -1.053], [-0.223, -0.277], [-2.212, 2.583], [0.48, 0.293], [0.434, 2.145], [1.257, 4.49], [-1.158, 0.058],
           [-1.484, 4.119], [0.683, 2.55], [-0.119, 7.463], [0.801, 1.116], [0.091, 1.702], [0.947, 3.763], [0.616, -0.572], [-1.117, -0.298],
           [-1.892, -1.086], [-0.37, 6.78], [0.992, -0.123], [-0.595, 1.545], [-0.467, -0.033], [1.479, -0.143], [-0.902, 3.974], [-1.716, 2.127],
           [-0.954, 0.882], [-1.09, 5.55], [0.759, -0.709], [3.594, -3.528], [1.422, 1.85], [-0.834, 7.26], [-1.061, -2.745], [0.758, 2.79],
           [0.248, 0.616], [-0.763, 0.964], [0.372, 0.316], [-1.045, 3.208], [-0.809, -4.337], [-0.703, 7.034], [1.832, 4.137], [-0.597, 3.25],
           [-0.254, 1.997], [-1.498, 0.098], [0.729, -1.926], [1.643, -1.398], [0.521, 2.95], [0.679, 0.633], [0.575, 7.554], [0.148, -1.108],
           [-0.619, 0.914], [-0.633, 1.915], [0.64, -5.726], [-0.434, 5.137], [-1.86, 0.318], [-0.123, 1.906], [1.068, 2.172], [1.737, 0.267],
           [-2.273, -0.642], [-0.099, -2.07], [0.852, 2.187], [2.322, -4.732], [-0.604, -3.598], [-1.607, -1.177], [-0.429, -3.143], [-0.774, 2.296],
           [0.464, -1.154], [-1.119, 1.346], [-0.809, -0.238], [-0.487, 1.487], [-1.271, 3.325], [0.672, -3.273], [0.667, 5.069], [-2.146, -1.176],
           [-2.395, 2.074], [0.689, -2.855], [2.06, 2.389], [0.482, 0.353], [-0.144, 3.955], [0.112, 3.3], [-1.151, 3.376], [-4.846, 9.237],
           [-0.465, 0.911], [0.607, 4.51], [-0.033, 0.541], [0.909, 4.071], [0.364, 0.083], [0.963, -1.688], [0.638, 2.608], [0.568, 1.41],
           [0.597, -3.886], [0.376, -0.967], [-0.591, 2.723], [0.979, 0.682], [1.548, 0.294], [-0.696, -0.197], [1.001, 5.021], [-2.868, -0.832],
           [-1.278, -2.044], [-0.243, -0.801], [1.547, 2.086], [-1.114, -2.828], [0.152, 4.541], [-0.612, 1.232]]
      - label: "Ordinary stars with another star within 2 arcsec"
        style: points
        points:
          [[-1.091, -0.159], [-0.546, -0.517], [-9.998, 4.797], [-0.778, 4.164], [-1.555, -1.299], [-7.027, 6.655]]
      - label: "This star"
        style: points
        points:
          [[7.622, 1.76]]
---

## What this adds

Tharindu Jayasinghe (@tjayasinghe) found this star and measured it in the CFHT, Las Cumbres and ATLAS images. Gaia alone does not settle the mass; the images do. So we downloaded the two CFHT images and measured the star again with our own code. We also reduced Gaia's raw readings again and wrote our own orbit fit. For Las Cumbres and ATLAS we use his positions and errors.

## The CFHT position is right

Each star was measured against about 130 Gaia stars around it, with an allowance for colour. The chart shows how far each one is from where Gaia's straight path puts it.

- **Same shift.** This star is 7.6 mas to the east. Two ways of finding its centre give 7.4 and 7.9; other choices of reference stars and image distortion give 7.4 to 8.5. From Gaia alone, a companion of 1.2 to 2.2 Suns should give 1.1 (0.5 to 1.8), and one of 10 to 30 Suns 7.4 (5.0 to 10.1).
- **The entry's error is fair to the east, too small to the north.** Similar stars scatter by 1.2 mas east and 2.9 mas north; the entry uses 2 for both. We use 2 and 3. The signal is to the east.
- **Not overexposed.** The brightest pixels hold 17,081 and 20,901 counts; the limit is 63,491.
- **Not the air.** The star was due south, so the air shifts colours north to south.
- **Close pairs are the outliers.** The two ordinary stars that are farthest off have a fainter Gaia star 0.6 and 1.3 arcseconds away. One of them, Gaia DR4 5626182311937807616, is among the entry's 77 comparison stars and is off in CFHT and in ATLAS there. So both sets can be wrong together for a blended star.
- **This star is not such a pair.** Its nearest Gaia star is 2.4 arcseconds away, has 1.8% of its light, and lies almost due north. A search for a hidden star from 0.45 to 1.3 arcseconds finds both known pairs but nothing here (at most 0.2% of the light from 0.6 arcseconds outwards; to fake this shift, such a star would need 1.3% at 0.6 or 0.6% at 1.3 arcseconds). Closer than 0.45 arcseconds is not tested.

## Mass of the dark companion

| Data | Mass in Suns (68%) | 3-sigma lower limit | Chi2 cost of 1.4 / 2 / 3 Suns |
| --- | --- | --- | --- |
| Gaia alone | 39 (12 to 184) | 2.7 | 16 / 4 / 0.5 |
| Gaia and our CFHT position | 17 (9.4 to 36) | 3.3 | 27 / 15 / 7 |
| All images | 20 (12 to 35) | 4.8 | 42 / 27 / 16 |
| All images, doubted | 19 (11 to 39) | 3.5 | |

"Doubted" means CFHT errors of 3 and 4.5 mas, only the drift in ATLAS, and ATLAS errors 1.5 times larger. The visible star is taken as 1.2 Suns; 1.0 or 1.5 changes the masses by a few percent. Ranges assume that all masses are equally likely on a log scale.

- **With CFHT alone, some doubt remains.** With its errors doubled the lower limit is 2.8, with either image alone 3.0 and 3.6. If companions above 3 Suns were 100 times rarer than lighter ones, an extreme test, the chance of less than 3 Suns would be 6% with Gaia and CFHT, and 0.1% with all images.
- **The two halves of Gaia's data differ.** Every other pass, with CFHT, gives 7.8 (4.1 to 19) or 33 (14 to 96) Suns, because the parallax comes out at 0.38 or 0.25 mas. The first of these alone would allow 1.7 Suns at 3 sigma.
- **Not ordinary stars.** One, two or three stars no heavier than the visible one fit worse by at least 142, 72 and 46 in chi2.

## The mass depends steeply on the distance

The orbit itself gives a parallax of 0.29 ± 0.03 mas. We compared this with 277 real stars that have the same colour, temperature and dust. They give 0.36 (0.25 to 0.45), which agrees but is much less exact, so it hardly changes the masses above. If the star is nearer, though, the companion is lighter:

| Parallax held at | Mass, all images | 3-sigma lower limit | Lower limit, Gaia and CFHT only |
| --- | --- | --- | --- |
| 0.25 mas | 29 (18 to 48) | 7.7 | 5.0 |
| 0.30 mas | 19 (12 to 30) | 5.2 | 3.5 |
| 0.355 mas | 12 (8.1 to 20) | 3.7 | 2.6 |
| 0.40 mas | 9.3 (6.3 to 15) | 3.0 | 2.2 |

## Limits

- **Less than one turn has been seen.** A smooth curve without an orbit fits Gaia alone as well as an orbit does. With all images the orbit is better by only about 4 in BIC, much as the entry says.
- **There is no speed yet,** so this stays a candidate. We did not measure the ATLAS or Las Cumbres images.
- Two other AI models worked blind on anonymous copies of the data, including the image pixels, with their own code. They found shifts of 7.4 and 7.7 mas and 17 Suns with all images. One of them pointed out the steep dependence on distance. This is a check of our calculation, not an independent confirmation. They have not seen this final version, and no outside astronomer has.

## Next steps

- **The star's speed**, measured twice about a year apart, as the entry asks. It would test the mass without the images.
- **A spectrum** would also tell the star's type, and so its distance.
