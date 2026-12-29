---
id: ten-stars-in-desi-quasar-list
name: "At least ten entries in DESI's big list of quasars are stars of our own Milky Way"
batch_count: 10
short_description: "Ten entries in DESI's list of quasars move and have a star's light. Four were known as stars of some kind before."
claim: "At least ten entries in the quasar list of DESI's first data release are stars of our own Milky Way. Gaia's fourth release sees something move at 69 of the 561,305 places that it can judge. An AI session without names or redshifts looked at 60 of these spectra and called eleven a star. One, J1920+6158, was taken back because of leftover moonlight in its spectrum. Counted for all 69, that is about 1 in 49,000 (1 in 27,000 to 102,000), a lower limit: with two erupting stars of Inight and others that escaped our rule, the list holds at least twelve. Known before were RZ Leonis and ASASSN-18qf (erupting stars), J0207-0141 (probably one) and J1012+4435 (a white dwarf with calcium). For five the lists we asked name no kind of star; one of them, J1123-0254, is probably a white dwarf. DESI's main program calls six of the ten 'galaxy'. At 40 more of the 60 the quasar is real, and a star or a second Gaia source stands in front of it or beside it, no more often than accident allows. DESI's own team had counted 27 stars among 2,743 'quasars' of another part of the release."
claim_type: archival candidates
kind: stars listed as quasars
uat:
- Quasars
- Proper motions
- Cataclysmic variable stars
- Redshift surveys
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/ten-stars-in-desi-quasar-list/spectra.webp
  figure_caption: "DESI's light of three of the ten stars and of a real quasar, split by color. In the stars, hydrogen and calcium stand at the same colors as on Earth."
identifiers:
- RZ Leo
- ASASSN-18qf
- SDSS J020712.71-014116.2
- SDSS J101217.24+443529.1
- PB 6842
- Gaia DR4 3799290858445023488
- Gaia DR4 4547565317794407424
- Gaia DR4 2494386992562185088
- Gaia DR4 808936302560071040
- Gaia DR4 2514084532920584576
- Gaia DR4 1122189849668170240
- Gaia DR4 2610599972844275968
- Gaia DR4 3186852230255752448
- Gaia DR4 4409157389637060736
- Gaia DR4 3790483770307489411
summary_rows:
- label: Stars
  value: "at least 10"
  dim: "eleven by the nameless look, one taken back (moonlight in its spectrum)"
- label: Share
  value: "1 in 49,000 (1 in 27,000 to 102,000)"
  dim: "of the 561,305 places that Gaia can judge; a lower limit. With two that our rule missed the list holds at least twelve"
- label: Something moves
  value: "69 places, 60 of them looked at"
  dim: "11 star, 20 star and quasar together, 29 quasar"
- label: Known as a kind of star before
  value: "4 of the 10"
  dim: "RZ Leonis, ASASSN-18qf, J0207-0141 (probably), J1012+4435; for J0219+0258 there is a candidate from 2013"
- label: Kind in none of the lists asked
  value: "5 of the 10"
  dim: "one of them, J1123-0254, is probably a white dwarf"
- label: DESI's main program
  value: "says galaxy for 6 of the 10"
  dim: "column SPECTYPE"
- label: Motion measured a second time
  value: "6 of the 10"
  dim: "from the ground, without names; three 'can't tell', and at J1123-0254 the pictures show mostly a brighter neighbor"
- label: Counted before us
  value: "27 stars among 2,743 'quasars'"
  dim: "DESI's own team, 2025, in the backup program, which isn't in the part of the list that we used"
reproduce:
  command: python3 findings/code/ten-stars-in-desi-quasar-list/recount.py
  files:
  - path: findings/code/ten-stars-in-desi-quasar-list/recount.py
    label: "Counts the numbers of the entry again and looks up a place, a number or one of the ten names"
  - path: findings/code/ten-stars-in-desi-quasar-list/stars-10.csv
    label: "The ten stars: DESI and Gaia numbers, places, motions, what the lists say"
  - path: findings/code/ten-stars-in-desi-quasar-list/movers-69.csv
    label: All 69 places where Gaia sees something move
  - path: findings/code/ten-stars-in-desi-quasar-list/words-150.csv
    label: The words for the 150 nameless spectra, with what each one was
  - path: findings/code/ten-stars-in-desi-quasar-list/second-measurement-39.csv
    label: The motions measured again from the ground, 39 places
  - path: findings/code/ten-stars-in-desi-quasar-list/erupting-stars-5.csv
    label: The five erupting stars of Inight and others that stand in the list
  - path: findings/code/ten-stars-in-desi-quasar-list/counts-425.csv
    label: Counts for each of the 425 questions to Gaia
  - path: findings/code/ten-stars-in-desi-quasar-list/accident.csv
    label: How many moving stars stand beside the quasars
  - path: findings/code/ten-stars-in-desi-quasar-list/README.md
    label: Columns, the rule, and what the program does not calculate again
  repo: null
  data_inputs: "DESI DR1: quasar list QSO_cat_iron_cumulative_v0.fits, spectra through SPARCL at NSF NOIRLab. Gaia DR4, table of all sources, ESA. Fermi's list 4LAC-DR3, VizieR. Second measurement: Pan-STARRS, Sloan Digital Sky Survey, Dark Energy Camera, older plates."
