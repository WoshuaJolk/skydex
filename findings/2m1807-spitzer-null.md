---
id: 2m1807-spitzer-null
name: "2M1807+5015: the 2018 dip, and a search for small planets"
short_description: "A previously reported 2018 dip coincides with an image blur; no repeating transits found."
claim: "The single 2018 transit candidate of the L1.5 dwarf 2MASS J18071593+5015316 coincides with a half-hour blur of its Spitzer image that predicts 1,600 to 2,500 ppm of the 2,700 to 2,900 ppm dip, so the dip neither requires a planet nor rules one out. In 337 hours of data no transit repeats; a planet whose transits repeat on time and do not just graze the star would have been found 90 % of the time above 0.34 Earth radii at 0.20 to 0.36 days, rising to 0.67 at 3.9 to 7.2 days."
claim_type: null-result
kind: "exoplanet transit search"
uat: ["Transit photometry", "L dwarfs", "Exoplanets", "Infrared photometry"]
moving: false
discoverer: "Mary Anne Limbach (@MaryAnneLimbach)"
discovered_date: "2026-12-28"
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  scale_label: '10" (~146 AU)'
  figure: null
  figure_caption: null
coords:
  ra_deg: 271.816608
  dec_deg: 50.258068
  epoch_mjd: 58447.01
identifiers:
  - "2MASS J18071593+5015316"
  - "2M1807+5015"
  - "Gaia DR3 2123161836616023296"
summary_rows:
  - {label: "2018 dip, read as a transit", value: "2,900 (+620, −660) ppm, 0.59 Earth radii"}
  - {label: "Dip that the blur predicts", value: "1,600 to 2,500 ppm"}
  - {label: "Left over in the three light curves", value: "0 to 1,800 ppm, each ± 600 to 800; under 3σ"}
  - {label: "Largest planet that could hide in the blur", value: "about 0.7 Earth radii (3σ)"}
  - {label: "Transiting planets found 90 % of the time", value: "above 0.34 (0.20–0.36 d), 0.42 (0.66–1.2 d), 0.67 (3.9–7.2 d) Earth radii"}
  - {label: "Data searched", value: "337 of 381 hours, without the 2018 dip; periods 0.2 to 13 days"}
  - {label: "Strongest repeating signal", value: "3.554 d, S/N 6.0; noise does as well in 8 to 71 % of searches"}
  - {label: "Rotation period", value: "1.7025 ± 0.0003 h"}
viewer_data:
  plot:
    mode: timeseries
    x_label: "Minutes from BJD TDB 2458447.5095"
    y_label: "Flux change (ppm)"
    y_ref: 0
    series:
      - label: "Measured flux, light curve A (11-minute means)"
        points: [[-177.9, -1159, 619], [-167.1, -1192, 619], [-156.3, 531, 619], [-145.6, -463, 619], [-134.8, -1057, 619], [-124, -232, 619], [-113.2, 337, 619], [-102.4, 63, 619], [-91.6, 496, 619], [-80.9, 300, 619], [-70.1, -428, 619], [-59.3, -342, 619], [-48.5, 72, 619], [-37.7, 344, 619], [-26.9, -1689, 619], [-16.2, -1434, 619], [-5.4, -2951, 619], [5.4, -2913, 619], [16.2, -926, 619], [27, -308, 619], [37.8, -856, 619], [48.5, -947, 619], [59.3, 1128, 619], [70.1, 799, 619], [80.9, -123, 619], [91.7, 103, 619], [102.5, 588, 619], [113.2, -233, 619], [124, 231, 619], [134.8, -966, 619], [145.6, -484, 619], [156.4, -87, 619], [167.2, -295, 619], [177.9, 802, 619]]
      - label: "Expected from the measured image blur alone"
        points: [[-177.9, -141, 378], [-167.1, -427, 392], [-156.3, 75, 377], [-145.6, -605, 407], [-134.8, -220, 381], [-124, 456, 394], [-113.2, 114, 377], [-102.4, 66, 377], [-91.6, -244, 381], [-80.9, 86, 377], [-70.1, 346, 387], [-59.3, 44, 377], [-48.5, -335, 386], [-37.7, 7, 376], [-26.9, -1001, 455], [-16.2, -1751, 585], [-5.4, -3049, 866], [5.4, -1791, 593], [16.2, -1052, 463], [27, -586, 405], [37.8, -33, 376], [48.5, -637, 410], [59.3, -270, 383], [70.1, -303, 384], [80.9, 360, 387], [91.7, -616, 408], [102.5, 26, 376], [113.2, -200, 380], [124, 1062, 464], [134.8, 278, 383], [145.6, 126, 378], [156.4, -473, 395], [167.2, 321, 385], [177.9, -612, 408]]
