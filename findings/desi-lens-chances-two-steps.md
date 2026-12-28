---
id: desi-lens-chances-two-steps
name: "Chances of 4,110 possible gravitational lenses: by our reading, two steps of the formula don't fit together"
short_description: "Repaired, their sum goes from 2,165 to 3,446 or 2,716. Neither counts lenses: how many are real, we can't tell"
claim: "Karp and others (2026) list 4,110 possible gravitational lenses from DESI spectra, each with a chance, and the chances add up to 2,165. How many are real lenses, we can't tell. By our reading, two steps of the formula in the paper don't fit together. It divides by the light share f although the galaxies are counted per factor of ten in brightness, where that division is already in. And its f compares the light with and without the lens at the same place, so the light lost at the fiber's edge drops out. Repaired by the recipe of Bolton and others (2004), the chances add up to 3,446 with the paper's own inputs and to 2,716 with an older brightness curve. Neither is a better count of lenses: on 117 older pairs checked by the Hubble telescope the printed formula comes closer than the repaired one with the paper's curve. We can rebuild the printed chances almost exactly (correlation 0.998), but one of our four marks for that was missed, and we haven't seen the authors' program."
claim_type: audit
kind: catalogue audit
uat:
- Strong gravitational lensing
- Redshift surveys
- Luminosity function
- Astronomy data analysis
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-28'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/desi-lens-chances-two-steps/chances.webp
  figure_caption: "Each dot is one of the 4,110 candidates: the chance printed in the list across, the chance by the repaired formula upward. Left with the paper's brightness curve, right with an older one. Dots above the line have a higher chance than printed. Neither sum is a count of lenses."
identifiers:
- arXiv:2512.04275
- doi:10.5281/zenodo.17795798
summary_rows:
- label: How many are real lenses
  value: "we can't tell"
  dim: "none of the sums below is a count of lenses"
- label: Sum of the printed chances
  value: "2,165 of 4,110"
  dim: "Karp and others 2026"
- label: Sum by the repaired formula
  value: "3,446, or 2,716"
  dim: "with the paper's brightness curve, or with an older one"
- label: 117 older pairs, checked by Hubble
  value: "62 sure lenses, 77 with the possible ones"
  dim: "repaired formula, paper's curve: 98 to 100; older curve: 55 to 64; formula as printed: 66 to 76"
- label: Marks missed
  value: "sum 1.2 percent too low"
  dim: "1 percent was allowed when rebuilding the printed chances; the three other marks for that were met. Two tests with a known answer also missed a mark, see below"
- label: Order of the list
  value: "hardly changes"
  dim: "rank correlation 0.98; 0.96 from the rounded table"
