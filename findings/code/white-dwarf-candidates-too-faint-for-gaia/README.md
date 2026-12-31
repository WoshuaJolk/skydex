# Tables, programs and details

- `stars.csv`: the 531 candidates.
- `spectra.csv`: the 71 spectra that were judged without names, 45 of them of our stars.
- `measured-again.csv`: 30 of our stars and 30 ordinary ones, measured a second time without names.
- `brightness.csv`: how many stars Sloan saw on their way in each step of brightness, with and without a motion in Gaia.
- `taken-out.csv`: ten stars that Sloan saw on their way and that are not in the list, with the reason.
- `recount.py`: counts the numbers of the entry again from these tables. Plain Python 3, a few seconds. **By place:** `python3 recount.py 32.4757 -5.4143` shows our stars within 10 arcseconds. It was written by an AI agent that had no part in the search.
- `chart.py`: draws the picture (matplotlib, pillow).

## Columns that need a word

- `name`: from today's place. `ra`, `dec`: degrees, at the time in `year`.
- `red_magnitude`: brightness in red light (r). A higher number is fainter. `green_minus_infrared`: the color g-i. A higher number is redder.
- `motion_mas_per_year`, `motion_error`, `motion_east`, `motion_north`: thousandths of an arcsecond a year. It is the mean of the star list's own motion and the one between Sloan's place and today's.
- `sloan_calls_it`: "extended" means that Sloan's program took it for a galaxy.
- `pan_starrs`: "on its way" means that Pan-STARRS, too, has it where the motion says. "Too short a way to tell" means that the star moved too little between those pictures. "Not in its list": Pan-STARRS' list has nothing near.
- `gaia`: "no entry", or "entry without a motion".
- `gaia_place`: "on its way" if Gaia's fourth release gives a place and that place is where the motion says. An empty field means that Gaia gives no place.
- `known`, `known_as`: name in SIMBAD or in Wentao Li's list, and what they call it.
- `spectrum`: survey, and the word of a reader who saw no names. "Too faint to tell" is the reader's word, too.
- `legacy_surveys`: "moved" if the Legacy Surveys' own list has the star at today's place or farther on and nothing of like brightness at the old one.
- `note`: three stars move, but their color in the far red (i-z) is too red for a white dwarf alone. They may be white dwarfs with a cool star beside them.
- In `spectra.csv`, `word_of_the_surveys_own_program` is what the program of Sloan or DESI says, if it says so without a warning. For one of the 11 white dwarfs DESI has two such words, "galaxy" and "star". So the word isn't reliable for stars this faint.

## The method

1. **Fields.** 1,062 circles with a radius of 2 degrees, where both the NOIRLab Source Catalog DR2 (pictures of the Dark Energy Camera and others) and Sloan have stars. In about six of ten the list has no brightness in near infrared, which the rule needs. They stayed empty. The area really searched is roughly 3,400 square degrees, an estimate.
2. **Pick, 5,765.** Star-like (`class_star` above 0.8), seen at least 6 times over more than 500 days, red magnitude 17 to 23, motion above 0.08 arcseconds a year and above 8 of its errors, and faint for its color: r + 5 log(motion) + 5 above 17 + 2.6 (g-i), motion in arcseconds a year.
3. **Sloan's look.** Within 10 arcseconds Sloan's list has something for 5,233 of them. A star counts as "on its way" if Sloan has a light within 0.7 magnitudes at the place where the motion puts it in Sloan's year, within 2.5 errors, and nearer to that place than to today's. If the way is longer than 1.4 arcseconds, nothing may be left at today's place. That holds for 2,689.
4. **Gaia's look.** 2,149 of the 2,689 have a motion in Gaia, 2,148 in the fourth release and one in the third only.
5. **Taken out by later checks, 9.** Two that Pan-STARRS has standing still, one with an entry in Gaia that is bright enough for a motion and has none, and six that the check for this entry found (below).

**Seven stars fewer than in a first version of this list.** The first version had 538. The check for this entry asked three more questions about every one of them.
- **Does Gaia know it after all? One.** At 346.49694 -1.86427 Gaia's fourth release has two entries, 0.1 arcseconds apart, and the second has a motion that agrees with ours. It is still a white dwarf candidate, but not one too faint for Gaia.
- **Are there two lights? Four.** A blue and a red light, 0.5 to 1.9 arcseconds apart, stand side by side at rest. Each picture shows their common middle, and the middle depends on the color of the filter. So the star list saw a motion that isn't there, and Sloan's red picture seemed to agree. Three signs gave them away. The Legacy Surveys' list has a light left at the old place (three of them). The color i-z is too red for the color g-i (three). In Sloan's own data the blue light stands 0.4 arcseconds or more behind the infrared one (three). We looked at the pictures of all four.
- **Is the color right? Two.** Both stand beside a bright star, whose glare spoils their color in the star list. With the color of the Legacy Surveys they can be ordinary red stars. For 513 others an ordinary star would still need more than 1,000 kilometers a second. (15 have no such color there, and three move so fast that the list splits their light.)

