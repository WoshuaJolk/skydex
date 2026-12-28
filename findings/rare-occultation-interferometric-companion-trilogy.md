---
id: rare-occultation-interferometric-companion-trilogy
name: "Three rare stellar systems: a 1,957-day dust occultation due again in early 2027, the companion of 18 Peg, and a mid-eclipse infrared brightening"
batch_count: 3
short_description: "A star that goes dark for a year is due again in 2027, plus a hidden companion and an eclipse that glowed in infrared"
subtitle: "Next year-long blackout: half-light 19 Feb 2027 (95% range 12 Feb to 22 Apr) · 18 Peg B = 1.72 Msun dwarf · W2 +23.7% during a 2018 eclipse"
claim: "Archival data identify three candidate rare systems: (A) Gaia DR4 6088716819028539008, an M2.5-M3 dwarf dimmed by dust to 3.67 +/- 0.11% of its optical flux for about 356 d every 1,956.8 d, with the sixth ingress predicted for 2027 February 19 if strictly periodic (95% range February 12 to April 22); (B) the companion of the B3 giant 18 Peg, resolved in archival VLTI/PIONIER data and weighed with Gaia DR4 at 1.72 +/- 0.05 (stat) +/- 0.04 (sys) solar masses, a luminous A/F dwarf and not a lone neutron star; and (C) a +23.7% (13.7 sigma) 4.6 um brightening of the known young dipper Gaia DR4 2082534881979041280 during its 2018 optical eclipse."
claim_type: new discovery
status: candidate
kind: rare-stellar-systems
uat:
  - Occultation
  - Circumstellar dust
  - Astrometric binary stars
  - Long baseline interferometry
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-23"
viewer: figure
images:
  figure: findings/assets/rare-occultation-interferometric-companion-trilogy/hero_rare_systems_trilogy.webp
  figure_caption: "Top: labelled geometry renders (A, C) and an 18 Peg sky-plane reconstruction (B). Bottom: real measurements"
  crosshair: false
  cutout_label: "Three rare systems: geometry renders above, real measurements below"
  scale_label: "Renders not to scale; 18 Peg positions to scale"
  cutouts:
    - src: findings/assets/rare-occultation-interferometric-companion-trilogy/hero_rare_systems_trilogy.webp
      label: "Overview: geometry renders (not to scale) and sky-plane reconstruction above the real measurements"
    - src: findings/assets/rare-occultation-interferometric-companion-trilogy/cena_1957d_blackout_forecast.webp
      label: "System A: 27 years of photometry, real VST images, folded eclipses, and the January-May 2027 forecast"
    - src: findings/assets/rare-occultation-interferometric-companion-trilogy/cena_early_fade_and_floor.webp
      label: "System A: the early fade of May 2016, the eclipse floor, the latest 2026 data and the forecast"
    - src: findings/assets/rare-occultation-interferometric-companion-trilogy/peg18_pionier_gaia_detection.webp
      label: "System B: PIONIER closure phases and visibilities, Gaia DR4 wobble, velocities, and the joint orbit of 18 Peg"
    - src: findings/assets/rare-occultation-interferometric-companion-trilogy/mid_eclipse_w2_flash_anatomy.webp
      label: "System C: WISE difference images, the 2018 optical eclipse, single exposures, and 180 control measurements"
coords: null
identifiers:
  - "Gaia DR4 6088716819028539008"
  - "VHS J132435.56-425103.4"
  - "2MASS J13243550-4251033"
  - "18 Peg"
  - "HD 209008"
  - "HIP 108612"
  - "Gaia DR4 2721401749600227200"
  - "Gaia DR4 2082534881979041280"
  - "ASASSN-V J201504.29+462719.9"
  - "ZTF18aboksfn"
summary_rows:
  - label: A. When to watch
    value: "Half-light 19 Feb 2027 if periodic (95% range 12 Feb to 22 Apr)"
    dim: "If the shallow fade of May 2016 repeats, the star is about 20% fainter on 19-30 January. Below half-light for about 356 d"
  - label: A. Position
    value: "201.148140, -42.851009 (J2017.5)"
    dim: "G = 19.25, i = 18.35; falls 3.59 mag to i near 21.9; galaxy 4.4 arcsec north"
  - label: A. Period
    value: "1,956.80 d (68% range 1,956.5-1,970.2 d)"
    dim: "eclipse 5 recovered 25.5 +/- 4.5 d later than eclipse 4; its ingress was not observed"
  - label: A. The star
    value: "M2.5-M3 dwarf at about 605 pc (no optical spectrum yet)"
    dim: "parallax 1.654 +/- 0.209 mas (bias-corrected), proper motion 11.4 mas/yr, M_G 10.0, M_Ks 6.5"
  - label: A. Latest check
    value: "Normal brightness through mid-July 2026"
    dim: "SPHEREx still bright 4-8 Aug 2026; no later constraining public data found as of 24 Dec 2026"
  - label: B. 18 Peg companion
    value: "1.72 +/- 0.05 +/- 0.04 solar masses"
    dim: "330.033100, +6.717450 (J2017.5) · 2,190 +/- 3 d orbit · 2.76 +/- 0.11% of the primary's H-band light"
  - label: C. Infrared brightening
    value: "4.6 um +23.7% (13.7 sigma), 3.4 um -8.1% (-5.2 sigma)"
    dim: "303.767915, +46.455527 (J2017.5) · 2018 May 18-20, G 2.76 mag fainter at the time"
