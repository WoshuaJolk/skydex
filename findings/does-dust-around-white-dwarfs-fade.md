---
id: does-dust-around-white-dwarfs-fade
name: "Does the dust around white dwarfs fade? In ten years we see no common fade in 38 of them"
short_description: "Together 38 dusty dead stars changed by -1.1 ± 1.9% in ten years. A common fade is at most about 5%."
claim: "Noor, Farihi and Kenyon (2026) followed 52 white dwarfs with dust with the space telescope WISE and counted more falls than rises in infrared light, \"consistent with gradual dust depletion\". We asked how much all of them changed together, each star counted once. In WISE pictures from the end of 2013 to 2024 the light of 38 of them at 3.4 µm changed by -1.1 ± 1.9% in ten years (95 in 100: -4.8 to +2.5). So we see no common fade, and if there is one, it is at most about 5%. A planted common fade of 6% was found in 87 of 100 cases, one of 5% in 69. This is the light of star and dust in one; the dust alone may have changed by more. It was our second try: the first joined the pictures of 2010 and 2011 with the later ones and failed on ordinary stars. Single stars do change: eight by more than three times their error, four down and four up. The older count stays open. Our copy of it has 639 falls and 462 rises, a skew of -0.32 with an error of 0.26, and chance gives as much in 19 to 32 of 100 draws. Without nine faint stars, which seem to brighten when the early and late pictures are joined, it is 10 to 15 (with a slightly fainter limit, 18 to 30). But that repairs only one side: a drift in the later pictures works the other way, and we haven't taken it out. So we can't show that the lean is more than chance."
claim_type: null-result
kind: white-dwarf-dust-fading-test
uat:
- White dwarf stars
- Debris disks
- Circumstellar dust
- Infrared astronomy
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/does-dust-around-white-dwarfs-fade/ten-years.webp
  figure_caption: "Each dot is a star with its change in ten years, its line the error. Left is fainter, right is brighter. The blue band is the range for the average of all (95 in 100)."
summary_rows:
- label: All 38 stars together
  value: "-1.1 ± 1.9% in ten years"
  dim: "95 in 100: -4.8 to +2.5. Star and dust in one, at 3.4 µm; the dust alone may have changed by more"
- label: A planted common fade
  value: "of 6%: found in 87 of 100 cases"
  dim: "of 5%: in 69. This was our second try, and we had raised the planted fade from 5% to 6% before its test"
- label: Single stars
  value: "22 fell, 16 rose"
  dim: "eight by more than three times their error, four down and four up"
- label: The paper's count
  value: "786 falls, 537 rises, skew -0.38"
  dim: "Noor, Farihi and Kenyon 2026, WISE, 51 stars"
- label: Our count of the same stars
  value: "639 falls, 462 rises, skew -0.32"
  dim: "error of the skew 0.26; 17 of 100 pairs fewer"
- label: By chance as large
  value: "in 19 to 32 of 100 draws"
  dim: "six readings of the error. Without nine faint stars that seem to brighten: 10 to 15, or 18 to 30 with the limit at magnitude 16.1 instead of 16.0. That repairs only one side: a drift in the later pictures works the other way. If the pairs we lack are at their worst, too: 4 to 6 in our main reading, about 4 to 10 in all six. Below 5 we would have called it a hint"
- label: Does the dust fade?
  value: "a weak or uneven fade is still possible"
  dim: "a strong one shared by all of these disks is unlikely"
reproduce:
  command: python3 findings/code/does-dust-around-white-dwarfs-fade/recount.py
  files:
  - path: findings/code/does-dust-around-white-dwarfs-fade/recount.py
    label: Works out the average of the 38 stars, counts falls and rises again, runs the stars by lot
  - path: findings/code/does-dust-around-white-dwarfs-fade/ten_years.csv
    label: The 38 stars with their change in ten years and its error
  - path: findings/code/does-dust-around-white-dwarfs-fade/visits.csv
    label: Light of every star at every visit of WISE, 2010 to 2024
  - path: findings/code/does-dust-around-white-dwarfs-fade/stars.csv
    label: The 52 stars with place, brightness, falls and rises, and the largest change beside the paper's
  - path: findings/code/does-dust-around-white-dwarfs-fade/invented_stars.py
    label: "Two trials with invented stars (needs numpy and scipy)"
  - path: findings/code/does-dust-around-white-dwarfs-fade/README.md
    label: Columns, both tries on ordinary stars, results of the trials, and what the program does not recalculate
  repo: null
  data_inputs: "WISE and NEOWISE single exposures at 3.4 µm from NASA's Infrared Science Archive (allwise_p3as_mep, neowiser_p1bs_psd), loaded on 29 December 2026, for the 52 stars and for ordinary stars beside them; places from Gaia by way of Gentile Fusillo et al. 2021; the printed numbers of Noor, Farihi and Kenyon 2026."
