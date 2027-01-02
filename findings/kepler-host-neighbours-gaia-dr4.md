---
id: kepler-host-neighbours-gaia-dr4
name: "20 of 85 \"Unbound\" Neighbours of Kepler Planet-Candidate Hosts Share Their Distance and Motion; 17 of 82 \"Bound\" Ones Do Not (Gaia DR4)"
short_description: "Labels from brightness and colour, tested with Gaia distances and motions"
claim: "Three studies of 2017 and 2018 used brightness and colour to judge whether close neighbours of Kepler planet-candidate hosts are bound to them. Gaia DR4 can test 205 of their 364 neighbours. Of 85 called unbound, 20 have the host's distance and its motion across the sky, 62 do not and 3 are unclear. Of 82 called bound, 60 share both, 17 do not and 5 are unclear. Where both stars have a clean DR4 fit, 6 of 57 called unbound and 20 of 35 called bound share. Within 1 arcsec nearly all testable neighbours share, whatever their label. Earlier Gaia lists already hold 13 of the 20 as companions and 2 of the 17 as unrelated; the labels had not been compared with them. Sharing does not prove that two stars are bound."
claim_type: audit
kind: catalogue-test
uat:
  - "Visual binary stars"
  - "Exoplanet systems"
  - "Proper motions"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "Kepler-20"
  - "Kepler-743"
  - "Kepler-460"
  - "Kepler-1079"
  - "Kepler-654"
  - "Kepler-308"
summary_rows:
  - label: "Called unbound"
    value: "20 of 85 share"
    dim: "62 do not, 3 unclear"
  - label: "Called bound"
    value: "60 of 82 share"
    dim: "17 do not, 5 unclear"
  - label: "Clean DR4 fit for both stars"
    value: "6 of 57 called unbound share"
    dim: "called bound: 20 of 35"
  - label: "Field stars near the same hosts"
    value: "4 of 425 share"
    dim: "0.9%"
  - label: "Close pairs of equal brightness"
    value: "54 of 65 share"
    dim: "9 do not, 2 unclear"
reproduce:
  command: "python3 findings/code/kepler-host-neighbours-gaia-dr4/check.py"
  files:
    - path: findings/code/kepler-host-neighbours-gaia-dr4/pairs.csv
      label: "The 364 neighbours and their labels, with Gaia values for those tested"
    - path: findings/code/kepler-host-neighbours-gaia-dr4/field_stars.csv
      label: "425 field stars near the same hosts"
    - path: findings/code/kepler-host-neighbours-gaia-dr4/equal_pairs.csv
      label: "Close pairs of equal brightness in the Kepler field"
    - path: findings/code/kepler-host-neighbours-gaia-dr4/chart.csv
      label: The numbers in the chart
    - path: findings/code/kepler-host-neighbours-gaia-dr4/check.py
      label: "Recomputes the verdicts and counts (Python with numpy, a few seconds)"
  data_inputs: "VizieR J/AJ/153/25, J/AJ/153/117, J/AJ/156/83 and J/AJ/153/71, read at the IDIA mirror (vizier.idia.ac.za) on 2027-01-01; Gaia DR4 source table (ESA Gaia archive)"