credit:
  observed_by: "ESO (VST/OmegaCAM, MPG 2.2 m/WFI, VLT/VIMOS, VISTA; VLTI/PIONIER programs 093.C-0503, 109.23HT, 114.27FM); CTIO Mosaic and DECam (programs 2016B-0910, 2017A-0916, 2025A-259431); Las Cumbres Observatory; NASA SPHEREx; SkyMapper; ESA Gaia DR4; NASA WISE/NEOWISE; ZTF"
  prior_work: "18 Peg binary orbit: Irrgang et al. (2016); PIONIER observations and earlier detection limits: Frost et al. (2025). System C dipper and 2018 eclipse: Tzanidakis et al. (2025)"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "ESO, NOIRLab, Las Cumbres Observatory, Gaia DR4, IRSA WISE/NEOWISE and SPHEREx, ZTF and Optical Interferometry Database archives"
  release: "Public archival data, 1999-2026"
  usage_rules: "All inputs are public archive products."
known_check:
  date: "2026-12-24"
  sources:
    - "arXiv and web literature searches by name and identifier"
    - "AAVSO VSX, GCVS, ASAS-SN, ATLAS, Gaia DR3 variability, OGLE and TESS eclipsing-binary tables via VizieR (system A, 2026-12-23)"
    - "System A, 2026-12-24: SIMBAD (IDIA mirror, content to 2026-04-22), NED, live AAVSO VSX, TNS, VizieR, Crossref, arXiv, DataCite, Zenodo, Europe PMC, ESO and NOIRLab archives"
    - "Existing Skydex findings"
  result: "No earlier report found of the system A eclipses, of a resolved 18 Peg companion, or of the system C infrared brightening. System A: SIMBAD has no entry for the star within 15 arcsec; NED lists it as 2MASS J13243550-4251033 with no references; VSX and TNS have no object within 10 arcsec. Not completed: ADS full text and OpenAlex (no usable query) for all systems, and SIMBAD, NED and live VSX for systems B and C. Priority is therefore provisional."
reported_to: "not yet"
reproduce:
  command: "python3 findings/code/rare-occultation-interferometric-companion-trilogy/verify.py"
  files:
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/verify.py
      label: Recomputes fit quality, eclipse dates, predictions and infrared significances
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/catalog.csv
      label: Coordinates, identifiers, ephemerides and key measurements of the three systems
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/cena_photometry.csv
      label: "System A: 324 brightness measurements, including 14 flagged exclusions"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/cena_new_epochs.csv
      label: "System A: 14 later-added measurements, 2016-2026 (not in the published fit)"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/cena_decam_eclipse_frames.csv
      label: "System A: 16 single DECam frames taken during the eclipse, 4-8 January 2017"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/verify_new_epochs.py
      label: "System A: checks the later-added measurements (standard library only)"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/cena_fits.csv
      label: "System A: best periodic fit and 300 bootstrap fits"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/cena_timing_fit.json
      label: "System A: fit with a separate time shift per eclipse"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/peg18_pionier.csv
      label: "System B: calibrated closure phases and squared visibilities"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/peg18_positions.csv
      label: "System B: measured and predicted companion positions"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/peg18_gaia_transits.csv
      label: "System B: Gaia DR4 along-scan positions per transit"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/peg18_bestfit.json
      label: "System B: best-fit joint orbit"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/w2_difference_photometry.csv
      label: "System C: two-star difference photometry for 11 same-season visits"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/w2_field_controls.csv
      label: "System C: 18 field stars measured the same way"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/w2_exposures.csv
      label: "System C: 26 single exposures of the 2018 May visit"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/w2_neowise_visits.csv
      label: "System C: infrared visit medians, 2014-2024"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/w2_optical_eclipse.csv
      label: "System C: Gaia and ZTF photometry around the 2018 eclipse"
  repo: null
  data_inputs: "Public ESO, NOIRLab, Las Cumbres Observatory, Gaia, IRSA, ZTF and Optical Interferometry Database archives"
---

## Plain-language summary

A faint red star in the direction of the galaxy Centaurus A goes almost completely dark for about a year, then shines normally for more than four years. The cycle repeats every 5.4 years. The next blackout should reach half brightness around 19 February 2027 (95% range 12 February to 22 April), and a shallow fade may begin in January. We also report the hidden companion of the bright star 18 Pegasi, seen directly in archival data, and a young star that brightened in the infrared while dust blocked its visible light.

