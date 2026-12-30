---
id: roman-lmc-nineteen-variable-stars
name: "RLMC-161102902047015"
batch_count: 16
short_description: "Sixteen faint stars toward the Large Magellanic Cloud that fade and brighten within hours, most like eclipsing pairs"
claim: "Sixteen stars of F146 20.1-23.8 AB toward the Large Magellanic Cloud vary by 0.17-1.24 mag within 21 hours of Roman images and are in none of the variable star lists we compared. Three more in the table were already published from JWST images by Wang et al. (2025); see Corrections. Each varies the same way in images that the search did not use (78-130 of them matched within 10 minutes of a searched image). Most look like eclipsing or contact binaries; these are candidates, from shape alone."
claim_type: candidate-detection
kind: variable-star
uat:
  - Variable stars
  - Eclipsing binary stars
  - Large Magellanic Cloud
moving: false
discoverer: "@pie-tras with Claude (Anthropic)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutouts:
    - src: findings/assets/roman-lmc-nineteen-variable-stars/mean.webp
      label: "RLMC-161102902047015 · Roman WFI F146, 2026-11-29/30, reference image · N up, E left"
    - src: findings/assets/roman-lmc-nineteen-variable-stars/eclipse.webp
      label: "RLMC-161102902047015 · the light that is missing at minimum: bright minus faint images · N up, E left"
  fov_arcsec: 3.6
  figure: findings/assets/roman-lmc-nineteen-variable-stars/figure.webp
  figure_caption: "All 19 light curves, with the three that Wang et al. (2025) had published. Blue: images the search used. Orange: images it did not use."
coords:
  ra_deg: 80.5514539
  dec_deg: -69.5298469
  epoch_mjd: 61374.237097
identifiers: ["RLMC-161248662054610", "RLMC-161303882053074", "RLMC-161232762049467", "RLMC-160684682048459", "RLMC-160841242048338", "RLMC-160983362052887", "RLMC-161058222045408", "RLMC-161252082044850", "RLMC-161157062054787", "RLMC-160668342046303", "RLMC-160622802046005", "RLMC-160990862055694", "RLMC-160985342050332", "RLMC-161113142045113", "RLMC-160686002050023", "RLMC-161004502054487", "RLMC-161102902047015", "RLMC-160901662049040", "RLMC-161044822054403"]
summary_rows:
  - label: brightness
    value: "F146 20.1-23.8 AB"
  - label: size of the changes
    value: "0.17-1.24 mag"
    dim: "2.5 to 97.5 percent range, over 21 hours"
  - label: shapes
    value: "5 contact or eclipsing binary-like, 5 repeated dips, 5 single dips, 1 smooth"
    dim: "judged by eye; the 16 stars only"
  - label: time between minima
    value: "3.5-11.9 hours for 11"
    dim: "five stars dipped only once"
  - label: orbits, if binaries
    value: "8.6-23.8 hours for the five with unequal minima"
    dim: "7.1-20.0 hours for five more, assuming two alike minima per orbit"
  - label: images not used in the search
    value: "correlation 0.86-0.97"
    dim: "0.5 percent of 5,233 ordinary stars reach 0.80"
reproduce:
  command: python3 findings/code/roman-lmc-nineteen-variable-stars/verify.py
  files:
    - path: findings/code/roman-lmc-nineteen-variable-stars/lead_star.csv
      label: The numbers in the chart
    - path: findings/code/roman-lmc-nineteen-variable-stars/verify.py
      label: Recomputes the comparison with the unused images
    - path: findings/code/roman-lmc-nineteen-variable-stars/objects.csv
      label: Position, raw flux, shifted magnitude, range, shape, times between minima, orbit, both tests, and earlier listing
    - path: findings/code/roman-lmc-nineteen-variable-stars/lightcurves.csv
      label: Every brightness measurement used (raw aperture flux), marked searched or unused
  repo: https://github.com/pie-tras/astro-research
  data_inputs: "Public Roman WFI images of program 1018, detector WFI01, F146, from s3://stpubdata/roman/public/1018/"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, Wide Field Instrument, program 1018"
  measured_by: "@pie-tras with Claude (Anthropic), by image subtraction"
  found_by: "@pie-tras with Claude (Anthropic). The variable stars of this field were first listed by @pmcao, Anna Cao and Alex Cao, and by vishnu597; three of the 19 by Wang et al. (2025) from JWST images"
data:
  survey: Roman WFI program 1018, crowded field in the Large Magellanic Cloud
  release: "Public commissioning images of 29-30 November 2026"
  usage_rules: Public data without exclusive access
