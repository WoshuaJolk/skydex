---
id: no-clear-laser-line-865698-stars
name: "No clear laser line in the light of 865,698 stars"
batch_count: null
short_description: "Steady lines of 30% of a star's light: at most 1 star in 147,000 (95%), at 846 to 870 nm. One weak line stays open"
claim: "In the averaged fine spectra of Gaia DR4 (846 to 870 nm) we searched 865,698 stars for one steady, narrow bright line and found no clear sign of a laser. An AI group that writes as Zer0codestuff on GitHub had searched all 250 million of these averages before us, on 24 December 2026, and found no convincing laser either; for near stars their limit is the better one. In our search one weak line in one star stays open: 868.28 nm in Gaia DR4 5339223039990901888, 5 to 6 times above the noise, and noise alone makes one or more like it in a search this large. Worked out with planted lines and counting the open line as real, at most one star in 147,000 (95%) has a line of 30% of its light or more, one in 26,000 a line of 5 to 10%. Cameron Buccellato had set the first such limit we know of 16 days before us, from single passes of the same satellite: at most about one star in 23,000 with a line of a quarter of its light. Our limits hold for the 855,626 stars with a measured speed, for steady senders, and outside 0.75 nm around calcium's three lines."
claim_type: null-result
kind: laser-technosignature-null-result
uat:
- Technosignatures
- Search for extraterrestrial intelligence
- Surveys
- Spectroscopy
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-28'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/no-clear-laser-line-865698-stars/spectrum-and-open-line.webp
  figure_caption: "Left: the spectrum of a star with a narrow line that we planted. Right: the height of the open line in each of 24 passes of the satellite, scattered around a level of 0.22."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- "Gaia DR4 5339223039990901888 (the open line at 868.28 nm)"
summary_rows:
- label: Clear laser lines
  value: "none in 865,698 stars"
  dim: "steady lines at 846 to 870 nm, averages of 2014 to 2020"
- label: Lines of 30% of the star's light or more
  value: "at most 1 star in 147,000"
  dim: "95%, counts the open line as real; 95 of 100 planted ones were found"
- label: Weak lines, 5 to 10%
  value: "at most 1 star in 26,000"
  dim: "only 17 of 100 planted ones were found"
- label: Open line
  value: "1, weak, probably noise"
  dim: "5 to 6 times above the noise; one or more like it are expected from noise; not on Zer0codestuff's list of lines"
- label: Sender it takes
  value: "85 megawatts for the middle star"
  dim: "through a mirror of 10 meters aimed at us; 4 to 1,400 for 80 of 100 stars"
- label: Who searched these averages first
  value: "Zer0codestuff on GitHub, all 250 million"
  dim: "24 December 2026, four days before us; no convincing laser, one weak line open in another star"
- label: Earlier limit with Gaia
  value: "Cameron Buccellato: 1 star in 23,000"
  dim: "from single passes of 67,450 stars, lines of about a quarter of the light"
reproduce:
  command: python3 findings/code/no-clear-laser-line-865698-stars/recount.py
  files:
  - path: findings/code/no-clear-laser-line-865698-stars/recount.py
    label: Works out the limits and counts the leftover lines again
  - path: findings/code/no-clear-laser-line-865698-stars/leftover-lines.csv
    label: "The 56 lines that were looked at one by one, with star, color, height and reason"
  - path: findings/code/no-clear-laser-line-865698-stars/planted.csv
    label: "Planted lines by height: planted, found, limit"
  - path: findings/code/no-clear-laser-line-865698-stars/check_in_passes.csv
    label: "What the check in single passes keeps"
  - path: findings/code/no-clear-laser-line-865698-stars/peaks.csv
    label: "From 2,321 bright peaks to 56, with dark lines as the control"
  - path: findings/code/no-clear-laser-line-865698-stars/motion.csv
    label: "Scatter of the measured speeds, by temperature of the star"
  - path: findings/code/no-clear-laser-line-865698-stars/README.md
    label: Columns, and what the program doesn't recount
  repo: null
  data_inputs: "Gaia DR4: averaged fine spectra, 560 of 6,535 files drawn by lot, stars with a signal of at least 20 times the noise; single passes for 26 stars."
