---
id: at-2010mg-outbursts-harvard
name: "AT 2010mg, a faint white dwarf with an outburst in December 1936 on Harvard plates, and four less certain ones from 1899 to 1980"
short_description: "A star 700 light years away flared to 800 times its usual light in 1936, and perhaps in four other years"
claim: "Harvard plates show the known variable AT 2010mg, normally about magnitude 18.2, in outburst on 8-19 December 1936, reaching 10.9, on 16 plates from six cameras. Outbursts on 14-15 August 1907 (11.5) and 10 January 1980 (12.6) are likely, on two plates each. Outbursts on 30 March 1899 (11.2) and 5 March 1945 (12.2) are possible, on one plate each. We found no earlier report of any of them in the sources listed."
claim_type: precovery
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
    - src: findings/assets/at-2010mg-outbursts-harvard/a-1907-08-14.webp
      label: "1907-08-14, magnitude 11.5"
    - src: findings/assets/at-2010mg-outbursts-harvard/b-1936-12-06.webp
      label: "1936-12-06, not seen"
    - src: findings/assets/at-2010mg-outbursts-harvard/c-1936-12-14.webp
      label: "1936-12-14, magnitude 12.2"
    - src: findings/assets/at-2010mg-outbursts-harvard/d-1937-01-05.webp
      label: "1937-01-05, not seen"
    - src: findings/assets/at-2010mg-outbursts-harvard/e-1945-03-05.webp
      label: "1945-03-05, magnitude 12.2"
    - src: findings/assets/at-2010mg-outbursts-harvard/f-1980-01-10.webp
      label: "1980-01-10, magnitude 12.6"
  fov_arcsec: 420
  survey: auto
coords:
  ra_deg: 41.87013
  dec_deg: 67.97114
  epoch_mjd: null
identifiers:
  - "AT 2010mg"
  - "Gaia DR3 517539710877791488"
  - "Gaia DR4 517539710877791488"
  - "WDJ024728.83+675816.10"
summary_rows:
  - label: "1899 (possible)"
    value: "11.2 on 30 March"
    dim: "one plate"
  - label: "1907 (likely)"
    value: "11.5 on 14 August, 11.9 on 15 August"
    dim: "two plates; not seen on 27 September (limit 12.5)"
  - label: "1936"
    value: "10.9 on 8 December, fading to 13.2 on 19 December"
    dim: "16 plates, six cameras; not seen on 6 December (limit 13.3) or 5 January 1937 (limit 15.7)"
  - label: "1945 (possible)"
    value: "12.2 on 5 March"
    dim: "one plate; not seen on 17 February (limit 14.4)"
  - label: "1980 (likely)"
    value: "12.6 and 12.7 on 10 January"
    dim: "two plates; not seen on 18 December 1979 (limit 14.9) or 6 February (limit 15.2)"
  - label: "distance"
    value: "about 210 pc"
    dim: "Gaia DR4 parallax 4.776 +/- 0.076 mas, no zero-point correction"
reproduce:
  command: "python3 findings/code/at-2010mg-outbursts-harvard/measure.py"
  files:
    - path: findings/code/at-2010mg-outbursts-harvard/plates.csv
      label: "37 plates: 16 with a magnitude, 6 judged by eye, 14 that do not show the star, and 1 unclear"
    - path: findings/code/at-2010mg-outbursts-harvard/measure.py
      label: "Checks every magnitude in the table against the public DASCH service"
    - path: findings/code/at-2010mg-outbursts-harvard/gaia_line.py
      label: "Compares the emission lines in Gaia DR4's spectra of this star with hydrogen-rich and helium stars"
  data_inputs: "DASCH Data Release 7 (Harvard plates), APASS calibration; ZTF light curve (IRSA); Gaia DR4 astrometry and epoch spectra"
credit:
  observed_by: "Harvard College Observatory (plates), digitised by DASCH; ESA Gaia (spectra)"
  measured_by: "DASCH pipeline; readings collected and plate images inspected by an AI agent (Claude)"
  found_by: "Nathan Miller, with an AI agent (Claude). The star's 2010 outburst was reported by Melina Thévenot (Transient Name Server, 2021). Hydrogen-rich comparison stars for the Gaia spectra: from the list by Haden Wasserbaech (Skydex entry musca-two-outburst-stars)."
data:
  survey: DASCH
  release: "DASCH DR7; Gaia DR4; ZTF"
  usage_rules: "Public data. This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. We acknowledge ESA Gaia and DPAC, ZTF, and the AAVSO Variable Star Index."
