---
id: eclipsing-pairs-tess-ztf-gaia-2026-12
name: "Orbits for 21 faint eclipsing star pairs, five of them on no list we found"
batch_count: 21
short_description: "Five eclipsing pairs on no list we found, five flagged before, and 11 whose orbit differs from the EMONT catalogue"
claim: "Five stars between Gaia magnitude 15.5 and 17.1 are eclipsing pairs with orbits of 2.3 to 12.5 days, and we found none of them listed as eclipsing. Five more had been flagged as eclipsing by Gaia DR4 or, in one case, listed under a neighbouring star, and we give their orbits. Another 11 are in the EMONT catalogue (Montes 2026), and we find a different orbit for each, most often half the length listed there. All 21 show two unequal eclipses per orbit in at least two TESS sectors."
claim_type: candidate catalog
status: candidate
kind: eclipsing-binary-candidates
uat: [Eclipsing binary stars, Detached binary stars, Light curves]
moving: false
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-29'
viewer: figure
images:
  cutout: null
  figure: findings/assets/eclipsing-pairs-tess-ztf-gaia-2026-12/light-curves.webp
  figure_caption: "TESS brightness of all 21 stars, folded on the orbits given here. The dip at 0 is the main eclipse and the other is the second. In TIC 189959684 and TIC 233175979 the second eclipse is clearly off the halfway point, so those orbits are stretched."
coords: {ra_deg: 148.161699, dec_deg: 82.360521, epoch_mjd: null}
identifiers: [TIC 346444634, TIC 139150311, TIC 189959684, TIC 55097816, TIC 137674795, TIC 81214437, TIC 203293707, TIC 286836705, TIC 241230951, TIC 142089149, TIC 458390092, TIC 233175979, TIC 306244977, TIC 87950073, TIC 444863689, TIC 393251866, TIC 239187381, TIC 99133964, TIC 165015314, TIC 307564383, TIC 252950482]
summary_rows:
- {label: no eclipsing listing found, value: "5 stars", dim: "in the lists named below"}
- {label: flagged before, value: "5 stars", dim: "4 classed as eclipsing by Gaia DR4, 1 listed under a neighbour by IJspeert et al. 2024"}
- {label: different orbit, value: "11 stars", dim: "already in the EMONT catalogue, Montes 2026"}
- {label: orbits, value: "1.57 to 12.5 days", dim: "settled by two different eclipses in each"}
reproduce:
  command: null
  files:
  - {path: findings/code/eclipsing-pairs-tess-ztf-gaia-2026-12/catalogue.csv, label: 'All 21 stars: positions, orbits, eclipse times and depths, and earlier listings'}
  - {path: findings/code/eclipsing-pairs-tess-ztf-gaia-2026-12/folded_light_curves.csv, label: 'The folded TESS brightness of every star'}
  data_inputs: TESS full-frame images (MAST), ZTF DR23 light curves (IRSA), Gaia DR4 epoch photometry (ESA). All public.
