---
id: v347-nor-nova-1943
name: "V347 Normae, a bright nova of February 1943"
short_description: "A nova near naked-eye brightness in 1943, unnoticed until now, beside a pulsing red giant (candidate)"
claim: "Harvard plates show that the symbiotic star V347 Nor (Hen 2-147), a pulsing red giant with a white dwarf, had what appears to be a nova eruption in February 1943 (candidate, no spectrum known). It is absent on 10 February at 01:36 UT, at about B 7.0 on 11 February at 02:15 UT, and brighter still, between about B 5.8 and 6.5, on 15 February. It fell to B 9.0 by 19 March 1943, to 12.4 in the first half of 1944 and to 15.6 by June 1949. We found no earlier report."
claim_type: new candidate
kind: nova
uat:
  - Symbiotic novae
  - Classical novae
  - Symbiotic binary stars
  - Mira variable stars
  - Photographic photometry
moving: false
discoverer: "Matt (@millarm), with an AI agent (Claude)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: findings/assets/v347-nor-nova-1943/a-1943-02-09.webp
      label: "1943-02-09, not there"
    - src: findings/assets/v347-nor-nova-1943/b-1943-02-11.webp
      label: "1943-02-11, B 7"
    - src: findings/assets/v347-nor-nova-1943/c-1943-06-02.webp
      label: "1943-06-02, B 10.5"
    - src: findings/assets/v347-nor-nova-1943/d-1944-05-15.webp
      label: "1944-05-16, B 12.4"
    - src: findings/assets/v347-nor-nova-1943/e-1945-07-05.webp
      label: "1945-07-04, B 14"
  fov_arcsec: 800
  survey: auto
coords:
  ra_deg: 243.504598
  dec_deg: -56.991147
  epoch_mjd: null
identifiers:
  - "V347 Nor"
  - "Hen 2-147"
  - "WRAY 16-208"
  - "PN G327.9-04.3"
  - "2MASS J16140110-5659279"
  - "Gaia DR4 5835411094089870592"
summary_rows:
  - label: "start"
    value: "between 01:36 UT on 10 February and 02:15 UT on 11 February 1943"
    dim: "plate of 10 February reaches B 11.7 and does not show it"
  - label: "brightest measured"
    value: "B 5.8 to 6.5 on 15 February 1943"
    dim: "two plates; the larger image is beyond the brightest comparison star, so 5.8 is an extrapolation"
  - label: "fade"
    value: "B 8.4 on 26 February, 9.0 on 19 March, 10.9 in June 1943, 12.4 in early 1944, 14.0 in spring 1945, 15.6 in June 1949"
    dim: "112 plates"
  - label: "position"
    value: "within about 1 arcsecond of V347 Nor"
    dim: "0.4 +/- 0.9 arcsec east and 0.6 +/- 1.3 south, 28 plates of the 8-inch telescope"
  - label: "distance"
    value: "about 2.9 kpc"
    dim: "published, from the period of the red giant; gives a peak near absolute B -8"
reproduce:
  command: "python3 findings/code/v347-nor-nova-1943/verify.py"
  files:
    - path: findings/code/v347-nor-nova-1943/verify.py
      label: "Recomputes the quoted numbers (standard library)"
    - path: findings/code/v347-nor-nova-1943/plates.csv
      label: "Brightness on 112 plates, and 4 plates just before the eruption that do not show it"
    - path: findings/code/v347-nor-nova-1943/comparison_stars.csv
      label: "Image sizes of the Tycho stars and the nova on the 12 bright plates"
    - path: findings/code/v347-nor-nova-1943/tycho.csv
      label: "Tycho-2 stars around the nova"
    - path: findings/code/v347-nor-nova-1943/measure.py
      label: "Downloads the measurements and makes both tables"
  data_inputs: "DASCH Data Release 7 (Harvard plates), APASS calibration; Tycho-2; Gaia DR4 (position)"
credit:
  observed_by: "Harvard College Observatory (plates), digitised by DASCH"
  measured_by: "DASCH pipeline; bright plates compared with Tycho stars by Matt, with an AI agent (Claude)"
  found_by: "Eruption of 1943: Matt, with an AI agent (Claude). Symbiotic nature of the star: earlier authors, see Santander-Garcia et al. (2007)"
data:
  survey: DASCH
  release: "DASCH DR7; Tycho-2; Gaia DR4"
  usage_rules: "Public data. This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. We acknowledge ESA Gaia and DPAC."
