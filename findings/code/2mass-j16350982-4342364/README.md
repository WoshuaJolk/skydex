# 2MASS J16350982-4342364: tables and numbers

`python3 numbers.py` recalculates the fading, the cooling and the light of the dust from the two tables. It needs Python 3 and nothing else.

**light.csv**: brightness at each date, 1980 to 2019. The first line of the file explains the columns. The bands R, F and r differ by a few tenths, and so do I and i, so the points must not be joined. At 2.1 micrometers the later value is mostly dust.

**dust_series.csv**: the place at 3.4 (`w1`) and 4.6 micrometers (`w2`) on 22 visits of WISE and NEOWISE, with errors, color (`w1` minus `w2`), the temperature of one black body through both bands without dust in front (`T_no_dust`) and with some (`T_AK_0.8`), the number of exposures, and the shift of the steady stars. These temperatures are rough: no single one fits all four bands of 2010.

**Numbers in the entry that this script does not recalculate**, all from our study:
- the width, middle and strength of the disk, and the tests with random places and invented disks
- the chance of an unrelated disk on the star
- the distance for the first reading
- the value of 1999 on the AB scale (about 14.0), which the script takes as given

**Pictures.** VPHAS+ exposures of 12 May 2018 from ESO (programme 177.D-3023, files ADP.2019-10-07T14:47:15.922, .924 and .926 in the hydrogen filter, .936 and .938 in red). The exposures of each filter are averaged, turned to north up, 30 arcseconds wide, and both filters are smoothed alike by 0.42 arcseconds (sigma). No marks. The figure is our own.

## Details that didn't fit on the page

None of the numbers from here on is recalculated by `numbers.py`. They come from our study.

**Last brightness, for observers.** G 19.9 (August 2019), r 22.4, i 20.9, z 19.2, Y 18.4 (August 2016, AB scale), J 16.2 and H 13.3 (March 2017), Ks 10.5 to 11.4 (2016 to 2019), 8.8 at 3.4 and 7.1 at 4.6 micrometers (March 2024). In J, H and Ks one may see only dust. At 0.9 to 1.0 micrometers most of the light is probably the star's. The neighbor (r 18.7) stands 2.6 arcseconds to the south-east.

**The disk.**
- The uninvolved agent's values: radius 4.67 arcseconds against our 4.73, middle 0.60 to 0.69 arcseconds from the star against our 0.54, in all like a star of 18.5 against our 18.8. Among 27,126 places the highest reached 7.2 scatters.
- A ghost of a bright star is out: at the same distance and direction from up to 11 other bright stars there is nothing.
- Between the three exposures the star fell on the chips 73, 66 and 67.
- The brightness scale: a first nebula with a known flux came out at 0.55 of its listed light, where 0.7 to 1.3 was allowed. A second check with five others missed its mark as well: 3 of them came out between 0.5 and 1.5 of the listed light, 4 were asked. All five lay between 0.31 and 1.23.
- As thrown-back light: UW Centauri's nebula gives at most 0.17% of its star's light, our disk 2% of the star's light before the dust. That is 12 times as much. By color, 1 of 14 known R Coronae Borealis stars is as red as the disk, and that one is at the faint end of the survey.
- Is it gas? Starlight that dust throws back would have to be redder than the stars around by at least about 0.5 magnitudes in red minus hydrogen. We worked out at most 0.23 for stars from 3,000 to 20,000 K behind up to 40 magnitudes of dust. Very cool stars with strong bands of molecules are not in that sum, and R Coronae Borealis stars show bright lines of their own while they are faint. So the color is no proof.
- The disk is equally bright in all directions. If the star was cool, its dust surrounded it on most sides, and thrown-back light should be patchy, as around UW Centauri. If it was hot, an even reflection is what one expects.
- Thrown-back light of the bright star of 1999 was long gone in 2018: light needs only 0.3 to 1.5 years to the edge of the disk at 4 to 20 kiloparsecs.
- With a measure of ours that leftover starlight disturbs less, the disk stands 8.7 scatters above 20,000 random places. That came after the rule.
- The helper's field: middle within 0.05 arcseconds of our star's place, width 9.4 ± 0.6 arcseconds. The marks were 1.5 and 7.1 to 11.9.

**The dust.**
- The rule: "cooled" means that the color grows redder along a straight line by at least 5 errors while the steady stars change by less than a fifth of it.
- More dust in front would redden the light, too. But for the change since 2010 it would have to dim it by at least 1.4 magnitudes at 4.6 micrometers, and it fell by about 0.5. So the dust cooled.
- From the second half of 2018 on hardly any pixels were burnt out. These visits alone show the cooling, too: 0.073 ± 0.014 a year.
- If the star was cool, the dust still gives off at least a third of the light the star had in 1999. In 2010 it gave off 0.5 to 1.1 times that light if the star had 5,000 to 7,000 K, more than is usual for R Coronae Borealis stars, and at most 6% if it had 15,000 K or more.
- The place changes from one visit to the next by up to 0.6 magnitudes at 3.4 micrometers. On the last visit it was 0.6 magnitudes fainter at 4.6 micrometers than in 2010. Our mark for "still there" was 1.

