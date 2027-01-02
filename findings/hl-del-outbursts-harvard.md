---
id: hl-del-outbursts-harvard
name: "HL Delphini, an eclipsing star in the catalogues, with outbursts in 1926, 1951, 1952 and 1977-78"
short_description: "A star listed as merely dimming flared at least four times on old photographs, to more than 100 times its usual light"
claim: "Harvard plates show HL Del, catalogued as an eclipsing star of magnitude 16 to fainter than 17, several magnitudes brighter in 1926, 1951, 1952 and 1977-78, and probably in 1913. It reached about blue magnitude 10.5 in July 1951, and Palomar plates of 7 July 1951 show that outburst independently. We found no earlier report of any of them; one key 1973 reference was not read. Gaia has automatically classified the star as a cataclysmic variable since 2022 (DR3). These outbursts support that, and make it a candidate with rare, long outbursts."
claim_type: new candidate
kind: variable-star
uat:
  - Cataclysmic variable stars
  - Dwarf novae
  - Photographic photometry
moving: false
discoverer: "Nathan Miller (@studio-n8), with an AI agent (Claude)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: findings/assets/hl-del-outbursts-harvard/a-1926-07-16.webp
      label: "1926-07-16, not seen"
    - src: findings/assets/hl-del-outbursts-harvard/b-1926-08-03.webp
      label: "1926-08-03, magnitude 11.1"
    - src: findings/assets/hl-del-outbursts-harvard/c-1951-06-17.webp
      label: "1951-06-17, magnitude 10.7"
    - src: findings/assets/hl-del-outbursts-harvard/d-1951-09-30.webp
      label: "1951-09-30, not seen"
    - src: findings/assets/hl-del-outbursts-harvard/e-1977-11-01.webp
      label: "1977-11-01, not seen"
    - src: findings/assets/hl-del-outbursts-harvard/f-1977-12-11.webp
      label: "1977-12-11, magnitude 11.5"
  fov_arcsec: 420
  survey: auto
coords:
  ra_deg: 307.341257
  dec_deg: 18.157085
  epoch_mjd: null
identifiers:
  - "HL Del"
  - "S 10064"
  - "Gaia DR3 1815148634945486592"
summary_rows:
  - label: "1926"
    value: "11.1 on 3 August, 12.4 on 17 August"
    dim: "not seen on 16 July (limit 14.4) or 14 September (limit 13.8)"
  - label: "1951"
    value: "10.5 to 11.4 from 8 June to 9 July"
    dim: "14.0 on 26 July; not seen on 30 September (limit 16.3)"
  - label: "1952"
    value: "13.1 on 20 June, 13.7 on 14 July"
    dim: "two telescopes"
  - label: "1977-78"
    value: "11.5 on 11 December 1977, 12.2 to 12.4 from 31 May to 1 July 1978"
    dim: "one outburst or two: no plates between December and May"
  - label: "1913 (probable)"
    value: "12.7 on 15 June, fading to 14.8 on 25 September"
    dim: "two telescopes on 14 September"
  - label: "distance"
    value: "about 1,300 pc"
    dim: "Gaia DR4 parallax 0.757 +/- 0.022 mas, no zero-point correction"
reproduce:
  command: "python3 findings/code/hl-del-outbursts-harvard/measure.py"
  files:
    - path: findings/code/hl-del-outbursts-harvard/plates.csv
      label: "Brightness on 25 plates, and limits of 8 plates that do not show it"
    - path: findings/code/hl-del-outbursts-harvard/measure.py
      label: "Checks every magnitude in the table against the public DASCH service"
  data_inputs: "DASCH Data Release 7 (Harvard plates), APASS calibration; Palomar Observatory Sky Survey plates O276 and E276 (IRSA Finder Chart); ZTF light curve (IRSA); Gaia DR4"
credit:
  observed_by: "Harvard College Observatory (plates), digitised by DASCH; Palomar Observatory Sky Survey"
  measured_by: "DASCH pipeline; readings collected and plate images inspected by an AI agent (Claude)"
  found_by: "Nathan Miller, with an AI agent (Claude). The star was discovered as a variable by C. Hoffmeister (1967). Classification as cataclysmic: Gaia DR3 (2022) and DR4 (ESA, DPAC)"
data:
  survey: DASCH
  release: "DASCH DR7; Gaia DR4; ZTF; POSS-I"
  usage_rules: "Public data. This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. We acknowledge ESA Gaia and DPAC."
