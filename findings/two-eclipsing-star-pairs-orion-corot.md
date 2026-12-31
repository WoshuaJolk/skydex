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
- {label: Star A, value: "1.46673 days", dim: "TIC 232452956, main dip 1.5 to 1.9%"}
- {label: Star B, value: "7.05857 days", dim: "TIC 229200498, main dip roughly 6 to 10%, stretched orbit"}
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
          [[-0.2417, 0.087, 0.027], [-0.225, 0.103, 0.028], [-0.2083, 0.121, 0.03], [-0.1917, 0.063, 0.036], [-0.175, 0.065, 0.031], [-0.1583, 0.018, 0.03], [-0.1417, -0.001, 0.033], [-0.125, -0.027, 0.029],
           [-0.1083, -0.034, 0.029], [-0.0917, -0.066, 0.029], [-0.075, -0.055, 0.029], [-0.0583, -0.105, 0.029], [-0.0417, -0.12, 0.033], [-0.025, -1.212, 0.037], [-0.0083, -1.484, 0.038], [0.0083, -1.51, 0.041],
           [0.025, -1.231, 0.043], [0.0417, -0.026, 0.044], [0.0583, 0.009, 0.041], [0.075, -0.029, 0.036], [0.0917, -0.041, 0.035], [0.1083, -0.031, 0.036], [0.125, -0.002, 0.034], [0.1417, 0.087, 0.028],
           [0.1583, 0.105, 0.024], [0.175, 0.11, 0.02], [0.1917, 0.14, 0.027], [0.2083, 0.163, 0.02], [0.225, 0.136, 0.02], [0.2417, 0.167, 0.021], [0.2583, 0.128, 0.022], [0.275, 0.173, 0.025],
           [0.2917, 0.145, 0.025], [0.3083, 0.13, 0.025], [0.325, 0.113, 0.026], [0.3417, 0.098, 0.028], [0.3583, 0.082, 0.027], [0.375, -0.007, 0.028], [0.3917, 0.001, 0.031], [0.4083, 0.013, 0.028],
           [0.425, -0.063, 0.029], [0.4417, -0.062, 0.031], [0.4583, -0.068, 0.031], [0.475, -0.076, 0.026], [0.4917, -0.122, 0.028], [0.5083, -0.143, 0.029], [0.525, -0.161, 0.034], [0.5417, -0.121, 0.027],
           [0.5583, -0.083, 0.03], [0.575, -0.089, 0.024], [0.5917, -0.056, 0.023], [0.6083, -0.02, 0.027], [0.625, 0.004, 0.026], [0.6417, 0.008, 0.03], [0.6583, 0.07, 0.027], [0.675, 0.11, 0.03],
           [0.6917, 0.08, 0.03], [0.7083, 0.105, 0.027], [0.725, 0.133, 0.028], [0.7417, 0.121, 0.029]]
      - label: "Star A, TESS"
        style: points
        points:
          [[-0.2417, 0.002, 0.173], [-0.225, -0.085, 0.182], [-0.2083, 0.134, 0.174], [-0.1917, 0.051, 0.137], [-0.175, 0.186, 0.171], [-0.1583, -0.154, 0.226], [-0.1417, -0.117, 0.182], [-0.125, 0.042, 0.168],
           [-0.1083, 0.066, 0.184], [-0.0917, -0.228, 0.195], [-0.075, 0.024, 0.182], [-0.0583, -0.052, 0.191], [-0.0417, -0.141, 0.162], [-0.025, -0.9, 0.168], [-0.0083, -1.371, 0.191], [0.0083, -1.159, 0.174],
           [0.025, -1.063, 0.202], [0.0417, -0.513, 0.165], [0.0583, -0.059, 0.162], [0.075, -0.186, 0.163], [0.0917, 0.09, 0.168], [0.1083, 0.093, 0.157], [0.125, -0.194, 0.131], [0.1417, 0.139, 0.148],
           [0.1583, 0.025, 0.199], [0.175, 0.322, 0.165], [0.1917, 0.28, 0.13], [0.2083, 0.237, 0.163], [0.225, 0.127, 0.164], [0.2417, 0.165, 0.202], [0.2583, -0.272, 0.17], [0.275, -0.152, 0.16],
           [0.2917, -0.054, 0.189], [0.3083, 0.306, 0.175], [0.325, 0.377, 0.185], [0.3417, 0.279, 0.183], [0.3583, 0.081, 0.199], [0.375, 0.154, 0.179], [0.3917, 0.126, 0.148], [0.4083, 0.038, 0.158],
           [0.425, 0.148, 0.19], [0.4417, -0.017, 0.157], [0.4583, -0.042, 0.166], [0.475, -0.085, 0.154], [0.4917, -0.143, 0.169], [0.5083, -0.36, 0.183], [0.525, -0.135, 0.146], [0.5417, -0.088, 0.146],
           [0.5583, -0.061, 0.181], [0.575, -0.049, 0.153], [0.5917, 0.143, 0.177], [0.6083, -0.165, 0.161], [0.625, -0.001, 0.163], [0.6417, 0.133, 0.155], [0.6583, 0.12, 0.186], [0.675, 0.144, 0.161],
           [0.6917, -0.134, 0.144], [0.7083, 0.329, 0.149], [0.725, 0.366, 0.146], [0.7417, -0.024, 0.177]]
      - label: "Star B, CoRoT"
        style: points
        points:
          [[-0.245, -2.49, 0.024], [-0.235, -2.467, 0.027], [-0.225, -2.463, 0.027], [-0.215, -2.457, 0.025], [-0.205, -2.455, 0.028], [-0.195, -2.486, 0.029], [-0.185, -2.55, 0.031], [-0.175, -2.517, 0.033],
           [-0.165, -2.638, 0.032], [-0.155, -2.564, 0.031], [-0.145, -2.506, 0.024], [-0.135, -2.596, 0.037], [-0.125, -2.474, 0.034], [-0.115, -2.517, 0.029], [-0.105, -2.465, 0.025], [-0.095, -2.504, 0.026],
           [-0.085, -2.459, 0.028], [-0.075, -2.43, 0.03], [-0.065, -2.431, 0.029], [-0.055, -2.453, 0.029], [-0.045, -2.466, 0.03], [-0.035, -2.503, 0.025], [-0.025, -2.469, 0.03], [-0.015, -2.407, 0.031],
           [-0.005, -2.831, 0.05], [0.005, -2.821, 0.046], [0.015, -2.414, 0.026], [0.025, -2.386, 0.024], [0.035, -2.388, 0.021], [0.045, -2.457, 0.03], [0.055, -2.527, 0.039], [0.065, -2.536, 0.027],
           [0.075, -2.486, 0.029], [0.085, -2.538, 0.029], [0.095, -2.487, 0.027], [0.105, -2.506, 0.03], [0.115, -2.467, 0.031], [0.125, -2.419, 0.034], [0.135, -2.387, 0.03], [0.145, -2.371, 0.031],
           [0.155, -2.435, 0.026], [0.165, -2.491, 0.028], [0.175, -2.569, 0.034], [0.185, -2.577, 0.029], [0.195, -2.553, 0.03], [0.205, -2.568, 0.033], [0.215, -2.533, 0.029], [0.225, -2.486, 0.02],
           [0.235, -2.416, 0.023], [0.245, -2.41, 0.028], [0.255, -2.393, 0.033], [0.265, -2.491, 0.032], [0.275, -2.509, 0.025], [0.285, -2.502, 0.026], [0.295, -2.539, 0.027], [0.305, -2.493, 0.031],
           [0.315, -2.51, 0.022], [0.325, -2.5, 0.024], [0.335, -2.47, 0.033], [0.345, -2.46, 0.031], [0.355, -2.446, 0.027], [0.365, -2.475, 0.028], [0.375, -2.499, 0.027], [0.385, -2.526, 0.03],
           [0.395, -2.49, 0.029], [0.405, -2.509, 0.031], [0.415, -2.506, 0.025], [0.425, -2.528, 0.024], [0.435, -2.49, 0.023], [0.445, -2.474, 0.023], [0.455, -2.462, 0.022], [0.465, -2.485, 0.029],
           [0.475, -2.434, 0.037], [0.485, -2.426, 0.025], [0.495, -2.406, 0.026], [0.505, -2.39, 0.032], [0.515, -2.476, 0.029], [0.525, -2.742, 0.037], [0.535, -2.764, 0.034], [0.545, -2.658, 0.035],
           [0.555, -2.498, 0.026], [0.565, -2.488, 0.026], [0.575, -2.433, 0.041], [0.585, -2.421, 0.027], [0.595, -2.455, 0.029], [0.605, -2.471, 0.025], [0.615, -2.466, 0.028], [0.625, -2.553, 0.028],
           [0.635, -2.571, 0.032], [0.645, -2.538, 0.03], [0.655, -2.471, 0.034], [0.665, -2.432, 0.036], [0.675, -2.427, 0.03], [0.685, -2.489, 0.025], [0.695, -2.489, 0.033], [0.705, -2.541, 0.032],
           [0.715, -2.558, 0.029], [0.725, -2.551, 0.027], [0.735, -2.557, 0.03], [0.745, -2.549, 0.033]]
      - label: "Star B, TESS"
        style: points
        points:
          [[-0.245, -2.424, 0.101], [-0.235, -2.459, 0.112], [-0.225, -2.434, 0.096], [-0.215, -2.411, 0.106], [-0.205, -2.378, 0.096], [-0.195, -2.497, 0.103], [-0.185, -2.545, 0.102], [-0.175, -2.619, 0.111],
           [-0.165, -2.762, 0.112], [-0.155, -2.58, 0.103], [-0.145, -2.33, 0.095], [-0.135, -2.35, 0.118], [-0.125, -2.198, 0.094], [-0.115, -2.462, 0.093], [-0.105, -2.397, 0.101], [-0.095, -2.527, 0.137],
           [-0.085, -2.534, 0.085], [-0.075, -2.519, 0.117], [-0.065, -2.415, 0.103], [-0.055, -2.479, 0.13], [-0.045, -2.555, 0.091], [-0.035, -2.419, 0.139], [-0.025, -2.586, 0.122], [-0.015, -2.421, 0.105],
           [-0.005, -3.261, 0.173], [0.005, -3.171, 0.137], [0.015, -2.35, 0.102], [0.025, -2.54, 0.099], [0.035, -2.317, 0.093], [0.045, -2.481, 0.122], [0.055, -2.611, 0.126], [0.065, -2.459, 0.093],
           [0.075, -2.405, 0.105], [0.085, -2.428, 0.135], [0.095, -2.423, 0.126], [0.105, -2.241, 0.128], [0.115, -2.544, 0.12], [0.125, -2.521, 0.122], [0.135, -2.854, 0.147], [0.145, -2.77, 0.137],
           [0.155, -2.773, 0.134], [0.165, -2.645, 0.129], [0.175, -2.514, 0.122], [0.185, -2.596, 0.139], [0.195, -2.132, 0.163], [0.205, -2.295, 0.108], [0.215, -2.217, 0.129], [0.225, -2.352, 0.091],
           [0.235, -2.501, 0.086], [0.245, -2.611, 0.115], [0.255, -2.583, 0.1], [0.265, -2.715, 0.111], [0.275, -2.68, 0.121], [0.285, -2.356, 0.112], [0.295, -2.294, 0.099], [0.305, -2.441, 0.102],
           [0.315, -2.427, 0.102], [0.325, -2.412, 0.12], [0.335, -2.553, 0.101], [0.345, -2.707, 0.129], [0.355, -2.452, 0.117], [0.365, -2.543, 0.128], [0.375, -2.518, 0.103], [0.385, -2.618, 0.086],
           [0.395, -2.53, 0.08], [0.405, -2.369, 0.106], [0.415, -2.363, 0.091], [0.425, -2.201, 0.097], [0.435, -2.192, 0.09], [0.445, -2.393, 0.107], [0.455, -2.47, 0.087], [0.465, -2.427, 0.106],
           [0.475, -2.472, 0.097], [0.485, -2.476, 0.088], [0.495, -2.36, 0.101], [0.505, -2.416, 0.108], [0.515, -2.649, 0.129], [0.525, -3.131, 0.107], [0.535, -3.1, 0.091], [0.545, -2.514, 0.131],
           [0.555, -2.293, 0.113], [0.565, -2.499, 0.129], [0.575, -2.524, 0.155], [0.585, -2.613, 0.134], [0.595, -2.443, 0.124], [0.605, -2.705, 0.113], [0.615, -2.36, 0.115], [0.625, -2.363, 0.104],
           [0.635, -2.309, 0.092], [0.645, -2.477, 0.097], [0.655, -2.435, 0.112], [0.665, -2.395, 0.092], [0.675, -2.348, 0.111], [0.685, -2.479, 0.106], [0.695, -2.567, 0.086], [0.705, -2.541, 0.088],
           [0.715, -2.443, 0.085], [0.725, -2.628, 0.106], [0.735, -2.39, 0.096], [0.745, -2.588, 0.099]]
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
| Orbit (days) | 1.46673 | 7.05857 |
| Mid-eclipse (BJD) | 2456770.613 | 2458254.251 |
| Main dip | 1.5% in CoRoT, about 1.9% in TESS, 1.7% in Gaia | roughly 6 to 10% of its own light |
| Second dip | about 0.1%, weak | about 40 to 65% of the main one, 53% of the way round |
| CoRoT record | 102382122 (LRa03) | 605095089 (LRa04), aimed at the star next door |