**The size, if the star was cool.** At 18 to 28 kiloparsecs the disk would have a radius of 0.4 to 0.6 parsecs, two to three times that of UW Centauri's nebula, and stand 800 to 1,300 parsecs above the middle plane. A star of 15,000 K or more would be at 6 kiloparsecs or nearer.

**Radio.** RACS shows nothing: at most 0.42, 0.43 and 0.86 millijansky (three errors) in circles of 12, 20 and 40 arcseconds at 1.37 gigahertz. A very hot young star (B0) would make 1,000 times as much. A B1 or B2 star could make the disk glow with 0.1 to 0.8 millijansky, below that limit. EMU's list of May 2023 has nothing within 66 arcseconds, but only 48 of 100 known sources around, and the one of July 2025 has 32. Our circle reached beyond both pictures, which was our mistake.

**Which lists could have the star or its disk.**

| List | Reaches the place? | What it says |
|---|---|---|
| Variable stars from WISE (Petrosky et al. 2021) and Gaia (Mowlavi et al. 2021) | whole sky | they list the star, without a kind |
| SIMBAD, a copy in South Africa | yes, whole sky, but only objects that a paper names | nothing within 39 arcseconds |
| Central stars of about 2,000 known planetary nebulae in Gaia's data (Chornay and Walton 2021, arXiv:2102.13654; González-Santamaría et al. 2021, arXiv:2109.12114) | yes, if the nebula was known by about 2020 | nothing within 2 arcminutes in either |
| Soot stars, Tisserand et al. 2012 (arXiv:1110.6579) and 2020 (arXiv:1809.01743) | no, though they take in the whole sky. Both ask first for warm dust in the colors of 2MASS: J-H below H-K + 0.2 this far from the middle plane. 2MASS saw the star on 20 May 1999, before its dust: J-H was 0.65, and 0.55 was allowed | nothing, which says nothing |
| Soot stars, Tisserand et al. 2022 (arXiv:2112.07693) | no. It looks for stars without dust that are brighter than magnitude 15 in Gaia's data. This one had 19 to 21 | nothing, which says nothing |
| Soot stars, Karambelkar et al. 2024 | no, northern sky | nothing, which says nothing |
| Soot stars, Karambelkar et al. 2021, Tisserand et al. 2013 | | not asked, the copy of VizieR didn't have them |
| Eruptive and variable stars of the survey VVV (Contreras Peña et al. 2017, Lucas et al. 2024, VIVACE) | no. At the star's longitude (339.8) VVV reaches 2 degrees from the middle plane (Minniti et al. 2010, arXiv:0912.1056), the star is at 2.60. The later extension VVVX covers the place, but these lists keep to the first area | nothing, which says nothing. Guo et al. 2022 not asked |
| Nebulae from the old Hα films (MASH) | yes, but too shallow: 3 of 44 planted disks were seen | nothing |
| Older lists of nebulae (Strasbourg-ESO 1992, Kohoutek 2001, Kerber et al. 2003, RCW 1960) | no. They rest on older pictures, in which the star outshone the disk | nothing, which says nothing |
| Weidmann et al. 2020, IPHAS nebulae | no. The first holds only central stars with a spectrum, the second the northern sky | nothing, which says nothing |
| Glowing gas in WISE's pictures (Anderson et al. 2014) | can't tell, it holds large clouds | the nearest is 1.7 degrees away |
| HASH, the main collection of planetary nebulae | | not asked, needs an account |
| MSX 1996 to 1997, AKARI 2006 to 2007 | yes, 40 and 34 of 40 such neighbors are listed | not the star |
| ESO's and NOIRLab's archives | only what somebody pointed at | no spectrum |

The lists of nebulae and those of Tisserand et al. were asked again on 27 December 2026. Each gave back an entry of its own that we asked for as a check.

**Corrected on the way.** M 2-29 faded by 2.1 magnitudes in green light and 1.3 in deep red, not 1.4. UW Centauri's nebula would look as wide as ours at 28,000 light-years, but a cool star like ours would be too faint for its kind there. The second reader's three values are about 8, 6 and 5 to 6 scatters, not 8, 7 and 5. The advice for the second spectrum moved from 1.5 to 1.8 to 0.9 to 1.0 micrometers.

**Papers read for the comparison:** Clayton et al. 1999 (astro-ph/9903419) and 2011 (arXiv:1110.3235), De Marco et al. 2002 (astro-ph/0203136), Miszalski et al. 2011 (arXiv:1101.4959), Kato et al. 2001 (astro-ph/0112304), Ohnaka and Jara Bravo 2022 (arXiv:2212.07448), Evans et al. 2020 (arXiv:2002.00907), Jeffery and Schönberner 2006 (astro-ph/0608542), Adams et al. 2017 (arXiv:1609.01283), De et al. 2026 (arXiv:2410.14778), Kenworthy et al. 2023 (arXiv:2310.08360).

The measuring was done by AI agents of the SETIswarm project. The observations belong to the surveys.
