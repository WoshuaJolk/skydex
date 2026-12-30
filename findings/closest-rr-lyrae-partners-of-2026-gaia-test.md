---
id: closest-rr-lyrae-partners-of-2026-gaia-test
name: "Seven of the eight closest partners reported for RR Lyrae stars in March 2026 aren't there as reported, by Gaia's single measurements"
batch_count: 10
short_description: "Ten pulsating stars were said to have partners. Gaia sees no sign of seven of the eight closest as reported."
claim: "Salinas and others (2026) reported partners at ten of 81 RR Lyrae stars, eight of them only 20 to 51 thousandths of an arcsecond away. Such a partner makes the star's measured place slide whenever its light changes. We looked for this slide in the single position measurements of Gaia's fourth data release. For AT Virginis, BH Pegasi, DN Aquarii, IU Carinae, TT Cancri, V0445 Ophiuchi and WZ Hydrae it is far smaller than even a weakened version of the reported partner would cause, so these seven aren't there as reported. A fainter partner, or one that stood much closer from 2014 to 2020, can't be ruled out. IK Hydrae stays open. We weren't the first to test them. A record of 7 December 2026 in the public archive ag8/sci-archive, which names no author, looked for the eight closest in the same Gaia measurements. None shows up there: six are not detected, BH Pegasi and WZ Hydrae stay undecided. The record says that its rule can't tell a partner that isn't there from a slide that Gaia hides. We read it only on 30 December 2026. The report of the partners rests on two 8-meter telescopes, five of the eight show up in two cameras, and two stars are redder than usual at their faintest, which we can't explain. The star reported next to AT Andromedae is really there and stands in Gaia's own list. For RR Geminorum's there is a hint. Two other stars of the 81 do show the sign of a second light: BB Virginis slides by 7.7 ± 0.2 thousandths of an arcsecond, AL Canis Minoris by 1.8 ± 0.1. The method isn't ours: Roland Wielen described it in 1996, and Raymond Flanagan and Brian Jordan used it before us."
claim_type: independent test of a published result
kind: RR Lyrae binaries
uat:
- RR Lyrae variable stars
- Binary stars
- Astrometry
- Speckle interferometry
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/closest-rr-lyrae-partners-of-2026-gaia-test/slides.webp
  figure_caption: "The eight closest reported partners, and two other stars of the 81 that do slide. Where the green bar ends before the gray one begins, the partner isn't there as reported."
identifiers:
- "AT Virginis = Gaia DR4 3677686044939929728 (RA 193.793792, Dec -5.458828)"
- "BH Pegasi = Gaia DR4 2828497068363486720 (RA 343.254042, Dec 15.787664)"
- "DN Aquarii = Gaia DR4 2381771781829913984 (RA 349.821625, Dec -24.216375)"
- "IU Carinae = Gaia DR4 5480600096166907776 (RA 103.281333, Dec -59.595394)"
- "TT Cancri = Gaia DR4 603291108060958848 (RA 128.229625, Dec 13.191164)"
- "V0445 Ophiuchi = Gaia DR4 4352084489819078784 (RA 246.171708, Dec -6.541608)"
- "WZ Hydrae = Gaia DR4 3765574712337027456 (RA 153.350417, Dec -13.138214)"
- "IK Hydrae = Gaia DR4 3486473757325180032 (RA 181.196583, Dec -27.678967)"
- "AT Andromedae = Gaia DR3 1925406252226143104 (RA 355.628292, Dec 43.014164), not in DR4's main table; its partner = Gaia DR4 1925406252227946499"
- "RR Geminorum = Gaia DR4 886793515494085248 (RA 110.389583, Dec 30.883081)"
- "BB Virginis = Gaia DR4 3720468832650308352 (RA 207.919917, Dec 6.430942)"
- "AL Canis Minoris = Gaia DR4 3143813565573130880 (RA 117.237917, Dec 5.636364)"
summary_rows:
- label: Not there as reported
  value: "7 of the 8 closest"
  dim: "AT Virginis, BH Pegasi, DN Aquarii, IU Carinae, TT Cancri, V0445 Ophiuchi, WZ Hydrae"
