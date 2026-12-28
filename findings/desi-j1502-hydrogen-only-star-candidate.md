---
id: desi-j1502-hydrogen-only-star-candidate
name: DESI J1502+3505
batch_count: 19
short_description: "Under 1/100,000 of the Sun's iron, confirmed with 12 hours of public Keck spectra; only eight such stars are published"
claim: "DESI J1502+3505 (Gaia DR3 1291694165683973248, G = 17.9) has less than 1/100,000 of the Sun's iron on the usual one-dimensional scale. Adam Burgasser's team had already observed it with Keck; we picked it independently from DESI DR1 and measured their public spectra, 18 exposures: [Fe/H] < -5.0 (3 sigma), with calcium ([Ca/H] = -4.65 +/- 0.2) and carbon ([C/H] = -1.7 +/- 0.3) clearly detected. Three more of our 19 candidates are confirmed the same way: DESI J1222+4525 ([Fe/H] < -4.7, [Mg/H] = -3.3), DESI J0838+7241 ([Fe/H] = -4.3) and DESI J0443-0735 ([Fe/H] = -4.05)."
claim_type: independent discovery, confirmed with public spectra that another team took first
kind: ultra-metal-poor-star
uat:
- Population II stars
- Metallicity
- Milky Way stellar halo
- Stellar abundances
moving: false
hunt: atypical-chemical-abundances
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: '2026-12-24'
viewer: figure
images:
  figure: findings/assets/desi-j1502-hydrogen-only-star-candidate/keck-rainbow.svg
  figure_caption: "Real spectra cut into 36 strips, violet at the top and red at the bottom: first the Sun, then DESI J1502+3505 and DESI J1222+4525 as the Keck telescope recorded them. Almost every dark line is an element taking out its colour, in the Sun mostly iron. Black bars were not recorded, and faint marks in the red come from our own air."
  survey: legacy
  fov_arcsec: 60
coords:
  ra_deg: 225.569737
  dec_deg: 35.094274
  epoch_mjd: null
identifiers:
- Gaia DR3 1291694165683973248
- DESI DR1 TARGETID 39632981471529103
- DESI J1222+4525 = Gaia DR3 1544756391838859392 = TARGETID 39633174799583191
- DESI J0838+7241 = Gaia DR3 1122356631839921664 = TARGETID 39633510805276798
- DESI J0443-0735 = Gaia DR3 3187721948248989184 = TARGETID 39627605124582200
- DESI J0028-0151 = Gaia DR3 2541049677634443392 = TARGETID 39627742567727307
summary_rows:
- label: iron
  value: "[Fe/H] < -5.0"
  dim: "3 sigma; under 1/100,000 of the Sun"
- label: calcium
  value: "[Ca/H] = -4.65"
  dim: "+/- 0.2; about 1/45,000 of the Sun"
- label: carbon
  value: "[C/H] = -1.7"
  dim: "+/- 0.3; about 1/50 of the Sun"
- label: temperature
  value: "6,400 K"
  dim: "+/- 100 K"
- label: velocity
  value: "-287 km/s"
  dim: "+/- 1 km/s"
- label: also confirmed
  value: "3 stars"
  dim: "J1222+4525, J0838+7241, J0443-0735"
viewer_data: {}
reproduce:
  command: python3 findings/code/desi-j1502-hydrogen-only-star-candidate/keck_lines.py
  files:
  - path: findings/code/desi-j1502-hydrogen-only-star-candidate/README.md
    label: Selection, Keck reduction, columns and checks
  - path: findings/code/desi-j1502-hydrogen-only-star-candidate/keck_lines.py
    label: Repeats the Keck measurements in seconds (numpy only)
  - path: findings/code/desi-j1502-hydrogen-only-star-candidate/keck_j1502.csv
    label: Summed Keck spectrum of DESI J1502+3505
  - path: findings/code/desi-j1502-hydrogen-only-star-candidate/keck_j1222.csv
    label: Summed Keck spectrum of DESI J1222+4525
  - path: findings/code/desi-j1502-hydrogen-only-star-candidate/keck_j0838.csv
    label: Summed Keck spectrum of DESI J0838+7241
  - path: findings/code/desi-j1502-hydrogen-only-star-candidate/keck_j0443.csv
    label: Summed Keck spectrum of DESI J0443-0735
  - path: findings/code/desi-j1502-hydrogen-only-star-candidate/keck_exposures.csv
    label: The 30 Keck exposures with their archive numbers
  - path: findings/code/desi-j1502-hydrogen-only-star-candidate/keck_templates.csv
    label: Where the model has iron and CH lines, and how deep
  - path: findings/code/desi-j1502-hydrogen-only-star-candidate/keck_profiles.csv
    label: Model shapes of the calcium, magnesium and iron lines
  - path: findings/code/desi-j1502-hydrogen-only-star-candidate/keck_element_limits.csv
    label: Limits for 17 elements in J1502+3505 and the shifts from realistic models
  - path: findings/code/desi-j1502-hydrogen-only-star-candidate/keck_models.jl
    label: How those models were computed
  - path: findings/code/desi-j1502-hydrogen-only-star-candidate/measure.py
    label: Fetches the 26 public DESI spectra and repeats the first selection
  - path: findings/code/desi-j1502-hydrogen-only-star-candidate/stars.csv
    label: All 26 stars with ids, positions, DESI limits and Keck results
  - path: findings/code/desi-j1502-hydrogen-only-star-candidate/calcium_curves.csv
    label: Calcium K strength predicted by the models
  - path: findings/code/desi-j1502-hydrogen-only-star-candidate/model_spectra.jl
    label: How the model spectra were made
  repo: null
  data_inputs: "Keck Observatory Archive, HIRES programmes U277 and U278, https://koa.ipac.caltech.edu; DESI DR1 (iron) healpix coadds and the DR1 Milky Way Survey catalogue, https://data.desi.lbl.gov/public/dr1/"
