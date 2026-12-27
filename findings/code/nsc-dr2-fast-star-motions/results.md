# NSC DR2 motions of fast stars: full results
Every result below is printed by `reproduce_table.py` from `stars.csv` and `controls.csv`, except where a script is named.

## Method in numbers
1. **Truth:** Gaia DR3 motions with an error of at most 1 mas/yr, measured at more than 50 sigma, parallax above 5 sigma, G 15-20.7, isolated (see Definitions).
2. **Who can be measured:** decided from NSC exposure dates and depths alone, never from an NSC result: at least 6 expected detections on 3 nights over a year, expected motion error at most 10 mas/yr.
3. **Sample:** every such star above 0.5 arcsec/yr and about 250 per 0.1 arcsec/yr below, in the order of the sha256 of the Gaia number: 1,616 stars, 1,592 after 24 with a close neighbour are left out.
4. **Right motion:** vector difference from Gaia at most max(15 % of the speed, 30 mas/yr) and an error per axis of at most max(speed / 5, 20 mas/yr).
5. **Three readings:** *any*: at least one entry that is mostly the star is right. *Largest*: the entry with most of its detections is right. *Nearest*: the entry nearest to its position at 2016.0 is right, whoever it belongs to; this is what a user meets.
6. **Slow stars:** below 0.02 arcsec/yr, BP-RP within 0.3, G within 0.4, expected detections within a factor 1.5, time span within a factor 1.25, judged with the limits of the fast partner. Loss = share lost among fast stars minus share lost among their slow partners. Intervals: 4,000 bootstrap draws of whole 15-degree sky cells, pairs kept together.
7. **Prediction:** the published grouping (DBSCAN with 3 points and a radius of max(3 x local median position error, 0.3 arcsec), then one pass that matches leftovers to the centres) is run on the star's Gaia path at the dates and with the position errors of its real detections, 25 noise draws; "lost" if half of them are.
8. **Relinking:** detections within 0.7 arcsec of the expected path, one per exposure; weighted straight line with an error floor of 0.03 arcsec; detections beyond max(0.15 arcsec, 3 x median distance) are dropped and the fit repeated until nothing changes.

## Loss above slow stars, in percentage points (95 % interval)
Main table: slow stars matched in colour. Chosen after the main result was known (`rules.md`, amendment 6).

| arcsec/yr | pairs | any entry | largest entry | nearest entry |
|---|---|---|---|---|
| 0.1-0.2 | 230 | 7 (2-12) | 9 (4-15) | 13 (8-20) |
| 0.2-0.3 | 243 | 17 (11-24) | 19 (12-26) | 30 (22-37) |
| 0.3-0.4 | 223 | 18 (13-24) | 24 (18-31) | 33 (26-40) |
| 0.4-0.5 | 221 | 25 (18-33) | 34 (26-42) | 49 (40-57) |
| 0.5-0.6 | 288 | 38 (30-46) | 46 (37-55) | 66 (58-74) |
| 0.6-0.8 | 94 | 64 (53-74) | 76 (66-85) | 81 (73-89) |
| 0.8-1.2 | 62 | 65 (51-78) | 74 (63-85) | 85 (76-93) |

Frozen before any result: slow stars from the same field, not matched in colour.

| arcsec/yr | pairs | any entry | largest entry | nearest entry |
|---|---|---|---|---|
| 0.1-0.2 | 257 | 12 (7-17) | 14 (8-19) | 18 (13-24) |
| 0.2-0.3 | 267 | 24 (18-29) | 25 (20-31) | 35 (28-42) |
| 0.3-0.4 | 265 | 22 (17-28) | 28 (22-34) | 36 (30-43) |
| 0.4-0.5 | 265 | 34 (27-40) | 42 (34-49) | 56 (49-64) |
| 0.5-0.6 | 330 | 45 (38-52) | 52 (45-60) | 71 (63-78) |
| 0.6-0.8 | 108 | 62 (52-72) | 73 (64-81) | 80 (71-87) |
| 0.8-1.2 | 69 | 64 (50-77) | 72 (60-84) | 84 (75-92) |

## The missed prediction
Speed at which the loss reaches 10 points above the slow stars (any / largest / nearest): predicted 0.22 / 0.19 / 0.15, measured 0.128 / 0.126 / 0.106 with the frozen controls, 0.183 / 0.165 / 0.128 with the matched ones. The frozen test missed all three.

## The prediction in detail
No entry right (*any*), stars above 0.3 arcsec/yr with at least 6 detections:

| | was lost | was fine |
|---|---|---|
| said lost | 297 | 62 |
| said fine | 76 | 552 |