## The tests

The marks were fixed before the fields of each test were opened. The first try had 40 fields, the second 80 fresh ones (40, and ten more at a time until Pan-STARRS could judge 12 stars).

- **First try, missed.** Of the faint picked stars Sloan saw 45 of 63 on their way (71 in 100, 75 were asked). It judged the star list. The second try judged what is left after Sloan's look. Its marks were chosen after the first 40 fields had been seen.
- **Kind.** 140 of 144 picked stars with a good distance from Gaia are white dwarfs. In the whole search it is 1,795 of 1,799. Nearly all of them are brighter than ours.
- **Speeds, missed.** The distance was guessed from the color. Of 21 stars that this made fast, 6 are slower than 150 kilometers a second by Gaia's distance, and 4 were allowed. So the list has no distances, speeds or ages.
- **Measured again.** `measured-again.csv`: shifts between Sloan's and Pan-STARRS' pictures in arcseconds. "Moved" means by 3 errors or more. This checks the measuring. It uses the same two telescopes.
- **Spectra.** The marks were written before any spectrum was looked at, but this test wasn't in the first plan.

**Counted afterwards, for this entry:**
- **Chance.** With the motion turned by 60, 90 and so on up to 300 degrees, nine angles, 1.4 of the 5,765 pass on average, and 1.0 of the 1,998 without a motion in Gaia's third release. So one or two of the 531 may be there by chance. This doesn't count pairs of resting lights, because their false motion has the same direction in both lists.
- **Gaia's places.** For 97 of the 101 stars with an entry but no motion Gaia's fourth release gives a place. All 97 lie where the motion says, half of them within 0.05 arcseconds. 59 of these are stars that Pan-STARRS can't judge.
- **The Legacy Surveys.** Their list has all 531 at today's place or farther on, and nothing within 1.5 magnitudes of its brightness at the old one. It comes from the same camera as the star list, but from another program.
- **The drift.** The Sun flies through the stars around it, so near stars seem to drift the other way. We took 11 kilometers a second toward the middle of the Milky Way, 7 up, and 32 along its turn (12 for the Sun, 20 because old stars lag behind). 508 of the 531 move into the expected half of all directions, and 358 of the 379 that Pan-STARRS doesn't show moving. False motions would do so in half of the cases. So at least 87 in 100 really move, if false motions point anywhere. Without the lag it is 473 of 531, and at least 73 in 100.
- **Could they be ordinary stars?** From color and brightness ([Ivezić and others 2008](https://arxiv.org/abs/0804.3850)) an ordinary star with very few metals would have to fly at 1,387 kilometers a second or more across the sky. If it is half a magnitude fainter than we think and moves two errors less, it is still about 950. The Milky Way holds stars up to about 550.

## What we couldn't check

- **Four lists by others,** where many of the 531 may stand: Nada El-Falou and Dustin Lang ([LegacyPM](https://github.com/nadafalou/LegacyPM), not open on 31 December 2026; 161 candidates in one field of 12.5 square degrees; it covers right ascension 0 to 64 degrees, where 243 of ours lie). Munn and Harris 2017 ([arXiv 1611.06275](https://arxiv.org/abs/1611.06275), 8,472 candidates). Vidrih and others 2007 ([arXiv 0709.1131](https://arxiv.org/abs/0709.1131), 1,049 counted, 58 printed, three of these among ours). Qiu and others 2024 ([arXiv 2401.17677](https://arxiv.org/abs/2401.17677), 5,080 candidates).
- **Lists we could ask:** SIMBAD, 16 tables of white dwarfs at VizieR, the white dwarfs in DESI's spectra (Swan and others 2026), Brandon Lang's lists and all tables on Skydex.
- **What is missing.** Of 234 known white dwarfs in the 80 test fields 43 came back, in the 27 fields with any picked star 43 of 76. The star list itself loses many fast stars, as [Patrick Manev](https://skydex.org/nsc-dr2-fast-star-motions) showed.

## Data and credit

- NOIRLab Source Catalog DR2: Nidever and others 2021. This research uses services or data provided by the SPectra Analysis and Retrievable Catalog Lab (SPARCL) and the Astro Data Lab, which are both part of the Community Science and Data Center (CSDC) Program of NSF NOIRLab. NOIRLab is operated by the Association of Universities for Research in Astronomy (AURA), Inc. under a cooperative agreement with the U.S. National Science Foundation.
- Sloan Digital Sky Survey, data releases 16 to 18. DESI, data release 1 (CC BY 4.0). Pan-STARRS, data release 1. Legacy Surveys, data release 10: Legacy Surveys / D. Lang (Perimeter Institute), CC BY 4.0. Each team's own terms hold for its data.
- This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC).
- Our tables, picture and text: CC BY 4.0. Our programs: Apache 2.0.
