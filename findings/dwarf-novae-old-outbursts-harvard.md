---
id: dwarf-novae-old-outbursts-harvard
name: "Twenty old outbursts of 16 dwarf novae on Harvard plates, 1901 to 1980"
batch_count: 16
short_description: "Harvard plates show 20 forgotten outbursts of 16 small exploding stars, one just 187 parsecs away"
claim: "Harvard plates show 20 outbursts between 1901 and 1980 of 16 stars: 13 known dwarf novae, one suspected one and two new candidates. We found no earlier report of any of them, and all are older than the first outburst we could find on record for the star. SDSS J101421.55+063857.7, 187 pc away and suspected to be a WZ Sge star, has no recorded outburst; it was at B 10.7 on 29 April 1940 and 11.4 a day later. Gaia DR4 6019383509892755456, not listed as a dwarf nova, brightened in June 1941 and August 1942."
claim_type: precovery
kind: outbursts of dwarf novae on archival plates
uat:
  - Dwarf novae
  - WZ Sagittae stars
  - SU Ursae Majoris stars
  - Photographic photometry
moving: false
discoverer: "Matt (@millarm), with an AI agent (Claude)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: findings/assets/dwarf-novae-old-outbursts-harvard/a-j1014-1940-04-02.webp
      label: "SDSS J1014, 1940-04-02, not there"
    - src: findings/assets/dwarf-novae-old-outbursts-harvard/b-j1014-1940-04-29.webp
      label: "SDSS J1014, 1940-04-29, B 10.7"
    - src: findings/assets/dwarf-novae-old-outbursts-harvard/c-ho-del-1946-09-20.webp
      label: "HO Del, 1946-09-20, not there"
    - src: findings/assets/dwarf-novae-old-outbursts-harvard/d-ho-del-1946-09-23.webp
      label: "HO Del, 1946-09-23, B 13.8"
    - src: findings/assets/dwarf-novae-old-outbursts-harvard/e-gaia-6019-1941-06-17.webp
      label: "Gaia 6019..., 1941-06-17, not there"
    - src: findings/assets/dwarf-novae-old-outbursts-harvard/f-gaia-6019-1941-06-22.webp
      label: "Gaia 6019..., 1941-06-22, B 14.9"
  fov_arcsec: 300
  survey: auto
coords:
  ra_deg: 153.58983
  dec_deg: 6.64939
  epoch_mjd: null
identifiers:
  - "SDSS J101421.55+063857.7"
  - "1RXS J203242.4+104937"
  - "ASASSN-20pv"
  - "QZ Ser"
  - "PNV J05580574-0011155"
  - "TCP J21032164+1823342"
  - "TCP J01565167+4230076"
  - "ASASSN-14lk"
  - "ASASSN-22lk"
  - "ASASSN-23gw"
  - "TCP J22194001+0452101"
  - "ASASSN-21hc"
  - "TCP J20034647+1335125"
  - "HO Del"
  - "Gaia DR4 6019383509892755456"
  - "Gaia DR4 5338843914624148224"
summary_rows:
  - label: "stars and outbursts"
    value: "16 stars, 20 outbursts, 80 plates in outburst"
    dim: "every plate inspected by eye; position given above is SDSS J1014+0638"
  - label: "independent cameras"
    value: "16 of the 20 outbursts are on plates of two or more cameras"
    dim: "the other four: two or more plates of one camera"
  - label: "control plates"
    value: "each outburst has at least one plate within 47 days that shows no outburst"
    dim: "listed in plates.csv with its limit"
  - label: "SDSS J1014+0638"
    value: "B 10.7 on 29 April 1940, about absolute B 4.4"
    dim: "distance 187 pc, from its companion star in Gaia DR3"
