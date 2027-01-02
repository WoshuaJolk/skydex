---
id: sn-2016gqd-probable-late-radio-emission
name: "SN 2016gqd: a radio source at its place ten years later is probably the supernova"
batch_count: null
short_description: "A star that exploded in 2016 probably still shines in radio; not proven, and the radio source was public before"
claim: "A radio source 0.08 arcsec from the supernova SN 2016gqd still shone in November 2026. It is probably the supernova, not proven: the low end of the odds against a chance galaxy is 11.5 to 1 by the rule written beforehand and 9.4 to 1 by a stricter limit, where 10 to 1 was my line for the word probably. The radio source was public before (source 250801 of Dobie et al. 2026); what I did not find written anywhere is its link to the supernova."
claim_type: link
kind: "probable late radio emission from a supernova"
uat:
- Core-collapse supernovae
- Radio transient sources
- Radio continuum emission
moving: false
discoverer: "Prashanth BN (@praz88)"
discovered_date: '2027-01-01'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/sn-2016gqd-probable-late-radio-emission/figure-1.png
  figure_caption: "Brightness at the supernova's place by year, each ASKAP visit used, by itself. All points are on the scale of MeerKAT at 1.2 GHz, so they must not be used for a spectrum. The blue band is an estimate; the line with an arrow is the limit of an older list on its own scale, not a measurement. Figure 1 of the Zenodo note."
coords:
  ra_deg: 36.199545
  dec_deg: -4.780661
  epoch_mjd: null
identifiers:
- SN 2016gqd
- AT 2016gqd
- DES16X3aqd
- PS16eld
- doi:10.5281/zenodo.25886851
summary_rows:
- label: Verdict
  value: probably, not proven
  dim: "a flickering galaxy core is not ruled out"
- label: Odds, low end
  value: "11.5 to 1 and 9.4 to 1"
  dim: "by the rule written beforehand, and by a stricter limit; my line for probably was 10 to 1"
- label: Distance from the explosion
  value: 0.08 arcsec
  dim: "error about 0.15 arcsec each way"
- label: Rise at 943 MHz, 2021 to 2026
  value: "1.55 +- 0.14 times"
  dim: "by the larger error first written into the rule it is steady within the errors"
- label: October 2018
  value: "69 +- 10 microjansky"
  dim: "MeerKAT, 1.2 GHz; below the limit of the older lists, about 80"
reproduce:
  command: null
  files:
  - path: findings/code/sn-2016gqd-probable-late-radio-emission/brightness-by-date.csv
    label: The radio values used and the ASKAP pictures left out (copy of the table in the Zenodo record)
  repo: https://doi.org/10.5281/zenodo.25886851
  data_inputs: "Public data: MIGHTEE Early Science and Data Release 1 (MeerKAT), ASKAP pictures from CASDA, VLASS quick-look pictures, superMIGHTEE lists (GMRT), and pictures of the Dark Energy Camera, the Canada-France-Hawaii Telescope and Roman."
credit:
  observed_by: "MeerKAT (MIGHTEE), ASKAP, VLA, GMRT (superMIGHTEE), Dark Energy Camera, Canada-France-Hawaii Telescope, Roman"
  measured_by: "Prashanth BN, with AI agents (Claude, Anthropic) that wrote the programs, ran the analysis and drafted the text"
  found_by: "The radio source: MeerKAT's public lists and Dobie et al. 2026 (arXiv:2610.13011, source 250801). Its link to the supernova: Prashanth BN (@praz88)"
data:
  survey: "MIGHTEE; ASKAP; superMIGHTEE; VLASS"
  release: "MIGHTEE Early Science and Data Release 1; public ASKAP pictures of 2021 to 2026"
  usage_rules: "Public data; derived table and figure only, CC BY 4.0"
known_check:
  date: '2027-01-02'
  sources:
  - "SkyDex on 2 January 2027, open and closed requests included: the place, the names SN 2016gqd, AT 2016gqd, DES16X3aqd and PS16eld, the number 250801, and the words supernova radio, MIGHTEE radio, late-time radio, ASKAP supernova"
  - "arXiv, Zenodo, GitHub (project and issue names, not code), Hugging Face and the web on 1 January 2027: the same four names, and on Zenodo, GitHub and the web also source 250801"
  result: "The radio source is known: it is in MeerKAT's public lists and is source 250801 in the list of Dobie et al. (doi:10.5281/zenodo.23224747), public since 8 October 2026 with its ASKAP brightnesses up to September 2026. A report that links it to the supernova was not found on 1 and 2 January 2027 with the words above. Dobie et al. compared their sources with a list of known explosions, so they probably saw this match and set it aside; that is my inference, not their words. SIMBAD's Harvard copy, asked on 2 January 2027, lists the supernova as DES16X3aqd with three papers, none about radio by its title."
reported_to: "Public note, not peer reviewed: doi:10.5281/zenodo.25886851 (2 January 2027)"
---

## Plain-language summary
A star seen exploding in 2016 has a radio source at its place, and that source still shone in November 2026. It is probably the exploded star, but this is not proven: a flickering galaxy behind it is not ruled out.

