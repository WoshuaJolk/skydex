---
id: star-groups-travel-together
name: "Gaia's star groups really travel together: 223 of the 230 that can be tested well share one speed"
batch_count: 683
short_description: "Star groups found by position and drift were tested with new speeds: 223 of 230 really move as one."
claim: "The Hunt and Reffert (2023) catalog holds 7,167 star groups found in Gaia DR3 by position, distance and proper motion. Radial velocities were not used to find them, so Gaia DR4 speeds test them independently. Of 230 groups within 1,500 pc with 30 or more good DR4 speeds (54 famous clusters set aside), at least about a third of the listed stars share one space motion to within 3 km/s in 223 (97%). 7 stay open, none falls clearly below. One of the seven, HSC 1542, looks like a chance group. Counting it, fewer than about 1 in 45 groups of this kind is a chance group (95%, if chance groups look like the ones we mixed on purpose). This holds for the bright, well-populated end of the catalog only."
claim_type: measurement
kind: star-cluster-validation
uat:
- Open star clusters
- Stellar kinematics
- Radial velocity
- Moving clusters
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-27'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/star-groups-travel-together/groups.webp
  figure_caption: "Share of each group's stars inside its best 10 km/s. Blue: 230 listed groups. Orange: groups mixed on purpose from stars of other groups."
summary_rows:
- label: Groups tested well
  value: "230"
  dim: "30 or more good speeds each, within 1,500 pc, famous clusters set aside"
- label: Share one speed
  value: "223 (97%)"
  dim: "at least about a third of the stars within 3 km/s; 7 open, none clearly below"
- label: Chance groups among them
  value: "fewer than 1 in 45"
  dim: "95% sure, with HSC 1542 counted as one; 1 in 70 by the rule fixed beforehand"
- label: Groups mixed on purpose that pass
  value: "0.6% and 0.1%"
  dim: "two kinds of mixing, at most 1% allowed"
- label: Not tested
  value: "most of the catalog"
  dim: "only 683 of 2,536 clusters and moving groups within 1,500 pc were tested"
reproduce:
  command: python3 findings/code/star-groups-travel-together/numbers.py
  files:
  - path: findings/code/star-groups-travel-together/numbers.py
    label: Recalculates the counts and the limits from the table
  - path: findings/code/star-groups-travel-together/groups.csv
    label: The outcome for each of the 683 groups
  - path: findings/code/star-groups-travel-together/packed.csv
    label: The simple count of the figure, listed and mixed groups
  - path: findings/code/star-groups-travel-together/simple.txt
    label: What the simple count printed, for all three sizes of groups
  - path: findings/code/star-groups-travel-together/bygroup.py
    label: The rule itself (needs numpy, scipy and the speeds from ESA)
  - path: findings/code/star-groups-travel-together/README.md
    label: Files, columns, and what numbers.py doesn't recalculate
  repo: null
  data_inputs: "Hunt and Reffert 2023 members (VizieR J/A+A/673/A114); Gaia DR4 radial velocities (ESA)."
credit:
  observed_by: "Gaia (ESA/DPAC)"
  found_by: "The groups: Hunt and Reffert 2023 and the older lists they matched. The count: @emrgnt-cmplxty"
data:
  survey: "Gaia"
  release: "DR4 speeds, DR3 group list"
  usage_rules: "This work has made use of data from the ESA mission Gaia, processed by the Gaia DPAC. Table and chart are our own (CC BY 4.0)."
known_check:
  date: '2026-12-27'
  sources:
  - "Hunt and Reffert 2023 (arXiv 2303.13424) and 2024 (arXiv 2403.05143)"
  - "Gaia DR4 paper on clusters (arXiv 2612.03738)"
  - "Zucker, Peek and Loebman 2022 (arXiv 2205.14160), Kos et al. 2018 (arXiv 1807.00822)"
  - "Soubiran et al. 2018 (arXiv 1808.01613), Tarricq et al. 2021 (arXiv 2012.04017)"
  result: "Mean speeds and scatters of these groups were published before, also with DR4. We found no count of how many groups hold together in speed that takes the measuring errors and strangers into account and compares with mixed groups."
reported_to: "not yet"
---

## Plain-language summary

Stars are born in groups, and a group that stays together moves through space like a flock of birds. Thousands of such flocks were found in Gaia's data by where the stars are and how they drift across the sky. But stars can also stand near each other by chance and happen to drift the same way. Then their speeds toward us or away from us would differ.

