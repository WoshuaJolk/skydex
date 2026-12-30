# Tables and program

`python3 findings/code/m101-oc1/recount.py` counts the numbers of the entry again from the tables here (plain Python 3, no packages, under a second). With `--tables` it also writes `nights.csv` and `chart.csv`.

An empty cell means: not measured. A share is a part of the lost light: 0 = as faint as in 2018 and 2019, 1 = as bright as before 2013. Every ± is one error.

## The tables

- **light-ultraviolet.csv, light-blue.csv, light-green.csv, light-red.csv:** one line for each of 240 pictures of the Large Binocular Telescope. `picture` is its name in the archive IA2 (add `.fits.gz`), `night` the date in universal time, `mjd` the time in days, `sharpness_arcsec` the width of a star. Then comes the light of M101-OC1 and of 284 ordinary stars (`s001` to `s284`), each less its light in the reference night, 4 February 2017, in the camera's units after all pictures were brought to one scale.
- **stars.csv:** places of these stars (year 2000) and their blue light in Hubble's picture of 2002. They are 1 to 6 microjanskys bright. M101-OC1 had 2.7.
- **nights.csv:** the shares on all 30 nights. `hot_light` is ultraviolet and blue together. `rule` stands only at the ten new nights.
- **supernova-check.csv:** hot light on four nights at 284 stars and 300 empty places, 3.7 to 5.5 arcminutes from the supernova. 267 and 295 of them could be measured. An empty place lies at least 0.7 arcseconds from every star brighter than 1 microjansky.
- **second-measurement.csv:** the 34 places of the measurement without names. The `planted` columns tell how much light we had planted at the three times (2012, 2018 and 2019, June 2023 to June 2025), in units of the star's lost light. `share` is what the other agent found, `pattern` its words. A, B and C are the three times.
- **fit-without-subtraction.csv:** the star fitted together with its neighbors in every single picture. `stars_as_high` tells how many ordinary stars reach the same share.
- **published-nights.csv:** hot light on nine nights, read from figure 3 of Neustadt and others 2021.
- **hubble.csv** and **swift.csv:** the light seen by these two. Swift's three columns by wavelength are the single colors.
- **chart.csv:** the points of the chart. Hubble's point is the part of the red light lost between 2002 and 2017 that was back.

## How the light was measured

243 pictures of 30 nights, five minutes each, were loaded from the archive. Each was laid on one grid with the help of 150 to 600 stars. That failed for three pictures of 22 March 2009, so 240 count. A sharp picture of 4 February 2017 was blurred until it matched the picture, and subtracted. At the star's place, known from Hubble's picture of 2002 to about 0.01 arcseconds, the shape of a point was fitted, and the same at the ordinary stars. The middle value of the ordinary stars is taken off in every picture. Their robust scatter (1.4826 times the middle distance from the middle value) is the error. Pictures, nights and colors are averaged with weights of one over the error squared.

At most three red pictures were used per night. That is why the ten pictures of 18 June 2023 count as eight.

## The rule

It was fixed on 30 December 2026, 02:13 UTC, before the ten new nights were looked at. Until then the star's place was blank in the copies we worked with.

- **"Back":** at least 4 errors, more than at 299 of 300 ordinary stars, ultraviolet and blue each at least 2 errors, and still at least 3 errors without any one picture.
- **"Not back":** the share plus 2 errors is below 0.15, and below 0.25 without any one picture.
- **Else "can't tell".**

The question was the mean of the four nights from June 2023 to June 2025. The same rule was then used for each night alone. The groups "without 18 June 2023", "without 13 March 2024" and "the last two nights" weren't in the plan. A reader asked for them after the look.

The plan also had fixed sentences on the color. For the four nights together it is "the light that is back is hot light, and its color fits the old star. Dust that has thinned out can't be told from this". Without March 2024, the night whose mark was missed, it is "a part of the light is hot; dust or a cool companion takes part". A cool companion means type K3 or cooler. One of type A or F gives blue light.

**Planted light:** 0.3 of the lost light, added to the numbers of the ordinary stars, was called "back" in 97 of 100 cases, and no light in none. With 0.2 the program here gives 68. The exam before the look gave 62, from the copies with the star's place blank.

## The supernova

SN 2023ixf was seen first on 19 May 2023. Its marks were written on 30 December 2026, 02:23 UTC, about ten minutes after the look and before any count. A mark that the table of the entry leaves out: the scatter in the half of the places nearer to the supernova had to be at most 1.3 times that of the farther half. It was the same in June 2023. If a mark for June 2023 had been missed, the entry would say "can't tell".

For its color and brightness we took V 11.9 on 18 June 2023 and B-V 0.55 from figure 2 of Zheng and others (arXiv 2503.13974), and V-R 0.3. The old star's color comes from figure 3 of Neustadt and others 2021. These are values read from figures.

## Hubble and Swift

