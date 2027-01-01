---
id: cra-recurrent-nova-1905-1948
name: "A nova in Corona Australis that erupted in 1905 and in 1948"
short_description: "One faint blue star flared to magnitude 9 in 1905 and again in 1948: a possible new recurrent nova"
claim: "Harvard plates show that the star Gaia DR4 4035419673531494272 in Corona Australis (G 19.0) had two eruptions, which makes it a candidate recurrent nova (no spectrum known). It is absent on 30 March 1905, at B 9.4 on 3 April 1905 on two plates two hours apart, at 11.4 five days later and 12.4 ten days later, and absent again on 3 May. It is absent on 16 October 1947, at B 9.2 on 9 February 1948, and still between about B 12.7 and 14.8 from April to September 1948. Both eruptions fall within about 1.5 arcseconds of the same place. We found no earlier report of either."
claim_type: new candidate
kind: nova
uat:
  - Recurrent novae
  - Classical novae
  - Cataclysmic variable stars
  - Photographic photometry
moving: false
discoverer: "Matt (@millarm), with an AI agent (Claude)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: findings/assets/cra-recurrent-nova-1905-1948/a-1905-03-30.webp
      label: "1905-03-30, not there"
    - src: findings/assets/cra-recurrent-nova-1905-1948/b-1905-04-03.webp
      label: "1905-04-03, B 9.4"
    - src: findings/assets/cra-recurrent-nova-1905-1948/c-1905-04-13.webp
      label: "1905-04-13, B 12.4"
    - src: findings/assets/cra-recurrent-nova-1905-1948/d-1947-10-16.webp
      label: "1947-10-16, not there"
    - src: findings/assets/cra-recurrent-nova-1905-1948/e-1948-02-09.webp
      label: "1948-02-09, B 9.2"
    - src: findings/assets/cra-recurrent-nova-1905-1948/f-1948-04-03.webp
      label: "1948-04-03, B 12.8"
  fov_arcsec: 900
  survey: auto
coords:
  ra_deg: 270.886085
  dec_deg: -40.324252
  epoch_mjd: null
identifiers:
  - "Gaia DR4 4035419673531494272"
summary_rows:
  - label: "first eruption"
    value: "B 9.4 on 3 April 1905, 11.4 on 8 April, 12.4 on 13 April"
    dim: "5 plates; not seen 30 March (limit 13.4) or 3 May (limit 13.5)"
  - label: "second eruption"
    value: "B 9.2 on 9 February 1948, 12.8 on 3 April, about 14.3 from May to September"
    dim: "one plate at the bright stage, 24 later ones; not seen 16 October 1947 (limit 16.6)"
  - label: "position"
    value: "both eruptions within about 1.5 arcseconds of the Gaia star"
    dim: "1905: 0.4 arcsec west, 0.4 north (2 plates); 1948: 1.2 west, 0.7 north (12 plates)"
  - label: "star today"
    value: "G 19.0, the bluest star in its surroundings"
    dim: "DECaPS colour image; Gaia DR4 gives a probability of 0.61 for a cataclysmic variable"
  - label: "distance"
    value: "more than about 4.6 kpc"
    dim: "from the Gaia DR4 parallax, 0.035 +/- 0.091 mas, at two sigma"
reproduce:
  command: "python3 findings/code/cra-recurrent-nova-1905-1948/verify.py"
  files:
    - path: findings/code/cra-recurrent-nova-1905-1948/verify.py
      label: "Recomputes the quoted numbers (standard library)"
    - path: findings/code/cra-recurrent-nova-1905-1948/plates.csv
      label: "Brightness on 30 plates, and 6 plates that do not show the star"
    - path: findings/code/cra-recurrent-nova-1905-1948/comparison_stars.csv
      label: "Image sizes of the Tycho stars and the nova on the 3 brightest plates"
    - path: findings/code/cra-recurrent-nova-1905-1948/tycho.csv
      label: "Tycho-2 stars around the place"
    - path: findings/code/cra-recurrent-nova-1905-1948/measure.py
      label: "Downloads the measurements and makes both tables"
  data_inputs: "DASCH Data Release 7 (Harvard plates), APASS calibration; Tycho-2; Gaia DR4"
credit:
  observed_by: "Harvard College Observatory (plates), digitised by DASCH"
  measured_by: "DASCH pipeline; the brightest plates compared with Tycho stars by Matt, with an AI agent (Claude)"
  found_by: "Matt, with an AI agent (Claude)"
data:
  survey: DASCH
  release: "DASCH DR7; Tycho-2; Gaia DR4; DECaPS DR2"
  usage_rules: "Public data. This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. We acknowledge ESA Gaia and DPAC."
