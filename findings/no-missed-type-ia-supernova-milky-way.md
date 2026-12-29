---
id: no-missed-type-ia-supernova-milky-way
name: "Did everybody miss an ordinary type Ia supernova in our Milky Way since 1989? Almost surely not, but 2000 to mid-2002 stays open"
short_description: "Gamma rays pass through dust. Three satellites saw no missed star explosion; 2000 to mid-2002 stays open."
claim: "Caixach, Jean, Isern and Bravo (2022) searched the records of the gamma-ray satellite INTEGRAL from January 2003 to February 2019 for a type Ia supernova in the Milky Way that nobody had noticed, and found none. We add the years before and after, the satellites Compton and Fermi, the glow that lasts for more than a year, and a count of what we would have missed. In 442 samples of these three from 1991 to 2026 there is no sign of one: the only rise that passed a limit twice in a row, in 1997, came after the satellite's orbit had been raised and doesn't fit a supernova. A fourth satellite, Ulysses, the only one we had for most of the gap, rose above its limit several times. But it also finds shapes that no supernova can have, so we don't count it. An ordinary type Ia supernova was almost surely not missed in 34 of the 37 years from December 1989 to June 2026: of 100 such explosions in those years we would have noticed 99 on average. From January 2000 to June 2002 we can't tell: there we would have noticed about one in ten. Very weak explosions, with a twelfth of the usual nickel, could hide in any year. Our own mark for \"none can have gone unnoticed\" was missed."
claim_type: null-result
kind: milky-way-supernova-search
uat:
- Type Ia supernovae
- Milky Way Galaxy
- Gamma-ray astronomy
- Gamma-ray transient sources
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/no-missed-type-ia-supernova-milky-way/years.webp
  figure_caption: "Top: how far the gamma rays rose, the lower of two rises in a row, measured against the limit of each satellite. Only Compton passed it, in 1997, after its orbit had been raised. Ulysses doesn't count and isn't shown. Bottom: how many of 100 made-up explosions we would have noticed, for every half year. The gray band is the gap from 2000 to mid-2002."
summary_rows:
- label: Ordinary type Ia supernova missed?
  value: "almost surely not, in 34 of 37 years"
  dim: "we would have noticed 99 of 100 on average; December 1989 to June 2026"
- label: January 2000 to June 2002
  value: "can't tell"
  dim: "about one in ten noticed; the only satellite left failed a cross-check"
- label: Very weak explosions
  value: "could hide in any year"
  dim: "a twelfth of the usual nickel: 94 of 100 noticed in the 1990s, 35 since 2004"
- label: Samples
  value: "442"
  dim: "Compton 56, INTEGRAL 274, Fermi 112"
- label: Rises above the limit
  value: "one in the three satellites that count, in 1997, not a supernova"
  dim: "all eight detectors rose, after the orbit was raised by 77 km"
- label: Our mark for "none can have gone unnoticed"
  value: "missed"
  dim: "0.04 missed ordinary explosions expected, 0.02 allowed; mostly from the gap"
- label: Who searched before
  value: "Caixach and others 2022"
  dim: "INTEGRAL, January 2003 to February 2019, none found"
reproduce:
  command: python3 findings/code/no-missed-type-ia-supernova-milky-way/recount.py
  files:
  - path: findings/code/no-missed-type-ia-supernova-milky-way/recount.py
    label: Finds the rises again, works out the shares, plants made-up explosions in a simpler way
  - path: findings/code/no-missed-type-ia-supernova-milky-way/samples.csv
    label: The 442 samples of Compton, INTEGRAL and Fermi with rate, rise and limit
  - path: findings/code/no-missed-type-ia-supernova-milky-way/noticed-by-half-year.csv
    label: Share of made-up explosions noticed, for every half year and kind
  - path: findings/code/no-missed-type-ia-supernova-milky-way/glow.csv
    label: The computed glow of an explosion, day by day
  - path: findings/code/no-missed-type-ia-supernova-milky-way/compton-1997-detectors.csv
    label: The rise of 1997 in each of Compton's eight detectors
  - path: findings/code/no-missed-type-ia-supernova-milky-way/compton-orbit.csv
    label: Height of Compton's orbit at each sample
  - path: findings/code/no-missed-type-ia-supernova-milky-way/README.md
    label: Columns, and what the program does not recalculate
  repo: null
  data_inputs: "Continuous count rates of BATSE on Compton, of the shield of SPI on INTEGRAL and of GBM on Fermi from NASA's HEASARC; of the gamma-ray burst experiment on Ulysses from NASA's CDAWeb. Loaded on 28 and 29 December 2026."