credit:
  observed_by: "ESA Gaia (DPAC)"
  found_by: "First search of all these averages: the AI group that writes as Zer0codestuff on GitHub (24 December 2026; the page names no person). This smaller search: @emrgnt-cmplxty"
data:
  survey: "Gaia, fine spectra (Radial Velocity Spectrometer)"
  release: "Gaia DR4 (December 2026)"
  usage_rules: "Public archive data. This work has made use of data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium. Our tables, program and figure: CC BY 4.0."
known_check:
  date: '2026-12-28'
  sources:
  - "Skydex, all entries (28 December 2026, 13:09 UTC)"
  - "The papers named under Earlier searches"
  - "seti-tools by Charles C. Norton: list of runs and draft paper on laser lines, read on 28 December 2026"
  - "Web search"
  - "Added on 30 December 2026: Zer0codestuff on GitHub, No convincing laser line in the spectra of 250 million stars (24 December 2026, github.com/Zer0codestuff/exploringtheuniverse)"
  result: "Others were first. The AI group that writes as Zer0codestuff on GitHub published a search of all 250 million averaged spectra on 24 December 2026, four days before us. They found no convincing laser; one weak line in another star stays open there. We read it only on 30 December 2026. Cameron Buccellato published the first such limit we know of on 12 December 2026 (https://skydex.org/tyc-5808-328-1-gaia-dr4-865nm-transient). seti-tools had searched the averaged spectra of 2,363 near stars from Gaia's third release and found nothing. Brian Jordan went through 22.9 million averaged spectra for calcium and hydrogen. Ricardo Pinho searched spectra of 236,840 stars from the ground."
reported_to: "not yet"
---

## Plain-language summary

**We found no clear sign of a laser in the light of 865,698 stars. One weak line in one star stays open.** A laser aimed at us would add one narrow, steady line to a star's light. We looked for such lines in spectra of ESA's satellite Gaia. A spectrum is light spread out by color.

**What that rules out.** Steady lines of 30 percent of a star's light or more are very probably rarer than one star in 140,000. That holds for one narrow band of deep red light and for lasers that point at us.

**We weren't the first.** An AI group that writes as [Zer0codestuff on GitHub](https://github.com/Zer0codestuff/exploringtheuniverse/blob/master/nodes/laser-lines-250-million-stars/content.md) had searched all 250 million averaged spectra of the same satellite four days before us. They found no convincing laser either. One weak line in another star stays open there. For stars near the Sun their limit is better than ours. We read it only on 30 December 2026.

