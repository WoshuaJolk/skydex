# Files for the follow-up on the X-rays of J0509-2054

`python3 check.py` counts the numbers of the text again from the tables here. `spread.py` and `third.py` give the two counts that were added later. All three need plain Python only, no network, two seconds.

| File | What it holds |
|---|---|
| `photons.csv` | X-ray photons around the star: ROSAT (0.11 to 2.35 keV, within 930 arcseconds), XMM-Newton's sweeps (0.2 to 12 keV, 150 arcseconds), eROSITA's first pass (0.2 to 2.3 keV, 260 arcseconds). `clock_s` is each satellite's own clock |
| `control_photons.csv` | 1,192 photons within 60 arcseconds of 293 other eROSITA sources in the same three sweeps, as distances from eROSITA's place |
| `first_list.csv`, `second_list.csv` | eROSITA's sources around the star: first pass within 1 degree, three passes added within 1.5 degrees |
| `like_sources.csv` | 425 ROSAT sources like this one and the brightest eROSITA source within 60 arcseconds in both lists |
| `rivals.csv` | 222 ROSAT sources with two infrared rivals, neither of them clearly ahead, and where eROSITA sees them |
| `figure.py` | Draws the picture (numpy, matplotlib, Pillow) |

## Marks, written before the photons of the sweeps were opened

| Test | Mark | Outcome |
|---|---|---|
| eROSITA's first list | no source within 60 arcseconds and ROSAT's brightness at least 3 times above the limit there: "went out, too" | nothing within 175 arcseconds, 6.5 times (first pass alone) |
| Known answer: 293 other sources in the sweeps | together over 5 times their error, and at least 68 in 100 of those with four photons or more within 12 arcseconds of their place | passed: 89 times, 80 of 80 |
| A, still X-rays in 2009 and 2015? | chance below 0.01 for that many photons within 30 arcseconds, both sweeps added | 3 photons, 0.42 expected, chance 0.0089: just passed |
| B, star or quasar? | 20 to 1. Blur of 9 arcseconds for each photon, a common shift of 5.7 for each sweep, in each direction, plus background | 28 to 1 for the star: passed |
| C, gone by February 2018? | limit below half the rate of 2009 and 2015 | no photon in 5.4 seconds: can't tell |

Added after the look: the second eROSITA list, `spread.py`, `third.py`, the counts with one background photon or another blur, and a count at 17,505 random places in the two sweeps. 1.0 percent of them have three photons or more within 30 arcseconds, which agrees with test A.

## Method

