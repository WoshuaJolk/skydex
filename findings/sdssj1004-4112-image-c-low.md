---
id: sdssj1004-4112-image-c-low
name: 'SDSS J1004+4112: a lensed quasar''s leading image lost two thirds of its light in 2025; test from 24 November 2027'
short_description: A lensed quasar's leading image lost two thirds of its light in 2025; by late 2027 image B should show if the quasar did
claim: 'Image C, the leading image of the lensed quasar SDSS J1004+4112, lost about 1.25 mag in r between January and October 2025, to 0.2 to 0.5 mag below its faintest earlier month observed since 2003; ZTF and ATLAS both saw it. If the quasar itself faded, which is not proven, image B is low, at g 20.3 to 21.1, by 24 November 2027 at the latest and until about the end of June 2028. As a check of the method, ZTF data of 2018 to 2025 agree, to within about 30 days, with the 2458-day delay of image D that Muñoz et al. (2022) measured from earlier data.'
claim_type: new behaviour of a known object, with a dated forecast and a test of a published time delay on later data
kind: gravitationally lensed quasar
uat:
- Strong gravitational lensing
- Quasars
- Time domain astronomy
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-23'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/sdssj1004-4112-image-c-low/figure.webp
  figure_caption: 'From the top. (1) Image C since 2003; the black point comes from a different method, forced photometry instead of catalogue magnitudes, and its bar covers a 5% error of the reference brightness. (2) Image B, the curve of image C moved to its dates (pale band: typical error), and the box where B should be if the quasar itself faded. (3) Image D (orange) against the prediction from image C (blue), made only from data up to June 2018. (4) ATLAS: image C, and images A and B together, with what image C led us to expect for them (line; straight where image C was not observed).'
coords:
  ra_deg: 151.140929
  dec_deg: 41.209672
  epoch_mjd: null
identifiers:
- SDSS J1004+4112
- Gaia DR3 806853174702355072
- ZTF19aanfixr
summary_rows:
- label: Test of image B
  value: by 24 November 2027 at the latest, until about the end of June 2028
  dim: 30-day averages of B in g between these dates; the last date is good to about 3 weeks
- label: How the test will be read
  value: 'fainter than g 20.3: the quasar faded; brighter than g 20.0: mostly image C alone'
  dim: in between, undecided; g 20.9 (20.7 to 21.1) if the quasar did all of it
- label: Image C, October 2025 to January 2026
  value: r 20.77 ± 0.05, g 21.12 ± 0.07
  dim: plus up to 0.2 from the reference brightness; r 19.5, g 19.4 to 19.5 in January 2025
- label: Faintest earlier month of image C
  value: r 20.4 (December 2008)
  dim: 2003 to 2025, with gaps every summer
- label: Image C in ATLAS
  value: low until about mid May 2026, then 40 to 50% of the loss regained
  dim: orange light, to 23 December 2026; 38 ± 6% in cyan
- label: Image D, predicted up to 6.7 years ahead
  value: errors 0.14 to 0.18 mag rms, correlation 0.81 to 0.86
  dim: ZTF r, 10-day averages; "no change" misses by 0.23 to 0.27
reproduce:
  command: 'cd findings/code/sdssj1004-4112-image-c-low/ && uv run --with numpy python check.py'
  files:
  - path: findings/code/sdssj1004-4112-image-c-low/README.md
    label: What each file is, how the analyses compare, and details left out of this page
  - path: findings/code/sdssj1004-4112-image-c-low/check.py
    label: Recomputes the numbers from the tables here
  - path: findings/code/sdssj1004-4112-image-c-low/ztf_nights.csv
    label: Nightly ZTF magnitudes of images A to D, 2018-2025
  - path: findings/code/sdssj1004-4112-image-c-low/forced.csv
    label: ZTF forced photometry of images C and A from the alerts
  - path: findings/code/sdssj1004-4112-image-c-low/atlas_nights.csv
    label: Nightly ATLAS brightness changes of image C and of A and B together
  - path: findings/code/sdssj1004-4112-image-c-low/munoz2022.csv
    label: Light curves of 2003-2018, copied from Muñoz et al. 2022
  - path: findings/code/sdssj1004-4112-image-c-low/other_lenses.csv
    label: The same kind of forecast for 21 image pairs in 14 lenses
  - path: findings/code/sdssj1004-4112-image-c-low/make_figure.py
    label: Draws the figure
  - path: findings/code/sdssj1004-4112-image-c-low/build_data.py
    label: How the tables were made from the public downloads
  repo: null
  data_inputs: Public survey data, listed under data.