known_check:
  date: "2026-12-30"
  sources: ["Skydex, all tables for this field, including roman-lmc-short-period-variable-candidates with its rejected stars", "OGLE-IV and OGLE-III variable stars", "Gaia DR4 variability flag", "VMC DR7 variable stars", "vishnu597's 4,076 candidates on Hugging Face", "Eclipsing candidates of N. Hernandez and lists of @praz88 on Zenodo", "scope-ml labels", "AAVSO VSX, through the copy in Harvard's VizieR", "MACHO and EROS-2 variable stars, same server", "SIMBAD, through Harvard's mirror (run by @pie-tras)", "JWST periodic variables of Wang et al. 2025, ApJS 279, 56 (added in the correction)"]
  result: "Three of the 19 are in Wang et al. (2025), which we had missed; no match for the other 16. A twentieth star was left out because Gaia DR4 flags it as variable, without a type. VSX lists 1,981 stars in the field, none within 4.9 arcsec of the 19; it holds only 15 of the 66 OGLE stars we used as a control, so it is far from complete here. MACHO and EROS-2 have nothing within 6 arcsec. SIMBAD has nothing within 0.98 arcsec; the nearest is OGLE-LMC-LPV-47370, 0.96-0.99 arcsec from RLMC-161232762049467. The nearest Skydex entries are other stars: roman-lmc-j052206-693134 is 35 arcsec from the lead star, RLMC-161102902047015, and roman-lmc-j052215-693301 is 9 arcsec from RLMC-161113142045113. Four of the 19 are Gaia DR4 sources; Gaia gives no variability result for them. VMC settles little here: it also misses 105 of 106 known variables that we found."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-lmc-nineteen-variable-stars/lead_star.csv", "x": "hours", "y": ["flux_ujy"], "by": "images"}
    mode: "scatter"
    x_label: "Hours since 2026-11-29 23:23 UTC"
    y_label: "F146 brightness (microjansky, raw aperture flux)"
    series:
      - label: "images the search used"
        style: points
        points:
          [[0, 3.6124], [0.16, 3.5155], [0.49, 3.6085], [0.82, 3.5277], [0.99, 3.366], [1.15, 3.5957], [1.32, 3.3017], [1.48, 3.5668],
           [1.64, 3.626], [1.8, 3.4575], [1.97, 3.4735], [2.14, 3.4878], [2.46, 3.493], [2.79, 3.5437], [2.95, 3.4338], [3.11, 3.4564],
           [3.28, 3.4663], [3.44, 3.5159], [3.6, 3.5852], [3.77, 3.3518], [3.93, 3.5954], [4.1, 3.4398], [4.42, 3.5432], [4.75, 3.4965],
           [4.92, 3.4707], [5.08, 3.3069], [5.25, 3.2743], [5.41, 3.1039], [5.74, 2.7734], [5.91, 2.5459], [6.07, 2.3009], [6.4, 2.2841],
           [6.74, 2.3921], [6.9, 2.5806], [7.06, 2.8553], [7.22, 3.0365], [7.55, 3.266], [7.72, 3.393], [7.88, 3.4646], [8.04, 3.3779],
           [8.2, 3.4664], [8.54, 3.474], [8.87, 3.4347], [9.03, 3.4441], [9.19, 3.417], [9.36, 3.422], [9.53, 3.5071], [9.69, 3.4627],
           [9.86, 3.3806], [10.02, 3.3634], [10.18, 3.3545], [10.51, 3.5108], [10.84, 3.46], [11, 3.5599], [11.16, 3.4401], [11.32, 3.4409],
           [11.49, 3.576], [11.65, 3.3422], [11.82, 3.4816], [11.98, 3.5132], [12.14, 3.5006], [12.48, 3.4761], [12.8, 3.4599], [12.96, 3.4828],
           [13.13, 3.4349], [13.29, 3.4437], [13.45, 3.5839], [13.61, 3.5611], [13.78, 3.4843], [13.95, 3.3954], [14.12, 3.4974], [14.28, 3.3357],
           [14.61, 3.3059], [14.77, 3.387], [14.93, 3.5044], [15.1, 3.3881], [15.26, 3.4015], [15.43, 3.2617], [15.59, 2.8939], [15.75, 2.7594],
           [15.92, 2.5923], [16.24, 2.4109], [16.57, 2.3317], [16.73, 2.4795], [16.89, 2.5745], [17.06, 2.7942], [17.22, 2.9589], [17.55, 3.1732],
           [17.71, 3.4703], [17.88, 3.4657], [18.21, 3.4894], [18.54, 3.5163], [18.7, 3.5151], [18.86, 3.581], [19.03, 3.5355], [19.19, 3.5215],
           [19.35, 3.6236], [19.52, 3.6099], [19.68, 3.4947], [19.84, 3.4614], [20.17, 3.4883], [20.49, 3.439], [20.66, 3.6503], [20.82, 3.5407],
           [20.98, 3.5203], [21.14, 3.5322]]
      - label: "images it did not use"
        style: points
        points:
          [[0.07, 3.5707], [0.23, 3.5999], [0.39, 3.585], [0.56, 3.5807], [0.89, 3.5253], [1.22, 3.5948], [1.38, 3.5055], [1.55, 3.5377],
           [1.71, 3.4004], [1.87, 3.5344], [2.2, 3.3741], [2.36, 3.4811], [2.52, 3.4471], [2.85, 3.4838], [3.18, 3.3056], [3.34, 3.46],
           [3.5, 3.4256], [3.67, 3.6456], [3.83, 3.4906], [4, 3.5259], [4.16, 3.2651], [4.32, 3.4848], [4.49, 3.3881], [4.82, 3.4882],
           [5.15, 3.3799], [5.31, 3.0923], [5.48, 3.0014], [5.64, 2.8321], [5.81, 2.6761], [5.97, 2.7298], [6.13, 2.4746], [6.3, 2.1745],
           [6.47, 2.2183], [6.8, 2.5344], [7.29, 3.0916], [7.45, 3.1093], [7.62, 3.2313], [7.78, 3.3959], [7.95, 3.4491], [8.11, 3.6223],
           [8.27, 3.4844], [8.44, 3.2757], [8.6, 3.5423], [8.93, 3.3566], [9.26, 3.4508], [9.43, 3.5025], [9.59, 3.3552], [9.76, 3.5263],
           [9.92, 3.4594], [10.08, 3.4225], [10.24, 3.4683], [10.41, 3.253], [10.58, 3.4867], [10.91, 3.4874], [11.23, 3.4573], [11.39, 3.4602],
           [11.55, 3.4887], [11.72, 3.562], [11.88, 3.5323], [12.05, 3.5681], [12.21, 3.5156], [12.38, 3.398], [12.54, 3.5612], [12.87, 3.4937],
           [13.19, 3.49], [13.36, 3.459], [13.52, 3.7007], [13.68, 3.5024], [13.85, 3.4785], [14.02, 3.5544], [14.19, 3.5373], [14.35, 3.609],
           [14.67, 3.4488], [15, 3.6449], [15.16, 3.1353], [15.32, 3.2572], [15.49, 3.1563], [15.65, 2.9703], [15.82, 2.8676], [15.98, 2.6588],
           [16.14, 2.3372], [16.3, 2.3431], [16.63, 2.4291], [16.96, 2.7244], [17.12, 2.8298], [17.29, 3.1332], [17.45, 3.3161], [17.61, 3.4244],
           [17.77, 3.5277], [17.95, 3.575], [18.11, 3.5196], [18.27, 3.4498], [18.61, 3.405], [18.93, 3.5923], [19.09, 3.5556], [19.25, 3.4833],
           [19.42, 3.4196], [19.58, 3.4856], [19.91, 3.4141], [20.07, 3.4514], [20.23, 3.5056], [20.56, 3.5485], [20.88, 3.5372], [21.05, 3.4569],
           [21.21, 3.4837]]
