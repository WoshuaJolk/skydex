---
id: eclipsing-pairs-equuleus-to-pisces-2026-12
name: "Ten faint eclipsing star pairs from Equuleus to Pisces, eight of them on no list we found"
batch_count: 10
short_description: "Eight eclipsing pairs we couldn't find listed anywhere, and two noticed before whose orbits we settle"
claim: "Eight stars between Gaia magnitude 15.2 and 17.2 are eclipsing pairs with orbits of 0.74 to 12.6 days, and we found none of them listed as eclipsing. Two more had been noticed before. For TIC 372901862 we find an orbit of 6.6187 days, twice the length published this month, and for TIC 51494314 we show that a known 0.6367-day cycle includes eclipses. All ten show two unequal or unevenly spaced eclipses per orbit in at least two TESS sectors."
claim_type: candidate catalog
status: candidate
kind: eclipsing-binary-candidates
uat: [Eclipsing binary stars, Detached binary stars, Light curves]
moving: false
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: null
  figure: findings/assets/eclipsing-pairs-equuleus-to-pisces-2026-12/light-curves.webp
  figure_caption: "TESS brightness of all ten stars, folded on the orbits given here. The dip at 0 is the main eclipse and the other is the second. Blue stars are on no eclipsing list we found, and green ones had been noticed before. In TIC 310850374 the second eclipse is well off the halfway point, so that orbit is stretched."
coords: {ra_deg: 345.415891, dec_deg: 21.375255, epoch_mjd: null}
identifiers: [TIC 245318687, TIC 310850374, TIC 28491341, TIC 376356921, TIC 248556050, TIC 250282962, TIC 125826700, TIC 459691263, TIC 372901862, TIC 51494314]
summary_rows:
- {label: no eclipsing listing found, value: "8 stars", dim: "in the lists named below"}
- {label: noticed before, value: "2 stars", dim: "TIC 372901862 and TIC 51494314, details below"}
- {label: orbits, value: "0.64 to 12.6 days", dim: "settled by two different eclipses in each"}
reproduce:
  command: null
  files:
  - {path: findings/code/eclipsing-pairs-equuleus-to-pisces-2026-12/catalogue.csv, label: 'All ten stars: positions, orbits, eclipse times and depths, and earlier listings'}
  - {path: findings/code/eclipsing-pairs-equuleus-to-pisces-2026-12/folded_light_curves.csv, label: 'The folded TESS brightness of every star'}
  data_inputs: TESS full-frame images (MAST), ZTF DR23 light curves (IRSA), Gaia DR4 (ESA). All public.
credit: {observed_by: NASA TESS; Zwicky Transient Facility; ESA Gaia, measured_by: 'Claude (Anthropic), from public images and light curves', found_by: 'Paul Friend, with search and analysis by Claude (Anthropic). TIC 372901862 was classed as eclipsing by Gaia and given an orbit by Bustabad Alonso (2026). The cycle of TIC 51494314 was first listed by ATLAS (Heinze et al. 2018)'}
data: {survey: NASA TESS, release: 'Full-frame images; ZTF DR23; Gaia DR4', usage_rules: Public archive data}
known_check:
  date: '2026-12-30'
  sources:
  - EMONT catalogue of 100,000 eclipsing binaries and its supplement (Montes 2026, Zenodo 24886983), by position out to 42 arcsec
  - Eclipses by Appointment (Snowstar38, GitHub), its systems table on 30th December 2026, by position out to 42 arcsec
  - AAVSO VSX, live site, including neighbours out to 72 arcsec
  - Gaia DR4 automatic variable class
  - TESS Ten Thousand Catalog of eclipsing binaries (Kostov et al. 2025), including its automated table 2
  - TESS eclipsing binary lists of IJspeert et al. (2021 and 2024) and Prsa et al. (2022), and APOGEE double-lined binaries (Kounkel et al. 2021)
  - ASAS-SN, ATLAS, ZTF (Chen et al. 2020) and the Gavras et al. (2023) compilation of variable stars
  - SCoPe machine-learning classes for ZTF light curves (Zenodo 20057104), and the ZTF classes in VizieR J/A+A/705/A247
  - About 185 other recent Zenodo records on eclipsing or variable stars, to 30th December 2026, by TIC number, Gaia number and position
  - RAVEN planet search of TESS images (Lafarga et al. 2026)
  - A GitHub code search for each star's TIC and Gaia number
  - ALeRCE automatic classes for ZTF alerts
  - SIMBAD, South African mirror with data to April 2026
  - Ogiebo Survey files and Skydex findings, by TIC and Gaia number
  result: "None of the first eight is listed as eclipsing in these. Several are known to vary. TIC 248556050 is listed as a spotted star with a 2.82-day cycle in the ZTF catalogue and VSX, TIC 125826700 is in VSX as a variable of unknown type, and Gaia DR4 puts it in its young star class. Gaia DR4 classes six of the other seven as variable in the way that spotted, Sun-like stars are, and gives no type for TIC 245318687. Of the last two, TIC 372901862 is classed as eclipsing by Gaia DR3 and DR4, VSX gives it a period of 0.377 days, and Bustabad Alonso (Zenodo 25659079) gives 3.3093 days, half our orbit. TIC 51494314 is in the ATLAS variable star list (Heinze et al. 2018) with a cycle of 0.636509 days, matching our orbit, but classed as a smooth wave. Gaia DR3 and VSX list it as a rotating star with a 0.599-day cycle. SCoPe's score for it being eclipsing is 0.88 in one of its ZTF light curves. We haven't searched every published table for each star, so an earlier report could have been missed."