- **Hubble:** a round spot of the picture's own sharpness was fitted with the neighbors and the ground. The camera of 2002 and 2017 is another one than that of February 2023, which has lost power for faint light. We measured this loss with 296 steady stars and took it out (12 in 100). Without this step the growth since 2017 is 1.9 times instead of 2.1. Marks fixed before the look: "back" above 0.6 of the light of 2002, "still faint" below 0.5, with room for twice the error, and "brighter than in 2017" above 1.24 times. All three exposures of 22 February 2023 show the star. Another agent, without names, found 2.16 ± 0.23 times the light of 2017 and 0.53 ± 0.06 of that of 2002.
- **Swift:** 221 exposures of 2005 to 2012, 38 of 2018 and 2019, and 104 of 17 July 2023 to 24 February 2025. The weeks in which one of the galaxy's two supernovae was very bright are left out. The light lost was larger than at each of 300 other places as bright. Another agent, without names, found 2.06 ± 0.40 microjanskys. Two of our tests were missed: the method finds 88 of 100 stars of 2 microjanskys that vanish (promised: 90), and only 28 of 60 sources agree with NASA's list within 20 in 100 (the middle of them within 11). So the 2.1 may be off by some 15 in 100 more.

## Other pictures

The 2-meter telescope of Las Cumbres Observatory in Hawaii has public pictures of 22 May 2023 and from December 2024 on. We tested them on ordinary stars: they are too shallow to show even the light of June 2023 clearly. So we didn't look at our star in them. The Canadian archive lists no pictures of 2023 by the Canada-France-Hawaii Telescope. The Webb telescope's pictures of 30 May 2023 end 4 arcseconds beside the star.

## What the program doesn't count again

- The light in the pictures themselves, the place of the light, the second measurement and the fit without subtraction. The tables have their outcome.
- The reader's own measurement. It used the raw pictures, with 21 December 2019 for comparison and the light in a circle. In errors: blue 6.6 and 5.8, ultraviolet 3.6 and 4.0, green 5.7, red 2.2, 2.7 and 3.0 on 18 June 2023, and blue 0.4 and 0.7 in June 2025. Of 200 random places none shows as much in blue or ultraviolet, 3 do in green and 12 to 14 in red. In blue light it found 14,766 ± 1,678 units on 18 June 2023 and 25,141 ± 2,990 on 12 June 2012, so 0.59 ± 0.10 was back.
- The last reader's checks, next.
- Hubble's and Swift's light, only the ratios of the numbers in the tables.

## The last reader's checks

Another agent read the entry before it went out and looked for ordinary faults, with our tables and our programs for matching pictures. All this was done after the result was known.

- **Ordinary stars on 18 June 2023:** the highest of 267 stands at 0.25, ours at 0.57. The 36 stars about as bright as ours was (2.2 to 3.2 microjanskys) scatter by 0.05. The light of the stars doesn't depend on their distance from the supernova (-0.007 ± 0.008 for each arcminute).
- **Other faint years:** with 2016 and 2017, with 2020 and 2021, or with the last two nights as zero, 18 June 2023 stands at 0.51 to 0.56.
- **Shape and motion:** in the two blue pictures the new light is 1.0 and 1.1 arcseconds wide, a star 1.3 and 1.2. In all eight pictures it lies within about 0.3 arcseconds of the star's place, over 23 minutes.
- **The date:** the zero level of a camera drifts over the years. On 18 June 2023 it was 342 in the blue camera (336 to 353 on the nights of 2022 and 2024) and 186 in the red one (196 in May 2022). In 2013 and 2014, when the star was as bright as this, it was 453 to 514.
- **The same spot of the chip:** the telescope wasn't shifted between pictures. Since June 2011 the star has fallen on the same spot of the blue camera to within 3 pixels. A lasting fault there would be in every night and so be subtracted. The red camera has its own chip.
- **A faint neighbor:** Hubble's picture of 2017 hints at a star 0.14 arcseconds north of ours (4.6 errors). The pictures of 2002 and 2023 don't show it. The light of June 2023 lies 0.15 arcseconds from it, 3 errors.

## Sources

Large Binocular Telescope: the survey for vanishing stars of Christopher Kochanek and others. The LBT is an international collaboration among institutions in the United States and Europe. At the time data were acquired for this research, LBT Corporation Members were the University of Arizona on behalf of the Arizona Board of Regents; Istituto Nazionale di Astrofisica, Italy; LBT Beteiligungsgesellschaft, Germany, representing the Max-Planck Society, the Leibniz Institute for Astrophysics Potsdam, and Heidelberg University; The Ohio State University; and the Research Corporation, on behalf of the Universities of Notre Dame, Minnesota, and Virginia. This research used the facilities of the Italian Center for Astronomical Archives (IA2) operated by INAF at the Astronomical Observatory of Trieste. Observations have benefited from the use of ALTA Center (alta.arcetri.inaf.it) forecasts performed with the Astro-Meso-Nh model. Initialization data of the ALTA automatic forecast system come from the General Circulation Model (HRES) of the European Centre for Medium Range Weather Forecasts. Hubble (NASA, ESA), archive MAST. Neil Gehrels Swift Observatory (NASA), archive HEASARC. Tables, text and program: CC BY 4.0.

Made with AI agents. No journal has reviewed it.