known_check:
  date: "2026-12-30"
  sources:
    - "SIMBAD, by position (20 arcminutes)"
    - "Bill Gray's list of galactic novae"
    - "Schaefer 2010, photometric histories of the ten known galactic recurrent novae (arXiv:0912.4426)"
    - "paper on AT 2026lck, the eleventh known (arXiv:2612.13832)"
    - "Skydex, by name and position"
    - "S. Premkrishna's list of eruptions on Harvard plates (GitHub)"
    - "web search"
  result: "No nova or eruption is recorded at this place. The known recurrent nova V394 CrA (1949 and 1987) lies in the same constellation, more than 1 degree away, and is a different star. Not readable: NASA ADS. The AAVSO index (read 2027-01-01) has nothing within 20 arcseconds. Not checked: old Harvard announcement cards, AAVSO observations."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/cra-recurrent-nova-1905-1948/plates.csv", "x": "year", "y": ["B"], "err": "error"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Blue brightness (B mag)"
    invert_y: true
    series:
      - label: "Blue brightness (B mag)"
        style: points
        points:
          [[1905.25, 9.39, 0.15], [1905.25, 9.48, 0.14], [1905.27, 11.4, 0.1], [1905.27, 11.45, 0.13], [1905.28, 12.41, 0.16], [1948.1, 9.19, 0.2], [1948.25, 12.66, 0.15], [1948.25, 12.97, 0.29],
           [1948.26, 13.53, 0.16], [1948.26, 14.14, 0.1], [1948.34, 14.32, 0.28], [1948.36, 14.3, 0.7], [1948.42, 14.4, 0.35], [1948.42, 14.18, 0.15], [1948.42, 14.07, 0.18], [1948.42, 14.45, 0.2],
           [1948.42, 14.44, 0.22], [1948.42, 13.71, 0.26], [1948.44, 14.25, 0.24], [1948.45, 14.03, 0.25], [1948.57, 14.26, 0.34], [1948.57, 14.76, 0.14], [1948.59, 14.06, 0.19], [1948.59, 14.02, 0.32],
           [1948.59, 13.86, 0.23], [1948.67, 14.6, 0.29], [1949.4, 15.07, 0.15], [1949.47, 15.58, 0.2], [1949.48, 14.14, 0.32], [1949.57, 14.97, 0.43]]
---

## Plain-language summary
A recurrent nova is a white dwarf, the small core of a dead star, that blows up more than once in a human lifetime. Only eleven are known in our galaxy. Old Harvard photographs show a faint star in Corona Australis blazing nearly 10,000 times brighter in April 1905 and again in February 1948. If a spectrum confirms it, it would be the twelfth.

## Introduction
The ten recurrent novae listed by Schaefer (2010) and AT 2026lck, reported this month, are the known ones in the Milky Way. Several earlier eruptions of these stars were found on old plates, often on one or two plates only, because such novae fade within days.

## Methods
We searched the DASCH light curves of about 45,000 known and suspected erupting stars. We also read the entries of the brightest neighbours within 22 arcseconds, because DASCH often files a new star's light under a neighbour's name. That happened here in both eruptions.

DASCH magnitudes stop near 9 for the largest images. For the three brightest plates we therefore compared the size of the image with those of about 50 Tycho stars on the same plate. We looked at the images of all plates near the two eruptions, next to plates of the same telescopes from other years. For the position we removed the local shift of catalogue stars around the place on each plate.

## Results
| Date (UT) | B | Plates |
|---|---|---|
| 29 and 30 March 1905 | not seen, limits 13.2 and 13.4 | 2 |
| 3 April 1905, 06:57 and 09:02 | 9.4 and 9.5 | 2 |
| 8 April 1905 | 11.4 | 2 |
| 13 April 1905 | 12.4 | 1 |
| 3 and 14 May 1905 | not seen, limits 13.5 and 13.6 | 2 |
| 16 October 1947 | not seen, limit 16.6 | 1 |
| 9 February 1948 | 9.2 | 1 |
| 20 February 1948 | no clear star, limit 12.7 | 1 |
| 3 April 1948 | 12.8 | 2 |
| 7 April 1948 | 14.1 | 1 |
| May and June 1948 | 14.3 | 10 |
| July to September 1948 | 14.2 | 6 |
| May to July 1949 | 15.0 | 4 |

Both eruptions fall on the same star within the errors. On the DECaPS colour image that star is clearly bluer than those around it, as expected for a white dwarf that draws gas from a companion.

## Discussion
At more than about 4.6 kpc, the star reached an absolute magnitude brighter than about -4. A dwarf nova outburst peaks near +4, so it is ruled out. Two nova eruptions 43 years apart are the simplest reading. In 1905 it lost two magnitudes in five days, which is typical of recurrent novae. More eruptions may have been missed, since the star was bright for only days each time.

Limits: we know of no spectrum. The bright stage of 1948 is on one plate, supported by the star's presence on 24 later plates. The fall from 12.8 to 14.1 between 3 and 7 April 1948 is steep for so late a stage, and may mean that the star brightened again in March. An X-ray nova, with a black hole or neutron star in place of the white dwarf, would be unusually bright at this distance but is not excluded. The values of 1949 may contain light of faint neighbours. A fainter Gaia star (G 20.2) lies only 0.8 arcseconds away, so the plates alone cannot tell the two apart; colour favours the brighter one.

## Corrections
- 2027-01-01: Checked the AAVSO index (VSX), which was not checked before. It has nothing within 20 arcseconds of this star. The result does not change.