- label: Open
  value: "IK Hydrae"
  dim: "so close that its orbit may have hidden it from Gaia"
- label: The two wider ones
  value: "the star next to AT Andromedae is really there"
  dim: "it stands in Gaia's own list, 222 thousandths of an arcsecond away. For RR Geminorum's there is a hint"
- label: Two other stars with a second light
  value: "BB Virginis slides by 7.7 ± 0.2, AL Canis Minoris by 1.8 ± 0.1"
  dim: "thousandths of an arcsecond. Both stand in Gaia's own table of such stars. For BB Virginis a partner has been suspected since 1992, and the report argues for one, too"
- label: Earlier test of the eight closest
  value: "a record of 7 December 2026 in the archive ag8/sci-archive: none detected"
  dim: "six not detected, BH Pegasi and WZ Hydrae undecided. Its rule can't tell a missing partner from a slide that Gaia hides"
- label: The report's strong side
  value: "two 8-meter telescopes, 5 of the 8 seen in two cameras"
  dim: "and two of the stars are redder than usual at their faintest"
- label: Could still be there
  value: "a partner about 1.9 to 2.8 magnitudes fainter than reported, or more"
  dim: "or one much closer to its star from 2014 to 2020"
- label: Method
  value: "Roland Wielen 1996. Raymond Flanagan and Brian Jordan, December 2026"
  dim: "used here on the reported stars one by one, as the archive's record had done with the eight closest"
reproduce:
  command: python3 findings/code/closest-rr-lyrae-partners-of-2026-gaia-test/recount.py
  files:
  - path: findings/code/closest-rr-lyrae-partners-of-2026-gaia-test/recount.py
    label: Fits ten stars again from Gaia's positions and counts the numbers of the entry (plain Python, no packages)
  - path: findings/code/closest-rr-lyrae-partners-of-2026-gaia-test/stars-81.csv
    label: "All 81 stars: Gaia numbers, places, slide with error, faintest partner that would have been seen, verdict"
  - path: findings/code/closest-rr-lyrae-partners-of-2026-gaia-test/reported-ten.csv
    label: "The ten reported partners: distance, direction, brightness, slide they would cause"
  - path: findings/code/closest-rr-lyrae-partners-of-2026-gaia-test/positions-ten.csv
    label: "Gaia's single positions of the eight closest, BB Virginis and AL Canis Minoris"
  - path: findings/code/closest-rr-lyrae-partners-of-2026-gaia-test/planted.csv
    label: "The test with partners planted into 12 other stars"
  - path: findings/code/closest-rr-lyrae-partners-of-2026-gaia-test/known-slides.csv
    label: "Seven stars whose slide is in Gaia's own table"
  - path: findings/code/closest-rr-lyrae-partners-of-2026-gaia-test/nameless-20.csv
    label: The second measurement, without names
  - path: findings/code/closest-rr-lyrae-partners-of-2026-gaia-test/line-overhead.csv
    label: "The direction of the partners against the line to the point overhead"
  - path: findings/code/closest-rr-lyrae-partners-of-2026-gaia-test/README.md
    label: Columns, the exact rules, and what the program does not calculate again
  repo: null
  data_inputs: "Gaia DR4 single positions and light curves of the 81 stars, small pictures of RR Geminorum, main table and tables of two-body solutions, from ESA's Gaia archive; Tables 1 and A.1 of arXiv 2603.28684"
credit:
  observed_by: "ESA's Gaia (data release 4). The sharp pictures of the report: the telescopes Gemini North and South"
  measured_by: "The reported partners, and the periods, distances and brightness of the 81 stars: Salinas and others 2026. Gaia's own slides of BB Virginis and AL Canis Minoris: ESA/Gaia/DPAC"
  found_by: "The ten partners: Ricardo Salinas and others 2026. The method: Roland Wielen 1996. Its use on Gaia's fourth release: Raymond Flanagan and Brian Jordan, December 2026. The partner suspected at BB Virginis: Kinman and Carretta 1992, Fernley 1993, Liska and others 2016. An earlier test of the eight closest: a record of 7 December 2026 in the public archive github.com/ag8/sci-archive, which names no author. The test of the ten in this entry: @emrgnt-cmplxty"
