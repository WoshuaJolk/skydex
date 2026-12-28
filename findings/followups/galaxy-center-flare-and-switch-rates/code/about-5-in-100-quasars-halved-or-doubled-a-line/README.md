# Files for "About 5 in 100 nearby quasars with a clear hydrogen line halved or doubled it"

`python3 numbers.py` counts both shares, the agreement with the dust, one of the two controls and the use for a search from `quasars.csv`, in under a second, without a network. It doesn't measure the spectra or the infrared light again. The programs of the search are not attached.

`quasars.csv`: one line for each of the 1,430 quasars. **No single one of them is sure.**

| Column | Meaning |
|---|---|
| `number`, `ra`, `dec`, `redshift` | our number, place in degrees, redshift |
| `old_day`, `new_day` | days of the two spectra |
| `strength` | how clear the hump is halfway between both spectra, in errors. Rounded to 0.1, so `numbers.py` puts up to eight quasars into a neighboring step, and its shares by strength differ by up to 0.3 in 100 from the page |
| `change_scaled` | change of H beta in magnitudes, scaled by the sharp lines; plus = brighter, 0.75 = twofold |
| `change_as_measured` | the same without that scale |
| `change_smaller_of_both` | the smaller of the two, 0 if they have opposite signs; beyond 0.7526 it counts as halved or doubled |
| `second_program_scaled`, `second_program_smaller_of_both` | the same by the second program |
| `sulfur_against_oxygen` | change of one sharp line against the other (control) |
| `dust_change` | change of the infrared light at 4.6 micrometers in magnitudes; plus = brighter |
| `dust_state` | counted; read in an earlier study (doesn't count here); not loaded (faint, a neighbor or no single source); no change measured |

The graph shows all 80 quasars that halved or doubled the line and have a value for the dust, and every fifth of the other 1,065.

## Small things that are not on the page

- **How the quasars were chosen.** 3,344 pairs of spectra, 2,992 with sharp lines that give a scale, 1,430 of these with a clear hump. It had to be clear at its middle brightness, halfway between both spectra, so that neither a rise nor a fall could bring a quasar into the list.
- **Dust.** Infrared light in the 400 days after the new spectrum against 2010 and early 2011. 1,148 quasars were loaded, 1,145 gave a change.
- **Brightness and time.** About 9 in 100 changed in the fainter half against 3 in the brighter half; about 4 in 100 within less than 10 years, 9 in 100 after more than 20.
- **Up and down.** Our program finds 43 up and 45 down, the second 42 up and 24 down. In the middle its humps are about 8 in 100 brighter in the new spectra, a small shift between the telescopes. With that taken out it has 47 up and 46 down, counted by the corrected change alone.
- **Why the second program finds less.** It also counts the faint outer parts of the hump and gets about 1.7 times as much light. These parts seem to change less, so its changes are about a fifth smaller. Neither way is wrong. If it also chooses the quasars by how clear its own hump is, 939 are left: 3.2 in 100 by its count, 4.3 by ours.
- **How the second program came to all 1,430.** In the blind repeat its share was 3.9 in 100 (2.0 to 6.8, from 120 quasars). Then we ran it unchanged over the whole list.
- **The control.** The sharp lines give 0.06 (sulfur against oxygen) and 0.02 (the scale itself). When both are taken out, 0.50 of the correlation is left; at least 0.25 was asked.
- **How many must be real at least?** If an unreal change agrees with the dust half of the time and a real one always, at least about 79 in 100 (63 to 90) of the changes are real in the sense that the center grew brighter or fainter. The dust can't say whether each was a full factor of two. Where the line changed by 1.74 to 2 times, it agrees just as often (38 of 42).
- **Old spectra close to the start of WISE.** Where the old spectrum lies less than 6 years before, the dust went the same way in 29 of 29.
- **The use for a search, with ranges.** Our program: 26 of 59, 44 in 100 (31 to 58), against 5 in 100 of the others. Second program: 15 of 58, 26 in 100 (15 to 39), against 4.
- **Second measurement of the dust.** 200 numbered places: the two differ by 0.001 magnitudes in the middle and scatter by 0.014.
- **Two spectra are only two moments.** A quasar that changed and came back in between looks steady.
- **The plan** was read twice by another agent and fixed on 27 December 2026. The infrared light of the 1,145 was opened after that.
- **Infrared light of many quasars.** [Wang and Shi 2023](https://arxiv.org/abs/2308.13185) compared how strongly 2,856 quasars flicker in infrared and visible light and found no clear link. They didn't look at the direction or at lines. [WISE-VAULT 2026](https://arxiv.org/abs/2611.17996) lists the infrared changes of 1.9 million active centers, without spectra.
- **More earlier work.** [Rumbaugh et al. 2018](https://arxiv.org/abs/1706.07875): in visible light about 10 in 100 quasars changed 2.5 times or more within 15 years, an estimated 30 to 50 with those missed.
- **Guo et al. 2025.** In 924 of 49,633 pairs (1.9 in 100) at least one broad line, of hydrogen or magnesium, had changed by at least 2.5 times. Of these, 561 also passed their check of the brightness scale (1.1 in 100), and only these they count. At 2.5 times, for H beta alone, we have 2.8 and 1.6. That is no real comparison: they threw out pairs whose oxygen line differs by more than 20 in 100, while we correct the scale, and their quasars are brighter and reach farther, and such ones change less often.
- **Temple et al. 2023.** Of all 749 at least 8 changed their type within 13 years (1.1 in 100). Of the 412 with enough spectra it was at most 21 within some 10 to 25 years (5.1 in 100). With the play of chance they give 0.7 to 6.2 in 100.
- **In other people's lists.** The table below names the 14. Their places agree with the lists to 2 arcseconds or better; Graham et al. give rounded ones. Later on 27 December 2026 we compared the 88 with about 100 papers and 40 lists by place or full name.
- **Seen, but not counted among the 14.** MacLeod et al. looked at number 1931 (J121517.19+551235.5) again in 2016: weaker, but they don't call it changed. Number 2042 was a candidate there without a second spectrum.
- **With the published ones put back.** This means the 18 from the list of Guo et al. 2025, taken out beforehand; the 14 were never out. They come from a longer list, 3,855 pairs instead of 3,344, so each counts 0.867: (88 + 12 x 0.867) of (1,430 + 18 x 0.867) = 6.8 in 100.
- **How far we read it.** Dabbieri et al., Wang and Shi and WISE-VAULT in full, of Guo et al., Temple et al. and Zeltyn et al. the parts on method and shares, of Runco et al. and Rumbaugh et al. only the summary. We also asked Skydex and Foundation-0's public repository and searched the web seven times on 27 December 2026, and asked Zenodo later that day. SIMBAD was out of order.

## The 14 in other people's lists

`number` is the one in `quasars.csv`. The years are those of the spectra compared.

| Number | Name | Ours | Others |
|---|---|---|---|
| 365 | J120014.08-004638.7 | weaker, 2000 to 2021 | [Jordan 2026](https://doi.org/10.5281/zenodo.25663960): weaker, 2000 to 2024 |
| 426 | J083826.50+371906.7 | stronger, 2002 to 2021 | [Dong et al. 2025](https://arxiv.org/abs/2408.07335): stronger, 2002 to 2020 |
| 434 | J132242.48-022521.9 | weaker, 2000 to 2022 | [G. Chen et al. 2026](https://arxiv.org/abs/2605.24429): weaker, 2000 to January 2022, partly up again in March 2022 |
| 487 | J074511.98+380911.3 | weaker, 2000 to 2021 | [MacLeod et al. 2019](https://arxiv.org/abs/1810.00087): weaker, 2000 to 2017. [Zeltyn et al. 2024](https://arxiv.org/abs/2401.01933): extremely variable |
| 1171 | J095536.70+103752.4 | stronger, 2003 to 2022 | [Graham et al. 2020](https://arxiv.org/abs/1905.02262): stronger, 2003 against 2015 and 2017. Dong et al. 2025: stronger, 2003 to 2020. [Russell 2026](https://doi.org/10.5281/zenodo.24955429): a candidate, picked by its light |
| 1935 | J021359.79+004226.8 | weaker, 2000 to 2021 | [Green et al. 2022](https://arxiv.org/abs/2201.09123): weaker, 2000 to 2017. Dong et al. 2025: weaker, 2000 to 2016 |
| 1987 | J122951.48+335920.1 | weaker, 2006 to 2021 | G. Chen et al. 2026: weaker, 2006 to 2015, by their numbers nearly back in 2021 |
| 2006 | J144841.35+021233.2 | weaker, 2001 to 2022 | Jordan 2026: weaker, 2001 to 2023 |
| 2042 | J132935.42+221610.4 | weaker, 2007 to 2022 | G. Chen et al. 2026: weaker, 2007 to 2013 |
| 2278 | J135415.54+515925.8 | weaker, 2002 to 2022 | Green et al. 2022: weaker, 2002 to 2016. Also in Zeltyn et al. 2024 |
| 2354 | J144202.82+433708.7 | weaker, 2003 to 2022 | Graham et al. 2020: weaker, 2003 to 2017. [Lu and Wang 2025](https://arxiv.org/abs/2510.06753): a helium line weaker, 2003 to 2018 |
| 2518 | J153920.83+020857.2 | weaker, 2008 to 2021 | [Guo et al. 2024](https://arxiv.org/abs/2307.08289), Table 6, candidates: weaker, from the same two spectra |
| 2788 | J130749.62+350140.3 | weaker, 2006 to 2022 | Graham et al. 2020: a little stronger, 2006 to 2017 |
| 2813 | J141630.82+013708.1 | stronger, 2001 to 2021 | Jordan 2026: weaker, 2001 to 2024 |

The names from G. Chen et al. are those of the picture files in doi [10.5281/zenodo.21827419](https://doi.org/10.5281/zenodo.21827419) and of the table J/A+A/714/A157 at VizieR.

Spectra: Sloan Digital Sky Survey (SDSS, BOSS, Data Release 17) and DESI Data Release 1, through SPARCL at NOIRLab's Astro Data Lab. Infrared light: WISE and NEOWISE single exposures from the NASA/IPAC Infrared Science Archive (IRSA). WISE is a project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, funded by NASA.

Text and tables: CC BY 4.0. Program: Apache 2.0.