known_check:
  date: "2026-12-30"
  sources:
    - "SIMBAD (identifiers, notes and list of 93 papers)"
    - "New Online Database of Symbiotic Variables (page of V347 Nor)"
    - "Santander-Garcia et al. 2007 (arXiv:astro-ph/0701404), read in full text"
    - "reviews of symbiotic novae and symbiotic stars (arXiv:1011.5657, arXiv:2412.20499, arXiv:1407.4526)"
    - "Skydex, by name and position"
    - "S. Premkrishna's list of eruptions on Harvard plates (GitHub)"
    - "web search"
  result: "No report of an eruption in 1943 found. The symbiotic star database leaves the outburst fields empty, and the three reviews do not name the star. Santander-Garcia et al. (2007) infer a nova about 200 years ago from the expansion of the nebula. Of the 93 papers in SIMBAD only that one was read. Not readable: NASA ADS. The AAVSO index (read 2027-01-01) has it as a Mira and symbiotic star, type M+ZAND, with a period of 373 days and no eruption noted in the values it gives. Not checked: old Harvard announcement cards, AAVSO observations."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/v347-nor-nova-1943/plates.csv", "x": "year", "y": ["B"], "err": "error"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Blue brightness (B mag)"
    invert_y: true
    series:
      - label: "Blue brightness (B mag)"
        style: points
        points:
          [[1943.11, 7.1, 0.23], [1943.11, 6.99, 0.15], [1943.121, 6.51, 0.29], [1943.121, 5.75, 0.13], [1943.151, 8.37, 0.41], [1943.152, 8.33, 0.11], [1943.154, 8.46, 0.24], [1943.209, 9.35, 0.25],
           [1943.209, 9.03, 0.22], [1943.245, 9.47, 0.15], [1943.264, 9.73, 0.12], [1943.334, 9.7, 0.34], [1943.34, 10.59, 0.21], [1943.346, 10.49, 0.24], [1943.364, 10.61, 0.1], [1943.4, 11.02, 0.2],
           [1943.401, 10.83, 0.25], [1943.401, 10.63, 0.19], [1943.414, 10.53, 0.3], [1943.414, 10.62, 0.18], [1943.414, 10.89, 0.14], [1943.419, 10.78, 0.1], [1943.428, 10.96, 0.24], [1943.43, 11, 0.28],
           [1943.43, 10.86, 0.16], [1943.432, 11.06, 0.22], [1943.433, 11.06, 0.25], [1943.433, 10.88, 0.26], [1943.438, 10.94, 0.76], [1943.438, 10.66, 0.22], [1943.474, 10.99, 0.15], [1943.474, 10.88, 0.32],
           [1943.477, 11.09, 0.31], [1943.477, 10.95, 0.33], [1943.479, 11.24, 0.16], [1943.485, 11.27, 0.3], [1943.512, 10.95, 0.19], [1943.517, 11.37, 0.17], [1943.518, 10.65, 0.43], [1943.526, 11.3, 0.21],
           [1943.567, 11.43, 0.16], [1943.594, 11.48, 0.18], [1943.6, 11.31, 0.16], [1943.652, 11.56, 0.21], [1943.657, 11.5, 0.12], [1944.118, 12.21, 0.18], [1944.137, 12.3, 0.18], [1944.143, 12.64, 0.12],
           [1944.203, 12.43, 0.16], [1944.216, 12.64, 0.2], [1944.216, 12.54, 0.26], [1944.219, 12.43, 0.31], [1944.26, 12.52, 0.2], [1944.26, 12.31, 0.27], [1944.277, 12.33, 0.22], [1944.279, 12.35, 0.23],
           [1944.32, 12.59, 0.14], [1944.337, 12.53, 0.21], [1944.37, 12.39, 0.27], [1944.373, 12.27, 0.37], [1944.375, 12.71, 0.12], [1944.391, 12.39, 0.3], [1944.41, 12.31, 0.21], [1944.41, 12.59, 0.15],
           [1944.468, 12.84, 0.12], [1944.493, 12.7, 0.17], [1944.525, 12.61, 0.19], [1944.525, 12.74, 0.16], [1944.528, 12.97, 0.12], [1944.539, 12.81, 0.25], [1944.542, 12.51, 0.34], [1944.542, 12.84, 0.18],
           [1944.544, 12.72, 0.15], [1944.547, 12.83, 0.19], [1944.548, 12.74, 0.23], [1944.55, 12.66, 0.14], [1944.569, 12.81, 0.21], [1944.58, 13.05, 0.18], [1944.602, 12.81, 0.19], [1944.602, 12.81, 0.18],
           [1944.616, 12.99, 0.24], [1944.626, 12.78, 0.1], [1944.635, 13.11, 0.16], [1944.645, 12.89, 0.25], [1944.686, 12.99, 0.13], [1944.695, 12.99, 0.14], [1945.101, 13.5, 0.1], [1945.104, 13.63, 0.21],
           [1945.21, 13.66, 0.16], [1945.347, 13.91, 0.17], [1945.366, 14.04, 0.1], [1945.372, 13.99, 0.25], [1945.424, 14.02, 0.1], [1945.453, 14.17, 0.12], [1945.502, 14.1, 0.14], [1945.505, 14.24, 0.12],
           [1945.508, 14.11, 0.16], [1945.522, 14.14, 0.23], [1945.587, 14.58, 0.28], [1945.7, 14.36, 0.21], [1946.311, 14.68, 0.18], [1946.332, 14.34, 0.45], [1946.343, 14.67, 0.19], [1946.401, 14.7, 0.1],
           [1946.554, 14.98, 0.16], [1948.186, 13.57, 0.15], [1948.186, 15.11, 0.12], [1948.353, 15.1, 0.16], [1948.41, 15.31, 0.21], [1948.44, 15.23, 0.14], [1948.481, 15.55, 0.15], [1949.418, 15.59, 0.13]]