reproduce:
  command: "python3 findings/code/dwarf-novae-old-outbursts-harvard/verify.py"
  files:
    - path: findings/code/dwarf-novae-old-outbursts-harvard/verify.py
      label: "Recomputes the quoted numbers (standard library)"
    - path: findings/code/dwarf-novae-old-outbursts-harvard/plates.csv
      label: "Every plate used: time, brightness or limit, and state"
    - path: findings/code/dwarf-novae-old-outbursts-harvard/chart.csv
      label: "The six well-covered outbursts in the chart"
    - path: findings/code/dwarf-novae-old-outbursts-harvard/stars.csv
      label: "Positions and the plates chosen for each outburst"
    - path: findings/code/dwarf-novae-old-outbursts-harvard/measure.py
      label: "Downloads the measurements and makes plates.csv"
  data_inputs: "DASCH Data Release 7 (Harvard plates), APASS calibration; Gaia DR3 and DR4"
credit:
  observed_by: "Harvard College Observatory, digitised by DASCH"
  measured_by: "DASCH pipeline; images inspected by an AI agent (Claude) working with Matt"
  found_by: "Old outbursts: Matt, with an AI agent (Claude). The stars themselves: their discoverers, as listed in the AAVSO index; the two Gaia stars: the Gaia DR4 classifier"
data:
  survey: DASCH
  release: "DASCH DR7; Gaia DR3 and DR4"
  usage_rules: "Public data. This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. We acknowledge ESA Gaia and DPAC, and the variable star observations from the AAVSO International Database contributed by observers worldwide."
known_check:
  date: "2026-12-31"
  sources:
    - "AAVSO International Database: observations before 1990 of the 14 stars it lists"
    - "AAVSO index (VSX): remarks, references and position search"
    - "SIMBAD"
    - "Superoutburst surveys by Kato et al. (2009 to 2020) and Kato's review of WZ Sge stars (2015)"
    - "Discovery notices at CBAT and VSNET messages cited by VSX, where they could be opened"
    - "S. Premkrishna's list of eruptions on Harvard plates (GitHub)"
    - "Skydex, by name and position"
    - "web search"
  result: "No earlier report found of any of these outbursts. The AAVSO holds no observation of the 14 stars before 1990. HO Del has outbursts on record from 1963 and 1966 (Hoffmeister 1967). Dropped because already known: V3941 Sgr in 1971 (Capron 1973, JAAVSO 2, 63), PNV J06501960+3002449 (VSX remark) and PNV J19321040-2052505 in 1940 (Premkrishna). Not readable: some VSNET messages. Not checked: NASA ADS, Sonneberg plate archive publications one by one."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/dwarf-novae-old-outbursts-harvard/chart.csv", "x": "days", "y": ["B"], "err": "error", "by": "outburst"}
    mode: "scatter"
    x_label: "Days since first seen"
    y_label: "Blue brightness (B mag)"
    invert_y: true
    series:
      - label: "SDSS J101421.55, 1940"
        style: points
        points:
          [[0, 10.73, 0.1], [0.98, 11.38, 0.21]]
      - label: "1RXS J203242.4, 1947"
        style: points
        points:
          [[0, 12.41, 0.16], [0.69, 12.2, 0.1], [2.02, 12.31, 0.18], [3.04, 12.56, 0.16], [7.04, 13.8, 0.28]]
      - label: "ASASSN-20pv, 1939"
        style: points
        points:
          [[0, 12.23, 0.13], [1.99, 12.42, 0.29], [2.94, 12.47, 0.27], [2.97, 12.87, 0.17], [8, 13.73, 0.1]]
      - label: "PNV J05580574, 1946"
        style: points
        points:
          [[0, 12.34, 0.17], [0.09, 12.33, 0.19], [11.02, 14.28, 0.11], [14.66, 14.49, 0.21]]
      - label: "TCP J01565167, 1950"
        style: points
        points:
          [[0, 12.69, 0.13], [5.07, 15.07, 0.12], [6, 13.09, 0.12]]
      - label: "Gaia DR4 6019383509892755456, 1941"
        style: points
        points:
          [[0, 15.91, 0.1], [0.03, 15.9, 0.13], [0.06, 15.72, 0.13], [0.26, 15.37, 0.13], [0.3, 15.43, 0.16], [1.97, 15.02, 0.1], [2, 15.01, 0.1], [2.03, 15.06, 0.12],
           [2.06, 15.02, 0.1], [2.1, 14.99, 0.12], [2.13, 14.9, 0.16], [2.17, 14.96, 0.16], [2.2, 14.7, 0.11], [2.23, 15.01, 0.1], [2.26, 14.95, 0.11], [2.3, 14.83, 0.14]]
