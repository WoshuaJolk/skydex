---
id: f-star-month-long-outbursts
name: "529 month-long outbursts of F-type stars"
batch_count: 529
short_description: "Ordinary stars burst once in 10,000 years: they heat up, seem to spin faster, stop pulsating. Three are bursting now"
claim: "Single outbursts of 1.3-87% lasting one to seven months in Gaia DR4 and ZTF concentrate at the cool edge of the gamma Doradus strip (7000-7350 K, M_G 2.5-2.9). During the outburst the surface is hotter by 159 +- 24 K and its spectral lines are broader, as if it turned 42 +- 4 % faster; afterwards the pulsations fall in 41 of 44 stars, to about a third in the median. A candidate new class that includes ASASSN-20da and ASASSN-21gk. ZTF26acirskp, ZTF26ackrfqb and ZTF21aagihgy (G = 15.1-15.4) are in outburst in December 2026, each with one gravity mode grown 5 to 25 times."
claim_type: new discovery
status: candidate
kind: variable-star
uat:
  - Gamma Doradus variable stars
  - Stellar pulsations
  - F dwarf stars
  - Optical bursts
moving: false
discoverer: "Misha Sychoff (@misha-sychoff)"
discovered_date: "2026-12-25"
images:
  cutout: null
  cutout_label: "Gaia DR4 423688048335159168, the star in the chart"
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 13.013796
  dec_deg: 56.087659
identifiers:
  - "Gaia DR4 423688048335159168"
  - "ZTF26acirskp"
  - "Gaia DR4 3133595224201415040"
  - "ZTF26ackrfqb"
  - "ZTF20acwmjig"
  - "Gaia DR4 3103159608472699904"
  - "ZTF21aagihgy"
  - "ZTF26ackqtuu"
  - "Gaia DR4 3045540354454383488"
summary_rows:
  - label: "Where"
    value: "7000-7350 K, M_G 2.5-2.9"
    dim: "cool edge of the gamma Doradus strip"
  - label: "Blind ZTF test"
    value: "61 outbursts, 7 time-reversed"
    dim: "rule fixed beforehand"
  - label: "Surface during the outburst"
    value: "159 +- 24 K hotter, turns 42 +- 4 % faster"
    dim: "Gaia DR4 spectra; the rotation from broader lines in the first ten days"
  - label: "Pulsations after"
    value: "0.31 of the earlier value"
    dim: "median; lower in 41 of 44 stars"
  - label: "How often"
    value: "once in 7,000-11,000 years"
    dim: "for one star in this corner"
  - label: "In outburst now"
    value: "06 40 21.39 +06 59 10.2"
    dim: "ZTF26acirskp, G = 15.4, 1.48 cycles/day"
  - label: "In outburst now"
    value: "06 38 12.89 -06 07 20.9"
    dim: "ZTF26ackrfqb, G = 15.1, 0.685 cycles/day"
  - label: "In outburst now"
    value: "07 13 51.45 -11 02 25.3"
    dim: "ZTF21aagihgy, G = 15.3, 2.205 cycles/day"
reproduce:
  command: null
  files:
    - path: findings/code/f-star-month-long-outbursts/light_curve_gaia_dr4_423688048335159168.csv
      label: The numbers in the chart
    - path: findings/code/f-star-month-long-outbursts/outbursts.csv
      label: "All 529 outbursts: positions, dates, amplitudes, stellar parameters"
    - path: findings/code/f-star-month-long-outbursts/in_progress_ztf.csv
      label: "ZTF brightness of the three stars in outburst now"
    - path: findings/code/f-star-month-long-outbursts/quieting_gaia.csv
      label: "Gaia scatter before and after the outburst, 44 stars"
  repo: null
  data_inputs: "Paper (17 pages, version 3), all tables, the list of 66,718 restless stars and the programs: https://doi.org/10.5281/zenodo.25892614"
credit:
  observed_by: "ESA Gaia (DPAC); Zwicky Transient Facility; NASA TESS; ASAS-SN"
  measured_by: "Misha Sychoff with Claude (Anthropic)"
  found_by: "Misha Sychoff with Claude (Anthropic); errors searched for with Google Gemini. Single events were noticed earlier: ASASSN-20da (Aydi et al. 2020), ASASSN-21gk (Isogai et al. 2021), and T. Kato compared these two with ASASSN-21tp (vsnet-alert 26342). Haden Wasserbaech described nine stars of this kind on Skydex on 28 December 2026, one day before this entry (nine-stars-months-of-flicker); two of them are in this list"
data:
  survey: "Gaia epoch photometry and epoch spectra; ZTF light curves and alerts (ALeRCE); TESS full-frame images; ASAS-SN"
  release: "Gaia DR4; ZTF DR23 and DR24; TESS sectors 1-111"
  usage_rules: "public archives"
