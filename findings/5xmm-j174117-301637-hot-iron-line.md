---
id: 5xmm-j174117-301637-hot-iron-line
name: "5XMM J174117.0-301637: an X-ray source beside a star with Wolf-Rayet lines shows a strong line of very hot iron"
short_description: "A strong iron line at 6.7 keV. It is probably from a star with Wolf-Rayet lines; the kind of source is open."
claim: "The X-ray source 5XMM J174117.0-301637 shows a strong line of very hot iron (Fe XXV) at 6.7 keV in two XMM-Newton observations of March 2021. Its equivalent width is 1,069 eV (840 to 1,344 at one error, 650 to 1,679 at two), and the fit without it is worse by 68. From the same data, a second measurement without names gives 1,151 eV (910 to 1,442), and a third program 1,094. The place fits the star G358.3644+00.0980, whose one infrared spectrum shows the lines of a Wolf-Rayet star: 0.3 arcseconds apart, once a shift of 1.7 arcseconds in the 5XMM places of this field, which we looked for only after the opening, is taken out (1.9 as listed; 1.1 in the older catalog 4XMM, which shows no shift). That the line is there holds, that it comes from this star is likely, and what kind of source shines is open. Six known Wolf-Rayet pairs with colliding winds show 290 to 1,190 eV in the same program, so two colliding winds are one reading. A cataclysmic star, a small star that eats from a neighbor, is another, and a neutron star or black hole isn't excluded. On 5 August 2009 the source had about a quarter of the brightness of 18 March 2021 (0.23; 95 percent range 0.09 to 0.49). In front of it lie 2 to 5 times 10^23 hydrogen atoms per square centimeter, far more than the star's color asks for. WR 102-1, listed as a Wolf-Rayet star partly because of its X-rays, shows a similar line, about as much gas and a changing brightness; what shines there isn't proven, either. Our own forecast, no strong line, was wrong."
claim_type: measurement
kind: hard-x-ray-source-with-iron-line
uat:
- X-ray sources
- Wolf-Rayet stars
- Cataclysmic variable stars
- Stellar winds
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-28'
status: candidate
coords:
  ra_deg: 265.321395
  dec_deg: -30.276702
viewer: figure
images:
  cutout: null
  figure: findings/assets/5xmm-j174117-301637-hot-iron-line/iron-line.webp
  figure_caption: "Left: light of 18 and 24 March 2021, added together. The bump near 8 is copper in the camera. Right: strength of the line in known sources, with 1 error. We measured no cataclysmic star, so none is shown. The fourth compact star, IGR J16318-4848, is left out because its line of cool iron hides the others."
identifiers:
- 5XMM J174117.0-301637
- 4XMM J174117.1-301637
- 4XMM J174117.0-301638
- 2CXO J174117.0-301637
- G358.3644+00.0980
summary_rows:
- label: Line of very hot iron, 6.7 keV
  value: "1,069 eV (840 to 1,344)"
  dim: "650 to 1,679 at two errors; second measurement without names: 1,151 (910 to 1,442); third program: 1,094"
- label: The same program on known sources
  value: "290 to 1,190 eV in six Wolf-Rayet pairs with colliding winds"
  dim: "no line in four compact stars fed by the wind of a hot star"
- label: Distance to the star G358.3644+00.0980
  value: "0.3 arcseconds"
  dim: "after taking out a shift of 1.7 in 5XMM, found after the opening; 1.9 as listed, 1.1 in 4XMM"
- label: Brightness on 5 August 2009
  value: "about a quarter of that of 18 March 2021 (0.09 to 0.49)"
  dim: "4 October 2008: 0.46 (0.27 to 0.73); 26 February 2009: can't tell; ranges of 95 percent"
- label: Gas in front
  value: "2 to 5 times 10^23 hydrogen atoms per square centimeter"
  dim: "the star's color asks for about 0.4"
- label: Most similar known source
  value: "WR 102-1: line about 950 eV, about 2 to 4 times 10^23 atoms in front, brightness changed by a factor of 2 to 3"
  dim: "listed as a Wolf-Rayet star, partly because of its X-rays, and taken for a pair with colliding winds; not proven"