known_check:
  date: "2027-01-01"
  sources:
    - "AAVSO Variable Star Index"
    - "Transient Name Server"
    - "Skydex, by name and position"
    - "four public GitHub lists of finds on Harvard plates"
    - "web search"
  result: "A known dwarf nova (type UG, maximum 13.0). The only dated outburst found is that of 27-29 August 2010 (Transient Name Server). The VSNET mailing list could not be opened, and papers behind logins were not read."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/at-2010mg-outbursts-harvard/plates.csv", "x": "year", "y": ["magnitude", "fainter_than"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Blue brightness (magnitude)"
    invert_y: true
    series:
      - label: "Measured on a plate"
        style: points
        points:
          [[1899.24, 11.2], [1907.62, 11.5], [1907.62, 11.93], [1936.93, 11.12], [1936.93, 10.89], [1936.95, 12.18], [1936.95, 12.16], [1936.95, 12.2],
           [1936.95, 12.18], [1936.96, 12.85], [1936.96, 12.36], [1936.96, 12.76], [1936.96, 13.19], [1945.17, 12.18], [1980.03, 12.62], [1980.03, 12.7]]
      - label: "Not seen, fainter than about this"
        style: points
        points:
          [[1898.94, 13.7], [1899.72, 14], [1907.12, 13], [1907.74, 12.5], [1936.9, 13.8], [1936.93, 13.3], [1936.99, 14.2], [1937.01, 15.7],
           [1945.09, 15.1], [1945.13, 14.4], [1945.63, 13.8], [1979.96, 14.9], [1980.1, 14.7], [1980.1, 15.2]]
---

## Plain-language summary
AT 2010mg is a small, faint star about 700 light years away. Old photographs taken at Harvard show it flaring in December 1936, when it reached about 800 times its usual brightness and was still bright 11 days later. They probably show two more flares, in 1907 and 1980, and possibly two others. Gas falling onto a white dwarf from a close companion can cause flares like these.

## Introduction
The AAVSO Variable Star Index lists AT 2010mg as a dwarf nova with a brightest magnitude of 13.0 and a period of 0.0182338 days (26.3 minutes). The Transient Name Server holds one report, made by Melina Thévenot in 2021: a possible outburst on 27-29 August 2010, seen by WISE and Pan-STARRS. We looked for earlier outbursts on a century of photographs.

## Methods
We searched DASCH DR7 light curves of 1,141 catalogued dwarf novae and looked at the plate image for each reading quoted here, checking that a star image stands at the right place beside known stars. As a control, we ran the same search on 200 faint catalogue stars within 25 arcminutes. Four were flagged, each once and on two or three plates, and two of these do show a star-like image. Because this star is already known to flare, and only two of the 200 control stars gave a convincing false pair, we call an outburst on two plates likely, not certain. Six had a single false bright reading within 3 arcseconds of their place, so we call an outburst on one plate only possible.

## Results
| Outburst | Plates showing it | Blue magnitude (approximate) |
|---|---|---|
| 30 March 1899 (possible) | 1 | 11.2 |
| 14-15 August 1907 (likely) | 2 | 11.5, then 11.9 |
| 8-19 December 1936 | 16, from six cameras | 10.9, fading to 13.2 |
| 5 March 1945 (possible) | 1 | 12.2 |
| 10 January 1980 (likely) | 2 | 12.6 and 12.7 |

We judged six of the 16 plates from 1936 by eye. Four of them have no automatic reading near the star. The other two have one (12.2 and 12.3), but placed 31 and 22 arcseconds away. We do not count an automatic reading of 13.2 on 23 December 1936, because the image shows nothing clear. ZTF shows no outburst between June 2018 and October 2025, with gaps of up to about five months.

Gaia DR4's low-resolution spectra show an emission line at about 656 nm, as in six hydrogen-rich cataclysmic variables we compared. They show no clear sign of helium's lines at 668 and 706 nm, which the helium binary GP Com shows. Ionised helium also has a line at 656 nm, but its stronger line at 469 nm is not seen.

## Discussion
The line is most likely hydrogen, which would suggest an ordinary dwarf nova rather than a rare helium pair (AM CVn star), though these spectra are too coarse to be sure. A period of 26 minutes is too short for the orbit of an ordinary hydrogen-rich pair. It might be the spin of the white dwarf, but we did not recover it in the public ZTF data. A proper spectrum would settle the question.

The magnitudes and limits come from an automatic pipeline, and several carry its quality warnings. An earlier report on the VSNET mailing list, which could not be opened, cannot be ruled out.

## Corrections
- 2027-01-01: a sixteenth plate of December 1936 shows the star (mc28665, from a camera not counted before). Two of the plates we said had no automatic measurement do have one, placed some way from the star.
