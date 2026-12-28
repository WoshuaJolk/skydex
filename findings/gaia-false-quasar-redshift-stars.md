---
id: gaia-false-quasar-redshift-stars
name: '69% of 946 stars with false Gaia quasar redshifts are listed cataclysmic variables; we timed eclipses in six others'
short_description: Most stars at two false Gaia quasar redshifts are listed cataclysmic variables; we timed eclipses in six others
claim: 'In DR3 or DR4, Gaia lists 946 stars (G under 19.5, absolute G over 4, parallax over 5 sigma) as quasar candidates at one of two false redshifts, near 4.36 and 1.345, the values that misread hydrogen light gives. Of these, 69% are listed in VSX as cataclysmic variables, against 8% of 335 at redshifts just beside. Josh Ludan had explained the false redshifts and counted that 428 of 1,006 known cataclysmic variables sit in the quasar table of DR3 and 583 in that of DR4. We searched 48 of the others, blue and strongly variable ones, and timed eclipses in six, every 2.77 to 3.72 hours; more eclipsing stars among the 946 were already known. Gaia and TESS give the same periods separately, and the TESS eclipses, run back in time, land on those Gaia saw years before. These six flicker by 0.06 to 0.10 mag and are far bluer than normal stars of their luminosity. One, J0718-2025, was already published as eclipsing and accreting, with the same period (van Roestel 2026, ZTF). For the other five we found no such report, and whether they accrete is open: we found no spectrum beyond Gaia''s own coarse ones. Gaia DR4 already lists the periods of five of the six.'
claim_type: 'measurement: share of known cataclysmic variables at two false redshifts, and eclipses of six catalogued stars (one with a new period, one already published; novelty provisional)'
kind: eclipsing stars with false quasar redshifts
uat:
- Cataclysmic variable stars
- Eclipsing binary stars
- Emission line stars
- Quasars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
batch_count: 5
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/gaia-false-quasar-redshift-stars/figure.webp
  figure_caption: 'Brightness over one cycle, with one period and one eclipse time for both telescopes. Blue: single Gaia visits. Orange: median TESS light, its depth scaled to Gaia. J2144-5015 is spread widely, on its own scale, because it changed level over the years.'
coords:
  ra_deg: 326.14846
  dec_deg: -50.25613
  epoch_mjd: null
identifiers:
- Gaia DR4 6561888594319601920
- TIC 139877111
- Gaia DR4 2930034080971245824
- TIC 745660268
- Gaia DR4 5596448833157641472
- TIC 825394877
- Gaia DR4 5921188050542323712
- TIC 74510135
- Gaia DR4 5899611784115070720
- TIC 288762648
- Gaia DR4 6727673296859128064
- TIC 1703339559
summary_rows:
- label: Listed as cataclysmic variables in VSX, among stars with these false redshifts
  value: 653 of 946 (69%)
  dim: 27 of 335 (8%) with redshifts just beside them
- label: Six eclipsing stars, one of them (J0718-2025) already published
  value: every 2.77 to 3.72 hours
  dim: the same from Gaia and TESS separately; deepest Gaia points 1.1 to 2.2 mag down
- label: Gaia's deepest points against the eclipse times from TESS alone
  value: all 41 within 0.05 of a cycle
  dim: TESS 2020 to 2026, run back to Gaia 2014 to 2020
- label: Flicker outside eclipse
  value: 0.06 to 0.10 mag
  dim: visits under 2.2 hours apart; 0.02 in a steady eclipsing star
reproduce:
  command: 'cd findings/code/gaia-false-quasar-redshift-stars/ && uv run --with numpy python verify.py'
  files:
  - path: findings/code/gaia-false-quasar-redshift-stars/README.md
    label: What each file is, how the stars were chosen, second and third checks
  - path: findings/code/gaia-false-quasar-redshift-stars/verify.py
    label: Recomputes the quoted numbers (a few minutes)
  - path: findings/code/gaia-false-quasar-redshift-stars/make_figure.py
    label: Draws the figure
  - path: findings/code/gaia-false-quasar-redshift-stars/stars.csv
    label: The stars, false redshifts, colours, distances, periods and eclipse times
  - path: findings/code/gaia-false-quasar-redshift-stars/spike_stars.csv
    label: 946 stars with the false redshifts and 335 comparison stars
  - path: findings/code/gaia-false-quasar-redshift-stars/spike_histogram.csv
    label: Counts by redshift
  - path: findings/code/gaia-false-quasar-redshift-stars/gaia_epochs.csv
    label: Gaia DR4 light curves
  - path: findings/code/gaia-false-quasar-redshift-stars/tess_J0718-2025.csv
    label: TESS light of J0718-2025
  - path: findings/code/gaia-false-quasar-redshift-stars/tess_J0811-3021.csv
    label: TESS light of J0811-3021
  - path: findings/code/gaia-false-quasar-redshift-stars/tess_J1740-5512.csv
    label: TESS light of J1740-5512
  - path: findings/code/gaia-false-quasar-redshift-stars/tess_J2144-5015.csv
    label: TESS light of J2144-5015
  - path: findings/code/gaia-false-quasar-redshift-stars/tess_J1435-4910.csv
    label: TESS light of J1435-4910
  - path: findings/code/gaia-false-quasar-redshift-stars/tess_J1813-3800.csv
    label: TESS light of J1813-3800
  repo: null
  data_inputs: Public survey data, listed under data. Raw images are not attached.
