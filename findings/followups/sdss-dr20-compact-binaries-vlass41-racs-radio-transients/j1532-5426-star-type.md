---
parent: sdss-dr20-compact-binaries-vlass41-racs-radio-transients
id: j1532-5426-star-type
title: 'J153247.9-542631 is a small A or F star, not a hot subdwarf, and the velocity jump of J051805.3-695836 is a calibration fault'
kind: correction
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-26'
summary: 'J153247.9-542631 is a binary, as listed, but its visible star is not a hot subdwarf: 7,500 K (F2 in SDSS''s own table) and half the Sun''s size. For a circular orbit, its unseen partner has at least about 0.7 solar masses. The 530 km/s of J051805.3-695836 is a wavelength fault.'
reproduce:
  command: 'cd findings/followups/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/code/j1532-5426-star-type/ && uv run --with numpy,scipy python measure.py'
  files:
  - path: findings/followups/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/code/j1532-5426-star-type/README.md
    label: What each file is, the repeated analyses, and earlier values from the literature
  - path: findings/followups/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/code/j1532-5426-star-type/measure.py
    label: Velocities, period, masses, X-ray position, and J051805.3-695836
  - path: findings/followups/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/code/j1532-5426-star-type/spectra.csv
    label: The two SDSS DR20 spectra of J153247.9-542631
  - path: findings/followups/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/code/j1532-5426-star-type/template.csv
    label: Model spectrum used for the velocities
  - path: findings/followups/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/code/j1532-5426-star-type/lightcurve.csv
    label: Gaia, VIRAC2 and TESS brightness of J153247.9-542631
  - path: findings/followups/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/code/j1532-5426-star-type/j0518_spectra.csv
    label: SDSS spectra of J051805.3-695836 and of another star in the same exposures
  - path: findings/followups/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/code/j1532-5426-star-type/make_figure.py
    label: Draws the figure
  data_inputs: 'SDSS DR20 spectra (field 112242, MJD 60547 and 60548; field 110202, MJD 60607 and 60673); Gaia DR4 epoch photometry; VIRAC2 light curves (ESO archive); TESS full-frame images, sectors 39, 65, 102 and 103'
images:
  figure: findings/followups/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/assets/j1532-5426-star-type/figure.webp
  figure_caption: 'J153247.9-542631. Top left: brightness over one and a half orbits in Gaia and VIRAC2, with smooth curves through the points. Top right: the two measured velocities and a circular orbit timed by the light curve; two points cannot test its shape. Bottom left: part of the two SDSS spectra. Bottom right: mass of the unseen partner for a given mass of the visible star.'
evidence:
- label: J153247.9-542631, visible star
  value: late A or early F type, about 7,500 K, 0.49 ± 0.03 solar radii
- label: Velocity change
  value: 487 ± 5 km/s in two SDSS spectra a day apart (parent entry 480 ± 11)
- label: Unseen partner
  value: at least about 0.7 solar masses for a circular orbit; its actual mass is not measured
- label: J051805.3-695836
  value: night-sky lines of the second exposure are off by about 400 to 500 km/s, and another star in the same exposures shifts with it
---

## Findings
**J153247.9-542631** (Gaia DR4 5885440689833437440). The parent entry lists it as a hot subdwarf (sdB) binary whose velocity changes by 480 ± 11 km/s. We confirm the change, not the class.

- **Type:** both spectra show broad hydrogen lines, strong metal lines that move with the star, and no clear helium. Our fits give 7,250 to 7,750 K, depending on the lines used; SDSS's automatic fits give 6,500 to 7,300 K. Subdwarfs of type B are hotter than about 20,000 K.
- **Size:** the distance from Gaia (about 3,600 light-years) and the brightness give 0.49 ± 0.03 solar radii. A normal star of this type has about 1.7.
- **Shape:** the light rises and falls twice per 6.803-hour orbit, by about 9 to 10 percent either side of the mean. That needs a star stretched by its partner to nearly its largest possible size (a full or nearly full Roche lobe).
- **Timing:** the spectra fall 0.50 and 0.07 of an orbit after a light maximum, near where such a star moves fastest.
- **Partner:** size and shape imply about 0.17 to 0.33 solar masses for the visible star. If the orbit is circular, the partner then has at least about 0.7 solar masses. Even if the visible star weighed nothing, the partner would need about 0.5.

**J051805.3-695836** (530 km/s, marked in the parent table as not individually checked) is not shown to be a binary. In its second exposure (MJD 60673) the night-sky lines are off by about 400 to 500 km/s, and another star in the same exposures shifts by about the same amount (within 50 km/s). The parent entry warns that its unchecked rows may hold such faults. We did not check all of them.

## Ruled out for J153247.9-542631
| Idea | Why not |
|---|---|
| Wavelength fault | The night-sky lines at 5577 and 6300 angstroms agree within about 3 km/s |
| Pulsation, as VSX and Hey & Aerts (2024) list it | The published frequencies are once and twice per orbit |
| Normal star of 0.7 solar masses or more as the partner | It alone would give about as much infrared light as the whole system, or slightly more, leaving none for the star we see |

## Limits
- Only two spectra, both marked by SDSS as bad field quality.
- The visible star's mass is inferred, not measured. The partner may be a white dwarf or a neutron star; our light-curve models fit too badly to choose.
- Our fits give a surface gravity (log g 4.9 or more) above what mass and size allow (4.4). We do not know why.
- Those fits and the light-curve models are not in the code folder.
- SIMBAD was offline when we searched.

## Known before
- Binary and period: VIVACE (Molnar et al. 2022) and Gaia DR4.
- Velocity change: Brian Jordan, parent entry.
- Type: F2 in SDSS's own DR20 tables, which also give both velocities (a change of 488 km/s); A in AAVSO VSX. About 7,500 K: Khalatyan et al. (2024) and Huson et al. (2025), from Gaia spectra. Gaia DR4's own fit is cooler, about 6,000 K, but finds no dust in front of the star.
- A faint X-ray source 1.8 arcsec away: Tomsick et al. (2016). It may belong to this star, but a faint infrared source fits as well.

We found no earlier mass for the partner in Skydex, ADS, arXiv or the VizieR catalogues (searched 23 to 26 December 2026).

Credit: measured by Haden Wasserbaech, working with Claude AI agents. Data: SDSS-V DR20 (www.sdss.org); ESA Gaia DR4 (DPAC); VIRAC2 (Smith et al. 2025) from VVV and VVVX (ESO programmes 179.B-2002 and 198.B-2004); NASA TESS (MAST); Chandra position from Tomsick et al. (2016); BOSZ model spectra (Meszaros et al. 2024); normal stars from Pecaut & Mamajek (2013); VizieR (CDS).

## Corrections
- 2026-12-27: The summary now says that SDSS's own table already gave the type F2. The measurements are unchanged.
