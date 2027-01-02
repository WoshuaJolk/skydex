---
id: double-stars-1985-gaia-dr4
name: "Gaia DR4: 48 Companions of Hot Stars Set Aside in 1985 Share Their Star's Distance and Motion"
short_description: "48 of 123 star pairs called chance alignments in 1985 match; 16 of 60 called real do not"
claim: "Lindroos (1985) sorted the companions of 247 hot stars (types O and B) into physical companions and chance alignments, mainly from brightness, colour and spectral type. Gaia DR4 can test 187 of the 290. Of 123 called optical (chance alignments), 48 have the same distance and the same motion across the sky as their star, 69 do not and 6 are unclear. Of 60 called physical, 41 share both, 16 do not and 3 are unclear. Where both stars have a clean DR4 fit, 14 of 58 optical and 20 of 27 physical companions share. About 5 of the 48 are expected to share by chance, and sharing does not prove that two stars are bound."
claim_type: audit
kind: catalogue-test
uat:
  - "Visual binary stars"
  - "Early-type stars"
  - "Proper motions"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "HD 212581"
  - "HD 126981"
  - "HD 120955"
  - "HD 32964"
  - "HD 127971"
summary_rows:
  - label: "Called optical in 1985"
    value: "48 of 123 share"
    dim: "69 do not, 6 unclear"
  - label: "Called physical in 1985"
    value: "41 of 60 share"
    dim: "16 do not, 3 unclear"
  - label: "Clean DR4 fit for both stars"
    value: "14 of 58 optical share"
    dim: "physical: 20 of 27"
  - label: "Field stars near the same stars"
    value: "18 of 318 share"
    dim: "5.7%"
  - label: "Pairs with a published orbit"
    value: "39 of 41 share"
    dim: "1 does not, 1 unclear"
reproduce:
  command: "python3 findings/code/double-stars-1985-gaia-dr4/check.py"
  files:
    - path: findings/code/double-stars-1985-gaia-dr4/pairs.csv
      label: "The 290 companions of 1985, with the Gaia values of the 187 tested"
    - path: findings/code/double-stars-1985-gaia-dr4/field_stars.csv
      label: "318 field stars near the same primaries"
    - path: findings/code/double-stars-1985-gaia-dr4/orbit_pairs.csv
      label: "71 double stars with a computed orbit"
    - path: findings/code/double-stars-1985-gaia-dr4/chart.csv
      label: The numbers in the chart
    - path: findings/code/double-stars-1985-gaia-dr4/check.py
      label: "Recomputes the verdicts and counts (Python with numpy, a few seconds)"
  data_inputs: "VizieR II/127 and the Washington Double Star Catalog (B/wds), read at the IDIA mirror (vizier.idia.ac.za) on 2027-01-01; Gaia DR4 source table (ESA Gaia archive); Sixth Catalog of Orbits of Visual Binary Stars; Hipparcos 2007 for the primaries HD 24388 and HD 141569"
credit:
  observed_by: "ESA Gaia (and Hipparcos for two stars)"
  measured_by: "ESA Gaia DPAC"
  found_by: "The pairs and their labels are by Lindroos (1985). Test by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia DR4"
  release: "Gaia DR4; Hipparcos new reduction (2007) for two primaries"
  usage_rules: "Public catalogues. Gaia data ESA/Gaia/DPAC. This research used the Washington Double Star Catalog maintained at the U.S. Naval Observatory."
