---
id: potomac-star-stream-speed
name: "Potomac star stream: two separate sets of stars share a speed of about +125 km/s; three other proposed streams tested"
short_description: "Two separate star sets in the proposed stream Potomac share one speed. Brazos: can't tell. Schuylkill: no large group."
claim: "Stars of the proposed stellar stream Potomac (Ferguson & Shipp 2026) share a line-of-sight speed. In DESI DR1, 7 of 17 stars chosen without their speeds lie on one line (chance 1 in 140, which missed the mark set before). That line, with its range, was then written down as a prediction. Of five Gaia DR4 giants, none of them used before, four lie on it (chance at most 1 in 20,000). From both sets: +125 km/s from Earth at the middle of the stream (RA 215.2, Dec +6.0), 95 percent range +119 to +151. For Brazos the same two steps say can't tell. For Schuylkill there is no group of seven or more among ten DESI stars. In the proposed extension of Ravi 8 of 11 giants share about +78 km/s, but whether Ravi's own stars follow can't be told."
claim_type: "measurement: line-of-sight speed of a proposed stellar stream"
kind: stellar-stream
hunt: new-stellar-streams
uat:
- Stellar streams
- Stellar kinematics
- Milky Way stellar halo
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-27'
status: candidate
coords:
  ra_deg: 215.2352
  dec_deg: 6.0417
viewer: figure
images:
  cutout: null
  figure: findings/assets/potomac-star-stream-speed/speeds.webp
  figure_caption: "Each dot is a star. Pale band: the speed expected beforehand (for Ravi the line found). Diamonds: all DESI stars of the first set, on the line or not. Blue: Gaia giants on the line."
identifiers:
- Potomac stellar stream
- Brazos stellar stream
- Schuylkill stellar stream
- Ravi stellar stream
summary_rows:
- label: Speed of Potomac at its middle
  value: "+125 km/s"
  dim: "seen from Earth, away from us; 95 percent range +119 to +151"
- label: First set, DESI
  value: "7 of 17 stars on one line"
  dim: "chance 1 in 140; missed the mark of 1 in 200"
- label: Second set, Gaia, no star in common
  value: "4 of 5 giants on the predicted line"
  dim: "chance at most 1 in 20,000; mark 1 in 100"
- label: Brazos
  value: "can't tell"
  dim: "1 in 64 and 1 in 29; the line would be about -28 km/s"
- label: Schuylkill
  value: "no group of 7 or more among 10 stars"
  dim: "a smaller one could hide"
- label: Extension of Ravi
  value: "8 of 11 giants share about +78 km/s"
  dim: "Ravi itself: can't tell, control stars show the speed, too"
reproduce:
  command: python3 findings/code/potomac-star-stream-speed/numbers.py
  files:
  - path: findings/code/potomac-star-stream-speed/numbers.py
    label: Recounts the stars on each line and gives a rough chance for Potomac
  - path: findings/code/potomac-star-stream-speed/stars.csv
    label: The stars near each track with their speeds, DESI and Gaia
  - path: findings/code/potomac-star-stream-speed/ravi-fields.csv
    label: The stars in Ravi's own fields and the control stars
  - path: findings/code/potomac-star-stream-speed/README.md
    label: Columns, the rules in full, and what the program doesn't recalculate
  repo: null
  data_inputs: "DESI DR1 (mwsall-pix-iron); Gaia DR4 (GaiaSourceWithRv); S5 DR1 (Zenodo 4695135); stream tracks and members of Ferguson & Shipp (Zenodo 25063149); galstreams."
credit:
  observed_by: "DESI; Gaia (ESA); S5 (Anglo-Australian Telescope)"
  found_by: "The streams: Ferguson & Shipp 2026 (arXiv:2612.11672); Ravi itself: Shipp and others 2018. The speeds: @emrgnt-cmplxty. A rough speed for Potomac was given first by Haden Wasserbaech (+100 to +160 km/s, an estimate without a star list)."
data:
  survey: "DESI DR1; Gaia DR4; S5 DR1"
  release: "DESI Data Release 1; Gaia Data Release 4; S5 Data Release 1"
  usage_rules: "Public data, with credit to each survey. DESI DR1 is CC BY 4.0. Gaia: ESA Gaia mission, processed by DPAC. Tables and picture are our own (CC BY 4.0)."