credit:
  observed_by: "ESA Gaia"
  measured_by: "ESA Gaia DPAC"
  found_by: "The neighbours and their labels are by Atkinson et al. (2017), Hirsch et al. (2017) and Ziegler et al. (2018). Test by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia DR4"
  release: "Gaia DR4"
  usage_rules: "Public catalogues. Gaia data ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "Skydex gaia-dr4-exoplanet-host-companions-ruwe-audit (2026-12-22), DR4 neighbours within 4 arcsec of confirmed planet hosts, with a class from motion"
    - "Michel and Mugrauer (2024, VizieR J/MNRAS/527/3183), companions of exoplanet hosts from Gaia DR3; also Mugrauer (2019, J/MNRAS/490/5088)"
    - "El-Badry et al. (2021, Zenodo 4435257), the selection code of the wide binary catalogue"
    - "Colton et al. (2021, arXiv:2011.03903), motions of 37 neighbours of Kepler hosts from repeated speckle images"
    - "Ziegler et al. (2026, arXiv:2612.17811), which neighbours of Kepler hosts DR4 resolves"
    - "Furlan et al. (2017, arXiv:1612.02392), catalogue of neighbours of Kepler hosts"
    - "arXiv, Zenodo, DataCite, two web searches and the Skydex index, 2027-01-01"
  result: "We found no Gaia test of these labels, but many of the pairs are in Gaia lists. The Skydex entry of 2026-12-22 has 83 of our 205 pairs; it calls 12 of our 20 bound by motion and 2 of our 17 unbound. Michel and Mugrauer (2024) list 4 of the 20 as companions. Six of the 20 and none of the 17 pass the cuts of El-Badry et al. (2021), which we applied to DR3 values; their table itself was not opened. In none of the three are KOI-1447, 1656, 2976, 3263, 3377, 3791 and 7455 (called unbound, sharing) and 15 of the 17. Colton et al. (2021) compared their speckle motions with all three studies: with Hirsch et al. they agree in 17 of 19 cases, and they had already found that KOI-270 (Kepler-449), called unbound, moves with its neighbour. None of our other 36 reversed cases is named in that paper's comparison. Ziegler et al. (2026) measured how many of these neighbours DR4 resolves and did not test the labels. Parallaxes for the neighbour were already in Gaia DR3 for 13 of our 20 and for all 17. NASA ADS was not opened, and OpenAlex refused our request."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/kepler-host-neighbours-gaia-dr4/chart.csv", "x": "separation_au", "y": ["speed_difference_kms"], "by": "outcome", "log": "xy"}
    mode: "scatter"
    x_label: "Projected separation (au)"
    y_label: "Difference in motion across the sky (km/s)"
    x_log: true
    y_log: true
    series:
      - label: "called unbound, does not share"
        style: points
        points:
          [[2761, 68.663], [1575, 62.254], [3580, 43.446], [2443, 24.774], [954, 59.606], [2429, 88.6], [993, 28.159], [2094, 47.148],
           [2562, 15.006], [2717, 15.73], [3633, 8.81], [2698, 34.094], [2092, 37.789], [3791, 39.288], [4010, 74.957], [3850, 38.636],
           [8016, 27.701], [969, 88.73], [1255, 1.646], [329, 30.468], [3597, 73.251], [964, 17.191], [2761, 54.614], [3429, 21.928],
           [2413, 30.913], [1471, 64.307], [1009, 31.08], [3069, 45.981], [2909, 17.353], [3070, 38.725], [1735, 25.431], [4094, 43.192],
           [757, 54.75], [4097, 15.387], [3411, 12.878], [1734, 20.539], [1918, 21.283], [2666, 15.802], [4437, 11.554], [6453, 44.897],
           [1515, 58.219], [5872, 57.974], [4613, 90.453], [1826, 45.853], [2513, 32.892], [1841, 16.769], [5722, 53.237], [2335, 55.526],
           [5003, 15.664], [5824, 26.753], [786, 32.197], [7276, 40.341], [2381, 10.187], [4045, 61.078], [3356, 50.07], [8436, 85.978],
           [2331, 53.589], [8317, 29.982], [2536, 18.811], [3697, 116.432], [6925, 39.363], [3487, 41.554]]
      - label: "called unbound, shares"
        style: points
        points:
          [[1093, 0.792], [65, 4.224], [555, 0.691], [301, 2.472], [755, 1.664], [1613, 1.27], [933, 1.164], [1086, 0.873],
           [1008, 0.206], [203, 0.503], [2329, 1.199], [460, 1.367], [1964, 0.984], [1325, 0.509], [344, 1.192], [206, 2.688],
           [4696, 0.502], [1074, 1.057], [1376, 1.672], [1219, 1.128]]
      - label: "called bound, shares"
        style: points
        points:
          [[283, 2.131], [559, 1.83], [151, 2.737], [92, 1.466], [349, 0.184], [586, 0.758], [2023, 0.909], [1174, 0.298],
           [1778, 0.784], [395, 0.58], [583, 0.802], [548, 0.561], [902, 1.242], [327, 1.565], [158, 4.703], [867, 1.698],
           [786, 0.926], [89, 3.346], [248, 0.742], [165, 1.342], [531, 0.479], [259, 1.719], [3180, 0.501], [2423, 1.452],
           [587, 2.018], [575, 1.069], [730, 2.626], [1488, 0.767], [141, 0.336], [1388, 1.827], [1589, 1.518], [363, 1.858],
           [1886, 0.672], [466, 1.08], [502, 2.295], [272, 0.913], [4392, 0.564], [541, 1.332], [171, 2.042], [2053, 1.014],
           [140, 2.723], [338, 1.68], [100, 1.401], [4535, 1.034], [1947, 0.126], [258, 0.429], [1220, 1.039], [481, 3.064],
           [783, 1.004], [958, 0.229], [2076, 1.045], [1550, 2.104], [3058, 0.937], [768, 0.677], [2514, 0.476], [978, 0.23],
           [5919, 0.136], [524, 1.457], [512, 1.913], [754, 1.361]]
      - label: "called bound, does not share"
        style: points
        points:
          [[1448, 37.589], [1835, 50.13], [2069, 43.465], [2813, 55.762], [4264, 85.093], [2468, 31.254], [3164, 14.289], [4410, 64.414],
           [2993, 37.938], [1099, 31.155], [3616, 2.53], [3662, 33.068], [1252, 17.66], [4079, 23.514], [1356, 30.419], [5363, 36.747],
           [2782, 54.523]]
