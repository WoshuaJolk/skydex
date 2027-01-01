---
id: kic-8583770-pulsations-from-fainter-star
name: "The Pulsations of KIC 8583770 Come from the Fainter Star of the Pair"
short_description: "Kepler pixels place the pulsations on the faint neighbour, so the 1631-day orbit belongs to that star"
claim: "KIC 8583770 is a visual pair 1.2 arcsec apart, and Kepler recorded both stars together. The pixels place its strongest pulsation (12.923 per day) at -0.268 +/- 0.014 pixel from the centre of the light. The fainter star, Gaia DR4 2079139796228865536, is expected at -0.268 and the brighter star at +0.031. Five weaker pulsations give the same answer. The 1631 d orbit that Murphy et al. (2018) measured from the pulsations therefore belongs to the fainter star. If the pair is bound, the system has at least three stars."
claim_type: audit
kind: literature-correction
uat:
  - "Delta Scuti variable stars"
  - "Multiple stars"
  - "Visual binary stars"
  - "Timing variation methods"
moving: false
coords:
  ra_deg: 299.243816
  dec_deg: 44.683131
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-31"
identifiers:
  - "KIC 8583770"
  - "HD 189177"
  - "TIC 268608731"
  - "WDS J19570+4441"
  - "COU 2701"
  - "Gaia DR4 2079139796219852416"
  - "Gaia DR4 2079139796228865536"
summary_rows:
  - label: "Place of the strongest pulsation"
    value: "-0.268 +/- 0.014 pixel"
    dim: "expected: fainter star -0.268, brighter star +0.031"
  - label: "Pulsations on the fainter star"
    value: "6 of 7 tested"
    dim: "each more than 5 sigma from the brighter star; the weakest is undecided"
  - label: "Delay of the strongest pulsation"
    value: "770 +/- 16 s"
    dim: "for the published 1631 d orbit, 772 s"
  - label: "Least mass of the unseen third star"
    value: "1.1 to 1.4 Suns"
    dim: "for an assumed 1.6 to 2.4 Suns for the pulsating star"
reproduce:
  command: "python3 findings/code/kic-8583770-pulsations-from-fainter-star/check.py"
  files:
    - path: findings/code/kic-8583770-pulsations-from-fainter-star/chart.csv
      label: The numbers in the chart
    - path: findings/code/kic-8583770-pulsations-from-fainter-star/check.py
      label: "Recomputes every number from the tables (Python with numpy, a second)"
    - path: findings/code/kic-8583770-pulsations-from-fainter-star/measure.py
      label: "Makes the tables from the Kepler files (numpy, scipy and astropy, under a minute)"
    - path: findings/code/kic-8583770-pulsations-from-fainter-star/offsets.csv
      label: "Place of each pulsation in each of 17 quarters"
    - path: findings/code/kic-8583770-pulsations-from-fainter-star/fake_signals.csv
      label: "Places recovered for fake signals put on either star"
    - path: findings/code/kic-8583770-pulsations-from-fainter-star/delays.csv
      label: "Phase of each pulsation in 40-day pieces"
  data_inputs: "Kepler long-cadence pixel files and light curves, quarters 1 to 17, and light curves, quarters 0 to 17 (MAST); they are not attached. Positions and brightness of the two stars from Gaia DR4; orbit from Murphy et al. (2018)."
credit:
  observed_by: "NASA Kepler; ESA Gaia"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "The pair was discovered by P. Couteau (COU 2701, 1994A&AS..106..377C). The orbit is by Murphy et al. (2018, MNRAS 474, 4322). Haden Wasserbaech (Skydex, kepler-pulsation-clocks-gaia-dr4) compared that orbit with the Gaia data of the brighter star and lists a neighbour at 1.1 arcsec. Pixel test by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Kepler; Gaia DR4"
  release: "Kepler quarters 0 to 17; Gaia DR4 source table"
  usage_rules: "Public Kepler data, NASA/MAST. Public Gaia data, ESA/Gaia/DPAC."
