---
id: x-ray-lights-of-1990-gone-out
name: "Which X-ray lights of 1990 have gone out? 133 that shone for days, 44 of them at bright galaxies"
short_description: "Of 9,015 strong X-ray lights of 1990, 133 lasting ones had lost nine tenths by 2019 to 2021, 44 at bright galaxies."
claim: "We compared 9,015 strong, clean sources of ROSAT's X-ray survey (1990 and 1991) with eROSITA's survey of the same half of the sky (2019 to 2021). 133 of them shone for days in 1990 and had lost at least nine tenths of their light by 2019 to 2021. At 44 of these stands a galaxy brighter than magnitude 17.5 in red light, where 3.5 are expected by chance. At least 27 of the 44 have an active center. ROSAT looked at 8 of the 44 again from 1992 to 1998: at least 6 still shone. On the whole sky at one time in 1990, about 58 bright galaxies (95% range 30 to 100) shone above 1e-12 erg/s/cm2 and had lost 95% or more by 2019 to 2021. The sources were picked because they were strong in 1990, so centers caught at a peak are among them. No flare and no torn star is claimed."
claim_type: measurement
kind: x-ray-population
uat:
- X-ray surveys
- Active galactic nuclei
- X-ray transient sources
- White dwarf stars
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-30'
status: finding
viewer: data-plot
images:
  cutout: null
  figure: findings/assets/x-ray-lights-of-1990-gone-out/two-galaxies.webp
  figure_caption: "Two of the galaxies. Left: ROSAT's photons of 1990, pass by pass, for almost three days. Right: light left later. Arrow: at most this much."
summary_rows:
- label: Lost nine tenths since 1990
  value: "133 of 9,015"
  dim: "strong ROSAT sources that shone for days in 1990; the loss holds for 2019 to 2021"
- label: At a bright galaxy
  value: "44"
  dim: "3.5 expected by chance"
- label: What these galaxies are
  value: "27 active, 3 quiet"
  dim: "3 with weak or narrow lines, 11 without a usable spectrum"
- label: Still shining in the 1990s
  value: "at least 6 of 8"
  dim: "a seventh is seen weakly, the eighth wasn't seen"
- label: On the whole sky at one time
  value: "58 (30 to 100)"
  dim: "bright galaxies above 1e-12 erg/s/cm2 that lost 95% or more"
- label: Only looked gone
  value: "19 of 206"
  dim: "16 hot white dwarfs, too soft for eROSITA's list, and 3 fast stars that had moved on; not counted"
reproduce:
  command: python3 findings/code/x-ray-lights-of-1990-gone-out/check.py
  files:
  - path: findings/code/x-ray-lights-of-1990-gone-out/chart.csv
    label: The numbers in the chart
  - path: findings/code/x-ray-lights-of-1990-gone-out/check.py
    label: Counts the numbers again (plain Python, no packages)
  - path: findings/code/x-ray-lights-of-1990-gone-out/README.md
    label: "All rules, tests, changes and limits in full"
  - path: findings/code/x-ray-lights-of-1990-gone-out/all_260.csv
    label: "The 260 that looked gone at first, and why 73 don't count"
  - path: findings/code/x-ray-lights-of-1990-gone-out/candidates.csv
    label: "The 44 bright and 27 fainter galaxies"
  - path: findings/code/x-ray-lights-of-1990-gone-out/looked_again.csv
    label: "ROSAT's later pictures of ten of them"
  - path: findings/code/x-ray-lights-of-1990-gone-out/hot_white_dwarfs.csv
    label: "The 44 hot white dwarfs of one list in the group"
  - path: findings/code/x-ray-lights-of-1990-gone-out/weights.csv
    label: "The 63 sources behind the number for the whole sky"
  repo: null
  data_inputs: "2RXS (VizieR J/A+A/588/A103), survey photons and later pictures of ROSAT (NASA HEASARC), eROSITA-DE second release (J/A+A/712/A171), Swift, Chandra, spectra of Sloan, DESI, 6dF and 2dF, Gaia DR3, white dwarfs of Gentile Fusillo and others 2021, GLADE+, 2MASS, Milliquas, Pan-STARRS, SkyMapper, VSX"
credit:
  observed_by: "ROSAT (1990 to 1998), eROSITA (2019 to 2021), Swift, Chandra"
  measured_by: "Source lists: Boller and others 2016 (ROSAT) and Ramos-Ceja and others 2026 (eROSITA-DE)"
  found_by: "That many ROSAT sources have no partner in eROSITA's list: Ramos-Ceja and others 2026. An earlier estimate for the whole sky: Donley and others 2002. That RX J2317.8-4422 and UGC 3223 faded: Grupe and others 2019, Wang and others 2020"
data:
  survey: "ROSAT; eROSITA-DE; Swift; Chandra; Gaia; 2MASS; Pan-STARRS; SkyMapper"
  release: "2RXS; eROSITA-DE second release; Gaia DR3"
  usage_rules: "Public archive data. This work is based on data from eROSITA, the soft X-ray instrument aboard SRG, a joint Russian-German science mission (full text in the README). It has made use of the ROSAT Data Archive of the Max-Planck-Institut für extraterrestrische Physik (MPE), of data and software of HEASARC, a service of NASA/GSFC, and of VizieR and SIMBAD, CDS, Strasbourg, France. Our tables and the picture: CC BY 4.0."
