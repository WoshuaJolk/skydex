---
id: two-white-dwarfs-hydrogen-changes-with-rotation-j0853-0022-j0802-0936-hendrik
name: 'Two known white dwarfs show changing hydrogen lines as they rotate: J0853-0022 (5.888 h) and J0802+0936 (9.63 h)'
short_description: 'Hydrogen changes by 12 sigma in J0853-0022, helium probably the opposite way; J0802+0936 rests on five spectra'
claim: 'The DAB white dwarf WDJ085307.38-002203.89 shows hydrogen lines that change between about 10 and 28 percent depth over its 5.88792-hour rotation, in 27 spectra from 2010 to 2022. The equivalent width of H beta grows from 9.5 +- 0.4 to 17.3 +- 0.5 Angstrom between two SDSS-V nights. Helium runs opposite (correlation -0.61), which points to a star with two different faces. In the hotter white dwarf WDJ080218.38+093641.79 hydrogen rises and helium falls from one night to the next, at 4 sigma each; its period is probably 9.63 hours. No earlier report of changing lines was found for either star.'
claim_type: discovery
status: candidate
kind: 'white dwarf with a surface that is not uniform'
uat:
- White dwarf stars
- Stellar rotation
- DB stars
- Stellar surfaces
- Spectroscopy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/two-white-dwarfs-hydrogen-changes-with-rotation-j0853-0022-j0802-0936-hendrik/j0853_field.jpg
  figure: findings/assets/two-white-dwarfs-hydrogen-changes-with-rotation-j0853-0022-j0802-0936-hendrik/j0853_spectra_and_rotation.webp
  cutouts:
  - src: findings/assets/two-white-dwarfs-hydrogen-changes-with-rotation-j0853-0022-j0802-0936-hendrik/j0802_spectra_and_rotation.webp
    label: 'J0802+0936: spectra of both sides, line depths and brightness over one turn'
  - src: findings/assets/two-white-dwarfs-hydrogen-changes-with-rotation-j0853-0022-j0802-0936-hendrik/j0802_field.jpg
    label: 'J0802+0936 in the Legacy Surveys, 60 arcsec wide, north up'
  cutout_label: 'J0853-0022, Legacy Surveys, north up. The box marks the white dwarf'
  fov_arcsec: 60
coords:
  ra_deg: 133.28067
  dec_deg: -0.36777
  epoch_mjd: 59200
identifiers:
- 'WDJ085307.38-002203.89'
- 'Gaia DR4 3074374016095070464'
- 'WDJ080218.38+093641.79'
- 'Gaia DR4 3147092618484882688'
summary_rows:
- label: 'J0853-0022 (133.28067 -0.36777), H beta'
  value: '9.5, 13.4 and 17.3 Angstrom'
  dim: 'three SDSS-V nights in 2020/21, errors 0.4 to 0.5; first to last 11.9 sigma'
- label: 'J0853-0022, helium'
  value: 'opposite to hydrogen, about 3 sigma from the nights'
  dim: '4.6 sigma between the hydrogen-poor and hydrogen-rich exposures in the search'
- label: 'J0853-0022, period'
  value: '5.88792 hours'
  dim: 'found on its own in Gaia DR4 and in ZTF g; half and double period fit much worse; already listed in another Skydex entry'
- label: 'J0853-0022, blind test'
  value: 'hydrogen 0.261 +- 0.017 measured, 0.269 predicted'
  dim: 'DESI spectrum of January 2022 that was not used for the fit'
- label: 'J0802+0936 (120.57658 +9.61158), H gamma'
  value: '-0.3 +- 0.8 to 3.6 +- 0.5 Angstrom in one day'
  dim: 'He I 4471 falls from 4.7 +- 0.6 to 1.4 +- 0.4; both nights flagged as bad field quality'
- label: 'J0802+0936, period'
  value: '9.6305 hours, probable'
  dim: 'from ZTF and Gaia together; Gaia alone does not find it'
reproduce:
  command: uv run --with numpy python findings/code/two-white-dwarfs-hydrogen-changes-with-rotation-j0853-0022-j0802-0936-hendrik/reproduce.py
  files:
  - path: findings/code/two-white-dwarfs-hydrogen-changes-with-rotation-j0853-0022-j0802-0936-hendrik/reproduce.py
    label: 'Measures the lines in the nightly spectra and folds the exposures on the rotation'
  - path: findings/code/two-white-dwarfs-hydrogen-changes-with-rotation-j0853-0022-j0802-0936-hendrik/nights.csv
    label: 'SDSS-V BOSS spectra, 4180 to 5010 Angstrom, one per star and night'
  - path: findings/code/two-white-dwarfs-hydrogen-changes-with-rotation-j0853-0022-j0802-0936-hendrik/exposures.csv
    label: 'Hydrogen and helium depth for each spectrum of both stars'
  repo: null
  data_inputs: 'SDSS DR17 and SDSS-V DR20 BOSS spectra, DESI DR1 spectra, Gaia DR4 epoch photometry, ZTF light curves'
