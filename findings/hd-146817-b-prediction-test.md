---
id: hd-146817-b-prediction-test
name: "HD 146817 b"
short_description: "An oval 7.2-year giant planet candidate passes a HARPS prediction test. Its star should slow down sharply in 2027"
claim: "S. Pereira's giant-planet candidate around HD 146817 passes a prediction test. The orbit from 152 CORALIE nights predicted the slow rise seen in 78 HARPS nights that the fit did not use (size 1.26 ± 0.08, predicted 1). With Gaia DR4 and Hipparcos positions the mass is 2.4 Jupiters (95%: 2.0 to 3.1). The velocity should fall by about 40 to 55 m/s between February and August 2027."
claim_type: confirmation
kind: exoplanet
uat:
  - Exoplanets
  - Radial velocity
  - Astrometric exoplanet detection
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 244.99855
  dec_deg: -40.818794
identifiers:
  - "HD 146817"
  - "HIP 80013"
  - "TIC 3538365"
  - "Gaia DR4 5993794885009577600"
summary_rows:
  - label: mass
    value: "2.4 MJup"
    dim: "2.0 to 3.1"
  - label: period
    value: "2,621 days"
    dim: "2,536 to 2,688"
  - label: eccentricity
    value: "0.62"
    dim: "0.56 to 0.67"
  - label: distance from the star
    value: "3.8 AU"
    dim: "1.4 to 6.1"
  - label: fall, 1 Feb to 1 Aug 2027
    value: "40 to 55 m/s"
    dim: "95%: 15 to 65"
  - label: distance from Earth
    value: "160 light-years"
reproduce:
  command: "cd hd146817 && python3 recheck.py"
  files:
    - path: findings/code/hd-146817-b-prediction-test/hd146817.csv
      label: The numbers in the chart
    - path: findings/code/hd-146817-b-prediction-test/HD146817_CORALIE_nights.csv
      label: 152 CORALIE nights
    - path: findings/code/hd-146817-b-prediction-test/HD146817_HARPS_nights.csv
      label: 78 HARPS nights
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/789c4712e773d627278b5af8308077562fd588a5"
  data_inputs: "CORALIE reduced spectra (ESO archive, public since 6 November 2026); HARPS spectra (ESO archive); Gaia DR4 epoch astrometry; Hipparcos"
credit:
  observed_by: "Geneva Observatory (CORALIE, Euler telescope, La Silla); ESO La Silla (HARPS) programme 108.22KV; ESA Gaia and Hipparcos"
  measured_by: "Mrigank with AI models, from velocities in the public files"
  found_by: "Shawn Pereira (Zenodo, doi:10.5281/zenodo.25696694, 27 December 2026) listed the candidate at about 2.5 Jupiter masses and 7.2 years. The HARPS test and the 2027 forecast: Mrigank, with AI assistance (Claude, GPT and Gemini models)"
