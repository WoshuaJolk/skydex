---
id: gaia-dr4-blind-stream-search-north
name: "Blind search for star streams in Gaia DR4: 8 of 10 known ones found, and two northern tracks that we can't judge"
short_description: "We can't tell if two star tracks are new streams. The blind search found 8 of 10 known ones; its color check failed."
claim: "We can't tell whether two star tracks in the northern sky are new star streams, and we call neither a candidate. A program that looks for stream-like tracks in Gaia DR4 by motion, color and place alone, without being told where the known streams are, found 8 of 10 known ones and 0.33 false tracks per 1,000 square degrees in skies with shuffled motions. It also reported 9 tracks that fit nothing known, where chance gives 1.8. Six tracks lay in the area we had planned to open: three fit the known streams Gaia-11, Fjorm and C-24, one is the crowd around the star cluster M92, two stay open. Track 3 (middle at RA 265.8, Dec +67.1, motion +0.67, -2.44 mas a year) may be a piece of the Milky Way's outer disk. Track 4 (middle at RA 214.5, Dec +26.8, motion -1.05, -0.19 mas a year) crosses the stream LMS-1 but moves differently. Our color check had failed beforehand: 40 of 40 strips made of stars beside a known stream passed it, too. So by our own plan we did not look at the speeds of these stars. Anybody else can."
claim_type: null-result
kind: stellar-stream-search
hunt: new-stellar-streams
uat:
- Stellar streams
- Milky Way stellar halo
- Stellar kinematics
- Astrometry
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-28'
status: finding
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
viewer: figure
images:
  cutout: null
  figure: findings/assets/gaia-dr4-blind-stream-search-north/tracks.webp
  figure_caption: "The northern sky around the north pole; the rings are 0, 30 and 60 degrees of declination. Blue: tracks of our program that fit something known. Gray: published paths. Orange, dashed: the two tracks that stay open."
identifiers:
- "Open track 3 (middle RA 265.8, Dec +67.1)"
- "Open track 4 (middle RA 214.5, Dec +26.8)"
summary_rows:
- label: Answer
  value: "can't tell"
  dim: "two of six opened tracks fit nothing known; neither is a candidate"
- label: Known streams found blind
  value: "8 of 10"
  dim: "asked were 8; in the north 6 of 7"
- label: False tracks in shuffled skies
  value: "0.33 per 1,000 square degrees"
  dim: "a lower limit: shuffling wipes out wide clouds as well"
- label: Tracks that fit nothing known
  value: "9, where chance gives 1.8"
  dim: "three opened, six still closed"
- label: Color check
  value: "failed: 40 of 40 wrong strips passed"
  dim: "strips of stars beside the known stream LMS-1"
- label: What would decide
  value: "speeds of the stars"
  dim: "DESI DR1 has 6 stars of track 3 and 4 of track 4; we haven't looked"
reproduce:
  command: python3 findings/code/gaia-dr4-blind-stream-search-north/recount.py
  files:
  - path: findings/code/gaia-dr4-blind-stream-search-north/README.md
    label: Columns, and how to run the search
  - path: findings/code/gaia-dr4-blind-stream-search-north/tracks.csv
    label: The six tracks with ends, motions and all marks
  - path: findings/code/gaia-dr4-blind-stream-search-north/recount.py
    label: Counts the numbers of this page again from the tables
  - path: findings/code/gaia-dr4-blind-stream-search-north/search.py
    label: The blind search and the shape test
  - path: findings/code/gaia-dr4-blind-stream-search-north/demo.py
    label: Runs the search on three invented skies, without any data
  - path: findings/code/gaia-dr4-blind-stream-search-north/gaia_tile.py
    label: Loads one piece of sky from Gaia DR4
  - path: findings/code/gaia-dr4-blind-stream-search-north/placeholders.py
    label: Finds the paths in galstreams that hold 1 kiloparsec everywhere
  - path: findings/code/gaia-dr4-blind-stream-search-north/known-streams.csv
    label: Test 1, the twelve known streams
  - path: findings/code/gaia-dr4-blind-stream-search-north/shuffled-skies.csv
    label: Test 2, tracks in shuffled skies
  - path: findings/code/gaia-dr4-blind-stream-search-north/first-color-check.csv
    label: Test 3, first color check
  - path: findings/code/gaia-dr4-blind-stream-search-north/shape-test.csv
    label: Test 5, invented streams, clouds and clumps
  - path: findings/code/gaia-dr4-blind-stream-search-north/second-color-check.csv
    label: Test 6, second color check
  - path: findings/code/gaia-dr4-blind-stream-search-north/speed-test.csv
    label: Test 7, speeds of known streams
  repo: null
  data_inputs: "Gaia DR4 through GAVO (gaia.dr4lite); Pan-STARRS1 stacked objects (public copy at Amazon); DESI DR1 star speeds; galstreams 1.2 (github.com/cmateu/galstreams)."