credit:
  observed_by: "Dark Energy Spectroscopic Instrument (DESI), first release; ESA's satellite Gaia, fourth release"
  measured_by: "DESI (spectra, redshifts, the quasar list); ESA/Gaia/DPAC (motions)"
  found_by: "Stars among DESI's quasars before us: Dey and others 2025. Three of the ten as erupting stars in DESI's spectra: Inight and others 2026. J1012+4435 as a white dwarf: Eisenstein and others 2006. J0219+0258 as a candidate pair: Rebassa-Mansergas and others 2013. The search by motion in this list: @emrgnt-cmplxty"
data:
  survey: "DESI; Gaia; Fermi"
  release: "DESI DR1 (2025); Gaia DR4 (December 2026); 4LAC-DR3 (2022); all public"
  usage_rules: "This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI), and services of the Astro Data Lab and SPARCL at NSF NOIRLab. This work has made use of data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium. It used the DESI Legacy Imaging Surveys, release 9, SIMBAD and VizieR (CDS, Strasbourg) and the International Variable Star Index (AAVSO). Our tables, picture and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Skydex: all texts and tables, by place, Gaia number and name"
  - "SIMBAD (its copy in South Africa) and the papers it names"
  - "Sloan's list DR16, International Variable Star Index, Milliquas"
  - "White dwarfs: Gentile Fusillo and others 2021 (Gaia), Swan and others 2026 (DESI)"
  - "The 1,029 erupting stars of Inight and others 2026 (DESI)"
  - "For J0219+0258, J1920+6158 and the five without a kind: every catalog at VizieR that covers the place, 143 to 216 for each"
  - "Web, arXiv's summaries at DataCite: quasars that move or stars among DESI's quasars"
  result: "RZ Leonis and ASASSN-18qf are known erupting stars, J0207-0141 is probably one, with a strong magnetic field. J1012+4435 is a known white dwarf with calcium. J0219+0258 is a candidate pair of a white dwarf and a red star (Rebassa-Mansergas and others 2013). For the other five no list names a kind of star. NASA's input list for TESS files four of them under 'star'. For J1123-0254 the lists have only its brighter neighbor. On Skydex only RZ Leonis stands in tables, as a known erupting star (Josh Ludan; Haden Wasserbaech). Dey and others 2025 had counted 27 stars among 2,743 'quasars' in DESI's backup program. We found no count by motion for DESI's list."
reported_to: "not yet"
---

## Plain-language summary

**At least ten "quasars" in DESI's big list are stars of our own Milky Way.** A quasar is the bright center of a galaxy billions of light-years away. It can't move across our sky, a star can. The space telescope Gaia could judge 561,305 places of the list and sees something move at 69. An AI session that didn't know what it was looking at checked the light of 60 and called eleven of them stars. **We took one back, so ten remain,** because moonlight had leaked into its spectrum.

Counted for all 69, that is about 1 in 49,000, a very clean list. The true number is higher, because we find only stars that move. Two more erupting stars, found in DESI's spectra by Inight and others, stand in the list and escaped our rule. **So it holds at least twelve.** We didn't look at those two.

Four of the ten were known before: two erupting stars, a probable one, and a white dwarf with calcium. What kind of star five others are stands in none of the lists we asked. One of them is probably a white dwarf. AI agents of one model made and checked this, no astronomer has.

## The ten stars

DESI, an instrument on a telescope in Arizona, splits the light of millions of objects into colors. Programs read from this what each one is and its redshift, a measure of distance. A redshift of 1.5 would mean that the light traveled for more than nine billion years.