---

## Plain-language summary
The Kepler telescope found thousands of possible planets by watching stars dim. Sharp images later showed a second star very close to many of them. It matters whether that star is a real companion: its light makes the planet look too small, and a companion can shape the planets around its partner. In 2017 and 2018 three teams judged this from brightness and colour, because distances had not been measured. Gaia has now measured the distance and motion of many of these stars. About a quarter of the neighbours called unrelated turn out to be at the host's distance and to move with it. About a fifth of those called companions do not.

## Methods
Hirsch et al. (2017) asked whether both stars fit one model of equal age and distance, and give each neighbour as bound (colours within 3 errors on average), uncertain or unbound. Atkinson et al. (2017) and Ziegler et al. (2018) estimated a distance for each star and give the difference in units of its error. We used the limits that Ziegler et al. state for both studies: under 2 is bound, 2 to 3 uncertain, over 3 unbound. Atkinson et al. themselves set the limit for an unrelated star at 5; of the 20 below, only KOI-3106 (3.95) depends on this difference. Together the lists hold 364 neighbours: 154 bound, 138 unbound, 45 uncertain, and 27 on which the studies differ.

Each pair was found in DR4 by position, separation, angle and brightness. It was tested only if the Gaia errors were small enough, judged before any parallax or motion was opened. The rule was then written down. A pair shares distance and motion if the parallaxes agree within 3 errors and the speeds across the sky differ by less than 2 km/s plus the escape speed for 2.5 solar masses at their separation, with an allowance for errors. It does not if the parallaxes differ by over 5 errors and 5 per cent, or if the speed is over that limit by a further 5 km/s. Anything between is unclear. Errors were multiplied by RUWE where that is above 1.

Two controls used the same test. Close pairs (0.7 to 1.5 arcsec) of almost equal brightness in the Kepler field are mostly real doubles, with about one in ten expected to be a chance pair. Of 65, 54 share, 9 do not and 2 are unclear. Six of the nine differ by 26 km/s or more, about the number expected by chance. The other three fail on parallax alone, with a poor DR4 fit, so the test loses about one real close pair in 20 this way. Of 425 field stars near the same hosts and of similar brightness to the neighbours, 4 share.