credit: {observed_by: NASA TESS; Zwicky Transient Facility; ESA Gaia, measured_by: 'Claude (Anthropic), from public images and light curves', found_by: 'Paul Friend, with search and analysis by Claude (Anthropic). 11 of the stars are in the EMONT catalogue by Jose Montes, and 6 of those were also classed as eclipsing by Gaia DR4. Gaia DR4 classed 4 others as eclipsing, and IJspeert et al. 2024 listed 1 under a neighbour'}
data: {survey: NASA TESS, release: 'Full-frame images; ZTF DR23; Gaia DR4', usage_rules: Public archive data}
known_check:
  date: '2026-12-29'
  sources:
  - EMONT catalogue of 100,000 eclipsing binaries and its supplement (Montes 2026, Zenodo 24886983), by position out to 42 arcsec
  - AAVSO VSX, live site, including neighbours out to 72 arcsec
  - Gaia DR4 automatic variable class and eclipsing binary table
  - TESS Ten Thousand Catalog of eclipsing binaries (Kostov et al. 2025), including its automated table 2, by position out to 42 arcsec
  - TESS eclipsing binary lists of IJspeert et al. (2021 and 2024) and Prsa et al. (2022), by position out to 42 arcsec
  - APOGEE double-lined binaries (Kounkel et al. 2021) and SuperWASP eclipsing binaries (Schanche et al. 2019)
  - ASAS-SN, ATLAS, ZTF (Chen et al. 2020), Catalina, KELT and WISE variable star lists, and the Gavras et al. (2023) compilation
  - SCoPe machine-learning classes for ZTF light curves (Zenodo 20057104), and the ZTF classes in VizieR J/A+A/705/A247
  - Gaia DR4 dip candidate catalogue (Zenodo 25637048) and SearchChev (Zenodo 24867256)
  - About 180 other recent Zenodo records on eclipsing or variable stars, by TIC number, Gaia number and position
  - Eclipses by Appointment (Snowstar38, GitHub), all its tables to 29th December 2026
  - RAVEN planet search of TESS images (Lafarga et al. 2026), and the public GitHub projects eumemic/exoplanets, Kuberwastaken/planethunt and theosteige/astra-exoplanets
  - About 165 other public GitHub projects on TESS, eclipsing stars and planet searches, plus a GitHub code search for each star's TIC and Gaia number
  - ALeRCE automatic classes for ZTF alerts
  - SIMBAD, South African mirror with data to April 2026
  - Ogiebo Survey files and Skydex findings, by TIC and Gaia number
  result: "None of the first five is listed as eclipsing in these. They aren't unknown as variable stars. Gaia DR4 classes four of them as variable in the way that spotted, Sun-like stars are, and gives no type for the fifth, TIC 137674795. SCoPe's automatic scores rate TIC 346444634, 139150311 and 55097816 as probably variable, but none gets a score above about 0.5 for eclipsing, and none has the right orbit. One of its periods for TIC 139150311 is half ours. The other two aren't in the SCoPe files. Of the next five, Gaia DR4 classes four as eclipsing without giving an orbit, and IJspeert et al. (2024) list TIC 81214439 with a period of about 8.256 days, though the eclipse belongs to TIC 81214437, 14 arcsec away. The last 11 are all in the EMONT catalogue, and six of those are also classed as eclipsing by Gaia DR4. Kostov et al. (2025) list a neighbour of one of them, TIC 99133964. We haven't searched every published table for each star, so an earlier report could have been missed."
reported_to: Nowhere else
---

## Plain-language summary

These are pairs of stars that circle each other almost edge-on to us, so each star passes in front of the other once a lap and the light dips. For all 21 we've worked out how long a lap takes.

Five of them we couldn't find on any list of eclipsing stars. Another five had been picked out before by an automatic search, but without an orbit or under the wrong star. The other 11 are in EMONT, a catalogue of 100,000 eclipsing pairs that Jose Montes published in December 2026. So those 11 aren't our finds. What we add is a different length of lap, because TESS shows a second, shallower eclipse that settles it.

## Methods

We searched TESS full-frame images for repeating dips and measured both eclipses of each star in every sector we used. TESS pixels are wide enough to mix neighbouring stars together, so we then looked for the same eclipse, at the predicted times, in ZTF or Gaia DR4 brightness measurements, which separate the stars much better.

A star made this list only if it passed three tests:

1. The eclipse repeats in at least two TESS sectors with a steady depth.
2. ZTF and Gaia together have at least three measurements that catch it on the star itself, at more than five times the noise and between 60% and 160% of the depth in TESS.
3. The two eclipses are clearly different in depth, so the lap isn't half as long. The main eclipse is also the same on odd and even laps, with the second one in between, so the lap isn't twice as long.

As a check, a second program, written separately, measured all 21 again from the TESS images. It gave the same lap for every one.

## Results

Main eclipses are between 9% and 43% deep. The first five stars here are on no eclipsing list we found. The next five had been flagged before.