**Weak points of the system A forecast, read first.**

- **The January fade rests on two nights.** On 3 and 14 May 2016 one telescope found the star at 80 ± 5% and 78 ± 6% of normal, 30 and 19 days before the time that matches the predicted half-light. If that repeats, the star will be about 20% fainter on 19–30 January 2027.
- **The date assumes a strict period.** The steep drop itself was caught only once, in May 2000. The last eclipse ended 25.5 ± 4.5 days late, and its start was not seen.
- **No spectrum exists**, so the star's type comes from colours, distance and motion.
- **No resolved image after 30 May 2026** was found. Later data are blended or have low resolution, so today's brightness is not known.

## Introduction

Long dusty eclipses, unseen companions and infrared echoes each probe material that is normally invisible around stars. All three signals here were already sitting in public archives.

## Methods

**A:** 310 optical and infrared measurements (1999–2026) were fitted with a periodic dust-extinction model, with dates from 300 block-bootstrap fits. Data added later test that fit and are not part of it. **B:** 480 PIONIER closure phases and visibilities from eight nights were fitted jointly with 85 Gaia DR4 transits and 94 velocities. **C:** WISE images were differenced against ten same-season visits while fitting the neighbour 9.1″ away; 18 field stars supplied 180 control measurements.

## Results

| System | RA, Dec (J2017.5) | Key result |
|---|---|---|
| A. Gaia DR4 6088716819028539008 | 201.148140, −42.851009 | P = 1,956.80 d; half-light width 356 d; optical floor 3.67 ± 0.11% |
| B. 18 Peg (HD 209008) | 330.033100, +6.717450 | M₂ = 1.72 ± 0.05 ± 0.04 M☉; P = 2,190 ± 3 d; a = 16.33 ± 0.12 mas |
| C. Gaia DR4 2082534881979041280 | 303.767915, +46.455527 | 4.6 µm +23.7% (13.7σ); 3.4 µm −8.1% (−5.2σ) |

**A:** Half-light ingress is predicted for 2027 February 19 (95% range February 12 to April 22). Eclipse 5 recovered 25.5 ± 4.5 d later than eclipse 4 (5.6σ). Its ingress fell in a data gap (6 July 2021 to 28 January 2022), so this is a delay of the recovery only; a dust column about 1.5 times larger fits equally well. If it was a true delay, a repeat gives March 16–25. Sixteen DECam frames from 4–8 January 2017 support a deep floor. The median is 3.81% of normal in seven i frames and 2.52% in nine g frames; the g signal is weak. A second reduction of the same data gives 3.3 ± 0.3% in i, and an [independent catalogue check](findings/followups/rare-occultation-interferometric-companion-trilogy/cena-opacity-vs-delay.md) by @uson1x gives about 5%, so the floor is uncertain by one to two percentage points. The VST frames gave 3.66 to 4.39%. Recovery had begun by 19 March 2017 (13 ± 1%). The fit does not predict the fade of May 2016. **B:** The companion lowers PIONIER χ² from 826 to 172, and Gaia plus velocities alone predict all five measured positions (χ² ≤ 4.4 for two degrees of freedom). Its light matches an A/F dwarf and excludes a lone neutron star or white dwarf. **C:** No control reached the target's 4.6 µm change (maximum +3.6%).

## Discussion

**A:** The parallax (1.654 ± 0.209 mas) and proper motion (11.4 mas/yr) rule out a red giant: any giant bright enough to match would lie beyond 12 kpc and move faster than 600 km/s. The colours and M_Ks = 6.5 fit an M2.5–M3 dwarf. Eclipses 2 and 3 are thinly sampled, though @uson1x found eclipse 3 at about 4.6% of normal in [VLT frames from August 2011](findings/followups/rare-occultation-interferometric-companion-trilogy/cena-fors2-eclipse.md), and the occulter could be a warped disk, a dust stream or a clump. Spectra are needed in January 2027, with weekly resolved imaging from now to mid-May; an unrelated background galaxy 4.4″ north (z ≈ 0.11 in NED) demands good seeing. **B:** Three epochs test the orbit but cannot locate the companion alone, and the velocities need instrument offsets or a slow drift. **C:** The 2018 eclipse was a series of dips from February to July, and the infrared visit sampled two days of it. The brightening lasted between 1.8 and 361 days, so "flash" is unproven; warm dust (490–930 K) and CO gas both fit. Panels A and C of the overview are illustrative renders, not images.

## Corrections

- 2026-12-28: system A gained 14 later measurements, 16 single DECam frames, the shallow fade of May 2016 and a list of weak points. Eclipse 5 is now described as ending late, because its start was not observed. The fit, the period and the predicted date range did not change.