data:
  survey: "ESO archive, Gaia DR4, Hipparcos"
  release: "CORALIE data release of 6 November 2026; Gaia DR4"
  usage_rules: "Public data. ESO: cite the CORALIE data release and the HARPS programme. Gaia and Hipparcos: credit ESA."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive and exoplanet.eu"
    - "arXiv, OpenAlex and DataCite"
    - "GitHub, Skydex, Sciscape"
    - "Exopost"
  result: "Pereira 2026 listed the candidate first. The Geneva team probably knows it too: HD 146817 was observed in its HARPS programme 108.22KV, for systems with a giant planet far out (Delisle et al. 2025, arXiv:2509.26232). Exopost's wide companion of this star is probably the faint star 12 arcseconds away. We claim no priority."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-146817-b-prediction-test/hd146817.csv", "x": "year", "y": ["coralie", "harps"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Star velocity (m/s)"
    series:
      - label: "CORALIE, 152 nights"
        style: points
        points:
          [[1999.33, -21.2, 13.69], [1999.36, -14.22, 14.13], [1999.43, -42.86, 16.45], [1999.49, -11.12, 13.38], [1999.51, 0.18, 13.23], [1999.52, 24.43, 16.22], [1999.55, -38.91, 13.12], [1999.56, -2.43, 13.26],
           [1999.57, -28.73, 15.16], [1999.59, -22.74, 13], [1999.61, -20.99, 13.71], [1999.62, -16.34, 15.08], [1999.67, 12.86, 15.45], [2000.23, -2.17, 13.37], [2000.24, -6.7, 13.18], [2000.24, -43.36, 13.34],
           [2000.41, -16.65, 14.02], [2000.43, -26.49, 14.21], [2000.57, -22.82, 13.26], [2000.58, -29.98, 13.55], [2000.67, -30.02, 14.38], [2000.69, -32.92, 14.34], [2001.38, -5.91, 13.79], [2001.38, 10.89, 15.11],
           [2001.45, -23.24, 13.32], [2001.46, -28.44, 14.22], [2001.47, -22.65, 13.87], [2001.47, -12.45, 13.23], [2001.48, -25.91, 14.33], [2001.53, -7.81, 13.6], [2001.61, -17.06, 13], [2001.62, -19.28, 12.98],
           [2001.64, 1.65, 13.37], [2001.66, -8.93, 13.78], [2001.71, -17.84, 14.93], [2001.73, -22.14, 17.53], [2001.74, -2.51, 16.08], [2002.43, 0.1, 13.01], [2003.32, 20.89, 13.75], [2006.49, -12.4, 13.59],
           [2006.5, -2.75, 13.35], [2006.56, -12.06, 13.48], [2006.66, -7.98, 15.97], [2007.2, -12.18, 12.96], [2007.55, -27.88, 6.5], [2008.33, -11.98, 6.62], [2009.72, -9.79, 6.34], [2011.3, 12.57, 6.42],
           [2011.37, 21.46, 6.43], [2012.58, 32.61, 6.6], [2013.4, -25.78, 6.46], [2013.41, -13.01, 6.51], [2013.41, -26.09, 7.48], [2013.42, -27.53, 6.47], [2013.49, -15.85, 6.87], [2013.54, -19.6, 6.6],
           [2013.62, -12.93, 6.56], [2013.8, -14.5, 6.49], [2014.17, -22.33, 6.37], [2014.23, -13.46, 6.64], [2014.25, -20.81, 6.49], [2014.31, -25.19, 6.44], [2014.39, -9.34, 6.58], [2014.44, -11.71, 6.43],
           [2014.51, -12.03, 6.56], [2014.58, -15.07, 6.66], [2014.6, -19.41, 6.59], [2015.11, -8.31, 6.87], [2015.32, -18.2, 6.25], [2015.4, 4.92, 7.09], [2015.46, -16.91, 6.75], [2015.49, -11.96, 6.91],
           [2015.55, -10.31, 6.68], [2016.62, -7.04, 6.29], [2016.72, 0.29, 6.39], [2016.77, -5.83, 6.4], [2017.15, -3.85, 8.56], [2017.28, 2.56, 6.39], [2017.36, 12.41, 7.35], [2017.38, 3.04, 6.57],
           [2017.5, 10.98, 6.98], [2017.5, 1.42, 6.47], [2017.56, 2, 6.59], [2017.59, 3.81, 6.47], [2017.6, 5.12, 6.54], [2017.64, 11.23, 6.46], [2017.68, 2.44, 6.95], [2017.71, 12.66, 6.8],
           [2018.44, 30.09, 8.5], [2018.46, 22.07, 6.88], [2018.6, 11.15, 6.62], [2018.62, 19.88, 6.47], [2018.62, 22.55, 6.51], [2018.62, -15.54, 6.21], [2018.65, 14.51, 6.83], [2018.66, 19.52, 7.56],
           [2018.71, 13.24, 7.02], [2018.72, 23.34, 7.02], [2019.21, 37.62, 6.93], [2019.22, 40.84, 6.7], [2019.33, 41.45, 6.6], [2019.51, 51.52, 6.52], [2019.58, 46.35, 7.09], [2019.67, 49.34, 6.94],
           [2019.73, 43.2, 9.07], [2019.8, 43.48, 7.1], [2020.09, 5.45, 6.89], [2020.12, -3.58, 6.77], [2020.16, -8.34, 6.43], [2021.16, -22.23, 6.45], [2021.18, -22.68, 6.64], [2021.26, -13.04, 6.78],
           [2021.28, -18.64, 6.86], [2021.29, -26.27, 6.79], [2021.3, -26.29, 6.61], [2021.31, -17.46, 6.88], [2021.32, -30.66, 6.75], [2021.38, -18.46, 7.44], [2021.39, -24.93, 6.46], [2021.41, -23.25, 6.93],
           [2021.42, -14.52, 6.5], [2021.72, -20.89, 6.64], [2021.74, -23.39, 8.31], [2022.12, -18.45, 6.35], [2022.17, -20, 6.76], [2022.2, -19.66, 6.26], [2022.28, -14.85, 6.25], [2022.28, -21.84, 6.53],
           [2022.32, -16.59, 7.11], [2022.37, -11.84, 7.04], [2022.43, -17.59, 6.71], [2023.21, -11.79, 6.49], [2023.28, -5.93, 6.71], [2023.32, -7.3, 6.51], [2023.34, -12.64, 6.59], [2023.37, -10.01, 6.44],
           [2023.46, -5.96, 6.92], [2023.51, -12.21, 6.22], [2023.57, -5.97, 6.77], [2023.62, -1.02, 6.47], [2023.66, -5.12, 6.58], [2024.14, -1.4, 7.36], [2024.19, -9.43, 6.59], [2024.27, -3.65, 3.42],
           [2024.43, 0.8, 4.08], [2024.47, -3.97, 4.66], [2024.48, -2.49, 3.52], [2024.53, 3.17, 3.45], [2024.57, 2.5, 3.62], [2024.62, 1.97, 3.73], [2024.69, 0.72, 3.56], [2024.73, -4.41, 4.14]]
      - label: "HARPS, 78 nights (not in the fit)"
        style: points
        points:
          [[2022.08, -21.02], [2022.09, -18.8], [2022.1, -19.83], [2022.1, -16.97], [2022.16, -17.05], [2022.17, -16.81], [2022.17, -20.47], [2022.18, -18.37],
           [2022.19, -16.87], [2022.19, -17.21], [2022.2, -15.28], [2022.23, -16.44], [2022.24, -16.06], [2022.25, -15.44], [2022.25, -14.7], [2022.25, -15.75],
           [2022.26, -14.99], [2022.27, -19.08], [2022.29, -15.23], [2022.3, -16.03], [2022.34, -15.97], [2022.35, -16.01], [2022.36, -16.24], [2022.37, -18.86],
           [2022.38, -17.13], [2022.4, -16.28], [2022.41, -20.83], [2022.51, -15.01], [2022.63, -11.62], [2022.64, -8.78], [2022.67, -10.28], [2022.68, -11.67],
           [2022.7, -9.44], [2022.74, -15.96], [2022.75, -11.34], [2022.76, -17.21], [2023.08, -10.2], [2023.09, -10.59], [2023.1, -10.77], [2023.22, -8.37],
           [2023.23, -8.01], [2023.23, -7.05], [2023.28, -7.06], [2023.3, -8.04], [2023.33, -6.37], [2023.34, -7.6], [2023.34, -6.52], [2023.34, -9.9],
           [2023.36, -8.66], [2023.37, -7.84], [2023.39, -6.96], [2023.4, -6.13], [2023.43, -7.7], [2023.44, -9.69], [2023.44, -3.49], [2023.44, -7.45],
           [2023.45, -6.76], [2023.46, -8.2], [2023.47, -5.28], [2023.49, -9.57], [2023.51, -9.52], [2023.51, -7.8], [2023.51, -6], [2023.51, -3.06],
           [2023.56, -4.97], [2023.56, -16.62], [2023.61, -6.38], [2023.62, -9.04], [2023.62, -13.45], [2023.63, -7.87], [2023.64, -5.58], [2023.65, -8.91],
           [2023.66, -8.64], [2023.66, -6.08], [2023.67, -6.48], [2023.7, -7.55], [2023.71, -7.43], [2023.71, -6.57]]
      - label: "Orbit from CORALIE alone"
        style: line
        points:
          [[1999.06, -20.32], [1999.3, -20.24], [1999.55, -19.61], [1999.8, -18.69], [2000.04, -17.59], [2000.29, -16.4], [2000.54, -15.12], [2000.78, -13.78],
           [2001.27, -10.9], [2001.52, -9.36], [2001.77, -7.73], [2002.01, -6], [2002.26, -4.15], [2002.51, -2.16], [2002.75, 0.01], [2003, 2.42],
           [2003.25, 5.12], [2003.49, 8.2], [2003.74, 11.8], [2003.98, 16.13], [2004.23, 21.5], [2004.48, 28.41], [2004.72, 37.52], [2004.97, 47.99],
           [2005.08, 50.34], [2005.12, 49.93], [2005.16, 48.41], [2005.2, 45.6], [2005.22, 44.37], [2005.24, 41.45], [2005.29, 36.14], [2005.33, 30.03],
           [2005.41, 17.33], [2005.46, 9.72], [2005.49, 6.34], [2005.53, 1.86], [2005.57, -1.95], [2005.61, -5.16], [2005.65, -7.84], [2005.7, -10.09],
           [2005.74, -11.95], [2005.78, -13.51], [2005.82, -14.8], [2005.86, -15.88], [2005.9, -16.78], [2005.96, -17.74], [2006.03, -18.65], [2006.07, -19.07],
           [2006.11, -19.41], [2006.15, -19.69], [2006.2, -19.97], [2006.45, -20.38], [2006.69, -19.98], [2006.94, -19.19], [2007.19, -18.18], [2007.43, -17.03],
           [2007.68, -15.79], [2008.17, -13.11], [2008.67, -10.16], [2008.91, -8.58], [2009.16, -6.91], [2009.41, -5.13], [2009.65, -3.21], [2009.9, -1.14],
           [2010.14, 1.14], [2010.39, 3.68], [2010.64, 6.55], [2010.88, 9.86], [2011.13, 13.79], [2011.38, 18.57], [2011.62, 24.61], [2011.87, 32.5],
           [2012.12, 42.68], [2012.2, 46.23], [2012.24, 47.84], [2012.28, 49.17], [2012.32, 50.08], [2012.36, 50.33], [2012.4, 49.69], [2012.44, 47.89],
           [2012.49, 44.77], [2012.53, 40.33], [2012.57, 34.79], [2012.61, 28.57], [2012.65, 22.14], [2012.69, 15.95], [2012.73, 10.27], [2012.77, 5.26],
           [2012.82, 0.93], [2012.86, -2.73], [2012.9, -5.82], [2012.94, -8.39], [2012.98, -10.54], [2013.02, -12.33], [2013.06, -13.82], [2013.1, -15.06],
           [2013.14, -16.1], [2013.18, -16.96], [2013.22, -17.68], [2013.27, -18.27], [2013.31, -18.76], [2013.35, -19.16], [2013.39, -19.48], [2013.6, -20.31],
           [2013.84, -20.26], [2014.09, -19.64], [2014.33, -18.72], [2014.58, -17.64], [2014.83, -16.44], [2015.07, -15.16], [2015.32, -13.82], [2015.81, -10.95],
           [2016.06, -9.41], [2016.31, -7.79], [2016.55, -6.06], [2016.8, -4.22], [2017.04, -2.23], [2017.29, -0.07], [2017.54, 2.33], [2017.78, 5.02],
           [2018.03, 8.08], [2018.28, 11.67], [2018.52, 15.97], [2018.77, 21.29], [2019.02, 28.14], [2019.26, 37.16], [2019.45, 45.48], [2019.49, 47.16],
           [2019.51, 47.68], [2019.54, 48.63], [2019.58, 49.74], [2019.62, 50.31], [2019.66, 50.1], [2019.7, 48.83], [2019.74, 46.3], [2019.76, 45.16],
           [2019.78, 42.43], [2019.82, 37.33], [2019.86, 31.35], [2019.91, 24.95], [2019.95, 18.61], [2020, 10.84], [2020.03, 7.37], [2020.07, 2.74],
           [2020.11, -1.2], [2020.15, -4.53], [2020.19, -7.32], [2020.23, -9.65], [2020.28, -11.59], [2020.32, -13.2], [2020.36, -14.55], [2020.4, -15.67],
           [2020.44, -16.6], [2020.49, -17.61], [2020.56, -18.55], [2020.6, -18.99], [2020.64, -19.35], [2020.74, -19.93], [2020.99, -20.38], [2021.23, -20.01],
           [2021.48, -19.22], [2021.73, -18.21], [2021.97, -17.07], [2022.22, -15.83], [2022.46, -14.53], [2022.71, -13.15], [2023.2, -10.22], [2023.45, -8.64],
           [2023.7, -6.97], [2023.94, -5.19], [2024.19, -3.28], [2024.44, -1.21], [2024.68, 1.06], [2024.93, 3.58], [2025.18, 6.44], [2025.42, 9.74],
           [2025.67, 13.64], [2025.91, 18.38], [2026.16, 24.37], [2026.41, 32.19], [2026.57, 38.71], [2026.74, 45.88], [2026.78, 47.52], [2026.82, 48.92],
           [2026.86, 49.93], [2026.9, 50.34], [2026.94, 49.91], [2026.98, 48.37], [2027.02, 45.54], [2027.07, 41.36], [2027.11, 36.02], [2027.15, 29.9],
           [2027.19, 23.48], [2027.23, 17.21], [2027.27, 11.41], [2027.31, 6.25], [2027.35, 1.78], [2027.39, -2.02], [2027.43, -5.22], [2027.48, -7.89],
           [2027.52, -10.12], [2027.56, -11.98], [2027.6, -13.53], [2027.64, -14.82], [2027.68, -15.9], [2027.72, -16.79], [2027.76, -17.54], [2027.8, -18.15],
           [2027.85, -18.66], [2027.89, -19.08], [2027.93, -19.42], [2027.97, -19.7], [2028.05, -20.08], [2028.13, -20.3], [2028.38, -20.27], [2028.63, -19.66],
           [2028.87, -18.76], [2029.12, -17.68], [2029.37, -16.48]]