credit:
  observed_by: ESA Gaia (DPAC); NASA TESS; ZTF
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. False redshifts of luminous blue variables and their explanation: Josh Ludan (Skydex). Periods and class of five of the stars: Gaia DR4. Eclipses, period and accreting class of J0718-2025: Jan van Roestel (ZTF, 2026).'
data:
  survey: Gaia; TESS; ZTF; AAVSO VSX; eROSITA; ROSAT
  release: Gaia DR3 and DR4 quasar tables, DR3 nearby stars, DR4 epoch photometry, per-visit low-resolution spectra and variability tables; TESS full-frame images, sectors 27 to 111; ZTF light curves through the SNAD viewer; eRASS1 and ROSAT source catalogues through VizieR
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). TESS: NASA TESS mission (Ricker et al. 2015), via MAST at STScI. ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD mirror (Malanchev et al. 2023). AAVSO International Variable Star Index (VSX). eROSITA eRASS1: Merloni et al. 2024 (A&A 682, A34). ROSAT: Voges et al. 1999 (A&A 349, 389). VizieR, CDS, Strasbourg.'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex, 26 December, 2,775 entries and their files by Gaia number, TESS number and position (two known stars as controls); its pull requests and GitHub code by Gaia number
  - ADS full text, 26 December, by Gaia number, coordinate name and TESS number
  - ZTF catalogue of eclipsing white dwarfs (van Roestel 2026, doi:10.5281/zenodo.15007293), public explorer, 1,349 objects north of declination -28, 26 December, by position
  - Gaia DR4 variability tables (eclipsing binaries, short timescale, classifier results and features)
  - VizieR, all catalogues within 2.5 arcsec
  - SIMBAD by position, 26 December (the server answered only part of the requests; all six stars got an answer)
  - AAVSO VSX, 26 December; ESO archive, raw and reduced, 26 December; SDSS DR20 spectra
  - Zenodo by Gaia number, records of December 2026 that mention Gaia DR4, to 24 December
  - arXiv, 26 December, papers of December 2026 on cataclysmic variables and on eclipsing stars in Gaia DR4
  result: 'Known before: J0718-2025 as ZTFJ0718-2025, eclipsing and accreting, period 0.1153718 day (van Roestel 2026, doi:10.5281/zenodo.15007293); periods of five of the six in Gaia DR4, which classes them as eclipsing binaries; all six as large-amplitude variables (Mowlavi et al. 2021, A&A 648, A44); J0811-3021 and J2144-5015 as hot subdwarf candidates (Culpan et al. 2022, A&A 662, A40); J2144-5015 in the list of RR Lyrae candidates of the Dark Energy Survey, with other periods and not accepted as one (Stringer et al. 2019, AJ 158, 16); Hα light of J1435-4910 and J1813-3800 (HELIX, Malhotra et al. 2026, A&A 714, A90; the second as a possible Be star), J0811-3021 (S-PLUS, Gutiérrez-Soto et al. 2025, A&A 695, A104) and J1740-5512 (Gaia DR4). We found no report of the other five as accreting stars, or of the 3.6809 h period of J2144-5015. SIMBAD lists J0811-3021 and J2144-5015 as plain stars with one reference each, and not the other four. For the share of cataclysmic variables at the two redshifts we made no full search of the literature; the only earlier count we know is that by Josh Ludan. Not checked: the Transient Name Server.'
reported_to: not yet
---

## Plain-language summary
Glowing hydrogen in a star can pass for light from a distant quasar, and Gaia then gives one of two false redshifts. Of 946 stars with such a redshift, 69% are listed as cataclysmic variables, pairs in which a white dwarf pulls gas from a companion. Among the others we found six pairs that eclipse every three hours or so, one of them already known. Whether gas flows in the other five too is open.

