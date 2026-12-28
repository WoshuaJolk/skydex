# Pre-registration, part 3: blind image check

Written before the frozen cuts were applied to real sources and before any image was seen.
- Items: every survivor of select_t.py, mixed in random order with at least as many controls, half of them moving red-side stars (F129-F146 > 0.02,
  cannot be T dwarfs) and half ordinary point sources that do not move, matched in J. Numbered labels only: no colours, offsets or group names shown.
- Images: Roman F129 or F146 and VIDEO J, on the same sky frame, the Roman place and the VIDEO place marked in both.
- Judge: a fresh agent that has not seen this run. For each item: (1) real, star-like source in Roman, not on a spike, edge, or bright neighbour;
  (2) real source in VIDEO J at the marked place; (3) moved, not moved, or cannot tell.
- A survivor is dropped if (1) or (2) is judged "no" or (3) "not moved". "Cannot tell" stays, and is labelled so.
- The check itself counts as working only if at least 80% of the moving controls with offsets above 0.5 arcsec are judged moved, and at most 10% of the still ones.
- Then prior claims for every remaining object; known objects are reported as recovered, not as new.

## Amendment A3 (before any image was seen)
- A still control with both marks on one spot would give itself away. Still controls get a decoy mark at the offset of a random survivor, on the Roman or the VIDEO side at
  random. The judge is told that red marks the claimed new place and blue the claimed old place and that some claims are false.
- Question (2) is then "is there a source at the blue mark in OLD", and (3) "does the star sit at red in NEW and at blue in OLD".
- VIDEO J stacks: the three deep tile images at ESO, taken in 2009-10 (east), 2011-13 (centre) and 2015-16 (west); motions per year use these dates, not one mean.

## Amendment A5 (after the first review; item 26 only fails through a tool fault)
Result of the review: 13 of 13 moving controls called moved (only 2 had offsets above 0.5 arcsec), 0 of 13 still ones; 25 of 26 survivors kept. Item 26 (VIDEO row 481066) was drawn
from the edge of a stack that holds filler noise there (noise 0.09 against 1 to 1.8 in real data). Fix: stacks with noise under 0.3 at the place are not used.
Second review by another fresh agent: item 26, the two least certain survivors (items 5 and 29), 4 moving and 5 still controls, new numbers and order. Same rules: a "no" drops
any of the three. No other survivor is reviewed again.
