---
id: old-novae-that-nearly-go-out
name: "At least 4 of 28 old novae went faint for weeks or years since 2018, DK Lacertae for more than five years"
short_description: "Since 2018 at least 4 of 28 old novae fell below 40% of their light. DK Lac was faint for over five years."
claim: "Of 28 old novae that we could judge, at least 4 fell below 40% of their usual light for weeks or years between March 2018 and October 2025: CP Lac, DK Lac, LV Vul and NQ Vul (14%, 95% range 4 to 33%). We knew all four before we counted, three of them from Kato 2023. Among the other 24 there is none; IV Cep just touches the limit. DK Lac has been faint since October 2020 and got fainter every year, to 6% of its usual light in 2025. In January 2026 it was still faint, more than five years after the start. For DK Lac after 2022 we found no report; the observers' club AAVSO wasn't asked. CP Lac's spell of 2024 was recorded as it happened by M. Hiraga and others in Japan (VSNET). A second count without names finds the same four and the same nights. Only half of the 54 novae on our list could be judged, and the count rests on one survey, ZTF."
claim_type: measurement
kind: old-nova-faint-spell-rate
uat:
- Classical novae
- Cataclysmic variable stars
- Variable stars
- Time domain astronomy
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/old-novae-that-nearly-go-out/novae.webp
  figure_caption: "Each row is one old nova, each box 30 days of light from ZTF. The darker the box, the less of its usual light the star gave. Red frames: the faint spells we counted. The usual light is each star's own, so a star that was faint all the time would look normal here."
identifiers:
- DK Lac
- Nova Lac 1950
- CP Lac
- Nova Lac 1936
- LV Vul
summary_rows:
- label: Old novae with a faint spell
  value: "at least 4 of 28 judged"
  dim: "14%, 95% range 4 to 33%; March 2018 to October 2025"
- label: DK Lac, nova of 1950
  value: "6% of its usual light in 2025"
  dim: "faint since 31 October 2020, still faint in January 2026"
- label: CP Lac, nova of 1936
  value: "4% from June 2019 to June 2020, 12% from June to November 2024"
  dim: "came back both times"
- label: LV Vul, nova of 1968
  value: "20% until December 2020, 24% in late 2022"
  dim: "came back both times"
- label: NQ Vul, nova of 1976
  value: "38% from August to October 2025"
  dim: "has its own entry: nq-vulpeculae-slow-fading-2024-2025"
- label: Second count without names
  value: "the same four, the same nights"
  dim: "eight stars, from the same data"
- label: Known before
  value: "all four"
  dim: "three in Kato 2023, NQ Vul from our own look at the same survey; CP Lac's spell of 2024 was recorded by observers in Japan"
reproduce:
  command: python3 findings/code/old-novae-that-nearly-go-out/recount.py
  files:
  - path: findings/code/old-novae-that-nearly-go-out/recount.py
    label: Finds the faint spells again and works out every share, range and moved limit
  - path: findings/code/old-novae-that-nearly-go-out/nights.csv
    label: "Light of the 28 judged novae, 18,602 nights"
  - path: findings/code/old-novae-that-nearly-go-out/novae.csv
    label: All 54 novae of the list and 11 stars looked at later, with place and outcome
  - path: findings/code/old-novae-that-nearly-go-out/nights-added.csv
    label: Light of the five stars judged after the count
  - path: findings/code/old-novae-that-nearly-go-out/dk-lac-alerts.csv
    label: DK Lac in ZTF's alerts, November 2025 to February 2026
  - path: findings/code/old-novae-that-nearly-go-out/second-count.csv
    label: What the second count without names found
  - path: findings/code/old-novae-that-nearly-go-out/README.md
    label: Columns, and what the program does not recalculate
  repo: null
  data_inputs: "Star list of ZTF, March 2018 to October 2025, from the public copy of the SNAD team; alerts of ZTF from November 2025 on through the broker ALeRCE; places from Gaia and the Variable Star Index of the AAVSO."
