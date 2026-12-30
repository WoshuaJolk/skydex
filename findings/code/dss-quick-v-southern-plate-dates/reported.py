"""Who had published what about which entry before us, as far as we know (last look: 29 December 2026).

before(label, plate ID, cause) gives a text for the column reported_before and "yes" or "no" for the column new_here.
"no" means that somebody had already named the entry of this list as wrong and given the same correction, be it as an open case, or in Bloom's case counted it."""
KEEN = "Keen, 29 December 2026 (skydex.org/quick-v-plate-timestamp-corrections)"
LYLE = "Lyle, 29 December 2026 (skydex.org/stsci-dss2-ukst-timing-audit)"
LYLE_GAVO = "Lyle, 29 December 2026 (skydex.org/gavo-usnob-945-misdated-plates)"
COLEGROVE = "Colegrove, 28 December 2026 (skydex.org/seven-plate-cameras-wrong-times#followup-supercosmos-times-a-day-off)"
words = lambda s: s.split()
BLOOM = {**{p: "Bloom 2026, Table 3" for p in words("J1582 J2359 J5384")}, "J7858": "Bloom 2026, Table 3 (swapped plate)",
         **{p: "Bloom 2026, appendix: one of six one-month differences, counted but not named" for p in words("J649 J1580 J1591 J1593 J7989 J8002")},
         **{p: "Bloom 2026, appendix: three one-day differences, counted but not named (they are three of these four)" for p in words("J6229 J6501 J6502 J6506")}}
KEEN_CORRECTED = words("ST144 ST147 ST187 ST267 ST276 ST298 ST357 ST781 ST789 ST924"); KEEN_OPEN = words("ST154 ST195 ST534 ST833"); KEEN_NOTICED = words("ST31 ST48 ST109 ST535")
LYLE_LOG = words("I11500 I12247 I12671 I14415 I16270 J4461 OR14413 OR16650 OR16762 OR17036")                       # wrong in the log, too
LYLE_LIST = words("I13311 J649 J1580 J1582 J1591 J1593 J2236 J2359 J5384 J5490 J6229 J6501 J6502 J6506 J7989 J8002 OR11369 OR13849 V10614 V12307 V12554")      # the list against the log
LYLE_FROM_LOG = words("I6958 I14410 I14416 I15061 I15461 I15468 I15716 I16106 OR14226 OR14347 OR14457 OR14553 OR15058 OR15557")       # among his 1,263 late photographs, but the log is wrong on these, too
OTHER_ARCHIVE = words("I13311 I19086 I19089 I19100 I19328 I19331 I19333 I19342 I19344 I19348 I19368 J649 J1580 J1582 J1591 J1593 J2359 J5384 J5490 J6501 J6506 J7858 J8002 OR11369 OR13849")   # Colegrove's list has our time for the photograph


def before(label, plate_id, cause=""):
    if (label, plate_id) == ("V10614", "04Y4"): return "", "yes"      # the second scan of this photograph; Lyle has the first, 06B1
    known, other = [], []
    if label in BLOOM: known.append(BLOOM[label])
    if label in KEEN_CORRECTED: known.append(KEEN + ", found independently: the same time" + (" within 3 minutes" if label == "ST144" else ""))
    if label in KEEN_OPEN: known.append(KEEN + (": the same day as a candidate, left open" if label == "ST833" else ": the same time as a candidate, left open"))
    if label in KEEN_NOTICED: other.append(KEEN + ": noticed, without a time")
    if label == "ST854": other.append(KEEN + ": noticed; tried on 25 January 1982 at 10:43, on 26 January at 13:12 and at nine other times, none of which fits")
    if label in LYLE_LOG: known.append(LYLE + ", found independently: " + ("the middle of the longest piece" if label in ("I12247", "OR17036") else "the same time within 2 minutes"))
    if label in LYLE_LIST: known.append(LYLE + ", found independently: the same time")
    if cause == "star time slip": known.append(LYLE + ", found independently: the same cause and time")
    if label in LYLE_FROM_LOG: other.append(LYLE + ": given the log's time, which is wrong, too")
    if label in OTHER_ARCHIVE: other.append("the right time for this photograph stands in the list for another archive by " + COLEGROVE)
    if label == "I15061": other += [COLEGROVE + ": the hour can't be right, no other time given", LYLE_GAVO + ": the same time within 2 minutes for another archive's list, provisional"]
    return "; ".join(known + other), "no" if known else "yes"
