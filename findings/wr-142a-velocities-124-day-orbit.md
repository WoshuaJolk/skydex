---
id: wr-142a-velocities-124-day-orbit
name: "WR 142a: the Wolf-Rayet star itself moves on its 124-day Gaia orbit"
batch_count: null
short_description: "Old Keck spectra show a Wolf-Rayet star swinging by 40 km/s around an unseen companion of unknown kind"
claim: "Public Keck spectra from 2005 to 2018 show the Wolf-Rayet star WR 142a (WC8) moving with a semi-amplitude of 40 km/s (34 to 47, 95 %), which supports the 124-day orbit that two teams published from Gaia DR4. The companion gives at most 29 % of the light near 1.08 micron, a limit worked out after the spectra had been seen. What it is stays open: this is not evidence for a black hole."
claim_type: confirmation
kind: "Wolf-Rayet star with an unseen companion"
uat:
- Wolf-Rayet stars
- Radial velocity
- Binary stars
moving: false
discoverer: "Prashanth BN (@praz88)"
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/wr-142a-velocities-124-day-orbit/figure.png
  figure_caption: "(a) WR 133, a known binary used as a test. (b) WR 142a on 10 nights with the fitted orbit. Error bars are the scatter left after each fit, 7.7 and 7.0 km/s. Velocities are drawn from the zero line of each fit, so the points in (b) lie about 3.3 km/s below the values in the table of velocities (Figure 1 of the Zenodo note)."
coords:
  ra_deg: 306.0258
  dec_deg: 41.4261
  epoch_mjd: null
identifiers:
- WR 142a
- 2MASS J20240619+4125339
- Gaia DR3 2068434332539101056
- doi:10.5281/zenodo.25825233
summary_rows:
- label: Semi-amplitude
  value: 40 km/s
  dim: "34 to 47 km/s (95 %)"
- label: Period, velocities alone
  value: 125.0 d
  dim: "124.7 to 125.2 d leave a scatter of 8 km/s or less; the best fit, 124.97 d, is 2.6 published errors from the 124.34 +- 0.24 d of Gaia; two later fits of the Gaia passes give 124.4 +- 0.4 d: no conflict, but they could hardly have shown one"
- label: Companion
  value: about 6 to 16 Suns
  dim: "for 34 to 47 km/s, a star of 7 to 20 Suns and the tilt of the Gaia orbit; 5 to 18 with the error of the tilt"
- label: Light of the companion
  value: at most 29 %
  dim: "near 1.08 micron; worked out after the spectra had been seen"
reproduce:
  command: python3 findings/code/wr-142a-velocities-124-day-orbit/reproduce.py
  files:
  - path: findings/code/wr-142a-velocities-124-day-orbit/reproduce.py
    label: Fits the ten velocities with the period held or free, and shuffles the nights with the period held at 124.34 d
  - path: findings/code/wr-142a-velocities-124-day-orbit/wr142a-nightly-velocities.csv
    label: The ten nightly velocities (copy of the table in the Zenodo record)
  repo: https://doi.org/10.5281/zenodo.25825233
  data_inputs: "Keck Observatory Archive, NIRSPEC spectra of WR 142a, filter NIRSPEC-1. Methods, controls and the failed test are described in the Zenodo note. My fit of the Gaia passes uses the public Gaia DR4 epoch astrometry of source 2068434332539101056; its code is available on request, and the code of Avi Agola's fit is public with the follow-up under this page."
credit:
  observed_by: "W. M. Keck Observatory, NIRSPEC (engineering time in 2005 and July 2007; programmes led by Armandroff, Urbaneja and H. Lewis), through the Keck Observatory Archive; ESA Gaia"
  measured_by: "Prashanth BN, with AI agents (Claude, Anthropic) that wrote the programs, ran the analysis and drafted the text"
  found_by: "The orbit: Deshmukh et al. 2026 (arXiv:2612.37682) and Liu et al. 2026 (arXiv:2612.38816). The velocities: Prashanth BN (@praz88). Avi Agola (@Phytonking) was the first I know of to compare the single Gaia passes with these velocities, in the follow-up under this page."
data:
  survey: "Keck NIRSPEC; Gaia"
  release: "Keck Observatory Archive, nights from 2005 to 2018; Gaia DR4 through the two papers and, for the period, its epoch astrometry of source 2068434332539101056"
  usage_rules: "Public archive data; derived table only, CC BY 4.0. This research has made use of the Keck Observatory Archive (KOA), which is operated by the W. M. Keck Observatory and the NASA Exoplanet Science Institute (NExScI), under contract with the National Aeronautics and Space Administration. This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement."
