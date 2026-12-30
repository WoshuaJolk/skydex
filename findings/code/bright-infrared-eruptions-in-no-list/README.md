# Files

`python3 numbers.py` recalculates the share, the correction and the rates from the counts. `python3 answers.py`, started inside this folder, works out from `visits.csv` which stars fell by 3 magnitudes and which had a light at the place half a year before. Both need no packages. They don't repeat the search, the reading without names, the comparison with the lists or the measuring in the pictures.

- `stars.csv`: the 13 unlisted stars and three known cases (J1548-5359, our own; J1800-2255 and J1732-3326, listed by others). `fall` and `before` are the answers from WISE's list alone. By them only five of the 13 fell by 3 magnitudes. The four others of the nine in the entry come from pictures or from studies of single stars: J1756-2457, J1754-2633, J1752-2611, J1801-2320.
- `listed.csv`: the 24 eruptions that others had first, with the same answers. 12 of them are confirmed novae, on which the words were tried. One of the 24 stands in its list with a date 5.4 years after our eruption. By the rule fixed beforehand it counts as listed.
- `visits.csv`: every visit of WISE for all 40 stars at 3.4 and 4.6 µm. `state`: seen, overexposed or limit. A limit means that WISE usually lists stars brighter than this. Last column: with NASA's table for overexposed stars. `arcsec_from_place` above 1 is probably an old neighbor.
- `pictures.csv`: the four stars measured in WISE's pictures. A second agent agreed without knowing the first numbers.
- `neighbors.csv`: what other telescopes list within 12 arcseconds. `coverage.csv`: which list could have had which star. Zuckerman and others 2023 take lights first seen from January 2015 to July 2020 (their table has one of 30 September 2014, so the two stars of 2014 are "partly"). For MOA only the time was compared, not the place.
- `quick_rule.py`, `exact_rule.py`: the two rules of the search. They need numpy and the data, which aren't here.

**The lists we asked.** Known novae (our table of 402, the lists of B. Gray and K. Mukai, and Mukai's unconfirmed candidates), Transient Name Server (217,109 objects), Gaia Alerts (27,076) and Hodgkin and others 2021, VSX, SIMBAD, CBAT and ASAS-SN pages, Zuckerman and others 2023, De and others 2021, Karambelkar and others 2026. From VISTA and UKIDSS: Lucas and others 2017 and 2024, Contreras Peña and others 2017, Medina and others 2018, Saito and others 2013, Navarro and others 2020 (two papers), Husseiniova and others 2021, Nikzat and others 2022, Sanders and others 2022. Lens events of OGLE and KMTNet to 2025, of MOA to 2014, Mróz and others 2019 and 2020, Wyrzykowski and others 2023, Poleski and others 2021. Park and others 2021 (young stars), Wang and others 2025 and Ranaivomanana and others 2025 (erupting double stars), MSX and AKARI. Copies of 22 to 27 December 2026.

**Not reached:** MOA's alerts after 2014, the lens events of UKIRT (Shvartzvald and others 2017, 2018), Guo and others 2024, and the list of the WISE Transients Project. A list of changing sources by Kang and others 2025 (arXiv 2511.22071) starts from sources that WISE had seen in 2010, so it could only have a light that stands beside an old source. Its tables were announced and not looked at.

**In no such list, but in public before us:** J1746-2803 stands in [Derek Gathright's notes](https://github.com/derek/starlord/blob/main/erupt/04-sagittarius-hidden-nova.md) of 24 December 2026, as probably a nova. None of their numbers is copied here.

**Slips of ours.** Two kinds of lists were missing at first, so the count was 13 before it was 11. We read WISE's overexposed values as "this or brighter", but NASA says that its list gives them too bright. We loaded summed pictures from a server before reading its rules, stopped when we noticed it, and so read 55 pieces of sky instead of 97. The original places of overexposed stars were called too exact.

**Counts elsewhere.** Others put all novae of the Milky Way at 26 to 67 a year. Our rate isn't an independent check of them.

Data: WISE and NEOWISE (NASA), unWISE (Meisner and others 2022), VISTA (ESO), Spitzer (NASA), 2MASS, Gaia (ESA). Tables and programs: CC BY 4.0.