known_check:
  date: "2026-12-29"
  sources: ["arXiv, OpenAlex and Crossref search", "web search", "ASAS-SN transients list", "VSX (VizieR copy)", "Skydex entries"]
  result: "On Skydex, nine-stars-months-of-flicker by Haden Wasserbaech (28 December 2026) describes nine stars with one spell of 6 to 9 months; Gaia DR4 2030119577834775168 and 1887459528970229504 are in both lists. No paper that describes the class found. Twelve long brightenings in the ASAS-SN transients list are stars of this kind (four of them in our sample), filed as candidate cataclysmic variables or as outbursts of blue, red or constant stars. VSX lists ZTF26acirskp and ZTF26ackrfqb only as pulsating stars from Gaia DR3 (DSCT|GDOR|SXPHE) and has no entry for ZTF21aagihgy."
reported_to: "Zenodo, 10.5281/zenodo.25762752, 2026-12-29"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/f-star-month-long-outbursts/light_curve_gaia_dr4_423688048335159168.csv", "x": "days_since_onset", "y": ["before_percent", "outburst_percent", "after_percent"]}
    mode: "scatter"
    x_label: "Days since the outburst began"
    y_label: "Brightness above the usual level (%)"
    series:
      - label: "Before"
        style: points
        points:
          [[-880.8, -1.494], [-800.3, -0.444], [-800.2, -0.591], [-800, 0.47], [-800, 0], [-793.8, -0.375], [-793.7, 1.145], [-793.5, 1.832],
           [-751.6, -1.158], [-751.5, -0.615], [-697.9, 0.358], [-697.8, 0.594], [-647.6, -1.332], [-647.4, 0.913], [-647.3, 0.815], [-647.1, -0.506],
           [-647.1, -0.792], [-646.9, 0.018], [-646.8, 0.429], [-646.6, -0.461], [-646.4, -0.354], [-646.1, -0.8], [-640.4, 4.056], [-640.1, -2.606],
           [-640, -2.382], [-639.9, 7.502], [-639.8, 5.077], [-639.6, -1.515], [-639.5, -2.687], [-639.4, -0.412], [-639.1, 3.902], [-639, 0.048],
           [-638.8, -2.847], [-523.4, 0.906], [-481.9, -1.739], [-481.9, -1.048], [-481.7, 0.341], [-471.9, 2.77], [-471.7, 0.169], [-425.5, 0.586],
           [-425.4, 0.52], [-415.5, -0.116], [-415.4, 0.026], [-348.7, 0.942], [-321.2, -1.204], [-264.8, 1.874], [-264.6, 2.892], [-264.5, 0.247],
           [-264.3, -2.517], [-264.3, -2.963], [-264.1, 1.391], [-264, 2.838], [-263.8, 0.277], [-263.8, -1.612], [-263.6, -2.035], [-263.3, 1.654],
           [-256.3, 0.776], [-256.2, -1.382], [-256, -2.388], [-255.8, 1.327], [-255.7, 0.784], [-255.5, -2.206], [-255.2, 0.128], [-204.1, -0.19],
           [-204, -0.325], [-172.1, -0.931], [-103.4, -0.683], [-103.3, -0.468], [-103.1, 0.369], [-103.1, 0.419], [-97.1, -0.716], [-96.9, -0.259],
           [-96.8, 0.007]]
      - label: "Outburst"
        style: points
        points:
          [[-50.7, -1.071], [-50.6, -1.027], [-37.1, -1.594], [0, 8.789], [30.9, 7.434], [31, 11.371], [55.3, 1.991], [55.4, 1.102],
           [113.3, 1.468], [113.4, 0.497], [113.5, 3.673], [113.8, 2.842], [129.5, 3.307], [129.6, 3.72], [129.8, 1.094], [129.9, 0.674],
           [172.8, 2.048], [207.5, 0.036], [228.6, 0.422], [228.8, 0.966], [274.7, 0.96], [274.8, 0.655], [274.9, 0.79], [275, 0.804],
           [275.2, 1.251], [275.3, 1.096], [275.4, 0.718], [275.5, 0.522], [277.5, 1.049], [277.7, 1.111], [277.8, 0.76], [278, 0.738],
           [278.2, 1.5], [324.1, 0.434], [324.2, 0.166], [341.2, 0.712], [375.9, 0.642]]
      - label: "After"
        style: points
        points:
          [[411.4, 0.088], [411.6, 0.242], [432.1, 0.245], [432.2, -0.618], [432.3, 0.826], [490.7, 0.213], [490.8, 0.388], [512.6, 0.473],
           [549.6, 0.422], [549.8, -0.204], [586.6, 0.343], [604.1, 0.288], [604.3, 0.425], [651, 0.162], [651.2, 0.505], [651.3, 0.51],
           [651.5, 0.757], [651.6, 0.331], [651.7, 0.491], [651.8, 0.565], [654.1, 0.167], [654.2, 0.497], [654.3, 0.389], [654.5, 0.633],
           [654.7, 1.131], [699.4, -0.258], [719.7, 0.158], [752.2, 0.3], [752.2, 0.071], [793.7, 0.264], [793.9, 0.199], [794, 0.122],
           [794.1, 0.278], [808.9, 0.193], [809.5, 0.263], [867.9, 0.233], [868, 0.526], [893.9, 0.17], [894, 0.216], [938.3, -0.244],
           [981.6, 0.015], [981.7, 0.228], [981.8, 0.208], [981.9, 0.332], [996.2, 0.326], [996.3, 0.662], [996.6, 0.309], [996.7, 0.27],
           [996.8, 0.488], [1052.9, 0.553], [1053, 0.404], [1077.5, 0.14]]