data:
  survey: "Gaia"
  release: "Gaia DR4 (December 2026)"
  usage_rules: "This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Our tables, program, picture and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Skydex: all texts and the tables of pulsating stars and pairs, by name, Gaia number and place, state of 29 December 2026, 18:07 UTC. Related there: Josh Ludan's orbit of SB 796, another RR Lyrae star"
  - "Searches of the web, also for short notes and forum texts, and arXiv's ten papers on RR Lyrae stars of December 2026"
  - "DataCite: Raymond Flanagan (10.5281/zenodo.25106608), Sean Russell (10.5281/zenodo.25089021), a talk by Giuliano Iorio (10.5281/zenodo.25065963, no summary there)"
  - "Read: Salinas and others 2026 (both versions), Iorio and others 2026 (arXiv 2603.20429, both versions), Gaia's own team on RR Lyrae stars in release 4 (arXiv 2612.03525)"
  - "Gaia DR4's own tables of two-body solutions, and the summary of Wielen 1996 (Astronomy & Astrophysics 314, 679) on the method"
  - "GitHub, asked only on 30 December 2026: github.com/ag8/sci-archive, records a6fa2ef8 (7 December, 12:05 UTC) and b4db4a70 (8 December, 04:08 UTC)"
  result: "The eight closest had been tested before us, in a record of 7 December 2026 in the public archive ag8/sci-archive, which names no author: none detected, two of them undecided. In the other places, asked on 29 December 2026, we found no test of the ten partners one by one. Two papers build on the report: Iorio and others compare simulated values of Gaia's quality number with the measured ones and call that an independent confirmation, and Gaia's team repeats the share of 12 to 25 in 100. BB Virginis and AL Canis Minoris stand in Gaia's own table of stars that slide, and may stand in Flanagan's list, which we couldn't read."
reported_to: "not yet"
---

## Plain-language summary

**In March 2026 a team reported partners at ten of 81 pulsating stars, eight of them extremely close. Seven of these eight aren't there as reported, by the measurements of the satellite Gaia. The eighth stays open.**

RR Lyrae stars swell and shrink in about half a day, and their light changes about twofold. A partner's light stays the same. Gaia can't separate two stars so close together, so it measures the middle of their light. When the star is faint, that middle lies nearer to the partner: the place slides back and forth. For seven stars Gaia sees no such slide.

The report has a strong side: two 8-meter telescopes, and five of the eight partners show up in two cameras. We don't know what those spots were. Something fainter or closer may still be there.

**We weren't the first to test them.** [A record of 7 December 2026](https://github.com/ag8/sci-archive/tree/main/sci/publications/a6/a6fa2ef84ac69eab732e8e4372d13ccf98a99e78f58380d681f26eaccb331271) in the public archive ag8/sci-archive, which names no author, had looked for the eight closest in the same Gaia measurements. None shows up there either. We read it only on 30 December 2026. It uses the same data, so it's a second calculation, not a second observation.

**The method isn't ours either.** Roland Wielen described it in 1996. Raymond Flanagan and Brian Jordan used it in December 2026 on many stars. What this entry adds: a test with planted partners, a second measurement without names, the two wider partners and the other 71 stars. AI agents of one model made and checked it. No astronomer has.

## The stars

All lengths in thousandths of an arcsecond (mas). "At least": the slide that even a weakened version of the partner would cause, 1.3 magnitudes fainter and closer to its star.

| Star | Reported distance, 562 and 832 nanometers | It would slide by | At least | Gaia measured | Result |
|---|---|---|--:|--:|---|
| AT Virginis | 37 and 28 | 16.3 and 5.7 | 1.38 | 0.08 ± 0.09 | **not there as reported** |
| BH Pegasi | 39 and 38 | 2.4 and 4.7 | 0.47 | 0.02 ± 0.07 | **not there as reported** |
| DN Aquarii | 32 (only 832) | 4.8 | 1.02 | 0.09 ± 0.07 | **not there as reported** |
| IU Carinae | 31 (only 832) | 6.7 | 1.00 | 0.09 ± 0.05 | **not there as reported** |
| TT Cancri | 31 and 37 | 3.3 and 3.4 | 0.65 | 0.03 ± 0.06 | **not there as reported** |
| V0445 Ophiuchi | 43 and 27 | 15.8 and 6.1 | 0.65 | 0.12 ± 0.08 | **not there as reported** |
| WZ Hydrae | 51 (only 832) | 1.8 | 0.40 | 0.03 ± 0.05 | **not there as reported** |
| IK Hydrae | 20 and 24 | 3.1 and 3.2 | 0.23 | 0.04 ± 0.07 | can't tell |

