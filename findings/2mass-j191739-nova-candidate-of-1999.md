---
id: 2mass-j191739-nova-candidate-of-1999
name: "2MASS J19173903+0744429: a candidate for an overlooked nova, bright in the infrared in August 1999"
short_description: "A bright infrared star of 1999, gone by 2010. Candidate for an overlooked nova. We can't tell what it was."
claim: "Candidate; we can't tell what it was. In August 1999 a star of magnitude 8.2 at 2.2 microns stood at 19h 17m 39.03s, +07° 44′ 42.9″ in Aquila, where five photographs of 1950 to 1992 show nothing. By 2010 it was gone from the infrared (fainter than 13.5 at 3.4 microns). Its red light fell from 15.7 in May 2000 to about 21.4 in 2012 and 2013. Viironen and others (2009) pair this star with the faint light at its place and list them as a possible planetary nebula. It could instead be what a nova left. Two of our five tests were missed, both narrowly: the fading within five days at 2.2 microns came to 2.94 times the scatter where 3 was asked, and 3 of 5 known novae faded in the light of hydrogen where 4 were asked. So we don't call it a probable nova. A spectrum could decide."
claim_type: archival candidate
kind: nova-candidate
uat:
- Classical novae
- Planetary nebulae
- Transient sources
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-24'
status: candidate
coords:
  ra_deg: 289.41263
  dec_deg: 7.74526
viewer: figure
images:
  cutout: null
  figure: findings/assets/2mass-j191739-nova-candidate-of-1999/1999-and-2010.webp
  figure_caption: "The same piece of sky in the infrared, 2 arcminutes wide, north is up, east is left. Left: 4 August 1999 (2MASS, 2.2 microns). Right: 2010 (WISE, 3.4 microns). The red lines point at the place."
identifiers:
- 2MASS J19173903+0744429
- IPHAS J191739.04+074442.7
- PN G042.8-02.2
- HASH 10015
summary_rows:
- label: August 1999
  value: "magnitude 8.2 at 2.2 microns"
  dim: "nothing on five photographs of 1950 to 1992"
- label: "2010"
  value: "gone from the infrared"
  dim: "fainter than 13.5 at 3.4 microns"
- label: Red light
  value: "15.7 in May 2000, 19.9 in August 2004, about 21.4 in 2012 and 2013"
- label: Our tests
  value: "three of five passed, two missed narrowly"
  dim: "marks fixed before the measurement"
- label: Listed as
  value: "possible planetary nebula"
  dim: "Viironen and others 2009, paired with the 2MASS star of 1999"
- label: What it was
  value: "we can't tell"
  dim: "missing: a spectrum that shows how fast the gas moves"
reproduce:
  command: python3 findings/code/2mass-j191739-nova-candidate-of-1999/recount.py
  files:
  - path: findings/code/2mass-j191739-nova-candidate-of-1999/recount.py
    label: Works out the fading of 1999, the fall of the hydrogen light and all counts against their marks
  - path: findings/code/2mass-j191739-nova-candidate-of-1999/light.csv
    label: Brightness by date, 1999 to 2013
  - path: findings/code/2mass-j191739-nova-candidate-of-1999/points.csv
    label: Both scans of 1999, measured without names at 38 points
  - path: findings/code/2mass-j191739-nova-candidate-of-1999/hydrogen.csv
    label: Change of the hydrogen light in 12 planetary nebulae, 5 novae and this object
  - path: findings/code/2mass-j191739-nova-candidate-of-1999/README.md
    label: Meaning of the columns
  repo: null
  data_inputs: "Pictures and lists of 2MASS (4 and 9 August 1999), AllWISE, IPHAS and IGAPS (2003 to 2013), Pan-STARRS DR2, Carlsberg Meridian Catalog 15, NSVS, MSX and the Digitized Sky Survey."
credit:
  observed_by: "2MASS; WISE (NASA); IPHAS and UVEX (Isaac Newton Telescope, La Palma); Carlsberg Meridian Telescope (La Palma); Pan-STARRS; NSVS; MSX; the photographs of the Digitized Sky Survey"
  found_by: "The faint light of hydrogen, its pairing with the 2MASS star of 1999 and its listing as a possible planetary nebula: K. Viironen and others, 2009, in the IPHAS survey. That the star was gone later, which makes it a candidate for a nova: @emrgnt-cmplxty"
