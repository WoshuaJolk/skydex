# Tables and program

`python3 findings/code/ctb-102-kronberger-80/recount.py` counts the numbers of the entry again from the tables here (plain Python, no packages, a few seconds). With `--chart` it also writes `chart.csv`, the curves of the chart.

An empty cell means: not measured, or not listed. Places are for the year 2000 unless told otherwise. "Clear", "passed" and all marks follow a plan that was written before the data were opened.

## The tables

- **members.csv:** the 132 stars that Hunt and Reffert (2023, VizieR J/A+A/673/A114) list for Kronberger 80 with a share of 0.5 or more (`member_share`). `g_mag` and `bp_rp` are Gaia's brightness and color in that list. `found_in_dr4` says whether the star has a parallax or speed row in Gaia DR4 (84 do). The parallax is as Gaia gives it, in thousandths of an arcsecond, `gaia_parallax_bias` is Gaia's own estimate of its bias, `ruwe` the quality of the fit (1 is good). `speed_sun_km_s` is counted from the Sun. `temperature_gaia_k` is from Gaia's program. The last columns are from 2MASS, `2mass_quality` has one letter each for J, H and K.
- **other-far-stars.csv:** 769 stars within 1 degree that aren't members, with a parallax below 0.25 and a speed. 393 of them pass the same limits as the members.
- **berkeley-55.csv:** 107 members of Berkeley 55, the test cluster (parallax 0.3518 in the list of Hunt and Reffert, from Gaia's earlier data, so it tests the program and not Gaia). 100 pass the limits.
- **helium.csv:** the 51 stars of test 3. `kind` tells the three groups, `in_marshall_2019_table_5` the six older stars of Marshall and others. For each line the extra light in percent and its error. `helium_word` and `line_4052_word` are the outcome of the rules. The line at 4.052 µm is mostly hydrogen, but helium has one there, too. The columns with `second_` are from another AI agent that got small pictures under numbers, without names, places or days.
- **helium-light.csv:** the single measurements behind it. `detector` 6 holds 4.76 µm, for all 51 stars, `detector` 4 holds 3.09 µm, for A to D. `day_mjd` is the day, `light_millijansky` the light of the star in a small circle, the sky around it taken off.
- **clusters-around.csv:** 332 open clusters of the same list between galactic longitude 83 and 103 and latitude -5 and 5, which is 200 square degrees.
- **chart.csv:** middle values in steps of 0.02 µm.

The stars M03 to M16 are members or marked stars, N are other stars within 15 arcminutes, F other stars 40 to 120 arcminutes away. N and F were drawn by lot among stars as bright as the M ones.

## The tests

1. **Speed.** Members with an error up to 5 km/s and no temperature above 7,000 K. Speeds are turned into the frame of radio astronomers: the Sun moves 20 km/s toward RA 270.96, Dec +30.00. The gas has -62.66 km/s at the brightest radio light (Arvidsson, Kerton and Foster 2009). Most of its other threads differ by 2 to 11 km/s. Mark: at least 3 members, middle value within 10 km/s. More than 20 km/s off would have ended the idea. If more than a third of the other far stars lay within 10 km/s, the test would have been called worth little. It was 28 in 100. Counted after the test: the middle value of five such stars lies within 10 km/s in 39 of 100 cases. That count fits the test better, and by it the test would have been called worth little.
2. **Distance.** Members with a parallax error below 0.06 and `ruwe` below 1.4. Each parallax less Gaia's bias, errors times 1.3, stars more than 4 errors from the middle value left out once, then a weighted mean. 0.015 is added as an error that all stars share. Mark: 4.3 kiloparsecs is ruled out at 4 errors or more. Berkeley 55 had to come out within 3 errors.
3. **Helium.** The even light is a smooth curve through the light on both sides of the line, with one height for each visit. A line at 4.763 µm is clear with 10 percent or more, at least 3 errors, in two pictures of two visits, and 7 percent or more without any one picture. Then 3.09 µm needs 5 percent, 2 errors, and 0.3 to 3 times the share at 4.763. Marks: no clear helium and at most two stars with clear hydrogen among the 17 F stars. In the second measurement A and B had to be clear and at most one of nine others. Three bright members were too bright for SPHEREx.
4. **Light.** Needed: 4.5 × 10^49 ultraviolet photons a second at 4.3 kiloparsecs (Arvidsson and others, a least value), times the square of the distance over 4.3. A Wolf-Rayet star gives 1.3 × 10^49 (0.4 to 8), from Crowther (2007). A hot member gives 6 × 10^48, at least 1 × 10^48. In the tables of Martins, Schaerer and Hillier (2005) the middle value is that of an ordinary (main-sequence) star of type O6.5, a giant of type O8 or a supergiant of type O9, and the least value that of an ordinary star of type O8.5 to O9. The middle value is generous for a cluster older than 5 million years. With 2 × 10^48 the sum is 0.7 to 0.8 times the need. Hot members have (J-H) - 1.83 (H-K) below 0.1 and an absolute K of -3.3 or brighter, after the dust is taken off with 0.66 times the reddening in J-K. With 0.49 instead of 0.66 the count falls from 38 to 30.

**Places.** The cluster's place is the crowded middle that one sees, RA 317.9589, Dec +52.3790, 5 arcseconds from the one in Kronberger and others (2006). From there the brightest radio light is 11.3 arcminutes away. From the middle that Hunt and Reffert give it is 11.5, from the middle value of all 132 listed members 10.6. The bubble's middle is from the columns of Anderson and others (2014), galactic 92.921, +2.823. The bubble's name there, G092.920+02.823, is rounded.

**The five speeds** are -61.0, -56.5, -62.8, -44.9 and -83.4 km/s. The three brightest stars have the first three. Nine more members, star A among them, have speeds with errors of 7 to 24 km/s and were left out, as planned. With all 14 the middle value would be -68.3, 5.6 from the gas, but they scatter so widely, from -563 to 122, that this says little.

**If the bubble is at 8.2 kiloparsecs** and not at 4.3, the cavity above it measures about 320 by 800 parsecs instead of 170 by 420 (Booth and others 2026).

## What was known before the plan, and two slips

The helium of A to D, the 1.7 arcminutes between cluster and bubble, the mean parallax in Hunt and Reffert's list, and Gaia's parallaxes of C and D were known before the plan was fixed (29 December 2026, 23:31 UTC). So the place is no test, and the distance hardly a surprise. We came to this place because A and B had been drawn by lot as ordinary comparison stars for another measurement and showed the helium.

The program for SPHEREx broke off at its start because of a wrong folder, before any star was measured. And the plan put the brightest radio light 8 arcminutes from the cluster, the place of another radio measurement. It is 11.3.

## What the program doesn't count again

- The light in SPHEREx's pictures itself, the rule's steps on single pictures and visits, and the line at 4.052 µm. `helium.csv` has their outcome.
- The second measurement. Its results stand in `helium.csv`.
- The helium at 3.09 µm of the stars other than A to D.

## Sources

Gaia DR4 (ESA/Gaia/DPAC). SPHEREx (NASA/JPL-Caltech/IPAC). WISE and AllWISE (NASA/JPL-Caltech/UCLA), map from the picture service of the CDS. 2MASS (UMass, IPAC). VizieR (CDS). Tables, text and program: CC BY 4.0.

Made with AI agents. No journal has reviewed it.
