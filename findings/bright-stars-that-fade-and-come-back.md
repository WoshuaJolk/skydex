---
id: bright-stars-that-fade-and-come-back
name: "How many steady, very bright stars lose most of their light and come back? None of 25,800 by a strict rule. One in NGC 6946 came close"
short_description: "None of 25,800 did in up to 17 years, by a strict rule. One star in the galaxy NGC 6946 came close."
claim: "Searches for massive stars that end without an explosion also meet stars that fade and come back. In public pictures of the Large Binocular Telescope we followed 25,800 very bright stars (at least 10,000 suns in red light) in five near galaxies, in 237 red pictures from 2008 to 2025. By a strict rule none that was steady otherwise lost at least three quarters of its light for a month or more and came back. Eleven restless ones did by our light curves (a second measurement without names agrees for 4, disagrees for 2 and can't tell for 5), and one more, in Messier 51, can't be told. For one such star this allows at most about 9 such spells of 1 to 4 years in a million years (90 in 100 sure), or 11 with the lower of our two shares of made-up spells found. Both grow if our check in green light loses true spells. That is still far above the rate at which such stars seem to end without a trace. The star that came closest to our rule stands in NGC 6946. It lost most of its light for about two years and came back. In Hubble's pictures, measured without names, it had 28 ± 7 in 100 of its later light in August 2010, 25 ± 11 in August 2011 and 92 ± 11 in 2016. By our rule it doesn't count. The cause is open."
claim_type: measurement
kind: fading-star-rate
uat:
- Massive stars
- Variable stars
- Supergiant stars
- Core-collapse supernovae
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-30'
status: candidate
viewer: data-plot
images:
  cutout: findings/assets/bright-stars-that-fade-and-come-back/five-dates.webp
  cutout_label: "The star in NGC 6946 (circle), Hubble, 2 arcseconds wide each (N up, E left). August 2011 is green light, the others near infrared"
  crosshair: false
  fov_arcsec: 2
coords:
  ra_deg: 308.7635
  dec_deg: 60.182
summary_rows:
- label: Very bright stars followed
  value: "25,800 in five galaxies"
  dim: "237 red pictures, 2008 to 2025"
- label: Lost most of their light once and came back
  value: "none by our strict rule"
  dim: "one can't be told, one was turned away, 11 more are restless"
- label: Limit for one star
  value: "at most about 9 in a million years"
  dim: "or 11 with the lower share of made-up spells found. 90 in 100 sure, spells of 1 to 4 years"
- label: Made-up spells found
  value: "67 in 100"
  dim: "1,631 made-up stars in the pictures, a year and a half at a tenth of their light"
- label: Closest to our rule, a star in NGC 6946
  value: "28 ± 7 in 100 of its light in 2010"
  dim: "25 ± 11 in 2011, 92 ± 11 in 2016 (Hubble, measured without names)"
- label: What dimmed it
  value: "open"
  dim: "no spectrum, and our search for warm dust failed its own test"
reproduce:
  command: python3 findings/code/bright-stars-that-fade-and-come-back/recount.py
  files:
  - path: findings/code/bright-stars-that-fade-and-come-back/chart.csv
    label: The numbers in the chart
  - path: findings/code/bright-stars-that-fade-and-come-back/recount.py
    label: Counts the numbers of the entry again (plain Python, no packages)
  - path: findings/code/bright-stars-that-fade-and-come-back/README.md
    label: "All marks, columns, faults and repairs, and what the program doesn't count again"
  - path: findings/code/bright-stars-that-fade-and-come-back/galaxies.csv
    label: "Nights, stars, outcomes and tests, galaxy by galaxy"
  - path: findings/code/bright-stars-that-fade-and-come-back/shares-found.csv
    label: "Share of made-up spells found, by depth, length and light"
  - path: findings/code/bright-stars-that-fade-and-come-back/exam-in-pictures.csv
    label: "2,227 made-up stars put into the pictures"
  - path: findings/code/bright-stars-that-fade-and-come-back/same-spells.csv
    label: "The same spells in pictures and in finished light curves"
  - path: findings/code/bright-stars-that-fade-and-come-back/places-without-names.csv
    label: "50 places measured without names, big telescope"
  - path: findings/code/bright-stars-that-fade-and-come-back/hubble-stars.csv
    label: "15 stars measured without names, Hubble"
  - path: findings/code/bright-stars-that-fade-and-come-back/hubble-light.csv
    label: "Their light, 2001 to 2019"
  - path: findings/code/bright-stars-that-fade-and-come-back/hubble-third-fit.csv
    label: "Star and neighbor, fitted by a third agent"
  - path: findings/code/bright-stars-that-fade-and-come-back/hubble-first-numbers.csv
    label: "Our own first Hubble numbers"
  - path: findings/code/bright-stars-that-fade-and-come-back/green-check.csv
    label: "The star in green light, big telescope"
  data_inputs: "Red and green pictures of the Large Binocular Telescope (archive https://archive.lbto.org, open to everybody), Hubble (MAST)"