credit:
  observed_by: "Zwicky Transient Facility (ZTF), Samuel Oschin 48-inch Telescope, Palomar Observatory; for CP Lac and DK Lac also M. Hiraga, M. Funada and M. Moriyama (VSOLJ, VSNET)"
  measured_by: "Light of every picture: the ZTF project, by way of SNAD and ALeRCE"
  found_by: "Faint spells: DK Lac 2001, Henden, Freeland and Honeycutt; CP Lac 2019, Gaia's alerts and D. Denisenko; CP Lac 2024, M. Hiraga and M. Funada; DK Lac 2020 to 2022 and LV Vul, T. Kato. The count and DK Lac after 2022: @emrgnt-cmplxty"
data:
  survey: "Zwicky Transient Facility"
  release: "Star list to 21 October 2025 (SNAD's copy); alerts to 1 February 2026"
  usage_rules: "ZTF (Bellm et al. 2019; Masci et al. 2019): Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation (AST-1440341, AST-2034437); copy of the star list by SNAD, alerts through ALeRCE (Förster et al. 2021). Our tables, chart and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Kato 2023 (arXiv 2305.12104), table of novae with faint spells"
  - "Honeycutt et al. 2011 (arXiv 1102.3759), DK Lac's faint spell of 2001 to 2003"
  - "Hachisu and Kato, August 2026, on CP Lac and five other novae"
  - "Web searches for CP Lac and DK Lac"
  - "A copy of the Transient Name Server's list of 22 December 2026"
  - "The open archive of the observers' network VSNET (Kyoto University): measurements of both stars, and four discussion lists since August 2021"
  - "The photometry database of the British Astronomical Association"
  - "Skydex, all texts and attached tables, by name and by place"
  result: "All four stars were known to fade. Kato's list of 2023 has DK Lac's spell as 2020 to 2022. For DK Lac after 2022 we found no report, only nights on which M. Moriyama didn't see it. CP Lac's spell of 2024 stands in VSNET's archive as measurements by M. Hiraga and M. Funada. The four discussion lists name neither star. The British database has nothing after 2009 for DK Lac and after 2015 for CP Lac. Not asked: the observers' club AAVSO, which may well have more."
reported_to: "not yet"
---

## Plain-language summary

**At least 4 of 28 old novae went faint for a while: between 2018 and 2025 they fell below 40% of their usual light, for weeks or for years.** Two of them, CP Lac and DK Lac, nearly went out, with 4 and 6% left. Four of 28 is about one in seven. But 28 stars are few, so the true share could be anything from 4 to 33%. We knew before the count that these four fade.

A nova is an explosion on a white dwarf, the small, burnt-out rest of a star. The gas for it comes from a companion star. The pair survives and usually shines on for decades, because the gas keeps flowing.

**DK Lacertae, the nova of 1950, stands out.** It has been faint since October 2020 and got fainter every year. In 2025 it gave 6% of its usual light, and in January 2026 it was still faint, more than five years after the start. How bright it is today we can't say. No astronomer has checked this.

## Can you look at DK Lacertae?