---

## Plain-language summary
A dwarf nova is a pair of stars in which gas piles up around a white dwarf and lights up from time to time. Many do so only once in years or decades, so most were discovered recently. We found 20 much older outbursts of 16 such stars on Harvard's sky photographs. Three of them had no eruption on record at all, and one of those is only 187 parsecs (610 light-years) away.

## Introduction
How often a dwarf nova erupts tells how fast gas flows between the two stars. For rare ones a few years of modern surveys are too short. The Harvard plates cover about a century.

## Methods
We searched the DASCH light curves of about 45,000 known and suspected erupting stars, reading neighbouring catalogue entries too, because DASCH often files a brightened star under a neighbour. We kept an outburst only if at least two plates show a star at the right place and another plate from within 47 days shows no outburst there. We then compared with the AAVSO's records and the literature. B magnitudes are good to about 0.2 to 0.3.

## Results
| Star | Outburst first seen (UT) | Brightest B | Plates |
|---|---|---|---|
| SDSS J1014+0638 | 29 April 1940 | 10.7 | 2 |
| 1RXS J2032+1049 | 4 October 1901 | 12.7 | 2 |
| 1RXS J2032+1049 | 9 September 1947 | 12.2 | 7 |
| ASASSN-20pv | 7 May 1939 | 12.2 | 5 |
| QZ Ser | 2 April 1938 | 12.2 | 4 |
| QZ Ser | 15 May 1947 | 12.4 | 4 |
| PNV J0558-0011 | 16 December 1946 | 12.3 | 5 |
| TCP J2103+1823 | 20 October 1935 | 12.3 | 4 |
| TCP J0156+4230 | 9 December 1904 | 12.4 | 4 |
| TCP J0156+4230 | 2 November 1950 | 12.7 | 4 |
| ASASSN-14lk | 29 August 1938 | 12.9 | 2 |
| ASASSN-22lk | 13 June 1937 | 12.6 | 3 |
| ASASSN-23gw | 29 March 1949 | 12.5 | 3 |
| TCP J2219+0452 | 16 October 1944 | 12.6 | 2 |
| ASASSN-21hc | 8 March 1949 | 12.6 | 2 |
| TCP J2003+1335 | 9 June 1980 | 13.1 | 2 |
| HO Del | 21 September 1946 | 13.8 | 4 |
| Gaia DR4 6019383509892755456 | 20 June 1941 | 14.7 | 16 |
| Gaia DR4 6019383509892755456 | 3 August 1942 | 15.0 | 3 |
| Gaia DR4 5338843914624148224 | 19 March 1952 | 14.6 | 2 |

**SDSS J1014+0638** has the spectrum of a cataclysmic variable, and T. Kato suggested in 2018 that it is a WZ Sge star. The AAVSO has no sighting of it in outburst. In April 1940 two cameras caught it on successive nights. No bright asteroid was near.

**TCP J0156+4230** was bright on 2 November 1950, near B 15.1 on 7 November, and bright again on 8 and 11 November.

**Gaia DR4 6019383509892755456** rose from B 15.8 to 14.9 in two days, and was below 17.2 eight days later. The AAVSO index lists it as an active star. The mark lies within about 1.5 arcseconds of it and not on the red variable 3.4 arcseconds away.

## Discussion
At 187 pc SDSS J1014+0638 reached about absolute magnitude B 4.4, as bright as WZ Sge stars get. The next outburst could be a tenth-magnitude object. The AAVSO index calls ASASSN-21hc a helium dwarf nova, and it erupted in 1949 and 2021.

Limits: Harvard's coverage has gaps, so these dates give no eruption rate, and outbursts between them may be missed. QZ Ser and ASASSN-20pv are known to erupt often (ASASSN-20pv about every 500 days), so their old outbursts are no surprise. The two Gaia stars have no spectrum known to us, and each was seen by one camera only. Three weaker cases were left out: PNV J2042+2712 (1985), ASASSN-15nj (1949) and Gaia DR4 5362131777028219904 (1943).