reproduce:
  command: python3 findings/code/desi-lens-chances-two-steps/recount.py
  files:
  - path: findings/code/desi-lens-chances-two-steps/recount.py
    label: Counts the numbers again, and works out 41 chances from scratch
  - path: findings/code/desi-lens-chances-two-steps/README.md
    label: Columns, credits, and what the program doesn't recount
  - path: findings/code/desi-lens-chances-two-steps/data/candidates.csv
    label: All 4,110 candidates with the printed and the repaired chance side by side
  - path: findings/code/desi-lens-chances-two-steps/data/totals.txt
    label: The sums, step by step
  - path: findings/code/desi-lens-chances-two-steps/data/scan.txt
    label: 392 pictures of different size, blur and edge
  - path: findings/code/desi-lens-chances-two-steps/data/inputs.txt
    label: What other inputs do to the sum
  - path: findings/code/desi-lens-chances-two-steps/data/known-answers.txt
    label: Three tests with a known answer
  - path: findings/code/desi-lens-chances-two-steps/data/skies-again.txt
    label: Three of the invented skies again, with more galaxies, by the reader
  - path: findings/code/desi-lens-chances-two-steps/data/older-pairs.txt
    label: The comparison with the pairs checked by Hubble
  - path: findings/code/desi-lens-chances-two-steps/data/speeds.txt
    label: Which galaxies should show a second one most often
  - path: findings/code/desi-lens-chances-two-steps/data/misread.txt
    label: Candidates flagged by Haden Wasserbaech, with and without a measured star speed
  - path: findings/code/desi-lens-chances-two-steps/data/misread.csv
    label: The 245 candidates behind that count
  - path: findings/code/desi-lens-chances-two-steps/data/older-pairs.csv
    label: 131 pairs of Bolton and others 2008
  - path: findings/code/desi-lens-chances-two-steps/data/bolton-2004.csv
    label: 49 pairs of Bolton and others 2004
  - path: findings/code/desi-lens-chances-two-steps/PLAN.md
    label: The plan with the tests and marks, for astronomers
  - path: findings/code/desi-lens-chances-two-steps/programs/lens.py
    label: The formula (this and the programs below need numpy, scipy and astropy)
  - path: findings/code/desi-lens-chances-two-steps/programs/chances.py
    label: Rebuilds the printed chances and works out the repaired ones
  - path: findings/code/desi-lens-chances-two-steps/programs/scan.py
    label: Tries the 392 pictures
  - path: findings/code/desi-lens-chances-two-steps/programs/inputs.py
    label: Changes the inputs
  - path: findings/code/desi-lens-chances-two-steps/programs/known_answers.py
    label: Runs the tests with a known answer
  - path: findings/code/desi-lens-chances-two-steps/programs/skies_again.py
    label: Repeats three of the invented skies
  - path: findings/code/desi-lens-chances-two-steps/programs/older_pairs.py
    label: Compares with the pairs checked by Hubble
  - path: findings/code/desi-lens-chances-two-steps/programs/speeds.py
    label: Forecast by star speed
  - path: findings/code/desi-lens-chances-two-steps/programs/misread.py
    label: Joins Haden Wasserbaech's table with ours
  - path: findings/code/desi-lens-chances-two-steps/programs/load.py
    label: Makes the table of candidates from the authors' file
  - path: findings/code/desi-lens-chances-two-steps/programs/figure.py
    label: Draws the picture (also needs matplotlib)
  repo: null
  data_inputs: "The authors' table, Zenodo 17795798 (3 December 2025), and for comparison Zenodo 20616755 (9 June 2026)"
credit:
  observed_by: "DESI (list of candidates); SDSS and the Hubble Space Telescope (older pairs)"
  measured_by: "Candidates, distances, star speeds, line strengths and printed chances: J. Karp and others 2026 (ApJ 999, 198; arXiv 2512.04275). Older pairs and their grades: Bolton and others 2004 and 2008. Test of the candidates on their public spectra: Haden Wasserbaech"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "DESI single-fiber lens search"
  release: "Zenodo 17795798, version of 3 December 2025, 4,110 rows"
  usage_rules: "The authors' table is CC BY 4.0: J. Karp and others, https://doi.org/10.5281/zenodo.17795798. We rounded its columns, added the strengths of the two lines, and left the speed blank where it wasn't measured. The columns chance_rebuilt, chance_repaired and chance_repaired_older_curve are ours, also CC BY 4.0."
known_check:
  date: '2026-12-28'
  sources:
  - "The paper's page on arXiv (two versions) and both versions of its table on Zenodo"
  - "The text of the six papers that cite it according to INSPIRE"
  - "DataCite"
  - "Skydex: every entry that names the paper or the table"
  result: "We found nobody who wrote about these two steps of the formula. We couldn't search the full text of all papers, so somebody may have. Haden Wasserbaech tested the list itself before us (Skydex, 24 December 2026) and said that 21 galaxies are in it twice. The right formula is that of Bolton and others 2004."
reported_to: "not yet"
---

## Plain-language summary

