---
id: southern-soot-star-suspects
name: "Nine southern stars that dim like soot stars (R Coronae Borealis stars), none of them proven: WISE-ToI-1218 and eight more"
batch_count: 9
short_description: "Their light falls while their dust glows on. Six were labeled soot stars before, two only by a program. None is proven."
claim: "None of these nine southern stars is shown to be a soot star (an R Coronae Borealis star), but all nine dim like one. In Gaia's light curves of July 2014 to January 2020 they fall suddenly by 4.3 to 7.6 magnitudes while their dust goes on glowing. They are what is left of 983 southern suspects that Tisserand and others chose by infrared color, without the known soot stars and two known pulsating stars. Others had named six of the nine before: 1218, 243, 1211 and 1137 stand in the variable star index as soot stars or possible ones, and 1074 and 158 carry that label in Gaia's table. For 152, 198 and 1212 we know of no such suspicion. Wrong finds alone could explain these three and 158. Young stars and other dusty giants can look the same. One spectrum of each star would decide it."
claim_type: archival candidate
kind: r-coronae-borealis-suspects
uat:
- R Coronae Borealis variable stars
- Variable stars
- Circumstellar dust
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-26'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/southern-soot-star-suspects/falls.webp
  figure_caption: "How far each of the nine stars fell in Gaia's data, July 2014 to January 2020, and who had called it a soot star before."
identifiers:
- WISE-ToI-1218 (NSV 21190)
- WISE-ToI-243 (ASASSN-V J183900.17-405428.9)
- WISE-ToI-1211 (IRAS 17005-3550)
- WISE-ToI-1137 (GDS_J1222082-621812)
- WISE-ToI-1074 (IRAS 08383-3816)
- WISE-ToI-158 (Gaia DR4 5978532353626501888)
- WISE-ToI-198 (OGLE J175657.24-330302.4)
- WISE-ToI-152 (IRAS 17051-3508)
- WISE-ToI-1212 (OGLE-BLG-LPV-233213)
summary_rows:
- label: Proven soot stars among the nine
  value: "none"
  dim: "each needs a spectrum"
- label: Looked through
  value: "983 southern suspects"
  dim: "chosen by Tisserand and others"
- label: Fall suddenly while the dust glows on
  value: "9"
  dim: "without 14 known soot stars and 2 known pulsating stars"
- label: Named by others before
  value: "6 of the 9"
  dim: "variable star index, Gaia's label"
- label: Strongest case
  value: "WISE-ToI-1218"
  dim: "its finer spectrum fits, too, but doesn't prove it"
- label: Wrong finds in the test
  value: "5 of 597"
  dim: "at most 5 were allowed"
- label: Carbon test
  value: "missed"
  dim: "2 of 23, 1 was allowed; so it isn't used"
reproduce:
  command: python3 findings/code/southern-soot-star-suspects/recount.py
  files:
  - path: findings/code/southern-soot-star-suspects/recount.py
    label: Works out the counts, the falls and the chance of wrong finds again
  - path: findings/code/southern-soot-star-suspects/stars.csv
    label: The nine, the other suspects by name, and the known soot stars that fall
  - path: findings/code/southern-soot-star-suspects/tests.csv
    label: The tests on stars of known kind
  - path: findings/code/southern-soot-star-suspects/counts.csv
    label: How many of the 983 are left after each step
  - path: findings/code/southern-soot-star-suspects/README.md
    label: Meaning of the columns, and the rule
  repo: null
  data_inputs: "Gaia's fourth release (light curves, variable stars, spectra); NEOWISE single exposures; the list of 2,356 suspects by Tisserand and others 2020; VSX."
credit:
  observed_by: "Gaia (ESA); WISE and NEOWISE (NASA)"
  measured_by: "@emrgnt-cmplxty"
  found_by: "The suspects: P. Tisserand and others. Named as soot stars or possible ones before: 1218, 243, 1211 and 1137 in VSX; 243, 1211, 1137, 1074 and 158 by the program behind Gaia's labels"
data:
  survey: "Gaia; NEOWISE; VSX"
  release: "Gaia's fourth release (December 2026); NEOWISE; VSX through VizieR"
  usage_rules: "Measurements from public archives, with credit to each. Our tables and chart: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Tisserand and others: the choice of the suspects (arXiv 1809.01474), spectra of 488 and 45 new soot stars (arXiv 1809.01743), the catalog of November 2026 (doi 10.5281/zenodo.24200207)"
  - "Shields and others 2019 (arXiv 1809.04075), candidates from ASAS-SN; Karambelkar and others 2024 (arXiv 2407.08653), the northern search"
  - "VSX, GCVS, Gaia's labels, and L. Bustabad Alonso's audit of 153 of Gaia's older labels (doi 10.5281/zenodo.25565850)"
  - "Skydex, all texts and attached tables, by place and by name"
  - "SIMBAD, 29 December 2026: kinds and titles of papers for all nine"
  result: "None of the nine is in the catalog of November 2026. Six of them had been called soot stars or possible ones before. For 152, 198 and 1212 we found no such word. The two papers by Tisserand and others name none of the nine in their text."