---

## Plain-language summary
In February 1943 a new star appeared in the southern constellation Norma, at about the limit of what the naked eye can see, and nobody seems to have noticed. It was a nova: a white dwarf, the small core of a dead star, set off a blast in gas taken from its companion, a swollen red giant. Harvard's telescope in South Africa photographed it from its first day.

## Introduction
V347 Nor is a symbiotic star: a red giant that pulses every 373 days, and a hot white dwarf, inside a small ring of glowing gas. From the growth of the ring, Santander-Garcia et al. (2007) concluded that the white dwarf had a nova eruption about 200 years ago. Nova eruptions in pairs like this one are rarely seen; V407 Cygni in 2010 is the best-known case.

## Methods
We searched the DASCH light curves again for about 45,000 known and suspected erupting stars. This time we also read the entries of the brightest neighbours within 22 arcseconds, because DASCH often files a new star's light under a neighbour's name. Here all of the eruption was filed that way.

DASCH magnitudes stop near 9 for the largest images. For 12 bright plates we therefore compared the size of the nova's image with those of about 30 Tycho stars on the same plate. We looked at the images of the plates around the start.

## Results
| Date (UT) | B | Plates |
|---|---|---|
| 30 January 1943 | not seen, limit 13.9 | 1 |
| 9 February, 00:02 and 01:37 | not seen, limits 11.7 and 12.7 | 2 |
| 10 February, 01:36 | not seen, limit 11.7 | 1 |
| 11 February, 02:15 and 02:27 | 7.1 and 7.0 | 2 |
| 15 February, 00:06 and 01:59 | 6.5 and 5.8 | 2 |
| 26 and 27 February | 8.3 to 8.5 | 3 |
| 19 March | 9.0 | 1 |
| June 1943 | 10.9 | 18 |
| January to June 1944 | 12.4 | 21 |
| April to June 1945 | 14.0 | 5 |
| 1946 | 14.7 | 5 |
| 1948 and 1949 | 15.2 | 7 |

Plates from four small telescopes in the first weeks agree, and the light falls within about 1 arcsecond of V347 Nor.

## Discussion
At 2.9 kpc and with the published dust reddening of 0.43, the nova reached an absolute magnitude of about -7 to -8. Only a nova eruption makes a white dwarf that bright. Ordinary outbursts of symbiotic stars stay far fainter.

If the ring does come from an eruption about 200 years ago, V347 Nor has erupted at least twice. The ring's age should be worked out again with 1943 in mind.

Limits: we know of no spectrum from 1943. The value of 5.8 lies beyond the brightest comparison star on its plate, and 6.5 comes from a small-scale plate, so the peak is uncertain by about half a magnitude and may fall between plates. One plate of 26 February, mf31350, gives 11.7 where two others of that night give 8.3 and 8.4. Its colour response is unusual, and we left it out. From 1946 on, a star of g 16.4 only 6.5 arcseconds away may add to the light. Reports from 1943 may exist in records we could not read.

## Corrections
- 2027-01-01: Checked the AAVSO index (VSX), which was not checked before. It lists the star as type M+ZAND and gives no sign of an eruption in 1943. The result does not change.