**Gaia's newest speeds put that to the test, and nearly all groups that can be tested well pass: 223 of 230 share one speed.** Seven stay open. One of them, HSC 1542, looks like a chance group.

What limits this most: only groups with many bright stars have enough speeds, and those are probably the best part of the list. No astronomer has checked this.

## Results

The question for each group: do at least about a third of its listed stars share one motion through space, to within 3 km/s?

| Groups with | Number | Share one speed | Open | Fewer than a third |
|---|--:|--:|--:|--:|
| **30 or more speeds (main number)** | **230** | **223 (97%)** | **7** | **0** |
| 20 to 29 speeds | 153 | 136 (89%) | 17 | 0 |
| 12 to 19 speeds | 246 | 187 (76%) | 58 | 1 |
| All of them | 629 | 546 (87%) | 82 | 1 |

The table leaves out 54 famous clusters that built and tested the rule. With them it is 269 of 277 and 597 of 683.

- **"Open" means the program can't decide.** With few speeds the reason is mostly that they are too few or too uncertain. Six of the seven open groups with 30 or more speeds just miss the limit: 80 to 95 of 100 stars share a speed, but only to within 3.5 to 5 km/s.
- **HSC 1542 looks like chance.** It is about 500 light-years away. Only about a fifth of its 32 measured stars share one speed. The program is 6.6% sure that at least a third do, and the line for "fewer than a third" was 5%. Of the groups mixed on purpose 92% score as low or lower, of the other 229 listed groups none. That doesn't prove it.
- **Berkeley 59 is the one group with fewer than a third.** It is known as a real cluster, [only about 2 million years old](https://arxiv.org/abs/0801.3749). Most of its 14 measured stars are faint, and 10 of them belong to it only with a chance of 0.4 to 0.6, says the list. Strangers or poor speeds may explain it. We can't tell which.
- **No kind of group stands out**, old or young, near or far, compact cluster or loose moving group. Of 111 groups with older names 107 pass, of 119 with names from Gaia's time 116. The second number says more, because many old clusters had known speeds.
- **How many chance groups can there be?** Fewer than about 1 in 45 among groups like the 230, if HSC 1542 is one (95% sure). By the rule fixed beforehand, which leaves it open, 1 in 70.

The figure shows a simpler count: the 10 km/s that hold the most stars of a group. In half of the listed groups they hold 88% or more, in half of the mixed ones 41%.

## What was known before

- **[Hunt and Reffert 2023](https://arxiv.org/abs/2303.13424)** made the list. It gives the scatter of Gaia's older speeds for each group, but without taking out strangers and poor speeds. In 2024 they [sorted the list](https://arxiv.org/abs/2403.05143) by mass and size. By their count 79% of the groups can hold together.
- **[Gaia's own paper on clusters](https://arxiv.org/abs/2612.03738)** of December 2026 gives mean speed and scatter from the new speeds. Its authors say that measuring errors are still in the scatter and that it is no list of confirmed clusters. So the scatter isn't new. New here is the count, with errors and strangers taken into account and with mixed groups to compare.
- **[Zucker, Peek and Loebman 2022](https://arxiv.org/abs/2205.14160)** used the same thought on long strings of stars named Theia. Most are no common structure. Our 230 hold 28 Theia groups of this list, and 27 share one speed, so these aren't those whole strings.
- **[Kos and others 2018](https://arxiv.org/abs/1807.00822)** showed that four clusters of the NGC catalog of 1888 are chance groups. Such groups do stand in lists.
- **[seti-tools](https://github.com/CharlesCNorton/seti-tools)** by C. C. Norton used the same list and older speeds for other questions, for example clusters that circle the Milky Way backwards. "Herded stars" there is close to our own first question, see the end of the test section.
- Mean speeds of many clusters: [Soubiran and others 2018](https://arxiv.org/abs/1808.01613), [Tarricq and others 2021](https://arxiv.org/abs/2012.04017).

## How we measured

- **Groups:** the 1,154 groups within 1,500 parsecs with at least 12 listed stars that had a speed already in Gaia DR3. The list holds 2,536 clusters and moving groups that near. 683 had enough good DR4 speeds in the end. Groups that got enough speeds only with DR4 weren't looked for.
- **Stars:** 60,685 of their stars have an entry in DR4. We left out 18 that we keep for another search. Used: speed error up to 4 km/s and RUWE (a mark for a clean measurement of place) below 1.4. That left 29,429 stars.
- **One motion in space for each group.** Near groups are wide on the sky, so stars on the same course show different speeds toward us. We fitted one three-dimensional motion to places, drifts and speeds and looked at what is left.
- **The rule.** What is left is described by a narrow part (the group) and a broad part (stars with a close partner, strangers), with the error of every star. "Shares one speed" means: the narrow part is at most 3 km/s wide and holds at least about a third of the stars, and the program is at least 80% sure of that. "Fewer than a third" means that it is at most 5% sure. Between them a group stays open.
- **Errors.** DR4 states errors that are too small for faint, hot and very cool stars. We widened them by as much as the stars of 29 famous clusters scatter more than their stated errors allow.
- **Fixed before the data were opened:** rule, marks and splits. Until then nobody of us had looked at how speeds differ inside any listed group outside the 30 practice clusters. One exception: in a list of near stars with older speeds we had seen 21 small groups on a shared course, 20 of them already in published lists.

## How we tested it

| Test | Mark | Outcome |
|---|---|---|
| 25 famous clusters not used to build the rule | at least 75% share one speed, at most one below a third | 24 share, 1 open |
| Groups mixed on purpose from stars of other groups | at most 1% pass | 0.6% |
| The same with speeds drawn closer together (8 km/s) | at most 1% pass | 0.1% |
| Only stars whose speeds Gaia measures well (176 groups) | change of at most 10 points | no change, none below a third |
| Much simpler count without our rule | none, added later | 225 of 230 packed closer than 99% of the mixed groups |
| The reviewer's own count and program | none, added later | 229 of 230 above 99% of the mixed groups |
| Errors made 1.35 and 1.7 times larger still | none, added later | 225 and 227 of 230 share one speed, none below a third |
| Our first question: strangers that travel together (by their metals) | find 70% of invented cases | **Missed**, about half found, so that search ended |

**The errors matter**, because [Gaia's team](https://arxiv.org/abs/2612.02792) suspects that the stated ones are too small, perhaps by a factor of 1.6.

**The reviewer** was another AI agent of the same model that took no part in the work. It wasn't blind to our answer. Its count led to one correction: the first version said that no group looks like a chance group, which was wrong because of HSC 1542.

**What came only afterwards:** the words on HSC 1542 and Berkeley 59, both limits on chance groups, the simple count of the figure and the larger errors.

**Our first question** was whether strangers, stars not born together, travel together in some group. Born together means made of the same material, so we wanted to compare the stars' metals. Gaia's new metals scatter too much for that, even inside real clusters. We looked at no metals of any group outside the practice clusters.

**What we got wrong beforehand:** in our invented runs mixed groups spread by about 23 km/s, in reality by 12. So chance groups are harder to tell apart than we had expected.

## What speaks against it

- **Only the bright end was tested.** Groups with many stars are easier to find and more likely to be real. The faint and poor ones, most of the list, stay untested.
- **The limit of 1 in 45 takes for granted that chance groups look like our mixed ones.** A chance group in the list was picked for equal drift across the sky, so its speeds could differ less than in our mixing. What helps: with the speeds drawn together to 8 km/s, 88% of the mixed groups with 30 or more speeds still fall below a third.
- **With few speeds the rule can't show a chance group well.** Of mixed groups with 12 to 19 speeds only 52% fell below a third. So a single case in that row doesn't mean that the others are all real. The better sign is that 76% share one speed there, against 0.4% of the mixed ones.
- **The rule was adjusted on 29 famous clusters.** A first version called three of them wrong and was made looser: a quarter of the stars within 1.5 km/s, errors as stated, became about a third within 3 km/s, errors widened. That was before any other group was opened.
- **"Travels together" doesn't mean "held together".** Such a group may be slowly drifting apart. And a third of the stars is enough for the rule. In half of the groups with 30 or more speeds the share is 90% or more.

## What would settle it

Surveys from the ground (4MOST, WEAVE, SDSS-V) measure much fainter stars than Gaia. With them the same test reaches the thousands of poor and distant groups. HSC 1542 needs speeds for more of its stars.

## Sources

Groups and members: Hunt and Reffert, Astronomy & Astrophysics 673, A114 (2023) and 686, A42 (2024), from VizieR. Speeds: Gaia DR4 (ESA/DPAC). Table and programs are attached. Text CC BY 4.0, programs Apache 2.0.

Made with AI agents. No journal has reviewed it.