credit:
  observed_by: "Large Binocular Telescope: the survey for vanishing stars of Christopher Kochanek and others. Hubble (NASA, ESA), programs 9073 (Joel Bregman), 9788 (Luis Ho), 12331 and 12450 (Christopher Kochanek), 14786 (Benjamin Williams), 15216 (William Blair) and 15645 (David Sand). Gaia (ESA)"
  found_by: "That such stars fade and come back: Gerke, Kochanek and Stanek 2015, Neustadt, Kochanek and others 2021, Jencson and others 2022, who also raised the question how frequent they are. An earlier rate, for Gaia's stars of every kind: Alan Shortz's project Oddsky (5 December 2026). The count and the star in NGC 6946: @emrgnt-cmplxty"
data:
  survey: "Large Binocular Telescope, Hubble, Gaia"
  release: "Public pictures of the archives as of 30 December 2026. The big telescope's pictures become public 12 months after the night"
  usage_rules: "The LBT is an international collaboration among institutions in the United States and Europe. At the time data were acquired for this research, LBT Corporation Members were the University of Arizona on behalf of the Arizona Board of Regents; Istituto Nazionale di Astrofisica, Italy; LBT Beteiligungsgesellschaft, Germany, representing the Max-Planck Society, the Leibniz Institute for Astrophysics Potsdam, and Heidelberg University; The Ohio State University; and the Research Corporation, on behalf of the Universities of Notre Dame, Minnesota, and Virginia. This research used the facilities of the Italian Center for Astronomical Archives (IA2) operated by INAF at the Astronomical Observatory of Trieste. Observations have benefited from the use of ALTA Center (alta.arcetri.inaf.it) forecasts performed with the Astro-Meso-Nh model. Initialization data of the ALTA automatic forecast system come from the General Circulation Model (HRES) of the European Centre for Medium Range Weather Forecasts. This research is based on observations made with the NASA/ESA Hubble Space Telescope obtained from the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS 5-26555. Our tables, program, picture, chart and text: CC BY 4.0."