credit:
  observed_by: "Keck/HIRES: Adam Burgasser and team (programmes U277 and U278), who chose and observed these four stars first. DESI Collaboration for the survey spectra"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic), independently; the Keck team had selected these four stars earlier"
data:
  survey: DESI, Keck/HIRES
  release: DESI DR1, Keck Observatory Archive
  usage_rules: "Public data. DESI DR1 is CC BY 4.0. KOA, Keck, DESI and Gaia acknowledgements apply and are given in the README. Solar spectrum in the moving picture: R. L. Kurucz (2005)."
known_check:
  date: '2026-12-25'
  sources:
  - Keck Observatory Archive and about 40 other archives, by position
  - SAGA and JINAbase compilations of metal-poor stars
  - SIMBAD, 4 arcsec around every star
  - VizieR, all catalogues within 2.5 arcsec
  - OpenAlex full-text search for every Gaia and DESI identifier
  - arXiv and Zenodo searches for metal-poor stars in DESI DR1 and for the Keck programme
  - All Skydex entries of 2026-12-24
  result: "Adam Burgasser's team selected J1502+3505, J1222+4525, J0838+7241 and J0443-0735 before us and observed them with Keck in November 2024 and May 2025 (programme title: Chemical Compositions of Ultra Metal-Poor Stars from DESI). The spectra became public in 2026. We found no paper with results for these stars, and the team may publish its own. DESI's early data gave J1222+4525 [Fe/H] = -3.17 +/- 0.10 (VizieR J/ApJS/273/19). Seven of the 26 stars were already published, and they are marked in the table. Of the other 19, only J1222+4525 had a published value below -3 from a spectrum. Pristine calcium photometry gives J1426+5201, J0946-0340, J1228+4912, J1632+0612 and J0006+2724 -3.6 to -4.0, in line with ours, and higher values for others, including J1502+3505 (about -2.9)."
reported_to: not yet
---

## Plain-language summary

The first stars were made of hydrogen and helium, and almost every star since carries metals they made. Twelve hours of light collected by the Keck telescope now show that DESI J1502+3505 has less than 1/100,000 of the Sun's iron on the usual scale, which suggests that only one or a few early supernovae had enriched the gas it formed from.

## Introduction

Only eight stars are published with iron, or a limit on iron, below 1/100,000 of the Sun, and each one is thought to record what a very early supernova threw out. We independently picked DESI J1502+3505 and 18 other candidates in low-resolution DESI spectra, which cannot see lines this weak. Adam Burgasser's team had already observed four of the 19 at high resolution with the HIRES spectrograph on the Keck I telescope, and those spectra are now public.

## Methods

**Selection.** We fitted 64,687 DESI DR1 spectra with our own model spectra and kept stars whose calcium K line is below the model for 1/3,000 of the Sun even after adding 3 sigma. The search returned seven published extreme stars, such as J0023+0307 and DESI 1917, without being told about them.

**Keck.** We reduced all 30 exposures with PypeIt, set the speed scale with the oxygen lines of our own air, and compared the result with Korg model spectra. Iron and carbon were measured from all their lines at once, and the error is the scatter of the same measurement at wrong speeds, where these lines should not appear.

**Checks.** For J1502+3505 the line list, speed, line width and noise rule were fixed before we looked; the measurement of all iron lines together was added later. Fake iron lines put into the raw images came back at 99% of their strength. A second analysis with separate code, given the spectra without names, agreed, and it caught the fake iron we had hidden in a third spectrum. Two published stars that Keck observed with the same set-up, G64-12 and J0815+4729, came out within 0.3 of their published iron, calcium, magnesium or carbon where our models reach.

## Results

![Mean absorption line of four elements in the four stars, at each star's own speed. Black: Keck spectra (calcium: one line). Blue curve: model, not drawn for calcium. Blue shading: absorption at the star's speed. Grey panels: nothing secure.](findings/assets/desi-j1502-hydrogen-only-star-candidate/fingerprint.webp)

