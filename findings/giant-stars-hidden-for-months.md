---
id: giant-stars-hidden-for-months
name: "Two giant stars whose light was hidden for months, Gaia19edi (96 percent of it) and Gaia20ees (two thirds)"
batch_count: 2
short_description: "Gaia and NEOWISE independently detected a giant star losing 96% of its light for months; a second lost two thirds"
claim: "Gaia and NEOWISE independently detected the red giant Gaia19edi losing about 96 percent of its visible light and nearly as much at 3.4 µm (2.9 to 3.5 mag) from August 2019 to April 2020; ordinary fine dust would hardly dim the infrared, so an opaque disc or thick dust clouds most likely hid it. A second giant, Gaia20ees, lost two thirds of its visible and half of its infrared light for at least 160 days of 2020 and went on pulsing meanwhile (Gaia, NEOWISE, ATLAS, ZTF)."
claim_type: characterization
kind: giant stars hidden by something in front of them
uat:
  - Late-type giant stars
  - Stellar occultation
  - Circumstellar matter
  - Long period variable stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-29"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/giant-stars-hidden-for-months/figure.webp"
  figure_caption: "Brightness of the two giants, in magnitudes below their normal light. Top: all years; the grey band is enlarged below. Middle: visible light. Bottom: infrared, with the Gaia points repeated in grey: both stars fade in the infrared nearly as deeply as in visible light. At the bottom of the left curve ATLAS also sees a star 2.5 arcseconds away, so its points lie too high. Open circles: too bright for NEOWISE to measure well."
coords:
  ra_deg: 262.009950
  dec_deg: -29.228147
  epoch_mjd: null
identifiers:
  - "Gaia19edi"
  - "AT 2019qeq"
  - "Gaia DR4 4059484139162110720"
  - "Gaia DR3 4059484139162110720"
  - "2MASS J17280237-2913412"
  - "AllWISE J172802.38-291341.1"
  - "TIC 89477324"
  - "Gaia20ees"
  - "AT 2020swk"
  - "Gaia DR4 4118696409339686528"
  - "Gaia DR3 4118696409339686528"
  - "2MASS J17520368-2105059"
  - "AllWISE J175203.68-210506.0"
summary_rows:
  - label: Gaia19edi
    value: "G 13.49 → 17.16"
    dim: "At the bottom from 18 August 2019 to 18 April 2020; 3.4 µm fades by 2.9 to 3.5 mag"
  - label: Gaia20ees
    value: "G 15.08 → 16.27"
    dim: "At the bottom from 8 April to 19 September 2020 or longer; 3.4 µm fades by 0.84 mag"
  - label: Repeats
    value: "none seen"
    dim: "ATLAS, to October 2026"
  - label: What hid them
    value: "not known"
    dim: "Most likely a disc or thick dust clouds; no spectra known to us"
reproduce:
  command: "python3 findings/code/giant-stars-hidden-for-months/verify.py"
  files:
    - path: findings/code/giant-stars-hidden-for-months/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/giant-stars-hidden-for-months/verify.py
      label: "Recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/giant-stars-hidden-for-months/stars.csv
      label: "The two stars: names, positions, brightness in quiet times, classes in catalogues"
    - path: findings/code/giant-stars-hidden-for-months/gaia.csv
      label: "Gaia G magnitudes (Gaia Science Alerts)"
    - path: findings/code/giant-stars-hidden-for-months/neowise.csv
      label: "NEOWISE single exposures at 3.4 and 4.6 µm"
    - path: findings/code/giant-stars-hidden-for-months/atlas.csv
      label: "Brightness of both stars in 694 ATLAS images"
    - path: findings/code/giant-stars-hidden-for-months/ztf.csv
      label: "ZTF g and r magnitudes of Gaia20ees"
    - path: findings/code/giant-stars-hidden-for-months/atlas_photometry.py
      label: "From the ATLAS images to the brightness"
    - path: findings/code/giant-stars-hidden-for-months/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/giant-stars-hidden-for-months/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "Gaia Science Alerts light curves; Gaia DR3 and DR4; NEOWISE single exposures, AllWISE and ZTF light curves (IRSA); Spitzer GLIMPSE; ATLAS images (NASA PDS Small Bodies Node, CATCH)"