credit:
  observed_by: 'SDSS; SDSS-V; DESI; ESA/Gaia/DPAC; ZTF; Legacy Surveys (images)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), in a comparison of repeated spectra of white dwarfs with both hydrogen and helium'
data:
  survey: 'SDSS, DESI, Gaia, ZTF'
  release: 'SDSS DR17 and DR20, DESI DR1, Gaia DR4'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror'
  - 'Montreal White Dwarf Database'
  - 'VSX'
  - 'OpenAlex, arXiv and Zenodo'
  result: 'Both are known white dwarfs. The 5.888-hour period of J0853-0022 is already in the table of the Skydex entry white-dwarf-slow-waves-cooling-age, and the star is a comparison star in magnetic-white-dwarf-lines-between-exposures; neither describes changing hydrogen or helium. J0802+0936 was only listed by position.'
reported_to: not yet
---

## Plain-language summary

A white dwarf is the burnt-out core of a star. Its surface is usually covered by one element, hydrogen or helium. These two stars seem to carry both, unevenly spread. As they turn, the lines of hydrogen in their light grow and shrink. In J0853-0022 this repeats every 5.9 hours. The first clear case of a white dwarf with two faces, nicknamed Janus, was described in 2023, and only a handful are known.

## Methods

Repeated SDSS, SDSS-V and DESI spectra of white dwarfs that show hydrogen and helium at once were compared. I then measured the SDSS-V nights again from the archive files with separate code: equivalent width against a straight line through both sides, with errors scaled to the scatter there. The period of J0853-0022 was searched without the spectra, in Gaia and ZTF.

## Results

- **J0853-0022, hydrogen.** H beta, H gamma and H alpha all change, by 11.9, 13.2 and 6.4 sigma between the nights of 17 December 2020 and 6 February 2021, which cover opposite parts of the rotation. The brightness of the spectra stays the same within 4 percent.
- **J0853-0022, helium.** Three of four helium lines go the other way, each by only 1.5 to 2.4 sigma.
- **J0802+0936.** H gamma rises by 4.1 sigma and He I 4471 falls by 4.5 sigma. Two DESI nights fit the same rotation.
- **Comparison.** Of 85 other blue sources from the same nights as J0853-0022 and 15 from those of J0802+0936, none shows hydrogen and helium changing in opposite directions by more than 3 sigma.

Output of the script:

```
J0853 59200 H beta 9.5 +- 0.4 A, H gamma 7.5 +- 0.4 A, He I 4471 2.5 +- 0.3 A
J0853 59250 H beta 13.4 +- 0.5 A, H gamma 10.8 +- 0.4 A, He I 4471 2.2 +- 0.3 A
J0853 59251 H beta 17.3 +- 0.5 A, H gamma 15.4 +- 0.4 A, He I 4471 1.6 +- 0.3 A
J0802 60293 H beta 1.8 +- 1.0 A, H gamma -0.3 +- 0.8 A, He I 4471 4.7 +- 0.6 A
J0802 60294 H beta 5.1 +- 0.7 A, H gamma 3.6 +- 0.5 A, He I 4471 1.4 +- 0.4 A
J0853 H beta: 59200 to 59251 changes by +11.9 sigma
J0853 H gamma: 59200 to 59251 changes by +13.2 sigma
J0853 He I 4471: 59200 to 59251 changes by -2.0 sigma
J0802 H beta: 60293 to 60294 changes by +2.7 sigma
J0802 H gamma: 60293 to 60294 changes by +4.1 sigma
J0802 He I 4471: 60293 to 60294 changes by -4.5 sigma
J0853: 27 spectra, correlation of hydrogen and helium -0.61
  hydrogen: half amplitude 8.0 %, highest at phase 0.16, chi2 403 constant, 121 with rotation
  helium: half amplitude 2.4 %, highest at phase 0.54, chi2 63 constant, 48 with rotation
J0802: 5 spectra, correlation of hydrogen and helium -0.96
```

## Limits

- The opposite run of helium in J0853-0022 is much weaker than the change of hydrogen. Uneven temperature could cause part of it.
- J0802+0936 has only five spectra, and SDSS-V marks both nights as bad field quality.
- No magnetic field has been measured in either star.

## Confidence

- **Hydrogen changes with rotation in J0853-0022:** very high.
- **Helium opposite to hydrogen in J0853-0022:** medium to high.
- **J0802+0936 is a star of the same kind:** medium.

## What would help

Spectra over one full turn with a large telescope, about six hours for J0853-0022 and ten for J0802+0936, and a measurement of the magnetic field.

## Corrections

- **2026-12-30:** J0853-0022: an independent check confirms the opposite change of helium at 12 sigma with a joint model of several lines, in He I 4026, 4472 and 4922 and in all three observing periods. Hydrogen is strongest 0.12 turns before the star is brightest. The lines show no magnetic splitting, which excludes a field above about 1 million gauss in a simple model.