| TIC | Constellation | Gaia G | Orbit (days) | Main dip (%) | Second dip (%) | Seen on the star by |
|---|---|---:|---:|---:|---:|---|
| 346444634 | Camelopardalis | 15.53 | 6.5308 | 9.3 | 6.3 | ZTF and Gaia DR4 |
| 139150311 | Lynx | 15.56 | 7.1804 | 43.0 | 19.1 | ZTF |
| 189959684 | Auriga | 15.92 | 7.6858 | 40.2 | 9.0 | ZTF and Gaia DR4 |
| 55097816 | Camelopardalis | 16.38 | 12.5231 | 25.3 | 4.7 | ZTF |
| 137674795 | Ursa Major | 17.15 | 2.2664 | 17.9 | 11.7 | ZTF and Gaia DR4 |
| 81214437 | Lynx | 15.10 | 8.2523 | 18.0 | 1.6 | ZTF and Gaia DR4 |
| 203293707 | Libra | 16.16 | 2.1607 | 30.3 | 13.5 | ZTF |
| 286836705 | Auriga | 16.31 | 5.6242 | 17.1 | 9.6 | ZTF and Gaia DR4 |
| 241230951 | Auriga | 16.64 | 1.9779 | 21.3 | 13.5 | ZTF and Gaia DR4 |
| 142089149 | Camelopardalis | 16.89 | 6.5042 | 24.1 | 12.4 | ZTF and Gaia DR4 |

These 11 are in the EMONT catalogue, with a different orbit.

| TIC | Constellation | Gaia G | Our orbit (days) | Main dip (%) | Second dip (%) | EMONT name | EMONT orbit (days) | EMONT orbit is |
|---|---|---:|---:|---:|---:|---|---:|---|
| 458390092 | Lynx | 15.50 | 4.3659 | 22.4 | 3.2 | V95413 | 21.8312 | five times ours |
| 233175979 | Ursa Minor | 15.73 | 6.6112 | 19.1 | 3.1 | V98782 | 13.2221 | twice ours |
| 306244977 | Lynx | 15.77 | 2.6268 | 15.8 | 1.9 | V53190 | 5.2537 | twice ours |
| 87950073 | Gemini | 15.79 | 4.2651 | 15.4 | 8.5 | V90971 | 8.5301 | twice ours |
| 444863689 | Lynx | 15.91 | 4.2283 | 20.3 | 4.3 | V53254 | 1.4094 | a third of ours |
| 393251866 | Camelopardalis | 16.20 | 9.2080 | 35.2 | 17.3 | V95397 | 18.4153 | twice ours |
| 239187381 | Gemini | 16.21 | 2.5808 | 31.9 | 6.8 | V51209 | 5.1617 | twice ours |
| 99133964 | Lynx | 16.22 | 2.3846 | 33.7 | 9.2 | V57976 | 4.7693 | twice ours |
| 165015314 | Gemini | 16.89 | 1.5712 | 15.6 | 8.1 | V33496 | 2.1998 | 1.4 times ours |
| 307564383 | Auriga | 16.97 | 2.0108 | 36.0 | 20.0 | V38934 | 4.0216 | twice ours |
| 252950482 | Lynx | 17.14 | 1.9326 | 28.9 | 22.1 | V53307 | 0.4755 | about a quarter of ours |

Seven of the 11 are listed at twice our length. If that were right, each of these would show four eclipses a lap, two deep and two shallow, and a pair of stars can only make two. The EMONT orbits for these stars come from ground-based ZTF data, where a shallow second eclipse is easy to miss. This is only a small part of that catalogue. For 22 other stars we compared, its orbit and ours agree.

## Discussion

ZTF and Gaia can't separate stars closer together than about 1 to 2 arcseconds. A few of these could be triples, with the eclipse belonging to a companion too close to see.

Treat the depths as rough. They're averages over the middle third or so of each eclipse, and they depend on how light from neighbours is taken away. ZTF's depths agree with them to within about a quarter for 20 of the 21. The exception is TIC 252950482, where ZTF sees a deeper dip. We haven't worked out masses or sizes. That needs spectra, and these stars are too faint for Gaia's.

"Not on the lists we checked" isn't proof that nobody has noticed a star before. If you know of an earlier report of any of them, please say and we'll correct the page.