known_check:
  date: '2026-12-30'
  sources:
  - "SIMBAD with all its papers for all 71 galaxies, and its names at the 46 places without a galaxy"
  - "Transient Name Server (copy of 22 December 2026 and later additions)"
  - "Donley and others 2002 (astro-ph/0206291), Voges and others 1999 (astro-ph/9909315), Khabibullin and Sazonov 2014 (arXiv 1407.6284), Turner and others 2010 (arXiv 1003.3955), Wang and others 2020 (arXiv 2007.14547), Ramos-Ceja and others 2026 (arXiv 2607.27772)"
  - "ROSAT's second list of pointed pictures (VizieR IX/30)"
  - "Two web searches for a comparison of ROSAT's and eROSITA's whole lists"
  - "Skydex, live index of 30 December 2026, by subject"
  result: "eROSITA's team counted ROSAT sources without a partner and followed no single one up. None of the texts named here sorts them by what stands there. Two of the 44, RX J2317.8-4422 and UGC 3223, were known to have faded; we didn't check that for every active galaxy. In none of the lists asked do the two galaxies in the picture stand as a flare. On Skydex, erosita-five-variable-agn-batch follows single galaxies from ROSAT to eROSITA; none compares whole lists. The register of papers ADS wasn't asked."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/x-ray-lights-of-1990-gone-out/chart.csv", "x": "year", "y": ["light_left"], "by": "center"}
    mode: "scatter"
    x_label: "Year of the later look"
    y_label: "Light left (percent of 1990)"
    series:
      - label: "Active center"
        style: points
        points:
          [[1992.3, 41], [1993.5, 37], [1993.9, 26], [1997.3, 27], [1998.3, 45]]
      - label: "Active, weakly seen (15 to 30)"
        style: points
        points:
          [[1993, 22]]
      - label: "Quiet (80 to 100)"
        style: points
        points:
          [[1993.2, 90]]
      - label: "Unknown center, at most this much"
        style: points
        points:
          [[1993.7, 50]]
---

## Plain-language summary

From July 1990 to August 1991 the satellite ROSAT mapped the whole sky in X-rays for the first time. The telescope eROSITA looked again from the end of 2019 to 2021, about 20 times deeper. We asked which strong lights of 1990 (we use that year for the whole first survey) have gone out.

**133 of 9,015 had shone for days in 1990 and had lost at least nine tenths of their light by 2019 to 2021. 44 of them stand at a bright galaxy, where chance gives 3 or 4.** At least 27 of these galaxies have an active center: a giant black hole that swallows gas, sometimes more and sometimes less. "Gone out" holds for those later years only. It doesn't mean for good.

## Who saw it before