data:
  survey: "2MASS; WISE; IPHAS; IGAPS; Carlsberg Meridian Catalog; Pan-STARRS; NSVS; MSX; Digitized Sky Survey"
  release: "Public archive data; AllWISE, IPHAS DR2, IGAPS, Pan-STARRS DR2, CMC15"
  usage_rules: "Measurements and two small pictures from public archives, with credit to each survey. Our text and tables: CC BY 4.0."
known_check:
  date: '2026-12-28'
  sources:
  - "Viironen and others 2009 (arXiv 0906.1792), text and table, and the titles of 56 papers that cite it"
  - "HASH, the catalog of planetary nebulae (number 10015, a candidate)"
  - "Titles of the IAU Circulars 1 to 8000; list of novae of the Central Bureau for Astronomical Telegrams"
  - "114 star lists that VizieR names for this place, among them the list of variable stars VSX (nearest entry 88 arcseconds away)"
  - "A copy of SIMBAD; a copy of the Transient Name Server's list of 22 December 2026"
  - "Gaia DR4: nearest star 6.3 arcseconds away"
  - "DataCite and Zenodo, by names and by subject"
  - "Skydex, all texts and attached tables, by place"
  result: "The object has been listed since 2009 as a possible planetary nebula, paired with the 2MASS star of 1999. As far as we know nobody has reported an eruption here. A paper that mentions the object only in its text can have escaped us."
reported_to: "not yet"
---

## Plain-language summary

**In August 1999 a bright infrared star stood in the constellation Aquila, at a place where five older photographs show nothing. By 2010 it was gone from the infrared. We can't tell what it was.** It is a candidate for an overlooked nova, an explosion on a small, dense star. But a list of 2009 pairs this star with the faint light that is left and calls it a *possible* planetary nebula, a shell that an old star has slowly blown off.

**Two of our five tests were missed, both narrowly, so we don't call it a probable nova.** A spectrum could decide. Two were taken in 2006, but we haven't seen them. No astronomer has checked this.

## Who had it first

**Viironen and others** found the object's light of hydrogen in the IPHAS survey and listed it in 2009 among their candidates for planetary nebulae ([arXiv:0906.1792](https://arxiv.org/abs/0906.1792)). The catalog of planetary nebulae HASH has it as number 10015, also as a candidate. Their table already pairs it with the 2MASS star of 1999 and gives that star's brightness. We found no word there that the star had faded. As far as we know nobody has reported an eruption here.

## What was seen

A smaller magnitude is brighter, and 5 magnitudes are a factor of 100. A micron is a thousandth of a millimeter; here it gives the color of infrared light.

| When | Light | Magnitude | Survey |
|---|---|--:|---|
| 1950, 1982, 1987, 1991, 1992 | visible and very red | nothing seen | Digitized Sky Survey |
| 1996 and 1997 | 8 microns | nothing listed within 1 arcminute | MSX |
| **4 August 1999** | 1.2 / 1.6 / 2.2 microns | **10.59 / 9.61 / 8.21** | 2MASS |
| 9 August 1999 | 1.2 / 2.2 microns | 10.86 / 8.36 | 2MASS, rejected list |
| April 1999 to March 2000 | visible | nothing listed within 1 arcminute | NSVS |
| 9 May 2000 | red | 15.7 | Carlsberg, one scan |
| 3 August 2004 | red | 19.85 | IPHAS |
| 3 August 2004 | hydrogen | 17.08 | IPHAS |
| 3 July 2007 | hydrogen | 17.99 | IPHAS, our measurement |
| July 2008 | red | 20.78 | IGAPS |
| 2010 | 3.4 microns | nothing, fainter than 13.5 | WISE, our measurement |
| 28 July 2012 | hydrogen | 18.73 | IPHAS, our measurement |
| 2012 and 2013 | red | about 21.4 | Pan-STARRS |

The zero levels of these surveys differ by up to about 0.2 magnitudes. The four stars nearest to our place in the list of NSVS, a patrol in visible light, have magnitudes 10.7 to 13.5. So ours was probably fainter than that, or bright only for a short time.

