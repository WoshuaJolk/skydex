---
id: flares-in-galaxy-centers-2014-2020
name: "53 flares in galaxy centers, 2014 to 2020: 22 look like a star torn apart by a black hole, 11 of them are in no list we asked, and their cause stays open"
batch_count: 53
short_description: "53 flares in galaxy centers: 22 look like torn stars, 11 of them are in no list we asked. Their cause is open."
claim: "In Gaia DR4 light curves of 3,314,291 galaxies (July 2014 to January 2020, more than 30 degrees from the Milky Way's plane, rough redshift below 0.30) 53 show one clear flare in the exact center that does not turn red. By words fixed beforehand 22 look like tidal disruption events. Of these, 5 are published ones, 6 were known to others, and 11 are in no list we asked: candidates, none with a spectrum from the flare. Our test for restless black holes failed: up to 45 false flares among 21 counted and 65 among 18 can't be excluded. So we claim no new tidal disruption event and give no rate. Upper limits are 24.2 and 14.8 per 100,000 galaxies and year (95%), perhaps too low, because flares with long tails are lost. The published rate is 3.2."
claim_type: archival survey
kind: galaxy-center-flares
uat:
- Tidal disruption
- Galaxy nuclei
- Supermassive black holes
- Transient sources
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-27'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/flares-in-galaxy-centers-2014-2020/lights.webp
  figure_caption: "Light of three galaxy centers in Gaia's data, usual light = 1. Top: a known torn star. Below: our two strongest flares in no list we asked. The months are those of the fitted peak."
identifiers:
- J1420+4834
- J2309+1200
- J1320-1640
- J1138-2053
- J0023-0140
- J0122+1757
- J0351-3646
- J0250-4307
- J0535-5415
- J0024-4357
- J0339-3958
summary_rows:
- label: Clear flares in the center that don't turn red
  value: "53"
  dim: "in 3,314,291 galaxies, July 2014 to January 2020"
- label: They look like a torn star
  value: "22"
  dim: "5 published torn stars, 6 known to others, 11 in no list we asked"
- label: How many were torn stars?
  value: "can't tell"
  dim: "our test for restless black holes failed"
- label: Upper limits
  value: "24.2 and 14.8"
  dim: "torn stars a year in 100,000 galaxies, two counts, 95%; perhaps too low"
- label: Published rate
  value: "3.2"
  dim: "Yao and others 2023; the known torn stars alone already fit it"
- label: Planted flares found again
  value: "1 in 8"
  dim: "12.5 in 100; flares with a long tail are lost"
reproduce:
  command: python3 findings/code/flares-in-galaxy-centers-2014-2020/numbers.py
  files:
  - path: findings/code/flares-in-galaxy-centers-2014-2020/numbers.py
    label: Recalculates the counts, the steps and the upper limits
  - path: findings/code/flares-in-galaxy-centers-2014-2020/flares.csv
    label: All 53 flares with place, date, brightness, every test, our word and who listed them
  - path: findings/code/flares-in-galaxy-centers-2014-2020/slow-flares.csv
    label: The 580 slow flares and the answer of every step
  - path: findings/code/flares-in-galaxy-centers-2014-2020/lights.csv
    label: Light curves of six galaxy centers
  - path: findings/code/flares-in-galaxy-centers-2014-2020/README.md
    label: Columns, credits, and what numbers.py doesn't recalculate
  repo: null
  data_inputs: "Gaia DR4 light curves, places, colors and small spectra (ESA); WISE and NEOWISE; SDSS, DESI and LAMOST spectra; ZTF light curves (IRSA) and alerts (ALeRCE)."
credit:
  observed_by: "Gaia (ESA/DPAC); WISE and NEOWISE (NASA); Zwicky Transient Facility; SDSS, DESI and LAMOST spectra"
  found_by: "The published torn stars, the supernovae and the flares known before: the people and surveys named in the tables. The search and the 11 other flares: @emrgnt-cmplxty"
data:
  survey: "Gaia; NEOWISE; ZTF"
  release: "Gaia DR4 and public archive data"
  usage_rules: "This work has made use of data from the ESA mission Gaia, processed by the Gaia DPAC. Tables and charts are our own (CC BY 4.0)."