known_check:
  date: "2026-12-31"
  sources:
    - "AAVSO Variable Star Index"
    - "General Catalogue of Variable Stars 5.1, with remarks (VizieR)"
    - "SIMBAD"
    - "Hoffmeister 1967, AN 290, 43 (read)"
    - "Skydex, by name and position"
    - "web search"
  result: "Listed in the variable star catalogues only as an eclipsing star, 16.0 to fainter than 17, with no outburst noted. Gaia DR3 (2022) had already classified it automatically as a cataclysmic variable. Not read: Gessner & Meinunger 1973 (Veroeffentlichungen der Sternwarte in Sonneberg 7, no. 6), the catalogue's main source for this star. The list of papers citing it could not be opened."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/hl-del-outbursts-harvard/plates.csv", "x": "year", "y": ["magnitude", "fainter_than"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Blue brightness (magnitude)"
    invert_y: true
    series:
      - label: "Measured on a plate"
        style: points
        points:
          [[1913.45, 12.7], [1913.7, 13.2], [1913.7, 13], [1913.73, 14], [1913.73, 14.8], [1926.59, 11.1], [1926.62, 12.4], [1951.43, 11.4],
           [1951.46, 10.7], [1951.48, 11], [1951.5, 10.5], [1951.5, 10.8], [1951.5, 11], [1951.51, 11.4], [1951.52, 11.4], [1951.54, 12.3],
           [1951.56, 14], [1952.47, 13.1], [1952.53, 13.7], [1977.94, 11.5], [1978.41, 12.2], [1978.42, 12.2], [1978.5, 12.3], [1978.5, 12.4],
           [1978.67, 13.6]]
      - label: "Not seen, fainter than this"
        style: points
        points:
          [[1926.52, 14.9], [1926.54, 14.4], [1926.7, 13.8], [1951.58, 15.1], [1951.74, 16.3], [1977.83, 14.6], [1978.73, 13.7], [1978.75, 14.2]]
---

## Plain-language summary
HL Delphini is listed as a star that sometimes dims, but photographs taken at Harvard over the past century show it flaring in at least four separate years, from about 15 times to more than 100 times its usual brightness. It is probably a pair of stars in which gas falling from one onto the other flares up from time to time.

## Introduction
Hoffmeister (1967) found HL Del on plates as a variable of magnitude 16 to 17 and called it an Algol star, from two minima. Gaia has automatically classified it as a cataclysmic variable since DR3 (2022), so we looked for outbursts on a century of photographs.

## Methods
We searched DASCH DR7 light curves of stars that Gaia DR4 classifies as cataclysmic. Many readings of HL Del are filed under neighbouring catalogue stars, so we gathered every reading near its position and looked at the plate image for each one quoted, lining the images up on a brighter star 105 arcseconds away. As a control, 58 of the 60 stars of our comparison sample within 10 arcminutes showed no repeated brightening in summer 1951; the other two are HL Del's nearest neighbours, and their bright readings are HL Del's own light.

## Results
| Outburst | Plates | Magnitude (blue, approximate) |
|---|---|---|
| 1926 | 2 | 11.1, then 12.4 two weeks later |
| 1951 | 10 | 10.5 to 11.4 for a month, then 14.0 on 26 July |
| 1952 | 2 | 13.1 and 13.7 |
| 1977-78 | 6 | 11.5 in December, 12.2 to 12.4 in May to July, 13.6 in September |
| 1913 (probable) | 5 | 12.7 fading to 14.8 |

Both Palomar plates of 7 July 1951 show the star bright, and Palomar plates of 1990 show it faint. ZTF shows no outburst from 2018 to 2026, only flickering between magnitudes 15.1 and 16.7.

## Discussion
Outbursts of weeks to months, years apart, resemble those of V630 Cas (orbit 2.56 days) and the smaller outbursts of V1017 Sgr, but this is a comparison, not a classification. The magnitudes come from an automatic pipeline, several carry its quality warnings, and the 1926 and 1977-78 outbursts each rest on one telescope series.

The 1973 paper that the General Catalogue relies on for this star was not read, so an earlier report there cannot be ruled out. The catalogue entry based on it mentions no outburst, although the same paper is its source for HO Del, which it lists as an outbursting star. A spectrum, and an orbital period, would show what kind of star this is.

## Corrections
- 2027-01-01: Gaia had already classified the star as a cataclysmic variable in DR3 (2022), which this page did not say.