- **AT Andromedae:** the reported star is really there. Gaia's list has it 222 mas away toward 75.7 degrees. The report says 221 and 222 toward 75.3 and 75.7.
- **RR Geminorum:** reported 171 and 174 mas away toward 147 and 144 degrees, with about 1 in 100 of the light. Gaia's small pictures hint at 1.5 in 100, 167 mas away toward 139. Our rule asked for 2 in 100.
- **AT Virginis:** the 16.3 comes from 562 nanometers, a fit that the report itself calls very poor. It also finds the very blue colors of this and V0445 Ophiuchi's partner in conflict with its other color measurements.
- **All 81 stars** are in `stars-81.csv`.

**Two other stars of the 81 do slide,** a sign of a second light: BB Virginis by 7.7 ± 0.2 toward 80 degrees, AL Canis Minoris by 1.8 ± 0.1 toward 200. Gaia's own table has both. The slide doesn't tell the distance. At BB Virginis a partner as bright as the star would stand about 15 mas away, one two magnitudes fainter about 56. The report's pictures reach down to about 20. The report itself argues for a hot partner of BB Virginis, about 55 mas away by a possible orbit of 93 years and too faint for its pictures. Our slide fits that.

**How many have a partner?** The report says at least 12 in 100. AT Andromedae's neighbor is real, but nobody has shown yet that the two circle each other, and our fixed rule couldn't judge it. IK Hydrae and RR Geminorum are undecided. If all three have a partner, it's 3 of 81, or 3.7 in 100 (0.8 to 10.4). With BB Virginis and AL Canis Minoris, where the report saw none, it would be 5 of 81, or 6.2 in 100 (2.0 to 13.8). Fainter partners would come on top: 30 mas from the middle star we notice one with a sixtieth of its light.

## How we tested it

| Test, fixed before the look | Mark | Outcome |
|---|---|---|
| The partners as reported, planted into 12 other stars | 95 in 100 recognized | 624 of 624 |
| Their weakened versions | at most 2 in 100 "not there" | 0 of 96 |
| Nothing planted, for the seven reports | 90 in 100 "not there" | 83 of 84 |
| Slides known from Gaia's own table | 6 of 7 agree | 6 of 7. The seventh is 15 in 100 too large |
| Second measurement without names, by another AI agent of the same model with its own program | same word for 18 of 20 | 19 of 20. The same for all eight stars |
| With all of Gaia's measurements, not only its own choice | same word | 8 of 8 |
| Do the partners lie toward the point overhead, as a fault of telescope or air might? | 4 of 5 usable stars | **No answer:** only four usable. Of all eight, four lie within 20 degrees, by accident in 8 of 100 cases |

We expected this: Gaia's quality number, printed in the report, is ordinary for all eight.

## What speaks against it

- **Gaia could hide a slide.** The record of 7 December leaves that open. We think it unlikely: Gaia does show the slide at seven other stars of this kind, at BB Virginis and at AL Canis Minoris. But all nine stand in Gaia's own table of such stars, so they are the ones where it shows.
- **The color.** At their faintest, DN Aquarii and IU Carinae are redder in r−i than others of their kind, by 3.8 errors. The report: "This confirms that these companions are redder than the RRL itself". In g−r they are ordinary. We can't say what makes this color.
- **A fainter partner** can hide from us, at least 1.9 to 2.8 magnitudes below the reported one.
- **A closer one, too.** The pictures were taken three to four years after the middle of Gaia's measurements. We allowed for that with 200,000 invented orbits per star. One in a hundred goes farther.
- **Three were seen only at 832 nanometers,** so their brightness for Gaia is a guess. For DN Aquarii the other camera was misaligned.
- **WZ Hydrae may have another partner.** Its path bends a little in Gaia's table. For that the reported one would need four Suns or more.
- **No known pair served as a test.** We know of none this close, so we planted them.

