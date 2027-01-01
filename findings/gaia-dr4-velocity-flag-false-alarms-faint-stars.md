---
id: gaia-dr4-velocity-flag-false-alarms-faint-stars
name: "Gaia DR4's Changing-Velocity Flag Gives Many False Alarms on Its Faintest Stars"
short_description: "Near its faint limit, Gaia DR4's velocity flag marks 6 to 9% of steady stars as strongly variable"
claim: "Gaia DR4's rv_renormalised_gof marks stars whose speed toward us changes. Among stars that ground-based surveys found steady, it exceeds 20 for 458 of 5,140 (8.9%) at GRVS 11.75 to 12, against 281 of 39,886 (0.7%) at GRVS 10 to 11. That is about 13 times as often (3-sigma range 10 to 16). Separate APOGEE stars give 5.9% against 0.3%. In 96% of the flagged faint stars Gaia itself marks at least one velocity as an outlier. Without the outliers the share drops to 0.8% and 0.3%, close to that of brighter stars."
claim_type: audit
kind: catalogue audit
uat:
  - "Radial velocity"
  - "Catalogs"
  - "Astronomy data analysis"
  - "Spectroscopic binary stars"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "Gaia DR4 gaia_source.rv_renormalised_gof"
  - "Gaia DR4 all_source_rvs.rv_uwe_robust"
summary_rows:
  - label: "Steady stars with the flag above 20, GRVS 11.75 to 12"
    value: "8.9% and 5.9%"
    dim: "458 of 5,140 (GALAH, RAVE, LAMOST); 193 of 3,298 (APOGEE)"
  - label: "The same at GRVS 10 to 11"
    value: "0.7% and 0.3%"
    dim: "281 of 39,886; 17 of 5,602"
  - label: "Flagged faint stars with an outlier velocity"
    value: "96%"
    dim: "in both samples; 10% and 4% of unflagged faint stars"
  - label: "Flag above 20 after leaving outliers out"
    value: "0.8% and 0.3%"
    dim: "at GRVS 11.75 to 12"
reproduce:
  command: "python3 findings/code/gaia-dr4-velocity-flag-false-alarms-faint-stars/check.py"
  files:
    - path: findings/code/gaia-dr4-velocity-flag-false-alarms-faint-stars/check.py
      label: "Recomputes the numbers from the tables (Python standard library only, a second)"
    - path: findings/code/gaia-dr4-velocity-flag-false-alarms-faint-stars/counts.csv
      label: "Stars and flagged stars per survey and brightness"
    - path: findings/code/gaia-dr4-velocity-flag-false-alarms-faint-stars/flagged_stars.csv
      label: "Gaia values of every flagged star"
    - path: findings/code/gaia-dr4-velocity-flag-false-alarms-faint-stars/robust_counts.csv
      label: "Totals with outlier velocities left out, and for the documented rule"
    - path: findings/code/gaia-dr4-velocity-flag-false-alarms-faint-stars/chart.csv
      label: "The numbers in the chart"
  data_inputs: "Repeat velocities from GALAH DR4, RAVE DR6, LAMOST DR11 (medium resolution) and APOGEE DR17; Gaia DR4 gaia_source and all_source_rvs (ESA archive). The full star lists are not attached."
credit:
  observed_by: "ESA Gaia; GALAH, RAVE, LAMOST and APOGEE surveys"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below. The flag is described in the Gaia DR4 documentation, section 6.5.2.3; Lobel et al. (2026, arXiv:2612.02866) describe the outlier marks and warn about faint stars."
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC. Public survey data from GALAH, RAVE, LAMOST and SDSS."
known_check:
  date: "2027-01-01"
  sources:
    - "Gaia DR4 documentation, sections 6.5.2.3 and 25.2.5, and the DR4 known-issues page"
    - "arXiv:2612.02866 (every passage on faint stars and on this flag), and a search for the flag's name in arXiv:2612.02792, 2612.04042, 2612.05093 and 2612.07386"
    - "arXiv and Zenodo by the flag's name and by topic, and a web search"
    - "Skydex list of findings and the text of all entries, by the flag's name"
  result: "The documentation names very cool, hot and very bright stars as corners where the flag can be too high, and the paper warns about faint stars in general and about a related quantity, rv_chisq_pvalue. We found no measured false-alarm rate for this flag near its faint limit. ADS was not searched, and the DR4 velocity validation paper (Katz 2026) could not be found."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-velocity-flag-false-alarms-faint-stars/chart.csv", "x": "grvs", "y": ["percent"], "err": "error", "by": "sample"}
    mode: "scatter"
    x_label: "Brightness GRVS (magnitudes, fainter to the right)"
    y_label: "Steady stars with the flag above 20 (%)"
    series:
      - label: "GALAH, RAVE and LAMOST stars"
        style: points
        points:
          [[9.125, 1.64, 0.21], [9.375, 1.37, 0.17], [9.625, 0.9, 0.12], [9.875, 0.77, 0.1], [10.125, 0.88, 0.1], [10.375, 0.69, 0.08], [10.625, 0.58, 0.07], [10.875, 0.69, 0.08],
           [11.125, 0.91, 0.09], [11.375, 1.71, 0.12], [11.625, 4.29, 0.21], [11.875, 8.91, 0.4]]
      - label: "APOGEE stars"
        style: points
        points:
          [[9.125, 0.71, 0.41], [9.375, 1, 0.41], [9.625, 0.44, 0.26], [9.875, 0.36, 0.21], [10.125, 0.21, 0.15], [10.375, 0.24, 0.14], [10.625, 0.37, 0.15], [10.875, 0.34, 0.14],
           [11.125, 0.7, 0.18], [11.375, 0.77, 0.18], [11.625, 1.97, 0.26], [11.875, 5.85, 0.41]]