known_check:
  date: '2026-12-27'
  sources:
  - "David Bishop's supernova pages 2014 to 2020; Transient Name Server (copy of 22 December 2026); Gaia alerts; NED"
  - "190 torn stars (Transient Name Server; Langis et al. 2025, arXiv 2506.05476)"
  - "Tables of 550 journal volumes since 2015 at VizieR, by place; titles and abstracts of 3,556 arXiv papers, by name"
  - "The whole text of 2,720 arXiv papers since 2015 on torn stars, flares in galaxy centers and changing black holes, by place and name (28 December 2026)"
  - "Anilkumar et al. 2026 (arXiv 2607.28510): 12,251 candidates for flares in galaxy centers from the Zwicky survey, by place"
  - "Zenodo by subject (tidal disruption, Gaia transients, changing-look, nuclear transients), and seven of its records by place"
  - "All texts and tables of Skydex, by place and name, for all 53"
  - "Brandon Lang's collection missed-explosions on GitHub, by place, for all 53 (29 December 2026)"
  - "Gaia DR4's own classes (vari_classifier_result, vari_agn, qso_candidates)"
  - "van Velzen et al. 2011 (arXiv 1009.1627), van Velzen and Farrar 2014 (arXiv 1407.6425), Kostrzewa-Rutkowska et al. 2018 (arXiv 1808.03984), Yao et al. 2023 (arXiv 2303.06523), Majumdar et al. 2026 (arXiv 2612.10806)"
  result: "Of the 22, five are published torn stars and six were known to others. The flares of the other 11 are in none of these lists. The galaxy of one, J2309+1200, is a candidate for a variable source in Xu et al. 2022, by its scatter from 2018 on. Gaia's own program calls the galaxy of another, J0024-4357, an active center. In the whole text of the 2,720 papers all eight published torn stars among the 53 came up and none of the 11. SIMBAD did not answer. Searches for torn stars in archives of visible light are at least as old as van Velzen et al. 2011, and others searched Gaia's data before us. We found no earlier search through the light curves of all Gaia galaxies."
reported_to: "not yet"
---

## Plain-language summary

We went through the light of 3.3 million galaxies, measured by ESA's satellite Gaia from 2014 to 2020, and looked for flares in the exact center. **We found 53 that didn't turn red the way most supernovae do. 22 of them look like a star torn apart by the galaxy's giant black hole, and 11 of these are in no list we asked. What made the 11 flare stays open: our test for black holes that only stir now and then failed. So we claim no torn star and give no rate.**

When a star comes too close to such a black hole, it is torn apart, and the center shines blue for months. A restless black hole can look the same. Five of the 22 are published torn stars, and six were known to others. The published ones alone already fit the published rate, so none of the 11 is needed. We know of no spectrum from the first months of their flares. No astronomer has checked this.

## Results

| What is left of 3,314,291 galaxies | Flares |
|---|--:|
| One clear flare | 2,645 |
| It fades slowly, over 50 or 100 days | 580 |
| The galaxy isn't listed as an active center and doesn't have the infrared color of one | 547 |
| Its infrared light was calm before the flare, or more than 1,500 days after it | 343 |
| The flare doesn't turn red, as supernovae do | 323 |
| It stands surely in the center | 45 |
| With 8 faster or slower ones that stay blue, also in the center | **53** |

Each of the 53 got one of four words that we had fixed before the search:

| Our word | Flares | Published torn stars | Known to others in another way | In no list we asked |
|---|--:|--:|--:|--:|
| Very probably a torn star | 5 | 2 | 1 | **2** |
| Probably a torn star | 17 | 3 | 5 | **9** |
| Very probably a supernova | 4 | 0 | 2 | 2 |
| Can't tell | 27 | 3 | 8 | 16 |

**The 11 in no list we asked**