credit:
  observed_by: "Gaia (ESA); Pan-STARRS1; DESI"
  found_by: "The known streams: Ibata and others (Gaia-11, C-24), Palau & Miralda-Escudé (tail of M68, Fjorm), Thomas and others (tail of M92), Yuan and others (LMS-1). An earlier search with the same release's faint stars: meizcorn on GitHub (16 to 21 December 2026). This search: @emrgnt-cmplxty, with a method that follows Ferguson & Shipp 2026."
data:
  survey: "Gaia DR4; Pan-STARRS1; DESI DR1"
  release: "Gaia Data Release 4; Pan-STARRS1; DESI Data Release 1"
  usage_rules: "Public data, with credit to each survey. Gaia: ESA Gaia mission, processed by DPAC. DESI DR1 is CC BY 4.0. Our tables and the picture: CC BY 4.0. Our programs: Apache 2.0."
known_check:
  date: '2026-12-28'
  sources:
  - "galstreams (Mateu 2023, arXiv:2204.10326), 215 of its 217 paths; Sagittarius was compared by a path from the paper below, Monoceros not at all"
  - "Ferguson & Shipp 2026 (arXiv:2612.11672), 18 proposed streams, and streams proposed from Euclid DR1 (arXiv:2612.13301) and by Via Machinae (arXiv:2509.08064)"
  - "Tails of 87 star clusters: StarStream (Chen and others 2025, arXiv:2510.14924)"
  - "Star clusters and small galaxies: Local Volume Database (Pace 2024, arXiv:2411.07424)"
  - "The Sagittarius stream (Antoja and others 2020)"
  - "Skydex, the hunt for new stellar streams: Serpens-24, CorBor-Serpens, Kshir-N1, the streams proposed by Piousvir Singh, and the searches that found no new stream"
  - "Added on 30 December 2026: meizcorn's gaia_DR on GitHub (github.com/meizcorn/gaia_DR), its search and its checks"
  result: "Tracks 3 and 4 fit none of these paths by place, motion and distance. Track 4 crosses LMS-1 with another motion. That doesn't show that nobody has seen them. One search with the faint stars of Gaia DR4, north and south, was online before ours: meizcorn's gaia_DR, 16 to 21 December 2026. None of its 22 long groups that fit no known stream lies on tracks 3 or 4. We read it only on 30 December 2026."
reported_to: "not yet"
---

## Plain-language summary

**We can't tell whether two star tracks in the northern sky are new star streams, and we call neither a candidate.** A star stream is what is left of a star cluster or a small galaxy that the Milky Way has pulled apart: a long, thin line of stars that move the same way. Our program looks for such lines in the newest data of the space telescope Gaia (DR4), without being told where the known ones are.

It found 8 of 10 known streams. It also reported 9 tracks that fit nothing known, where chance gives one or two. First we had counted 14. Five of these lie along known streams for which the public stream list holds a stand-in instead of a distance, and our program had taken it for real.

Six of the 14 lie in the area we had planned to open. Three are known streams, one is the crowd around a star cluster, two stay open. Our check by color had failed before we opened them. The speeds of these stars could decide it, but our plan, written before the tests, said that we don't look at them if this check fails. We keep to that, because whoever tries one test after another will at some point find one that fits by luck. **Anybody else is free to look.** The other eight tracks lie outside that area. They stay closed, and we haven't looked where they are.