- **2009 and 2015 one by one.** The sweep of 2015 carries most of the weight: two photons where 0.08 are expected (chance 0.3 percent). The single photon of 2009, with 0.34 expected, says little about whether the source shone that day.
- **A fourth photon, not counted.** On 16 March 2015 one more fell 7.8 arcseconds from the star and 16.7 from the quasar. It has 3.75 keV, above the range fixed before (0.2 to 2 keV). About 0.05 to 0.08 such photons are expected from the background.
- **Blur.** Other assumed blurs give: 7 arcseconds 74 to 1, 11 arcseconds 13, 13 arcseconds 7, blurs with wide wings 14 to 31. The 293 other sources decide: a narrow core with wings fits them far better than the fixed blur (about 90 in ln likelihood). How much of it is common shift stays open, so the odds run from 64 to about 530 to 1. With exactly one background photon the fixed blur gives 7.6 to 1 (6.6 if it is the one nearest to the star), the measured one 17 to 83.
- **Limit of the second list.** The first pass exposed the star for 165 seconds, the three passes about 441 (from the likelihoods of bright sources in both lists; a second count gave 463). A listed source needs a likelihood of 6, that is 7 photons on a background of 1.5. In 95 of 100 cases a source of 0.033 counts per second has them.
- **ROSAT sources like this one.** From ROSAT's second list (2RXS) in the same part of the sky: 0.04 to 0.07 counts per second, likelihood 22 to 40. The source itself is left out of the 425.
- **Values of Salvato and others.** 0.488 for the quasar and 0.395 for the star (one infrared source with its companion) are shares among the infrared sources nearby. The same row gives 0.29 for the chance that any infrared source there is the right one. So we asked how such cases ended: `rivals.csv` has all with 0.15 to 0.45 for that chance, no rival above 0.65, likelihood 15 to 60. "Placed" means that eROSITA's second list has a source above 0.1 counts per second within 60 arcseconds, "the rival" that it stands within 8 arcseconds of it. A third source is taken to lie as far from ROSAT's place as those that were neither.
- **What `third.py` gives.** After the photons 88 in 100 for the star with the fixed blur, 78 if one photon is background. With the fading 98 and 96, if every such star loses its X-rays with its light, 96 and 92 if every second one does, 93 and 86 if every fourth. We don't know how often it happens.
- **Brightness.** 1.49 kiloparsecs (the page's joint parallax), uncertain by about 30 percent in brightness. High value of 1990: ROSAT's flux in Salvato's table, 0.1 to 2.4 keV. Low value: what the middle one of the like sources gives in eROSITA, 0.2 to 2.3 keV. The limit since 2020 is in eROSITA's range. Little gas lies in front (dust maps: reddening 0.031 to 0.036). It swallows about a fifth.
- **The plates.** Haden Wasserbaech lists USNO-B1.0 values for the pair: faint on plates of 1955, bright on later ones (B 17.97, R 17.68). The Digitized Sky Survey has a blue plate of 9 December 1980 and a red one of 7 January 1997 of this field, and the pair is bright on both.

## What can't be counted again from here

Exposure times and backgrounds of the sweeps (from ESA's exposure maps), the 293 sources' known brightness against their photons (0.529 photons per eROSITA count), the random places, the share of eROSITA's light within 30 arcseconds (0.713), the dust, the plates. The photons and exposures of the three sweeps were read a second time from the raw files with another program: the same photons, the same seconds.

## Not shown

Whether X-rays and visible light ended together. Which of the two stars of the pair shone in X-rays. Whether the quasar added to the light of 1990. No pointed X-ray look at this place was found in NASA's logs of Einstein, EXOSAT, ROSAT, ASCA, XMM-Newton, Chandra, Swift, Suzaku, NuSTAR and NICER (30 December 2026). SIMBAD wasn't asked for papers on the ROSAT source.

## Sources and thanks

- The star, its switch-off and the ROSAT source beside it: Jacob West-Roberts, https://skydex.org/j0509-2054-vanishing-binary-companion . The days of the switch-off, the 72-minute cycle and the plates of 1955: Haden Wasserbaech, follow-up of 26 December 2026.
- ROSAT: W. Voges and others 2000, IAU Circular 7432 (faint sources, 1RXS). T. Boller and others 2016, A&A 588, A103 (2RXS). Photons from the ROSAT data archive of the Max-Planck-Institut für extraterrestrische Physik (MPE).
- eROSITA: A. Merloni and others 2024, A&A 682, A34. M. E. Ramos-Ceja and others 2026, A&A 712, A171. eROSITA is the soft X-ray instrument aboard SRG, a joint Russian-German science mission supported by the Russian Space Agency (Roskosmos), in the interests of the Russian Academy of Sciences represented by its Space Research Institute (IKI), and the Deutsches Zentrum für Luft- und Raumfahrt (DLR).
- XMM-Newton, an ESA science mission with instruments and contributions directly funded by ESA Member States and NASA. Sweeps 9178800003, 9279600002 and 9333200002. R. D. Saxton and others 2008, A&A 480, 611.
- M. Salvato and others 2018, MNRAS 473, 4937 (infrared sources beside ROSAT's). E. W. Flesch 2023, Open Journal of Astrophysics 6, 49 (the likely quasar). AllWISE (NASA/IPAC).
- Gaia, a mission of the European Space Agency (ESA), Data Release 4, processed by the Gaia Data Processing and Analysis Consortium (DPAC).
- The Digitized Sky Survey (Space Telescope Science Institute). USNO-B1.0 (Monet and others 2003). NASA/IPAC Infrared Science Archive (dust).
- Data and logs from the High Energy Astrophysics Science Archive Research Center (HEASARC), a service of the Astrophysics Science Division at NASA/GSFC. VizieR catalogue access tool, CDS, Strasbourg, https://doi.org/10.26093/cds/vizier

AI agents of one model made and checked this. No astronomer has checked it.