- eROSITA's team counted 29,148 of 60,856 ROSAT sources without a partner in the new list. They explain this by lights that change and by false entries, and follow no single one up ([Ramos-Ceja and others 2026](https://arxiv.org/abs/2607.27772)).
- [Donley and others 2002](https://arxiv.org/abs/astro-ph/0206291) estimated the number for the whole sky from ROSAT alone, the first reliable estimate in their own words.
- [Khabibullin and Sazonov 2014](https://arxiv.org/abs/1407.6284) looked with XMM-Newton for ROSAT sources that had faded. [Turner and others 2010](https://arxiv.org/abs/1003.3955) searched for neutron stars with Swift and found 25 ROSAT sources gone.
- Two of our 44 were known to have faded: RX J2317.8−4422 ([Grupe and others 2019](https://arxiv.org/abs/1903.07689)) and UGC 3223 ([Wang and others 2020](https://arxiv.org/abs/2007.14547)). We didn't check that for every galaxy.
- Josh Ludan's [entry on five galaxies](https://skydex.org/erosita-five-variable-agn-batch) follows PGC 129582 from 1990 to 2020. By our measure it has 11% left, so it just misses our list.

## Methods

1. **The group:** 9,015 strong, pointlike ROSAT sources in eROSITA's half of the sky, away from the Milky Way's plane.
2. **Gone:** eROSITA's light within 90 arcseconds is less than a tenth of what is usual for a source of that brightness and color in 1990.
3. **Flash or lasting:** from ROSAT's photons, pass by pass.
4. **What stands there:** eight public lists. The same rule at four places beside each source gives the chance.

## Results

| ROSAT's photons of 1990 say | Look gone | Count by our plan | Without lookalikes |
|---|--:|--:|--:|
| Shone for days | 198 | 151 | **133** |
| Short flash | 19 | 17 | 17 |
| Can't tell | 22 | 17 | 16 |
| Not a real source by our test | 21 | 21 | 21 |
| All together | 260 | 206 | 187 |

**Why the number shrinks.** Some sources only look gone.

- **Hot white dwarfs,** the burnt-out cores of stars. ROSAT saw X-rays from 0.1 kiloelectronvolts up, but eROSITA's list starts at 0.2, and these stars shine almost only below that. So they look dark to eROSITA even when they are as bright as ever. Our plan had a stricter bar for this, and 54 of the 260 miss it. A recount after the look showed that the bar wasn't strict enough: 41 of the 44 hot white dwarfs of one list look gone, and 15 of them had passed. We took those out, and one more that stands beside a brighter star.
- **Three fast neighbors of the Sun:** Lalande 21185, Wolf 359 and Epsilon Indi. In thirty years they moved more than two arcminutes, out of the circle in which we searched. eROSITA sees them there, at least as bright as usual.

Neither step was in our plan. A few of the 133 may still be lookalikes, and the README names four. None of these stands at a bright galaxy.

| What stands at the 133 places | Found | By chance* |
|---|--:|--:|
| Bright galaxy (up to magnitude 17.5) | **44** | 3.5 |
| Fainter galaxy | 46 | 8.5 |
| Known white dwarf, star pair or similar | 4 | 0.2 |
| Ordinary star that could do it | 7 | 6 |
| Nothing bright | 32 | |

*\*Counted for all 198 places of the first count. At 61 of them a known white dwarf or a star goes first, so a chance galaxy wouldn't have counted. The true numbers are rather lower.*

Of the 44 bright galaxies, 27 have an active center, 3 look quiet, 3 show weak or narrow lines, and 11 have no usable spectrum.

**On the whole sky,** about 58 bright galaxies (30 to 100) shone above 10⁻¹² erg per second and square centimeter at the time of ROSAT's survey and had lost 95% or more by 2019 to 2021. This rests on only 14 of the 44, and it takes the rest of the sky to be like the part we searched. It is no count of flares. Donley and others got 52 or 119 (18 to 240), but their galaxies faded within about four years. Ours had thirty.

## How long did they shine?

ROSAT's survey saw each place only for a few days. From 1992 to 1998 it also took long pictures of single fields. Eight of the 44 lie in one, and at least 6 of 8 still shone:

| Galaxy | Center | Looked at again | Light left |
|---|---|---|--:|
| 2MASS J04280912−5737397 | active | April 1992 | 41% |
| LEDA 40503 | active | December 1992 | 15 to 30%, weakly seen |
| 2MASX J04592888−2229546 | quiet | March 1993 | 80 to 100% |
| PMN J1241−1456 | active | June 1993 | 37% |
| LEDA 435029 | unknown | September 1993 | not seen, at most about half |
| LEDA 3455843 | active | November 1993 | 26% |
| RX J2317.8−4422 | active | May 1997 | about 27% |
| LEDA 2106558 | active | April 1998 | about 45% |

For the other 36 ROSAT has no later picture. Swift and XMM-Newton still saw at least three of them between 2007 and 2012, with about half of that light or more. For the rest we don't know how long they shone. We call none of the 44 a flare or a star torn apart by a black hole. Our best candidate for a torn star, 2MASX J04592888−2229546, fell: a second agent was asked to break it, and found it still bright in 1993. A torn star can shine that long, but other things can, too.

**The picture in words:** at the top this galaxy, at the bottom LEDA 3095728. Both gave ROSAT photons again and again over two days or more in 1990, 41 and 68 in all, where the empty sky gives about 5. In March 1993 the top one was about as bright as before. Swift (2014 at the top, 2010 and 2013 at the bottom) and eROSITA (2020) saw nothing at either. At most 3% and 2% were left in 2020.

## How well was it tested?

All marks were fixed before the 260 were opened, and the README has the table.

- **Known vanished sources:** 8 of 12 came back, exactly the mark, but only by the looser bar. By the stricter one it is 5, and one of the eight is a hot white dwarf that hasn't faded.
- **Flash or lasting:** 7 of 8 known flashes were recognized, and none was called lasting. Of 60 steady sources 53 were called lasting. Of 58 empty places none was called real.
- **What stands there:** right for 16 of 20 known galaxies, again exactly the mark, and for 19 of 20 known stars.
- **Second measurement:** another agent got the photons of 72 of our places without names, mixed with 96 others. All 72 came out as real and lasting, and 93 of the 96 were right.

## What it can't show

- **We chose lights that were strong in 1990.** A center caught at a peak looks as if it had faded. ROSAT's own team [warned of this in 1999](https://arxiv.org/abs/astro-ph/9909315). Swift saw one of the 27 active galaxies in 2007 at least as bright as in 1990. And PMN J1241−1456 is back: XMM-Newton saw it in June 2024 about five times brighter than eROSITA in 2020.
- **Dark isn't always off.** Gas in front of a center can swallow the X-rays.
- **Up to 3 or 4 of the 44 stand there by chance,** most likely among the 17 not known to be active. Two of the 44 pass only the looser bar.
- **The number for the whole sky** has a range that covers only the luck of 14 galaxies. It also hangs on how photons are turned into light. If sources with hard X-rays (high energy) gave a quarter less light per photon, it would be about 40 (18 to 74).

Spectra of the 11 galaxies without a usable one would help most, above all of the center of LEDA 3095728.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
