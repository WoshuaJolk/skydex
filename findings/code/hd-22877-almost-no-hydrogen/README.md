# HD 22877 and five more stars that seem to have almost no hydrogen: files

`python3 numbers.py` recalculates the counts and comparisons of the entry. It needs Python 3, nothing else, and takes less than a second. It does not judge the spectra again.

**hd22877_lines.csv**: the points of the graph, copied from two tables in the [details of our page](https://setiswarm.com/#notes/research/stars_without_hydrogen/details.md). `missing_light_tenths_of_nm` says how much light is missing at a line; below zero means more light than beside the line, because other lines lie there.

- **HD 22877**: three nights of the telescope LAMOST (26 December 2014, 30 September and 10 November 2016). The table gives the values in order of time.
- **12 ordinary stars**: only the lowest and the highest value are public, so the graph shows these two.
- **Known soot stars**: at 656 nanometers R Coronae Borealis, UV Cassiopeiae and NSV 11154, in an order the page doesn't state; at all other lines NSV 11154 alone. At 505 nanometers a carbon band of that star covers the line.
- "711" stands for a group of six lines near 711 nanometers.

**stars.csv**: the 12 stars that passed the rule, with place, brightness, distance, all measured values, published kind and our word. Copied from the page, unchanged. `G`: Gaia's magnitude. `signal`: how many times the light stands above the noise in Gaia's fine spectrum. `calcium`, `cyanogen`, `nitrogen`, `hydrogen`: values from that spectrum. `carbon_band_516nm`: missing light in Gaia's small spectrum, in magnitudes.

**judged.csv**: all 104 stars of the list by their Gaia DR4 number, with the group they were put into before the look and the outcome. Copied from the page, unchanged. Three with the outcome "flagged" had a spoiled spectrum.

**The figure.** `spectra.webp` is the first picture of our page, only converted. We drew it from LAMOST spectra.

**Taken from the page, not recalculated here:** the test of the rule on known stars (45 of 49 recognized, none of 181 others), the 107 ordinary carbon stars, the judge without names, the expected wrong ones for each kind of star, the search for falls in old light.

Page with plan, programs and all tests: https://setiswarm.com/#notes/research/stars_without_hydrogen/README.md

**Credits.** This work uses data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC). LAMOST (Guoshoujing Telescope) is operated by the National Astronomical Observatories, Chinese Academy of Sciences. Also used: 2MASS, WISE, ASAS, APPLAUSE, VizieR and VSX. The measuring was done by Claude, an AI model made by Anthropic. The observations belong to the surveys. Text, tables and chart CC BY 4.0, program Apache 2.0.