known_check:
  date: '2026-12-27'
  sources:
  - "Ferguson & Shipp 2026 (arXiv:2612.11672) and its member lists"
  - "Skydex: all entries of the hunt for new stellar streams, among them soan-stream-length, yaqui-stream-velocity and the searches by SinatrasC"
  - "galstreams (Mateu 2023), for known streams with the same place, motion and speed"
  - "Web searches for a published speed of Potomac, Brazos, Schuylkill or Ravi"
  result: "No published speed found. The discovery paper mentions a small, cold group of DESI stars along Potomac, without a number. The entry soan-stream-length estimates +100 to +160 km/s for Potomac."
reported_to: "not yet"
---

## Plain-language summary

A star stream is what is left of a small galaxy or a star cluster that the Milky Way has pulled apart. Its stars follow each other on nearly one path, so they share one speed. In December 2026 Peter Ferguson and Nora Shipp proposed 18 new streams from the place, color and sideways motion of their stars. The speed toward us or away from us was missing, and they ask for it.

**For one of them, Potomac, two separate sets of stars show the same speed: about +125 km/s, away from us.** The first set gave the number. The second had to repeat it, and did: four of five giant stars.

For Brazos we can't tell, and in Schuylkill we see no large group. The proposed extension of the stream Ravi has a shared speed as well, but whether it belongs to Ravi stays open.

What speaks against it most: these are few stars, and a loose cloud of stars could look like a thin stream. No astronomer has checked this.

## Results

| Proposed stream | First set (DESI) | Second set (Gaia giants) | Answer |
|---|---|---|---|
| **Potomac** | 7 of 17 on one line, chance 1 in 140 | 4 of 5 on the predicted line, at most 1 in 20,000 | **shared speed, +125 km/s** |
| Brazos | 6 of 15, 1 in 64 | 2 of 4, 1 in 29 | can't tell |
| Schuylkill | 1 of 10, 1 in 6 | 1 of 2 | no group of 7 or more |
| Extension of Ravi | not in DESI's sky | 8 of 11 on one line, 1 in 6,700 | shared speed, +78 km/s (+59 to +84), from one set only |

"On the line" means within 20 km/s for DESI. For Gaia it means within twice the star's error and a spread of 7 km/s taken together. All speeds here are as seen from Earth, at the middle of the stream. The picture shows them with the Sun's own motion taken off.

**What a miss means.** If 8 of 10 giants truly belonged to the stream, our test would find it in 82 of 100 cases for Potomac, but in only 57 for Brazos. So "can't tell" says little about Brazos. In Schuylkill the test would have found a group of 7 among the 10 DESI stars in 9 of 10 cases.

**Potomac's speed changes along the stream,** but how fast is hardly known. From DESI's stars alone, the range near the two ends is 70 and 140 km/s wide.

**The other proposed streams.** Nine with at least two giants got one common question: do they bunch in speed more than chance does? They do, at most 1 in 20,000, but most of that is Ravi's extension. In Patuxent both giants move at -232 km/s (1 in 1,500). Two stars are too few. Without these two streams the chance is 1 in 14, so there is little else.

## Potomac's stars on the line

| Star | G | Place along the stream | Speed, km/s | From |
|---|--:|--:|--:|---|
| Gaia DR3 3665173602615592448 | 15.4 | -10.0° | +148 ± 1 | DESI |
| Gaia DR3 3671882234157114240 | 18.3 | -6.3° | +132 ± 2 | DESI |
| Gaia DR3 3671609074237470848 | 17.0 | -5.6° | +126 ± 1 | DESI |
| Gaia DR3 3670762553363089920 | 18.4 | -5.0° | +126 ± 2 | DESI |
| Gaia DR3 3670975205784247936 | 18.5 | -4.4° | +128 ± 3 | DESI |
| Gaia DR3 3671030937279654656 | 18.7 | -3.4° | +114 ± 3 | DESI |
| Gaia DR3 1168227260517220224 | 19.0 | +13.2° | +116 ± 5 | DESI |
| Gaia DR4 3664727372693501056 | 15.3 | -5.9° | +127 ± 7 | Gaia |
| Gaia DR4 3670990981199331328 | 15.0 | -4.4° | +130 ± 5 | Gaia |
| Gaia DR4 3670280250011164672 | 15.8 | +0.4° | +133 ± 10 | Gaia |
| Gaia DR4 1172959249325324928 | 15.5 | +4.1° | +124 ± 9 | Gaia |

