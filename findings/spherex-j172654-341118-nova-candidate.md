---
id: spherex-j172654-341118-nova-candidate
name: "A light that came and went near NGC 6357: the nova candidate SPHEREx J172654.9-341118"
short_description: "An infrared light rose and faded within a year. It may be a nova. By our own strict rule it isn't a find."
claim: "At RA 261.72871, Dec -34.18828, near the nebula NGC 6357, an infrared light came and went. At 4.49 micrometers, about the color of hot magnesium or aluminum, it had 18 ± 4 millijansky in August 2025, 116 ± 13 in March 2026 and 38 ± 14 in August 2026. It stands on two days in March, and a second measurement of the same pictures without names finds the same rise. It may be a nova, so SPHEREx J172654.9-341118 is a nova candidate. The outburst of a young star is the best ordinary explanation. Three glows of the main search seemed to change, and the other two were false. By the study's own strict rule it isn't a find: a change alone isn't enough, the program found no proof that the light is new, and the Spitzer picture of 2005/2006 that shows nothing there was chosen afterwards. A dot in the color of hydrogen can't be told from a particle hit. There is no fine spectrum. The other half of the Milky Way's plane stayed unsearched. The place stood in none of the lists asked on 29 December 2026. Ten other glows of the same search fell away, each with its reason."
claim_type: candidate
kind: nova
uat:
- Novae
- Transient sources
- Infrared sources
- Planetary nebulae
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  fov_arcsec: 180
  survey: unwise
  figure: findings/assets/spherex-j172654-341118-nova-candidate/light.webp
  figure_caption: "The light in every SPHEREx picture between 3.97 and 4.79 micrometers, as measured. Bars show one standard error. Shaded: where hydrogen, magnesium and argon shine. If the magnesium line stands in its usual place, the picture of 73 caught about 63% of it, the one of 31 about 37%."
coords:
  ra_deg: 261.72871
  dec_deg: -34.18828
  epoch_mjd: 61118.78
identifiers:
- "SPHEREx J172654.9-341118"
summary_rows:
- label: Magnesium or aluminum, 4.49 micrometers
  value: "18 ± 4, 116 ± 13, 38 ± 14 millijansky"
  dim: "August 2025, March 2026, August 2026, if the line stands in its usual place. If it stands 0.012 micrometers off, as our program prefers: 15 ± 4, 74 ± 9, 25 ± 4"
- label: What it may be
  value: "a nova, so we call it a nova candidate"
  dim: "by our own strict rule it isn't a find, and there is no fine spectrum"
- label: Best ordinary explanation
  value: "the outburst of a young star"
  dim: "stars are forming about 3 arcminutes away"
- label: Glows of the main search that seemed to change
  value: "three, two of them false"
  dim: "0.4 false ones were expected"
- label: Measured again without names
  value: "11 ± 2, 103 ± 18, about 42 ± 9 millijansky"
  dim: "same pictures, same place to 0.2 arcseconds"
- label: Hydrogen, 28 August 2025
  value: "can't be told from a particle hit"
  dim: "one bright pixel in one picture"
- label: Before
  value: "-0.5 ± 0.4 millijansky in 2005/2006"
  dim: "Spitzer at 4.5 micrometers, looked at afterwards. The glow would give 5.8"
- label: The search
  value: "44 clear glows among 873 spots"
  dim: "36 listed as something else, one listed nova (V5856 Sgr), six more fell away, one candidate. The other half of the Milky Way's plane stays unsearched"
- label: How many novae are missed
  value: "can't tell"
  dim: "about ten had been forecast"
- label: Other people's candidates
  value: "four by Danielius Stasiulis, 26 December 2026"
  dim: "from SPHEREx pictures. This is none of them"