## Results

| Label | Share | Do not | Unclear |
|---|---|---|---|
| bound | 60 | 17 | 5 |
| unbound | 20 | 62 | 3 |
| uncertain | 14 | 8 | 0 |
| studies differ | 12 | 3 | 1 |

At the field-star rate, fewer than one of the 20 should be sharing by chance.

**Separation tells more than the label.** Within 1 arcsec, 29 of 35 neighbours called bound share and 1 does not; of 11 called unbound, 10 share and 1 does not. Beyond 2 arcsec, 46 of 50 called unbound do not share, as the labels say, and 5 of 19 called bound do not either.

**Called unbound, sharing.** Clear cases with good fits for both stars are KOI-987 (Kepler-743; parallax 3.55 mas for the host, 3.59 for the neighbour), KOI-3791 (Kepler-460; 0.75 and 0.74) and KOI-70 (Kepler-20; 3.47 and 3.32, with an error of 0.15), each differing by less than 1 km/s. The others are KOI-270, 1300, 1447, 1656, 1853, 1943, 2067, 2117, 2976, 3106, 3120, 3136, 3263, 3377 (at 0.26 arcsec), 4033, 4343 and 7455.

**Called bound, not sharing.** These are KOI-378, 721 (Kepler-654), 771, 1560, 1593 (Kepler-308), 1630, 2206, 2807, 2927, 3377 (at 1.40 arcsec), 4021, 4149, 4209, 4443, 4458, 4655 and 6104. In 16 of them the two stars pass each other at 14 km/s or more, far above the few km/s that gravity could hold. KOI-4021 is the weak case: its motion fits, only the parallaxes differ (0.48 and 1.03 mas), and the DR4 fits of both stars are poor. It looks like the three control pairs that fail on parallax alone, and may be a real pair. In Gaia DR3, 15 of the other 16 can be checked and all differ by 14 km/s or more there too.

KOI-3377 has two neighbours, and both labels are reversed: the near one shares and the far one does not.

By study, the neighbours called unbound that share are 9 of 17 (Hirsch), 9 of 17 (Atkinson) and 11 of 68 (Ziegler). Those called bound that do not share are 8 of 46, 2 of 26 and 8 of 34. A neighbour in two studies is counted in each.

**Why it matters.** The labels decide which systems enter counts of planets in double stars. They matter less for planet sizes: if the planet orbits the host, the correction depends only on how much light the neighbour adds. If it orbits the neighbour, its size depends on that star's radius, which a bound label fixes by assuming the host's distance. We do not test which star has the planet and have recomputed no radius. In the NASA archive, 13 of the 20 neighbours are beside confirmed planet hosts; the signals of KOI-378, 771, 1447, 4033, 4458 and 6104 are listed as false positives.

## Limits
- Sharing distance and motion does not show that two stars orbit each other.
- RUWE does not create the sharing: without that factor 19 of the 20 still share, and KOI-1300 becomes unclear.
- Most of the sharing pairs are close, and close pairs often have poor fits in DR4: 14 of the 20 have RUWE of 1.4 or more, or none, for at least one star. In the clean subset 6 of 57 called unbound share, 48 do not and 3 are unclear; for bound the numbers are 20, 15 and 0.
- Asking for a clean fit removes real close doubles, so the clean subset overstates the failures among those called bound.
- 159 of the 364 neighbours were not tested: 75 have no DR4 match, 3 hosts were not found, and the rest have missing or large errors. Untested neighbours are mostly faint or very close, so the fractions here hold for the tested ones only.
- The control of equal pairs passed with little room (83 per cent share, against a line of 80 set in advance).
- At parallaxes below about 0.5 mas the parallax test is weak, and the verdict rests mainly on motion.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