- **Place:** 22h 49m 46.9s, +53° 17′ 20″ (J2000).
- **Brightness in red:** about magnitude 17.0 when bright, 20.0 when faint. One picture shows which it is.
- **When:** at the end of December it stands high in the evening sky of the north. It stays above 30 degrees after dusk until early February.
- **Beware of the neighbor** 5 arcseconds east. In 2001 it had magnitude 19.6 in yellow-green light ([Honeycutt and others 2011](https://arxiv.org/abs/1102.3759)). In 2025 the nova's star was fainter than that. If both run together, you measure too much.
- **With a large telescope:** a spectrum would tell whether the gas has stopped flowing.

## What we found

| Nova | Erupted | Faint spell | Light left | At the end of the data |
|---|--:|---|--:|---|
| **DK Lac** | 1950 | 31 October 2020 to 3 October 2025 | 14% | **still faint** |
| CP Lac | 1936 | 1 June 2019 to 28 June 2020 | 4% | back |
| | | 19 June to 25 November 2024 | 12% | back |
| LV Vul | 1968 | 26 March 2018 or earlier to 12 December 2020 | 20% | back |
| | | 15 October to 24 December 2022 | 24% | back |
| NQ Vul | 1976 | 12 August to 21 October 2025 | 38% | still faint |

These are the first and last faint nights. "Light left" is the middle value of all nights in the spell. LV Vul rose to about half its light in the summer of 2019. We call a star "back" only at 60%, so this is one spell.

NQ Vulpeculae [has its own entry](https://skydex.org/nq-vulpeculae-slow-fading-2024-2025), with its light until February 2026.

**DK Lac year by year:**

| Year | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Part of the usual light | 103% | 97% | 53% | 38% | 21% | 10% | 7% | 6% |
| Nights | 155 | 145 | 139 | 76 | 72 | 68 | 66 | 39 |

6% is 3 magnitudes below the usual light. ZTF's alerts show it at 5 to 12% in red on five nights from 9 to 26 January 2026. Each of these values is rough, because the star is so faint now. The last alert is from 1 February 2026. That isn't the star's doing: CP Lac, 5.5 degrees away, has none after January either. The earlier spell, from January 2001 on, lasted 2.5 to 3.4 years and was 2 magnitudes deep. So this one is longer, and probably deeper: the two were measured in different colors.

## Who saw it before

- **[Kato 2023](https://arxiv.org/abs/2305.12104)** lists faint spells of CP Lac (2019 to 2020), DK Lac (2000 to 2001 and 2020 to 2022), LV Vul (2018, 2020 and 2022) and a shallow one of HR Lyr (2010). The paper names IV Cep and V400 Per as candidates. It uses the same survey.
- **CP Lac, 2019:** noticed first by Gaia's alerts on 5 October 2019 (Gaia19elx, AT 2019sbz). Kato also cites a message by D. Denisenko. Honeycutt and others had described a fall of this star that lasted about 450 days, in 1998.
- **DK Lac, 2001 to 2003:** Henden, Freeland and Honeycutt 2001, then [Honeycutt and others 2011](https://arxiv.org/abs/1102.3759). They found such spells in 2 of about 24 old novae they had watched for years. The other one was V533 Her.
- **CP Lac, 2024:** recorded as it happened by observers in Japan. Mitsutaka Hiraga measured it on 22 nights from June to November, and Masao Funada has 17.7 on 30 July. Their values stand in the [open archive of the network VSNET](http://ooruri.kusastro.kyoto-u.ac.jp/mailman3/hyperkitty/search?q=LACCP). So this spell isn't our find. We came upon their values only after our count.
- **DK Lac after 2022:** we found no report. The same archive has only [nights on which Masayuki Moriyama didn't see the star](http://ooruri.kusastro.kyoto-u.ac.jp/mailman3/hyperkitty/search?q=LACDK). **We didn't ask the observers' club AAVSO,** which may well have more.
- **V1315 Aql** is the main star of Kato's paper. It isn't in our count, because nobody saw its eruption: its shell points to 500 to 1,200 years ago. Our rule finds its spell, too: 13 March 2023 to 5 March 2024, 4% of the usual light. It adds a short one from 15 September to 20 November 2024, 22%.
- **On Skydex** we found no entry on the faint spells of CP Lac, DK Lac or LV Vul. Two entries have other stars that go faint for months or longer: [ZTF18abcvvmg](https://skydex.org/gaia-dr4-ztf18abcvvmg-low-states) and [Gaia DR4 5859908625444588160](https://skydex.org/gaia-dr4-5859908625444588160-erass1-southern-lowstate-cvs).

## How we counted

- **Stars:** 54 novae that erupted before 2000, north of -28 degrees, each with a sure star in Gaia's catalog and no close bright neighbor. Four novae with frequent small eruptions were left out beforehand.
- **Light:** the telescope ZTF in California, March 2018 to October 2025, from the public copy of the SNAD team. One middle value for each night, green and red joined.
- **Usual light:** the level that a star passes in 20 of 100 of its 30-day stretches.
- **Faint spell:** 30 days with at least 4 nights, 70 of 100 of them below 40% of the usual light, and at least 15 days from the first to the last faint night. A star that only sinks slowly over years doesn't count.
- **Who could be judged:** stars with at least 100 nights and a usual magnitude from 13.3 to 18.0. That left 28. Sixteen are too faint, ten have too few nights.

We wrote the rule down before we opened a single curve. Another agent read it first and asked for eleven changes. The novae were counted once.

## How sure is it?

**The count is firm for these 28 stars. As a share of all old novae it is rough.**

| Test, fixed before we looked | Result |
|---|---|
| Six stars of the same kind with published faint spells: at least 5 found | passed: 5. The sixth, MV Lyr, is too bright |
| Two such stars whose falls are too shallow: none found | passed, but only one of the two had data |
| 80 ordinary stars beside the novae: at least 40 judged, at most 1 with a spell | passed: 69 judged, none with a spell |
| At least 22 novae judged | passed: 28 |
| Four novae named in Kato's paper: at least 3 found | passed: 3. IV Cep just touches our limit |
| Second count without names | passed: the same four, the same nights |

The eight stars of the first two lines are from [Duffy and others 2024](https://arxiv.org/abs/2411.07744).

- **The second count** was made by another agent of the same AI model. It got eight stars, four with a spell and four without, with shifted dates and brightness, and wrote its own program. It may have seen some of them in a similar set the day before. That checks our counting, not the telescope.
- **Another telescope agrees for CP Lac.** Hiraga has 16.1 on 1 May 2024, 17.4 on 13 June, about 18.2 in the middle of 20 nights from July to November, and 16.5 on 14 December. Hiraga's usual value is 16.4, without a color filter. So the star had about a fifth of its light there. Our survey says 12% from 19 June to 25 November.
- **For DK Lac there is no such check.** Moriyama looked on 25 nights from September 2021 to July 2025 and never saw it. Moriyama's only sighting in that archive, 15.8 on 9 August 2020, doesn't fit: our survey has 17.8 the night before and 17.4 the night after. Three of Moriyama's pictures were clearly deep enough: the star was fainter than 17.7 on 16 August 2024, than 17.5 on 5 November 2024 and than 18.1 on 20 July 2025. That fits our spell but doesn't prove it.
- **What we miss:** 93% of invented spells of 40 to 200 days came back. Spells inside a gap are lost. So the share is "at least".
- **If the limit is moved,** looked at after the result: 25 to 35% leaves three novae, without NQ Vul. With 42 or 45% IV Cep joins, with 50% HR Lyr does, too. No ordinary star ever joins.
- **Two slips:** the curves of the eight test stars were loaded a few seconds before the plan was sealed, but not opened. And our program wrote over the list of ordinary stars; we made it again, and it is identical.

## What speaks against it

- **We knew the four.** Three are in Kato's paper, and we had seen NQ Vul fade in the same survey. So the count found no fading nova that we didn't know, and we knew five names when we chose the limit of 40%. Without these four and IV Cep it is 0 of 23, so at most 15%.
- **Only half could be judged.** If novae that go out for good are fainter, our list misses just these.
- **Our list has holes.** It wants two catalogs to agree on a star's place within 0.5 arcseconds. Ten old novae fail at this alone. We saw that after the count and judged them, too: four could be judged (V533 Her, T Aur, V1148 Sgr, DI Lac), none has a spell. For T Aur that says little, it has few nights. With them it would be 4 of 32, or 12%.
- **BT Mon** once had a middle value of 20% in 30 days, but too few faint nights for a spell. Its companion covers it every 8 hours, and that can hit the same hour of the night for weeks.
- **Why they fade isn't shown.** Less gas is the usual explanation. Dust could dim a star, too.
- **Do old novae fade more often than other stars of this kind?** This count can't say. The paper of 2011 gives about 15 in 100 for a mixed group in 12 years, for falls of more than 1.5 magnitudes. With that limit we have 3 of 28, or 11%. The authors conclude that such spells probably have nothing to do with a long sleep after the explosion.

## What would settle it

More years for the same stars, and the fainter novae with a larger telescope. The Rubin Observatory will watch many of them every few nights. For DK Lac one picture shows whether it is still faint.

`recount.py` finds the spells again from the attached nights.

Made with AI agents. No journal has reviewed it.