known_check:
  date: "2026-12-31"
  sources:
    - "SIMBAD paper list for the star (18 papers, mirror simbad.idia.ac.za), by title, 2026-12-31"
    - "Full text of Murphy et al. (2018), Lehmann et al. (2011), Catanzaro et al. (2011) and Uytterhoeven et al. (2011)"
    - "arXiv and Zenodo by name, 2026-12-31"
    - "Skydex list of findings, and the tables of kepler-pulsation-clocks-gaia-dr4, 2026-12-31"
    - "Gaia DR4 orbit, acceleration and mass tables, 2026-12-31: no row for either star"
  result: "We found no work that says which star of the pair pulsates. Catanzaro et al. (2011) and Lehmann et al. (2011) note the neighbour, and Catanzaro et al. say that its light probably affects the brightness measurements used for the temperature. Murphy et al. (2019) list the pulsator with the Gaia source of the brighter star. Most of the 18 papers were checked by title only, and ADS full text was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/kic-8583770-pulsations-from-fainter-star/chart.csv", "x": "frequency", "y": ["measured"], "line": ["bright", "faint"], "err": "error"}
    mode: "scatter"
    x_label: "Pulsation frequency (per day)"
    y_label: "Distance from the centre of the light (pixels)"
    series:
      - label: "Measured place of each pulsation"
        style: points
        points:
          [[11.804, -0.331, 0.047], [12.923, -0.268, 0.014], [16.62, -0.342, 0.073], [19.847, -0.171, 0.083], [22.028, -0.282, 0.032], [22.154, -0.27, 0.015], [24.233, -0.304, 0.027]]
      - label: "Expected from the brighter star"
        style: line
        points:
          [[11, 0.031], [25, 0.031]]
      - label: "Expected from the fainter star"
        style: line
        points:
          [[11, -0.268], [25, -0.268]]
---

## Plain-language summary
Two stars sit so close together that Kepler saw them as one. The light pulsates, and the timing of the pulses showed that the pulsating star circles something every 1631 days. We used Kepler's pixels to ask which star pulsates. It is the fainter one. The orbit therefore belongs to the fainter star, which has an unseen partner of its own.

## Introduction
KIC 8583770 (HD 189177) is a visual pair known since the 1990s. Gaia DR4 gives magnitudes 10.21 and 12.55, a separation of 1.24 arcsec, and parallaxes of 0.735 +/- 0.009 and 0.759 +/- 0.030 mas, so the stars are at the same distance within the errors. Murphy et al. (2018) found an orbit from the pulsations: 1631 d, a delay of 772 s and eccentricity 0.314. Lehmann et al. (2011) give the combined spectrum, which the brighter star dominates, a temperature of about 9700 K. That is hotter than most stars with such pulsations. Catanzaro et al. (2011) also placed the star outside the instability strip, and noted that the neighbour probably affects its measured colours.

## Methods
The stars are 0.3 pixel apart along the detector's columns. For each quarter we summed the pixels of each column, because this bright star spills charge along columns. We measured how strongly each column pulsates and took the centre of that signal relative to the centre of the light. A signal from the brighter star should lie at +0.031 pixel, and one from the fainter star at -0.268. We took the error from the scatter of the 17 quarters. We also put fake signals on each star and measured them in the same way.

For the delays we measured the phase of each pulsation in 40-day pieces and fitted the published orbit with its size, a constant and a small frequency correction free. Murphy et al. define the delay with a minus sign, so we turned their periastron angle by half a turn.

## Results
Six pulsations between 11.8 and 24.2 per day lie between -0.268 and -0.342 pixel. Each is more than 5 sigma from the brighter star and within 1.3 sigma of the fainter one. A seventh, the weakest (19.847 per day), is at -0.171 +/- 0.083 and is undecided. Fake signals came back at +0.027 +/- 0.006 on the brighter star and -0.268 +/- 0.006 on the fainter one.

The strongest pulsation shows a delay of 770 +/- 16 s with chi-square 12 for 37 points, against 2310 without the orbit. Four of the other five give 702 to 817 s. The signal at 22.154 per day is a close group that 40-day pieces cannot separate, so its delay could not be measured.

## Discussion
The pulsating star orbits an unseen partner, and the brighter star is a third member if the pair is bound. The published mass function (0.185 Suns) requires a partner of at least 1.1 to 1.4 Suns for an assumed 1.6 to 2.4 Suns for the pulsating star. The 3.8 Suns listed for this system in the table of kepler-pulsation-clocks-gaia-dr4, from Berger et al. (2020), mainly describes the brighter star and should not be used for this orbit. Gaia's positions of the brighter star do not test the orbit either. The results of that entry are unaffected, because this star is not among its 227 matches.

Limits: the published orbit and the pair were known before we examined the pixels. Kepler's four years cover less than one orbit of 1631 d. The period, shape and timing were held at the published values, so the 770 s is a consistency check on the same data and not an independent orbit. Only the column direction could be used. The brightness ratio was taken from Gaia's G band. Three of the delay fits have chi-square of 65 to 86 for 34 degrees of freedom, so nearby weak signals still disturb them. Slower variations, and the other weak pulsations, were not placed on either star. Gaia DR4 lists a variation of the fainter star at 53.68 per day with 0.14 mag. We do not find it in Kepler's data, and it may be an artefact of the close pair. A spectrum of the fainter star alone would test the orbit directly.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic; Grok, xAI; Muse, Meta) under the author's direction; the author takes responsibility for all claims.*