reproduce:
  command: python3 findings/code/spherex-j172654-341118-nova-candidate/recount.py
  files:
  - path: findings/code/spherex-j172654-341118-nova-candidate/recount.py
    label: Counts the numbers of the entry again (plain Python, no packages)
  - path: findings/code/spherex-j172654-341118-nova-candidate/light.csv
    label: "All 258 SPHEREx measurements of the candidate"
  - path: findings/code/spherex-j172654-341118-nova-candidate/lines.csv
    label: "Magnesium, argon and hydrogen on three visits"
  - path: findings/code/spherex-j172654-341118-nova-candidate/line-shift.csv
    label: "The program's fit with the lines at three places"
  - path: findings/code/spherex-j172654-341118-nova-candidate/dots.csv
    label: "Are the dots shaped like stars?"
  - path: findings/code/spherex-j172654-341118-nova-candidate/glows.csv
    label: "All 53 clear glows: place, name in the lists, what became of them"
  - path: findings/code/spherex-j172654-341118-nova-candidate/glow-visits.csv
    label: "Their light on each visit"
  - path: findings/code/spherex-j172654-341118-nova-candidate/repeat.csv
    label: "The 42 answers of the measurement without names"
  - path: findings/code/spherex-j172654-341118-nova-candidate/counts.csv
    label: "Outcome of all spots"
  - path: findings/code/spherex-j172654-341118-nova-candidate/tests.csv
    label: "The four tests, both rounds"
  - path: findings/code/spherex-j172654-341118-nova-candidate/planted.csv
    label: "Artificial glows, how many the search keeps"
  - path: findings/code/spherex-j172654-341118-nova-candidate/other-telescopes.csv
    label: "Spitzer and radio"
  - path: findings/code/spherex-j172654-341118-nova-candidate/README.md
    label: "Columns, the exact rule, and what the program does not count again"
  repo: null
  data_inputs: "SPHEREx color cube (first release) and single pictures (first release and quick release 3, to October 2026), AllWISE, NEOWISE, Spitzer GLIMPSE II, 2MASS, VLASS, Fermi's weekly flare lists. All public. Names of the four main pictures in dots.csv."
credit:
  observed_by: "SPHEREx (NASA/JPL-Caltech). For the years before: Spitzer, WISE and NEOWISE (NASA), VLASS (NRAO)"
  found_by: "This place: @emrgnt-cmplxty. The light near 4.5 micrometers in novae: Karambelkar, De and others 2026"
data:
  survey: "SPHEREx"
  release: "First release and quick release 3"
  usage_rules: "SPHEREx is a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, funded by NASA. Full thanks in the README. Our tables, program, picture and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Skydex: all texts and tables by name and place (20 arcseconds), state of 29 December 2026, 19:49 UTC, and its pull requests"
  - "SIMBAD by place: nearest entry 37 arcseconds away, a star"
  - "Variable Star Index, live and in VizieR's copy of 18 October 2026: nearest entry 74 arcseconds away"
  - "VizieR by place, 5 arcseconds: only faint stars of the VISTA survey VVV, UKIRT and VPHAS. Its answers for many lists at once can break off early, so this isn't every list"
  - "HASH, the largest list of planetary nebulae: nothing within 5 arcminutes"
  - "Transient Name Server, copy of 22 December 2026: nothing within 5 arcminutes, no nova within 30"
  - "Koji Mukai's list of novae: nearest 45 arcminutes away"
  - "Observing logs of ESO and the Canadian archive: only surveys after 2024"
  - "Web searches for the place and the method, papers on arXiv among them"
  result: "In none of the lists asked. Lists that other teams haven't published can't be checked."
reported_to: "not yet"
---

## Plain-language summary

**In March 2026 a spot near the nebula NGC 6357 in Scorpius shone brightly in one narrow color, about that of hot magnesium or aluminum. By August it had faded to about a third. It may be a nova. The best ordinary explanation is the outburst of a young star. Three glows of our main search seemed to change, and the other two were false. By our own strict rule this one is a candidate and not a find.**

A nova is an explosion on a white dwarf, the burnt-out core of a star. The white dwarf survives. For months to years its gas can glow in a few narrow infrared colors that pass through dust. We looked for this light along the inner Milky Way with SPHEREx, a NASA satellite that pictures the whole sky in 102 colors.