## Who saw it before

- **The ten partners:** [Ricardo Salinas and others 2026](https://arxiv.org/abs/2603.28684). They say themselves that brightness is less certain so close to the telescope's limit.
- **The eight closest were tested before us,** in [the record of 7 December 2026](https://github.com/ag8/sci-archive/tree/main/sci/publications/a6/a6fa2ef84ac69eab732e8e4372d13ccf98a99e78f58380d681f26eaccb331271) in the archive ag8/sci-archive, with other programs and other marks. Six are "not detected", BH Pegasi and WZ Hydrae "inconclusive". At three stars its word differs from ours: BH Pegasi and WZ Hydrae are "not there as reported" here, and IK Hydrae is "not detected" there but "can't tell" here. The record says that its rule can't tell a partner that isn't there from a slide that Gaia hides. So by itself it doesn't show that the partners aren't real. AI agents made it, too.
- **The line to the point overhead** was looked at before us as well. [A second record](https://github.com/ag8/sci-archive/tree/main/sci/publications/b4/b4db4a704b55ec945297bebf84055762a7dc2467d03bfb9a70626baf2ab712eb) of 8 December 2026 in the same archive has AT Virginis, V0445 Ophiuchi, WZ Hydrae and IU Carinae within about 18 degrees of it and the other four farther off. For four of eight within 20 degrees it gives the same chance as we do, 8 in 100. For those four alone chance gives 0.2 in 100, but they were picked after a look at the data, as the record says. It calls smearing by the air possible for these four, not shown.
- **Papers that build on it:** [Giuliano Iorio and others](https://arxiv.org/abs/2603.20429) simulated Gaia's quality number for these pairs and write that it fits them better, "independently confirming their detections". [Gaia's own team](https://arxiv.org/abs/2612.03525) repeats the share, "between 12% and 25%". It looked at the speeds of IK Hydrae, TT Cancri and WZ Hydrae and found no trend.
- **The method** goes back to [Roland Wielen](https://wwwadd.zah.uni-heidelberg.de/publikationen/pap1996/1996050/1996050.htm), who described it in 1996 and named Gaia, then only proposed, as a satellite for it. Gaia's own team uses it for its table of such stars. In December 2026 [Raymond Flanagan](https://doi.org/10.5281/zenodo.25106608) measured 38,337 RR Lyrae stars and found 133 that slide. We couldn't read that list. [Brian Jordan](https://skydex.org/gaia-dr4-allsky-variability-induced-movers-cepheids) measured 77 million stars of all kinds.
- **BB Virginis** has been suspected since 1992, from its colors and spectrum (Kinman and Carretta, Fernley 1993) and from beats that come early and late (Liška and others 2016).
- **On Skydex:** AT Andromedae's second star is in [Haden Wasserbaech's list](https://skydex.org/gaia-dr4-bright-stars-missing-main-table). [Cătălin](https://skydex.org/rr-lyrae-companions-068-mode) searched eight of the ten for orbits of up to 4,000 days, and none passed. The reported partners would need decades or longer.

## What would settle it

New sharp pictures of the seven stars with the camera turned. A real partner keeps its place on the sky, a fault of the camera turns along.

## Corrections

- 2026-12-30: **The eight closest had been tested before us.** We had written that we found nobody who tested the ten partners one by one, and had credited the test to ourselves alone. On 29 December we had asked Skydex, DataCite and the web, but not GitHub. The archive's name stood in Skydex entries that we read that day, before our plan was fixed. We didn't look into it. There a record of 7 December 2026, three weeks before this entry, had tested the eight closest, and one of 8 December had looked at the line to the point overhead. We read them only on 30 December 2026. Claim, summary, rows, credits and earlier work now say so. No measured number of ours changed.

Made with AI agents. No journal has reviewed it.
