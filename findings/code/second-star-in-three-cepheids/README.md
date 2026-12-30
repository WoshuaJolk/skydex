# Tables and program

`python3 recount.py` counts the numbers of the entry again and fits the pull on the four stars' places from Gaia's single positions (plain Python, no packages, a few seconds). Distances are in thousandths of an arcsecond (mas), directions in degrees from north through east.

## Which stars

Gaia's Cepheids and RR Lyrae stars with a mean magnitude G brighter than 13, outside the Magellanic Clouds, whose kind is the same in VSX: 2,121. Two groups aren't counted. 35 stars have a neighbor in Gaia DR4's list, half to 2 arcseconds away and not more than 5 magnitudes fainter, whose light can spill into the pictures. Four are Thomas Marquart's finds (SV Persei, RZ Geminorum, ASASSN-V J075450.59-373720.8, V0756 Sagittarii). 2,082 are left: 1,014 Cepheids and 1,068 RR Lyrae stars. Three of Marquart's four are Cepheids, V0756 Sagittarii is an RR Lyrae star. With them it is at least 6 of 1,017 Cepheids and 1 of 1,069 RR Lyrae stars.

**The kinds come from the lists, and the lists err.** By Gaia's parallaxes five of the 1,068 RR Lyrae stars are far too faint for their kind (absolute magnitude fainter than 3.6 without dust, where an RR Lyrae star has about [0.6](https://arxiv.org/abs/1805.08742)): ASAS J171844-4041.4, ASAS J081549-0732.9, ASAS J215855-2431.6, ASASSN-V J104742.22-551014.4 and FG Gruis. They still count in the 1,068. None of the Cepheids is too faint in this way.

**A sign** (column `signs`) is one of five things in Gaia DR4: `a` the star's path fits badly (RUWE above 1.4), `b` more than 2 in 100 of its pictures have two peaks, `c` the star has a new number in DR4, `d` a second entry within half an arcsecond, `e` an entry in Gaia's table of stars that slide with their light. 226 stars have one. AT Andromedae is among them, but the archive lacks some of its files. The other 225 were looked at: 203 that count, and 22 with a neighbor. Another 14 of the Cepheids slide on Raymond Flanagan's list without one of these five signs, so they were not looked at.

## The rule, fixed before the pictures were opened

- **In the pictures:** two lights fit better than one by at least 0.5 in chi square for each picture, 60 to 500 mas apart, the second with at least 2 in 100 of the first one's light. A Gaia picture is a strip of up to 18 columns along the direction of the scan. All pictures of a star are fitted together.
- **Shown twice:** in addition Gaia's measured places are pulled the way the pictures predict: 0.6 to 1.6 times as strongly, by more than 5 times the error, and with the pull they fit better by at least 25 in twice the logarithm of the likelihood. Counted up to 400 mas. No star was found between 400 and 500.
- **Slides only:** no second light by this rule, but the place slides as the light changes, by more than 7 times the error and in both halves of the data. This is Raymond Flanagan's rule.

## The fourth star is probably no RR Lyrae star

ASAS J171844-4041.4 passed the rule. But the rule asks only for a second light, not for the kind of the star. Checked on 30 December 2026, after the look:

- **Too faint.** Its parallax in Gaia DR4 is 2.13 mas, that of the equally bright star 2.3 arcseconds away is 2.27 mas and very sure (`gaia-list-entries.csv`). That is 440 to 470 parsecs, about 1,500 light-years. The absolute magnitude is then 3.8 to 3.9, or 3.3 to 3.4 with the half magnitude of dust that Gaia gives for the neighbor. An RR Lyrae star has about 0.6, so it would be 19 to 21 times as bright, or 11 to 13 times with that dust. If all red color of the star came from dust, it would still be 5 to 6 times.
- **ASAS-SN's list** (VizieR II/366, Jayasinghe and others 2018 to 2020) calls it type EW, two stars that touch and eclipse each other, with a period of 0.4712 days and a probability of 0.72. That is exactly twice the 0.2356 days of the lists that call it an RR Lyrae star (ASAS, VSX, Gaia DR3).
- **Gaia DR4's** general class table names no best class for it. One of the programs behind the table gives 0.84 for eclipsing pairs and 0.003 for RR Lyrae stars. It is no longer in the table of RR Lyrae stars. It isn't in its table of eclipsing pairs either.
- **The neighbor probably belongs to it.** Both have nearly the same parallax, motion and speed along our line of sight (-67 with an error of 9, and -56 km/s).

Gaia's own light curve is too disturbed by the lights nearby to tell the two periods apart. The second light at 0.18 arcseconds is far outside such an eclipsing pair, so it would be a further star.

## stars-225.csv: every star that was looked at

`neighbor`: 1 = has a neighbor, not counted. `result`: the word by the rule. `distance_mas`, `direction_deg`, `share`, `gain`: the best second light in the pictures, whether it passes or not. `pull`, `pull_error`: only where the pictures pass. `slide_mas`, `slide_error_mas`: the slide with the light. `passages`: how often Gaia measured the place.

The kinds in this table are those of the lists, also for ASAS J171844-4041.4.

Second light in the pictures only: AM Velorum and AX Circini (a clear wave, but too small a pull; AX Circini is a double known since 1913), V1033 Cygni (unclear), Eta Aquilae (overexposed, most likely a fault).

Just below the limit, so not counted: ASAS J224249-7430.3 (share 0.0195), V1025 Cygni (0.017), AR Herculis (0.015), BG Lacertae (0.011; Gaia DR4 lists a source at the same place).

## positions-four.csv