The radio source itself is not new. It is in MeerKAT's public lists, and it is source 250801 in the list of Dobie et al., public since 8 October 2026. That team compared its sources with known explosions, so it probably saw this match and set it aside (arXiv:2610.13011). That is my inference, not their words.

## Introduction
SN 2016gqd exploded in September 2016 at redshift 0.033. The official register lists it as AT 2016gqd with no type; the type II-P comes from one spectrum (ATel 9570). In 2019 the program DASH read that spectrum automatically as type IIb, 10 to 14 days before the peak, with a probability of 0.961 and the mark "Reliable"; its authors count the two readings as agreeing on the type (Muthukrishna et al. 2019, arXiv:1903.02557, Table 2). I came on the match while looking for galaxies at MeerKAT's radio sources; it was not a planned search.

## Methods
I measured the place of the explosion in 8 pictures of the Dark Energy Camera and read the radio brightness in public MeerKAT and ASKAP pictures. Each ASKAP picture was tied to MeerKAT with neighbouring sources before the supernova's place was read. I then weighed the supernova against a galaxy that lies there by chance. That rule was written before the counting but after the match was found, and its circle of 0.5 arcsec was chosen knowing where the source lies.

**One control failed.** In trials with made-up sources, flickering galaxy cores were named rightly 49 times in 100, where 80 were needed, and called an explosion 25 times in 100, where 5 were allowed. So the light curve cannot tell an explosion from a flickering core.

## Results
The radio source lies 0.08 arcsec from the explosion, with an error of about 0.15 arcsec each way. It is missing from two older VLA lists that reach about 80 microjansky.

| Date | Telescope | Brightness (microjansky) |
|---|---|---|
| 8 and 13 October 2018 | MeerKAT, 1.2 GHz | 69 +- 10 |
| March 2021, 3 visits | ASKAP, 943 MHz | 234 +- 32 |
| 17 July 2021, one picture | ASKAP, 1367 MHz | 675 +- 65 |
| November 2021, 2 visits | ASKAP, 943 MHz | 329 +- 35 |
| December 2023 | ASKAP, 943 MHz | 315 +- 49 |
| August 2024 | ASKAP, 943 MHz | 400 +- 52 |
| 1 June 2026 | ASKAP, 943 MHz | 362 +- 47 |
| July and August 2026, 3 visits | ASKAP, 943 MHz | 473 +- 30 |
| September 2026 | ASKAP, 943 MHz | 458 +- 50 |
| November 2026 | ASKAP, 943 MHz | 410 +- 51 |

All values are on the scale of MeerKAT at 1.2 GHz and must not be used for a spectrum; the attached table has every visit. Its errors, and averages made from it, differ a little from this table, because there the scatter is taken from each visit's own brightness. The one picture at 1367 MHz is brighter than the 943 MHz visits of that year; it is not part of the rise given next. From 2021 to 2026 the source rose by a factor of 1.55 +- 0.14 at 943 MHz. That error holds the noise and the scatter measured on neighbouring sources. With the larger scatter first written into my rule the rise is not certain: the source is then steady within the errors.

The low end of the odds is 11.5 to 1 by the rule written beforehand and 9.4 to 1 by a stricter limit, which would make the word "perhaps". My line for "probably" was 10 to 1. How chance matches are taken off the published cases was settled after the counting rule, and the low end depends on it. The rise since 2021 is not in the odds. By itself it does not speak for a supernova: 36 of 3,655 ordinary sources rose by 1.5 times or more, and 106 of 2,906 when they are chosen by MeerKAT's brightness.

## Discussion
**What speaks against it.** A faint light 0.23 arcsec from the explosion was already there in 2003-2009. The radio place fits that light too, so a galaxy there could be the source. The 69 microjansky of October 2018 lie below the limit of the older lists, so the source may be older than the explosion. The visible light of the supernova shows no clear plateau, and the two published readings of its spectrum name different types (II-P and IIb), so the type is open. I do not use it as support for the radio link.

Dobie et al. say they removed artefacts and radio sources that do not vary; for the latter they thought it likely that the flash in visible light was a variable galaxy core, or that it happened in a galaxy that is itself bright in radio. If this source was among those they looked at, they judged it differently from me.

**What was not searched.** The observatories' own archives of the VLA, the GMRT and e-MERLIN, MeerKAT's raw data, and the VLA picture of 2013-2015 on Oxford's server did not answer or could not be searched. I did not use the shallow public ASKAP pictures of the VAST and RACS surveys (887.5, 943, 1367 and 1655 MHz): my rule set them aside because each one alone is too shallow, and I did not try adding them together.

**What would decide it.** A radio place good to 0.05 arcsec would help most: in trials it told a source at the explosion from one at the faint light 89 times in 100, and was wrong 0.3 times in 100. A galaxy at neither place was not tried. Other radio data of this source would help too.

Claude (Anthropic) was used, at my direction, to write the analysis code, analyze the data, make the figures, search the literature, and draft this text. I reviewed the text and take responsibility for it. Licence CC BY 4.0.