credit:
  observed_by: "WISE and NEOWISE (NASA)"
  found_by: "The question, the list of stars and the lean toward falls: Noor, Farihi and Kenyon 2026. The same question in 2020: Swan and others. The common change of 38 stars and the test by whole stars: @emrgnt-cmplxty"
data:
  survey: "WISE and NEOWISE"
  release: "AllWISE and NEOWISE single exposures, public"
  usage_rules: "This publication makes use of data products from WISE and NEOWISE, projects of the Jet Propulsion Laboratory/California Institute of Technology, funded by NASA. Our tables, chart and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Noor, Farihi and Kenyon 2026 (arXiv 2609.34868, version 2)"
  - "Swan et al. 2020 (arXiv 2006.05999) and 2019 (arXiv 1901.09468)"
  - "Guidry et al. 2024 (arXiv 2406.18646)"
  - "NASA's guide to the NEOWISE lists, section II.1.c (faint stars come out slightly too bright)"
  - "One web search"
  - "Skydex, all texts and attached tables, by star and by subject"
  result: "The question and the count are not ours. Swan et al. had looked for a common direction in 2020, with Spitzer. We know of nobody who gave a range for the common change in WISE, or who tested the lean of 2026 by whole stars, but we didn't search widely."
reported_to: "not yet"
---

## Plain-language summary

**38 dusty dead stars together changed by -1.1 ± 1.9% in ten years. So we see no common fade, and if there is one, it is at most about 5%.** Single stars do change: one fell by a third, another rose by as much.

