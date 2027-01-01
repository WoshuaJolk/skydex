---
id: nu-leo-irregular-eclipse-clock
name: "NU Leo (TIC 363476182, Gaia DR4 3810711661816989568)"
short_description: "NU Leo: an eclipsing star whose clock has drifted irregularly since 1897, and runs slower since 2023"
claim: "The primary eclipses of the known eclipsing binary NU Leo (1.297914 d) do not keep a constant period: on a fixed ephemeris they moved from 108 minutes early around 1944 to 13 minutes late around 1988, back to 27 minutes early by 2020, and since 2023 they arrive about 7.8 minutes later every year. One period change, a steady change or a third star alone do not describe the 61 timings. Whether a third star contributes is not settled."
claim_type: new measurement
kind: eclipsing-binary-variable-star
uat:
  - Eclipsing binary stars
moving: false
discoverer: "Simonluca Landi (@simonlucalandi)"
discovered_date: "2026-12-28"
viewer: data-plot
images:
  cutout: null
  survey: auto
  fov_arcsec: 120
  figure: "findings/assets/nu-leo-irregular-eclipse-clock/figure.webp"
  figure_caption: "Observed minus computed primary eclipse times of NU Leo, with the weighted model range and predictions after 2027"
coords:
  ra_deg: 169.78888
  dec_deg: 1.957546
identifiers: ["NU Leo", "TIC 363476182", "Gaia DR4 3810711661816989568", "Gaia DR3 3810711661816989568", "CRTS J111909.3+015727", "GSC 00263-00585", "2MASS J11190936+0157272", "UCAC4 460-048807", "AllWISE J111909.34+015727.1"]
summary_rows:
  - label: Reference ephemeris
    value: "HJD 2452706.698 + 1.297914 d x E"
    dim: "published elements, IBVS 5894"
  - label: Eclipse times used
    value: "61, from 1897 to 2026"
    dim: "19 plate groups, 39 from CCD surveys, Gaia and CCD minima, 3 TESS sectors"
  - label: Range of observed minus computed
    value: "-108 to +13 min"
    dim: "still 87 min from lowest to highest with the best single period"
  - label: Drift since 2023
    value: "+7.8 +/- 0.2 min per year"
    dim: "period longer by 1.5 parts in 100,000"
  - label: Cause
    value: "not settled"
    dim: "irregular period changes describe the timings; adding a distant orbit neither helps nor is excluded"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Observed - computed (minutes)"
    y_ref: 0
    series:
      - label: "Photographic plates (DASCH, APPLAUSE)"
        points: [[1897.52, -72.2, 12.0], [1905.40, -69.9, 12.6], [1915.97, -43.0, 9.2], [1928.72, -95.6, 9.7], [1934.82, -100.7, 9.2], [1937.11, -97.8, 5.8], [1938.47, -89.9, 9.1], [1939.95, -102.9, 3.7], [1941.15, -106.7, 6.3], [1943.71, -107.5, 4.9], [1946.18, -80.6, 6.1], [1948.80, -83.8, 6.2], [1950.90, -78.8, 10.6], [1965.38, -87.6, 11.8], [1973.52, -50.6, 12.8], [1977.96, -38.9, 6.1], [1982.65, -10.5, 5.9], [1985.52, 3.5, 4.7], [1987.96, 12.7, 6.6]]
      - label: "CCD surveys and CCD minima"
        points: [[2002.71, -10.8, 2.7], [2004.21, -6.5, 2.2], [2005.26, -6.3, 1.6], [2006.17, -7.5, 2.4], [2007.62, -0.5, 7.2], [2008.10, -7.3, 2.2], [2009.09, -4.0, 0.6], [2009.31, -6.3, 3.9], [2010.22, -11.0, 0.5], [2011.15, -19.6, 0.3], [2012.24, -24.8, 2.9], [2012.28, -29.9, 5.8], [2013.11, -25.5, 3.8], [2013.12, -20.7, 0.5], [2014.38, 0.7, 10.9], [2015.06, -19.4, 0.3], [2016.22, -23.3, 0.3], [2017.25, -26.7, 0.3], [2018.02, -26.3, 0.4], [2018.17, -23.6, 3.3], [2018.33, -27.3, 0.2], [2019.06, -27.2, 0.3], [2019.29, -32.2, 6.3], [2019.36, -27.3, 0.3], [2020.00, -26.6, 0.6], [2020.35, -26.2, 0.7], [2021.09, -25.7, 0.3], [2021.39, -26.5, 0.6], [2022.02, -26.7, 0.7], [2022.38, -25.8, 1.0], [2023.05, -23.1, 0.7], [2023.37, -21.1, 0.8], [2024.05, -16.4, 0.6], [2024.38, -14.4, 0.5], [2025.07, -8.6, 1.2], [2025.36, -6.2, 0.4], [2026.00, -0.2, 0.7], [2026.30, 0.9, 0.3], [2026.95, 6.2, 2.5]]
      - label: "TESS"
        points: [[2021.88, -26.0, 0.1], [2021.96, -25.9, 0.1], [2023.90, -17.6, 0.1]]
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "DASCH DR7; APPLAUSE DR4; ASAS-3; CRTS CSDR; ASAS-SN Sky Patrol V3; TESS-SPOC and QLP light curves (MAST), sectors 45, 46, 72; Gaia DR4; IBVS 5894, 5945, 5992, 6029, 6063"
credit:
  observed_by: "Harvard plate observers (DASCH), APPLAUSE archives, ASAS, CRTS, ASAS-SN, TESS, Gaia, R. Diethelm"
  measured_by: "Simonluca Landi, with AI agents (Claude); the five CCD minima by R. Diethelm are as published"
  found_by: "Simonluca Landi, with AI agents (Claude)"
