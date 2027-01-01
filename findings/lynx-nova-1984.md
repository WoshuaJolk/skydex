---
id: lynx-nova-1984
name: "A nova in Lynx in November 1984 that went unrecognised"
short_description: "A star in Lynx flared to magnitude 8.6 in November 1984 and faded for months: a missed nova (candidate)"
claim: "Harvard plates show that the known cataclysmic variable SDSS J074716.81+424849.0 in Lynx had what appears to be a nova eruption in November 1984 (candidate, no spectrum from that time known). It is absent on two plates of 20 November 1984 (limits B 15.3 and 15.5), at B 8.6 on two plates of 25 November and at B 9.0 on 27 November. It fell to B 11.0 by 18 December, 12.6 in February 1985 and 13.4 in April 1985, on 19 plates in all. The AAVSO index already lists a maximum of 10.8 on 18 December 1984, under a dwarf nova type; we found no report of the brighter weeks before that, or of a nova."
claim_type: new candidate
kind: nova
uat:
  - Classical novae
  - Cataclysmic variable stars
  - Nova-like variable stars
  - Photographic photometry
moving: false
discoverer: "Matt (@millarm), with an AI agent (Claude)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: findings/assets/lynx-nova-1984/a-1984-11-20.webp
      label: "1984-11-20, not there"
    - src: findings/assets/lynx-nova-1984/b-1984-11-25.webp
      label: "1984-11-25, B 8.6"
    - src: findings/assets/lynx-nova-1984/c-1984-12-18.webp
      label: "1984-12-18, B 11.0"
    - src: findings/assets/lynx-nova-1984/d-1985-02-11.webp
      label: "1985-02-11, B 12.5"
    - src: findings/assets/lynx-nova-1984/e-1985-04-10.webp
      label: "1985-04-10, B 13.5"
  fov_arcsec: 780
  survey: auto
coords:
  ra_deg: 116.819997
  dec_deg: 42.813620
  epoch_mjd: null
identifiers:
  - "SDSS J074716.81+424849.0"
  - "ATO J116.8200+42.8136"
  - "Gaia DR4 924287789712940800"
summary_rows:
  - label: "start"
    value: "between 20 November 1984, 09:28 UT and 25 November 1984, 08:47 UT"
    dim: "two plates of 20 November reach B 15.3 and 15.5 and do not show it"
  - label: "brightest measured"
    value: "B 8.6 on 25 November 1984"
    dim: "two plates; the true peak may have come earlier and been brighter"
  - label: "fade"
    value: "B 9.0 on 27 November, 11.0 on 18 December, 11.8 in January, 12.6 in February, 13.4 in April 1985"
    dim: "19 plates; on average 2 magnitudes in the first 19 days"
  - label: "position"
    value: "within about 1.5 arcseconds of the SDSS star"
    dim: "0.7 arcsec west, 0.5 north, mean of 10 plates"
  - label: "star today"
    value: "G 17.2, blue, a novalike variable with strong ionized helium"
    dim: "Szkody et al. (2002)"
  - label: "distance"
    value: "more than about 8.8 kpc"
    dim: "from the Gaia DR4 parallax, 0.009 +/- 0.053 mas, at two sigma"
reproduce:
  command: "python3 findings/code/lynx-nova-1984/verify.py"
  files:
    - path: findings/code/lynx-nova-1984/verify.py
      label: "Recomputes the quoted numbers (standard library)"
    - path: findings/code/lynx-nova-1984/plates.csv
      label: "Brightness on 19 plates, and 5 plates that do not show the nova"
    - path: findings/code/lynx-nova-1984/comparison_stars.csv
      label: "Image sizes of the Tycho stars and the nova on the 5 brightest plates"
    - path: findings/code/lynx-nova-1984/tycho.csv
      label: "Tycho-2 stars around the nova"
    - path: findings/code/lynx-nova-1984/measure.py
      label: "Downloads the measurements and makes both tables"
  data_inputs: "DASCH Data Release 7 (Harvard plates), APASS calibration; Tycho-2; Gaia DR4"
credit:
  observed_by: "Harvard College Observatory (plates of the Damon patrol cameras), digitised by DASCH"
  measured_by: "DASCH pipeline; bright plates compared with Tycho stars by Matt, with an AI agent (Claude)"
  found_by: "Eruption of 1984: Matt, with an AI agent (Claude). The star as a cataclysmic variable: Szkody et al. (2002)"
data:
  survey: DASCH
  release: "DASCH DR7; Tycho-2; Gaia DR4"
  usage_rules: "Public data. This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. We acknowledge ESA Gaia and DPAC."
