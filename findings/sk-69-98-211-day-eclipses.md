---
id: sk-69-98-211-day-eclipses
name: "Sk -69 98: eclipses every 211 days in the Large Magellanic Cloud"
batch_count: null
short_description: "A bright B0 star in the LMC, or a very close partner, is eclipsed every 211 days; next on 22-23 June 2027"
claim: "The LMC B0 star Sk -69 98 (Gaia DR3 4658170208955675904), or a partner closer than about 0.2 arcsec, is eclipsed every 210.9443 +- 0.0023 days for 1.12 days, with a flat bottom of 0.37 days. The depth is not settled: 31 +- 2 % of the star's light in TESS, 22.6 +- 0.7 % in VISTA J, reason unknown. The next mid-eclipse is predicted for 22 June 2027, 22:22 UTC, good to about 1 hour."
claim_type: new discovery
kind: "eclipsing system with a hot, luminous B0 star"
uat:
- Eclipsing binary stars
- B stars
- Large Magellanic Cloud
moving: false
discoverer: "Prashanth BN (@praz88)"
discovered_date: '2026-12-20'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/sk-69-98-211-day-eclipses/figure.png
  figure_caption: "VISTA J brightness of Sk -69 98 around the eclipse of 8 November 2022 (Figure 2 of the Zenodo note). Grey: the eclipse as timed by TESS. Dashed: the TESS depth, 31 +- 2 %; the J eclipse is 22.6 +- 0.7 % deep."
coords:
  ra_deg: 79.61423
  dec_deg: -69.61712
  epoch_mjd: null
identifiers:
- Sk -69 98
- TIC 179308589
- Gaia DR3 4658170208955675904
- 2MASS J05182739-6937015
- doi:10.5281/zenodo.25740709
summary_rows:
- label: Period
  value: 210.9443 d
  dim: "+- 0.0023 d, from six TESS eclipses; the five seen from start to end give 210.9430 +- 0.0005 d (fitted after looking)"
- label: Next mid-eclipse
  value: 2027-06-22 22:22 UTC
  dim: "+- about 1 h; the one after it is 2028-01-19 21:02 UTC"
- label: Depth, not settled
  value: 31 +- 2 % and 22.6 +- 0.7 %
  dim: "TESS and VISTA J, 3.5 sigma apart, reason unknown"
- label: Length
  value: 1.12 d
  dim: "flat bottom 0.37 d"
- label: Place of the missing light
  value: within about 0.2 arcsec
  dim: "0.3 +- 0.8 arcsec from the star in TESS (average of six eclipses), 0.09 +- 0.03 in VISTA J (one eclipse)"
reproduce:
  command: python3 findings/code/sk-69-98-211-day-eclipses/reproduce.py
  files:
  - path: findings/code/sk-69-98-211-day-eclipses/reproduce.py
    label: Works out the VISTA J depth, the next mid-eclipses and the hours of visibility in June 2027
  - path: findings/code/sk-69-98-211-day-eclipses/Sk-69-98-positions-and-times.csv
    label: Position, period, epoch, depths and predicted eclipse times (copy of the table in the Zenodo record)
  - path: findings/code/sk-69-98-211-day-eclipses/Sk-69-98-archival-eclipses.csv
    label: The 86 VISTA J frames, 3 ASAS-3 points and 2 NEOWISE points (copy of the table in the Zenodo record)
  - path: findings/code/sk-69-98-211-day-eclipses/june-2027-visibility.csv
    label: Hours at eight sites when it is dark and the star is more than 20 degrees up, June 2027
  repo: https://doi.org/10.5281/zenodo.25740709
  data_inputs: "TESS full-frame images (TESScut), ESO archive (VISTA programme 108.221P), ASAS-SN Sky Patrol V3, ASAS-3, NEOWISE, MACHO, Gaia DR3 and DR4. Methods, controls and failed tests are described in the Zenodo note."
credit:
  observed_by: "NASA TESS; ESO VISTA (programme 108.221P); ASAS-SN; ASAS-3; NASA NEOWISE; MACHO; ESA Gaia"
  measured_by: "Prashanth BN, with AI agents (Claude, Anthropic) that wrote the programs, ran the analysis and drafted the text"
  found_by: "Prashanth BN (@praz88)"
data:
  survey: "TESS; VISTA/VIRCAM; ASAS-SN; ASAS-3; NEOWISE; MACHO; Gaia"
  release: "TESS sectors 4 to 97; VISTA J, November 2022; ASAS-SN Sky Patrol V3; Gaia DR3 and DR4"
  usage_rules: "Public archive data; derived tables only, CC BY 4.0"
known_check:
  date: '2026-12-29'
  sources:
  - "VSX, the OGLE-III and OGLE-IV eclipsing-binary lists, the OGLE shallow survey, the ASAS-SN and MACHO variable lists, the TESS eclipsing-binary lists and Gaia DR3 variability, through VizieR (21 December 2026; VSX again 28 December); SIMBAD (19 December 2026)"
  - "SkyDex, open and closed requests included (29 December 2026)"
  result: "No eclipses listed for this star in any of them, and no entry within 10 arcsec in the VizieR lists named here. Another OGLE list has a much fainter long-period variable, OGLE-LMC-LPV-39065, 9.0 arcsec away. Two faint eclipsing binaries lie about 11 arcsec away, OGLE-LMC-ECL-12346 and Gaia DR3 4658170213265455872. All three are other stars, and both binaries are far too faint to cause these eclipses. Gaia DR4 lists the star as a slightly flickering supergiant (alpha Cygni type, 0.007 mag scatter); none of its 75 visits fell in an eclipse. SkyDex names the star once, in a request closed without being taken in (1384), among the bright stars of a test of the Roman camera, with nothing about eclipses."