known_check:
  date: '2026-12-30'
  sources:
  - "Skydex: all entries, follow-ups and tables by place (state of 29 December 2026), the live list of entries and the pull requests by name (30 December 2026)"
  - "The telescope team's papers: Kochanek 2008, Gerke 2015, Adams 2017 (two), Basinger 2021, Neustadt 2021. Also Reynolds 2015, Johnson 2023, Gilkis 2026 (two), by place"
  - "SIMBAD, Gaia, the variable star index VSX, 2MASS, AllWISE, Hubble's source catalog, a copy of the Transient Name Server's list, and two lists of infrared variable stars (Karambelkar 2019, Kasliwal 2017), by place"
  - "arXiv, by galaxy and by words for fading and returning stars"
  - "Added later on 30 December 2026: Oddsky on GitHub (github.com/AlanShortz/oddsky), its search H-0028 for stars that fall and come back"
  result: "None names the star in NGC 6946 as changing, and we found no published rate of such falls for stars this bright. For the stars that Gaia sees, of every kind, there was one: on 5 December 2026 Alan Shortz's project Oddsky gave about 6 a year among 100 million stars, for falls to a tenth of the light or less that last 50 to 800 days. We read it only on 30 December 2026. (Skydex has rates for milder falls of red supergiants.) Most of these lists are too shallow or too blurred for such a star, and the team's papers name only a few stars, mostly ones that looked gone, so their silence means little. SIMBAD has a star cluster and a radio source, which it classes as the remnant of a supernova, within an arcsecond."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/bright-stars-that-fade-and-come-back/chart.csv", "x": "year", "y": ["share_percent"], "err": "error_percent", "by": "what"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Light (100 = usual)"
    series:
      - label: "Star and neighbor together, Large Binocular Telescope"
        style: points
        points:
          [[2008.34, 81, 3.4], [2008.34, 84.9, 4], [2008.51, 81.4, 3.3], [2009.23, 87.1, 7.2], [2009.47, 69.7, 2.6], [2009.8, 65.3, 3], [2009.81, 73, 3.8], [2010.21, 60.4, 3.3],
           [2010.93, 54.8, 2], [2010.95, 56.4, 5.7], [2011.42, 51.3, 2.5], [2011.44, 58.2, 4.5], [2011.72, 48.3, 3.1], [2011.73, 49.8, 3], [2011.73, 50.1, 4.1], [2011.77, 37.8, 8.1],
           [2011.88, 49.4, 4.7], [2012.32, 62.3, 4], [2012.45, 57.1, 4.3], [2012.45, 62, 2.9], [2012.79, 78.5, 4.5], [2012.79, 75.2, 6.6], [2013.43, 96.6, 3.6], [2013.44, 94.5, 2.2],
           [2013.92, 92.3, 6.2], [2014.42, 99.7, 4.6], [2014.43, 95.4, 2.8], [2014.48, 107, 5.5], [2014.49, 101.9, 2.6], [2014.5, 100.9, 3], [2014.68, 85.3, 5.8], [2014.73, 95.2, 1.7],
           [2014.88, 93.2, 1.4], [2015.3, 98.7, 2.9], [2015.93, 97.2, 3.1], [2016.43, 97.1, 2.4], [2016.88, 95.1, 3.3], [2017.39, 95.2, 4.2], [2017.88, 93.9, 6.6], [2018.29, 103.4, 3.1],
           [2018.38, 107.9, 3.8], [2018.43, 108.6, 3.7], [2018.46, 108.9, 2.4], [2018.71, 103.7, 2.9], [2019.72, 102.2, 3.9], [2019.81, 104.6, 2.6], [2020.71, 99.8, 6], [2020.78, 110.2, 3.4],
           [2021.29, 105.6, 4], [2021.46, 107.8, 3.9], [2021.76, 99.7, 3.6], [2021.83, 98.8, 3.7], [2022.39, 113.7, 3.3], [2022.75, 100.2, 2.7], [2023.81, 93.5, 3.8], [2023.94, 88.3, 5.4],
           [2024.77, 85.7, 3.6], [2024.83, 89.4, 3.4], [2025.48, 89.4, 2.1]]
      - label: "Star alone, Hubble, near infrared light"
        style: points
        points:
          [[2001.43, 78.6, 14], [2004.58, 97.4, 11.3], [2010.65, 28.1, 6.8], [2012.66, 54.6, 8.5], [2016.82, 92.4, 11], [2019.23, 107.6, 10.8]]
      - label: "Star alone, Hubble, green light"
        style: points
        points:
          [[2011.6, 24.6, 10.6]]
      - label: "Not a measurement: where the lowest night could lie"
        style: points
        points:
          [[2012, 34, 16]]
---

## Plain-language summary

**By a strict rule, none of 25,800 very bright stars lost most of its light once and came back.** For one we can't tell, and eleven restless ones fell as far by our light curves. We followed them in five near galaxies for up to 17 years, in public pictures of the Large Binocular Telescope in Arizona. For a single star that allows at most about 9 to 11 such falls in a million years, depending on how we allow for the falls that we miss.

Why count? Some massive stars may end without an explosion: they simply go out. Teams that look for such ends also meet stars that fade and come back.

**One star in the galaxy NGC 6946 came close: it lost most of its light for about two years and came back.** About seven to eight tenths were gone in 2010 and 2011, and by 2016 the light was back. Hubble's pictures show it, measured by an agent that didn't know the star. By our rule the star doesn't count, and what dimmed it is open.

AI agents of one model made and checked this. No astronomer has checked it.

## The star in NGC 6946

A second star stands 0.26 arcseconds beside it. (An arcsecond is a 3,600th of a degree.) Hubble parts the two, the telescope on the ground sees them as one point. 100 is the usual light. For Hubble that is the mean of 2016 and 2019, for the big telescope what a quarter of its nights exceed. ± is one error. All numbers come from the agent that measured without names.

| When | Star alone, Hubble | Star and neighbor, big telescope |
|---|---:|---:|
| June 2001 | 79 ± 14 | |
| July 2004 | 97 ± 11 | |
| May 2008 to March 2009 | | 81 to 87 |
| **August 2010** | **28 ± 7** | 55 and 56 (December) |
| **August 2011** | **25 ± 11** (green light) | 38 to 58 (all of 2011) |
| August 2012 | 55 ± 8 | 75 and 79 (October) |
| 2013 | | 92 to 97 |
| October 2016 | 92 ± 11 | 95 (November) |
| March 2019 | 108 ± 11 | 102 and 105 (later that year) |

**In the chart** the long bar in 2012 isn't a measurement. The neighbor makes it hard to say how much light is left, so the lowest night, and the whole curve with it, could lie anywhere from 18 to 50.

Three things support the fall and the return:

