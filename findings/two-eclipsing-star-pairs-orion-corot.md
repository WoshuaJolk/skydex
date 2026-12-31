---
id: two-eclipsing-star-pairs-orion-corot
name: "Two eclipsing star pairs in Orion, hidden in old CoRoT data"
batch_count: 2
short_description: "Two eclipsing pairs we couldn't find on any list, with orbits of 1.47 and 7.06 days"
claim: "Two stars in Orion, of Gaia magnitude 15.8 and 16.4, are eclipsing pairs with orbits of 1.4667 and 7.0586 days, and we found neither listed as eclipsing. Both were in light curves taken by the CoRoT satellite in 2009 and 2010. TESS shows the same eclipses between 2018 and 2026, and places each one on the star named here."
claim_type: candidate catalog
status: candidate
kind: eclipsing-binary-candidates
uat: [Eclipsing binary stars, Detached binary stars, Light curves]
moving: false
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-31'
viewer: data-plot
images: {cutout: null}
coords: {ra_deg: 93.39616, dec_deg: 4.38733, epoch_mjd: null}
identifiers: [TIC 232452956, Gaia DR3 3317763731089139584, TIC 229200498, Gaia DR3 3319100389334765056]
summary_rows:
- {label: Star A, value: "1.466718 days", dim: "TIC 232452956, main dip 1.5 to 1.9%"}
- {label: Star B, value: "7.058593 days", dim: "TIC 229200498, main dip about 6%, stretched orbit"}
- {label: seen by, value: "CoRoT and TESS", dim: "up to 17 years apart"}
reproduce:
  command: null
  files:
  - {path: findings/code/two-eclipsing-star-pairs-orion-corot/catalogue.csv, label: 'Both stars: positions, orbits, eclipse times and depths'}
  - {path: findings/code/two-eclipsing-star-pairs-orion-corot/folded_light_curves.csv, label: 'The folded CoRoT and TESS brightness of both stars'}
  data_inputs: CoRoT light curves (NASA Exoplanet Archive), TESS full-frame images (MAST), ZTF light curves (IRSA), Gaia DR3 and DR4 (ESA). All public.
credit: {observed_by: 'CoRoT (CNES and partners); NASA TESS; Zwicky Transient Facility; ESA Gaia', measured_by: 'Claude (Anthropic), from public light curves and images', found_by: 'Paul Friend, with search and analysis by Claude (Anthropic). The CoRoT team (Deleuil et al. 2018) had already noted that the light recorded for the star beside Star B varies'}
data: {survey: CoRoT, release: 'CoRoT N2 light curves, runs LRa03 and LRa04; TESS full-frame images', usage_rules: Public archive data}
known_check:
  date: '2026-12-31'
  sources:
  - CoRoT candidate catalogue (Deleuil et al. 2018) and the 2,290 CoRoT eclipsing binaries (Klagyivik et al. 2017), the second also searched for the same periods in stars within 20 arcmin
  - AAVSO VSX, live site, including neighbours out to 72 arcsec
  - SIMBAD, South African mirror with data to April 2026
  - Gaia DR3 and DR4 eclipsing binary tables, and the DR4 automatic variable class
  - EMONT catalogue of 100,000 eclipsing binaries, main table only (Montes 2026, Zenodo 24886983)
  - Eclipses by Appointment (Snowstar38, GitHub), its systems table on 31st December 2026
  - TESS eclipsing binary lists of Kostov et al. (2025, including its automated table), IJspeert et al. (2021) and Prsa et al. (2022), by position out to 72 arcsec
  - ATLAS, ZTF (Chen et al. 2020) and the ZTF classes in VizieR J/A+A/705/A247
  - SCoPe machine-learning classes for ZTF light curves (Zenodo 20057104), which don't cover Star B
  - Zenodo 25637048 (46,337 Gaia DR4 stars with dips), 25791098, 25776439, 25775396, 25621960 (its written note only) and 24440416
  - A GitHub code search for each star's TIC and Gaia number
  - Skydex findings, by TIC and Gaia number
  result: "Neither star is listed as eclipsing in these. Gaia DR4 marks both as variable without giving a type. SCoPe scores Star A at 2% or less for eclipsing. The CoRoT team flagged the target beside Star B (CoRoT 605095089) as variable. EMONT's supplement and one table of Zenodo 25621960 wouldn't download, and we haven't searched every published table, so an earlier report could have been missed."
