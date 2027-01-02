# ESO Schmidt plate log: tables and tests

`corrections-*.csv`, one row per plate: `archive` and `plate` (the number in the Wide-Field Plate Database), `recorded_start_UT` as read on `read_on`,
`corrected_start_UT`, `uncertainty_min`, `status`, `evidence`, `note`, and `also_in_Colegrove_2026` (yes: already corrected by Owen Colegrove).

- **confirmed**: an asteroid or comet on this plate fits the corrected time and no other day.
- **provisional**: corrected by the rule only. The rule rests on the Moon, the order of plate numbers, star time and the confirmed plates.
- **contradicted**: a test of this plate picks another day. No corrected time.
- **open**: Sun up, field below the horizon, date out of order, or listed on 31 January. No corrected time; the reason is in `note`.

`passed.csv`: plates that began before 0h UT, so the day is right. `minutes_to_add` is a few minutes at most. A few of them show Halley's comet in 1986
and were aimed where it was a day earlier.

The rule, with `steps` = +1 if star time has passed 24h at Greenwich but not at La Silla, -1 in April and September, -31 on 31 January, else 0:

    true start = listed start + 1 day + (steps - 1) x 3.9318 min      listed 0-12h UT
    true start = listed start + steps x 3.9318 min                    listed 12-24h UT

`asteroid-trails.csv` compares the log with exposure middles measured by Maxime Alay-Eddine. `mpc-positions.csv` has the one shift at which positions
of observatory code 809 fall inside a plate's exposure. `moon.csv` is the chart. `wrong-field-positions.csv` is a side note: same field number, other
coordinates. The code of the tests is in `scripts/`; `PREREGISTRATION.md` has the rules.

`python3 verify.py` recounts the numbers without network.

## Tests

Rules were fixed in [PREREGISTRATION.md](PREREGISTRATION.md) before the first test. Tests marked "later" were added after the first results. T3b,
T7a and T7b had their rules written down before they were run. T10, the scan of all dates (`t7_calendar.py`) and the search for why T4b failed did not.

| Test | Script | Outcome |
|---|---|---|
| T0 checks without images | `t0_metadata.py`, `t0_fields.py` | 2 dates out of order, 13 rows with the Sun up or the field down after correction. Side note: 83 plates whose field number and coordinates disagree |
| T1 Moon | `t1_moon.py` | pass. Fewest moonlit plates at +1 day (436 of 4,412; 586 as listed). UK Schmidt at 0 days. 0 of 15 scrambled runs pass. Plates listed 12-24h: best at 0, too few to decide |
| T2 plate numbers across 0h UT | `t2_order.py` | pass, 202 of 208 pairs |
| T3 comets and planets in the field | `t3_targets.py` | **fail**, 1 of 15 |
| T3b asteroids on plate 6494 (later) | `t3b_referee.py` | next day 5 of 5 trails, listed day 0 of 4 |
| T4a asteroid trails by Alay-Eddine | `t4a_trails.py` | pass, 226 of 226. Size: a star day, not a solar day |
| T4b positions at the Minor Planet Center | `t4b_fetch.py`, `t4b_match.py` | **fail**, 73 of 87 (84%, 90% was asked) |
| Why T4b failed (later, changes no verdict) | `t4b_why.py` | in 10 of 14 misses all positions belong to another plate of the same field; in 0 of 73 hits |
| T5 star motions | `t5_fetch.py`, `t5_date.sh`, `t5_score.py` | 23 of 24 cutouts within a year, median 0.11 yr. Shuffled: 0 of 24 |
| T6 star time in the SuperCOSMOS list | `t4a_trails.py` | 581 of 589 within 30 min |
| T7a 31 January (later) | `t7_trails.py`, `t7_mpcorb.py`, `t7_faint.py`, `t7_ha.py`, `t7_calendar.py` | **undecided**, so the 24 plates stay open. No asteroid brighter than V 18.5 was in the three scanned fields, 52 to 88 deg from the ecliptic. Secondary: by the listed hours these plates point 2.0 h west of the meridian (332 neighbours: 0.0 h, p = 2e-15). No other date of the year stands out like it, and the UK Schmidt log has none |
| T10 start times in the USNO-B plate list, a separate record (later) | `t10_usnob.py` | 583 of 585 within 30 min of the corrected start, 0 of 585 of the listed one. List as passed by [Wayde Lyle](https://skydex.org/gavo-usnob-945-misdated-plates), rounded to 26 min |
| T7b the minutes (later) | `t7b_minutes.py`, `t7b_late.py` | pass. Median 0.0, scatter 0.4 min with the steps; 0.2 and 0.9 without |

T3 failed because of Halley's comet: 12 of its 14 misses are plates of 27 April to 10 May 1986, aimed where the comet was 24 hours before. Plate
6494, from that run, settled that the log is a day early there too. The other two misses (P/Gunn, 1981) are in the table as contradicted.

Many plates of 1989 to 1991 hold three exposures with gaps of about 7 minutes. The log adds up the exposures only, so their true middle is about
7 minutes later than the start plus half the exposure. The start times are right.

## What is not settled

- I have not seen the paper logbook. The page of any 31 January would settle the two hours.
- Four T4b misses have no explanation: 002570, 007249, 007370, 009389.
- Three hours are disputed by Colegrove's table: 005539 (46 min), 006413 (64 min), 006935 (86 min). See `note`.
- Most rows rest on the rule, not on a test of their own.