reported_to: Nowhere else
---

## Plain-language summary

These are pairs of stars that circle each other almost edge-on to us, so each star passes in front of the other once a lap and the light dips. For all ten we've worked out how long a lap takes.

We couldn't find eight of them on any list of eclipsing stars. The other two had been noticed before, so they aren't our finds. For one of those we think the lap is twice as long as the published one, and for the other we show that the star's known rhythm includes eclipses.

## Methods

We searched TESS full-frame images for repeating dips and measured both eclipses of each star. TESS pixels are wide enough to mix neighbouring stars together, so we then looked for the main eclipse, at the predicted times, in ZTF, which separates the stars much better.

A star made this list only if it passed three tests:

1. The eclipses repeat in at least two TESS sectors.
2. ZTF shows the main eclipse on the star itself, at more than five times the noise and between 60% and 160% of the depth in TESS.
3. The two eclipses differ in depth or aren't evenly spaced, so the lap isn't half as long.

As a check, a second program, written separately, measured all ten again from the TESS images. It gave the same lap for every one.

## Results

The first eight stars are on no eclipsing list we found. The last two had been noticed before. Depths are percentages.

| TIC | Constellation | Gaia G | Orbit (days) | Main dip, TESS | Second dip, TESS | Main dip, ZTF | Second dip, ZTF | TESS sectors |
|---|---|---:|---:|---:|---:|---:|---:|---|
| 245318687 | Pegasus | 15.18 | 6.8494 | 4.0 | 1.9 | 2.7 | 1.3 ± 0.4 | 56, 83 |
| 310850374 | Pisces | 15.70 | 12.5789 | 5.7 | 4.1 | 5.4 | 2.2 ± 0.6 | 42, 56, 70, 83, 92 |
| 28491341 | Pegasus | 15.90 | 7.5793 | 7.8 | 1.7 | 9.2 | 1.0 ± 1.3 | 56, 83 |
| 376356921 | Aquarius | 16.09 | 1.9521 | 10.2 | 2.0 | 9.3 | -1.4 ± 0.7 | 55, 82 |
| 248556050 | Aquarius | 16.21 | 1.5483 | 5.0 | 2.1 | 5.0 | 0.9 ± 0.8 | 55, 82 |
| 250282962 | Aquarius | 16.99 | 0.7394 | 9.3 | 3.5 | 8.3 | 0.7 ± 0.4 | 55, 82, 92 |
| 125826700 | Delphinus | 17.17 | 1.8727 | 10.0 | 8.8 | 10.1 | 6.8 ± 0.5 | 55, 82 |
| 459691263 | Equuleus | 17.23 | 8.3412 | 9.2 | 4.3 | 13.3 | 3.9 ± 1.0 | 55, 82 |
| 372901862 | Pegasus | 15.63 | 6.6187 | 18.8 | 13.7 | 24.7 | 8.9 ± 0.4 | 55, 82 |
| 51494314 | Aquarius | 15.84 | 0.6367 | 6.0 | 2.2 | 8.6 | -0.7 ± 0.4 | 54, 81, 92 |

TIC 310850374 has the longest orbit. Its second eclipse comes 57% of the way round instead of halfway, so the orbit is stretched. Gaia DR4 gives it a temperature of about 3,960 K, which makes it a cool, orange-red star.

In TIC 372901862 the eclipses take turns at about 19% and 14% deep in TESS, and 25% and 9% in ZTF. That's why we think a lap is 6.6187 days and not 3.3093. The second eclipse also comes about an hour early.

## Discussion

ZTF confirms the main eclipse on every star, but it shows the second one clearly in only five: TIC 245318687, 310850374, 125826700, 459691263 and 372901862. For the other five, the second eclipse is seen by TESS alone. That's what we'd expect if the companion is cooler, because TESS sees redder light than ZTF does, but we haven't proved it. TIC 459691263 is the faintest and noisiest star here, so its depths are the least certain.

ZTF can't separate stars closer together than about 1 to 2 arcseconds. A few of these could be triples, with the eclipse belonging to a companion too close to see.

Treat the depths as rough. They're averages over the middle third or so of each eclipse, and they depend on how light from neighbours is taken away. We haven't worked out masses or sizes. That needs spectra.

"Not on the lists we checked" isn't proof that nobody has noticed a star before. If you know of an earlier report of any of them, please say and we'll correct the page.