---

## Plain-language summary
Sixteen faint stars toward a neighbouring galaxy dim and recover within hours, as pairs of stars do when one passes in front of the other. Others have already listed thousands of variable stars in the same Roman images; these are ones they do not have. The table holds three more that were already known from the James Webb telescope.

## Introduction
@pmcao, Anna Cao and Alex Cao published [16,978 periodic stars](https://skydex.org/roman-lmc-short-period-variable-candidates) from this field, and vishnu597 [4,076 candidates](https://huggingface.co/datasets/vishnu597/roman-wfi-lmc-timeseries-variables). We searched by subtracting images instead of using catalogue brightnesses, which helps where stars crowd together. Most of the 300 strongest events we found were already known or listed. This entry holds stars that were in no list we compared, and three that we later found in one (see Corrections).

## Methods
We searched every fifth image of one detector, 130 in all, and kept stars that change smoothly over time. We then measured the same places in 130 other images of the same night and compared the two light curves at matching times. Times between minima come from a fit of up to 12 hours; where every second minimum has another depth, the orbit is twice that time. As a control we did the same for 5,233 ordinary stars.

## Results
All 19 repeat, with correlations of 0.86 to 0.97; 0.5 percent of the ordinary stars reach 0.80. In the images, each change is a point centred on the star. Roman's own catalogues, made with other software, measure 12 of the 19 often enough to compare: 11 follow our light curve with a correlation above 0.3, which unrelated stars reach in 0.1 percent of cases.

| Star | F146 (AB) | Range (mag) | Shape | Hours between minima | Orbit (hours) | Correlation |
|---|---|---|---|---|---|---|
| RLMC-161248662054610 | 21.0 | 0.57 | single dip | one dip | - | 0.92 |
| RLMC-161303882053074 | 20.4 | 0.28 | single dip | one dip | - | 0.96 |
| RLMC-161232762049467 | 20.1 | 0.22 | smooth | 11.9 | - | 0.91 |
| RLMC-160684682048459 | 22.4 | 0.80 | contact or eclipsing binary-like | 5.0 | 9.9 | 0.94 |
| RLMC-160841242048338 (known) | 22.8 | 0.75 | contact or eclipsing binary-like | 4.2 | 8.5 | 0.92 |
| RLMC-160983362052887 (known) | 22.3 | 0.53 | contact or eclipsing binary-like | 4.1 | 8.3* | 0.92 |
| RLMC-161058222045408 | 22.6 | 0.52 | contact or eclipsing binary-like | 4.1 | 8.2* | 0.94 |
| RLMC-161252082044850 | 22.7 | 0.53 | contact or eclipsing binary-like | 4.0 | 8.0* | 0.91 |
| RLMC-161157062054787 | 23.2 | 0.77 | contact or eclipsing binary-like | 3.5 | 7.1* | 0.88 |
| RLMC-160668342046303 | 22.4 | 0.47 | contact or eclipsing binary-like | 4.3 | 8.6 | 0.93 |
| RLMC-160622802046005 | 21.2 | 0.17 | dips | 9.4 | 18.8 | 0.88 |
| RLMC-160990862055694 | 22.5 | 0.48 | dips | 6.2 | 12.5* | 0.88 |
| RLMC-160985342050332 (known) | 23.3 | 1.01 | contact or eclipsing binary-like | 3.6 | 7.2* | 0.86 |
| RLMC-161113142045113 | 22.6 | 0.51 | single dip | one dip | - | 0.94 |
| RLMC-160686002050023 | 21.2 | 0.30 | single dip | one dip | - | 0.97 |
| RLMC-161004502054487 | 23.8 | 1.24 | dips | 7.0 | 13.9 | 0.93 |
| RLMC-161102902047015 | 22.3 | 0.46 | dips | 10.0 | 20.0* | 0.95 |
| RLMC-160901662049040 | 22.2 | 0.36 | single dip | one dip | - | 0.96 |
| RLMC-161044822054403 | 22.5 | 0.41 | dips | 11.9 | 23.8 | 0.93 |

(known): already published by Wang et al. (2025).

\* Assumes a binary with two alike minima per orbit; the others have minima of unequal depth.

RLMC-161232762049467 lies 0.96 arcsec from the saturated red giant OGLE-LMC-LPV-47370, which is probably why Roman's catalogues miss it. Its change is not light from the giant: it is a point centred on the star, and at 15 other places as far from the giant the same change is at least 20 times weaker.

## Discussion
These are candidates. All images come from one night and one detector, so a fault that lasts for hours could show in both sets, though it would hardly draw repeated eclipses. The 0.80 mark was set after we had seen the values. Times between minima rest on 21 hours, and the depth differences are 2 to 17 times their estimated errors, weakest for RLMC-160841242048338. In such a crowded field part of the light may come from neighbours, which makes the true changes larger. Magnitudes are our aperture values made 0.27 brighter, to match vishnu597's on 169 shared stars; the fluxes in the tables and charts are the raw, unshifted ones. Images on another date with the same orientation would confirm the periods.

## Corrections
2026-12-30: three of the 19 stars were not new. Wang et al. (2025, [ApJS 279, 56](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=J/ApJS/279/56)) had listed them as periodic variables from JWST images, within 0.03 arcsec of our places, and we had not compared with that list. The claim now covers the other 16; the three stay in the table, marked (known).

| Star | Number in Wang et al. | Their type and period (hours) | Our time between minima (hours) |
|---|---|---|---|
| RLMC-160841242048338 | 71 | EW, 4.25 | 4.24 |
| RLMC-160985342050332 | 58 | EW, 3.58 | 3.59 |
| RLMC-160983362052887 | 223 | ROT, 6.77 | 4.13 |

The JWST field covers only part of ours, so it cannot say anything about stars outside RA 80.36-80.60, Dec -69.54 to -69.46.