credit:
  observed_by: ZTF; ATLAS; the monitoring campaign of Muñoz et al. 2022 (Fred Lawrence Whipple Observatory and partners)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'The lens was discovered by Inada et al. (2003). The delays are the work of Fohlmeister et al. (2007, 2008) and Muñoz et al. (2022). Using image C as an early warning was proposed by Fohlmeister et al. in 2008. The 2025 fade, the test on later data, the check with ATLAS and the dates: Haden Wasserbaech, working with Claude AI agents.'
data:
  survey: ZTF; ATLAS; Muñoz et al. 2022; ALeRCE
  release: ZTF DR24 light curves through the SNAD mirror; ZTF alerts and their forced photometry to January 2026 through ALeRCE; ATLAS forced photometry on difference images, October 2024 to 23 December 2026; VizieR J/ApJ/937/34
  usage_rules: 'Public data. ZTF: Bellm et al. 2019, Masci et al. 2019; DR24 light curves doi:10.26131/IRSA598; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; the light curves were read through the SNAD ZTF viewer (Malanchev et al. 2023) and, in one analysis, from the NASA/IPAC Infrared Science Archive, which is funded by the National Aeronautics and Space Administration and operated by the California Institute of Technology. Alerts: ALeRCE broker (Förster et al. 2021). ATLAS: Tonry et al. 2018, Smith et al. 2020, Heinze et al. 2018, Shingles et al. 2021. Light curves of 2003-2018: Muñoz et al. 2022, ApJ 937, 34, through VizieR, CDS, Strasbourg (doi:10.26093/cds/vizier.19370034).'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex (local copy and pull requests on GitHub, 2026-12-26)
  - ADS full text by the name of the lens, and papers citing Muñoz et al. 2022 (2026-12-26)
  - arXiv, OpenAlex, Zenodo and GitHub code by the name of the lens (2026-12-26)
  - VSX, NED and ALeRCE by position, with Skydex's checker (2026-12-26)
  result: 'Known before: the lens (Inada et al. 2003, Nature 426, 810), its delays, its microlensing (Fian et al. 2016, ApJ 830, 149; Hawkins 2020, A&A 643, A10; Forés-Toribio et al. 2024, A&A 691, A97), and the idea of using image C as a forecast (Fohlmeister et al. 2008, ApJ 676, 761, and PoS(GMC8)016). Forecasts of a trailing image for other lenses: Kundić et al. 1995 (ApJ 455, L5), confirmed in Kundić et al. 1997 (ApJ 482, 75); Goicoechea & Shalyapin 2009 (ATel 2228); Dahle et al. 2015 (arXiv:1505.06187). Skydex lensed-qso-chromatic-microlensing-h0-audit (@SinatrasC) re-derived the delays of A and B after C from ZTF and Gaia, but not that of D. We found no report of the 2025 fade of image C and no test of the 6.7-year delay on data after 2018. VSX lists a quasar, QSO B1001+4127, at the place of image B, NED a lensed quasar at image A; ALeRCE has alerts at images A, B and C. Not checked: SIMBAD (offline) and most VizieR tables (the mirror answered with errors on 2026-12-26).'
reported_to: not yet
---

