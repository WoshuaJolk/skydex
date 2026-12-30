# Tables and program

**A. Zarco and Eric He were earlier.** The collection [White dwarfs 2026: measurements](https://github.com/alejandrozarco/white-dwarfs-2026/blob/main/docs/gas_discs.md) has had J1959+2208, with both nights, and J0039-0356, on four nights, since 25 September 2026. [A report by Eric He](https://github.com/EricHe98/astronomy-research/pull/22) opened on 24 December 2026, five days before our look, holds [a list](https://github.com/EricHe98/astronomy-research/blob/main/investigations/j2307-calcium/evidence.json) of 17 hits from the same Sloan release. All four candidates and J2307-0002 are in it. [Notes by Derek Gathright (@derek)](https://github.com/derek/starlord/blob/main/crumbs/03-four-glowing-rings.md) of 25 December have three of the four. We read all three only on 30 December 2026. 15 of the 17 are among our 63. The other two: J1829+4537 isn't in `all-stars.csv`, because its spectrum is just too noisy for our list. Gaia DR3 3834895969825628800 reaches 8.1 errors there, but its lines stand 207 kilometers a second off, and our rule allows 140. None of their files is copied here.

`python3 findings/code/four-white-dwarfs-gas-ring-candidates/recount.py` counts the numbers of the entry again from the tables here (plain Python, no packages, a second or two).

An empty cell means: not measured, or not worth a number. "In errors" always means a value divided by its error. The strength of a line is its equivalent width in angstroms (an angstrom is a ten-billionth of a meter): the line adds as much light as a strip of the star's own spectrum that wide. Here glowing lines count as positive.

## candidates.csv: the four and J2307-0002

| Column | Meaning |
|---|---|
| `gaia_dr3`, `ra_2016`, `dec_2016`, `g_magnitude`, `bp_rp`, `parallax_mas` | Gaia, third release. Places for the year 2016 |
| `type_vincent_2024`, `temperature_vincent_2024_k` | Type and temperature by Vincent and others 2024 (VizieR J/A+A/682/A5) |
| `temperature_helium_k`, `temperature_hydrogen_k` | Temperature by Gentile Fusillo and others 2021, from Gaia's colors, for a surface of helium or of hydrogen. The two catalogs differ by thousands of kelvin |
| `dark_lines` | What we see in the spectrum |
| `sdss_id`, `spectrum`, `night`, `exposures` | Sloan's number of the star, the file, the night, the single exposures in it |
| `sloans_field_quality` | Sloan's own mark for the field and night. 45 in 100 of all spectra we asked come from fields marked "bad". In our trials planted rings were found there as often as elsewhere |
| `ca8500...`, `ca8544...`, `ca8664...`, `three_lines...` | The three calcium lines, one by one and together, with errors |
| `width_km_s` | The width that fits best among five steps: 400, 700, 1,000, 1,400 and 1,900 |
| `hydrogen_at_most_over_lines` | How strong a narrow glow of hydrogen (6564.6 angstroms) could be: measured value plus three errors, divided by the three calcium lines |
| `w1...`, `w2...` | Light at 3.4 and 4.6 microns (CatWISE2020), and how many times that of a bare star. Left empty where a star beside it adds its light |

## hits-63.csv: all 63 stars the rule picked

The same columns for one spectrum per star, the sharpest one. In addition:

| Column | Meaning |
|---|---|
| `what_it_is` | What we take the star for. For the first look at the whole spectra a helper sorted them without seeing the three lines |
| `ra_deg`, `dec_deg` | Places as Sloan lists them. For fields of 2020 and 2021 they stand for about the year of the spectrum, so they can differ from Gaia's by a few tenths of an arcsecond |
| `weakest_line_in_errors`, `shift_km_s`, `first_half_in_errors`, `second_half_in_errors` | Parts of the rule, see below |
| `narrow_hydrogen_angstrom` | Narrow glow at 6564.6 angstroms, measured against the dark line beside it |
| `sloans_label` | What Sloan's own program calls the spectrum. CV is a feeding pair |
| `tess_beat`, `tess_sectors`, `beat_hours`, `beat_percent`, `tess_noise_percent` | Does the light of TESS beat between 10 minutes and 8 hours? Values per sector, counted from the star's own light by its catalog brightness |
| `lines_move`, `second_night` | Do the lines move between exposures, and was there a second night? |
| `nameless_check` | Answer of the first agent who measured without names |
| `others_say` | What others had published or posted about pairs among these stars, with the period where they give one. Not a full search for each pair |
| `vsx_name`, `vsx_kind`, `vsx_hours` | Name, kind and period in the Variable Star Index, for all 63 stars. We asked by place, within 3 arcseconds. Empty: not listed there, or listed without a period. The kinds are the index's own codes: UG, CV and the like are feeding pairs, E, EA and EW eclipsing pairs, R a star lit by its partner, VAR and WD only say that the light changes |
| `joce_hours` | Time of the steady change of light in joce's tables on Skydex, found by Gaia number. For J0600-4038 it comes from Gaia's light only, joce's test with TESS didn't confirm it |
| `simbad_kind` | SIMBAD's word for the star: CV* or CV? a feeding pair, ** a double star, EB* an eclipsing pair, WD* or WD? a white dwarf, HS* a hot small star |
| `would_be_found_in` | In how many of the 18,839 spectra the rule would find lines of this strength. Only for the rings and candidates |

## all-stars.csv

All 18,872 stars, with the strength of the three lines in errors. Empty: too much of the spectrum was spoiled (33 stars). More stars reach 5.5 than the 63, because the other parts of the rule stop them.

## other-nights.csv, known-answers.csv, nameless-checks.csv

- **other-nights.csv:** other spectra of the hits, from Sloan (releases 17 and 20) and from DESI (release 1). `expected_errors_if_unchanged` is what the lines should have reached at this sharpness. `shown` means at least 3 errors together, a mark fixed before. The spectrum of J2307-0002 of the year 2000 is too noisy to tell. So is that of J0859+0438 of 2003, as A. Zarco shows: its "no" only means that the mark wasn't reached.
- **known-answers.csv:** the test before the look. One of the 50 ordinary stars couldn't be judged.
- **nameless-checks.csv:** the two measurements without names, piece by piece. The first agent said yes to 13 of the 15 hits that weren't listed rings, pairs among them, and also to J2133+2427 and J1520-0354, whose lines were missing on another night. So a yes tells that the lines stand in that spectrum, not what makes them or whether they last.

## The rule, fixed before the look

1. Only 8,370 to 8,850 angstroms count. A smooth curve of fourth order and three boxes at 8500.35, 8544.44 and 8664.52 angstroms (in vacuum) are fitted together. The boxes are blurred like the spectrograph. They share one width (the five steps above) and one shift (seven steps from -207 to 207 kilometers a second). Their strengths are free.
2. A hit has the three lines together at 5.5 errors or more, each line at 2 or more, none below a third of their average, and a shift of 140 kilometers a second at most.
3. The exposures are split in two halves. Each half needs 3 errors, or another night has to show the lines.
4. Pairs are told by the whole spectrum: hydrogen (6564.6) or helium (5877, 6680, 7067) that glows in a narrow core by 4 errors or more, the bands of a red star, or the look of a feeding pair.

The errors are Sloan's, raised where 1,500 practice stars scatter more.

## Two counts to read with care

- **Known rings that came back, 2 of 3.** The plan named four rings of the list that we hadn't looked at. One of them, J2133+2428, was the mix-up below and isn't in the list. Of the other three J0845+2257 and J0859+0438 came back, J0738+1835 didn't. The mark was at least 2.
- **J1144+0529,** a pair once taken for a ring, was among the known answers without a mark. The rule didn't pick it, but only just: 5.1 times its error, where 5.5 are needed.

## The tests for pairs, fixed after the first look and before the second

- **Light:** TESS's measurements every two minutes, from 10 minutes to 8 hours. A beat counts from 5 times the noise around it with one stretch of data, from 5.7 times with two (J1959+2208) and from 6.3 times with three. At least two stretches have to show it at 3.5 times or more.
- **Lines:** the same three boxes with one fixed width, moved in steps of 20 kilometers a second in each exposure. The smallest error we allow is 15. For J1959+2208 the place depends on the width: a reader got 60 and 64 kilometers a second at our width of 1,000, 32 and 60 at 1,100. Between widths of 1,000 and 1,400 the place wanders from about 90 to -70, but the two nights never differ by more than about 50.
- **How five pairs were called:** "steady change of light in lists on Skydex" means that a helper saw a narrow peak of hydrogen by eye, and that the star stands in one of joce's tables of steadily changing stars. joce calls them periodic, not proven pairs.
- **The eight pairs named beforehand:** J2245+2016, J2353-3851, J2026+4116, J1502+3334 and J0644-0045 beat. J0811+0539, J1339+4847 and J1811+4455 don't. The mark was at least four. Without J2245+2016 and J0644-0045, called pairs because of their steady light, it's three of six: still half, but fewer than four. Without all five such stars 6 of 15 clear pairs beat, not 10 of 20. joce had found J1509-0945 in TESS's own light, so its beat tells nothing new.
- **Beats slower than 8 hours** weren't looked for. By Swan and others 2026 J0811+0539 (9.1 hours), J1811+4455 (8.6), J0253-0130 (10.2) and J0437-0857 (12.5) are such pairs. The Variable Star Index has J1106-0105 (9.9), joce's tables J2033-5007 (12.9), and both have J2157-6151 (13.1) and J2013+4002 (16.9). These are all six quiet stars among the 15 "probably pairs" with light from TESS. For J0644-0045 joce gives 14.2 hours, twice our beat of 7.1.
- **Beats known before.** Of the 19 stars with a beat 13 stand in joce's tables: 12 with the same time to within 0.1 percent, J0644-0045 with twice ours. The Variable Star Index has the time of four more: the same as ours for J2123+0542, twice ours for J0633+0303, J1502+3334 and J2353-3851. J1922+1401 is in Adamane Pallathadka and others 2025. That leaves J1257-2830 (0.69 hours). In a feeding pair or a lit one the light can rise twice in one round, so half a period is no contradiction. For J0934-0251 and J1936-5245 the index has other times than we and joce.
- **What could be planted and found:** in J1959+2208's light all 180 beats of 2 percent, but only 22 of 180 of 1 percent. For J0039-0356 and J2307-0002 a beat would have to reach 16 percent or more.
- **"Measured well"** means a noise of 0.75 percent or less in the star's best sector. By the worst sector it would be 10 clear pairs instead of 11, and 6 with a beat instead of 7.

## How common?

If the four and J2307-0002 are rings, 0.5 of 1,000 white dwarfs wear one of 15 angstroms or more (0.2 to 1.1, 95 in 100 sure). Manser and others 2020 found about 0.7 of 1,000. Each star counts by how often the rule would find lines as strong as its own in the 18,839 spectra.

## J2133+2427 is not the listed ring J2133+2428

The rule picked WD J213352.72+242747.79 (Gaia DR3 1797494017250709632, G 15.94, about 10,450 kelvin). Its short name can be rounded to J2133+2428, and at first we took it for the listed ring of that name. But the ring is WD J213350.72+242805.93 (Gentile Fusillo and others, arXiv 2010.13807; Gaia DR3 1797494081674032512, G 17.33, 29,282 kelvin), 33 arcseconds away. It isn't among the 18,872 stars. So our star stood on no list. On the other night, one day earlier, its lines reached 1.3 times their error where 7.4 were to be expected, and the second nameless check said no. By the rule fixed before the look at other nights that means "not seen again". We compared the full names or Gaia numbers of the four listed rings: they fit.

## J0413+0721 without its suspect pixel

[Eric He](https://github.com/EricHe98/astronomy-research/blob/main/leads/j0413-debris/README.md) noticed one suspect pixel at 8554.6 angstroms: in the second exposure the light there is about three times the star's, in the first only 1.2 times. We fitted our rule again on 30 December 2026. With all pixels the three lines have 17.9 ± 2.7 angstroms, 6.6 times the error. Without this pixel 16.9 ± 2.7 and 6.2 times, without its two neighbors, too, 16.3 ± 2.7 and 6.0 times. The limit is 5.5. The other three candidates pass the rule without any single pixel and without any three neighbors. J2307-0002 doesn't: without one pixel at 8649.7 its weakest line falls to 1.65 times its error, and the rule asks for 2. Its lines also stand in the spectra of 2010 and 2021.

## Metals on J0413+0721

Eric He had reported the calcium before us, in [a report](https://github.com/EricHe98/astronomy-research/pull/23) opened on 24 December 2026: 3.1 ± 0.3 angstroms. Our own values, measured after the look, in the same spectrum: a dark line of calcium at 3934.8 angstroms, 3.4 ± 0.2 angstroms strong and in both exposures (a second agent with a fit of its own: 3.3 ± 0.25). A weaker sign of silicon, 0.9 ± 0.3. Magnesium shows only in a narrow fit, 1.0 ± 0.15, because a wide helium line lies beside it. None of 20 ordinary white dwarfs has a calcium line of 1 angstrom. In the other three candidates we see none, which says little: three of the four listed rings show none in these spectra either.

## What the program doesn't count again

The fits themselves (they need the spectra), the planted rings (84 of 100), the wrong places (1 of 7,984), the share explained by the night sky, the infrared light, the calcium on J0413+0721, its lines without the suspect pixel, the planted beats and planted moving pairs. Eric He's numbers aren't counted again either.

## Where the data come from

- **First with J1959+2208 and J0039-0356:** A. Zarco, github.com/alejandrozarco/white-dwarfs-2026, 25 September 2026 (tables under CC BY 4.0; the few values quoted in the entry are named there as Zarco's).
- **First list with all four:** Eric He, github.com/EricHe98/astronomy-research, 24 December 2026.
- **Three of the four, 25 December 2026:** Derek Gathright, github.com/derek/starlord.
- **Spectra:** [Sloan Digital Sky Survey, release 20](https://www.sdss.org/dr20/) (arXiv 2607.26149) and release 17. DESI, release 1 (CC BY 4.0). Funding for the Sloan Digital Sky Survey V has been provided by the Alfred P. Sloan Foundation, the Heising-Simons Foundation, the National Science Foundation, and the Participating Institutions. SDSS acknowledges support and resources from the Center for High-Performance Computing at the University of Utah. SDSS-V is managed by the Astrophysical Research Consortium for the Participating Institutions of the SDSS Collaboration. www.sdss.org.
- **White dwarfs:** Gentile Fusillo and others 2021 (doi 10.1093/mnras/stab2672), from ESA's Gaia, processed by DPAC.
- **Light:** NASA's TESS, light curves of the mission's own pipeline, from the MAST archive. CatWISE2020 (NASA's WISE and NEOWISE). VISTA Hemisphere Survey, release 5.
- **Lists of others** through VizieR and SIMBAD (CDS, Strasbourg).
- **Variable stars:** the International Variable Star Index (VSX), operated at AAVSO, Cambridge, Massachusetts, USA (Watson and others 2006), read through VizieR (B/vsx) at its copy at the Center for Astrophysics, Harvard & Smithsonian. joce's tables on Skydex (https://skydex.org/white-dwarf-periodic-candidates-gaia-dr4-ztf-tess), turned into hours by us.

Our tables, program, picture and text: CC BY 4.0.

Made with AI agents. No journal has reviewed it.
