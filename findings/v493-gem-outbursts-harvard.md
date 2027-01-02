---
id: v493-gem-outbursts-harvard
name: "V493 Gem, a helium binary (AM CVn star), in outburst on Harvard plates in 1948, 1979 and 1987, with less certain outbursts back to 1886"
short_description: "A rare pair of stars trading helium flared in 1948, 1979 and 1987, and probably at other times since 1927"
claim: "Harvard plates show the known helium binary V493 Gem (ASASSN-14mv), normally about magnitude 18, in outburst on 13 February 1948, 1 March 1979 and 19-20 February 1987, on two plates each time, at blue magnitudes of about 11.9 to 13.4. Outbursts on 19 December 1927, 16 January 1931, 21 November and 14 December 1947, 30 November 1948, 29 December 1978 and 12 April 1983 are likely, on one plate each, as is a fainter one on 5 March 1942, on two plates. Outbursts on 9 February 1886 and 19 March 1920 are possible, on one plate each. We found no earlier report of any of them in the sources listed."
claim_type: precovery
kind: variable-star
uat:
  - AM Canum Venaticorum stars
  - Cataclysmic variable stars
  - Photographic photometry
moving: false
discoverer: "Nathan Miller (@studio-n8), with an AI agent (Claude)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: findings/assets/v493-gem-outbursts-harvard/a-1886-02-09.webp
      label: "1886-02-09, bright (possible)"
    - src: findings/assets/v493-gem-outbursts-harvard/b-1947-11-21.webp
      label: "1947-11-21, magnitude 13.1 (likely)"
    - src: findings/assets/v493-gem-outbursts-harvard/c-1948-02-13.webp
      label: "1948-02-13, magnitude 12.8"
    - src: findings/assets/v493-gem-outbursts-harvard/d-1948-02-15.webp
      label: "1948-02-15, faded to about 16.4"
    - src: findings/assets/v493-gem-outbursts-harvard/e-1979-03-01.webp
      label: "1979-03-01, magnitude 12.8"
    - src: findings/assets/v493-gem-outbursts-harvard/f-1987-02-19.webp
      label: "1987-02-19, magnitude 11.9"
  fov_arcsec: 420
  survey: auto
coords:
  ra_deg: 108.363596
  dec_deg: 20.931275
  epoch_mjd: null
identifiers:
  - "V493 Gem"
  - "ASASSN-14mv"
  - "Gaia DR3 3367007627080317824"
  - "Gaia20dyy"
  - "AT 2020sak"
summary_rows:
  - label: "1938 (known)"
    value: "12.5 and 12.6 on 20 March, about 11.6 (the bright end of our scale) on 23 March"
    dim: "three plates; the published Heidelberg plates are of 24 and 25 March"
  - label: "1948"
    value: "13.3 and 12.8 on 13 February"
    dim: "two plates; about 16.1 on 9 February and 16.4 on 15 February"
  - label: "1979"
    value: "13.4 and 12.8 on 1 March"
    dim: "two plates; not seen on 18 February (depth 13.4) or 22 March (depth 14.1)"
  - label: "1987"
    value: "11.9 on 19 February, 12.2 on 20 February"
    dim: "two plates; not seen on 24 February (depth 13.4)"
  - label: "likely, one plate each"
    value: "1927 (13.2), 1931 (12.7), November 1947 (13.1), December 1947 (13.0), November 1948 (12.5), 1978 (about 11.6, the bright end of our scale), 1983 (12.0)"
  - label: "likely, but faint"
    value: "1942 (14.2 and 13.6 on 5 March)"
    dim: "two plates, one just inside our brightness cut"
  - label: "possible"
    value: "1886 (DASCH gives 11.3 on 9 February), 1920 (DASCH gives 11.6 on 19 March)"
    dim: "one plate each, judged by eye"
  - label: "distance"
    value: "about 250 pc"
    dim: "Gaia DR3 parallax 4.06 +/- 0.10 mas, no zero-point correction"