reproduce:
  command: "python3 findings/code/2m1807-spitzer-null/check_blur.py"
  files:
    - {path: "findings/code/2m1807-spitzer-null/check_blur.py", label: "Measures the dip and the blur, and ranks the blur among 674 half hours by significance (numpy only)"}
    - {path: "findings/code/2m1807-spitzer-null/light_curve_2018.csv", label: "Flux, image width and position, 2018 run"}
    - {path: "findings/code/2m1807-spitzer-null/light_curve_2019.csv", label: "Flux, image width and position, 2019 run"}
    - {path: "findings/code/2m1807-spitzer-null/dip_and_blur.csv", label: "The points in the plot, with the blur in each 11-minute bin"}
    - {path: "findings/code/2m1807-spitzer-null/size_limits.csv", label: "Planet sizes found, by orbital period"}
    - {path: "findings/code/2m1807-spitzer-null/blocks.csv", label: "Observing blocks and their AOR keys"}
  repo: null
  data_inputs: "Spitzer Heritage Archive at IRSA, programs 14131 and 14257: IRAC 3.6 µm subarray images, AOR keys in blocks.csv"
credit:
  observed_by: "Spitzer/IRAC programs 14131 and 14257; archive: NASA/IPAC Infrared Science Archive (IRSA)"
  measured_by: "Claude, an AI made by Anthropic, working for Mary Anne Limbach"
  found_by: "The 2018 dip: Miles-Páez et al. 2019, Spitzer proposal 14257. Its match with the blur, and the planet limits: this entry"
data:
  survey: "Spitzer Space Telescope, IRAC 3.6 µm"
  release: "Spitzer Heritage Archive, pipeline S19.2.0"
  usage_rules: "Public; please acknowledge IRSA"
known_check:
  date: "2026-12-28"
  sources: ["arXiv and web search for 2M1807+5015 and 2MASS J18071593+5015316", "Abstracts of Spitzer proposal 14257 and of talks on its survey, 2019 and 2020"]
  result: "No published planet around this dwarf, and no paper on the 2018 dip, turned up. The dip is described in the proposal."
reported_to: "not yet"
---

## Plain-language summary

In 2018, a small, cool object 48 light-years away appeared to dim for half an hour, as if a planet a little over half the size of Earth had crossed it. The telescope's picture of it blurred in that same half hour, which by itself explains roughly half to nearly all of the dimming, so a planet is possible but not needed; no repeating transits were found.

Original discovery described here: [https://scixplorer.org/abs/2019sptz.prop14257M/abstract](https://scixplorer.org/abs/2019sptz.prop14257M/abstract)

This entry, an independent AI analysis, needs to be checked by others.

## Introduction

2M1807+5015 is an L1.5 dwarf a tenth as wide as the Sun, so even a Mars-size planet would dim it by 0.2 %. Spitzer saw a transit-like dip in 2018 and gathered 311 more hours in 2019; this entry asks what the dip was, and uses both runs to look for smaller planets.

## Methods

All 381 hours of public Spitzer 3.6 µm data were reduced again in three ways, and the dip that the blur should cause was computed from the star's image, never fitted to the dip. The planet search tried every period from 0.2 to 13 days, with shuffled, simulated and upside-down light curves as controls; the size limits come from transits planted on 1,050 random orbits. Claude, an AI, did the analysis, and two new runs of it from the archive images found the same dip and blur; Mary Anne Limbach checked in the light curve that they coincide.

## Results

The dip's half hour has the most significant blur of 674 in the two runs (10σ, next best 5σ), of a kind seen now and then in other Spitzer data (Challener et al. 2021, arXiv:2011.05270). That blur predicts 1,600 to 2,500 ppm of the 2,700 to 2,900 ppm dip in light curve A, the one plotted, and leaves 0 to 1,800 ppm in the three light curves, each under 3σ; small shakes elsewhere dim the star about as much as predicted (0.7 to 1.2 times). No repeating transit passes the 1 % false-alarm level.

|Orbital period (days)|0.20–0.36|0.36–0.66|0.66–1.2|1.2–2.2|2.2–3.9|3.9–7.2|7.2–13|
|---|---|---|---|---|---|---|---|
|Radius found 90 % of the time (Earth radii)|0.34|0.37|0.42|0.47|0.56|0.67|0.90|

The limits hold for transits that repeat on time, with impact parameters below 0.9; beyond 7 days, nearly half would show only one transit, so no period.

## Discussion

A planet is not ruled out: what is left of the dip would suit one of about 0.4 Earth radii, though not significantly, and one of up to about 0.7 could have crossed within 6 minutes of the blur's middle, as 0.1 to 1 % of transits would by chance. Two results leave room for one: in a 3-pixel aperture the blur explains about half the dip or less (up to 3.2σ left), and light curve B keeps a 2,700 ± 700 ppm dip after a fit for image width that removes only about half of a simulated blur. The next check is a reduction of AOR 68436736 by another group, following the image width in several apertures.

## Corrections

- 2026-12-28: The address of the original discovery is now a link. Nothing else changed.