reported_to: Nowhere else
viewer_data:
  plot:
    made_from: {"file": "findings/code/two-eclipsing-star-pairs-orion-corot/folded_light_curves.csv", "x": "fraction_of_orbit", "y": ["plotted_percent"], "err": "uncertainty_percent", "by": "group"}
    mode: "scatter"
    x_label: "Fraction of an orbit from the main eclipse"
    y_label: "Change in light (%), Star B drawn 2.5 lower"
    series:
      - label: "Star A, CoRoT"
        style: points
        points:
          [[-0.2417, 0.081, 0.027], [-0.225, 0.108, 0.028], [-0.2083, 0.118, 0.03], [-0.1917, 0.061, 0.036], [-0.175, 0.078, 0.032], [-0.1583, 0.018, 0.03], [-0.1417, -0.004, 0.033], [-0.125, -0.028, 0.029],
           [-0.1083, -0.03, 0.029], [-0.0917, -0.068, 0.028], [-0.075, -0.049, 0.029], [-0.0583, -0.106, 0.029], [-0.0417, -0.12, 0.033], [-0.025, -1.175, 0.04], [-0.0083, -1.476, 0.038], [0.0083, -1.512, 0.041],
           [0.025, -1.265, 0.042], [0.0417, -0.041, 0.045], [0.0583, 0.018, 0.041], [0.075, -0.042, 0.036], [0.0917, -0.032, 0.035], [0.1083, -0.033, 0.037], [0.125, -0.004, 0.033], [0.1417, 0.087, 0.027],
           [0.1583, 0.099, 0.025], [0.175, 0.111, 0.02], [0.1917, 0.142, 0.027], [0.2083, 0.157, 0.02], [0.225, 0.142, 0.021], [0.2417, 0.165, 0.021], [0.2583, 0.131, 0.022], [0.275, 0.169, 0.025],
           [0.2917, 0.151, 0.025], [0.3083, 0.13, 0.025], [0.325, 0.114, 0.026], [0.3417, 0.09, 0.028], [0.3583, 0.086, 0.028], [0.375, 0, 0.028], [0.3917, 0.005, 0.03], [0.4083, 0.007, 0.029],
           [0.425, -0.06, 0.028], [0.4417, -0.06, 0.032], [0.4583, -0.065, 0.031], [0.475, -0.08, 0.026], [0.4917, -0.123, 0.029], [0.5083, -0.147, 0.029], [0.525, -0.151, 0.034], [0.5417, -0.122, 0.028],
           [0.5583, -0.087, 0.03], [0.575, -0.093, 0.024], [0.5917, -0.053, 0.023], [0.6083, -0.023, 0.027], [0.625, 0.002, 0.026], [0.6417, 0.011, 0.03], [0.6583, 0.064, 0.028], [0.675, 0.112, 0.029],
           [0.6917, 0.078, 0.03], [0.7083, 0.102, 0.027], [0.725, 0.138, 0.028], [0.7417, 0.118, 0.029]]
      - label: "Star A, TESS"
        style: points
        points:
          [[-0.2417, 0.093, 0.202], [-0.225, 0.069, 0.149], [-0.2083, -0.06, 0.184], [-0.1917, 0.068, 0.134], [-0.175, -0.087, 0.168], [-0.1583, 0.117, 0.241], [-0.1417, -0.028, 0.192], [-0.125, -0.013, 0.166],
           [-0.1083, 0.015, 0.182], [-0.0917, -0.169, 0.204], [-0.075, 0.005, 0.165], [-0.0583, -0.208, 0.195], [-0.0417, -0.091, 0.172], [-0.025, -1.05, 0.158], [-0.0083, -1.164, 0.198], [0.0083, -1.27, 0.188],
           [0.025, -1.006, 0.19], [0.0417, -0.477, 0.173], [0.0583, -0.172, 0.155], [0.075, -0.18, 0.165], [0.0917, 0.102, 0.158], [0.1083, 0.173, 0.171], [0.125, -0.173, 0.151], [0.1417, -0.175, 0.14],
           [0.1583, 0.253, 0.176], [0.175, 0.29, 0.173], [0.1917, 0.349, 0.139], [0.2083, 0.16, 0.149], [0.225, 0.199, 0.185], [0.2417, -0.051, 0.191], [0.2583, -0.093, 0.165], [0.275, 0.018, 0.164],
           [0.2917, -0.244, 0.179], [0.3083, 0.378, 0.185], [0.325, 0.397, 0.2], [0.3417, 0.098, 0.17], [0.3583, 0.201, 0.188], [0.375, 0.034, 0.197], [0.3917, 0.038, 0.152], [0.4083, 0.092, 0.155],
           [0.425, 0.218, 0.183], [0.4417, 0.089, 0.151], [0.4583, 0.024, 0.163], [0.475, -0.156, 0.163], [0.4917, -0.293, 0.176], [0.5083, -0.248, 0.171], [0.525, -0.163, 0.153], [0.5417, -0.245, 0.15],
           [0.5583, 0.097, 0.181], [0.575, 0.004, 0.152], [0.5917, 0.036, 0.186], [0.6083, -0.186, 0.162], [0.625, 0.133, 0.176], [0.6417, 0.005, 0.138], [0.6583, 0.146, 0.188], [0.675, 0.119, 0.156],
           [0.6917, -0.022, 0.14], [0.7083, 0.372, 0.156], [0.725, 0.128, 0.143], [0.7417, 0.091, 0.172]]
      - label: "Star B, CoRoT"
        style: points
        points:
          [[-0.245, -2.485, 0.025], [-0.235, -2.469, 0.027], [-0.225, -2.454, 0.027], [-0.215, -2.456, 0.026], [-0.205, -2.47, 0.028], [-0.195, -2.469, 0.028], [-0.185, -2.554, 0.033], [-0.175, -2.537, 0.032],
           [-0.165, -2.637, 0.03], [-0.155, -2.552, 0.032], [-0.145, -2.502, 0.023], [-0.135, -2.599, 0.036], [-0.125, -2.475, 0.035], [-0.115, -2.515, 0.028], [-0.105, -2.462, 0.025], [-0.095, -2.502, 0.026],
           [-0.085, -2.454, 0.029], [-0.075, -2.45, 0.029], [-0.065, -2.414, 0.027], [-0.055, -2.449, 0.03], [-0.045, -2.48, 0.029], [-0.035, -2.495, 0.025], [-0.025, -2.474, 0.031], [-0.015, -2.395, 0.03],
           [-0.005, -2.92, 0.049], [0.005, -2.748, 0.043], [0.015, -2.403, 0.026], [0.025, -2.384, 0.023], [0.035, -2.391, 0.022], [0.045, -2.47, 0.03], [0.055, -2.538, 0.039], [0.065, -2.53, 0.027],
           [0.075, -2.489, 0.028], [0.085, -2.519, 0.029], [0.095, -2.506, 0.027], [0.105, -2.492, 0.031], [0.115, -2.469, 0.03], [0.125, -2.406, 0.034], [0.135, -2.401, 0.031], [0.145, -2.364, 0.03],
           [0.155, -2.436, 0.025], [0.165, -2.505, 0.03], [0.175, -2.572, 0.032], [0.185, -2.574, 0.03], [0.195, -2.549, 0.031], [0.205, -2.568, 0.033], [0.215, -2.536, 0.029], [0.225, -2.47, 0.021],
           [0.235, -2.421, 0.022], [0.245, -2.405, 0.028], [0.255, -2.407, 0.034], [0.265, -2.488, 0.031], [0.275, -2.508, 0.025], [0.285, -2.505, 0.027], [0.295, -2.517, 0.029], [0.305, -2.511, 0.029],
           [0.315, -2.513, 0.022], [0.325, -2.503, 0.025], [0.335, -2.462, 0.034], [0.345, -2.466, 0.031], [0.355, -2.436, 0.028], [0.365, -2.471, 0.026], [0.375, -2.494, 0.027], [0.385, -2.542, 0.029],
           [0.395, -2.486, 0.03], [0.405, -2.516, 0.03], [0.415, -2.498, 0.026], [0.425, -2.523, 0.024], [0.435, -2.493, 0.023], [0.445, -2.464, 0.022], [0.455, -2.475, 0.023], [0.465, -2.464, 0.033],
           [0.475, -2.455, 0.033], [0.485, -2.418, 0.025], [0.495, -2.411, 0.026], [0.505, -2.385, 0.032], [0.515, -2.502, 0.032], [0.525, -2.742, 0.035], [0.535, -2.777, 0.034], [0.545, -2.641, 0.034],
           [0.555, -2.491, 0.027], [0.565, -2.485, 0.024], [0.575, -2.418, 0.042], [0.585, -2.43, 0.026], [0.595, -2.457, 0.029], [0.605, -2.47, 0.024], [0.615, -2.473, 0.03], [0.625, -2.56, 0.027],
           [0.635, -2.562, 0.034], [0.645, -2.542, 0.029], [0.655, -2.458, 0.034], [0.665, -2.437, 0.036], [0.675, -2.429, 0.03], [0.685, -2.483, 0.025], [0.695, -2.507, 0.033], [0.705, -2.54, 0.032],
           [0.715, -2.546, 0.029], [0.725, -2.564, 0.027], [0.735, -2.552, 0.03], [0.745, -2.546, 0.032]]
      - label: "Star B, TESS"
        style: points
        points:
          [[-0.245, -2.406, 0.1], [-0.235, -2.47, 0.108], [-0.225, -2.419, 0.097], [-0.215, -2.4, 0.1], [-0.205, -2.41, 0.1], [-0.195, -2.478, 0.099], [-0.185, -2.584, 0.108], [-0.175, -2.675, 0.111],
           [-0.165, -2.735, 0.107], [-0.155, -2.51, 0.106], [-0.145, -2.329, 0.104], [-0.135, -2.355, 0.112], [-0.125, -2.204, 0.091], [-0.115, -2.468, 0.091], [-0.105, -2.313, 0.113], [-0.095, -2.622, 0.118],
           [-0.085, -2.537, 0.093], [-0.075, -2.458, 0.128], [-0.065, -2.452, 0.096], [-0.055, -2.516, 0.134], [-0.045, -2.452, 0.1], [-0.035, -2.532, 0.137], [-0.025, -2.54, 0.114], [-0.015, -2.317, 0.097],
           [-0.005, -3.602, 0.161], [0.005, -3.044, 0.124], [0.015, -2.339, 0.098], [0.025, -2.553, 0.102], [0.035, -2.375, 0.102], [0.045, -2.383, 0.122], [0.055, -2.709, 0.123], [0.065, -2.486, 0.087],
           [0.075, -2.346, 0.111], [0.085, -2.424, 0.132], [0.095, -2.358, 0.128], [0.105, -2.221, 0.143], [0.115, -2.598, 0.102], [0.125, -2.614, 0.138], [0.135, -2.799, 0.142], [0.145, -2.727, 0.127],
           [0.155, -2.831, 0.152], [0.165, -2.53, 0.13], [0.175, -2.623, 0.103], [0.185, -2.562, 0.144], [0.195, -2.235, 0.148], [0.205, -2.203, 0.123], [0.215, -2.212, 0.118], [0.225, -2.364, 0.088],
           [0.235, -2.629, 0.099], [0.245, -2.556, 0.087], [0.255, -2.613, 0.118], [0.265, -2.726, 0.114], [0.275, -2.587, 0.119], [0.285, -2.335, 0.115], [0.295, -2.271, 0.091], [0.305, -2.597, 0.103],
           [0.315, -2.318, 0.106], [0.325, -2.473, 0.104], [0.335, -2.517, 0.111], [0.345, -2.741, 0.119], [0.355, -2.467, 0.138], [0.365, -2.46, 0.103], [0.375, -2.577, 0.105], [0.385, -2.574, 0.088],
           [0.395, -2.488, 0.08], [0.405, -2.331, 0.116], [0.415, -2.365, 0.092], [0.425, -2.257, 0.089], [0.435, -2.21, 0.1], [0.445, -2.402, 0.103], [0.455, -2.427, 0.095], [0.465, -2.444, 0.102],
           [0.475, -2.45, 0.098], [0.485, -2.475, 0.084], [0.495, -2.364, 0.108], [0.505, -2.384, 0.099], [0.515, -2.744, 0.127], [0.525, -3.165, 0.102], [0.535, -3.025, 0.114], [0.545, -2.431, 0.115],
           [0.555, -2.304, 0.121], [0.565, -2.539, 0.136], [0.575, -2.615, 0.147], [0.585, -2.525, 0.129], [0.595, -2.502, 0.137], [0.605, -2.663, 0.1], [0.615, -2.359, 0.119], [0.625, -2.328, 0.1],
           [0.635, -2.34, 0.096], [0.645, -2.462, 0.103], [0.655, -2.414, 0.103], [0.665, -2.419, 0.09], [0.675, -2.35, 0.105], [0.685, -2.53, 0.109], [0.695, -2.484, 0.087], [0.705, -2.561, 0.082],
           [0.715, -2.451, 0.097], [0.725, -2.544, 0.107], [0.735, -2.484, 0.09], [0.745, -2.586, 0.112]]