reproduce:
  command: "python3 findings/code/v493-gem-outbursts-harvard/measure.py"
  files:
    - path: findings/code/v493-gem-outbursts-harvard/plates.csv
      label: "46 plates: 20 with the star bright, 5 with it faint, and 21 that do not show it"
    - path: findings/code/v493-gem-outbursts-harvard/measure.py
      label: "Fetches each of those plate images from the public DASCH service and measures the star again"
    - path: findings/code/v493-gem-outbursts-harvard/stars.csv
      label: "Blue magnitudes of the surrounding APASS stars, used as the scale"
    - path: findings/code/v493-gem-outbursts-harvard/search.csv
      label: "The star's reading on all 1,052 usable plates"
    - path: findings/code/v493-gem-outbursts-harvard/controls.csv
      label: "The 58 test places, with every false bright reading"
  data_inputs: "DASCH Data Release 7 plate images (Harvard plates); APASS DR9 (VizieR II/336); Gaia DR3 astrometry; SkyBoT (IMCCE) and JPL Horizons asteroid positions"
credit:
  observed_by: "Harvard College Observatory (plates), digitised by DASCH"
  measured_by: "An AI agent (Claude), from the DASCH plate images"
  found_by: "Nathan Miller, with an AI agent (Claude). ASAS-SN discovered the star's 2014 outburst. Denisenko et al. (ATel 6857, 2014) reported those of 1938, 1991 and 2011, and Gaia Science Alerts that of 2020."
data:
  survey: DASCH
  release: "DASCH DR7; APASS DR9; Gaia DR3"
  usage_rules: "Public data. This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. We acknowledge ESA Gaia, DPAC and the Photometric Science Alerts Team, the AAVSO Photometric All-Sky Survey (APASS), the AAVSO Variable Star Index, IMCCE's SkyBoT service and JPL Horizons."
known_check:
  date: "2027-01-01"
  sources:
    - "Astronomer's Telegram 6857 (Denisenko et al. 2014)"
    - "Green et al. 2020 (arXiv 2005.12616)"
    - "AAVSO Variable Star Index, with its remarks"
    - "Gaia Science Alerts (Gaia20dyy)"
    - "Skydex, by name and position"
    - "four public GitHub lists of finds on Harvard plates"
    - "web search"
  result: "A known AM CVn star (type UG/IBWD, maximum 11.7). Outbursts found in these sources: March 1938, March 1991, January 2011, December 2014 and August 2020. None mentions 1886, 1920, 1927, 1931, 1942, 1947-48, 1978-79, 1983 or 1987. The VSNET mailing list and AAVSO's observations were not searched, and papers behind logins were not read."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/v493-gem-outbursts-harvard/plates.csv", "x": "year", "y": ["magnitude", "fainter_than"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Blue brightness (magnitude)"
    invert_y: true
    series:
      - label: "Measured on a plate"
        style: points
        points:
          [[1927.96, 13.19], [1931.04, 12.71], [1938.21, 12.5], [1938.21, 12.62], [1938.22, 11.55], [1942.17, 14.22], [1942.17, 13.61], [1947.89, 13.05],
           [1947.94, 15.32], [1947.95, 13.02], [1948.03, 15.8], [1948.04, 15.75], [1948.11, 16.14], [1948.12, 13.28], [1948.12, 12.77], [1948.12, 16.35],
           [1948.91, 12.47], [1978.99, 11.55], [1979.16, 13.42], [1979.16, 12.82], [1983.28, 11.98], [1987.13, 11.89], [1987.14, 12.22]]
      - label: "Not seen, approximate depth of the plate"
        style: points
        points:
          [[1928.04, 16.4], [1930.89, 13.8], [1930.96, 12.9], [1931.19, 15.1], [1938.14, 14.9], [1938.18, 13.2], [1938.31, 13.1], [1942.04, 15.1],
           [1947.81, 17], [1947.87, 17], [1948.2, 15.8], [1948.92, 13.8], [1949.06, 13.8], [1978.91, 13.4], [1979.1, 13.1], [1979.13, 13.4],
           [1979.22, 14.1], [1983.25, 14.1], [1987.06, 12.9], [1987.15, 13.4], [1987.22, 13.4]]
---

## Plain-language summary
V493 Gem is a rare pair of stars, about 800 light years away, in which helium flows onto a white dwarf from a small companion. Every so often the gas flares up. Flares were known from 1938, 1991, 2011, 2014 and 2020. Old photographs taken at Harvard show three more, in 1948, 1979 and 1987, when the star became, at its brightest, roughly a hundred times brighter than usual or more. They probably show others, the earliest in 1927, and perhaps one each in 1886 and 1920.