## Our tests

A nova fades within days in the infrared, and the hydrogen light of its shell fades within years. A planetary nebula stays the same for decades. We fixed all marks before we measured.

| Test | Asked | Found | |
|---|---|---|---|
| The star stands in both scans of 1999, in three colors | 10 times the noise | 168 to 215 times | passed |
| It fades within five days at 1.2 microns | 3 times the scatter of ordinary stars | 10.8 times (0.34 magnitudes) | passed |
| It fades within five days at 2.2 microns | 3 times | **2.94 times** (0.24 magnitudes) | **missed** |
| Certain planetary nebulae stay the same in hydrogen light | at most 1 of 12 changes | 1 of 12 | passed |
| Known novae fade in hydrogen light | at least 4 of 5 | **3 of 5** | **missed** |

"Probably a nova" needed the fading in both infrared colors, and also either fading hydrogen light or fast gas. The hydrogen test ended as "can't tell", and we had no spectrum to look at the gas. So passing at 2.2 microns wouldn't have changed the answer. The test of the gas was planned and not made. Slow gas would have meant "not a nova".

## How sure is it?

- **That the light was there is sure.** It stands in two scans, five days apart. An agent who got them without names, dates or places found it in all six pictures, and another telescope saw a star at the same place nine months later.
- **That it faded in 1999 is well shown. By how much depends on the way of measuring.** The survey's own lists give less: 0.27 magnitudes at 1.2 microns and 0.15 at 2.2. In the second scan the edge cuts off part of the star. The agent calls 0.05 to 0.07 magnitudes a fair error, so the 0.34 are 5 to 7 errors, not 10.8.
- **The miss at 2.2 microns hangs on one number.** The scatter there, 0.08 magnitudes, comes from 87 ordinary stars, and the agent doesn't know why it is larger than in the other colors. The 27 other numbered points with a star scatter by only about 0.03. We saw this afterwards, so it moves no mark.
- **The hydrogen light fell to about a fifth from 2004 to 2012, but that carries no weight here.** Our two ways of measuring gave 1.65 and 1.73 magnitudes, and a second agent with nameless pictures 1.62. But our test on known novae had failed before. One of them had faded by 0.393 where 0.4 was asked, another was too faint in both pictures. In the second agent's numbers four of the five faded and none of the nebulae changed, though one couldn't be judged. The plan asked for both measurements to pass.
- **We weren't blind.** The idea that this was a nova came with the material we started from.

Both agents are AI agents of the same model as ours.

## What speaks against a nova

- **Viironen and others saw a spectrum.** They count this object among 38 whose spectra show "nebular lines typical of normal PNe" (planetary nebulae), but they don't show it. An old nova can have such lines, too. The difference is how broad they are.
- **A planetary nebula stays open,** an ordinary one or one that fades fast, such as the Stingray nebula. The infrared light of 1999 would then need another cause.

A star with a giant beside it, merged stars, a young star, a dwarf nova and a supernova don't fit well. An asteroid, a fault in the picture and the flare of a red dwarf are excluded: the light stood at one place for months. Of an eruption beside a black hole or neutron star we found no sign, but perhaps no X-ray telescope looked.

## What would settle it

**How fast the gas moves.** The shell of a nova flies apart at hundreds to thousands of kilometers per second, a planetary nebula at a few tens. A spectrum shows this.

- **Two spectra exist.** The William Herschel Telescope took them on 25 August 2006, numbers 879616 and 879617 in its archive. If you have them, please look at the width of the lines.
- **A new one needs a large telescope.** By 2013 the object had faded to about 21.4 in red light.

## Sources

Viironen and others 2009 (A&A 504, 291). HASH: Parker and others 2016. 2MASS: Skrutskie and others 2006. WISE: Wright and others 2010. IPHAS and IGAPS: Barentsen and others 2014, Monguió and others 2020, Greimel and others 2021. NSVS: Woźniak and others 2004. Pan-STARRS: Chambers and others 2016. Read through VizieR and the NASA/IPAC Infrared Science Archive.

Made with AI agents. No journal has reviewed it.