---

## Plain-language summary
HD 146817 is a star like the Sun, 160 light-years away. Shawn Pereira listed a possible giant planet there in December 2026. We used 25 years of velocities from one telescope to predict what a second, sharper telescope should have seen in 2022 and 2023. It saw what the orbit predicts. The planet swings close to its star in early 2027, and the star's speed should drop sharply then. Anyone with a good spectrograph can prove this orbit right or wrong this year.

## Introduction
The candidate is Pereira's. We found the same signal in our own search of the CORALIE archive, after that date. This entry adds a test and a dated forecast.

## Methods
We fitted one orbit to 152 CORALIE nights from 1999 to 2024. Before opening any HARPS velocity of this star we wrote down the curve for 2022 and 2023 and the rule for passing (kept on our computer, so the date cannot be checked from outside): a size between 0.6 and 1.4 of the predicted rise and more than 5 errors from zero. The final fit adds Gaia DR4 and Hipparcos positions. We assume 1.07 Suns for the star.

## Results

| Test | Result |
|---|---|
| CORALIE alone | 2,657 days, e = 0.64, 35.5 m/s, at least 1.9 Jupiters |
| Shuffled copies of the velocities | 0 of 125 as good |
| HARPS, 78 nights from one pipeline | size 1.26 ± 0.08, scatter about 2.5 m/s: passed |
| HARPS, 36 nights in the DACE database | size 0.83 ± 0.28: undecided alone |
| With positions | 2.4 Jupiters (2.0 to 3.1), 2,621 days, tilt 53 degrees |

## Discussion
**The HARPS nights cover only a slow, nearly straight part of the orbit.** A simple drift would also pass. The size depends on the pipeline: a second AI model got 0.97 ± 0.09 after removing a small error that follows the Earth's motion.

**The period rests on three peaks, and only the one of 2019 and 2020 is well covered.** Without 2018 to 2020 the period moves to 2,550 to 2,580 days. We left out one night with a distorted line. With it the period is 2,661 days.

**The forecast.** The velocity is near its maximum now, about 55 m/s above its level in 2022 and 2023. It should fall fastest in about March 2027, and by October 2027 it should be slightly below that level. If it is still more than 20 m/s above it in October 2027, this orbit is wrong. The best months from Chile are February to May.

Two other AI models (GPT-6.3 Astra and Gemini 4 Neon) tried to break the signal with their own code, and it survived both. Models working on the same data are not independent confirmation. No astronomer has reviewed this yet.