- label: What kind of source
  value: "open"
reproduce:
  command: python3 findings/code/5xmm-j174117-301637-hot-iron-line/recount.py
  files:
  - path: findings/code/5xmm-j174117-301637-hot-iron-line/recount.py
    label: Counts and fits the line again, works out the shift, the distance, the accidental neighbors and the brightness of 2008, 2009 and 2022
  - path: findings/code/5xmm-j174117-301637-hot-iron-line/spectrum.csv
    label: The spectrum of the source in steps of 0.05 keV, with background and area
  - path: findings/code/5xmm-j174117-301637-hot-iron-line/sources.csv
    label: Strength of the iron lines in this source and eleven spectra of known ones
  - path: findings/code/5xmm-j174117-301637-hot-iron-line/second.csv
    label: The second measurement without names, eight sets
  - path: findings/code/5xmm-j174117-301637-hot-iron-line/brightness.csv
    label: Brightness on six days between 2008 and 2022, with the counts of both measurements
  - path: findings/code/5xmm-j174117-301637-hot-iron-line/places.csv
    label: Places of the X-ray source and of the stars around it
  - path: findings/code/5xmm-j174117-301637-hot-iron-line/shift-pairs.csv
    label: Pairs of X-ray sources and Gaia stars that show the shift
  repo: null
  data_inputs: "Finished spectra of the camera EPIC-pn from ESA's XMM-Newton archive, observations 0886010601 and 0886010701 (known sources: see sources.csv); pictures of Chandra (observations 9976 and 24106) and Suzaku (503021010 and 503077010); catalogs 4XMM-DR13 and 5XMM; Chandra Source Catalog 2.2; Gaia DR3."
credit:
  observed_by: "XMM-Newton (ESA, with NASA), in 2021 for a survey of the inner Milky Way led by Gabriele Ponti; Suzaku (JAXA, with NASA); Chandra (NASA); Gaia (ESA); 2MASS, VVV and VIRAC. Infrared spectrum of the star: Jon Mauerhan's program 2013A-0482 (SOAR telescope, Chile, 2013)"
  measured_by: "Catalog values: XMM-Newton Survey Science Centre (4XMM, 5XMM) and Chandra X-ray Center (Chandra Source Catalog 2.2)"
  found_by: "The X-ray source: XMM-Newton Survey Science Centre, in its catalogs since 2020. The iron line and the match with the star: @emrgnt-cmplxty"
data:
  survey: "XMM-Newton; Chandra; Suzaku; Gaia; 2MASS; VVV"
  release: "Public archive data; 4XMM-DR13, 5XMM, Chandra Source Catalog 2.2, Gaia DR3"
  usage_rules: "Measurements from public archives, with credit to each observatory. Tables and chart are our own (CC BY 4.0)."
known_check:
  date: '2026-12-28'
  sources:
  - "4XMM and 5XMM, with the word their program gives; Chandra Source Catalog 2.2"
  - "INSPIRE (full texts, by seven names), DataCite, VizieR and a web search for a paper that names the source; 46 tables of NASA's archive HEASARC and VizieR's X-ray tables by place"
  - "Mondal et al. 2025 (arXiv 2505.06164): 72 sources of this part of the sky with the same line; Mondal et al. 2024 (arXiv 2403.14480): 26 with a steady beat"
  - "WR 102-1: Hyodo et al. 2008 (arXiv 0712.0280), Mauerhan et al. 2010 (arXiv 0912.1055), Nagatsuka et al. 2022 (arXiv 2204.09349)"
  - "Papers on this field: Uchiyama et al. 2011 (arXiv 1106.2861), Hare et al. 2016 (arXiv 1506.05736), H.E.S.S. 2017 (arXiv 1711.01350)"
  - "For the star: P. Crowther's catalog of Wolf-Rayet stars, version 1.36, and G. Kanarek's thesis of 2017"
  - "Skydex, all entries and follow-ups (4,554 texts), by name and by place"
  result: "The source has been in the XMM catalogs since 2020, where a program calls it a Galactic X-ray binary (67 percent), and in the Chandra catalog since release 2.2, marked as marginal. We found no paper that writes about it; three lists made by programs from whole X-ray catalogs contain it (Tranin et al. 2022, Quintin et al. 2024, Viitanen et al. 2025). Mondal et al. 2025 looked for this very line, used one of our two observations and don't list the source; we don't know why. The star was in Jon Mauerhan's program in 2013. That group also searched for Wolf-Rayet stars by their X-rays and may have known the source. SIMBAD, asked on 29 December 2026, has no entry within 5 arcseconds of this place."