known_check:
  date: "2026-12-30"
  sources:
    - "AAVSO index (VSX), entry 132307 (added 2027-01-01)"
    - "SIMBAD (identifiers, and list of 10 papers)"
    - "Bill Gray's list of galactic novae (four novae of 1984, none in Lynx)"
    - "Szkody et al. 2002 (arXiv:astro-ph/0110291), table and section on this group of stars"
    - "2025 study of stunted outbursts in novalike variables (ApJS 277, 29), tables only"
    - "Skydex, by name and position"
    - "S. Premkrishna's list of eruptions on Harvard plates (GitHub)"
    - "IAU Circulars 4017 to 4028 and 4033 (10 December 1984 to 7 February 1985)"
    - "web search"
  result: "The AAVSO index lists the outburst, with a maximum of 10.8 (photographic) at JD 2446052.81, 18 December 1984, and type UG/IBWD. We missed this at first. No report of a nova in Lynx in 1984 found. The 2025 study lists the star as a novalike variable and gives it no nova year, though it does so for other stars. Not readable: NASA ADS. Not checked: the other IAU Circulars of 1984 and 1985, AAVSO observations, eight of the ten papers in SIMBAD."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/lynx-nova-1984/plates.csv", "x": "year", "y": ["B"], "err": "error"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Blue brightness (B mag)"
    invert_y: true
    series:
      - label: "Blue brightness (B mag)"
        style: points
        points:
          [[1984.899, 8.58, 0.11], [1984.899, 8.67, 0.14], [1984.904, 9, 0.18], [1984.962, 11.01, 0.16], [1984.975, 11.43, 0.17], [1985.035, 11.74, 0.15], [1985.041, 11.7, 0.18], [1985.055, 12.11, 0.19],
           [1985.055, 11.89, 0.11], [1985.112, 12.52, 0.12], [1985.113, 12.58, 0.19], [1985.128, 12.61, 0.13], [1985.188, 12.77, 0.12], [1985.199, 13.1, 0.2], [1985.213, 12.97, 0.15], [1985.219, 13.54, 0.18],
           [1985.271, 13.46, 0.27], [1985.29, 13.37, 0.22], [1985.293, 13.32, 0.17]]
---

## Plain-language summary
In late November 1984 a star in the constellation Lynx became about 2,500 times brighter than usual within five days. It was in easy reach of binoculars, and it seems that nobody recognised it as a nova. It then faded slowly, as novae do. A nova is a blast on a white dwarf, the small core of a dead star, that has gathered gas from a companion. An automatic sky patrol at Harvard photographed it 19 times.

## Introduction
SDSS J0747+4248 has been known since 2002 as a novalike variable: a white dwarf that takes gas from a companion at a high, steady rate. Astronomers have long suspected that many such stars are old novae. Few have an eruption on record.

## Methods
We searched the DASCH light curves of about 45,000 known and suspected erupting stars. We also read the entries of the brightest neighbours within 22 arcseconds, because DASCH often files a new star's light under a neighbour's name.

DASCH magnitudes become unreliable for the largest images. For the five brightest plates we therefore compared the size of the nova's image with those of about 35 Tycho stars on the same plate. We looked at the images of the plates before, during and after the eruption.

## Results
| Date (UT) | B | Plates |
|---|---|---|
| 25 October and 1 November 1984 | not seen, limits 15.0 and 15.2 | 2 |
| 20 November, 08:06 and 09:28 | not seen, limits 15.3 and 15.5 | 2 |
| 25 November, 08:47 and 09:29 | 8.6 and 8.7 | 2 |
| 27 November | 9.0 | 1 |
| 18 December | 11.0 | 1 |
| 23 December | 11.4 | 1 |
| January 1985 | 11.8 | 4 |
| February 1985 | 12.6 | 3 |
| March 1985 | 13.0 | 4 |
| April 1985 | 13.4 | 3 |
| 17 October 1985 | no clear star, limit 15.2 | 1 |

The light falls on the blue SDSS star and not on the red star 12 arcseconds away.

## Discussion
The star rose by more than 6.8 magnitudes in at most five days, then faded smoothly for five months. At more than 8.8 kpc it reached an absolute magnitude brighter than about -6. Dwarf nova outbursts peak near +4 and last days to weeks. Only a nova eruption fits all of this.

The AAVSO index (VSX) has the same outburst with a maximum of 10.8 on 18 December 1984, and classes the star as a dwarf nova of a kind made of two white dwarfs (UG/IBWD). On that date we measure B 11.0, when the star had already faded by more than 2 magnitudes from its level of 25 November. The index does not show the brighter plates of November.

The star would then lie more than 4 kpc above the plane of the Milky Way, which is rare for a nova. As a novalike variable with a nova eruption only 42 years ago, it can show how such a system behaves in the decades after the blast. A search for a faint shell of gas around it would be a good test.

Limits: we know of no spectrum from 1984. The star was already fading when first seen, so the true peak was at least as bright as B 8.6. All plates come from one set of small patrol cameras. The distance rests on a parallax too small to measure, so only a lower limit is given. Reports from 1984 may exist in records we could not read.

## Corrections
- 2027-01-01: This entry said that no earlier report was found. That was wrong: the AAVSO index (VSX, entry 132307) already listed this outburst, with a maximum of 10.8 on 18 December 1984 and type UG/IBWD. Owen Colegrove (@emrgnt-cmplxty) pointed this out in the follow-up "vsx-later-plate". Title, claim, summary, discussion and the list of checks are changed to match. The measurements are unchanged. The follow-up also reports hydrogen lines in Sloan spectra, which would not fit the UG/IBWD type; we have not checked those spectra ourselves.