- **Why our rule says no.** A change alone isn't enough beside a single find. We had expected 0.4 false changes, and two happened. So the light also had to be proven new, and our program found no proof. The satellite Spitzer saw nothing there in 2005/2006, but we chose its picture afterwards. There is no fine spectrum.
- **What holds.** The light stands on two days, 19 and 22 March 2026. A second AI agent, who measured the same pictures without names, found the same rise.
- **What doesn't.** A dot in the color of hydrogen on 28 August 2025 can't be told from a particle hit.
- **Why a young star?** Stars are forming about 3 arcminutes away, and in August 2025 there was a hint of light in all colors. But such an outburst should brighten in all colors, and in March we saw only one.
- **Others were earlier.** Danielius Stasiulis put four nova candidates from SPHEREx pictures on Skydex on 26 December 2026: [J160650](https://skydex.org/spherex-j160650.2-521220), [J165243](https://skydex.org/spherex-j165243.3-444037), [J173431](https://skydex.org/spherex-j173431.5-332837) and [J182553](https://skydex.org/spherex-j182553.4-150249). Ours is none of them. [Karambelkar, De and others 2026](https://arxiv.org/abs/2602.07129) first saw this light in novae with SPHEREx and found a missed nova with its help.
- **How many novae are missed: can't tell.** We had forecast about ten and have one candidate. Two of our four tests, both on steady nebulae, failed at first and passed after one repair. The other half of the Milky Way's plane stays unsearched.

AI agents of one model made and checked all this. No astronomer has.

## What was seen

| Light in millijansky | August 2025 | March 2026 | August 2026 |
|---|--:|--:|--:|
| Magnesium or aluminum, 4.49 micrometers | 18 ± 4 | **116 ± 13** | 38 ± 14 |
| Argon, 4.53 | 1 ± 11 | 16 ± 7 | 17 ± 7 |
| Hydrogen, 4.05 | 59 ± 19, perhaps a particle hit | 3 ± 14 | -2 ± 10 |
| Beside the lines, 3.8 to 5.0 | 3.9 ± 0.8 | -0.9 ± 0.9 | -0.1 ± 1.2 |

The errors (one standard error) of the lines are the scatter of equally faint places nearby. Each value is divided by the part of the line that the color filter let through, and that part hangs on where the line stands. Our fixed program, which fits all colors together, prefers a line 0.012 micrometers off, the most it may. Then the 116 is 74 ± 9, and the light of 22 March would be argon. A line in its usual place fits about as well. The rise holds either way: near the same color the pictures themselves show 73 in March and 20 in August 2026.

- **Place:** RA 261.72871, Dec -34.18828 (17:26:54.9 -34:11:18), good to about 0.3 arcseconds.
- **Two days:** 116 ± 13 on 19 March, 84 ± 13 on 22 March if that light is magnesium. Both dots are shaped like stars.
- **Without names:** 11 ± 2, 103 ± 18, about 42 ± 9, at the same place to 0.2 arcseconds.
- **Before:** Spitzer has -0.5 ± 0.4 where the glow would give 5.8. WISE lists nothing within 7 arcseconds from 2014 to spring 2024, but could have missed a light as faint as this one.

**What it may be** (a reading, not a measurement): a nova that erupted between spring 2024 and August 2025. Dust in this direction dims visible light up to six million times. That could explain why the place stood in none of the lists we asked on 29 December 2026. We don't know the distance.

## What speaks against it

- **A young star's outburst?** This is the best ordinary explanation. About 3 arcminutes away stars are forming, with an outflow of gas. A cold clump of dust lies 46 arcseconds from the place and a possible young star 88. In August 2025 there was a hint of light in all colors, the 3.9 ± 0.8 beside the lines, and later it was gone. Of 60 places nearby one faded as much until March, none until August 2026. Against it: such outbursts brighten in all colors, and in March nothing shone beside the lines.
- **Gas hit by a shock** near a young star glows close to this color, too, and that outflow is such a source. But it should hardly grow several times over within months, and the colors of hydrogen molecules show nothing (-0.2 ± 1.3).
- **A white dwarf fed by a companion** can shine like this. The companion is usually a red giant, but no star brighter than magnitude 15.8 (Ks) stands within 2 arcseconds.
- **The atoms are named by color alone.** At 4.49 micrometers we can't tell between magnesium and aluminum, not even with [eight known novae](https://skydex.org/old-novae-line-near-4-5-microns#followup-magnesium-or-aluminum-eight-novae). Karambelkar and others named aluminum first. Where only "magnesium" stands here, it means this color. Our reasons for argon stand [here](https://skydex.org/old-novae-line-near-4-5-microns).
- **The hydrogen is weak evidence.** A star's shape fits the dot better than one bright pixel, but not by as much as our rule asked (8.7 instead of 9 points of chi-square). Hydrogen at 4.65 micrometers, four days earlier, looks like a star but is faint (14 ± 6). A stricter rule says "no change".
- **Other telescopes add nothing firm.** Radio (VLASS): nothing in 2018, 2020 and 2023, a doubtful 1.1 ± 0.3 in January 2026. Gamma rays (Fermi's weekly lists): no flare within 3.9 degrees.

The bright star 10 arcseconds away (AllWISE J172654.42-341109.2, 21 millijansky) isn't the source: the place is known too well, and only one color changed.

## Ten glows that fell away

We searched 623 fields of 1.8 degrees along the inner Milky Way. The other 533 along its plane stay unsearched: our plan allowed them only after a find, and a candidate isn't one. Of 873 spots that older pictures didn't explain, 44 glow clearly, 48 show the line on one visit only, 771 show nothing, and 10 have too few pictures. 36 of the 44 are listed as something else, most as planetary nebulae, the shells of dying stars. The last four below are among them.

**A known answer:** one of the 44 is the listed nova V5856 Sgr of 2016. Its magnesium had 17.2 ± 1.3, 26.0 ± 1.9 and 14.4 ± 2.1 millijansky in September 2025, April and September 2026, too small a change for our rule. In the area where we practiced, the search found eight more, six of them fading.

Eleven glows stood in no list at first. One is the candidate, ten fell away:

| RA, Dec (degrees) | Light, millijansky | Why it fell away |
|---|---|---|
| 308.43610, +41.67405 | magnesium 16 to 20 | There in 2010 already, slightly wider than a star |
| 284.94843, +0.94663 | magnesium 19 to 21, argon 25 | As bright in 2010 as its lines predict |
| 259.47551, -38.75472 | argon 131 to 141 | The same, and steady from 2014 to 2024 |
| 288.51268, +12.28928 | argon 10 and 13 (September 2026: no usable picture) | Wider than a star: a nebula |
| 254.58918, -40.22701 | magnesium 17 and 16 | Wider than a star: a nebula |
| 244.29852, -49.54342 | magnesium 7 to 142 | The rule called it "grows". Error of measurement beside two very bright stars |
| 275.09279, -7.20360 | argon 3 | Pa 47, likely planetary nebula |
| 290.12515, +16.39249 | magnesium 167 to 170 | Pre 6, likely planetary nebula |
| 141.55036, -49.95828 | magnesium 5, argon 4 | PreMo 1, possible planetary nebula |
| 225.36442, -58.53877 | argon 10 and 13 | MGE 319.2193+00.1581, possible planetary nebula |

The last four stand in HASH, the largest list of planetary nebulae, which we asked only on the last day. The first five may be nebulae that the lists lack.

## Tests

| Test | Mark set before | First round | After one repair, other places |
|---|---|---|---|
| Listed planetary nebulae glow | at least 80% | **42 of 60, failed** | 57 of 60, passed |
| These steady nebulae seem to change | at most 1 in 15 | **7 of 42, failed** | 0 of 57, passed |
| Places without a glow seem to glow | at most 1 | 0 of 60, passed | 1 of 60, passed |
| The search finds bright listed novae elsewhere | 6 in 10, at least 8 novae | can't tell | can't tell, only one, and it was missed |

- **False changes:** 1 of 115 test nebulae seemed to change. Times 41 steady-looking glows, that is 0.4 (95% range 0.01 to 1.9). We allow 0.2 for one find. In the search itself two did: the listed nebula PN G283.4+01.1, which the second measurement calls steady, and the place beside two very bright stars. That place even met our strict rule by the program's words, and only a look at the pictures removed it.
- **Depth:** the search kept half of the artificial glows at 4 millijansky and 88% at 32.
- **The prediction** was that at least one nova in four is unlisted. Can't tell: 1 of 10 means 0.3 to 44.5%, and without the candidate 0 of 9 means below 34%.

## What would settle it

An infrared spectrum between 1 and 2.5 micrometers: broad hydrogen lines would show a nova. The place is near the Sun until about February 2027. SPHEREx should pass again in about March 2027, and a nova should then have faded further.

Made with AI agents. No journal has reviewed it.

## Corrections

- 2026-12-30: The light at 4.49 micrometers is no longer given to magnesium alone, because a test with eight known novae can't tell between magnesium and aluminum.