## Plain-language summary
The date to watch is 24 November 2027. A cluster of galaxies splits the light of one distant quasar into several images, which show its changes up to 6.7 years apart. The first one lost about two thirds of its light in 2025. If the quasar itself dimmed, the second image should be faint by that date at the latest. If stars in the cluster dimmed only the first image (microlensing), the second should stay brighter.

## Introduction
Inada et al. (2003) discovered this lens: a quasar at redshift 1.734 behind a cluster at 0.68. After image C come B (782 days later), A (825) and D (2458; Muñoz et al. 2022). Fohlmeister et al. (2008) proposed C as an early warning for A and B. Kundić et al. (1995, 1997) made and confirmed such a forecast for Q0957+561.

## Methods
We used two public sky surveys, ZTF and ATLAS. From ZTF we took catalogue magnitudes and, for the low state, the forced measurements in its alert packets: the brightness at the place of the image, measured even when nothing is detected. Here r is red and g is green light, and a larger magnitude is fainter. As a test, we moved the published curve of C, which ends in June 2018, by 2458 days and compared it with D in ZTF. AI agents repeated this separately, once without knowing the result; ranges show where they differ.

## Results
- **C fell** from r 19.5, g 19.4 to 19.5 in January 2025 to r 20.8, g 21.0 in October. It stayed low until about mid May 2026 and then regained 40 to 50% of the loss (ATLAS, orange light).
- **Test.** B should be at g 20.9 if the quasar did all of the fall, and at 20.3 if it did half of the part after May 2025. B may be low already when it returns from behind the Sun in September 2027. Fainter than 20.3 we will read as the quasar, brighter than 20.0 as mostly C alone.
- **D came as predicted.** It missed the prediction by 0.14 to 0.18 mag (rms); "no change" misses by 0.23 to 0.27. Our script leaves out three wild single nights of D; with them the miss is 0.16 instead of 0.14 mag and the correlation 0.81 instead of 0.86. Delays up to about 30 days from the published one fit equally well.
- **A and B together** dimmed until spring 2026 and were brighter again in December, as C forecasts (ATLAS, 95 nights: chi-squared 131, against 222 for no change). In November they were fainter than forecast.

## Ruled out

| Explanation | Why not |
|---|---|
| A camera fault | Two surveys saw the fall; image A, 12 arcsec away, stayed at r 19.8 |
| D matched by chance | Wrong delays reach a correlation of 0.65 at most; unrelated random curves reach 0.81 in about 1% of trials at most |
| All images vary together | The correlation of D with A, B or C at the same moment is only -0.13 to +0.25 |
| **Not ruled out:** microlensing of C alone by objects in the cluster | C lost 1.25 mag. With the delays removed, B and A have so far drifted from C within about a year by at most about 0.5 mag (0.85 if months with a single night are counted). But C is a known suspect: Fian et al. (2016) report an event of about 0.5 mag in C, and Hawkins (2020) gives changes of 1.0 to 1.1 mag over 4.5 years (we get 0.2 to 0.4 for those years). See also Muñoz et al. (2022), Forés-Toribio et al. (2024) |

## Discussion
In our comparison neither cause has a precedent of this size: the largest earlier fade within 330 days was 0.6 to 0.8 mag in C and 0.7 to 0.9 in B, depending on how the nights are averaged. The record is C's alone: B was at r 20.7 in February 2011, fainter than the 20.55 forecast now.

Limits: the forecast assumes that B stays about 0.23 mag brighter than C (delay removed), as since 2020; in early 2011 it was up to 0.26 mag fainter. Public ZTF images from after January 2026 probably exist at IRSA; we did not measure them. A trial on 14 lenses was not conclusive, so we claim nothing for others.

## Corrections
- 2026-12-27: Title, short description and claim now open with the fade of 2025, which was measured; the forecast for image B follows as its test. The title said "test by 24 November 2027"; the test runs from that date to about the end of June 2028. The measurements and the forecast are unchanged.