known_check:
  date: "2027-01-01"
  sources:
    - "Kervella, Arenou and Thevenin (2022, arXiv:2109.10912), table of companions of Hipparcos stars on VizieR J/A+A/657/A7, matched to our pairs"
    - "Huelamo et al. (2000, arXiv:astro-ph/0005348), with the 1992 classes of Pallavicini et al. in its Table 1"
    - "Gerbaldi et al. (2001), Hipparcos check of the primaries, abstract and table"
    - "Wyatt et al. (2003, arXiv:astro-ph/0303114), dust survey of 22 companions from the list"
    - "Gratton et al. (2023, arXiv:2308.09962), B stars in Scorpius-Centaurus, searched for the 1985 list"
    - "arXiv, Zenodo, DataCite, two web searches and the Skydex index, 2027-01-01"
  result: "We found no Gaia test of this list. Many single pairs are known from Gaia: Kervella et al. (2022) searched around Hipparcos stars with Gaia EDR3, and 32 of our 48 sharing optical pairs are among their companions (22 rated as bound), as are 33 of the 41 sharing physical pairs. None of the 69 optical pairs that fail is there, and one of the 16 physical pairs is. Pallavicini et al. (1992) had already called five of the 16 likely optical from spectra (HD 36779, 70309, 112244, 127971 and 180183). The 1985 paper itself was not opened, only its table and notes at VizieR. NASA ADS was not opened, and OpenAlex and Semantic Scholar refused our requests. The Gaia catalogue of wide binaries by El-Badry et al. (2021) was not matched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/double-stars-1985-gaia-dr4/chart.csv", "x": "separation_au", "y": ["speed_difference_kms"], "by": "outcome", "log": "xy"}
    mode: "scatter"
    x_label: "Projected separation (au)"
    y_label: "Difference in motion across the sky (km/s)"
    x_log: true
    y_log: true
    series:
      - label: "called optical, does not share"
        style: points
        points:
          [[9841, 38.779], [9777, 8.987], [4507, 25.687], [7147, 5.082], [9028, 9.373], [5631, 9.775], [30451, 7.55], [4025, 5.816],
           [16325, 42.419], [14680, 78.29], [6035, 17.869], [9780, 13.4], [18178, 29.387], [5251, 31.312], [20765, 37.699], [3044, 12.186],
           [7557, 11.207], [14961, 44.007], [1662, 12.503], [13095, 21.521], [5921, 13.978], [14950, 80.008], [8472, 24.486], [5153, 29.885],
           [17741, 20.483], [38479, 11.226], [2214, 19.331], [3722, 19.048], [2156, 62.398], [10466, 7.271], [2983, 15.982], [5709, 11.394],
           [30885, 14.682], [5007, 27.37], [4309, 15.788], [5044, 10.387], [12458, 76.9], [7176, 15.069], [35642, 14.883], [9982, 122.518],
           [11641, 31.297], [5810, 12.689], [6862, 20.078], [11611, 36.273], [17891, 49.749], [116417, 59.637], [21375, 0.499], [1195, 21.697],
           [2877, 32.567], [5695, 29.531], [7074, 27.605], [12381, 16.825], [14376, 13.723], [4339, 24.14], [9803, 7.529], [22477, 48.76],
           [8163, 3.152], [2420, 3.086], [14752, 5.76], [12448, 12.682], [4238, 12.935], [5129, 15.727], [19901, 6.319], [34569, 99.412],
           [9245, 38.72], [8107, 6.796], [9944, 7.775], [11072, 1.887], [6224, 102.896]]
      - label: "called physical, shares"
        style: points
        points:
          [[698, 0.948], [1174, 1.314], [1382, 2.762], [746, 3.613], [6306, 3.123], [9399, 1.143], [1578, 0.187], [7705, 2.113],
           [10072, 0.716], [2690, 1.646], [4330, 1.882], [20689, 0.806], [3894, 0.34], [7646, 2.692], [3163, 1.204], [11662, 0.158],
           [5292, 2.072], [3999, 3.602], [6833, 0.18], [353, 2.423], [7901, 0.854], [1579, 1.663], [68901, 1.218], [9400, 0.568],
           [49875, 3.88], [641, 0.404], [44211, 0.847], [4346, 2.524], [628, 1.073], [1445, 1.064], [3845, 0.996], [7522, 1.952],
           [1702, 0.533], [2858, 0.942], [4397, 0.626], [2117, 1.71], [1220, 2.292], [3805, 2.732], [20690, 4.035], [23729, 0.287],
           [2160, 5.044]]
      - label: "called optical, shares"
        style: points
        points:
          [[7819, 0.873], [1512, 1.675], [632, 1.034], [1485, 5.821], [1939, 1.884], [5485, 0.802], [10943, 1.291], [3312, 0.972],
           [3305, 3.59], [19060, 0.128], [8404, 0.018], [9934, 1.921], [16307, 2.669], [9598, 1.611], [12928, 1.936], [7375, 1.441],
           [3320, 1.855], [27925, 1.529], [44332, 1.434], [7142, 0.345], [10127, 0.25], [49087, 1.984], [6814, 2.171], [19422, 2.212],
           [8296, 2.912], [3444, 0.499], [5483, 0.977], [1442, 0.704], [4823, 0.606], [2372, 0.738], [1029, 3.147], [3245, 4.173],
           [4958, 1.483], [923, 0.77], [651, 1.694], [3816, 0.771], [8080, 1.329], [21302, 3.18], [3471, 1.717], [4879, 3.669],
           [13536, 0.505], [25480, 0.813], [7081, 0.93], [5806, 0.551], [3344, 3.298], [4973, 0.623], [4413, 1.032], [581, 0.991]]
      - label: "called physical, does not share"
        style: points
        points:
          [[4886, 0.255], [10136, 40.484], [16358, 17.14], [15604, 20.371], [10216, 4.375], [6521, 32.345], [14340, 6.672], [23668, 25.489],
           [14389, 24.266], [12148, 3.804], [41316, 38.211], [3418, 14.647], [5635, 7.381], [12469, 57.96], [21304, 23.863], [11338, 107.967]]
---

## Plain-language summary
Many bright stars have a faint star close beside them on the sky. Some of these are real companions, and others are unrelated stars that happen to lie in the same direction. In 1985 an astronomer sorted nearly 300 such faint neighbours of hot stars, mainly by asking whether their brightness and colour fitted the distance of the hot star. Direct distances were out of reach then. Gaia has now measured the distances. Of the neighbours set aside as chance alignments, about four in ten are at the same distance as the bright star and move with it. Of those accepted as companions, about one in four is not.

## Methods
By the notes to the VizieR table, a companion in the 1985 list is optical if it fails any one of eight tests, and physical if it fails none. A question mark is added when the case is uncertain. Most tests compare brightness, colour and spectral type with what a companion at the star's distance should show. Three others use radial velocities, astrometry, and whether both stars can have the same age. The labels were judgements from the data of the time.