- **Star A:** the missing light is within about 2 arcseconds of the star. The next star is 9 arcseconds away and fits much worse. ZTF shows the dip on Star A itself in red light, at 5.0 times the noise.
- **Star B:** the missing light is 5.9 arcseconds east and 4.3 south of CoRoT's target, give or take 1. Star B sits 5.8 east and 5.1 south. ZTF has too few pictures here to help.

The chart shows the changes as recorded, with neighbouring stars' light mixed in, so the true dips are deeper, above all for Star B. Star B is drawn 2.5% lower so that the two stars don't overlap.

## Independent check, 31st December 2026

Avi Agola (@Phytonking) tested both stars in a follow-up to this page and confirmed them with Gaia, which sees each star without its neighbours' light. Agola also found three things we'd got wrong or missed. We repeated the main measurements and agree.

- **Star A's orbit.** This page first gave 1.466718 days. That was too short by about a second, which adds up to 49 minutes between 2010 and 2024. Agola gets 1.4667286 days. Our recheck gives 1.46673, to within about 0.00001.
- **Star B's orbit.** Now 7.05857 days. We first gave 7.058593.
- **A second rhythm in Star B.** Its light also rises and falls by about 2% every 0.797 days, apart from the eclipses. It could be spinning or pulsating.

Agola puts Star B's main eclipse at about 10% of its own light, where we'd said 6%, so the table now gives a range.

## Discussion

Star A has one clear kind of dip, so its orbit could in principle be twice as long. The gentle rise and fall between dips, twice an orbit, supports the shorter one. We think its companion is a small red dwarf, but that needs a spectrum. Agola's estimate, about 0.13 times the Sun's weight, fits that, though it rests on an assumed size and weight for the main star.

Treat the depths as rough, because light from neighbours has to be taken away. We haven't measured masses or sizes.

"Not on the lists we checked" isn't proof that nobody has noticed a star before. If you know of an earlier report of either, please say and we'll correct the page.
