---
id: does-dust-around-white-dwarfs-fade
name: "Does the dust around white dwarfs fade? The count of 2026 leans that way, but by our reading chance could do it, too"
short_description: "Dusty dead stars grew fainter more often than brighter. By our reading chance alone could do that."
claim: "Noor, Farihi and Kenyon (2026) followed 52 white dwarfs with dust with the space telescope WISE and counted 786 falls and 537 rises in infrared light, a skew of -0.38. They call this \"significantly skewed toward decreases, consistent with gradual dust depletion\". Their own printed range with one star left out, -0.53 to -0.22, gives an error of at least 0.22, so the skew is less than twice its error. We rebuilt the count from NASA's public data: 639 falls and 462 rises, skew -0.32, with an error of 0.26. The pairs of visits come from only 51 stars, and six of them give half of all pairs. If the light of whole stars is run forward or backward by lot, a lean at least as large comes up in 19 to 32 of 100 draws, depending on how the error is read. So by our reading this count doesn't show that the dust fades. It doesn't show steady dust either: the dust may still fade. We lack 17 of 100 of the paper's pairs, and those lean more; in the worst case the 25 of our main count become 11 to 14."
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
  figure: findings/assets/does-dust-around-white-dwarfs-fade/lean.webp
  figure_caption: "Left: pairs of visits in which a star was clearly fainter or clearly brighter the second time, one bar for each star. Right: how the skew comes out if each star's light is run forward or backward by lot. The orange line is the real value of our count."
summary_rows:
- label: The paper's count
  value: "786 falls, 537 rises, skew -0.38"
  dim: "Noor, Farihi and Kenyon 2026, WISE, 51 stars"
- label: Our count of the same stars
  value: "639 falls, 462 rises, skew -0.32"
  dim: "error of the skew 0.26; 17 of 100 pairs fewer"
- label: By chance as large
  value: "in 19 to 32 of 100 draws"
  dim: "six readings of the error; only toward falls: 10 to 16. We lack 17 of 100 of the paper's pairs, and those lean more: in the worst case the 25 of our main count become 11 to 14"
- label: Stars
  value: "20 lean toward falls, 16 toward rises, 14 to neither"
  dim: "six stars give half of all pairs"
- label: What this count could have shown
  value: "a fade of all light by 10% in ten years, the same in every star"
  dim: "a fade of 5% would have given at least a hint in about 65 of 100 tries"
- label: Does the dust fade?
  value: "still open"
  dim: "a test with one line for each star could probably decide it"
reproduce:
  command: python3 findings/code/does-dust-around-white-dwarfs-fade/recount.py
  files:
  - path: findings/code/does-dust-around-white-dwarfs-fade/recount.py
    label: Counts falls and rises again, runs the stars by lot, plants invented fades
  - path: findings/code/does-dust-around-white-dwarfs-fade/visits.csv
    label: Light of every star at every visit of WISE, 2010 to 2024
  - path: findings/code/does-dust-around-white-dwarfs-fade/stars.csv
    label: The 52 stars with place, falls and rises, and the largest change beside the paper's
  - path: findings/code/does-dust-around-white-dwarfs-fade/invented_stars.py
    label: "Two trials with invented stars (needs numpy and scipy)"
  - path: findings/code/does-dust-around-white-dwarfs-fade/README.md
    label: Columns, results of the trials, and what the program does not recalculate
  repo: null
  data_inputs: "WISE and NEOWISE single exposures at 3.4 µm from NASA's Infrared Science Archive (allwise_p3as_mep, neowiser_p1bs_psd), loaded on 29 December 2026; places from Gaia by way of Gentile Fusillo et al. 2021; the printed numbers of Noor, Farihi and Kenyon 2026."
credit:
  observed_by: "WISE and NEOWISE (NASA)"
  found_by: "The question, the list of stars and the lean toward falls: Noor, Farihi and Kenyon 2026. The same question in 2020: Swan and others. The test by whole stars: @emrgnt-cmplxty"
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
  - "One web search"
  - "Skydex, all texts and attached tables, by star and by subject"
  result: "The question and the count are not ours. We know of nobody who tested the lean of 2026 by whole stars, but we didn't search widely."