We found each companion in Gaia DR4 at the position given by the Washington Double Star Catalog. A pair was tested only if the Gaia errors were small enough, judged before any distance or motion was opened. We then wrote down the rule.

A pair shares distance and motion if the two parallaxes agree within 3 errors and the speeds across the sky differ by less than 2 km/s plus the escape speed at their separation, with an allowance for errors. It does not share them if the parallaxes differ by more than 5 errors and 5 per cent, or if the speed is over that limit by a further 5 km/s. Anything between is unclear. Errors were multiplied by RUWE where that is above 1.

Two controls used the same test. Double stars with a computed orbit share in 39 of 41 testable cases. Of 318 field stars of similar brightness near the same hot stars, 18 share (5.7 per cent).

## Results

| Label in 1985 | Share | Do not | Unclear |
|---|---|---|---|
| physical | 41 | 16 | 3 |
| optical | 48 | 69 | 6 |
| undecided | 2 | 2 | 0 |

The chart shows motion only. Pairs low in the chart that are marked as not sharing fail on distance.

**Chance.** A star that is unrelated can still share, above all in a young group. Around each pair we counted the stars of similar brightness 30 to 290 arcsec away and how many of them share with the hot star (39 of 771 around the optical pairs). From these local rates, about 5 of the 48 should be unrelated stars that share by chance. The most exposed are HD 74531 B, 164492 E, 60855 C, 93632 B, 102340 C and 164492 B, with chances from 42 to 21 per cent. All others are at 15 per cent or less.

**Clean fits.** With DR4 RUWE below 1.4 for both stars, 14 optical companions share, 43 do not and 1 is unclear; for physical ones the numbers are 20, 7 and 0. The share among optical pairs is then 24 per cent, against 39 in the full test. Of the 34 sharing optical pairs outside this subset, 31 still share when their errors are not enlarged by RUWE.

Of the 48, 36 are less than 10,000 au from their star in projection. Clear cases include HD 212581 B (parallax 12.38 mas, against 12.05 for its star), HD 126981 B (7.48 and 7.45) and HD 120955 B (4.22 and 4.29). HD 66546 B and HD 135591 B, left undecided in 1985, share too.

Fourteen of the 16 physical companions that fail are at another distance. HD 32964 B is the most curious: it moves almost as its star does (within 0.6 mas per year), which the 1985 notes give as the reason to keep it, but its parallax is 2.09 mas against 10.85, so it lies about five times farther away. The same notes record that Eggen (1963) had thought it optical. HD 127971 B (1.15 mas against 7.20) and HD 70309 B (0.59 against 2.96) are also far behind their stars. HD 56504 B and HD 174585 B are nearly at the distance of their stars but move differently.

Physical companions within 20 arcsec of their star share in 25 of 28 cases. Farther out the count is 16 of 32.

Why would a brightness test let unrelated stars through? Applying an approximate version of it to the field stars, 38 per cent of the unrelated ones pass. In the other direction, 22 of the 48 had been set aside because they looked too faint for their distance, and the distances of 1985 came from brightness and colours.

**Who used the list.** The physical pairs became a sample of young stars whose age is read from the hot star. Of the 16 that fail, 13 are in the X-ray sample of Huelamo et al. (2000), so that age need not apply to them. Pallavicini et al. (1992) had sorted many of the cool companions by lithium and activity. All 12 testable companions they called certain or probable share here. Of 9 physical ones they called likely optical, 5 fail and 4 share (HD 23793, 63465, 86388 and 162082). Of 13 testable companions in the dust survey of Wyatt et al. (2003), which left out the likely optical ones, only HD 91590 B fails.

## Limits
- Sharing a distance and a motion does not show that two stars orbit each other. In young groups, such as those in Orion and Scorpius, neighbours can share both. HD 164492 (in the Trifid nebula) and HD 93632 are in such places. A group packed within 30 arcsec of its hot star, or spread too thinly to show within 290 arcsec, would raise the chance rate above our estimate.
- For the most distant pairs, with parallaxes below about 1 mas, the test is weaker. Elsewhere it allows a difference too: 38 of the 48 agree in parallax within 5 per cent, 46 within 10.
- In 33 of the 60 physical and 65 of the 123 optical pairs, at least one star is outside the clean subset: RUWE of 1.4 or more, no RUWE because DR4 fitted an orbit or an acceleration, or Hipparcos values used instead.
- Gaia parallaxes of very bright stars may be off by a few hundredths of a mas. Shifting those of the hot stars brighter than magnitude 7 by 0.05 mas either way moves one pair, HD 211924 B, to unclear.
- HD 91590 B is doubtful: its motion is close to that of its star, whose DR4 position fit includes an acceleration, and Kervella et al. list it as moving alike.
- 103 of the 290 companions were not tested: for 71 the errors are too large, 31 were not matched to a DR4 star that fits in place and brightness, and HD 90972 B has no usable values.
- HD 141569 was known as a real multiple star before Gaia.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