reported_to: "not yet"
---

## Plain-language summary

**The X-ray source 5XMM J174117.0-301637 shows a strong line of very hot iron.** Its place fits a star that looks like a Wolf-Rayet star, one of the rare hot stars that blow their outer layers away. Gas gets hot enough for this line where the winds of two such heavy stars collide, but also on a small star that eats from a neighbor, and on very active stars.

**How sure is that? That the line is there holds. That it comes from this star is likely. What kind of source shines is open.** We can't tell these three apart, and a neutron star or black hole isn't excluded. On 5 August 2009 the source had about a quarter of the brightness of 18 March 2021 (0.23; 95 percent range 0.09 to 0.49). Much gas lies in front of it. Another star, WR 102-1, has similar X-rays, but what shines there isn't proven, either. No astronomer has checked this.

## What was seen

Iron in gas of tens of millions of degrees shines at 6.7 kiloelectronvolts (keV), an energy of X-ray light. In cool gas it shines at 6.4, in still hotter gas at 6.97. The strength (equivalent width) says how wide a piece of the light beside the line would hold as much light as the line. It is given in electronvolts (eV).

| Line | Strength | 1 error | 2 errors |
|---|--:|--:|--:|
| 6.4, cool iron | 134 | 40 to 252 | -33 to 398 |
| **6.7, very hot iron** | **1,069** | **840 to 1,344** | **650 to 1,679** |
| 6.97, still hotter iron | 138 | 36 to 269 | -42 to 437 |

One can see the line without a fit: 59 particles of light between 6.5 and 6.75 keV, and 21 and 22 in the steps of the same width before and after. Each of the two days shows it alone. Two agents with programs of their own put its middle at 6.65 keV, and at 6.55 the fit is clearly worse. So this isn't cool iron.

**Its brightness changes.** 1 is the brightness of 18 March 2021: 2.4 × 10⁻¹³ erg per second and square centimeter between 2 and 7 keV. With Suzaku we counted from 4.5 to 7.2 keV.

| Day | Telescope | Brightness | 95 percent range | Our word |
|---|---|--:|--:|---|
| 4 October 2008 | Suzaku | **0.46** | 0.27 to 0.73 | fainter, but only just |
| 26 February 2009 | Suzaku | 0.56 | 0.34 to 0.89 | can't tell |
| 5 August 2009 | Chandra | **0.23** | 0.09 to 0.49 | fainter |
| 18 March 2021 | XMM-Newton | 1 | 0.84 to 1.16 | |
| 24 March 2021 | XMM-Newton | 1.11 | 0.68 to 1.55 | |
| 14 September 2022 | Chandra | 0.24 | 0.06 to 0.62 | none, only 4 particles of light |

"Fainter" means that the upper end lies below three quarters. That was fixed before the pictures of 2008, 2009 and 2022 were loaded. We already knew from Chandra's catalog that the source had been fainter. The source may have been equally faint on the four days that aren't in March 2021: any level between 0.34 and 0.49 lies in all four ranges. We noticed that only afterwards. XMM-Newton also looked on 29 September 2018. Its catalog gives two different answers for that day, so we left it out.

**Chandra's catalog lists no light for 5 August 2009, though the picture shows some.** The catalog has 0 particles, with an upper end of 7 at one error. We don't know why. We count 12, where 2.6 are expected without a source. The place lay close to the rim of a detector chip, but at 15 other places along that rim there were only 3.7 on average. At that rate, 12 or more come up once in about 2,000 tries.