**We weren't the first to search here with these data.** meizcorn had put such a search online about a week before us. None of its groups that fit nothing known lies on our two open tracks.

For others who search, the useful parts may be the program with its hit rate, and two warnings: colors couldn't tell a stream from the stars beside it, and 85 of 217 paths in the public stream list hold a distance of 1 kiloparsec, by our reading a stand-in for "not given".

## The six tracks

| Track | Middle (RA, Dec) | Ends | Motion, mas a year (RA, Dec) | Strength | Extra stars | What it is |
|---|---|---|---|---:|---:|---|
| 1 | 251.2, +66.5 | 230.6, +76.4 to 259.6, +55.5 | -6.20, +4.59 | 16.7 | 60 | fits the stream **Gaia-11** |
| 2 | 268.8, +66.6 | 297.3, +64.9 to 242.4, +63.0 | +4.32, +0.75 | 13.1 | 24 | fits the stream **Fjorm**, the tail of the star cluster M68 |
| **3** | 265.8, +67.1 | 226.4, +73.4 to 284.6, +55.7 | +0.67, -2.44 | 11.2 | 88 | **open**, perhaps a piece of the Milky Way's outer disk |
| **4** | 214.5, +26.8 | 205.8, +14.9 to 225.2, +38.1 | -1.05, -0.19 | 9.1 | 45 | **open**, crosses the stream LMS-1 but moves differently |
| 5 | 266.6, +48.3 | 276.6, +53.2 to 258.4, +42.7 | -6.24, -0.35 | 20.2 | 87 | no track: nearly all extra stars crowd around the star cluster **M92** |
| 6 | 143.4, +35.7 | 141.0, +26.9 to 146.5, +44.4 | +0.70, -0.54 | 10.4 | 47 | fits the stream **C-24** |

"Strength" says how far a track stands out from the sky beside it; we asked for 9. "Extra stars" are those beyond what the sky beside it lets one expect. 1 mas is a thousandth of an arcsecond.

**Track 3** moves like the disk of the Milky Way, within 60 km/s, about 4 kiloparsecs above its plane (1 kiloparsec = 3,260 light-years). Its shape can't be judged, because less than half of the sky beside it was loaded. Its colors speak rather against a stream. It comes out at the nearest distance the program tries, 7.9 kiloparsecs, so it may be nearer. It passes some 4 degrees north of Kshir-N1, a spur that Joshua Wolk [proposed here](https://skydex.org/gaia-dr4-23-stream-kinks-and-kshir-n1), but it isn't the same: that spur moves with the stream Kshir, about 6.7 mas a year, track 3 only 2.5.

**Track 4** is thin. Its colors pass, which says little after the failed check. It is about 16 kiloparsecs away if it is real. It is no candidate only by a narrow rule: its strength falls from 9.1 to 5.6 when the stars of all known streams are taken out. LMS-1, which it crosses, moves 1.3 to 1.5 mas a year differently, about 100 km/s at that distance. Its motion is close to that of the Sagittarius stream, whose path runs at a right angle to it, 9 degrees beyond its southern end. That explains nothing yet.

## How good is the search?

The program asks for stars that move the same way, have fitting Gaia colors for one distance and lie along a strip. It read 9.1 million Gaia stars down to magnitude 20.9, on 5,492 square degrees around twelve known streams, three of them in the south. Every mark was written down before its test ran.

