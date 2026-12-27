# Files of this entry
- `rates.csv`: every rate that the entry names. Columns: galaxy, who counted, novae a year, low and high end, what kind of range (95 or 68 percent), what is counted, and what it rests on.
- `numbers.py`: recalculates what follows from the printed numbers (Andromeda's rate from hits, share caught and years; shares of the Milky Way's number). The Milky Way's rate itself needs a simulation. The programs of both counts are not attached.

Lines marked "after the result" were calculated when the planned result was known.

## Smaller numbers that did not fit into the entry

**Milky Way: one assumption changed at a time**

| Changed | Novae a year | 95% range |
|---|---:|---:|
| All limits half as wide again | 26 | 18 to 38 |
| Without the distances measured by Gaia | 22 | 16 to 30 |
| Another shape for the center of the Milky Way | 24 | 18 to 33 |
| If visible searches are bad at quick novae | 25 | 19 to 33 |
| Without the infrared search of 2023 | 27 | 19 to 38 |
| Without our own search | 25 | 18 to 35 |
| Without OGLE | 22 | 16 to 30 |
| Without both infrared searches | 32 | 20 to 55 |
| Only OGLE | 35 | 16 to 77 |

**Milky Way: all tests fixed beforehand**

| Test | Needed | Result |
|---|---|---|
| 200 invented Milky Ways, true rate inside the 95% range | at least 90% | 93% |
| The same, inside the 68% range, and the middle value off on average | at least 60%, less than 10% | 68%, 0.5% |
| The program can give the totals of all four lists | chance at least 5% each | 44% or more |
| Each list forecast from the other three | inside the 95% range | yes. OGLE: 12 foretold (5 to 23), 19 counted. Search of 2023: 69 (37 to 130), 48 counted. Our own search, without a spectrum: 24 (8 to 74), 22 counted |
| Each limit half as wide again, then all | middle moves by less than 10%, ends by less than 15% | 5% and 10% at most |
| One list left out | rate moves by less than 25% | about 10% at most |
| Second program | at most 20% off | 10% |
| Lists and Gaia's distances agree how thin the layer of novae is | ranges overlap | 176 to 380 against 108 to 236 parsecs. The middle values, 253 and 153, pull apart a little |

- *Near the center* our own search has 15 eruptions right at the plane that stand in none of the other lists. The second program expects about 8.
- *OGLE.* Its team worked out 13 novae a year for the central bulge. In the same patch of sky our program has 11 (8 to 15), the second 9.5 (8 to 13). OGLE's map was read from a printed picture and gives 41% for a number that the paper has as 36%, so its scale stayed open.
- *Seven of the 113 novae* in visible light were probably found in the infrared. Without them the rate is 23.5.
- *Dust.* Our program chose 0.7 times the usual amount, the second one 1.75 times, with clumps. The measured map is that of Marshall and others (2006).
- *Gaia's spectra* of four eruptions: if the three that look like novae spoke for all 21, the rate would be 24.8 (19 to 33).
- *Our earlier counts* gave 24 or 32 from two lists and 20 from three. This one replaces them.
- *Onuegbu and others* (2026, A&A 716, A11, arXiv 2511.11541, first version of November 2025) searched WISE's data, too, and found 62 known novae and 54 further candidates. They derive no rate, but say that visible searches miss a good part, perhaps 30%.

**The fading of novae in the infrared**

| Changed to our value in the rebuilt calculation of the 2023 search | Novae a year |
|---|---:|
| Nothing (the paper has 48) | 42 |
| Speed of fading | 20 |
| Brightness at 4.6 micrometers | 36 |
| Share of eruptions that are no novae | 37 |
| Places in the Milky Way | 42 |
| Dust dims infrared light a little | 44 |
| The search reaches less deep and catches less | 78 |
| All six | 24 |

Two numbers of that search are not in its paper, so we had to tune them. Other values that also seem possible give 34 to 60 with the published fading and 16 to 26 with ours.

Our test on 34 newer novae had fixed marks: 19 or more for our fading, 17 or 18 leaning to it, 12 to 16 undecided, 11 or fewer against it. The count was 12. The published fading foretold 9, ours 21. Afterwards we found two flaws in our rule. Mended, it gives 14 of 34, still undecided. All 97 novae together give 49, which the usual version of the published fading would practically never give. If newer and earlier novae were alike, so large a difference would come up in about 1 of 50 cases.

**Andromeda: novae that fade by two magnitudes in a few days**

| Fades by 2 magnitudes in | Brightest | Caught near the center | Caught outside |
|---|--:|--:|--:|
| 2 days | 16 | 21% | 43% |
| 2 days | 17 | 13% | 30% |
| 2 days | 18 | 4% | 14% |
| 4 days | 17 | 25% | 50% |
| 4 days | 18 | 13% | 34% |
| 8 days | 18 | 20% | 47% |

- *Ten of the 78 hits* were not in the list we had used. Two are listed after all (M31N 1960-12a and AT 2025qmf), two are nova-like and stand in the official register (AT 2022qpg, AT 2021tdu), one is the supernova SN 2020spd far behind, three don't look like novae, and two are very probably faults of the camera. One listed hit, AT 2020plo, is a dwarf nova in our own Milky Way.
- *The lists* hold 152 lights of the same months that reached magnitude 19, or 32 a year. That is no second proof, because listed novae also told us how many the rule catches.
- *Innermost arcminute:* the rule found none of 4 known novae, so the center's number may be up to 8% too low.
- *Kemp and others (2022):* if their 36 is right, about 3 to 8 novae a year are too faint or too fast for our counts.

Published rates: Kawash and others 2021 (arXiv 2105.13893); Kawash and others 2022; De and others 2021; Zuckerman and others 2023 (arXiv 2303.08795); Shafter 2017; Özdönmez and others 2018; Rector and others 2022 (arXiv 2207.05689); Darnley and others 2006 (doi 10.1111/j.1365-2966.2006.10297.x); Chen and others 2016 (doi 10.1093/mnras/stw458); Soraisam and others 2016 (doi 10.1093/mnras/stv2359); Kemp and others 2022 (arXiv 2110.13396).