## Introduction
Josh Ludan showed that Gaia gives luminous blue variables these redshifts, and why ([M94](https://skydex.org/m94-massive-star-listed-as-quasar)), and that many cataclysmic variables sit in its quasar tables ([M83, NGC 4449](https://skydex.org/m83-ngc-4449-stars-listed-as-quasars)).

## Methods
As Ludan explained, Hα read as Lyman alpha would mean a redshift near 4.40 (Gaia gives about 4.36), read as ionised magnesium near 1.345. We also asked for a parallax over 5 sigma, since real quasars lie at 1.345. Of 946 such stars (G under 19.5, absolute G over 4), 69% are listed in VSX as cataclysmic variables (one in eleven of these with an uncertain type), against 8% at redshifts just beside. We searched 48 others, strongly variable and blue (Gaia colour BP-RP under 0.95; smaller is bluer), for eclipses. Four published periods came back: two by Raymond Flanagan, one by [Brian Jordan](https://skydex.org/tess-200s-wd-planet-cbls-mega-survey) and that of J0718-2025 below; five of Flanagan's were missed. Of the 293 stars not listed as cataclysmic variables, VSX has seven others as eclipsing stars.

## Results
| Star | Gaia DR4 | RA, Dec (deg) | G, absolute | BP-RP | Period (h) | Mid-eclipse (BJD, TDB) | Eclipse (mag) | Flicker (mag) |
|---|---|---|---|---|---|---|---|---|
| J0718-2025 (known) | 2930034080971245824 | 109.60345, -20.43059 | 18.5, 8.0 | 0.70 | 2.76892 | 2461377.233 | 1.3 | 0.08 |
| J0811-3021 | 5596448833157641472 | 122.81423, -30.36611 | 17.8, 6.2 | 0.46 | 2.84335 | 2461377.173 | 1.5 | 0.08 |
| J1740-5512 | 5921188050542323712 | 265.07490, -55.20644 | 17.8, 7.2 | 0.82 | 3.18313 | 2461190.743 | 1.7 | 0.06 |
| J2144-5015 | 6561888594319601920 | 326.14846, -50.25613 | 17.8, 6.8 | 0.46 | 3.68092 | 2461217.971 | 2.2 | 0.07 |
| J1435-4910 | 5899611784115070720 | 218.86347, -49.16860 | 17.3, 6.8 | 0.82 | 3.70376 | 2461138.212 | 1.8 | 0.10 |
| J1813-3800 | 6727673296859128064 | 273.49403, -38.01114 | 17.1, 6.3 | 0.43 | 3.71750 | 2461190.706 | 1.1 | 0.09 |

Periods are good to the last digit, eclipse times to about 0.001 day, flicker to 0.02 mag. Flicker is the scatter between visits under 2.2 hours apart, with smooth changes over the orbit removed; a steady eclipsing star gives 0.02. J2144-5015 also changed level by about 1 mag over the years, J0811-3021 and J1740-5512 by 0.4 mag.

Each is bluer than all of about 1,000 nearby stars of similar luminosity. With the periods, the flicker and, in five, hydrogen light, this suggests accretion, perhaps nova-like variables, but only a spectrum can show it. J0718-2025 and J0811-3021 lie in the gap between 2 and 3 hours, where fewer cataclysmic variables are known.

J0718-2025 is not new: Jan van Roestel's [ZTF catalogue of eclipsing white dwarfs](https://janvanroestel.github.io/eclipsingWD-explorer/) (Zenodo 15007293, April 2026) has it as ZTFJ0718-2025, eclipsing and accreting, with a period of 2.768923 h. His eclipse time, run forward 24,975 cycles, agrees with ours to about a minute.

Gaia DR4 classes all but J2144-5015 as eclipsing binaries and lists their periods. Hα light was already catalogued for four (HELIX, S-PLUS, Gaia). The other two had only DR3's false redshift (DR4 gives another, 1.04). In DR4's stacked per-visit spectra J2144-5015 shows extra light at Hα (3 to 4 sigma; one of 30 quiet comparison stars has as much), the weakest hydrogen evidence of the five that were not published before. J0718-2025 shows no clear excess.

## Ruled out
| Explanation | Evidence against it |
|---|---|
| Chance periods in sparse Gaia data | each of 29 TESS sector light curves alone gives the same period; eclipse times from TESS alone, run back to 2014-2020, put all 41 of Gaia's deepest points in eclipse |
| Another star in TESS's large pixels | Gaia, far sharper, sees the same eclipses |
| True period twice as long, two like stars eclipsing in turn | alternate TESS eclipses are equally deep to within 8%, but at 1.1 to 2.2 mag too deep for that: two equal stars can hide at most half the light, 0.75 mag |
| Quasars | parallaxes of 5.4 to 13 sigma |

## Limits
- Beyond Gaia's own coarse spectra we found none of the six, in SDSS DR20 or the ESO archive; accretion in the five is one reading, not a result. A hot subdwarf or white dwarf beside a red dwarf, without accretion, is not excluded; the flicker, and no sign of a heated side in TESS, speak against it.
- None has a catalogued X-ray source (eRASS1, ROSAT) within 9 arcsec; at 1.3 to 2.1 kpc this does not exclude accretion.

## Corrections

- 2026-12-27: Title and claim now lead with the measured share of known cataclysmic variables, 69% against 8%, which stood only in the table and the methods. They no longer call the six stars perhaps accreting or cataclysmic variable candidates: whether the five not published before accrete is open. The measurements are unchanged.