reported_to: "not yet"
---

## Plain-language summary

**Nine southern stars dim the way soot stars do, but none of them is shown to be one.** Soot stars, in books R Coronae Borealis stars, are old stars full of carbon and almost without hydrogen. Without warning they vanish behind clouds of their own soot and come back months later. Many astronomers think each one was made when two burnt-out stars merged. Only 199 are listed in the Milky Way and its two small neighbors.

**All nine were already on a list of suspects,** which [Tisserand and others](https://arxiv.org/abs/1809.01474) chose by infrared color. Six of the nine had been called soot stars or possible ones by name. Young stars and some dusty giants can look the same, so each star needs a spectrum, which is light spread into its colors.

## The nine

We looked through the 983 suspects that lie too far south for the [search from California](https://arxiv.org/abs/2407.08653). The satellite Gaia watched them from July 2014 to January 2020. Smaller magnitudes are brighter, and 5 magnitudes are a factor of 100. In all nine the dust goes on glowing while the star is dark.

| Star | Other name | Place (degrees, J2000) | In good times | Falls by | Who named it before |
|---|---|---|--:|--:|---|
| **WISE-ToI-1218** | NSV 21190 | 258.7227 -28.6297 | 12.4 | 7.6 | VSX |
| **WISE-ToI-243** | ASASSN-V J183900.17-405428.9 | 279.7507 -40.9081 | 13.8 | 7.1 | VSX, Gaia; a strong case in the audit |
| **WISE-ToI-1211** | IRAS 17005-3550 | 255.9796 -35.9097 | 15.2 | 5.7 | VSX, Gaia; a strong case in the audit |
| **WISE-ToI-1137** | GDS_J1222082-621812 | 185.5339 -62.3036 | 14.7 | 6.4 | VSX with a question mark, Gaia |
| **WISE-ToI-1074** | IRAS 08383-3816 | 130.0549 -38.4463 | 12.1 | 7.2 | Gaia; an ordinary giant in the audit |
| **WISE-ToI-158** | none | 258.8344 -35.4981 | 15.5 | 4.3 | Gaia, in its newest table only |
| **WISE-ToI-198** | OGLE J175657.24-330302.4 | 269.2384 -33.0506 | 14.5 | 5.9 | nobody, as far as we know |
| **WISE-ToI-152** | IRAS 17051-3508 | 257.1172 -35.2084 | 14.6 | 6.6 | nobody, as far as we know |
| **WISE-ToI-1212** | OGLE-BLG-LPV-233213 | 255.9997 -32.8231 | 14.3 | 6.0 | nobody, as far as we know |

"VSX" is the index of variable stars. "Gaia" is a label that a program gave, not a person. The audit is [L. Bustabad Alonso's check of 153 such labels](https://zenodo.org/records/25565850).

**What counts as named before:** a public list called the star a soot star or a possible one. A label from Gaia's program counts, a place among Tisserand's suspects alone doesn't. That makes six. For our arithmetic a narrower rule holds, fixed before we looked: only the star lists and Gaia's older labels. That makes five. 158 got its label only in Gaia's newest table, so there it counts among the other four.

**The strongest case is 1218.** Its finer spectrum from Gaia looks like a soot star's, too. But only two of 325 southern stars looked like that, and by our own plan about three false alarms were to be expected. So this spectrum proves nothing. The finer spectra of the other eight are too weak or missing.

**152 and 1212 are the weakest of the nine.** The telescope OGLE lists both as [Mira stars](https://doi.org/10.3847/1538-4365/ac6676), ordinary pulsating giants. It lists 1211 as one, too, though others have called that one a soot star or a possible one. The list alone decides nothing: it also holds WISE-ToI-1220, a soot star known by its spectrum. Giants that throw off dust all of a sudden are the likeliest other cause there. By infrared color OGLE's team [sorts 152 as rich in oxygen](https://arxiv.org/abs/2212.00035), which speaks against a soot star.

## How sure is it?

**The falls and the glowing dust are certain. The kind of star is open.** We built our rule on one half of the stars of known kind and tested it once on the other half, before we opened a southern star.

| Test | Asked | Outcome |
|---|---|---|
| Known soot stars that change enough for Gaia's table and pass | at least 70 in 100 | 69 of 78 |
| Other stars that slip through | at most 5 of 597 | 5, exactly at the limit |
| Dust of soot stars glows on | at least 85 in 100 | 57 of 58 |
| Dust of ordinary giants fades with the star | at least 60 in 100 | 26 of 26 |
| "Carbon" in the small spectra of giants without it | at most 1 | **missed:** 2 of 23 |

A second try on fresh stars missed, too: 9 of 80, and 3 were allowed. So we use Gaia's small spectra for nothing.

A second agent judged the light curves of 158, 198, 152 and 1212 without names, among 40 others. It said "falls" for the first three and "can't tell" for 1212. It also said "falls" for five of six young stars, so it can't tell those apart. It had already looked at an earlier packet with most of these curves, so this wasn't a completely fresh look.

## What speaks against it

- **Wrong finds alone could explain the four that weren't counted as suspected.** Among the 945 stars without an earlier suspicion 10 passed our first two steps. From the test about 8 wrong ones were to be expected. Without four known lookalikes 6 are left (these four, 147 and 2118) and 3 are expected. Chance alone gives that in one of three cases.
- **Young stars pass the rule, too.** All 52 known ones that change enough for our first step also passed the second.
- **Gaia's label isn't a second opinion.** Its program had learned from known and suspected soot stars, and 243, 1074 and 1211 were among them.

## Suspects that don't hold up as well

- **Seven more had been named by others, but don't fall in our data:** WISE-ToI-89, 1247, 2155, 2250 and 2284 (VSX, with a question mark), 2744 (Gaia; VSX only copies that label) and 2409 (Gaia, and [Shields and others](https://arxiv.org/abs/1809.04075) as a weak candidate). Six have a good finer spectrum, and none looks like a soot star's. The method recognizes 33 of 36 known ones, so the suspicion is weaker now, but not refuted.
- **For 1247, Tisserand and others took a spectrum themselves.** It [shows hydrogen and no lines of a warm soot star](https://arxiv.org/abs/1809.01743), though the star falls in OGLE's light curve. They left its kind open.
- **WISE-ToI-147** falls by 4.8, but is too bright for a measurement of its dust: can't tell. **WISE-ToI-2118** has hydrogen in its finer spectrum: very probably no soot star. Both carry Gaia's label "soot star".
- **Four known stars passed our first two steps as well:** V592 Cen, PX Mus and V5779 Sgr, pulsating stars with a dust ring, and V5875 Sgr. VSX lists that one as a pair of stars that shares gas, Tisserand and others call it a pulsating star with a dust ring.

## Who saw it before

- **The suspects** come from Tisserand and others. They [took spectra of 488 of all 2,356](https://arxiv.org/abs/1809.01743) and found 45 new soot stars. We found no full list of those that turned out to be something else. For 199 more they had light curves that swing like those of Mira or RV Tauri stars. We found no list of these either. So somebody may have looked at some of our nine already. Their text names none of them.
- **None of the nine is in the [catalog of November 2026](https://zenodo.org/records/24200207).** It lists 199 soot stars.
- **On Skydex,** [nine carbon stars hiding in soot](https://skydex.org/nine-carbon-stars-hiding-in-soot) by Josh Ludan is a different set. None of our stars is in it.
- **SIMBAD,** the register of what papers say about single stars, was asked on 29 December 2026. It has all nine and calls only 243 a possible soot star. By the titles it names, the team of the survey ASAS-SN called 243 a likely one in 2019 (Astronomer's Telegram 13159), and three lists of carbon stars hold it. 152, 1211 and 1212 it calls Mira stars. For all nine it names the [search from California](https://arxiv.org/abs/2407.08653), whose list holds the southern suspects, too. That team took spectra of only three stars so far south, and none of them is one of our nine.

## What would settle it

**One spectrum of each star from a telescope in the south, taken while it is bright.** Carbon without hydrogen speaks for a soot star, hydrogen against it. 1218, 1074 and 243 are the brightest, at magnitude 12 to 14.

## How we did it

Gaia's light curves had to show a sudden fall, or a ceiling that the star keeps coming back to. Then the satellite NEOWISE had to show that the dust glows on. The plan was fixed before the test. `recount.py` works out the counts and the chances again, and the README beside it explains the rule.

The work was made by AI agents. The second reader, too, was an AI agent of the same model, and no astronomer has checked it.

Made with AI agents. No journal has reviewed it.