## Introduction
ASAS-SN discovered V493 Gem (ASASSN-14mv) in outburst in December 2014. It is an AM CVn star: a white dwarf taking helium from a small companion, with a superhump period of about 41 minutes (Green et al. 2020). Denisenko et al. (2014) found earlier outbursts in 1938, 1991 and 2011, and called 1938 "probably the oldest". We looked for others on a century of Harvard plates.

## Methods
DASCH's automatic readings miss this star on several of the sharpest plates, so we measured the images directly. We fetched 1,622 plate images from DASCH DR7. On 1,052 of them at least five comparison stars could be measured. We compared the star's darkness with that of isolated APASS stars around it, in blue light. On the plates that show the star, the comparison stars scatter by 0.04 to 0.23 magnitudes. That does not include errors from blending or from the star's colour. The brightest comparison star, of magnitude 11.55, is the bright end of our scale.

One rule applied to every plate. The star counts as bright if it stands five times above the noise, its darkest point lies within about 6 arcseconds of its place, and it is of magnitude 14.3 or brighter and not at the faint end of that plate's scale. Eighteen plates pass.

We put 58 test places through the same rule on the same plates. Forty were empty sky and gave 5 false readings in all. Eighteen lay 47 arcseconds from a star of about magnitude 13, as V493 Gem does, and gave 3. So about 0.14 false readings are expected at one place in the whole search, and no place had two within two years. We call an outburst clear when two plates on the same or the next date pass the rule, and likely when one does. We call 5 March 1942 only likely, because one of its two readings is just inside our brightness cut. We call 1886 and 1920 possible, because those plates could not be measured with our rule.

## Results
| Outburst | Bright plates | Blue magnitude (approximate) |
|---|---|---|
| 9 February 1886 (possible) | 1 | 11.3 (DASCH) |
| 19 March 1920 (possible) | 1 | 11.6 (DASCH) |
| 19 December 1927 (likely) | 1 | 13.2 |
| 16 January 1931 (likely) | 1 | 12.7 |
| 20-23 March 1938 (known) | 3 | 12.5, 12.6, then about 11.6, the bright end of our scale |
| 5 March 1942 (likely, faint) | 2 | 14.2 and 13.6 |
| 21 November 1947 (likely) | 1 | 13.1 |
| 14 December 1947 (likely) | 1 | 13.0 |
| 13 February 1948 | 2 | 13.3 and 12.8 |
| 30 November 1948 (likely) | 1 | 12.5 |
| 29 December 1978 (likely) | 1 | about 11.6, the bright end of our scale |
| 1 March 1979 | 2 | 13.4 and 12.8 |
| 12 April 1983 (likely) | 1 | 12.0 |
| 19-20 February 1987 | 2 | 11.9, then 12.2 |

In the winter of 1947-48, five deep plates show a faint star at the right place: about 15.3 on 9 December, 15.8 on 11 and 15 January, 16.1 on 9 February and 16.4 on 15 February. Equally deep plates of 24 October and 14 November 1947 do not show it.

## Discussion
After the 2014 outburst, ten rebrightenings followed (Green et al. 2020). The repeated bright readings of 1947-48, with a fainter glow between them, recall that behaviour. The plates are too few to prove it.

The image on the 1886 plate looks like those of nearby stars of magnitude 11.5, with the same smeared shape. The image on the 1920 plate is stretched the same way as that of a neighbouring star of magnitude 11.5.

Stars of magnitude 13.4 and 16.2 stand 47 and 14 arcseconds away, and fainter ones are closer. The second may add light to the faint readings. Plate depths are approximate: about four in five comparison stars are still seen at the depth given. The usual magnitude of 18 is in visual light, so the rise in brightness is approximate too.

The star lies near the path most asteroids follow. We checked every new date. SkyBoT lists no known asteroid brighter than magnitude 18 within 12 arcminutes from 1920 on. It does not reach 1886, so we used JPL Horizons to place 346 asteroids that could have been bright enough. The nearest, 317 Roxane, was about 1 degree away, but at about magnitude 13.4 it was much fainter than the image. The nearest one as bright as the image was 6.6 degrees away.

## Corrections
- 2027-01-01: the asteroid check for 1886 missed 317 Roxane, which was nearer than we said but too faint to matter. Added a possible outburst on 19 March 1920.
