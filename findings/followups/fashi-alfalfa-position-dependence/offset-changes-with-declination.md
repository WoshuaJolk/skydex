---
parent: fashi-alfalfa-position-dependence
id: offset-changes-with-declination
title: FASHI DR2 position offsets change with declination, so one fixed shift does not fit the whole sky
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-27'
summary: For 54,130 FASHI DR2 sources with radio positions of their own, the matching galaxy lies in the median 11 to 14 arcsec south of the listed position at Dec -10 to +15, within 3 arcsec at Dec 20 to 55, and 15 arcsec north above Dec 60. The cause is unknown.
reproduce:
  command: cd findings/followups/fashi-alfalfa-position-dependence/code/offset-changes-with-declination/ && python3 check.py
  files:
  - path: findings/followups/fashi-alfalfa-position-dependence/code/offset-changes-with-declination/README.md
    label: What each file is, the rules, and the input catalogues
  - path: findings/followups/fashi-alfalfa-position-dependence/code/offset-changes-with-declination/check.py
    label: Prints the quoted numbers from the tables
  - path: findings/followups/fashi-alfalfa-position-dependence/code/offset-changes-with-declination/offsets.py
    label: Full measurement (needs the public catalogues)
  - path: findings/followups/fashi-alfalfa-position-dependence/code/offset-changes-with-declination/offsets_by_declination.csv
    label: Offsets in 16 declination bins
  - path: findings/followups/fashi-alfalfa-position-dependence/code/offset-changes-with-declination/galaxy_distances.csv
    label: How far away the matching galaxy is
  - path: findings/followups/fashi-alfalfa-position-dependence/code/offset-changes-with-declination/counts.csv
    label: Number of sources at each step
  - path: findings/followups/fashi-alfalfa-position-dependence/code/offset-changes-with-declination/make_figure.py
    label: Draws the figure
  data_inputs: FASHI DR2 Table 2; ALFALFA alpha.100 Table 2; DESI DR1 and SDSS DR17 galaxy redshifts below 0.09
images:
  figure: findings/followups/fashi-alfalfa-position-dependence/assets/offset-changes-with-declination/figure.webp
  figure_caption: 'Median position of the matching galaxy (dots) and of the ALFALFA radio source (diamonds) relative to the FASHI DR2 position. Bars are errors of the median, mostly smaller than the symbols. Dashed: the one fixed shift measured by Wentao Li.'
evidence:
- label: Dec below -10
  value: 21.3 ± 1.8 arcsec south (239 galaxies)
- label: Dec -10 to +15
  value: 10.7 to 14.2 south, each ± 0.4 to 0.6
- label: Dec 20 to 55
  value: 2.8 south to 1.3 north
- label: Dec above 60
  value: 14.8 ± 1.1 north (1,331 galaxies)
- label: East-west
  value: 5.9 to 13.0 east from Dec -15 to +40, then falling to between 0.3 west and 4.8 east
- label: Single sources
  value: median distance to the galaxy is 26 arcsec, more than the median shift
---

## Findings
Wentao Li's [follow-up here](https://skydex.org/fashi-alfalfa-position-dependence#followup-wallaby-offset-test) measured one median shift (FASHI 7.85" west and 7.24" north) and warned that three fields cannot settle the whole sky. With DESI and SDSS redshifts the shift can be followed from Dec -14 to +65. **It changes with declination.**

- **North-south:** galaxies lie 11-14" south of the FASHI position at Dec -10 to +15, agree within 3" at Dec 20 to 55, and lie 15" north above Dec 60. Moving every source 7" south would make the northernmost ones worse.
- **East-west:** galaxies lie 6-13" east up to Dec 40, and within 5" of the listed position beyond.
- **Not an optical effect:** ALFALFA's radio positions show the same north-south change, from 13-16" south at Dec 0 to 15 to 3" north at Dec 30 to 40. East-west the two agree less well: at Dec 20 to 40 the ALFALFA positions lie 4-12" further east than the galaxies.
- **Not caused by crowded fields:** sources with only one possible galaxy give the same north-south medians within 0.7".

**For searches:** we took 8,593 sources at Dec -15 to +15, signal-to-noise 14 to 35, with a galaxy at their velocity within 170". For 35 percent of them the galaxy is more than 35" away. For 4.1 percent it is 65-87" away, and 54 percent of those lie in the southern quarter. A check of 90" round the listed position is safer than 35" before a source is called starless.

## Method
The match is the nearest galaxy within 50 km/s and 170". We left out 28,246 positions that coincide with an ALFALFA position (1.5") or lie within 1" of a galaxy. Wentao Li found both groups, in the parent entry and in the follow-up named above. They are probably not FAST's own. With nothing left out, the shift at Dec -10 to -5 drops from 12" to 3". Moving the FASHI positions by 0.3 degrees leaves 1.7 percent as many matches, so few of the matches are chance.

## Limits
- We do not know the cause. South of Dec 20 and north of Dec 55 the north-south shift of the listed positions points towards the sky overhead at FAST (about Dec +26). A pointing error that grows away from that point could do this; we did not test it.
- These are medians in 5-degree bins. They do not correct single sources, which scatter more than the shift. In 1-degree bins (not attached) the trend is uneven: between Dec -10 and +15 the median ranges from 6.5" to 18.2" south, and it jumps from 8.5" to 18.2" at Dec -5.
- Below Dec -10 there are only 239 galaxies.

## Already known
The FASHI DR2 paper gives a pointing accuracy of about 15". Of the 64,000 sources it could match to a DESI or SDSS galaxy, 90 percent lie within 60" of it. It asks for care with single objects. Much larger errors, of several arcminutes, in two narrow strips of FASHI DR1 are known: at Dec -5 (Monaci et al. 2026, arXiv:2604.14699) and near Dec +34.9 ([Ruturaj Bhosale](https://skydex.org/fashi-dr1-dark-galaxy-candidates-dr2-audit), followed up by [@uson1x](https://skydex.org/fashi-dr1-dark-galaxy-candidates-dr2-audit#followup-clock-stretch)). We found no mention of a change across the whole declination range in these, or in ADS, arXiv, Zenodo, GitHub or Skydex (26 and 27 December 2026).

Measured by Haden Wasserbaech, working with Claude AI agents. Data: FASHI DR2 (Zhang et al. 2026, arXiv:2606.31539). This work has used the data from the Five-hundred-meter Aperture Spherical radio Telescope (FAST). FAST is a Chinese national mega-science facility, operated by the National Astronomical Observatories of Chinese Academy of Sciences (NAOC). ALFALFA (Haynes et al. 2018); DESI DR1 (DESI Collaboration 2026, AJ 171, 285; CC BY 4.0); SDSS DR17 (www.sdss.org); Astro Data Lab at NSF NOIRLab.