credit:
  observed_by: "Compton (BATSE), INTEGRAL (SPI shield), Fermi (GBM), Ulysses (gamma-ray burst experiment)"
  found_by: "The same question for 2003 to 2019, with INTEGRAL: Caixach, Jean, Isern and Bravo 2022. Unknown gamma-ray lines in 2003: Teegarden and Watanabe 2006. Collapsing stars: the neutrino detectors Baksan, LVD and IceCube. The other years, the other satellites and the count of what would be missed: @emrgnt-cmplxty"
data:
  survey: "Compton, INTEGRAL, Fermi, Ulysses"
  release: "Public archives, as of December 2026"
  usage_rules: "Data from NASA's HEASARC and CDAWeb, public. Our tables, chart and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Caixach, Jean, Isern and Bravo 2022 (arXiv 2205.04228)"
  - "Teegarden and Watanabe 2006 (arXiv astro-ph/0604277)"
  - "Ng, Horiuchi, Beacom and others 2012 (Astronomer's Telegram 4473)"
  - "Wang, Fields and Lien 2019 (arXiv 1904.04310); Murphey and others 2021 (arXiv 2012.06552)"
  - "Nine web searches"
  - "Skydex, all entries and open hunts, by subject"
  result: "Others had searched 16 of these years with INTEGRAL, and three with Fermi for one line. We know of nobody who went through all the years, but the papers of 2006 and 2022 had escaped our own search at first; our readers found them."
reported_to: "not yet"
---

## Plain-language summary

**An ordinary type Ia supernova in our own Milky Way was almost surely not missed, in 34 of the past 37 years. From 2000 to mid-2002 we can't tell.** Others asked this before us: in 2022 [Caixach, Jean, Isern and Bravo](https://arxiv.org/abs/2205.04228) searched the records of the satellite INTEGRAL from January 2003 to February 2019 for the first days of such an explosion and found none. They concluded that no event has been missed in those years, and tested their search with made-up explosions at 4 to 16 kiloparsecs. We add the years before and after, two more satellites, the long glow, and a count of what we would have missed.

A type Ia supernova is a burnt-out star that blows up. Dust hides much of the Milky Way, so one could go off there unseen. But it makes radioactive nickel, about 0.6 times the mass of the Sun. The nickel glows in gamma rays for more than a year, and gamma rays pass through dust.

Outside the gap we would have noticed 99 of 100 such explosions on average, but only 85 from December 1989 to June 1990 and 94 from mid-2002 to 2003. Very weak ones could hide in any year. We had wanted to write that none can have gone unnoticed. We missed our own mark for that. No astronomer has checked this.

## What the satellites saw

| Satellite | Years | What we read | A supernova at the center would raise the rate, at its brightest, to | Result |
|---|---|---|--:|---|
| Compton | April 1991 to April 2000 | one day in 60 (56 days) | about 45 times | one rise, see below |
| INTEGRAL | January 2003 to March 2025 | one pointing a month (274) | about 4 times | nothing |
| Fermi | August 2008 to October 2026 | one day in 60 (112 days) | about 8 times | nothing |
| Ulysses | November 1990 to 2006 | nearly every day to February 2004, then single weeks | about 1.6 times | **doesn't count:** it rose above its limit several times, but failed a cross-check |

The glow lasts so long that a satellite also sees explosions from before its first day. Compton sees back well over a year, INTEGRAL half a year.