---

## Plain-language summary
Some ordinary stars, a little heavier and hotter than the Sun, pulsate gently. About once in ten thousand years such a star brightens for a few months. Its surface heats up and seems to turn faster, and then the star almost stops pulsating: we found 529 of these outbursts, and three are going on right now.

## Introduction
Stars like these are among the steadiest known. Pulsating white dwarfs are known to burst, and ASASSN-20da and ASASSN-21gk hinted that ordinary F stars can do it too. One day before this entry Haden Wasserbaech posted [nine such stars](https://skydex.org/nine-stars-months-of-flicker), found in Gaia and ZTF data; two of them are in our list.

## Methods
We searched Gaia DR4 light curves of 19.8 million stars and ZTF light curves of 5.7 million stars for a sudden brightening with a slow decay, and ran the same search backward in time as a control. The ZTF rule was written down before we looked at the data. Two neural networks trained on planted outbursts extended the sample, and every candidate was checked by eye. TESS shows the pulsations before, during and after.

## Results
| Test | Outburst stars | Control |
|---|---|---|
| Blind search in ZTF, in the corner found with Gaia | 61 | 7 (time-reversed) |
| Same events seen by Gaia and ZTF | 33 of 131 | 0 of 10 cooler stars |
| Gaia scatter after / before | 0.31 (44 stars) | 0.92 |
| TESS pulsation after / before, 450-1000 days later | 0.24 (23 stars) | 1.03 |
| Rotation speed in the first ten days | +42 ± 4 % | -0.1 ± 0.5 % |

The stars vary about five times more than matched stars before the outburst. In five stars TESS saw a single gravity mode grow, by a factor of about 4 to 25, at the start of the outburst or during it. Gaia spectra show the surface hotter by 159 ± 24 K and the lines broader, as if the surface spins up. In the chart one star is restless, bursts in January 2017 and goes quiet.

## Discussion
We suggest that the stars store energy in gravity modes and release it near the surface, but no simple trigger that we computed works, so the cause is open. 56 of the 529 events come from a less clean search with about ten chance findings, and a few of the strongest events may be other kinds of star. The search for current outbursts had no rule written down beforehand. No professional astronomer has checked this work yet.

The decisive test can be done now: a spectrum of ZTF26acirskp, ZTF26ackrfqb or ZTF21aagihgy in January 2027 (R of about 5000 or better) and another one a year later. We expect lines 30-50 % broader during the outburst, with the same strength and no emission. The search, the analysis and this text were made by the author together with Claude, an AI model.

## Corrections
2026-12-31: credit added. The first version of this entry missed the record [nine-stars-months-of-flicker](https://skydex.org/nine-stars-months-of-flicker), posted one day earlier. Two of its stars, Gaia DR4 2030119577834775168 and 1887459528970229504, are in our list too.
2027-01-01: the short description, the claim and the summary now name the heating and the faster rotation, which stood only in the results before. No number has changed.
2027-01-02: version 3 of the archive corrects a data file. In versions 1 and 2, `in_progress_tess.csv` (TESS light curves of the three stars in outburst) held the raw brightness with its slow drifts, although its description promised the change in per cent without them. If you used that file, please take the new one. The figures and numbers of the paper came from the correct curves and do not change; the file was never on Skydex. Here `outbursts.csv` is replaced: `also_seen_by_gaia` said 0 for 76 events that began after the Gaia data end, and these cells are now empty. The brightenings run from 1.3 to 87 per cent (the first 195 from 1.3 to 69), not from 3 to 70.