The fifth giant moves at +158 km/s, 33 km/s off the line. Two of the four have a DESI speed as well. It agrees: +124 against +123, and +133 against +142. None of the five giants stands in the discoverers' list of members, which has no star brighter than magnitude 16.

## What was known before

- [Ferguson and Shipp](https://arxiv.org/abs/2612.11672) proposed Potomac, Brazos, Schuylkill and the extension of Ravi. Potomac and Brazos are among the seven that they call strong. They mention "a small, cold group of DESI stars" along Potomac, without a number.
- Haden Wasserbaech gives Potomac roughly +100 to +160 km/s in [soan-stream-length](https://skydex.org/soan-stream-length), as an estimate without its stars. We knew this range before we looked. Our value lies inside. Five of our seven DESI stars, with their speeds, already stand in the star table of that entry, as stars 61 to 88 km/s below Soan's path.
- SinatrasC searched [DESI's faint stars](https://skydex.org/desi-dr1-gaia-dr4-faint-halo-streams-census-null) and [Gaia's giants](https://skydex.org/gaia-dr4-outer-halo-6d-streams-null) for any unknown stream and found none. Those searches need 12 to 20 stars. Our groups are smaller.
- Ravi: [Shipp and others 2018](https://arxiv.org/abs/1801.03097) proposed it. [Li and others 2022](https://arxiv.org/abs/2110.06950) looked for it in the survey S5, found no clear member and ask whether it is real.

## Methods

- **Stars first, speeds later.** We chose stars by place, sideways motion, parallax and the color of old stars at the published distance, for DESI also by iron (below a sixteenth of the Sun's). The speeds stayed in a closed file until the rules were fixed.
- **One line per stream.** A stream that follows its orbit must change its speed along its length in a certain way. Only lines within 3 km/s per degree of that slope were allowed.
- **Chance.** The program draws speeds from stars beside the track, up to 20,000 times, and counts how often chance does as well.
- **The prediction.** All lines that DESI's stars allow, each with its weight, were written down before Gaia's speeds were read.
- **Errors.** For 2,381 stars that DESI has measured, too, Gaia's true scatter is 1.2 to 1.5 times its listed error. We used the larger errors.

## Tests

| Test | Mark set before | Outcome |
|---|---|---|
| Known streams in DESI: Yaqui, stream of Tian | right speed, below 1 in 100 | Passed: 1 in 10,000 or less |
| 37 places without a stream, DESI | at most 2 below 1 in 100 and 8 below 1 in 10 | Passed, just: 2 and 7 |
| Known streams cut down to 10 stars by lot, DESI | none | Found in only 54 and 60 of 100 tries |
| Third known stream, Soan, 9 stars, DESI | none | Right speed (+209, published +212), but 1 in 8: it would have missed our marks |
| Potomac and Brazos in DESI: stars on the line | at least 5, and three times as many as by chance | Passed: 7 against 1.1, 6 against 1.9 |
| Both in DESI against places without a stream on the same track (places crossed by a known stream were counted apart, as planned) | lower chance than all of them | Passed |
| Potomac and Brazos in DESI | below 1 in 200 | **Missed:** 1 in 140, 1 in 64 |
| The same without any one star | below 1 in 50 | **Missed:** 1 in 22, 1 in 12 |
| Known streams with Gaia's giants | both of DESI's, and 5 of 7 others, below 1 in 100 | Passed: both, and exactly 5 |
| 448 tries at 56 places without a stream, Gaia | at most 12 below 1 in 100 | Passed: 7, the lowest 1 in 2,900 |
| **Potomac, prediction** | below 1 in 100 | **Passed:** at most 1 in 20,000 |
| Potomac without any one giant | below 1 in 20 | Passed: 1 in 830 |
| Potomac without the two giants DESI has, too | below 1 in 20 | Passed: 1 in 2,000 |
| Brazos, prediction | below 1 in 100 | **Missed:** 1 in 29 |
| Brazos without any one giant | below 1 in 20 | **Missed:** 1 in 6 |
| Nine other streams, one common question | below 1 in 100 | Passed: at most 1 in 20,000 |
| Extension of Ravi, one of nine | below 1 in 500 | Passed: 1 in 6,700 |
| Extension of Ravi without any one giant | below 1 in 20 | Passed: 1 in 450 |
| Known streams with the survey S5, for Ravi | 4 of 5 below 1 in 100 | Passed: 4, the fifth 1 in 94 |
| Ravi's own stars, prediction | below 1 in 100 | Passed: 1 in 5,000 |
| Control stars that can't be Ravi's | must stay above 1 in 100 | **Missed:** 1 in 2,900 |
| 56 tries with other motions and speeds, Ravi | at most 4 below 1 in 100 and 12 below 1 in 10 | **Missed,** both: 6 and 13 |

**Measured again without names.** Another AI agent got twelve sets of stars without names, moved in place and speed by secret amounts. With its own program and no prediction it found the same four giants in Potomac (1 in 1,250) and the same eight in Ravi's extension (1 in 5,000), within 2 km/s of our speeds. Brazos was "can't tell" there as well, and so was one of five places without a stream. The other four were empty.

**The exact chance hangs on the method.** Two other programs give 1 in 50,000 and 1 in 1,200 for Potomac's giants and 1 in 17 and 1 in 230 for those of Brazos. For the DESI stars a third gives 1 in 188 and 1 in 300, so there Brazos would have passed the first mark, but not the one without any one star. A later, stricter comparison took only giants that move sideways nearly like the stream. Potomac stays at 1 in 20,000, Brazos gives 1 in 16, and Ravi's extension drops to 1 in 950. One as good among nine streams then comes up by chance in 1 of 110 tries (1 of 740 before). This comparison is weak where few such giants exist: the known stream of Tian drops to 1 in 51.

**What we repaired.** Our program had the path of the great Sagittarius stream backwards, which a reader noticed after the runs. So DESI's places without a stream were sorted anew: first one of 40 had been below 1 in 100, now two of 37. No answer changed. The marks for Gaia's places without a stream were first too tight in rehearsal, and we widened them before these speeds were read.

**Ravi.** We followed the extension's path into Ravi's own fields. 16 of 35 faint stars there have the predicted speed, where chance gives 5. But 7 of 22 control stars, too rich in iron or of the wrong color, have it as well (chance: 2). And in 9 of the 16 the pull at the surface is too strong for a giant, though only giants would be visible at Ravi's distance. So most of this crowd probably isn't Ravi. The plan had said beforehand: if the control stars or the 56 other tries miss their mark, the answer is "can't tell".

## What speaks against it

- **Few stars.** Seven and four carry the result for Potomac. In DESI alone it is only a hint. Two of the five giants had a DESI spectrum before. The first step had left them out because they hold a little more iron than its limit, and nobody had looked at their speeds.
- **Stream or cloud?** The discoverers warn that some stars may belong to the Virgo Overdensity, a large loose cloud in the same direction. Six giants with Potomac's motion stand 5 to 22 degrees beside the track, and none has its speed. That speaks for a stream, but it is only six. And in DESI a strip 9 degrees beside Potomac shows a stronger line than Potomac itself (1 in 1,000). Known streams cross that strip, so the line may be theirs. It shows that a line in DESI alone doesn't prove whose stars they are. Only the repeat by Gaia's giants counts.
- **Part of Soan?** Hardly. This other proposed stream runs beside Potomac, and the discoverers say that the two may be related. But five of the seven DESI stars are 61 to 88 km/s below Soan's path.
- **A known stream?** None that we know of. Cocytos lies on the same part of the sky, but moves at +55 km/s. The Virgo Stellar Stream has nearly the same distance and speed, but its 14 listed members move sideways by 12 to 258 km/s (middle value 61), Potomac's stars by about 350.
- **Ravi's extension** touches the great Sagittarius stream at one end, at a similar distance and speed. Its giants move sideways differently by some 370 km/s.
- All who measured are AI agents of the same model. They can share a mistake.

## What would settle it

Spectra of the fainter members. The discoverers list 124 stars for Potomac and 397 for Ravi's extension. If the streams are real, many of them move at +125 and +78 km/s, and stars from one small galaxy or cluster hold similar amounts of iron.

Made with AI agents. No journal has reviewed it.