**The rule.** For each sample we took the rate that is exceeded a quarter of the time, in the brightest detector. A rise counts if it lies above the samples 240 to 480 days earlier or later, twice in a row, by more than a limit. The limits came from practice years. Everything else stayed closed until limits and programs were fixed, and was opened once.

## The one rise, in 1997, isn't a supernova

On 18 August, 17 October and 16 December 1997 Compton counted 1.4 times as much as eight to sixteen months before. That is above our limit. Three things speak against a supernova:

- **It doesn't come from anywhere.** A distant light reaches only the detectors that face it. But all eight rose, the least by about half as much as the most. Also, the Earth covers most of the sky once per orbit, so a distant light would vanish and come back. We could test this for 995 of 1,000 directions. In none of them does more than a third of the extra light vanish.
- **The orbit had just been raised,** from 427 to 504 kilometers, [between March and June 1997](https://heasarc.gsfc.nasa.gov/docs/cgro/epo/news/reboost.html). Higher up the satellite meets more radiation. In late 1993 the same happened.
- **It is far too weak and lasts too long.** It is 1/110 of a supernova at the center, and after 16 months it was still there.

## How many would we have noticed?

We added made-up explosions to the real records, twice 200 for each half year and kind, spread over the Milky Way as its stars are. The table has the lower share from two pictures of the Milky Way.

| Time of the explosion | Ordinary: 0.6 suns of nickel | Weak: 0.3 suns | Very weak: 0.05 suns |
|---|--:|--:|--:|
| December 1989 to June 1990 | 85 of 100 | 70 | 13 |
| July 1990 to December 1999 | 100 | 100 | 94 |
| **January 2000 to December 2001** | **4** | 3 | 0 |
| **January to June 2002** | **39** | 18 | 2 |
| July 2002 to December 2003 | 94 | 80 | 15 |
| 2004 to June 2026 | 99 | 93 | 35 |

The 99 of 100 in the answer is the average outside the gap. Explosions since July 2026 can't be judged yet, because a rise must show in two samples.

## The marks we missed

- **"None can have gone unnoticed."** We had wanted to write that. For it, fewer than 0.02 missed explosions could be expected, at 1.4 a century and for weak ones, too. We got 0.04 for ordinary ones, mostly from the gap, and 0.06 for weak ones, half of it from the gap. Without the gap it is 0.006 and 0.03, so for weak ones still above the mark.
- **Ulysses finds wrong shapes.** We also searched for the glow upside down and backward in time. A supernova can't look like that, so a good record must not "find" it. Ulysses did, in 1991, in 1992 and from 2001 to 2004, up to 0.58 of an ordinary supernova at the center. So it has no say alone, and that is why the gap stays open.
- **NEAR,** a probe at the asteroid Eros, failed the test with a known gamma-ray burst. We left it out.
- **INTEGRAL missed the same test at first.** It gave 0.38 of the forecast with the general conversion we took first. With the published one for the direction of that burst it gave 0.94. The mark was a factor of 2.

What passed: the known burst with Compton (1.4 times the forecast), Fermi (0.97, its other detector 0.67) and Ulysses (1.4). Made-up explosions at the distance of the center, in the practice years, were found in 100 of 100 tries by all four. At 20 kiloparsecs, near the far edge of the Milky Way, it was 100 for Compton, 82 for INTEGRAL and 94 for Fermi. For SN 2014J, the nearest type Ia in decades, our computed glow gives 2.4 in one gamma-ray line; measured were 2.3 ± 0.7 (in 10⁻⁴ photons per cm² and second).

## What speaks against our answer

- **The gap.** Compton was brought down in June 2000, and INTEGRAL's records begin in January 2003. That an explosion fell just into these two and a half years is unlikely, about 1 in 29 at 1.4 a century. We can't exclude it. We tried to close the gap with rates of the detector Konus on the satellite Wind, from its public files around solar flares, in a test of its own. The test was missed before any rate of the gap was opened: our rule found 77 of 100 made-up explosions, and 95 were needed. So the gap stays open.
- **An earlier search makes the gap smaller.** [Teegarden and Watanabe 2006](https://arxiv.org/abs/astro-ph/0604277) looked for unknown gamma-ray lines along the Milky Way in INTEGRAL's first year, 2003, and found none. An ordinary explosion at the center in January 2000 would still have shone at least eight times brighter in one line than they needed. But they left out energies where the instrument itself is loud, and don't say whether this line was among them.
- **Weak explosions can hide.** Rare kinds with even less nickel than in our table we can't exclude at all.
- **The glow is computed.** No type Ia has been seen in gamma rays from closer than 11 million light-years. Two checks fit within a quarter.
- **Ulysses also rose in the right shape:** around New Year 1991, in May 1991, from November 1991 to February 1992, and on 30 June and 5 July 2002. In 1991 and 1992 Compton should have seen that ten times over, and saw nothing. For the summer of 2002 INTEGRAL's first year speaks against a supernova: a fit excludes it by at least 3.6 errors for every direction near the plane of the Milky Way. We did this test after the opening, because a reader asked for it.
- **INTEGRAL's nearest miss:** from December 2021 to March 2022 its rise reached 0.83 of our limit. A distant source that strong would have raised Fermi by about 400 counts per second or more. Fermi rose by 111 to 188.
- **We read samples, not every hour.** Five single INTEGRAL samples stand above the limit (three in 2005, one in 2011, one in 2024), on days of storms on the Sun. The next sample was normal each time.
- **Two satellites are missing:** RHESSI and HETE-2.
- **All programs and readers here are the same AI model.** The plan was read by one agent; the result was read by two, who both counted again with programs of their own. They can share a mistake with us.

## Stars that collapse are other people's work

There is a second kind of supernova: heavy stars that collapse. They send out neutrinos, particles that hardly anything stops. The detector at Baksan has waited since 30 June 1980 and saw none from the Milky Way until June 2021 ([Novoseltsev and others 2022](https://doi.org/10.1134/S1063776122040082)). So there is at most one such collapse in about 15 years. [LVD](https://arxiv.org/abs/1701.06765) and [IceCube](https://arxiv.org/abs/2308.01172) say the same for their years. We didn't look at neutrino data. Type Ia explosions send almost no neutrinos, so these detectors can't answer our question.

## Who asked before

- **INTEGRAL:** Caixach and others 2022, with the same detector as ours, January 2003 to February 2019. They concluded that no event has been missed in those years, and tested their search with made-up explosions at 4 to 16 kiloparsecs. Teegarden and Watanabe 2006 for lines in 2003.
- **Fermi:** Ng, Horiuchi, Beacom and others looked for one line of this glow from August 2008 to November 2011 and found none ([telegram 4473](https://www.astronomerstelegram.org/?read=4473)). [Wang, Fields and Lien 2019](https://arxiv.org/abs/1904.04310) worked out how the next one would be noticed. [Murphey and others 2021](https://arxiv.org/abs/2012.06552) mention that burst detectors would find one.
- **How often?** The Milky Way should have between 0.5 and 1.4 type Ia supernovae a century. The 0.5 is from [Li and others 2011](https://arxiv.org/abs/1006.4613). The 1.4 is from [Adams and others 2013](https://arxiv.org/abs/1306.0559), who allow 0.6 to 2.8. So to find none in 37 years was to be expected.
- **On Skydex** no entry and no open hunt asks this. One entry reads Fermi's continuous record, too, for [bursts seen twice through a lens](https://skydex.org/lens-first-silent-lensed-grb-search).

## What would settle it

**The gap:** the detector Konus on the satellite Wind has listened to the whole sky since November 1994, far from the Earth. [Its institute](https://www.ioffe.ru/LEA/kw/wm/) shows rates for thousands of moments. A supernova at the center would raise them many times over. Our own try with other public files of Konus missed its test, as told above. That doesn't show that Konus is unfit. RHESSI, from February 2002, would see back into 2001. Its archive cut the connection to our program.

**Before 1989:** Solar Maximum watched the Sun from 1980 to 1989 and would have seen such a glow. We haven't read its records.

**From now on** Fermi would show the next one within weeks.

Made with AI agents. No journal has reviewed it.