data:
  survey: "DASCH; APPLAUSE; ASAS-3; CRTS; ASAS-SN; TESS; Gaia"
  release: "DASCH DR7; APPLAUSE DR4; ASAS-3; CRTS CSDR; ASAS-SN Sky Patrol V3; TESS sectors 45, 46, 72; Gaia DR4"
  usage_rules: "Public data, credited as the archives ask (see Data credits)"
known_check:
  date: "2026-12-28"
  sources: ["VSX record (VizieR copy)", "GCVS (VizieR mirrors)", "LAMOST and STEREO eclipsing-binary tables (VizieR mirrors)", "Kreiner O-C atlas", "VarAstro O-C Gateway", "BAV Lichtenknecker Database", "NASA ADS full-text search", "NED", "arXiv", "Crossref", "Zenodo", "Europe PMC", "Skydex", "gaia-tess-eb-atlas on GitHub", "web search", "Gaia DR4 tables"]
  result: "Known eclipsing binary with a published linear ephemeris. We found no earlier study of its period changes. Gaia DR4 lists it as an eclipsing spectroscopic binary, without an outer orbit or acceleration. The BAV Lichtenknecker Database holds no minima of this star. A NASA ADS full-text search for the star's names returned nothing; it also did not return the IBVS papers that list its minima, so ADS full text is incomplete here. Not checked, because they did not answer or need an account: SIMBAD, OpenAlex, the live VSX page, the AAVSO database."
reported_to: "not yet"
---

## Plain-language summary
NU Leo is a pair of stars that eclipse each other every 31 hours, but photographic plates, sky surveys and TESS show that this clock has run early and late by tens of minutes since 1897, without a regular pattern. Since about 2023 its eclipses arrive almost eight minutes later every year, so old predictions are drifting out of date right now.

## Introduction
Slow changes in eclipse times can reveal a distant third star, but magnetic activity or gas flowing between the stars can shift them too. We chose NU Leo because it showed the strongest curvature among 49 binaries we timed on Harvard plates; this entry describes one selected star and says nothing on how common the effect is.

## Methods
We measured the primary eclipse with one symmetric profile in plates (DASCH, APPLAUSE), ASAS-3, CRTS, ASAS-SN, Gaia and TESS, put all times on one time scale, and added five published CCD minima. We then compared nine kinds of period change, chosen before looking at the new data, by Bayesian model probabilities with a separate extra scatter for plates, ground data and TESS. Four more models were added after the first run, because the first list had no two-part model without a third star.

## Results
A constant period, one sudden change, a steady change and a third star alone are each far less probable than irregular changes. With the final list the timings favour two overlapping non-orbital modulations or a modulation plus a random walk of the period (93% together, starting from 5%); models that include a third star go from 17% to 4.3%. That number depends on the list of models: with the first list, a third star plus one modulation had 99.7%. If the period wanders randomly, adding an orbit changes the evidence by a factor of only 4, so the timings neither need nor exclude a third star.

| Interval | Drift of the eclipse times | Mean period |
|---|---|---|
| 2009-2013 | -4.1 +/- 0.2 min per year | 1.2979039 d |
| 2018-2022 | +0.3 +/- 0.1 min per year | 1.2979147 d |
| 2023-2026 | +7.8 +/- 0.2 min per year | 1.2979333 d |

## Discussion
In 42 simulated histories with our real dates and errors, a third star alone was recognised (at least 99%), but a third star hidden under irregular changes was given on average only 20%, so the low number above is weak evidence against one. Each plate point averages several years, no usable time falls between 1988 and 2002, and four of the thirteen models were added after seeing the data. We measured no cause; Gaia DR4 describes a cool secondary that nearly fills its Roche lobe, so magnetic cycles or irregular mass transfer are plausible. New CCD minima good to 1-3 minutes each season will help slowly: in early 2030 two non-orbital modulations put the eclipses at about +5 to +30 minutes, a third star plus one modulation at about -24 to -1 minutes (68% ranges).

*AI note: the measurements, the statistics and this text were made with AI agents (Claude) and have not been checked by an independent person.*

**Data credits.** DASCH project at Harvard (DR7); APPLAUSE DR4 (doi:10.17876/plate/dr.4); ASAS (Pojmanski); CRTS (Drake et al. 2009); ASAS-SN (Shappee et al. 2014; Kochanek et al. 2017); TESS mission, with TESS-SPOC and QLP light curves from MAST; ESA Gaia, processed by DPAC; R. Diethelm, IBVS 5894, 5945, 5992, 6029, 6063.

## Names and citation
This star is also listed as: NU Leo, TIC 363476182, Gaia DR4 3810711661816989568 (the same number in Gaia DR2 and DR3), CRTS J111909.3+015727, GSC 00263-00585, 2MASS J11190936+0157272, UCAC4 460-048807, AllWISE J111909.34+015727.1.

To cite this entry: Landi, S. (2026), "NU Leo (TIC 363476182, Gaia DR4 3810711661816989568)", Skydex, https://skydex.org/nu-leo-irregular-eclipse-clock

New observations are welcome as a follow-up to this entry; the most useful ones are described in the Discussion.