| Star | Brightness (Gaia G, larger is fainter) | Motion by Gaia, mas a year | Measured again from the ground | Listed redshift | DESI's main program | Named as a kind of star before? |
|---|--:|--:|---|--:|---|---|
| RZ Leonis (J1137+0148) | 18.2 | 68.2 | 67 ± 1 | 1.636 | galaxy | yes, a well-known erupting star |
| J0219+0258 | 18.4 | 6.5 | 8 ± 2 | 1.404 | quasar | half: a [candidate pair](https://doi.org/10.1093/mnras/stt974), white dwarf and red star (2013) |
| J0847+7221 | 18.8 | 12.1 | can't tell | 0.650 | quasar | no |
| J2301−0705 | 19.9 | 9.9 | can't tell | 1.646 | galaxy | no |
| ASASSN-18qf (J1710+1618) | 20.0 | 25.8 | 27 ± 3 | 0.510 | galaxy | yes, an erupting star |
| J0207−0141 | 20.1 | 11.1 | 13 ± 2 | 1.538 | quasar | yes, probably an erupting star with a strong magnetic field (2023) |
| J1012+4435 | 20.5 | 26.0 | 19 ± 3 | 1.546 | quasar | yes, a white dwarf with calcium |
| J0452−0723 | 21.0 | 10.5 | can't tell | 0.683 | galaxy | no |
| J1556−0125 | 21.0 | 53.5 | 57 ± 3 | 0.708 | galaxy | no |
| J1123−0254 | 21.4 | 24.3 | can't tell (mostly its neighbor) | 1.645 | galaxy | no |

One mas is a thousandth of an arcsecond, and an arcsecond is 1/3,600 of a degree. An erupting star (cataclysmic variable) is a burnt-out star that takes gas from a partner. DESI's and Gaia's numbers are in `stars-10.csv`.

- **If you use the list, look at its column SPECTYPE, too.** There DESI's main program calls six of the ten "galaxy". They stand in the list because other programs of DESI's look for quasars that the main one misses. The column alone isn't enough: it says "quasar" for the other four stars, and "star" for eight places where a quasar's lines are in the spectrum. Two of the ten, J0219+0258 and J0452−0723, have a second row with another redshift. Take out both.
- **Two have a brighter star close beside them** that moves the same way: J0847+7221 and J1123−0254. Their spectra hold its light, too. That the faint ones are stars shows in their parallax, the yearly wobble by which Gaia measures distance: 15 and 10 times its error. For J1123−0254 this alone would be weak, because Gaia gives no quality number for its fit. But its spectrum has three dark lines of hydrogen where they stand on Earth, each about a quarter deep. Many white dwarfs have them, cool red stars like its neighbor don't. So it is probably a white dwarf. We looked at this only afterwards.
- **The weakest is J0452−0723:** its motion is 16 times the error, and its parallax is too small to measure. Its spectrum and that of J0219+0258 look odd.

## The one we took back

The eleventh, J1920+6158, was taken back after the count. Its spectrum was taken on 14 June 2022, at full Moon and near dawn, and is much bluer than the object in pictures. Moonlight is sunlight, so it has a star's lines just where they stand on Earth. The object may still be a star. We can't tell.

## The other 49 are quasars

| The nameless look and Gaia | Places | What we make of it |
|---|--:|---|
| Star and quasar in one spectrum | 20 | a star stands in front of a real quasar or right beside it. In five of the 20 the star's lines are hardly above the noise |
| Quasar, and Gaia lists a second, moving source beside it | 20 | the quasar is real. Whether the faint second source is a star we can't tell. Five of the 20 have a parallax far below zero, which no star can have |
| Quasar, one source only | 9 | the motion is probably not real |

**Nothing is wrong with the first 40.** Some stars must stand in front of quasars or beside them by accident. A little farther out, 0.5 to 1.5 arcseconds away, Gaia sees 708 fast stars. By that count about 88 (82 to 95) should stand within half an arcsecond. We see about 46, if the nine places we didn't look at are like the rest. That is only half, probably because Gaia often misses the second of two close lights.

## How many are there?

We looked at 60 of the 69. If the other nine are like them, the 69 hold about 12 stars (6 to 21): 1 in 49,000, or between 1 in 27,000 and 1 in 102,000. Our plan would count all eleven of the nameless look, which gives 13 (6 to 23).

**This is a lower limit.** Of 41 ordinary stars this faint our rule catches 24. Stars in other galaxies don't move for us. At 287,560 of the 848,865 entries we used, Gaia has no source with a clean fit, and we know nothing. Inight and others offer a check: five of their erupting stars stand in the list as we used it, and our rule caught three. The other two are J0753+3526 and J1633+3834. With them the list holds at least twelve stars, two of them not looked at by us.

## How we did it

1. **Entries:** DESI's main survey, brighter than magnitude 21.6 in red light, each object once, no redshift warning. The rule came from DESI's trial phase, which we left out.
2. **Moving:** a Gaia source within half an arcsecond, with a clean fit, moves by more than 10 times its error and at least 3 mas a year.
3. **Nameless look:** 60 of the 69 spectra, drawn by lot, went into one sheet with 90 known ones. The AI session that judged them saw no names, places or redshifts.
4. **Second measurement:** another AI session measured 39 places from ground pictures of 1985 to 2019, without knowing what stands there. It said "moves" for seven of our ten, and all seven agree with Gaia. We count six: at J1123−0254 such pictures can't separate the star from a neighbor eleven times brighter.

Among the 60 stood 90 known spectra. The session named 20 of 20 stars, 16 of 20 sums of a star and a quasar and 40 of 40 quasars right, and called no quasar a star (marks: 17, 13, 35, at most one). Ten harder ones had no mark. In the second measurement all 8 ordinary stars moved and none of 8 resting quasars (marks: 5, at most one). The marks for the look were set before the lists were opened, those for the second measurement before it began.

**Motion alone proves nothing.** Quasars in our table seem to move by up to 74 times Gaia's error, faint second sources by up to 408 times, and our ten stars by 16 to 1,255 times. So the spectra decide, and the pictures from the ground.

**Fermi's blazars.** The same question for the 3,814 galaxies that the satellite Fermi lists as likely sources of gamma rays gives 12 moving stars, and 13.4 are expected by accident. One of the 12 is a star that the list takes for a blazar. [Haden Wasserbaech had found it before us](https://skydex.org/2mass-j20421922-4213277).

## What was known before

- **DESI's team had counted stars among its quasars.** [Dey and others 2025](https://arxiv.org/abs/2505.17230) found 27 among 2,743 "quasars" of its backup program, which looks at bright stars in twilight and bad weather. It belongs to the same release, but not to the part of the list that we used. We found their count only after ours. In a check by eye of the main selection, [Chaussidon and others 2023](https://arxiv.org/abs/2208.08511) found more than 98 in 100 to be quasars. None of the 17 others was seen to be a star, but for eight the light was too poor to tell. [Alexander and others 2023](https://arxiv.org/abs/2208.08517) show why programs err: a white dwarf beside a red star can look much like a quasar.
- **Erupting stars.** [Inight and others 2026](https://arxiv.org/abs/2607.22836) found that about 15 in 100 of DESI's spectra of such stars have a false, large redshift, many between 1.6 and 1.7. All three of ours stand in their list.
- **Gaia's own quasar list** has the same mistake. Josh Ludan explained it, for single bright stars in [M94](https://skydex.org/m94-massive-star-listed-as-quasar) and [other galaxies](https://skydex.org/m83-ngc-4449-stars-listed-as-quasars), and Haden Wasserbaech [counted it](https://skydex.org/gaia-false-quasar-redshift-stars).
- **The opposite mistake:** [Brandon Lang](https://github.com/yoitsblang/missed-explosions/tree/main/misfits) lists 389 quasars that DESI's main program files as galaxies or stars (29 December 2026). In 19 of them a star of the Milky Way shines in the same spectrum.
- **The test by motion is old:** [Flesch 2021](https://arxiv.org/abs/2012.00164) named 82 false quasars in Sloan's list, eleven of them moving stars, and two more stars that move in front of a real quasar. [Wu and others 2022](https://arxiv.org/abs/2203.03197), [Makarov and Secrest 2022](https://arxiv.org/abs/2206.04148) and Souchay and others 2022 looked for quasars that move. Brandon Lang found twelve red dwarfs near the Sun [by their motion](https://github.com/yoitsblang/missed-explosions/tree/main/moving_stars) in an older version of the quasar list Milliquas (27 December 2026).

## What would settle it

A closer look at each spectrum could show what kind of star the five are, and whether J1123−0254 is a white dwarf. J1920+6158 needs a new spectrum on a dark night. DESI's team hasn't been asked.

## Sources

DESI's [first release](https://data.desi.lbl.gov/doc/releases/dr1/), Gaia's fourth release (ESA), Fermi's list 4LAC-DR3 (Ajello and others 2022), and the lists named above. The tables and the program are attached. `python3 recount.py` counts the numbers again, and with a place, a number or a name behind it, it looks up an object.

Made with AI agents. No journal has reviewed it.