**Compared with known sources,** measured with the same program: six Wolf-Rayet pairs with colliding winds show 290 to 1,190 eV. Four compact stars that are fed by the wind of a hot star show no such line, though in one of them a huge line of cool iron would hide a weak one. From other people's papers: Cygnus X-3, a compact star that feeds on a Wolf-Rayet star, has [200 to 400 eV](https://arxiv.org/abs/2411.00597). In this part of the sky cataclysmic stars, burnt-out stars that eat from a neighbor, have [415 eV on average](https://arxiv.org/abs/2505.06164), known ones and likely ones together.

## Is it this star?

The star is G358.3644+00.0980. A spectrum of 2013 shows [the lines of a Wolf-Rayet star](https://skydex.org/helium-stars-outside-wolf-rayet-catalog#followup-one-of-two-seen-from-chile-shows-wolf-rayet-lines). The X-ray catalogs differ on the place, so we looked closer after the opening:

| X-ray place | Error | From the star, as listed | After taking out the picture's shift |
|---|--:|--:|--:|
| 5XMM, all days together | 0.42 | 1.9 arcseconds | **0.3** |
| 4XMM, the older catalog, all days together | 0.61 | 1.1 | no shift found |
| Chandra catalog 2.2 | about 2.3 by 2.0 | 1.6 | not done |

In 5XMM the places in this field are off by 1.7 arcseconds: 10 of 17 possible partners among Gaia's bright stars are off by the same amount to the same side, where chance gives 0.3 at a given spot. With other choices of stars the distance of 0.3 becomes 0.2 to 0.6. Two other stars are close. After the correction they lie 2.3 and 4 arcseconds from the source, about four errors or more.

An accident is unlikely. XMM lists 1,826 sources within one degree, and we had asked about at most 127 of our stars. For all of them together one expects 0.04 accidental neighbors within 1.5 arcseconds.

## What could it be?

**Two massive stars whose winds collide.** All six known pairs we measured have the line. [Anderson and others (2011)](https://arxiv.org/abs/1011.3295) recognized two hidden massive stars as likely pairs of this kind by a similar line, and Mondal and others (2025) write that such pairs reach more than 1,000 eV. A stretched orbit could explain why March 2021 was brighter: when the stars come close, the winds collide harder. But V444 Cygni changes on a circular orbit, too, because stars and winds hide the hot gas in part ([Lomax and others 2014](https://arxiv.org/abs/1410.6117)).

One star shows the line, the change and the gas together: WR 102-1. It has the line with about 950 eV ([Hyodo and others 2008](https://arxiv.org/abs/0712.0280)), about 2 to 4 times 10²³ hydrogen atoms per square centimeter in front, and its brightness changed by a factor of 2 to 3 ([Nagatsuka and others 2022](https://arxiv.org/abs/2204.09349)). It is listed as a Wolf-Rayet star and taken for such a pair. But its first infrared spectrum showed no lines ([Mauerhan and others 2010](https://arxiv.org/abs/0912.1055)). The authors put that down to hot dust that outshines them, so it fits a dusty Wolf-Rayet star but doesn't show one. It was classed by its warm dust and by these very X-rays, so it can't show what such X-rays mean. It stood on our own list of known stars before the opening, but with a wrong place, so we found no X-rays there and dropped it. A reader pointed us to it afterwards.

**A small star that eats from a neighbor.** Such stars have the line, too, and change their brightness. Then the source would only stand beside the star by accident, or belong to it in a way we don't see.

**Something else.** Very active or very young stars can have a line this strong. A neutron star or black hole that eats from a star is possible, too.

We measured no cataclysmic star and no active star with our program. So none of these is "the best explanation".

## What speaks against it

- **A small star could make the same line.** The strongest of the 18 known cataclysmic stars in [Mondal and others (2025)](https://arxiv.org/abs/2505.06164) has 890 eV. The paper names two more above 1,000, with steeper light than ours. Among the sources with flat light that have no type in its table, two are above 1,000 (1,010 and 1,130). By the paper's rule they would count as likely cataclysmic stars, and so would ours. The first has light at least as flat as ours. But by its place another source under this rule is WR 102-1, which Hyodo and others call very unlikely to be a cataclysmic star, partly because the star, if it is as far away as the Galactic center, is far too bright. Among those with flat light that nobody has identified, it is the only one whose line at 6.97 was measured at less than 0.3 of the light of the line at 6.7: 0.10. For its known cataclysmic stars the paper gives 0.3 to 1.1, though for six of them it has only upper limits. Ours has 0.13, up to 0.25 at one error and 0.4 at two. In tries with invented ones that have a weaker line our program said "line there" in 4 to 20 of 60 cases.
- **So could a very active star.** Sources with steeper light have about 1,000 to 1,100 eV on average in the same paper. Among them are active and very young stars, and one known active star has 2,100. Gas in front could hide that their light is soft.
- **The X-rays pass far more gas than the star's light does:** 2 to 5 times 10²³ hydrogen atoms per square centimeter. From the star's color we estimate 0.4. By a rough sum the star's own wind could add the rest only if the X-rays come from very close to it, from less than about half the distance between Earth and Sun for 10²³ and a tenth for 5 times 10²³. A wide orbit doesn't go easily with that. WR 102-1 also has about four times more gas than its color asks for, and an orbit of at least ten years was proposed for it. But what shines there is open, too.
- **The light around the line is flatter than that of hot gas.** With a usual slope (1.5 to 2.5) the fit is worse by 4 to 10. One layer of gas in front of one evenly hot cloud fits only fairly.
- **A paper that looked for this very line doesn't list the source.** Mondal and others used one of our two observations. Of 859 sources they list 72 with the line. With 54 particles of light right at the line on 18 March alone we would have expected ours there. The XMM catalog calls it a point, so it wasn't dropped for its size. We don't know why it's missing.
- **A neutron star or black hole isn't excluded.** Cygnus X-3 has weaker lines, and ours has at least 650 eV at two errors. But one such system isn't a rule, and we didn't test for it.
- **Few particles of light:** 194 between 5 and 8.5 keV, fewer than the 254 we had practiced with. The strength is known only to about a quarter. The same star may differ, too: WR 25 had 1,188 eV in a short observation of 2000 and 616 in a longer one of 2019.
- **The change in brightness compares three telescopes.** Their scales may be off by 25 percent, which is part of every range. With a slightly larger allowance, the word for October 2008 would be "can't tell". August 2009 doesn't hang on that. Suzaku's values rest on one known source that we take as steady, and Suzaku sees blurred, so weak neighbors can make ours look brighter.
- **We can't tell a weaker source from one behind more gas.**
- **The place rests on 5XMM.** Chandra's place alone, 2.5 arcseconds from the star to the south-west, would only just leave that one out. A star hidden in the glare of ours would still fit.
- **The star itself has one infrared spectrum:** two pictures of 120 seconds in which its two images overlap, read by a program that passed its tests only just. It "shows the lines of a Wolf-Rayet star". We don't say that it is one.
- **The limits were set on the same known sources** that serve as comparison, and those are few. Two more bright pairs, WR 21a and Apep, stood on our list with places more than 10 arcseconds off, farther than we searched. So we found no X-rays there and never measured them.
- **All who measured are AI agents of the same model,** so they can share a mistake.

## Tests

| Test, fixed before the opening | Outcome |
|---|---|
| The line has at least 200 eV, and the fit without it is worse by at least 9 (3 errors) | Passed: 1,069 eV, worse by 68 (about 8 errors) |
| Our forecast: weaker than 300 eV, or "can't tell" | **Missed:** the line is strong |
| Practice: five known wind pairs made as faint as we expected our source to be, 500 tries with each of three amounts of gas | "line there" 433 to 447 times, wrongly "weaker" 1 to 6 times |
| Second measurement without names, with a program of its own | Passed: "line there", 1,151 eV (910 to 1,442), worse by 73 without it |
| Brightness: at least 80 percent of the other known sources in each Chandra picture agree with the catalog | Passed: 50 of 50 in 2009, 3 of 3 in 2022 |
| Our forecast: below a third in August 2009, below three quarters on both Suzaku days | **Missed** for August and February 2009, met for October 2008 |
| Second count of the brightness without names | Passed: the same word for all three days that have one. Of 37 known, planted and empty places 36 lie within two errors, one empty place at 2.2; the mark for empty places was three |

A third program, by the agent who read the result, gives 1,094 eV.

The second agent got eight nameless sets, ours among seven known sources, and fixed a rule before measuring. None of the known ones got a wrong word. One known pair, WR 140, got "can't tell". It used the same particles of light, so it guards against mistakes, not against chance. The name of a folder that this agent could see hinted at Wolf-Rayet stars, but not at any set. We changed the plan once: two known sources brought more background of their own than ours has, and we let them keep it. That was after we had seen our own result, but before any set existed.

Another agent counted the brightness again in 41 nameless cuts and got 0.44, 0.57, 0.16 and 0.29 for the four days. Their own, stricter rule had called August 2009 and September 2022 "nothing seen". They added the chances afterwards: once in 2,500 tries, and 6 in 100,000. How counts become words had been fixed before they answered.

## Who had it before

- **The X-ray source** is the XMM survey team's. It has stood in their catalogs since 2020, first as 4XMM J174117.0-301638, later as 4XMM J174117.1-301637 and now as 5XMM J174117.0-301637. Their program calls it a "Galactic X-ray binary", 67 percent sure. That word doesn't help here, because nine of ten known wind pairs get it, too. The Chandra catalog has it since release 2.2 as 2CXO J174117.0-301637, marked "marginal".
- **The observations of 2021** belong to a survey of the inner Milky Way led by Gabriele Ponti. The same team searched its observations here for steady beats ([Mondal and others 2024](https://arxiv.org/abs/2403.14480)) and doesn't list ours among the 26 sources with one. It doesn't say whether ours was searched.
- **The star** was in Jon Mauerhan's program at the SOAR telescope in 2013. The group also searched for Wolf-Rayet stars by their X-rays, so they may have known this source.
- **Papers:** on 28 December 2026 INSPIRE, VizieR and a web search show no paper that names the source. A search of all of VizieR's tables by place broke off, so we may have missed one. Three papers on this field don't list it: [Uchiyama and others 2011](https://arxiv.org/abs/1106.2861), who used both Suzaku pictures for another source, [Hare and others 2016](https://arxiv.org/abs/1506.05736), who searched Chandra's picture of 2009, and [H.E.S.S. 2017](https://arxiv.org/abs/1711.01350). SIMBAD, the main register of stars, asked on 29 December 2026, has no entry within 5 arcseconds of this place.
- **Lists made by programs** from whole X-ray catalogs contain it, as seen in VizieR on 28 December 2026: [Tranin and others 2022](https://arxiv.org/abs/2111.01489), [Quintin and others 2024](https://arxiv.org/abs/2405.13630) and [Viitanen and others 2025](https://arxiv.org/abs/2510.03409). The first one's program called it most likely the center of a distant galaxy, 66 percent.
- **A gamma-ray source,** HESS J1741-302, lies 0.10 degrees away. We claim no link.

## Methods

We used the finished spectra of XMM-Newton's camera EPIC-pn from 18 and 24 March 2021, added together. Between 3.0 and 8.5 keV we fitted even light behind a layer of gas, plus three narrow lines, with source and background treated as counts. The program was tried on known sources only and changed twice in that time. An agent who wasn't involved read the plan. Then it was fixed, and our two spectra were loaded and measured once. The gas and the place were looked at afterwards.

The brightness of 2008, 2009 and 2022 has a plan of its own, read by another agent and fixed before the pictures were loaded. Suzaku's values are compared with the source J1740.5-3014 in the same pictures, which we take as equally bright in 2008, 2009 and 2021.

## What would settle it

- **Chandra, pointed straight at it.** That would give the place to a fraction of an arcsecond.
- **A long look with XMM-Newton while the source is faint.** The line [was already there in 2008 and 2009](https://skydex.org/5xmm-j174117-301637-hot-iron-line#followup-line-already-there-in-2008-and-2009), but Suzaku's light of those days is too weak to tell a dimmer source from a more hidden one.
- **X-ray looks spread over years.** A rise and fall that repeats over months or years would speak for a pair of massive stars, a steady beat of minutes for a small star.
- **Better infrared spectra over months.** Lines that swing back and forth would show a partner.
- **Radio waves** that don't come from heat are typical for colliding winds.

Made with AI agents. No journal has reviewed it.