| Test | Asked | Outcome |
|---|---|---|
| 1. Known streams found | 8 of 10 | **8.** Passed with nothing to spare. In the north 6 of 7. Missed: the tail of M92 and Jhelum |
| 2. False tracks in 12 shuffled skies | at most 1 per 1,000 square degrees | **0.33.** Passed |
| 3. First color check | keep 5 of 6 known streams, throw out 90 of 120 wrong ones | **Missed.** It threw out all 120 wrong ones and all 6 real ones |
| 4. Tracks that fit nothing known | at most twice what chance gives | **Missed.** 9, where chance gives 1.8 |
| 5. Shape: thin strip, cloud or clump? | at least 85 in 100 thin ones, at most 10 in 100 others | **Passed.** Called thin: 104 of 105 invented streams, 0 of 57 clouds, 9 of 103 round clumps |
| 6. Second color check | 4 of 5 known streams, at most 10 in 100 wrong strips | **Missed.** 4 of 5 passed, but so did 40 of 40 wrong ones |
| 7. Speeds of known streams (DESI) | at least 4 of 6 right, at most 1 wrong | **Passed.** 5 within 25 km/s, none wrong, one with too few stars |

The ten streams of test 1: Kshir, the tails of M3 and NGC 5466, Orphan-Chenab, Specter (just, 9.1), Achelous, ATLAS-Aliqa Uma and Phoenix were found, the tail of M92 and Jhelum weren't. The program had noticed these two as well, but each just missed one of our conditions. C-19 and Gaia-12 were found, too, but don't count, because the program finds too few invented copies of them. Two things make 8 of 10 less than it seems. We had picked streams that are clear enough to find. And ten is a small number: a program that finds only two thirds of such streams would still reach 8 about 3 times in 10.

## Two warnings for others who search

**Colors alone don't back a stream.** Our second check asked with Pan-STARRS whether the extra stars have the colors of one old group at one distance. We asked for 1.5 sigma (sigma says how far a result lies above chance). The five known streams got 1.3 to 8.7, and four of them passed. Then we built 40 strips from the stars *beside* the stream LMS-1. All 40 passed, with 5.3 to 9.4 sigma; LMS-1 itself has 5.5. Strips from shuffled skies gave no warning: 0 of 16 passed. The 40 are draws from one place, not 40 places. There the check seems to say "far, old stars" and not "a stream"; we haven't tested that reading. Whoever backs a stream with colors should try strips beside known streams first.

**In the list galstreams, a distance of 1 kiloparsec seems to mean "not given".** That is our reading: we found no note in the list, its paper or its programs that explains the number. In version 1.2, 85 of the 217 paths have it at every point: all those from Ibata and others 2024. The stream Kshir, for example, has 1 there, and about 11 in an older path. The list needs some distance for every path, but this stand-in is easy to miss. Only 9 of the 85 hold exactly 1.0, the other 76 numbers like 1.0000000000000002. And the list's own mark says for 17 of the 85 that no distance is there, for the other 68 that one is. Our program tested for "equal to 1" and so missed the 76. For three of these we had distances from papers; the other 73 were taken to lie far too near. That is how five tracks along known streams became "other tracks" for us, 1, 2 and 6 among them. We should have looked at the numbers first. The list is a great help, and we thank its author.

## What speaks against it

- **Something real is behind most of the 9 tracks, but it needn't be a thin stream.** Shuffling wipes out wide clouds of old stars, too. So 1.8 is a lower limit for false alarms.
- **"Fits something known" can be luck,** but hardly here. A strip at a random place fits one of our lists in 18 of 100 cases. A fit as close as that of tracks 1 and 2 never came up in 400 random places, one like track 6 in 3 of 100, one like track 5 in 2 of 100.
- **Tracks 1 and 6 run beyond the published ends** of their streams. Whether the streams do, we can't say.
- **We saw only a third of the north:** 3,760 of some 10,900 square degrees that Ferguson and Shipp's search, with its deep pictures from the ground, left out.
- **We had expected at least one candidate** and wrote that down before. That was wrong.
- AI agents did all the work. Another one, which hadn't worked on it, checked our numbers against the files. The search wasn't repeated blind, and no astronomer has checked it.

## What would settle it

- **The speeds.** Stars of one stream share one speed. DESI's first release has a speed for 6 stars of track 3 and 4 of track 4; the Sloan survey may have more. We don't look, for the reason given at the top. Two readers of our plan, also AI agents, said that a new study of ours on the speeds would only be a way around it. Whoever tries should first show that strips beside at least three known streams don't share a speed more often than 1 in 20 times.
- **Track 3:** load the sky beside it, then judge its shape.
- **Track 4:** deeper pictures. A real stream should grow stronger, a chance strip won't.