---

## Plain-language summary

CoRoT was a French-led satellite that watched about 160,000 stars for planets between 2007 and 2012. We went back through about 48,000 of its light records, looking for dips its team hadn't listed.

We found two pairs of stars that pass in front of each other as seen from Earth. In Star A the dip is small, which suggests that the second star is small and dim. In Star B there are two different dips per orbit, and the second comes slightly late, so the orbit is stretched and not round.

## Methods

We searched nine CoRoT runs (LRa03 to LRa06 and LRc04 to LRc08) for repeating dips. Without being told where to look, the search found 157 of the CoRoT team's 182 candidates there and 477 of 513 known eclipsing pairs.

CoRoT and TESS both blur neighbouring stars together. So we looked for the same eclipses in TESS images and measured where the light goes missing. For Star A we also looked in ZTF, which separates the stars much better.

## Results

| | Star A | Star B |
|---|---|---|
| TIC | 232452956 | 229200498 |
| Gaia DR3 | 3317763731089139584 | 3319100389334765056 |
| Position (degrees) | 93.39616, +4.38733 | 92.30625, +6.47239 |
| Gaia G | 15.77 | 16.39 |
| Orbit (days) | 1.466718 | 7.058593 |
| Mid-eclipse (BJD) | 2460500.499 | 2460498.889 |
| Main dip | 1.5% in CoRoT, about 1.9% in TESS | about 6% of its own light |
| Second dip | about 0.1%, weak | about two thirds of the main one, 53% of the way round |
| CoRoT record | 102382122 (LRa03) | 605095089 (LRa04), aimed at the star next door |

- **Star A:** the missing light is within about 2 arcseconds of the star. The next star is 9 arcseconds away and fits much worse. ZTF shows the dip on Star A itself in red light, at 5.0 times the noise.
- **Star B:** the missing light is 5.9 arcseconds east and 4.3 south of CoRoT's target, give or take 1. Star B sits 5.8 east and 5.1 south. ZTF has too few pictures here to help.

The chart shows the changes as recorded, with neighbouring stars' light mixed in, so the true dips are deeper, above all for Star B. Star B is drawn 2.5% lower so that the two stars don't overlap.

## Discussion

Star A has one clear kind of dip, so its orbit could in principle be twice as long. The gentle rise and fall between dips, twice an orbit, supports the shorter one. We think its companion is a small red dwarf, but that needs a spectrum.

Treat the depths as rough, because light from neighbours has to be taken away. We haven't measured masses or sizes.

"Not on the lists we checked" isn't proof that nobody has noticed a star before. If you know of an earlier report of either, please say and we'll correct the page.