Right for 849 of 987, 86 % (95 % interval 84-88). Always guessing "fine" would be right for 62 %. The truth is each star's catalogue motion against Gaia's, whose own error (at most 1 mas/yr) is far below the limits used (45 mas/yr or more at these speeds). Another 75 stars had fewer than 6 detections, so nothing was predicted for them; 69 were lost.

## Lost stars, any entry (555 of 1,592)
Split 340; minor split (largest entry holds 80 % or more) 86; 1-5 detections 62; one entry with a wrong motion 41; no detection on the path 26.
Crowded fields lose more (odds 2.8 times, 1.8-4.4), yet sparse fields lose 36 points above 0.3 arcsec/yr (frozen controls).

## The tool's warning
The tool warns when the fitted path misses the expected position by more than 0.12 arcsec. The limit was chosen on the lost stars with starts 20 % off (14 of 23 wrong results warned, 21 of 469 right ones flagged). Tested once on cases not used for that choice:

| test | wrong but usable-looking, warned | right, flagged by mistake |
|---|---|---|
| lost stars, new starts 35 % off | 15 of 24 | 21 of 469 |
| stars already right in DR2, starts 20 % off | 3 of 6 | 3 of 1,020 |

The first row uses the same stars with new starts, so only the second row is fully independent. The warning needs an input position good to a few hundredths of an arcsecond.

## The figure
Left: 38 sightings of one sample star along its true Gaia path, split into five catalogue entries. Right: raw share of stars with a wrong or missing catalogue motion against speed; the main table gives the excess over the slow stars. Red: entry nearest the star at 2016.0. Blue: no entry of the star is right. Grey: colour-matched slow stars (line) and stars at 0.02-0.1 arcsec/yr (diamonds). Dashed: predicted from visit dates and position errors. Bars: 95 % intervals.

## The corrections (`corrections.csv`)
One row for each of the 824 stars above 0.1 arcsec/yr whose nearest entry is wrong. That entry lists no motion for 169, one above 10 arcsec/yr for 200 and a believable one for 455 (half of these are off by more than 270 mas/yr). 743 of the stars are spread over two or more entries, 2,349 in all.

- `nearest_entry`, `nearest_pmra`, `nearest_pmdec`: what a look-up at 2016.0 returns. `nearest_is_the_star` is 0 if that entry holds no sighting of the star.
- `entry_ids_and_sightings`: every entry that holds sightings of the star, in order of date, with their number. **These entries are one star.**
- `joined_*`: the motion from all sightings together, its error per axis, their number and time span; empty for 64 stars with too few sightings or too short a span. It agrees with Gaia for 734 of 760 (`joined_agrees_with_gaia`), with a median error of 7 mas/yr.
- `gaia_*`: the Gaia DR3 motion. **It is the better motion** (error at most 1 mas/yr). What this table adds is which entries belong together. The sightings were collected along the Gaia path, so the joined motion checks the link; it is no independent measurement.

The table covers the stars of this audit, not every fast star in the catalogue.

## The public grouping code (`code_test.py`)
In the public code (astro-datalab/nsc, commit 78b3141) we find that a leftover detection matched to an existing object is given a separate label; changing that line recovers 0 of 508 lost stars, so it does not cause the loss studied here. The catalogue tables record no code version, so we cannot say which version made DR2.

## Definitions
- Right motion: within max(15 % of the speed, 30 mas/yr) of Gaia DR3, with an error per axis of at most max(speed / 5, 20 mas/yr). A slow star is held to the limits of its fast partner.
- Eligible: exposure dates and depths alone promise 6 or more detections on 3 nights over a year and a motion error of at most 10 mas/yr.
- Isolated: RUWE below 1.4, at most 10 % multi-peak images, not a duplicated source, and no Gaia neighbour less than 3 magnitudes fainter within 1.5 arcsec of the path.

## Files
`stars.csv` fast stars and 300 slower ones; `controls.csv` both sets of slow controls; `rules.md` rules and every later change; `nsc_mover_relink.py` the tool. The other scripts show how each step was done. They expect downloads in `cache/` that are not included.

## Using the tool
    python3 nsc_mover_relink.py 6250213984568447872
    python3 nsc_mover_relink.py --ra 10.5 --dec -30.2 --pmra 500 --pmdec -100 --pm-error 100
    python3 nsc_mover_relink.py --list stars_to_check.csv      (columns ra,dec,pmra,pmdec; optional name,epoch,pm_error)
Write negative numbers as `--pmra=-500`.

## Quotations
- DR1: arXiv:1801.01885, section 3.4 (Combination).
- DR2: Astro Data Lab, NSC page, section Data Processing.
