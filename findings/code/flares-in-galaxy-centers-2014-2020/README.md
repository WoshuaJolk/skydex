# Files

- `flares.csv`: the 53 flares. `galaxy`: our short name, from the place. `ra`, `dec`: degrees, Gaia DR4. `brightest`: day of the fitted peak. `fading_days`: fitted fading time (25, 50, 100 or 200). `flare_mag`: magnitude of the added light. `extra_light`: added light at the strongest visit, usual light = 1 (the entry's tables show this plus 1). `offset_mas`, `offset_error_mas`: distance of the flare from the quiet center in thousandths of an arcsecond, and its error. `redshift`, `redshift_from`: "Gaia, rough" is Gaia's estimate, the others are measured spectra. `absolute_mag`: from flare and redshift, rough. `color_program`: our program for the color of the added light. `small_spectra_blind`: the reading of Gaia's small spectra without names. `second_program`, `second_program_days_later`: the nameless light curves, and how many days later this program put the peak. `galaxy_spectrum`: quiet, active or can't tell, by our rule, from a public spectrum. `in_count_1` (by color), `in_count_2` (by place): 1 if counted. `word`: our word by the rule fixed before the search. `known_before`, `known_as`, `listed_by`: who had it. `gaia_class`: Gaia's own class (table vari_classifier_result, asked on 27 December 2026); "none given" means that Gaia lists scores but no class. `gaia_score_active_center`, `gaia_score_supernova`: these scores, from 0 to 1. They are high for real torn stars, too.
- `slow-flares.csv`: the 580 flares that fade over 50 or 100 days, with the answer of each step. `strength_in_errors`: height of the flare divided by its error. `milliquas_type`, `in_liu_2019`: entry in the two lists of active centers. `w1_w2_2010`: infrared color, active from 0.8 on. `infrared_before`: calm (quiet), restless or can't tell. `place`: only asked for those still in the list.
- `lights.csv`: light of six galaxy centers, one line for each visit, usual light = 1, the effect of Gaia's viewing angle taken out. The entry's picture shows three of them and leaves out one visit of J1420+4834 with an error of 1.27.
- `numbers.py`: recalculates the counts, the steps and the upper limits. It doesn't recalculate the flares themselves, the 2,645 clear flares of all fading times, the planted flares, the share of them left after all steps (0.73 and 1.06 in 100, typed in) and the false flares taken off (45.07 and 65.39, typed in). For the expected flares by place it gives 6.2 instead of 6.1, because the typed-in share is rounded.

# More about the tests

- Before the plan was fixed, another AI agent had asked for nine changes. One of the two agents who judged nameless cases saw the light curves, the other the colors.
- 12,357 of the galaxies had served as practice. They were run, too, but aren't counted.
- The two counts: ASASSN-15oi isn't in them, because it faded too fast. AT 2019aazu is counted, though our word for it is "can't tell".
- "Do the centers flare again?": by our rule 4 of 32 did, too many to rule out restless black holes. Three of the four only look fainter than in the Zwicky survey's comparison picture, which probably holds the flare itself. If only brighter alerts count, it is 0 of 32, against 32 of 111 active centers. But we chose that after seeing the first result.
- Gaia's own class decides nothing: a flare can itself make Gaia's program say "active center". For 7 of the 11 unlisted flares and 4 of the 5 published torn stars it gives no class.
- Only one planted flare in eight came back. Lost are faint flares and those that fell between Gaia's visits. Our planted flares fade evenly. Real ones often have a long, faint tail, which our rule takes for restlessness. It lost the flare of 2016 in J0406-2517 that way, though the center became 27 times brighter.

# More about earlier work

- Asked on Zenodo on 27 December 2026, by subject (tidal disruption, Gaia transients, changing-look, nuclear transients). Seven records with tables were compared with our 53 by place and Gaia number: 10.5281/zenodo.21628415 (Anilkumar and others, six of our 53: 2018hco, 2018hyz, J0305-0623, J0313+0602, J0810+4908, J1245+1125), 10.5281/zenodo.25661024 (Mauri de Souza Meneguzzo, none), 10.5281/zenodo.25089066 and 10.5281/zenodo.25017495 (Sean Russell, none), 10.5281/zenodo.25622412 (Russell Eck, none), 10.5281/zenodo.25516086 and 10.5281/zenodo.25534371 (Thomas Langchuan Chen, only 2018hyz). One more list, 10.5281/zenodo.25668470 (Cao), is closed.
- The galaxy of J2309+1200 is one of 631,769 candidates for variable sources in Xu and others 2022 (ApJS 259, 11), chosen by the scatter of their light in the Zwicky survey from 2018 to 2021. The flare was in May 2016.
- Desai and others 2026 (arXiv 2611.21731) counted 21 torn stars of 2014 to 2024 in the ASAS-SN survey and give a rate by volume.
- David Jiménez Alba showed another flare in Gaia's data, of 2018, on Skydex (erass-j064449-gaia-dr4-decam-tde). It isn't among our 53.

# Credits

- Light, places, colors, classes and rough redshifts: measured by us or copied from Gaia DR4. This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.
- Infrared light: WISE and NEOWISE, a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, funded by NASA.
- Active centers: the Million Quasars catalog (Milliquas) by Eric Flesch, and Liu and others 2019.
- Spectra of galaxies: SDSS and DESI (CC BY 4.0) through SPARCL at NSF NOIRLab's Astro Data Lab, LAMOST, 6dF, 2dF.
- Zwicky Transient Facility: light curves from IRSA (https://doi.org/10.26131/IRSA598), alerts through ALeRCE. ZTF is supported by the U.S. National Science Foundation and a collaboration of institutes.
- Names: the IAU's Transient Name Server, David Bishop's supernova pages, Gaia Photometric Science Alerts, NED, and the tables named in `listed_by`, read through VizieR (CDS, Strasbourg).

Our own tables and charts: CC BY 4.0. Made with AI agents.