| Galaxy | RA, Dec (degrees) | Brightest | Flare, magnitude | Peak (usual = 1) | Redshift | Our word |
|---|---|---|--:|--:|--:|---|
| J2309+1200 | 347.35401, +12.00580 | May 2016 | 19.31 | 3.0 | 0.035 | very probably |
| J1420+4834 | 215.02238, +48.57421 | July 2015 | 19.39 | 3.4 | 0.147 | very probably |
| J1320-1640 | 200.10501, -16.67655 | October 2017 | 18.34 | 2.7 | 0.021 | probably |
| J1138-2053 | 174.59988, -20.88525 | June 2016 | 18.94 | 7.2 | ~0.25 | probably |
| J0023-0140 | 5.90099, -1.66728 | January 2019 | 19.06 | 4.8 | ~0.08 | probably |
| J0122+1757 | 20.72011, +17.95424 | July 2019 | 19.28 | 2.5 | 0.057 | probably |
| J0351-3646 | 57.87636, -36.78127 | October 2017 | 19.54 | 3.2 | ~0.11 | probably |
| J0250-4307 | 42.64799, -43.12597 | August 2018 | 19.83 | 3.6 | ~0.10 | probably |
| J0535-5415 | 83.91174, -54.25131 | November 2017 | 19.84 | 1.7 | ~0.08 | probably |
| J0024-4357 | 6.17404, -43.96536 | January 2016 | 20.21 | 2.3 | ~0.20 | probably |
| J0339-3958 | 54.97888, -39.97192 | September 2018 | 20.45 | 1.8 | ~0.13 | probably |

"Flare" is the magnitude of the added light, "peak" the center at its brightest. Redshift stands for distance, a tilde marks Gaia's rough estimate. "Very probably" needs a public spectrum of a quiet galaxy. "Probably" means that there is no clear one.