credit:
  observed_by: "ESA Gaia; NASA NEOWISE; ATLAS; ZTF"
  measured_by: "Josh Ludan, with AI agents (Claude), from public light curves and images"
  found_by: "Gaia Science Alerts announced both fadings (2019 and 2020). Infrared depth, full light curves and reading: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; NEOWISE; ATLAS; ZTF"
  release: "Gaia Science Alerts, Gaia DR4; NEOWISE 2014 to 2024; ATLAS images in the NASA Planetary Data System; ZTF light curves at IRSA"
  usage_rules: "Public data. We acknowledge ESA Gaia, DPAC and the Photometric Science Alerts Team (http://gsaweb.ast.cam.ac.uk/alerts); cite NEOWISE and ZTF (IRSA), ATLAS and the NASA PDS Small Bodies Node"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "Gaia Science Alerts", "VSX (copy of 18 October 2026)", "VizieR (CfA)", "Gaia DR4 variability tables", "arXiv listing", "Zenodo", "GitHub", "web search", "Skydex"]
  result: "Known: the visible fadings, announced by Gaia Science Alerts (Gaia19edi = AT 2019qeq, 'more than 3 mag'; Gaia20ees = AT 2020swk, 'about 1 mag'). VSX lists the stars as a possible DY Persei star and as UXOR, Gaia DR4 as long-period variables. NASA ADS, asked on 25 December 2026, has only the two discovery reports. SIMBAD lists Gaia19edi as a possible long-period variable; it was not checked for Gaia20ees. Neither star is in the list of 76 long dimmings from Gaia DR4 (doi:10.5281/zenodo.24943346) or on Skydex (by position). Similar: gaia-dr4-long-dimming-giant on Skydex and the K giant of doi:10.5281/zenodo.25246799. Full log: findings/code/giant-stars-hidden-for-months/searches.json."
reported_to: "not yet"
---

## Plain-language summary

A red giant towards the centre of the Milky Way all but vanished for eight months in 2019 and 2020, then came back. Something large and opaque most likely moved in front of it, and in 2020 a second giant was partly hidden in much the same way.

## Introduction

Every 27 years a dark disc around an unseen companion covers the star epsilon Aurigae for 18 months (Kloppenborg et al. 2010). Other giants have been hidden more deeply, among them VVV-WIT-08 (97 %; Smith et al. 2021, arXiv:2106.05300), TYC 2505-672-1 (4.5 mag; Rodriguez et al. 2016) and Gaia17bpp (4.5 mag; Tzanidakis et al. 2023, arXiv:2306.12409). Near the Galactic centre many giants fade behind dust that is probably their own (Lucas et al. 2024, arXiv:2401.14471).

## Methods

Gaia Science Alerts announced both visible fadings in 2019 and 2020; this entry adds the infrared, the length, shape and reading. We put Gaia's public light curves next to those of NEOWISE and, for Gaia20ees, ZTF, and measured both stars in 694 public ATLAS images against steady stars in the same images.

## Results

| Star (RA, Dec) | At the bottom | Visible light | 3.4 µm | 4.6 µm | Seen by |
|---|---|---|---|---|---|
| Gaia19edi (262.00995, −29.22815) | 18 August 2019 to 18 April 2020 | G 13.49 → 17.16; 96 % lost | 2.9 to 3.5 mag | 2.1 to 2.6 mag | Gaia, NEOWISE, ATLAS |
| Gaia20ees (268.01535, −21.08503) | 8 April to 19 September 2020 or longer | G 15.08 → 16.27; two thirds lost | 0.84 ± 0.04 mag | 0.74 ± 0.05 mag | Gaia, NEOWISE, ATLAS, ZTF |

**Gaia19edi** faded smoothly from the winter of 2018/19 and was back by April 2021. From 57 percent of its light to the floor took about 160 days, the way back about 300. The star is too bright for NEOWISE in normal times, hence the range at 3.4 µm. But from both faint visits to August 2020, all well measured, it brightened by 1.51 and 1.77 mag at 3.4 µm and by 1.79 and 1.76 mag in G. Interstellar dust that takes 3.5 mag in G takes only about 0.2 mag there (Wang & Chen 2019). About a tenth of the light at 4.6 µm remained, as warm dust that stayed uncovered would explain.

**Gaia20ees** stayed at the bottom for at least 160 days and went on pulsing there, with waves of 0.1 to 0.2 mag that ATLAS and ZTF both show, about as strong as in other years; so the light that was left is most likely its own. The fading shrinks slowly with wavelength: 1.18 ± 0.05 mag in g, 1.04 ± 0.05 in r, 0.84 at 3.4 µm.

**Repeats.** ATLAS shows no second event in either star up to October 2026, so any repeat takes longer than six years.

**Classes.** VSX lists Gaia19edi as a possible DY Persei star, a carbon star behind its own soot; Gaia DR4 marks it as rich in oxygen instead, and soot would leave 3.4 µm much brighter. For Gaia20ees VSX has UXOR, a class of young stars; Gaia's coarse spectra show a giant of about 3,770 K.

## Discussion

What hid the stars is not known. In Gaia19edi it covered nearly the whole giant and was cooler than about 1,300 K, or more light would have been left at 3.4 µm: so dust, not another star. A disc around an unseen companion, as in epsilon Aurigae, fits both. Thick clouds thrown out by the giant itself fit Gaia19edi as well, which has warm dust and came back slowly. Gaia20ees could also be a long-period pair with an ordinary cool or dusty companion.

**What would settle it:** radial velocities over a few years, which would show a companion, and one infrared spectrum of each star for its type.