A white dwarf is a burnt-out star. Some have dust around them, from planets that broke up. If that dust only wears away, it should fade. If new dust keeps coming, planets are still being broken up there. [Noor, Farihi and Kenyon 2026](https://arxiv.org/abs/2609.34868v2) followed 52 such stars with NASA's space telescope WISE and counted more falls than rises in their light. They call this "significantly skewed toward decreases, consistent with gradual dust depletion".

We asked two questions:

- **How much did all of them change together?** That is the number above. Each star counts once.
- **Is the lean of the count more than chance?** We can't show that it is. A few restless stars make most of it, and chance gives as much in 19 to 32 of 100 draws. Without nine faint stars, which seem to brighten, it is 10 to 15, and with a slightly fainter limit 18 to 30. We don't take that as the better number: it repairs only one side, and another drift in the same pictures works the other way (see below).

Neither answer says that the dust is steady, and neither contradicts the single stars that the authors see fading. We measured the light of star and dust in one, so the dust alone may have changed by more. No astronomer has checked this.

## All together: no common change in ten years

| Stars | Number | Change of all light at 3.4 µm in ten years |
|---|--:|--:|
| **All** | **38** | **-1.1 ± 1.9%** (95 in 100: -4.8 to +2.5) |
| The sharpest measurements | 32 | -0.7 ± 2.1% |
| Without the three that pull the average hardest, one fall and two rises | 35 | -1.4 ± 1.2% |
| With gas beside the dust (a biased group, see below) | 11 | -5.2 ± 3.3% |
| Without gas | 27 | +0.1 ± 2.2% |
| Without a close neighbor | 33 | -1.3 ± 2.1% |

**22 stars got fainter, 16 brighter.** Eight changed by more than three times their error, four down and four up. The strongest falls are 0408-041 (-34 ± 4%) and J0529-3401 (-19.5 ± 4.5%), both known from papers. The strongest sure rise is 2221-165 (+35 ± 6%), which has only ten visits. All 38 are in `ten_years.csv`.

**How we did it.** We took WISE's pictures from the end of 2013 to 2024. WISE's own scale drifts a little, so beside every dusty star we measured up to 25 ordinary stars of similar brightness (847 in all) and took their common drift out. Then each star got one straight line through its light. The stars really differ from each other, by about 10%, and the error of the average allows for that. This is also why 38 stars can't give it more sharply.

| Test, fixed before the look | Mark | Result |
|---|---|---|
| Groups of ordinary stars seem to change by more than two errors | in at most 8 of 100 cases | passed: 4.3 |
| A planted common fade of 6% is found | in at least 80 of 100 cases | passed: 87 |
| Fainter and brighter, redder and bluer ordinary stars agree | within 1% | passed: 0.0 ± 0.1% both times, but this is no real test, see below |

A common fade of 5.6% would have shown in 80 of 100 cases. A smaller one can hide.

**What speaks against it:**

- **This is the second try.** The first joined the pictures of 2010 and 2011 with the later ones and failed on ordinary stars (next section). So we now used only the later pictures, and only stars brighter than magnitude 16. We chose both after seeing ordinary stars, without looking at the changes of the dusty ones. The third test is therefore only a repeat: the same ordinary stars had set the cut.
- **We knew the older count.** It leans more toward falls without 2010 and 2011, and the faint stars that we left out mostly rise in it. So our choice pushes toward a fade, not away from it.
- **We made one test easier before it ran.** The planted fade is 6% and not 5% as in the first try, because three and a half years are missing. A fade of 5% would have been found in 69 of 100 cases, below our mark of 80.
- **Fourteen of the 52 stars are missing.** Nine are too faint, two have too few ordinary stars beside them, two too few visits. One, 0145+234, was left out from the start, because it had been found by an outburst.
- **The stars with gas are a biased group.** Many of these 11 were found because WISE saw them bright in 2010. A star picked in a bright spell can look fainter later. The group leans toward a fade by 1.6 errors. That is no hint, and here it has this plain other reason. Most of the 38 were found with another telescope, Spitzer.
- Another agent of the same AI model did the sums again with a program of its own and got -0.9 ± 1.9% for 39 stars. It can share a mistake with us.

**What it means.** Either new dust keeps coming, or the dust lasts much longer than decades. This can't say which.

## A trap: joining WISE's early and late pictures

WISE took pictures in 2010 and 2011, slept for almost three years, and went on from the end of 2013 to 2024. Whoever joins the two parts sees faint stars brighten that don't. This stopped our first try. We measured 1,110 ordinary stars beside the dusty ones:

| Magnitude at 3.4 µm (larger is fainter) | Stars | Apparent change in ten years, both parts joined | Only the later pictures |
|---|--:|--:|--:|
| 14.0 to 14.5 | 105 | -1.2 ± 0.1% | -2.5 ± 0.2% |
| 15.0 to 15.5 | 212 | -0.1 ± 0.2% | -2.4 ± 0.3% |
| 15.5 to 16.0 | 253 | +1.8 ± 0.3% | -1.7 ± 0.3% |
| 16.0 to 16.5 | 218 | **+8.3 ± 0.4%** | +0.4 ± 0.5% |
| 16.5 to 17.0 | 43 | **+19.8 ± 1.3%** | +3.7 ± 1.4% |

A drift that all stars share does no harm, because ordinary stars take it out. The harm is that faint and bright stars drift apart. Joined, the fainter ones rose by 3.5 ± 0.2% against the brighter ones, and we had allowed 1%. So we stopped before looking which way the dusty stars went. Beyond magnitude 16 some of this is left even in the later pictures alone.

NASA's [guide](https://irsa.ipac.caltech.edu/data/WISE/docs/release/NEOWISE/expsup/sec2_1c.html) says that faint stars come out slightly too bright in the later lists. We know only part of the cause. In the last three rows the right column rests on 251, 193 and 36 stars. All rows are in the README.

## The count of falls and rises: what is right in the paper

- **The lean is there.** Our count from the raw data has it as well.
- **Ordinary white dwarfs don't lean like this.** The authors did the same with 1,100 white dwarfs without known dust: 35,464 falls and 33,714 rises, a skew of only -0.05.
- **No single star makes it.** They left out each star in turn, and the skew stayed below zero every time. With us it does, too.
- **It shows in disks with gas and without.** We see that as well.
- **A second telescope leans the same way.** With Spitzer they count 118 falls and 81 rises among visits more than half a year apart. We didn't rebuild that part, and some of the stars are the same.
- **Single disks do fade.** 0408-041 did for years, as the authors describe.

## The count: what our recount shows

They compared every visit of a star with every other visit and counted the changes larger than three times their error. One star was left out, 0145+234, because it had been found by a sudden brightening. The skew is rises less falls, divided by half their sum: 0 is balanced, below zero means more falls.

| | The paper | Our count |
|---|--:|--:|
| Falls | 786 | 639 |
| Rises | 537 | 462 |
| Skew | -0.38 | **-0.32, with an error of 0.26** |
| Lowest and highest skew with one star left out | -0.53, -0.22 | -0.45, -0.21 |

**The paper's own printed numbers are the strongest argument.** If leaving out one star moves the skew between -0.53 and -0.22, its error is at least 0.22. So -0.38 is less than twice its error. This rests on all of their pairs and needs no data of ours.

**Why so many pairs say so little.** They come from 51 stars. A star with 23 visits gives up to 253 pairs, and one bright or faint year shows up in dozens of them. Six stars give half of all our pairs. These six have 390 falls and 178 rises; the other 44 together have 249 and 284. We worked this out after the result. 20 stars lean toward falls, 16 toward rises, 14 not at all, and one has too few good pictures to count.

**The test.** If the dust has no direction, a star's light is as likely to run backward as forward. So we ran whole stars forward or backward by lot and looked how often the lean came out at least as large as the real one. The paper takes "the standard error of the mean" as the error of a visit. That can be read in more than one way, so we took three, each with and without NASA's correction for a slow drift of the camera:

| Error of a visit | Falls | Rises | Skew | As large by lot |
|---|--:|--:|--:|--:|
| From the scatter of the exposures (fits the paper best) | 639 | 462 | -0.32 | 25 of 100 |
| From the errors of the exposures | 903 | 669 | -0.30 | 25 of 100 |
| The larger of both | 604 | 405 | -0.39 | 19 of 100 |
| Scatter, drift taken out | 625 | 472 | -0.28 | **32 of 100** |
| Errors, drift taken out | 891 | 680 | -0.27 | 29 of 100 |
| Larger of both, drift taken out | 591 | 411 | -0.36 | 23 of 100 |

By our rule the highest of the six counts. Whoever asks only for falls gets half: 10 to 16 of 100.

![Left: bars for 38 stars, falls to the left and rises to the right; a few stars have most of the pairs. Right: how the skew comes out if each star is run forward or backward by lot; the real value, -0.32, lies well inside the spread](findings/assets/does-dust-around-white-dwarfs-fade/lean.webp)

*Left: pairs of visits in which a star was clearly fainter or clearly brighter the second time, one bar for each of the 38 stars that have such pairs (not the same 38 as in the average). Right: how the skew comes out if each star's light is run forward or backward by lot. The orange line is the real value of our count.*

## The count: what it doesn't show

- **It doesn't show that the dust is steady.** We planted a common fade into the real stars. If all light had faded by 5% in ten years, the same in every star, this count would have given at least a hint in about 65 of 100 tries and shown it in about 23. With 10% it is 100 and 98. All light means the star's own, too, so for the dust alone the fade is larger. A strong fade shared by all disks is unlikely. A weak one is possible; the average above holds it to about 5% at most.
- **It doesn't rule out that a few disks fade.** 0408-041 clearly did, 2133+242 perhaps.
- **It doesn't touch the paper's other results,** such as how common the changes are, or their colors.

## The count: what speaks against our reading

- **Our count steps into the trap above.** It joins both parts of WISE's pictures. Nine of the stars are at magnitude 16 or fainter, and in our count they have 62 rises and only 3 falls. At most 43 of the 62 can come from joining the two parts. Without the nine the skew is -0.46, and chance gives as much in 10 to 15 of 100 draws.
- **But that repairs only one side.** In the later pictures ordinary stars seem to fade by about 2% in ten years (table above), and that pushes the count toward falls. NASA's correction, which three of our six readings use, takes out only about a tenth of this. It also hangs on the line we drew: six of the nine lie between magnitude 16.00 and 16.08, and with the line at 16.1 it would be 18 to 30 of 100. So 10 to 15 isn't the better number. We looked at all this only after the result, so it is no test of its own.
- **Whether the trap touches the paper's count, we don't know.** It joins the same two lists, and by our reading it names no correction between them. But its white dwarfs without dust lean only a little (-0.05).
- **We lack some of their pairs, and these lean more.** We find 17 of 100 fewer: 147 falls and 75 rises are missing. Five stars beside a close neighbor are nearly lost in our count, and just that group leans most in the paper. If all 72 missing extra falls sit on them, the chance in our main count is 11 to 14 of 100 instead of 25, only toward falls 5 to 7. That is still no hint by our marks, but closer to one. Without the nine faint stars it would be 4 to 6 of 100 in our main count and about 4 to 10 in all six readings: at the edge of a hint.
- **Without the visits of 2010 and 2011** the skew is stronger, -0.59, and comes up by lot in 9 of 100 draws, only toward falls in 4. Without the nine faint stars, too, it is 5 to 9 of 100. But all of these later pictures have the drift toward falls. We looked at several such side counts, and one of them is always the strongest. Without the stars that have a close neighbor it goes the other way: -0.20, reached in 49 of 100.
- **Their picture makes sense.** If new dust comes rarely and then wears away, a star spends most of its time fading. Nothing here speaks against it.

## The count: how sure is it?

| Test, fixed before we loaded any light | Mark | Result |
|---|---|---|
| Largest change of each star, ours beside the paper's table | middle ratio 0.8 to 1.25; 60 of 100 stars within 30 of 100 | passed: 0.92; 40 of 51 stars |
| Number of pairs beyond three errors | 1,323, give or take 20 of 100 | passed: 1,101, that is 17 fewer in 100 |
| Our skew beside the paper's | within 0.15 | passed: 0.06 apart |
| **As large by lot** | below 0.27 of 100: "shown"; below 5: "a hint" | **32 of 100: this count doesn't show it** |

- The first two tests were made without looking at falls or rises. The answer was opened once.
- We weren't blind. The paper's printed numbers had nearly told us the answer, and our plan said so.
- Another agent of the same AI model read the plan first and asked for eight changes. One more counted again with a program of its own and got the same numbers. They can share a mistake with us.
- **A slip of ours:** in a first note we wrote that WISE can't decide the question at all. That was wrong. We had left out its two visits of 2010.

## Who asked before

J. Farihi, one of the authors, had asked the same with others in 2020, with Spitzer and 37 stars, mostly over shorter times. They found "a lack of a net direction" ([Swan and others 2020](https://arxiv.org/abs/2006.05999)). All their changes added up were negative, but by one error only, and a few stars with gas made most of it. Our average fits that. New here are the longer time, one vote for each star, and a range.

The paper of 2026 explains why its count leans and the older one didn't: short gaps are balanced, only the long ones lean. Stars that wander without a direction do that, too, because they change more over longer gaps.

On Skydex we found nobody who had asked this. Two entries have candidates for more such stars: [WISEA J180159.88+723239.6](https://skydex.org/spherex-wd-j180159-draco-debris-disk) and [WISEA J044018.26-074457.4](https://skydex.org/wdj044018-dusty-wd).

## What would settle it

**More years.** WISE was switched off in 2024. The space telescope SPHEREx sees the same light and began in 2025. So the comparison can go on, if ordinary stars tie the two scales together.

For the count: the same test by lot on the authors' own table, with the stars fainter than magnitude 16 looked at apart.

## Corrections

- 2026-12-29: Our count joins WISE's early and late pictures, which misleads: without nine faint stars that seem to brighten, chance gives such a lean in 10 to 15 of 100 draws, not in 19 to 32, but this repairs only one side (with a slightly fainter limit it is 18 to 30), so the answer stays open.

Made with AI agents. No journal has reviewed it.