## Who saw it before

All the known objects were found by others: Gaia-11 and C-24 by Ibata and others ([2021](https://arxiv.org/abs/2012.05245), [2024](https://arxiv.org/abs/2311.17202)), LMS-1 by [Yuan and others](https://arxiv.org/abs/2007.05132), the tail of M68 by [Palau and Miralda-Escudé](https://arxiv.org/abs/1905.01193), that of M92 by [Thomas and others](https://arxiv.org/abs/2009.04487), among others. The method follows [Ferguson and Shipp 2026](https://arxiv.org/abs/2612.11672), who proposed 18 streams in the south. They had colors from deep pictures; our program has only Gaia's. The published paths come from [galstreams](https://arxiv.org/abs/2204.10326) (Mateu 2023), star clusters and small galaxies from the [Local Volume Database](https://arxiv.org/abs/2411.07424) (Pace 2024).

The north has been searched before, with older Gaia data: STREAMFINDER (Ibata and others 2024) and Via Machinae ([2023](https://arxiv.org/abs/2303.01529), [2025](https://arxiv.org/abs/2509.08064), [2026](https://arxiv.org/abs/2612.27468)). With Gaia DR4, searches here on Skydex by SinatrasC found no new stream among stars with a full motion ([near](https://skydex.org/gaia-dr4-inner-halo-6d-retrograde-streams-null), [far](https://skydex.org/gaia-dr4-outer-halo-6d-streams-null)), [pulsating stars](https://skydex.org/gaia-dr4-rrl-outer-halo-streams-null) and [stars with DESI speeds](https://skydex.org/desi-dr1-gaia-dr4-faint-halo-streams-census-null). Piousvir Singh [searched closer to the Milky Way's plane](https://skydex.org/gaia-dr4-lyra-centaurus-aquarius-halo-structures), with pulsating stars, motions and colors. The streams proposed there lie more than 25 degrees from tracks 3 and 4.

**Farther from the plane one search with DR4's faint stars was online before ours:** meizcorn's [gaia_DR](https://github.com/meizcorn/gaia_DR), uploaded from 16 to 21 December 2026. It takes the stars more than 30 degrees from the plane, in the north and in the south, and [looks for groups that move alike](https://github.com/meizcorn/gaia_DR/blob/main/docs/anomaly.md). Color comes later, as [one of several checks](https://github.com/meizcorn/gaia_DR/blob/main/docs/vetting.md). It judged 42.7 million stars and saw 31 of 69 known streams. 22 long groups fit no known stream, 8 of them north of the celestial equator. One is left after the checks, a little south of it (RA 346.8, Dec -9.7), and the page asks for more tests before anybody calls it a new stream.

**None of the 22 groups lies on track 3 or 4.** The nearest one is 5 degrees beside track 3, moves differently and failed a check there. That neither backs our two tracks nor speaks clearly against them: that search misses more than half of the known streams, and only a little more than half of track 3 lies in its area (track 4 does in full). We read the page only on 30 December 2026.

## Reproduce

`recount.py` counts the numbers in the tables above again and needs only Python. `demo.py` runs the whole search on three invented skies in about a minute, without any data. `search.py` with `gaia_tile.py` runs it on the real sky. The color and speed checks need large tables and aren't attached; their results are.

## Corrections

- 2026-12-30: **Another search with the faint stars of Gaia DR4 was online before ours.** We had written that we knew of none this far from the Milky Way's plane. meizcorn's gaia_DR went online on GitHub from 16 to 21 December 2026, about a week before this entry. We had looked in papers, in lists of streams and on Skydex, but not for searches on GitHub. We read it only on 30 December. For the same reason we no longer write that no search of this kind has covered some 10,900 square degrees of the north. We can say that only of Ferguson and Shipp's search. No number of ours changed.

Made with AI agents. No journal has reviewed it.