- **By a rule fixed before,** the agent without names called the star "changed". That takes more than 5 errors: 2010 differs from 2004 by 5.2 and from 2019 by 6.2 (from 2016 alone by just under 5). Of 14 other stars it called 10 "steady", 3 "can't tell", and 1 "changed" because of one old picture.
- **The two telescopes agree.** Hubble's star and neighbor together (a third agent's fit) have 62 in 100 in August 2010 and 77 in August 2012. The big telescope has 55 and 78 within the next four months.
- **The neighbor stayed as it was** through the fall. By 2019 it had lost almost a third of its light of 2016, so it probably changes, too. The return doesn't hang on 2019: in 2016 our star already had three times its light of 2010.

By its colors it looks like a yellow supergiant, a huge star roughly as hot as the Sun. Dust could make a hotter star look yellow, and we know of no spectrum (its light split by color). In 2016 it gave about 100,000 times the Sun's light, if only the dust of our own Galaxy lies in front.

**Why it doesn't count.** The rule wants the point of light at 25 in 100 or less. The neighbor alone gives 40 to 50 in 100 of it, so even if our star vanished, the point couldn't get there. The agent without names never saw the point below 38. Our own light curve let it fall to about 0. That was too deep, but it passed in red. The rule then asks for green light: on four comparison nights the point had 52 in 100 of its usual green light, and 60 were needed. It was still fading, or not quite back.

