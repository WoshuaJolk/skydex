# Plan: which Harvard plates are filed under the wrong colour?

Written 2026-12-31, **before** looking at any sky except one practice field. The rules live in
[`rules.py`](rules.py) and do not change after the commit that adds this file. If something has to
change later, it goes under "Changes after the freeze" with the reason.

## The question

Harvard's glass plates (1885-1992) were mostly blue-sensitive, but thousands were yellow or red.
The plate database stores that as a class code: `L` = blue chart, `L1` = yellow with filter,
`L2` = red with filter, and the same digits after `M`, `C`, `S` and `F`.

**How many plates are filed under the wrong colour, or with no colour at all, and which ones?**

It matters because a red star looks much brighter on a red plate. Anyone who trusts the filed
colour can mistake that for a star that changed.

## What is already known

- Josh Bloom's Color Blind Date++ paper (2026) tested one field (M44): the filter matched the record
  on 76 of 77 plates, and six plates with no filter in the class turned out to have one written on
  the jacket. The paper does not measure how often this happens in the archive as a whole.
- DASCH's own pages say the class table is "often missing or incorrect", without a list.
- The 21 earlier Skydex submissions to this hunt cover dates everywhere, and filters only in the
  APPLAUSE and Heidelberg archives.

## The two things compared

1. **Filed colour**: the class code in the plate database (GAVO mirror `dasch.plates`, 559,242 plates,
   read 2026-12-31; every flagged plate is read again from Harvard's Starglass service).
2. **Measured colour**: DASCH's own "colour term" for each plate, worked out from how bright red and
   blue stars look on it, separately against two star catalogues (APASS and ATLAS).

Rules (all in `rules.py`):

| | APASS term | | ATLAS term |
|---|---|---|---|
| **not blue** | below -0.53 | and | below -0.07 |
| **blue** | above -0.33 | and | above +0.10 |
| **unclear** | anything else, including a missing value or exactly 0 (a failed fit) | | |

The "not blue" limits are DASCH's published break points, not mine. The "blue" limits are where 99%
of the practice field's blue-filed plates lie.

- **Claim A**: filed blue, measured not blue.
- **Claim B**: no class at all, measured not blue (cameras whose name gives the colour are left out).
- **Claim C**: filed yellow or red, measured blue.

Codes that only look like colours are not counted. Before 1934, `C1` and `T1` did not mean yellow:
in the practice field all 30 of them measure blue. `C`, `S`, `F` and `H` are read as colours only
from 1934 on. Spectra, tests and mixed codes such as `L1+L` are left out.

## Checks, set before looking

1. **Can it raise false alarms?** The first plate filed yellow or red anywhere is from 1896-06-16. Every
   plate filed blue before that should measure blue. Also the Damon cameras named "blue" (`dnb`, `dsb`).
2. **Can it see colour?** Damon cameras named yellow or red (`dny`, `dsy`, `dnr`, `dsr`), and all plates
   filed `L1` or `L2`. This also says how many wrong labels the search misses.
3. **What does the envelope say?** Draw at random (seed 20261231) 80 plates from claim A and pair each
   with the nearest-numbered plate from the same camera that is filed blue *and* measures blue. Add 40
   from claim B and 40 from claim C. Shuffle all of them, read the handwriting, write down the class and
   any word about colour, and only then look up which plate was which.
4. **Do raw star brightnesses agree?** For 40 claim-A plates and 40 partners with enough stars, fit the
   colour again from raw star brightnesses with separate code and separate star colours (Gaia).
   At least 40 stars; under 100 counts as uncertain.
5. **Is there a shared cause?** Group claim-A plates from one camera when they are at most 30 days apart.
   A batch needs at least 10. Say where each starts and stops.

Practice-field plates are marked in every table and left out of checks 1 to 4.

## What would count

- Claim A stands if the number found is at least 10 times what check 1 predicts by chance (95% upper
  limit), at least 60% of the readable flagged envelopes say yellow, red or a filter, and at most 5% of
  the partners' envelopes do.
- A plate is **confirmed** only if its own envelope states the colour. Otherwise it is **provisional**.
- If a check fails, the result is reported as failed.

## Sky covered

DASCH serves its list by position, so `choose_fields.py` picks 2,268 positions that should reach 99% of
the plates with a known position, best ones first. If the service cannot finish them all, the search stops
at no fewer than the first 1,200 (96%), and the real coverage is reported.

## What the practice field showed

The Crab Nebula field (RA 83.6, Dec +22.0) was used to choose the rules. Of 6,923 plates with a colour
measurement there, 6,191 are filed blue and 30 of those are not blue. Six envelopes were looked at. Three
say **L¹** and are stamped YELLOW, while the database says `L`: the small raised "1" was lost when the
class was typed in. One says "Yellow screen" in a note. Two say nothing about colour.

So the main guess going in is: **most wrong labels come from a lost raised digit.**

## Changes after the freeze

- **2026-12-31, before any plate outside the practice field was tested:** check 4 needed a dividing line,
  which this plan had left open. On 19 practice-field plates of known colour with at least 40 stars, the fitted
  number `k` is 1.38 to 1.62 for blue, 0.40 to 0.52 for yellow and -0.30 to 0.10 for red. The line is
  **0.95**: "not blue" if k + 2 errors is below it, "blue" if k - 2 errors is above it, otherwise uncertain.
- **2026-12-31, before the blind sheets were made:** what counts as "says not blue" on an envelope: class
  L1 or L2 (raised or not), the word or stamp "yellow" or "red", a colour filter or screen, or a plate
  type made sensitive to more than blue (Iso, Ortho, Pan, or "bathed" in erythrosin). A *wire* screen is
  not a colour filter. An initial such as "B" under the exposure time is the assistant, not "blue".
- **2026-12-31, same time:** check 4 samples a wider area (25 boxes, not 9) and matches more loosely for
  wide-angle cameras, because each small box holds few stars there. The dividing line stays at 0.95.
- **2026-12-31, after check 3 had passed and before any further envelope was read:** checks 1 to 5 stay as they
  are. On top of them, the class line of *every* flagged plate with a photo is read (`envelopes.py`), so each row of
  the table can be marked. 200 unflagged plates from the same cameras are shuffled in as decoys, and the
  sheets show only a running number. Status of a row:
  - claims A and B: **confirmed** if the envelope states a colour other than blue (the list above);
  - claim C: **confirmed** if the envelope's class carries no colour digit and nothing else on it says yellow or
    red. The digit is then only in the database. *This rule was written after seeing that 36 of the 40 claim-C
    envelopes in the blind sample lack the digit* (corrected later: 38 lack it, and 37 say nothing at all about colour);
  - **disputed** if the envelope states the opposite of what the stars say;
  - **provisional** for everything else, including plates without a photo.
- **2026-12-31, same time:** check 4 is run on all 80 flagged plates and 78 partners of the blind sample
  instead of 40 and 40.
- **2026-12-31, during the full reading, before its key was opened.** How it went and what was decided on the way:
  - Order of reading: the class line of all 2,885 envelopes; then every word on the 1,564 whose class carries no
    colour digit; then, because the faintest pencil is lost at sheet size, 313 of the quiet ones again edge to
    edge with the pencil darkened. 19 of the 313 (6%) did say something, so the other 848 got the same look: 1 more.
  - The first sheets showed only numbers. The later ones show the plate's own number too, because it is written
    on the form. Which plates are decoys stayed hidden throughout.
  - A colour word that is hard to read or has a question mark ("Iso?", "yellow?") does not count. The row stays provisional.
  - Plate types that count as "not blue": Iso, Ortho, Pan, Hyper Pan, erythrosin, 103a-D, -E, -F, IIa-D, -F, I-C, -D, -G.
    As blue: 103a-O, IIa-O. Nothing either way: Hi-Speed, Presto, Speedway, Hammer, and similar brand names.
  - Class **L3** is "other than the 3 standard colors" in Harvard's own class table, so for claims A and B it counts as
    a colour other than blue, unless words on the envelope say ultraviolet or a blue plate type (then disputed). **L4** ("UV or
    any special filter") decides nothing by itself. For claim C, L3 or L4 confirms only together with such words.
- **2026-12-31, after the key was opened.** Nothing here changes a rule, a limit or the count of claims A to C.
  - The 107 quiet envelopes of the first blind sample got the edge-to-edge look too: 1 more said something (IR 12716,
    "IIa D", claim B). Check 3 keeps its score as first read (38 of 40 for claim B). The tables and
    `check.py` include the later look (39 of 40).
  - Flagged plates whose envelope contradicts the stars go into their own file, `disputed.csv`, not into the
    correction table.
  - Check 4 was also run on the disputed plates, on the flagged plates from cameras named "blue", and on the plates
    that look ultraviolet.
  - Five plates filed plain blue look ultraviolet. No claim covered that, so they are marked "extra" and not counted
    in claims A to C.
  - Star lists for check 4 came from the GAVO copy of Gaia at first. It gives up on crowded fields, so the rest came
    from ESA's own archive (identical rows in the one field compared). An exposure without its own sky solution uses
    the plate's first solution.
  - The first tally of check 4 forgot this plan's own rule that under 100 stars counts as uncertain, and gave 121 decided
    plates. The table below follows the rule: 93.
  - Check 5 groups claim C (filed yellow or red, is blue) as well, with the same 30 days and 10 plates.
- **2026-12-31, after a review by a second AI (OpenAI's Codex) and before publishing.** It reproduced the counts and found
  fourteen weak points. The frozen rules and the 2,968 plates they flag did not change. What did:
  - **Is it the right envelope?** Codex found a photo that shows another plate's envelope. So the plate number was read on
    all 3,128 photos, and on ten of them it is another plate's (`second_look.csv`). Antigravity read all 3,128 again, from
    small cuts and without knowing the expected numbers (`number_readers.csv`). It read 2,950 the same. Claude looked at the other 178 again
    at a larger size and, where that was not enough, compared the date and field on the form. The same ten show another plate's envelope.
    On 167 it is the plate's own, with an oddly written letter or digit, a corrected number, or a number outside the small cut. The photo
    of MF 40791 shows no number. The ten now count as no envelope: nine flagged plates are provisional, and one control is left out.
    MC 36766 kept its photo: the number on it is one off, but the date and field are its own.
  - **What confirms claim C:** the envelope must carry a code for a blue plate (such as `L` or `M`) or name a blue plate type. A
    blank line, a stroke or "0 prisms" is not enough any more.
  - **Before 1910:** 107 plates from 1896 to 1906 are filed with a 1 or 2 and look blue. The first run of yellow plates in this
    search starts on 13 January 1910, and only one of 82,137 measured plates from before 1910 looks not blue. So the digit may not
    have meant a colour then. They are in `early_codes.csv` and not counted. (Single yellow plates are older: Harvard's comments
    call C 8356 of 1895 "yellow" and I 19123 of 1897 "Erythrosine Plate".)
  - **T1 is not a colour.** In Harvard's class table it means "two exposures, different fields". Two envelopes had been read
    as yellow because of it.
  - **Ultraviolet:** a plate "looks ultraviolet" when its APASS term is above 0.8 and its ATLAS term above 1.4. Most plates like
    that are filed L3 or L4. The limit was chosen by eye after the freeze, so it only adds a note. The corrected colour says
    "ultraviolet" only if the envelope does, and "blue or ultraviolet" for nine others. The five "extra" plates left the count.
  - **Which colour goes in the table:** the one the envelope names. If it names none, the one the stars suggest. The
    `uncertainty` column says which. `envelope_words` was read in full only where the class has no colour digit. Words
    noticed on other envelopes were kept too, so that column is not complete for them.
  - **Star check:** its sample boxes were placed wrongly close to the poles, and stars were lost where the sky grid wraps
    around. Both are fixed and all 285 original fits were run again. One control went from "blue" to "uncertain" (MC 1756), and
    no other verdict changed. The check now also covers the 80 sampled plates of claims B and C.
  - **Chart:** 92 plates from the AC camera are dated January 1917 but numbered after December 1917. They are drawn in January
    1918, and `chart_ac.csv` gives the date on file as well.
  - **Reading:** Codex and Google's Antigravity each read 60 of the envelopes without seeing the first reading. They agree on
    what the envelope says for 58 and 59. In the other three cases one of them was not sure (`second_readers.csv`).
- **2026-12-31, after a second round of the same review.** It accepted eight of the changes above and asked for nine more, mostly
  in the wording. The frozen rules and the plates they flag stay as they are.
  - **One reading for all.** A plain `L` or `M` on the envelope was taken as proof of a blue plate when the file says yellow or
    red, but as silence when the file says blue or nothing. Now it counts as the code of a blue plate for every plate alike, as long
    as nothing else on the envelope speaks for another colour. (On 173 later envelopes a plain class stands next to "103a-E", "Iso",
    "yellow" and the like. There the words count: "not blue".) That moves 78 plates (71 of claim A, 7 of claim B) from provisional to
    disputed. The codes are read with the frozen rules, so MC 30805, whose class line only has a "G", goes from confirmed to provisional.
  - **Only from 16 November 1912 on.** This date is a convention of this search, not a rule of Harvard's. It is the date of the
    first envelope with a clear raised digit (AC 13474, "L¹" and "yellow").
    Yellow plates from before it carry a plain `M` too, up to MC 2092 of 3 November 1912, whose envelope says "M" and "Isoc.". So an
    older plain class decides nothing. (H 387 of 18 October has a digit as well, but on a form printed much later.) Any day from
    29 August to 19 November 1912 would give the same table.
  - **Second measurement for every plate whose envelope does not back the stars.** Check 4 is run on all disputed and provisional
    plates that were not in its sample. The rule, set before any of these provisional plates was measured: if check 4 decides
    against the first measurement, the plate goes to `disputed.csv`. If it agrees or cannot decide, the plate stays provisional. Part of the
    disputed plates was already measured by then: check 4 had decided 13 of them, 2 against the first measurement. How it came
    out: all 166 provisional plates are measured now. Check 4 decides 90 of them, and all 90 agree. It decides 76 of the 163
    disputed ones, and 74 agree. The two others are H 1253 and J 4128, whose envelopes have the plain code of a blue plate.
  - **Plates taken side by side** are now two plates of paired cameras (MC and MD, MA and MB) with the same number, at most a day
    apart, whose centres are at most 2 degrees apart. The distance had not been checked before.
  - **Harvard's own comments.** Each plate's record can have a free comment. For six of the flagged plates it mentions a colour, a
    filter or a plate type, and the `note` column quotes it. It does not change a status.
- **2026-12-31, after the third and last round of the same review.** It got the same counts and asked for nine more changes, most of them
  in the wording. No status, no proposed colour and no count of plates changed.
  - **Digits on the envelopes.** The review found that one counted digit is crossed out (J 1251). All 1,387 class lines read with a 1 or
    2 were looked at again, and no other digit is crossed out. J 1251 stays confirmed because "103a-E" stands next to it. The digit on
    IR 7818 is blotted and could be a 1 or a 2, so its colour now comes from the stars. It was yellow before and still is.
  - **Causes are guesses.** The report said that digits "got lost". The envelopes only show that a digit is missing on file, not why.
  - **Plates taken side by side.** Twelve notes said that the plate beside it "fits this label", although the stars do not settle that
    plate's colour. The notes now say so.
  - **Every measurement is listed.** Five second measurements were missing from `star_check.csv`.
  - **`check.py` is stricter.** It works out every status by itself and wants a second measurement for each provisional or disputed plate.
- **2026-12-31, after a last proofreading by Antigravity, before publishing.** It recomputed 101 numbers and compared 24 random rows
  with their envelopes. The rows all fit. Seven numbers in RESULTS.md were slightly off, because they left out the practice field. The
  frozen rules, every status and every count of plates stay as they are. What changed is the proposed colour of 14 confirmed plates,
  from red to yellow, and one explanation:
  - **J 1251:** its RED stamp is crossed out as well, with "Panchromatic" next to it. So the envelope only says "not blue", and the
    colour comes from the stars.
  - **13 plates whose envelope names only a plate type.** A plate type had been taken as a colour, and that was not written down here:
    yellow for Iso, erythrosin, 103a-D, IIa-D and I-D, red for 103a-E, 103a-F, IIa-F and I-C, none for the others or if the envelope
    says "no filter". But without a filter such a plate takes blue light too. The stars of J 1515 ("103aE, no filter") and RH 16091
    ("103a-F, no filter") look yellow. So where the envelope names a plate type and no digit, colour word or filter, and the stars look
    like the other colour, the colour now comes from the stars. All 13 are red-sensitive types whose stars look yellow. For 55 more the
    stars look red as well, and for 3 they do not settle it; those 58 stay red. The `note` column marks the 13.
  - **85 plates were missing from the plate list** (A 26172 to A 26271, April and May 1948). They had been counted among the plates that
    were not tested, without saying so. Harvard's own service files all 85 as yellow (L1G). The stars call 83 of them not blue and do
    not settle 2, so no wrong label is hidden there.

- **2026-12-31, after publishing.** No plate, status or count changed.
  - **How the plate numbers were checked.** This file said that Antigravity "found the same ten and no others". That left out that its blind
    reading differed on 178 photos, and that Claude, not Antigravity, settled the other 168. All 178 were looked at once more. The text
    above now says how it went, and the readings are attached (`number_readers.csv`).

## How the checks came out

| Check | Mark set beforehand | Result |
|---|---|---|
| 1a. Plates from before 16 June 1896 | at most 1/10 of claim A by chance | **Met.** 0 of 12,020 flagged; at most 69 expected against 1,392 found (20 times) |
| 1b. Cameras named "blue" | the same | **Missed.** 18 of 9,028 flagged; up to 815 expected against 1,392 found (1.7 times). The 14 of them that check 4 could decide really are not blue, so these look like real mix-ups and not false alarms, but that was learned afterwards. Another 217 plates from these cameras were unclear and are not in the 9,028. Of the 18, 4 have a class and are in claim A; the other 14 have none |
| 2. Can it see colour? | none set | Finds 90 to 98% of Damon yellow and red plates, 83% of plates filed red, 62% of plates filed yellow. Some of the rest are filed wrong, so this is not a pure measure of the test |
| 3. Envelopes, blind sample | at least 60% of claim A, at most 5% of partners say "not blue" | **Met.** 73 of 80 (91%) against 0 of 78. Without MC 22783, whose photo shows another plate's envelope: 72 of 79 |
| 4. Raw star brightnesses | none set | Decides 149 of the 238 sampled plates, and all 149 agree: 42 of claim A, 38 of B, 19 of C and 50 partners. Another 31 lean the same way but have under 100 stars. Run later on the 329 plates whose envelope does not back the stars: 164 agree, 2 do not, the rest are open |
| 5. Shared causes | at least 10 plates per batch | 34 batches hold 1,026 of the 1,422 claim-A plates, and 20 hold 790 of the 1,025 claim-C plates from 1910 on |

Because 1b missed its mark, claim A does not rest on the false-alarm rate. Each confirmed row rests on that plate's own envelope.

The controls test the reading of envelopes, not the stars: no blue control carries a yellow or red mark (0 of 188), and one of
73 yellow or red controls lacks it.

## Rebuild the tables

`check.py` needs only the finished tables. To make them again: `fetch_records`, `fetch_exposures` (both download), `compare`,
`final`, `batches`. The readings of the envelopes and the star checks are included as tables. `plates.csv.gz` (9 MB, every
measured plate) is not attached because of its size; `compare` writes it.