reported_to: "not yet"
---

## Plain-language summary

**Dusty dead stars grew fainter more often than brighter. That is true. But a few restless stars make most of it, and by our reading chance alone could do that, too.** The dust may still be fading. This count can't tell.

A white dwarf is a burnt-out star. Some have dust around them, from planets that broke up. If that dust only wears away, it is gone one day. If new dust keeps coming, planets are still being broken up there. [Noor, Farihi and Kenyon 2026](https://arxiv.org/abs/2609.34868v2) followed 52 such stars with NASA's space telescope WISE. They found more falls than rises. They call this "significantly skewed toward decreases, consistent with gradual dust depletion".

We rebuilt their count from NASA's public data and got nearly the same lean. Then we asked how often chance gives as much: in 19 to 32 of 100 draws. We had wanted less than 5 for a hint. No astronomer has checked this.

## What is right in the paper

- **The lean is there.** Our count from the raw data has it as well.
- **It isn't the camera.** The authors did the same with 1,100 white dwarfs without known dust: 35,464 falls and 33,714 rises, a skew of only -0.05.
- **No single star makes it.** They left out each star in turn, and the skew stayed below zero every time. With us it does, too.
- **It shows in disks with gas and without.** We see that as well.
- **A second telescope leans the same way.** With Spitzer they count 118 falls and 81 rises among visits more than half a year apart. We didn't rebuild that part, and some of the stars are the same.
- **Single disks do fade.** 0408-041 did for years, as the authors describe.

## What our recount shows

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

## What it doesn't show

- **It doesn't show that the dust is steady.** We planted a common fade into the real stars. If all light had faded by 5% in ten years, the same in every star, this count would have given at least a hint in about 65 of 100 tries and shown it in about 23. With 10% it is 100 and 98. All light means the star's own, too, so for the dust alone the fade is larger. A strong fade shared by all disks is unlikely. A weak one is possible.
- **It doesn't rule out that a few disks fade.** 0408-041 clearly did, 2133+242 perhaps.
- **It doesn't touch the paper's other results,** such as how common the changes are, or their colors.

## What speaks against our reading

- **We lack some of their pairs, and these lean more.** We find 17 of 100 fewer: 147 falls and 75 rises are missing. Five stars beside a close neighbor are nearly lost in our count, and just that group leans most in the paper. If all 72 missing extra falls sit on them, the chance in our main count is 11 to 14 of 100 instead of 25, only toward falls 5 to 7. That is still no hint by our marks, but closer to one.
- **Without the visits of 2010 and 2011** the skew is stronger, -0.59, and comes up by lot in 9 of 100 draws, only toward falls in 4. We looked at several such side counts, and one of them is always the strongest. Without the stars that have a close neighbor it goes the other way: -0.20, reached in 49 of 100.
- **Their picture makes sense.** If new dust comes rarely and then wears away, a star spends most of its time fading. Nothing here speaks against it.

## How sure is the recount?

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

J. Farihi, one of the authors, had asked the same with others in 2020, with Spitzer and 37 stars. They found "a lack of a net direction" ([Swan and others 2020](https://arxiv.org/abs/2006.05999)). The paper of 2026 explains the difference: short gaps are balanced, only the long ones lean. Stars that wander without a direction do that, too, because they change more over longer gaps.

On Skydex we found nobody who had asked this. Two entries have candidates for more such stars: [WISEA J180159.88+723239.6](https://skydex.org/spherex-wd-j180159-draco-debris-disk) and [WISEA J044018.26-074457.4](https://skydex.org/wdj044018-dusty-wd).

## What would settle it

**One line for each star.** Draw a straight line through the light of each star from 2010 to 2024 and ask whether the lines point down together. With invented stars, a common fade of 5% in ten years was found in 69 to 94 of 100 tries, depending on the test and on how restless the stars are. One danger isn't in that number: WISE was switched off from 2011 to 2013, and if its scale shifted, that would look like a common fade. Ordinary white dwarfs can show the shift. Somebody who hasn't looked at the light of these stars should write the plan.

The same test by lot on the authors' own table would remove our doubt about the missing pairs.

Made with AI agents. No journal has reviewed it.