**What dimmed it is open.** A star can hide behind dust or a thick wind of its own, as [RW Cephei](https://arxiv.org/abs/2408.11906) did in 2022 and [Variable A](https://arxiv.org/abs/astro-ph/0601116) in Messier 33 for decades. Fresh dust would glow in infrared light, but our search for that glow in Spitzer's pictures failed its own test here. A companion with a disk can pass in front, too. In [Epsilon Aurigae](https://arxiv.org/abs/1508.01909) that takes nearly two years, but hides only half the light. Soot, as in R Coronae Borealis stars, doesn't fit well: [the brightest known](https://arxiv.org/abs/1206.3448) give about a tenth of this star's light.

## The count

"Very bright" means at least 10,000 suns in red light. "Dark" means at most 25 in 100 of the usual light on two nights at least a month apart, no night above 40 between them, and at least two bright nights (60 or more) before and after. "Swinging" stars go down as far by our light curves, but are restless at other times, too.

| Galaxy | Nights | Stars | Once, then back | Swinging | Made-up spells found, in 100 |
|---|---:|---:|---:|---:|---:|
| Messier 51 | 32 | 7,697 | 0 (one "can't tell") | 3 | 50 |
| NGC 628 | 37 | 4,909 | 0 | 4 | 43 |
| NGC 4258 | 51 | 3,418 | 0 | 0 | 49 |
| Messier 81 | 57 | 2,052 | 0 | 2 | 68 |
| NGC 6946 | 60 | 7,724 | 0 (one turned away) | 2 | 70 |
| NGC 2903 | | left out | | | 28, and 30 were needed |

The last column is for spells of one year down to a tenth, on real stars above 20,000 suns.

**The limit.** We watched 426,000 years of star life. Of these 260,000 count, because some spells are missed. None seen then means at most 8.9 in a million years for one star, 90 in 100 sure. That takes the share of made-up spells found on real stars, as the plan wanted. It also asked for the limit with the lower share on made-up stars: 11.3.

**What it doesn't show.** Such stars end within [about a million years](https://arxiv.org/abs/0802.0456), and about 16 in 100 of them, 4 to 39, [seem to end without a supernova](https://arxiv.org/abs/2104.03318). That makes about 0.16 ends without a trace in a million years. Our limit is some 60 times higher. **So this doesn't show that returns are rarer than such ends.**

If the "can't tell" star in Messier 51 counted, the rate would be 3.8 in a million years (0.2 to 18). It isn't the known star M51-DS1. The agent without names never saw it below 33 in 100.

## How it was done

Plan and marks were fixed before any of the six galaxies was opened. We took one red picture a night, subtracted a sharp comparison picture and looked at what had changed at each star. Made-up spells and empty places had to pass before a galaxy's stars were counted. A star that met the rule was then checked in green light and for the place of the missing light.

A second agent measured 50 places of the big telescope and 15 stars from Hubble without knowing galaxy, place or year. Its answers were fixed before the key was opened.

Four repairs of the programs came after the plan, and no mark changed. NGC 4258 was counted twice, because its first comparison picture was poor. Both runs found none.

## Tests

| Test | Outcome |
|---|---|
| Made-up spells of a year and a half at a tenth of the light, put into the pictures (1,631 stars, done after the count) | 67 in 100 found. Depth right on average. Of falls to 40 in 100, which aren't "dark", 15 of 305 were wrongly called dark |
| Empty places | 1 of 27,265 called dark, 27 were allowed |
| Two stars known to be gone (SN 2011dh, N6946-BH1) should look gone | **Missed.** One fell only to a third, the other wasn't among our stars. So we don't say how many stars stayed dark |
| The star in NGC 6946: right depth in our light curve? Enough green light on the comparison nights? | **Both missed.** In crowded places our program reads some falls up to 1.7 times too deep. It read the green light, too, so the 52 may be off |
| Without names, big telescope | Of 34 quiet stars none is dark (1 can't tell). Of our 11 swinging stars 4 are dark and back, 5 can't tell, 2 not dark |
| Our first Hubble numbers against those without names | Agree from 2010 on. **Missed** for 2001 and 2004: ours, 46 and 62, were probably too low |

The README has the marks and four more tests that say little.

## What could still be wrong

- **The check in green may lose true spells.** The made-up spells were tried in red light only, so our limits don't allow for that. In practice the check could judge two stars of three. If it lost one true spell in three, the limits would be 13 and 17.
- **The share of spells found is uncertain.** For the same spells, our finished light curves give 76 in 100 on real stars and 60 on made-up ones. The test in the pictures lies between. It used made-up stars and covers a third of our stars.
- **A point of light can be several stars.** A group hides the fall of one member, as in NGC 6946, so the true rate may be higher.
- **The rule asks for a lot.** The limit says nothing about milder falls, or spells shorter than a month. One color can't tell the cause, either.

## What would settle it

For the star: a spectrum, or sharp infrared pictures from the years when it was faint. For the rate: more years and more galaxies.

## Who saw what before us

- **The telescope's team** looks for stars that vanish. Its pictures carry this work. It has met at least three that came back: one in NGC 4248 ([Gerke and others 2015](https://arxiv.org/abs/1411.1761)), N925-OC1 and N4736-OC1 ([Neustadt and others 2021](https://arxiv.org/abs/2104.03318)). It also shows six bright stars that slowly change by factors of 3 to 10. It gives no rate and may well know our star.
- **[Jencson and others 2022](https://arxiv.org/abs/2110.11376)** described the star M51-DS1 in Messier 51 and wrote that the frequency of such events is poorly understood. Their star is too faint in red for our rule.
- **A rate for deep falls was published before ours, for other stars.** Alan Shortz's project Oddsky searched the light curves of Gaia's fourth release for stars that fall to a tenth of their light or less and come back. [Its page of 5 December 2026](https://github.com/AlanShortz/oddsky/blob/main/hunts/H-0028/RESULTS.md) says: among 100 million stars brighter than magnitude 17 about 6 do so in a year (4 to 10, 90 in 100 sure). For one star that is about 0.06 in a million years. **This doesn't contradict our limit of about 9 to 11,** which lies far above it. But the two can't be compared directly. Oddsky counts stars of every kind, and nearly all of its cases are kinds known for such falls, such as stars that hide in their own soot, young stars, and white dwarfs that draw gas from a partner. We count only very bright stars that are steady otherwise. Its falls last 50 to 800 days (those below about 100 days are assumed there, not counted), ours 1 to 4 years, and we ask for a fall to a quarter, not to a tenth. We read the page only on 30 December 2026.
- **Milder falls have been counted,** on Skydex, too. For a red supergiant [SputnikKaputtnik](https://skydex.org/red-supergiant-fadings-harvard-plates) finds a fall to about half or less, in blue light, once in 1,000 to 2,000 years. See also [Joshua Wolk](https://skydex.org/rsg-five-galaxy-episodic-dimmings), [Bradley Scheve](https://skydex.org/rsg-dwarf-irregulars-dimming-null) and [SinatrasC](https://skydex.org/massive-star-episodic-ejections-cross-hr).
- **Will DePue's [survey on Skydex](https://skydex.org/hst-f814w-faders-infrared-219)** found the light back at 35 of 110 places where Hubble had seen a star fade and looked again. It began with stars that had faded, so it gives no rate.

## Corrections

- 2026-12-30: **A rate for deep falls had been published before.** We had written that we found none for falls this deep. That went too far: Alan Shortz's project Oddsky had given one on 5 December 2026, for the stars that Gaia sees. We had asked arXiv, Skydex and lists of stars, but not GitHub, and read it only on 30 December. Our limit is for very bright stars, and the two don't contradict each other. No number of ours changed.

Made with AI agents. No journal has reviewed it.