One row for each passage: `place_mas` along the scan against a fixed point for each star, `scan_angle_deg`, `parallax_factor`, `color_factor` as delivered, `g_mag` from Gaia's light curve. Each passage is the average of up to nine strips, without strips more than 5 errors off. All strips are used, also those that Gaia's own solution left out.

**What is fitted,** all at once: place, motion, a slow bend, parallax, three terms for color (color factor, magnitude, their product), and the pull of a steady second light at the distance, direction and share from the pictures, times one free number. One more error, common to all passages, is chosen so that the scatter fits.

**How sure is the pull?** The program describes a star's shape by a simple bell curve. The reader of this entry fitted the pull again with another program and with the camera's real star shapes (Marquart's): 0.97, 1.32, 0.98 and 1.27 for RW Camelopardalis, EF Tauri, V1077 Cygni and ASAS J171844-4041.4, with errors of 0.05, 0.15, 0.06 and 0.18. With a slightly narrower bell curve EF Tauri gives 1.8. So the number is good to about a third, not to its small error. **Can a star without a second light pass by accident?** The second lights of the four, and the same ones turned by 90 degrees, were tried on the places of 187 stars where nothing was seen: 0 of 1,496 tries passed.

## gaia-list-entries.csv: the second entries in Gaia's own list

RW Camelopardalis and EF Tauri have two entries each in Gaia DR4. The second one stands 250.9 mas toward 115.3 degrees and 329.6 mas toward 153.8 degrees. The pictures give 251.1 toward 115.8 and 329.8 toward 153.6. For RW Camelopardalis the list gives the second entry 6 in 100 of the light, the pictures 8. Gaia marks this entry's brightness and motion as unreliable.

**EF Tauri: 74 or 10 in 100?** The list gives the second entry magnitude 13.16, which is 74 in 100 of the first one's light. This rests on 14 single brightnesses, about two passages, and has no color. (`g_measurements` counts passages for the two Cepheids, single strips for the others, about nine a passage.) The star itself swings between 12.4 and 13.1, so those two passages very likely caught the star and not its neighbor. The pictures show the two lights apart in 32 passages between 2015 and 2019. Read straight from them, without any star shape, the second one has 3 to 15 in 100 in every one, 9 in the middle. The pull on the place, with the real star shapes, asks for 14 (12 to 16) and shuts out 74. So the light is measured, at 10 to 14 in 100, and the list's brightness is wrong.

## second-measurement.csv

An AI agent of the same model got the pictures and places of 16 stars under numbers, and pictures of single stars from which it made its own star shapes. It didn't know which stars had passed. The mark, fixed before the data went out: at least three of our four found again, at most one of the other twelve called "two". Result: four and one. S Normae (number 04): it noticed the known faint neighbor 0.9 arcseconds away.

## exam.csv

24 pulsating stars, once as they are and once with a made-up second light (`planted_...`). 20 of the 24 were "shown twice", all at the right place (within 15 degrees and 15 in 100 of the distance, or 30 mas if closer than 100). Two were too faint. In two the program took the weaker light for the star, so the direction was turned by half a circle and the rule threw them out.

## Does the second light keep still while the star beats? (looked at afterwards)

A star of its own should. In the pictures the steady light fits better than one that beats along, in all four (4.6, 3.1, 5.1 and 5.3 errors for RW Camelopardalis, EF Tauri, V1077 Cygni and ASAS J171844-4041.4). The reader's test, straight from the pictures without any star shape, says the same: with 1 for a light that keeps still and 0 for one that beats along, the four give 1.12, 1.20, 1.13 and 1.13 (errors 0.25, 0.30, 0.49, 0.20).

The measured places say steady for RW Camelopardalis and EF Tauri and can't tell for V1077 Cygni. For ASAS J171844-4041.4 they prefer a light that changes along, by 18 to 37 in twice the logarithm of the likelihood. But they fit badly there: 2.5 to 2.9 mas are left over, four to five times as much as for the other three, and without the 8 worst of the 74 passages the preference is gone. So they decide nothing.

Its bright neighbor, 2.3 arcseconds away at 170 degrees, doesn't make the second light at 160 degrees: in the added-up pictures that is a peak of its own, and it changes sides with the direction of the scan as a light on the sky must.

## An unrelated star in front or behind?

Counted from Gaia DR3's stars within 2 arcminutes, the chance that an unrelated star with at least 2 in 100 of the light stands 60 to 500 mas away is 1 in 3,400 for EF Tauri, 1 in 2,900 for V1077 Cygni, 1 in 1,900 for ASAS J171844-4041.4, and less for RW Camelopardalis. But 2,082 stars were asked. Counted from the stars 2 to 5 arcseconds beside them, about one of the 2,082 has such an accidental neighbor, most likely a Cepheid, because Cepheids lie in the crowded Milky Way.

## The 75 Cepheids behind the expansion of the universe

71 of the 75 were among our stars. 11 had a sign and were looked at. Only RW Camelopardalis shows a second light above the limit. SV Persei is one of Marquart's four. The other 59 had no sign and were not looked at.

## What the program doesn't calculate again

The fits to the pictures, the slides of the other stars, the exam, the second measurement, the test whether the light keeps still, the chance of an unrelated star, the class of ASAS J171844-4041.4, and the reader's checks (real star shapes, 1,496 tries, light read straight from the pictures). They are here as tables or numbers only.

## Data

- ESA/Gaia/DPAC, data release 4 (December 2026): small pictures, single positions, light curves, main table, table of sliding stars. Data release 3 and VSX (AAVSO) for the kinds of the stars. ASAS-SN's list of variable stars.
- Places are Gaia DR4's, epoch 2017.5.

This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Our tables, picture and text: CC BY 4.0. Program: MIT.