reported_to: "Public note, not peer reviewed: doi:10.5281/zenodo.25740709 (version 5, 29 December 2026; version 1 was public on 20 December 2026)"
---

## Plain-language summary
Every 211 days something passes in front of a very bright, hot star in the Large Magellanic Cloud, or in front of a partner too close to tell apart from it, and part of the light is gone for about a day. The next time is 22-23 June 2027, and a measurement in several colours then could settle how deep the eclipse really is.

## Introduction
Eclipsing pairs of hot, massive stars with periods above about 50 days are poorly known, because their short eclipses are easily missed. I found this one in a search of TESS light curves of the LMC bar.

## Methods
In the TESS images I subtracted the pictures in eclipse from those before and after it, to find where the light goes missing and how much. Eclipses of 30 % planted at 197 other times in the same pixels came back at 0.99 of their depth with the method used for the depth here. That tests drift and noise, not the brightness scale, which passed a separate test on known eclipsing pairs only at the second try. An earlier test with planted eclipses failed its zero check and gave no verdict. The control star chosen before looking (OGLE-LMC-ECL-13555) was not detected; the known pair LMC V2122 and planted eclipses replaced it after looking. VISTA, ASAS-SN and ASAS-3 were not used for the period, so they check it independently.

## Results
TESS caught seven eclipses between 2018 and 2025. Six are measured, five of them from start to end; the half-seen one comes 51 minutes early. The seventh is spoiled by stray light and is not measured. VISTA J images show one more eclipse (8 November 2022), ASAS-SN shows six, each by itself, 15-18 % deep with neighbouring stars in its aperture, and ASAS-3 shows three (2000-2007) only when they are added together. One of the comparison stars of ASAS-3 is brighter at the same times (3.1 sigma), so that survey may count for less than it seems. One NEOWISE picture in eclipse (2015) is weak support: 0.24 +- 0.08 mag fainter at 4.6 micron (3 sigma) and 0.18 +- 0.09 mag at 3.4 micron (2 sigma).

| | |
|---|---|
| Period, epoch | 210.9443 +- 0.0023 d; BTJD 1415.268 +- 0.014 (BTJD = BJD - 2457000) |
| The five full TESS eclipses alone (fitted after looking) | 210.9430 +- 0.0005 d; BTJD 1415.283 +- 0.003 |
| Depth, TESS | 31 +- 2 % of the star's own light |
| Depth, VISTA J | 22.6 +- 0.7 % (48 frames in eclipse, 34 out) |
| Missing light, distance from the star | TESS 0.3 +- 0.8 arcsec, the average of six eclipses (0.4-2.7 one by one); VISTA 0.09 +- 0.03 arcsec |

**The eclipse of June 2027.** Mid-eclipse is predicted for 22 June 2027, 22:22 UTC, good to about 1 hour; the five full eclipses alone put it 6.5 minutes earlier. It should start about 08:55 UTC on 22 June, be flat from about 17:55 UTC to 02:48 UTC on 23 June, and end about 11:48 UTC. June is a poor month for the LMC, which is then low in the sky at midnight from Chile, South Africa and Australia. The table gives the hours (UTC) when the Sun is more than 12 degrees below the horizon and the star more than 20 degrees above it. They come from the prediction, not from an observation, and the 1 hour of uncertainty comes on top. The Moon is then about 87 % lit and 85 degrees away.

| Site | 22 June | 23 June | Of the flat bottom |
|---|---|---|---|
| South Pole | from 08:55 | to 11:48 | all of it |
| Dome C, Antarctica | from 08:55 | to 01:02, 06:36-11:48 | 7.1 h |
| Hobart, Tasmania | 08:55-20:34 | 07:52-11:48 | 2.6 h |
| Siding Spring, Australia | 08:55-09:16, 17:24-20:05 | 08:07-09:12 | 2.2 h |
| Mount John, New Zealand | 08:55-19:03 | 06:17-11:48 | 1.1 h |
| Sutherland, South Africa | 16:38-18:03 | 01:40-04:40 | 1.2 h |
| La Silla, Chile | 08:55-10:41, 22:49-23:27 | 08:27-10:41 | 0.6 h |
| Paranal, Chile | 09:24-10:31 | 09:20-10:32 | none |

## Discussion
**The depth is not settled.** TESS (31.1 +- 2.3 % before rounding) and VISTA J (22.6 +- 0.7 %) differ by 3.5 sigma and the reason is unknown. Extra cool light, missing calibration of the VISTA images and the TESS brightness scale were tested and are not the cause; a test of the detector's response failed a control and gives no verdict. A depth that changes from one eclipse to the next is unlikely, but not excluded for the one seen by VISTA. ASAS-SN would allow 22-34 % (the low end rests on an estimate added after looking), but the check on how much of the light in its aperture is the star's failed, so it cannot tell which depth is right.

**What speaks against it.** The MACHO survey (1992-1999) has four red points at predicted eclipse times that show no drop, 0.00 +- 0.02 mag where about 0.3-0.4 mag is expected. At face value they speak against an eclipse. The star may be too bright for MACHO, but that is a judgement made after looking, and I count these points neither way.

**What is not known.** The masses, the partner and the shape of the orbit are not known. A rough size check means either a very eccentric orbit or an eclipsing pair that is not the bright star itself. No second eclipse was found; only one deeper than about 19 % of the star's light is ruled out (an approximate limit), and only at the phases that have data; the 2.1 days on either side of the main eclipse were not searched.

**What would decide it.** Photometry of the 2027 eclipse in several colours at once, from blue light to the near infrared, and a spectrum in and out of eclipse.

Claude (Anthropic) was used, at my direction, for the analysis and to draft this text. Licence CC BY 4.0.