**By our reading, two steps of the formula behind the printed chances of 4,110 possible gravitational lenses don't fit together. How many of them are real lenses, we can't tell.** Repaired, with the paper's own inputs, the chances add up to 3,446 instead of 2,165; with an older brightness curve, to 2,716. Neither is a better count. Among 117 older pairs checked by the Hubble telescope, the printed formula comes closer than the repaired one with the paper's curve. And in a [test by Haden Wasserbaech](https://skydex.org/desi-single-fiber-lens-list-audit), 57 of 245 candidates with a high printed chance may be misread.

Sometimes two galaxies stand almost exactly behind each other. The gravity of the near one bends the light of the far one into arcs or a ring: a gravitational lens. If they stand less exactly in line, you just see two galaxies. [Karp and others](https://arxiv.org/abs/2512.04275) went through 5.8 million spectra of the DESI telescope and found what looks like the light of a second, farther galaxy in 4,110. A spectrum doesn't show whether that light is bent. So they worked out a chance for each pair.

The order of the list hardly changes (rank correlation 0.98; 0.96 if counted from our rounded table), so it stays useful for picking targets.

We have not written to the authors (as of 28 December 2026). We thank them: only their open table, with every input beside every chance, made this check possible. AI agents did all the work, and no astronomer has checked it.

## If you use the list

- **Don't drop the small rings just because of their printed chance.** By the repaired formula they gain most (second table below).
- **At the top, take the candidates with a measured star speed first.** Wasserbaech tested 245 candidates with a printed chance above 0.9, by a rule fixed beforehand. It flags 57 (23 percent, 18 to 29), because their spectra fit another reading better than the published pair of galaxies. Some of these may still be lenses. The test used DESI's public spectra; the authors worked with newer ones that aren't public yet and can be deeper. We joined that table with ours: 48 of the 91 without a measured speed are flagged, but only 9 of the 154 with one. Wasserbaech's second test says the same (49 and 11). About half of the 48 look like single objects, mostly quasars. We saw this only afterward; it wasn't planned.
- **That concerns nearly half of the top:** 608 of the 1,304 galaxies above 0.9 have no measured speed. In `candidates.csv` the column `speed_km_s` is empty there. At 0.9 or below it makes little difference: 18 of 211 without and 16 of 294 with a speed are flagged.
- **21 galaxies are in the list twice.** Wasserbaech said so before us. The authors' [newer table](https://zenodo.org/records/20616755) of 9 June 2026 has each of the 4,089 once. Its chances add up to 2,155 (repaired: 3,428).

## Results

DESI catches the light of one galaxy at a time with a glass fiber that covers a spot 1.5 arcseconds wide. So the chance hangs on a simple question. Did the fiber catch a common faint galaxy close to the line of sight, made brighter by the lens? Or a rare bright one farther out, of which only the edge falls into the fiber?

**Seen in the paper:**

- **One division too many.** Let f say how much of the far galaxy's light arrives in the fiber. Formula 8 multiplies the number of galaxies of the right brightness by 1/f. That is right if they are counted per unit of light. The paper counts them per "dex", per factor of ten in brightness (formula 7, and "deg⁻² dex⁻¹" in figure 9). Then this 1/f is already in the count. The recipe comes from [Bolton and others 2004](https://arxiv.org/abs/astro-ph/0311055), who write that they converted "from logarithmic units" first.
- **f leaves out the light lost at the fiber's edge.** The paper compares the light with the lens and without it, at the same distance from the line of sight. A galaxy far out sends hardly any light into the fiber in either case, so the loss drops out. But the curve counts galaxies by their whole light. In Bolton's text, f is the share of the whole light that the fiber receives.

**Only inferred.** We haven't seen the authors' program. That the list was made this way is likely, not certain:

- **The fiber seems to be missing.** The printed numbers come out almost exactly if one adds up the light of a square 3 to 3.5 arcseconds wide, not of the round fiber. That is five to seven times the fiber's area. We found this by trying.
- **The extra 1/f seems to be in the program, too, not only in print.** We tried 392 pictures of different width, blur and edge. With the extra 1/f the best ones miss the printed chances by about 0.007 (correlation 0.998), without it by 0.038 (0.985). This holds as far as such a picture describes the program.

Step by step:

| Light added up over | f | Extra 1/f | Sum of the chances |
|---|---|---|--:|
| square of 3.05 arcseconds | with lens / without | yes | **2,138** (printed: 2,165) |
| square | with lens / without | no | 2,527 |
| square | share of whole light | no | 2,668 |
| fiber | with lens / without | yes | 2,146 |
| fiber | share of whole light | yes | 3,373 |
| fiber | share of whole light | no | 3,566 |
| fiber | the same, line strength corrected | no | **3,446** |

The fourth row shows why a matching sum proves little: nearly the printed sum, but 2,164 single chances are off by more than 0.1. The last correction is small. DESI [scales its spectra](https://arxiv.org/abs/2209.14482) to the whole light of a point, so the printed line strength isn't quite the light in the fiber.

By the size of the ring, the mean chances are:

| Ring radius in arcseconds | Candidates | Printed | Repaired | Repaired, older curve |
|---|--:|--:|--:|--:|
| under 0.3 | 433 | 2% | 23% | 7% |
| 0.3 to 0.5 | 773 | 11% | 65% | 29% |
| 0.5 to 0.75 | 830 | 32% | 93% | 61% |
| 0.75 to 1 | 746 | 71% | 100% | 88% |
| 1 to 1.5 | 1,017 | 98% | 100% | 98% |
| over 1.5 | 311 | 89% | 100% | 100% |

## Why 3,446 isn't a count of lenses

- **Hubble saw fewer among older pairs.** These 117 pairs were found the same way ([Bolton and others 2008](https://arxiv.org/abs/0805.1931)). Hubble showed **62 sure lenses, 77 with the possible ones**. That is a lower limit: among the other 40 are some where the second galaxy didn't show at all. What the formulas promise is in the table below.
- **False alarms are in neither sum.** The chance only asks: if both galaxies are real, is it a lens? How many are false alarms "is difficult to evaluate quantitatively", the paper says, but further lines in the averaged spectra are "evidence that the purity is quite high". Wasserbaech's test, above, measured a part of them.
- **Too many fast galaxies.** Heavy galaxies, whose stars move fast, make big rings. Above about 350 kilometers a second the ring lies outside the fiber, and finds should get rare. In the paper's figure 7, candidates are more common than other galaxies there. The authors expect a shift to higher speeds for real lenses; by our forecast that holds only up to about 350. So some speeds, or some candidates, may be wrong. The forecast is rough: one pair of distances.

| 117 older pairs | Sum of the chances |
|---|--:|
| Repaired formula, the paper's brightness curve | 98 to 100 |
| Repaired formula, newer curve ([Comparat and others 2016](https://arxiv.org/abs/1605.02875)) | 89 to 93 |
| Repaired formula, Bolton's older curve (Hogg and others 1998) | 55 to 64 |
| Formula as printed, with fiber, the paper's curve | 66 to 76 |

The line strengths of these pairs aren't in the table of 2008, so we drew them from the 49 pairs of 2004. With the paper's curve, the printed formula comes closer than the repaired one, although its steps don't fit together. Perhaps that curve has too few bright galaxies for such pairs, and the faults make up for it. With the older curve the repaired formula comes close, too.

**Which inputs matter?** The brightness curve and the speed of the stars. For 1,811 candidates the speed couldn't be measured, and the list takes 250 kilometers a second. With 200 the repaired sum is 3,173. With all unfavorable inputs together it is 2,616, with favorable ones 3,746; with the older curve 1,793 to 3,021.

## How we calculated

- **The formula** is that of Bolton and others 2004: a round lens, one size of far galaxy (half of its light within 0.35 arcseconds), a blur of 1.1 arcseconds, a fiber 1.5 arcseconds wide. For each place of the far galaxy we worked out f and counted how many galaxies have the brightness that fits the line, by the paper's curve ([Drake and others 2013](https://arxiv.org/abs/1305.1305)). The chance is the share of them inside the ring.
- **Rebuilding the printed chances:** none of the six readings of the paper that we had planned fitted. So we looked for one that does, with 200 candidates, and ran it on all 4,110. Rings of 1.7 to 2 arcseconds still come out about 0.05 too low. The authors used the blur of each night. It isn't in the table, so we took their average.

## How we tested it

We wrote down the model, the tests and the marks before we looked at the printed chances. We knew their sum from the paper. The plan is unchanged since 27 December 2026, but we entered it in a public register only on 28 December, after the work was done. So nobody outside can check that it came first. The tests with Bolton's pairs came after we knew our result, the 392 pictures after a reader's comments.

| Test | Mark set before | Outcome |
|---|---|---|
| Printed chances rebuilt: correlation | over 0.995 | 0.998 |
| Middle difference; scatter | under 0.01; under 0.02 | 0.001; 0.007 |
| Sum | within 1 percent | **Missed:** 1.2 percent too low |
| Our light in a fiber against drawn pictures, 20 cases | within 1 percent | 19 within 0.6 percent. **Missed** in one: 2.2 percent |
| Invented skies: share of the matching galaxies inside the ring, counted and by the repaired formula | the same within the counting error, in at least four settings | **Missed**, taken to the letter. Of five settings with 80 million invented galaxies each, two agree within the counting error; the others differ by 1.2, 1.2 and 2.6 errors. The one furthest off: counted 57.4 percent (± 0.3), formula 56.7. With the extra 1/f it says 29.6, with both faults 2.9 |
| Bolton's 49 pairs, where 19 lenses were expected | none | repaired formula 15 to 17; with one fault 5 to 7, with both 1 |
| The 392 pictures | none | one of the four tried on all candidates misses the sum by only 0.8 percent. After so many tries that proves nothing |

The first three rows, with the four marks for rebuilding the printed chances, are for the square of 3.05 arcseconds. We had not planned that reading but found it by trying, so the met marks count for less, too.

After the miss with the invented skies, the study's reader (below) repeated three of the five settings with 9 to 60 times as many matching galaxies. There the count and the formula agree within 0.2 points, 0.9 to 1.6 counting errors.

**Two more programs.** The study's reader, an agent that wasn't involved, wrote one from the papers alone and ran it on our table of inputs. For 260 candidates picked at random its repaired chances add up to 220.1, ours to 219.1; the largest single difference is 0.056. Its own invented sky gave 57.2 (± 0.3) where ours gave 57.4. The 392 pictures were its idea, and its own coarser scan gave the same answer. A second agent got the same 2,138, and 3,448 for the repaired sum. It wasn't blind: it had seen the list, and it took the width of the square from us.

## What speaks against it

- **We haven't seen the authors' program**, only the paper.
- **The model is simple.** Real lenses aren't round, and far galaxies differ in size. The repaired formula is right for this model, not for the sky.
- **All testers and readers are AI agents of one model.** They can share a mistake.

## What would settle it

The authors' program would settle the points about the formula. How many are real, only sharp pictures can show. Of about 50 candidates with rings of 0.3 to 0.75 arcseconds, the printed chances promise about 11 lenses, the repaired ones 40, with the older curve 23. We prepared such a test with pictures of the Euclid telescope. It ended at its rehearsal: two AI judges both recognized only 8 of 60 planted practice lenses; at least 30 were needed. The real candidates stayed unopened.

## What was known before

**The two steps:** we found nobody who wrote about them: not on the paper's arXiv page (two versions, no correction), at DataCite, on Skydex, or in the text of the six papers that cite it according to INSPIRE (28 December 2026). We couldn't search the full text of all papers, so somebody may have noticed it already.

**The list itself:** [Haden Wasserbaech](https://skydex.org/desi-single-fiber-lens-list-audit) tested it before us, on 750 candidates. Beside the 57 of 245 above 0.9, the rule flags 34 of 505 at 0.9 or below. The second test, with code of its own and rules changed after its first results, flags 60 of the 245, 41 of them the same. About a dozen entries on Skydex use or name the list; [David Jiménez Alba](https://skydex.org/euclid-dr1-karp2026-einstein-rings-spiral-lens-j1744-j0919) followed up single candidates with Euclid pictures on 20 December. None says anything about the formula.

## Credits and sources

The list: J. Karp and others, The Astrophysical Journal 999, 198 (2026), [table on Zenodo](https://doi.org/10.5281/zenodo.17795798), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the README beside our table says what we changed. Flagged candidates: Haden Wasserbaech, Skydex, CC BY 4.0. Recipe, older pairs and brightness curves: the papers linked above, and Hogg and others 1998 with the numbers in Bolton 2004. Distances and constants: [astropy](https://www.astropy.org).

Made with AI agents. No journal has reviewed it.