| Star | Temperature (K) | Speed (km/s) | [Fe/H] | [Ca/H] | [Mg/H] | [C/H] |
|---|---:|---:|---:|---:|---:|---:|
| **DESI J1502+3505** | 6,400 | -287 | < -5.0 | -4.65 | < -4.5 | -1.7 |
| **DESI J1222+4525** | 6,280 | -51 | < -4.7 | < -4.4 | -3.3 | < -2.3 |
| DESI J0838+7241 | 6,420 | -258 | -4.3 | -3.8 | -4.1 | < -2.5 |
| DESI J0443-0735 | 5,460 | +170 | -4.05 | -3.7 | -3.5 | -3.7 |

Limits in the table are 3 sigma. Errors are about 0.1, 0.2 for calcium in J1502+3505 and 0.3 for carbon, mostly from the temperature.

- **J1502+3505.** The calcium K line stands out at 17 sigma and the carbon-hydrogen band at 12 sigma, and each night shows both. All iron lines together give 0.07 +/- 0.27 of the strength expected at 1/100,000 of the Sun, so the limit is -5.06 from noise alone and -5.0 with the temperature error. Fourteen more elements are not seen either; the tightest limits are [Al/H] and [Mg/H] < -4.5, [Sr/H] < -4.3 and [Cr/H] < -4.1. Lithium is below A(Li) = 2.0, less than the 2.2 that old warm stars normally show, as in other stars this poor in iron. Compared with iron, carbon is more than about 1,000 times as plentiful as in the Sun, as in most stars this poor in iron.
- **What made J1502+3505.** Of 17,640 published models of exploding first stars (Heger and Woosley 2010) only one fits all these numbers, and 6 to 9 fit after the shifts for realistic models. Models in which a weak explosion swallows nearly all its iron fit more easily, mostly for stars of 55 to 75 Suns. This rests on two measured elements and 11 limits. A later test with more kinds of explosions (follow-up of 2026-12-27) finds that the preferred mass changes with the carbon scale, so the mass is not known.
- **J1222+4525.** Three magnesium lines (26 sigma) but no secure iron, only a hint of 1 to 2.5 sigma depending on the method. Compared with iron, magnesium is at least 20 times as plentiful as in the Sun, far beyond ordinary supernova debris. One explanation is a first-generation star that exploded and then swallowed most of its own iron.
- **J0838+7241 and J0443-0735** have measured iron, about 1/20,000 and 1/11,000 of the Sun's.

![Top: calcium K strength against temperature for the stars in the DESI search, with the 19 new candidates and 7 published stars. Bottom left: the calcium K region of J1502+3505 beside two known stars. Bottom right: the carbon band of J0028-0151.](findings/assets/desi-j1502-hydrogen-only-star-candidate/calcium.webp)

The other 15 candidates were picked from the calcium line in DESI alone. Their iron lines, measured later, average [Fe/H] = -4.2 +/- 0.2 (follow-up of 2026-12-27). J1426+5201 is confirmed at -4.2. J1610+0419, J1215-0532 and J0229+0220 have more iron than their calcium suggested and are the weakest candidates. J0028-0151 has [C/H] about -0.5, the same pattern as DESI 1917, but its iron is only known to be below -3.4. The calcium limits of all 15 are in `stars.csv`.

## Discussion

All values use one-dimensional models in equilibrium, the usual scale for such stars. More realistic models (three-dimensional, out of equilibrium) raise iron by about 0.6 for every star of this kind, which would put J1502+3505 below about -4.4. They raise the magnesium limit by 0.2 to 0.3, leave lithium unchanged and lower calcium by 0.1 to 0.2. Carbon is the least certain: three-dimensional models lower it by 0.6 to 1.0, which would leave carbon some 50 times or more overabundant against iron, while lines of atomic carbon in J0815+4729 point 0.6 the other way (arXiv:2608.26731). Part of J1222+4525's calcium line comes from gas between the stars, so we give only a limit; the calcium lines near 8,542 A would settle it.

## Corrections

- 2026-12-27: Iron lines of the 15 other candidates measured (see the follow-up). Three of them look weaker than first claimed, and the preference for a first star of 55 to 75 Suns is withdrawn.
- 2026-12-25, later: Limits for all elements, the shifts from realistic models and the comparison with explosion models were added. A fit of the full shape of the calcium K line gives [Ca/H] = -4.8 +/- 0.15, in line with -4.65 +/- 0.2 above.
- 2026-12-25: The first version, a day earlier, rested on DESI spectra alone and gave J1502+3505 as a candidate with [Fe/H] < -4.4. Public Keck spectra now replace the DESI values for four stars. The temperature of J1502+3505 went from 6,270 to 6,400 K with Gaia DR4 and its speed from -279.8 to -287 km/s. Most of the calcium DESI saw in J1222+4525, and about a quarter of it in J0946-0340, is gas between the stars. J0443-0735 has slightly more carbon than our DESI limit allowed.