- **J1420+4834 and J2309+1200** flared 3 ± 4 and 1 ± 4 thousandths of an arcsecond from the middle, and both galaxies have quiet spectra. The blind look at the color couldn't decide for either. The spectrum of J2309+1200 is of 2 December 2016, 200 days after the peak. The flare may still have been in it, so "quiet" isn't as sure there as for the others.
- **The galaxy of J2309+1200 stands in a list of candidates for variable sources** ([Xu and others 2022](https://doi.org/10.3847/1538-4365/ac3f2c)), because its light scattered from 2018 on. That list says nothing about the flare of 2016, so the flare still counts as unlisted. Such scatter often comes from the changing sharpness of the pictures, but it could mean a restless center.
- **Warning: Gaia's own catalog calls J0024-4357 an active center.** That makes a torn star less likely there. A program chose the word from the same light curve that we used, so the flare itself may have earned it. But none of the five published torn stars among the 22 got it. J0024-4357 stays among the 11, because our rule, fixed before the search, used two other lists of active centers.
- **J0122+1757** flared for the Zwicky survey in California, too: blue for at least two months, visible for more than half a year. Ordinary supernovae turn red within weeks, a few rare kinds don't. Also against a torn star: the center was already about 5 percent brighter in green light the year before.

**The other 11 of the 22, known before**

| Galaxy | RA, Dec (degrees) | Brightest | Flare, magnitude | Peak (usual = 1) | Redshift | Our word | Who knew it |
|---|---|---|--:|--:|--:|---|---|
| J1006+0141 | 151.71199, +1.69278 | November 2018 | 16.33 | 17.3 | 0.046 | very probably | 2018hyz, a published torn star |
| J1248+1746 | 192.06344, +17.77402 | December 2014 | 17.34 | 2.8 | 0.021 | very probably | ASASSN-14li, a published torn star |
| J0305-0623 | 46.34449, -6.39276 | February 2019 | 18.42 | 3.8 | 0.037 | very probably | AT 2019bgz, a light without a kind; X-rays changed 31-fold in 2020 ([Grotova and others 2025](https://arxiv.org/abs/2501.04208)) |
| J2039-3045 | 309.78800, -30.75583 | August 2015 | 17.15 | 9.2 | ~0.06 | probably | ASASSN-15oi, a published torn star |
| J0001-2511 | 0.34141, -25.19566 | November 2018 | 17.62 | 6.0 | 0.028 | probably | AT 2018ifr, a supernova in one list; its galaxy an active center in two ([Suresh and others 2025](https://arxiv.org/abs/2601.04457)) |
| J2250-4451 | 342.56705, -44.86486 | October 2018 | 17.65 | 6.2 | ~0.06 | probably | 2018fyk, a published torn star |
| J0319-3007 | 49.96917, -30.11692 | July 2015 | 17.89 | 4.4 | ~0.13 | probably | AT 2015ha, reported by Deepnil Ray in 2026 |
| J0030-6719 | 7.52762, -67.33106 | September 2015 | 18.01 | 3.0 | ~0.08 | probably | AT 2015go, reported by Deepnil Ray in 2026 |
| J1344-1658 | 206.07228, -16.97548 | August 2017 | 18.25 | 3.7 | ~0.06 | probably | WISEA J134417.35-165831.6, [infrared light rose from 2018 on](https://skydex.org/galaxy-nuclei-changing-hendrik) (Hendrik) |
| J1332-2339 | 203.14491, -23.66580 | July 2019 | 19.70 | 2.8 | ~0.10 | probably | sorted by a program of [Arévalo and others 2026](https://doi.org/10.1051/0004-6361/202556258) |
| J1610+3301 | 242.50590, +33.02239 | July 2017 | 19.82 | 3.2 | 0.130 | probably | SRGE J161001.2+330121, a published torn star, found by X-rays ([Sazonov and others 2021](https://arxiv.org/abs/2108.02449)); its visible flare: David Jiménez Alba |

![Dates and magnitudes of the 53 flares. The five published torn stars among the 22 are mostly brighter than magnitude 18, the 11 unlisted flares lie between 18.3 and 20.5.](findings/assets/flares-in-galaxy-centers-2014-2020/when.webp)

**Five centers glowed in the infrared after their flare:** J0122+1757, J0347-1828, J0810+4908, J1344-1658 and J1621+2711. Such a glow alone says little, as [a count of known flares](https://skydex.org/flares-in-galaxy-centers-2014-2020#followup-infrared-glow-after-known-flares) shows. It came after 22 of 39 torn stars, 15 of 69 supernovae of heavy stars and 20 of 333 of type Ia. But these five glowed more brightly than any of 372 ordinary supernovae in calm centers, which speaks against ordinary supernovae there. [Jiang and others](https://arxiv.org/abs/2012.06806) had found before us that the supernovae they looked at stay at or below about this brightness. It doesn't show a torn star (only J1621+2711 is a published one, and it is one of the 39): flares in active centers glow like that, too, and so can a supernova in thick gas. We had picked the five because they glowed, and saw only afterwards that brightness parts the groups. J1420+4834 got a little brighter, too, but that says nothing either way. That count didn't look at our other unexplained flares.

**Why there is no rate.** Two counts with rules of their own, fixed before the search:

| | By color | By place |
|---|--:|--:|
| Flares counted | 21 | 18 |
| Published torn stars among them | 5 | 4 |
| Expected at the published rate | 4.2 | 6.1 |
| False ones by restless black holes that we can't exclude | up to 45 | up to 65 |
| Upper limit, torn stars a year in 100,000 galaxies (95%) | 24.2 | 14.8 |

The limits hold for flares that fade evenly. Real ones often have a long, faint tail, which our rule takes for restlessness, so the true limits are higher. 13 flares are in both counts, 26 in at least one.

## What was known before

- **The idea is old.** Van Velzen and others ([2011](https://arxiv.org/abs/1009.1627)) found two probable torn stars in the archive of the Sloan survey. Van Velzen and Farrar ([2014](https://arxiv.org/abs/1407.6425)) got a rate of 1.5 to 2.0 a year in 100,000 galaxies from it, with an upper limit of 20. So our limits add little. We compare with a rate of 3.2 ([Yao and others 2023](https://arxiv.org/abs/2303.06523)).
- **Gaia's data were searched before us.** [Kostrzewa-Rutkowska and others 2018](https://arxiv.org/abs/1808.03984) found 482 lights in galaxy centers in one year of it, two of our 53 among them. Deepnil Ray reported 70 old Gaia lights to the Transient Name Server in late 2026, five of ours among them. [Majumdar and others 2026](https://arxiv.org/abs/2612.10806) checked 319 centers that had flared in infrared or radio light, none of our 11 among them.
- **In the Zwicky survey** [Anilkumar and others 2026](https://arxiv.org/abs/2607.28510) list 12,251 candidates for such flares ([tables](https://doi.org/10.5281/zenodo.21628415)), six of our 53 and none of the 11 among them. [Quintin and others 2026](https://arxiv.org/abs/2511.19016) looked for overlooked ones and don't name J0122+1757.
- **Three of the 53 stand in Brandon Lang's public collection** ([missed-explosions](https://github.com/yoitsblang/missed-explosions), since 25 December 2026), none of the 11 among them. We asked it only on 29 December. J0810+4908 is there as a flare of a galaxy center that left a glow of warm dust. Through Lang's report it has had the official name AT 2018ngp since 28 December. J1621+2711 is there as a light of 2018 that hides in the Zwicky survey's comparison pictures. J1143-2531, one of our 16 unlisted "can't tell" ones, is there as a galaxy with very soft X-rays between 2019 and 2021. Lang says nothing on its flare of 2016, and the X-rays aren't shown to have changed. So our table of words stays.
- **J1621+2711 is a published torn star.** [Zhang and others 2025](https://arxiv.org/abs/2512.12480) list it as SRGe J162159.4+271133 among their surest ones. Its X-rays peaked in August 2020, two and a half years after the flare of January 2018. [Naelis](https://skydex.org/flares-in-galaxy-centers-2014-2020#followup-j1621-2711-published-xray-flare) pointed this out on 28 December 2026, in a follow-up to this entry, and finds that the flare stayed blue for about eight months. We had it only as a suspected variable star: the list stands in the paper's own text, where we hadn't looked. Our word stays "can't tell", because neither of our two looks at the color could decide.
- **On Skydex,** [David Jiménez Alba](https://skydex.org/allsky-3-erosita-dark-tdes-gaia-dr4) showed the visible flare of J1610+3301 in the same Gaia data on 14 December 2026, and [Hendrik](https://skydex.org/galaxy-nuclei-changing-hendrik) the infrared light of J1344-1658. We had overlooked that and first counted 12 unlisted flares. Haden Wasserbaech described three flares that aren't among our 53: [J0406-2517](https://skydex.org/j0406-2517-galaxy-flare-2016), lost by our rule for its long tail, [AT 2016aqe](https://skydex.org/at-2016aqe-luminous-nuclear-flare), probably beyond our limit, and [J1716+2202](https://skydex.org/j1716p2202-galaxy-flare-2018).
- **What we add** is a search through the light curves of all galaxies on Gaia's list within our limits, and 11 candidates. We found nobody who had done that by 27 December 2026.

**What "in no list we asked" rests on.** Only lists that reach the place and the time of a flare count:

| List, asked 27 December 2026 | What it covers | Counts for |
|---|---|---|
| David Bishop's supernova pages, 2014 to 2020 | whole sky, all these years | all 11 |
| Transient Name Server, copy of 22 December 2026 | whole sky, opened in January 2016, few older entries | all but J1420+4834 (2015) |
| Gaia's own alerts | whole sky, for good since January 2016, but they mostly skipped galaxy centers | weakly, the same 10 |
| 190 published torn stars ([Langis and others 2025](https://arxiv.org/abs/2506.05476) and the name server) | whole sky, all years | all 11 |
| Skydex, all texts and tables | whatever was put there. The [163 Gaia lights](https://skydex.org/gaia-dr4-unlisted-transients) by Ashar Ahmed Fazal hold none of our 53 | all 11 |
| Zenodo, searched by subject | whatever was put there. Two lists from Gaia DR4, [3,597 lights](https://doi.org/10.5281/zenodo.25661024) by Mauri de Souza Meneguzzo and [85 changing centers](https://doi.org/10.5281/zenodo.25089066) by Sean Russell, hold none of our 53 | a hint |
| Tables of 550 journal volumes since 2015 (VizieR); NED | only tables with places, most of them on parts of the sky | a hint |
| The whole text of 2,720 papers since 2015 on torn stars, flares in galaxy centers and changing black holes (arXiv), read on 28 December | only what a paper names or gives a place for; 18 more couldn't be read. All eight published torn stars among our 53 came up, none of the 11 | a hint |
| Zwicky survey: alerts, and the list of Anilkumar and others | north of -30 degrees, since 2018 | J0122+1757 only: it has alerts, and nobody reported it |
| Lists of infrared and X-ray flares ([Sazonov and others 2021](https://arxiv.org/abs/2108.02449) and others) | other light, mostly other years | don't count |

SIMBAD didn't answer that day.

## The light we used

| Source | What | Years |
|---|---|---|
| Gaia DR4 (ESA) | light of 3,314,291 centers, visit by visit; places, colors and small spectra of the flares | July 2014 to January 2020 |
| WISE and NEOWISE (NASA) | infrared light of the slow flares' galaxies | 2010 to 2020 |
| SDSS, DESI, LAMOST | spectra of 19 of the 53 galaxies | none known from a flare |
| Zwicky Transient Facility | alerts for 37 places, light curves for 13, looked at after the count | 2018 to 2026 |

Left out are galaxies less than 30 degrees from the Milky Way's plane, the surroundings of the Magellanic Clouds, Andromeda and Triangulum, centers brighter than about magnitude 17 or fainter than 22, and everything above a redshift of 0.30 by Gaia's rough estimate. Only one planted flare in eight came back.

## How we measured

- **A clear flare:** one rise and fall, at least 15 times stronger than its error, seen on two visits at least 5 days apart. Outside the flare the light may wander by at most a tenth of the flare. Gaia's viewing angle is taken into account.
- **Place:** the flare's distance from the quiet center plus two errors has to stay below 0.025 arcseconds, for the count by place below 0.015.
- **Color:** the added light has to stay blue for 20 days or more after the peak: surely for the count by color, while the count by place only forbids red.
- **Calm center:** no entry in two lists of active centers, no such infrared color in 2010, no ups and downs in the infrared more than 60 days before the flare or more than 1,500 days after it. These data end in 2020, so the later rise at J1344-1658 went unnoticed.
- **Upper limit:** the largest true number that fits the count (95% range, Poisson), divided by the galaxies, 5.5 years and the share of planted flares left after all steps: 0.73 in 100 by color, 1.06 in 100 by place.

## How we tested it

AI agents did all the work. Plan, marks and words were fixed before any light curve that counts was opened. Two agents who didn't know our results judged nameless cases, mixed with ordinary galaxies. All are of one model, so they may share blind spots. The count ran once.

| Test | Mark | Outcome |
|---|---|---|
| Planted flares that come back | at least 6 in 100 | Passed: 12.5 in 100 |
| Known torn stars that come back | at least 6 of 8 | Passed: 8 of 8 |
| Light curves upside down, a tenth of the sky drawn by lot | fewer than 3 flares left | Passed: 0. In the whole search 3 |
| False flares by restless black holes and chance supernovae | below a tenth of the count | **Missed:** up to 45 against 21, and 65 against 18 |
| Fast flares, nearly all supernovae: how dense around the centers? | at most 3 times as dense as the slow ones | Passed: 1.1 times. So 0.05 and 0.17 supernovae in the counts by chance |
| Blind color, supernovae kept back | at most 1 in 20 "stays blue" | Passed: 0 of 45 |
| Blind color, torn stars kept back | at most 1 in 10 "supernova" | Passed: 0 of 9 |
| Color program on known supernovae | none | 1 of 47 called "not a supernova" |
| Second program on nameless curves | flare within 60 days of ours, or no torn-star word | 46 of 53. Two on another day, five "can't tell" |
| The same on 53 planted flares | none | 36 on the right day, 3 on another, 13 "can't tell", 1 "no flare" |
| Both blind checks on ordinary galaxies | none | no false flare in 53, no false color in 36 |
| Rule for spectra of galaxies | none | 20 of 27 active centers and 1 of 60 ordinary galaxies called active. Of ours 11 are quiet, 5 active, 3 unclear |
| Do the centers flare again in the Zwicky survey? | none, added later | 4 of 32, against 41 of 111 active centers and 1 of 88 ordinary galaxies |
| Gaia's own class | none, added later | "active center" for 1 of the 11, J0024-4357, and for none of the 5 published torn stars |

**Why the main test failed.** We thought that a restless black hole fades as often as it brightens, so we turned every light curve upside down. But listed active centers showed 115 clear flares and not one upside down. So the three upside-down flares among our galaxies could stand for hundreds of false flares, or for none. We saw this before we opened a flare and kept the rule.

The last two tests came late. After the first, restless black holes stay possible. The README in the code folder says more.

## What speaks against it

- **Restless black holes** can sit unlisted in ordinary galaxies, flare once in six years and stay blue. Only a spectrum taken during the flare tells them apart well.
- **Supernovae near the center.** Our color program called LSQ15abl "not a supernova", though it is one of the unusually bright kind ([Sun and others 2022](https://arxiv.org/abs/2204.09419)). Only the blind look had it right. In a census of flares in galaxy centers from the Zwicky survey, 10 of 202 classified ones were torn stars, most were supernovae ([Concepción and others 2026](https://arxiv.org/abs/2610.18633)).
- **Four of the 17 "probable" ones stand 2.9 to 4.6 errors beside the center:** AT 2015ha, AT 2018ifr, J1344-1658 and J0122+1757. None of the published torn stars does.
- **J1344-1658** may have woken up slowly. Its infrared light began to rise 5 to 11 months after the flare, peaked more than four years later and carried at least 17 times more energy. Dust warmed by the flare fits only if most of the flare's light was invisible to Gaia.
- **J2309+1200 and J1320-1640 are faint,** about -16.6 and -16.4 in absolute magnitude, fainter than nearly all known torn stars. For J1320-1640 the second program put the peak 59 days from ours, and 60 was the limit.
- **Others disagree with us on three.** One list has AT 2018ifr as a supernova, a program of others calls J1332-2339 one, with 54 to 56 percent, and Gaia's program calls J0024-4357 an active center.
- **We doubt one of our words.** J0810+4908 is "very probably a supernova" by our rule. But it stayed blue for 300 days in the Zwicky survey, and its infrared light grew sixfold afterwards, to a brighter glow than after any of 372 ordinary supernovae in calm centers. [Necker and others 2025](https://arxiv.org/abs/2407.01039) list it among infrared flares that they mostly put down to black holes. A rare supernova in thick gas could do this, too.
- **Mostly one satellite.** Of the 11 only J0122+1757 is clearly seen by a second telescope, as far as we know.

## What would settle it

A spectrum of each galaxy today: broad or strong lines of an active center would take a flare off the list. The nine "probable" ones have no clear one yet. Blue and red pictures from the months of the flares would help, too, or X-rays and radio light, which some torn stars show for years. For a rate we need a better test for restless black holes.

## The other 31 flares

| Galaxy | RA, Dec (degrees) | Brightest | Flare, magnitude | Peak (usual = 1) | Redshift | Our word | Known before as |
|---|---|---|--:|--:|--:|---|---|
| J0940-0411 | 145.12293, -4.19228 | April 2015 | 17.49 | 25.4 | 0.086 | very probably a supernova | supernova LSQ15abl |
| J0440-0512 | 70.05068, -5.21120 | September 2015 | 18.81 | 2.2 | 0.044 | very probably a supernova |  |
| J0810+4908 | 122.56960, +49.13878 | August 2018 | 19.25 | 6.5 | ~0.14 | very probably a supernova | infrared flare (Necker and others 2025); by mistake a variable star |
| J0957+1922 | 149.45255, +19.37068 | December 2016 | 19.36 | 3.9 | ~0.16 | very probably a supernova |  |
| J1346-3139 | 206.58125, -31.66378 | October 2014 | 17.42 | 3.2 | ~0.07 | can't tell |  |
| J1345-0719 | 206.40232, -7.32630 | May 2015 | 17.76 | 2.0 | 0.024 | can't tell |  |
| J0108-3809 | 17.22548, -38.15564 | August 2018 | 17.97 | 3.5 | ~0.08 | can't tell |  |
| J0107+2328 | 16.89014, +23.47619 | September 2018 | 18.41 | 8.7 | ~0.10 | can't tell | 2018hco, a published torn star |
| J1353+5403 | 208.33725, +54.05138 | October 2015 | 18.43 | 7.8 | 0.067 | can't tell | AT 2015gi (Deepnil Ray) |
| J1433+4006 | 218.49654, +40.11001 | November 2019 | 18.83 | 6.7 | ~0.11 | can't tell | AT 2019aazu, likely a torn star ([Brightman and others 2021](https://arxiv.org/abs/2010.12587)) |
| J0313+0602 | 48.49659, +6.04190 | November 2018 | 18.86 | 3.6 | ~0.15 | can't tell | AT 2018jfm, a light without a kind |
| J2307-3436 | 346.91790, -34.61532 | November 2014 | 19.12 | 3.5 | ~0.05 | can't tell |  |
| J1226+0733 | 186.68485, +7.55217 | January 2017 | 19.21 | 2.6 | 0.065 | can't tell |  |
| J2322+2100 | 350.67487, +21.01200 | December 2018 | 19.30 | 6.0 | 0.038 | can't tell | supernova 2018keq |
| J1245+1125 | 191.47038, +11.43258 | June 2019 | 19.49 | 1.8 | 0.046 | can't tell | candidate for a flare in a galaxy center, no kind (Anilkumar and others 2026) |
| J1143-2531 | 175.89998, -25.52493 | June 2016 | 19.49 | 2.2 | ~0.08 | can't tell |  |
| J1305-0827 | 196.30032, -8.46091 | January 2015 | 19.55 | 3.9 | ~0.24 | can't tell |  |
| J1621+2711 | 245.49795, +27.19240 | January 2018 | 19.56 | 3.8 | 0.097 | can't tell | SRGe J162159.4+271133, a published torn star, seen in X-rays ([Zhang and others 2025](https://arxiv.org/abs/2512.12480)); pointed out by [Naelis](https://skydex.org/flares-in-galaxy-centers-2014-2020#followup-j1621-2711-published-xray-flare) |
| J0347-1828 | 56.83698, -18.48231 | October 2018 | 19.61 | 3.5 | ~0.12 | can't tell |  |
| J1004-0505 | 151.00272, -5.09057 | January 2018 | 19.62 | 3.9 | 0.084 | can't tell |  |
| J0223-4043 | 35.90253, -40.72956 | August 2015 | 19.65 | 6.5 | ~0.28 | can't tell |  |
| J2036-3712 | 309.23451, -37.21345 | November 2017 | 19.79 | 2.5 | ~0.08 | can't tell |  |
| J0534-3526 | 83.73148, -35.44306 | October 2019 | 19.83 | 1.3 | ~0.09 | can't tell |  |
| J0055-1823 | 13.99374, -18.38711 | January 2018 | 19.91 | 2.8 | ~0.08 | can't tell | AT 2017kjo (Deepnil Ray) |
| J0318-2800 | 49.67801, -28.00351 | July 2015 | 19.97 | 2.2 | ~0.18 | can't tell |  |
| J1445+4628 | 221.37204, +46.47911 | June 2017 | 20.02 | 2.7 | 0.133 | can't tell | light without a kind (Kostrzewa-Rutkowska and others 2018) |
| J0031-5635 | 7.84955, -56.58811 | May 2018 | 20.08 | 1.8 | ~0.08 | can't tell |  |
| J0129-2939 | 22.25147, -29.65037 | January 2015 | 20.34 | 2.3 | 0.141 | can't tell |  |
| J1520+3605 | 230.02821, +36.08883 | February 2017 | 20.63 | 2.3 | 0.204 | can't tell | light without a kind (Kostrzewa-Rutkowska and others 2018) |
| J0119-1303 | 19.83770, -13.06138 | June 2015 | 20.66 | 2.0 | ~0.09 | can't tell |  |
| J1555+2844 | 238.85560, +28.73583 | April 2016 | 20.70 | 1.5 | 0.107 | can't tell | AT 2016jme (Deepnil Ray) |

J1345-0719 is a listed active center, but its flare is in no list we asked. All tests for each flare stand in the attached table.

## Sources

Gaia DR4 (ESA, DPAC), WISE and NEOWISE (NASA), SDSS and DESI spectra (SPARCL), LAMOST, the Zwicky Transient Facility (IRSA, ALeRCE), VizieR (CDS), NED, Zenodo, the Transient Name Server and David Bishop's [supernova pages](https://www.rochesterastronomy.org/). The others are linked above or named in the attached table.

Made with AI agents. No journal has reviewed it.

## Corrections

- 2026-12-28: J1621+2711 is a published torn star (Zhang and others 2025), as Naelis pointed out. We had it only as a suspected variable star, so "can't tell" now holds three published torn stars, not two.