known_check:
  date: '2026-12-31'
  sources:
  - "arXiv, SIMBAD (Harvard copy, to October 2026), Zenodo, GitHub (repositories), Hugging Face and the web"
  - "SkyDex, open and closed requests included"
  result: "The orbit is known: two teams published it from Gaia DR4 on 22 and 23 December 2026, from the motion of the light. No published velocities of WR 142a were found before this page; the follow-up under it, of the same day, measured 45 Gaia spectra. Of a 2007 meeting abstract on helium lines of Wolf-Rayet binaries with the same instrument (2007AAS...20925420H) only a summary could be read; it names no velocities. Before this page SkyDex named the star once, on helium-stars-outside-wolf-rayet-catalog, as a known star with a helium line."
reported_to: "Public note, not peer reviewed: doi:10.5281/zenodo.25825233 (31 December 2026)"
---

## Plain-language summary
Two teams saw with Gaia that the light of the Wolf-Rayet star WR 142a circles every 124 days around something unseen. Old public Keck spectra show the star itself moving too, by about 40 km/s, but they cannot say whether the companion is a black hole, one ordinary star or two close ones.

## Introduction
Heavy unseen companions of Wolf-Rayet stars may be black holes or ordinary stars lost in the glare. The Gaia orbit of WR 142a comes from its light alone, so the velocity of the star is an independent test.

## Methods
I measured the shifts of He II 1.0124 and C III 0.9711 micron on 10 nights, with the water lines of the Earth's air as the zero point. The rules and pass marks for the velocities were written first, and the velocities of WR 142a were measured once, after the test stars. The known binary WR 133 came back with 25.9 +- 3.4 km/s against 32.3 +- 3.0 published, which is 1.4 combined errors low. Two WC stars without a proven companion showed no motion by the rule, and artificial motions of 0, 40 and 60 km/s were each recognised in 300 of 300 trials with the 3.4 km/s scatter of the steady stars. With a scatter of 6.9 km/s, close to that of WR 142a, 299 or 300 of 300 were recognised, but a true 50 km/s was taken for 40 km/s in 143 of 300. A WN star, WR 128, scattered by 10.7 km/s and was left out of the error estimate by choice.

## Results
A circular orbit fitted to the velocities and the published period together gives 40.0 +- 3.3 km/s at 124.82 days, which is a compromise between the two. A companion giving no light predicts 40 +- 4 km/s, but one ordinary star or two close ones can also fit. At the bottom of the star's helium absorption near 1.08 micron 24 % of the light is left, so the companion gives at most 29 % (the mean plus 2 errors), which rules out a giant that outshines the star. This limit was not a blind test: its rules were written after the spectra of WR 142a had been seen. The absorption is as dark with the companion in front of the wind as behind it, so the wind is not hiding a bright companion; this comparison by place in the orbit was added after looking.

| Period | Semi-amplitude | Scatter left |
|---|---|---|
| 124.34 d, published | 36.1 km/s | 14.6 km/s |
| 124.82 d, compromise | 40.0 km/s | 7.0 km/s |
| 124.97 d, velocities alone | 40.7 km/s | 6.1 km/s |

## Discussion
**The period is not settled.** The velocities alone want 124.97 days, 2.6 published errors from the 124.34 +- 0.24 days of Deshmukh et al.; the 124.37 +- 0.64 days of Liu et al. allow it. In the follow-up under this page Avi Agola (@Phytonking) fitted the single Gaia passes and found 124.4 +- 0.4 days. My own fit, made after reading it, gives the same: the same passes, a separate program, and about 0.14 mas of error added to each pass. With that error there is no conflict, but the passes are not sharp enough to show one: of 500 artificial orbits of 124.97 days, only 35 % excluded 124.34 days at 95 %. If the nights are shuffled and the period may move, as it does to 124.82 days for the real order, they fit as well as the real order with a chance of 0.0002. With the period held at 124.34 days, where the real order itself fits worse, the chance is 0.0045. The fits with the period held or free, and the trials with a scatter of 6.9 km/s, were made after the result was known.

**What failed.** A search for faint lines of the companion found only 15 of 100 artificial companions giving 13 % of the light, where 80 were needed, so it was not run on WR 142a and says nothing about its companion.

**What would decide it.** Sharper and cleaner infrared spectra near both ends of the velocity curve. Lines moving against the star would prove an ordinary companion; their absence would strengthen the case for a dark one without proving it.

Claude (Anthropic) was used, at my direction, to write the analysis code, analyze the data, make the figures, search the literature, and draft this text. I reviewed the text and take responsibility for it. Corrected on 2 January 2027: the first version of this page called the difference between the periods a disagreement I could not explain. The velocities, the table, the program and the figure are unchanged. Licence CC BY 4.0.