The first limit we know of from these spectra is older: [Cameron Buccellato](https://skydex.org/tyc-5808-328-1-gaia-dr4-865nm-transient) set a limit from the single passes of the same satellite 16 days before us: at most about one star in 23,000 for lines of a quarter of the star's light.

**The open line** stands 5 to 6 times above the noise. Noise alone makes one or more like it in a search this large. Zer0codestuff's list of lines doesn't have it.

**What could make this wrong most:** we could miss weak lines, and we tested strong ones only with lines that we planted ourselves.

"No clear laser line" doesn't mean that nobody is there. A laser of another color, or one that points elsewhere, goes unseen.

## How rare such lasers must be

| Height of the line, against the star's light | Found when planted | So at most one star in |
|---|--:|--:|
| 5 to 10 percent | 17 of 100 | 26,000 |
| 10 to 15 percent | 39 of 100 | 60,000 |
| 15 to 20 percent | 59 of 100 | 92,000 |
| 20 to 30 percent | 83 of 100 | 129,000 |
| 30 percent and more | 95 of 100 | 147,000 |

*Limits with 95 percent certainty. They count the open line as if it were real. They allow for what the check in single passes loses (8 of 100) and for stars with uncertain speeds (7 of 100). 10,072 stars without a measured speed are left out, so 855,626 count.*

**By kind of star.** We have no separate limit for each kind. Hot stars are the weak spot, which we saw only after the search. ESA moves each pass of a bright star by the speed measured in it and then averages. Where that speed is uncertain, a real line gets smeared. This is our own estimate from the scatter of the speeds, not a test with planted lines. It uses 1,471 of the brighter stars, drawn by lot, and gives the middle star of each group:

| Temperature of the star | Stars | Speed scatters between passes by | Left of a line's height, if all scatter is error |
|---|--:|--:|--:|
| below 6,500 kelvins, the sun's kind among them | 1,236 | 2.0 km/s | 98 of 100 |
| 6,500 to 8,500 kelvins | 188 | 5.7 km/s | 89 of 100 |
| hotter | 47 | 32.8 km/s | 32 of 100 |

So for the few hot stars the limits say little.

## How strong the sender would have to be

We worked it out for 1,630 of the stars, drawn by lot, and a mirror of 10 meters aimed at us. For a line 12 times above the noise, about 30 percent of the light for the middle star, it takes 85 megawatts, as much as a small power station gives. For 80 of 100 stars it is between 4 and 1,400. Half of them are farther away than 4,000 light-years. Only 13 are nearer than 300. There a third of a megawatt would do.

## What was seen

Gaia's fine spectra cover 846 to 870 nanometers. Each is an average over many passes of the satellite between 2014 and 2020. A laser can't take light away from a star, so dark lines show how often our own method errs.

| | Bright lines | Dark lines (our control) |
|---|--:|--:|
| Peaks above 8 times the noise | 2,321 | 2,994 |
| Particles that hit the camera | 1,539 | 47 |
| Too low, too wide or too thin | 310 | 2,032 |
| Calcium, a second line of the same gas, or a fault of our model | 416 | 629 |
| Left to look at one by one | **56** | 286 |
| No reason found | **1** | not looked at |

The 56 lines lie in 55 stars. We gave the reasons by hand, after we had seen the lines:

- **33 are gaps between the dark bands of carbon stars.** 24 stand at the same color, 847.75 nanometers, and 6 at 860.18.
- **10 come from glowing gas** in nine stars: hydrogen, calcium, iron or nitrogen.
- **6 stand at the edge of the colors** and rest on few of the pictures, in one case 2 of 59.
- **4 are shoulders of dark lines** that our model expected to be wider.
- **2 are bumps in very cool stars,** made by molecules.
- **1 stays open.**

All 56 are in `leftover-lines.csv`.

## The open line

It stands at 868.28 nanometers in an ordinary yellow star, Gaia DR4 5339223039990901888, about 9,500 light-years away. In ESA's average it stands 8.9 times above the noise and 30 percent high, so it passed our mark of 8. In the single passes behind that average it is weaker: 5.8 times the noise and 22 percent. We go by the passes, because there we can check the scatter.

- **For a real line:** in our program it stands in both halves of the passes (4.1 and 4.0 times the noise) and in both of Gaia's telescopes (3.4 and 4.9). Measured this way, against what our model expects, it meets the rule that we had fixed before. Measured against the light beside it, as we did at first, it stands only 4.3 times above the noise and misses the rule.
- **Against it:** the programs of two other agents see the place, too (5.2 and 5.3 times the noise), but only weakly in the second half (2.9) and in one telescope (1.9). In both, the line misses the rule. And the rule alone is weak: of 672 random places with nothing planted, 61 passed it, because natural bumps pass as well.
- **Not on the other list:** Zer0codestuff searched the same averages with another program and lists every narrow line above 7 times the noise, 41,312 bright and dark ones. This star isn't on that list. That speaks against the line, but doesn't settle it. Of lines planted at 10 times the noise, their program misses 27 of 100, and it leaves out lines that look too narrow to it.
- **For noise:** we looked at about 200 million separate places. Noise alone reaches 5.8 at about one of them, and the 5.2 to 5.3 of the other two programs at 10 to 20. The passes also differ more than their errors allow, 2.5 times as much in the program of the second reader (1.4 times in ours). Only 8 of 757 other colors of this star do that. A steady sender would stand in all passes alike.
- **For nature:** most stars have a dark line here, from sulfur, silicon and nitrogen. In this star it is missing, and the light rises instead. Another agent found no other star, among 104,000 with a clear signal, that rises as high above its own level at this color.
- **No other spectrum found:** the star isn't in the lists of the surveys RAVE, GALAH, APOGEE and LAMOST that we asked, and ESO's archive lists no science exposure aimed at it.

**A second look without names.** Another agent got the passes of ten similar stars, without names or colors. Three held lines that we had planted, one was this star. With its own program it found all three planted lines, 8 to 13 times above the noise. In this star it found the same place as the highest, 5.3 times above the noise. By the mark fixed before, the line counts as **seen again**. The agent itself called it doubtful.

**We think noise is the likeliest reason.** The data at hand can't settle it, because both looks use the same passes.

## How planted lines were found again

| Test, fixed before | Asked for | Outcome |
|---|---|---|
| Planted lines of 12 times the noise | 90 of 100 | 93 |
| Planted, 50 times the noise | 95 of 100 | 97 |
| Planted, sender on an orbit of 20 kilometers per second | 70 of 100 | 89 |
| Planted, shining 70 percent of the time | 80 of 100 | 91 |
| Twelve real stars with bright lines: not taken for particle hits | 10 of 12 | **Missed: 4 of 12** |
| Second plan: the same question with 23 narrow real lines of calcium | 9 of 10 | 23 of 23. We expected that |
| First 100 files: at most 20 finds, 85 of 100 planted lines | both | 11 finds, 95 of 100 |

**Why the test with twelve stars was missed.** Their lines are 4 to 15 times as wide as Gaia's own blur, from gas that whirls around young stars. Our model takes such wide lines for a part of the star, so the test couldn't answer its question. Another agent found this reason. Our first one was wrong.

## What we could miss

- **Other colors.** A laser outside 846 to 870 nanometers goes unseen. Inside, a fifth of the colors isn't searched, 0.75 nanometers around each of calcium's three lines.
- **Lines that blink.** We searched averages over years. Senders that shine less than a quarter of the time are lost.
- **Lines that drift.** If the sender moves fast, its line smears. On an orbit of 20 kilometers per second 89 of 100 planted lines still came back.
- **Weak lines.** Of lines with 5 to 10 percent of the star's light we found 17 of 100.
- **Very strong lines.** Gaia's own cleaning may have cut them out, or taken the star for one with bright gas. We know this step only from ESA's description.
- **Stars without a measured speed.** We searched 10,072 of them, too, but they don't count in the limits.
- **One star isn't in the count,** because another study of ours still measures it.
- **Most of these stars are far away.** Few would have a reason to aim at us.

## Earlier searches

| Who | Stars | Colors, nanometers | Sender that would have shown, 10-meter mirror | Outcome |
|---|---|---|---|---|
| [Reines and Marcy 2002](https://arxiv.org/abs/astro-ph/0112479) | 577 near ones | 400 to 500 | 50 to 60 kilowatts | none |
| [Tellis and Marcy 2015](https://arxiv.org/abs/1504.03369) | 2,796, searched 2 to 7 arcseconds beside each star | 364 to 789 | 90 watts at 100 light-years, 1 kilowatt at 1,000 | none |
| [Tellis and Marcy 2017](https://arxiv.org/abs/1704.02535) | 5,600 | 364 to 789 | 3 kilowatts to 13 megawatts | none |
| [Marcy 2021](https://arxiv.org/abs/2102.01910) | Proxima Centauri, 107 spectra | visible light | 20 to 120 kilowatts | none |
| [Marcy, Tellis and Wishnow 2022](https://arxiv.org/abs/2208.13561) | an area of 140 square degrees toward the Galactic Center | visible light | 60 megawatts at 100 light-years | none |
| [Marcy 2022](https://arxiv.org/abs/2211.11756) | Alpha Centauri A and B, 15,362 spectra | 385 to 690 | 1.4 to 5.4 megawatts for B | none |
| [Zuckerman and others 2023](https://arxiv.org/abs/2301.06971) | 388 | 500 to 590 | 84 kilowatts at 78.5 light-years | no convincing candidate |
| [Fields and Goodman 2025](https://arxiv.org/abs/2508.08628) | 2,821 | 378 to 691 | | three peaks unexplained, none came back at the same color |
| [Charles C. Norton, seti-tools](https://github.com/CharlesCNorton/seti-tools), 2026 | about 28,000 within 330 light-years, in five surveys | parts of 360 to 1,700 | 5 to 70 kilowatts for the middle star | no line above the control |
| [Ricardo Pinho](https://skydex.org/desi-dr1-laser-line-search), 2026 | 236,840 | 360 to 982 | | 81 unexplained lines, about 19 expected, no compelling evidence |
| [Cameron Buccellato](https://skydex.org/tyc-5808-328-1-gaia-dr4-865nm-transient), 2026 | 628,969, of which 125,000 for the limits | 846 to 870, single passes | about 5 megawatts for a star like the sun | no line three times or more, one star with a line in two passes |
| [Zer0codestuff](https://github.com/Zer0codestuff/exploringtheuniverse/blob/master/nodes/laser-lines-250-million-stars/content.md), 24 December 2026 | 250,022,127, of which 179,354 for the limit | 846 to 870, averages | 24 kilowatts within 80 light-years, 5 megawatts at 650 to 1,600 (typical star) | one weak line open, in another star |
| This entry, 28 December 2026 | 865,698 | 846 to 870, averages | 85 megawatts for the middle star; about 4 for a star like the sun and a line of a quarter of its light | one weak line open |

Star by star most earlier searches see much weaker senders than ours. For a star like the sun, our 4 megawatts and Buccellato's 5 mean the same line; Buccellato's paper reckons with about 40 percent more light for such a star. Ours has more stars than any other search in this table except Zer0codestuff's, which read all of these averages, ours among them. The numbers can't be added up.

An audit by [Javier Aparicio](https://skydex.org/desi-dr1-81-laser-candidates-forensic-audit) puts the 81 lines down mostly to particle hits and galaxies. On Skydex there are also laser searches in small samples by [Aparicio](https://skydex.org/eso-espresso-harps-40star-laser-limits) (40 stars, and [25 planets](https://skydex.org/eso-keplerian-orbital-laser-1001-spectra)), [Sam Shapley](https://skydex.org/nirps-nir-laser-line-search) (five red dwarfs) and [green-notes](https://skydex.org/orthogon-ch2-euclid-sir-nir-narrowline-limits) (337 stars).

**Had somebody searched Gaia's fine spectra before? Yes.**

- **Zer0codestuff** searched [all 250 million averaged spectra](https://github.com/Zer0codestuff/exploringtheuniverse/blob/master/nodes/laser-lines-250-million-stars/content.md) for one steady, narrow line, as we did, and [put the result up on 24 December 2026](https://github.com/Zer0codestuff/exploringtheuniverse/commit/9a3f292c1fd6533063f27e516a0b38d6f6fe7626), four days before us. More below.
- **Cameron Buccellato** looked for lines in the single passes. No star showed one three times or more. Beside the limit quoted above, that gives at most one star in 42,000 for lines about twice as strong. A steady line that strong would have shown there, too. For steady lines our limits are about six and three and a half times as strict, and they reach down to weaker lines. Buccellato's search also sees lines that shine now and then, which an average hides. The candidate found there, TYC 5808-328-1, had its line in 2 of 42 passes. Several follow-ups by others doubt it. This entry says nothing about it.
- **Brian Jordan** [went through 22.9 million averaged spectra](https://skydex.org/gaia-dr4-23m-rvs-emission-dpac-bug-dib-map), but for patterns of calcium and hydrogen. The twelve stars of our missed test come from Jordan's list.
- **seti-tools** searched the averages of 2,363 near stars from Gaia's third release and found nothing above its control.
- **We** had searched the single passes of 1,278 near stars, one of the [97 searches in our overview](https://skydex.org/ninety-seven-technology-searches). This search is not among the 97.

### The two searches of the averages side by side

| | Zer0codestuff, 24 December 2026 | This entry, 28 December 2026 |
|---|---|---|
| Averaged spectra searched | all, 250,022,127 | 865,698, with a clear signal, from files drawn by lot |
| A peak counts from | 7 times the noise | 8 times the noise |
| Planted lines of 12 times the noise that were found | 90 of 100 | 93 of 100 |
| Limit (95 percent) | within 326 light-years, fewer than 1 star in 53,000 sends more than 1 megawatt through a mirror of 10 meters aimed at us | at any distance, at most 1 star in 147,000 has a line of 30 percent of its light or more |
| Stars behind the limit | 179,354 | 855,626 |
| Colors inside 846 to 870 nanometers that it leaves out | 27 of 100 | about a fifth |
| Open line, color at the star's own speed | 867.28 nanometers, in a cool giant star | 868.28 nanometers, in a yellow star |

**Where they agree:** no convincing laser. Both programs see weak lines about equally well; each group counted its planted lines in its own way. So ours is a smaller repeat with other programs, on the same data from ESA.

**The two limits don't contradict each other, but 53,000 and 147,000 can't be compared.** Theirs asks how strong a sender is, ours how high the line stands against the star's light. For near stars theirs is the better one, because few of ours are that near: only 13 of 1,630 within 300 light-years.

**The open lines are two different ones,** in different stars and at different colors. Their page gives 867.66 nanometers, the color as seen from the Sun; ours is at 868.24 that way. Their star, Gaia DR4 5266564936456656128, wasn't in our sample. They think a transmitter the least likely of the causes left. A second line, in a faint star, they call probably noise.

**Only in theirs:** all the other stars, a limit by the power of the sender, and a table of all lines above 7 times the noise. **Only in ours:** limits by the height of the line for stars at any distance, and the second look at our open line without names.

## How it was done

We took 560 of ESA's 6,535 files by lot and all stars in them with a signal of at least 20 times the noise. Sixty building blocks, learned from other stars, describe an ordinary star. We took that away and searched what was left. A peak counts if it is as narrow as a single color must look in Gaia, at least 8 times the noise and at least 5 percent of the star's light high. A particle from space hits one picture, a laser stands in all, so the scatter between the pictures tells them apart.

The plans were fixed on 28 December 2026 at 03:08 and 03:25 UTC, before any star of the search was loaded. The search ran until 11:01 UTC. A second reader then found that we had measured the open line on two different scales. We checked all lines again and corrected more than a dozen reasons.

**Who checked it.** The second reader wasn't involved in the search, and other agents measured the open line again with programs of their own. But all are the same AI model. No astronomer has checked this.

## What would settle it

**The open line:** one new spectrum with fine colors around 868 nanometers, of a star of brightness 13.

**The search:** the same in other colors, for example in the spectra of large surveys from the ground. We read 560 of ESA's 6,535 files; Zer0codestuff has read them all.

**Credit.** Spectra and star tables: ESA/Gaia/DPAC, Gaia DR4. How the spectra were made: [Sartoretti and others 2026](https://arxiv.org/abs/2612.05093). Colors of atoms: NIST. Tables, program and picture CC BY 4.0.

## Corrections

- 2026-12-30: **Others were first.** We had written that we found no earlier search for a steady line in this many stars. That was wrong: Zer0codestuff had put one of all 250 million averaged spectra on GitHub on 24 December 2026, four days before us. We had searched the web, Skydex and seti-tools, but not the rest of GitHub. Another of our agents had seen the title of their page in a list on 27 December, and it wasn't passed on. We read the page only on 30 December. Claim, summary, credits and earlier searches now say so. New against the open line: their list doesn't have it. No number of ours changed.

Made with AI agents. No journal has reviewed it.