---

## Plain-language summary
Gaia measures how fast stars move toward or away from us. If that speed changes, the star may have a hidden partner, so Gaia's newest catalogue includes a number that marks such stars. We tested it on stars that other telescopes had found steady. For the faintest stars that carry the number, 6 to 9 in every 100 steady stars are marked as strongly changing. For stars a few times brighter it is fewer than 1 in 100. Most of these false alarms come from one or a few outlying measurements, and Gaia's own tables contain what is needed to spot them.

## Introduction
The number is called `rv_renormalised_gof`. It compares the scatter of a star's velocities with the scatter that is usual for stars of its temperature and brightness. For steady stars it should spread around 0 with a width of 1, and the documentation takes values above 4 as likely variability. It exists for GRVS, Gaia's brightness in the near infrared, from 5.5 to 12. We use the GRVS value in `all_source_rvs.external_apparent_grvs`; `gaia_source.grvs_mag` can differ from it by up to 0.45 mag. Searches for hidden companions often start from its highest values.

Some limits were already known. The documentation (section 6.5.2.3) lists cool stars below about 3625 K, faint stars hotter than about 11875 K, and hot stars brighter than GRVS 7.5 as regions where "the estimation of the UWE mode is less reliable" and the flag can come out too high. Lobel et al. (2026) discuss a related quantity, `rv_chisq_pvalue`. They write on page 9 that an excess of faint detections "should therefore not be interpreted as evidence that all of these sources are intrinsically RV-variable". For most studies of variability they recommend starting from the robust values, which leave out outliers, and always checking the outlier marks.

## Methods
We chose steady stars from repeat observations by GALAH, RAVE and LAMOST: at least two visits, at least 180 days apart, all agreeing within 3 sigma. We left out the cool and the faint hot stars named in the documentation. The star list and the test were fixed before we read the Gaia flag. We then counted stars above 20, a level far beyond chance, at GRVS 10 to 11 and at 11.75 to 12.

APOGEE gave a separate sample with a tighter rule (visits at least 180 days apart, scatter at most 0.5 km/s), and no star is in both.

To look for the cause we used `rv_uwe` and `rv_uwe_robust`. Both measure a star's scatter relative to its errors, and the second leaves out velocities that Gaia marks as outliers. We recomputed the flag with the second, keeping Gaia's own scale factor. We tried this on the first sample, then repeated it on APOGEE.

## Results
In the first sample 8.9% of steady faint stars exceed 20, against 0.7% of the brighter ones. All three surveys show the rise (7.7%, 8.9% and 10.6% against 0.3%, 1.0% and 0.6%). APOGEE gives 5.9% against 0.3%. The share starts to rise near GRVS 11.25, as the chart shows. Above the usual threshold of 4, the faint shares are 16% and 9%, against 6% and 3%.

Undetected partners or loose errors do not explain the rise. Keeping only stars whose visits agree within 1 km/s with errors below 1 km/s, the shares are 7.7% and 0.3%. The choice of steady stars does not create the rise either: among 47,709 stars taken without any test of steadiness, the share goes from 1.8% to 10.2%.

The flagged faint stars share one property. In 96% of them Gaia marks at least one velocity as an outlier, usually one to three out of about 39. Among unflagged faint stars this is 10% in the first sample and 4% in APOGEE. Their typical scatter is 11 to 14 times the expected errors with all velocities and 1.1 times without the outliers. The recomputed flag exceeds 20 for 0.8% and 0.3% of faint stars, against 0.6% and 0.2% of brighter ones.

## Discussion
For this flag the false alarms come mainly from a few outlying velocities, which enter the published flag with full weight. We did not inspect the spectra, so we cannot say why those velocities are off.

What to do:

- In a list of 1,000 steady stars at GRVS 11.75 to 12, expect about 60 to 90 with the flag above 20, and about 90 to 160 above 4.
- Compare `rv_uwe` with `rv_uwe_robust`. If the scatter vanishes without the outliers, look at the single velocities before claiming a partner. Do not use this as a filter by itself: of 18 faint stars that have a velocity orbit in Gaia DR4 and a flag above 20, only 2 stay above 20 without the outliers, and 9 stay above 4. That sample is small and was not chosen at random.
- The documentation (section 25.2.5) suggests requiring `rv_chisq_pvalue` below 0.01, the flag above 4 and at least 10 good velocities together. That helps. With the flag above 20 in this rule, 2.6% and 1.3% of steady faint stars remain.

Limits: a star on a very stretched orbit changes speed only briefly, and leaving out outliers could hide it. We tested how many real pairs are lost only on those 18 stars. The ground-based visits and Gaia's were made at different times, so some flagged stars may be real variables, and the rates are upper limits. We had seen a rise in earlier APOGEE counts before we planned this test. The flag was empty for 6% of the first sample. Stars brighter than GRVS 9 also show a raised share (2 to 5%), which we did not study. Stars fainter than GRVS 12 have no flag and are not covered.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (mainly Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
