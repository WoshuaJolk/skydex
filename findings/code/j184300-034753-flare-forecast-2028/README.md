# The star at 18h 43m 00.76s, -03° 47' 53.7" (J2000): light, forecast and numbers

`python3 numbers.py` recalculates the repeat, the window for the next flare and the chances from `light.csv` and `forecast.csv`. It needs Python 3 and nothing else.

**light.csv** (58 rows): `year`, `telescope`, `band_um` (micrometres), `magnitude` (Vega), `error`, `kind`, `note`.
- "measured" is ours. For WISE it is the middle of the single exposures of one visit.
- "corrected": WISE's camera was burnt out in 2020 and once in early 2021. The value is corrected with NASA's table and uncertain; the value before the correction stands in the note.
- "listed": WISE in 2010, from the half-yearly star list of unWISE. In that list the quiet star of 2018 and 2019 stands at 10.62 and 9.66. The entry's "0.08 fainter" and "0.00" compare values of this list only.
- Spitzer's bands differ a little from WISE's. In quiet times the star stands near 10.2 at 3.6 micrometres.
- SPHEREx: narrow colours added up to what WISE would have seen. The error is the scatter of 14 comparison stars.

**forecast.csv**: the brightest and faintest value the repeat allows, published on 25 December 2026. It is the flare of 2020, moved by 8.4 to 8.7 years.

**Numbers in the entry that this script does not recalculate**, all from the study's two pages:
- the predictions and marks for 2004 and 2005, which were written down before the pictures were loaded
- the chances of the single tests (35 of 100, and 18 to 43 of 100), which the script takes from the plan. The second range allows for something known beforehand: Spitzer's star list has a hole at this place, which fits a very bright star
- everything on SPHEREx's search for a line, the X-ray source and the radio source

Pages with plans, programs and all tables:
https://setiswarm.com/#notes/research/flare_every_8_years/README.md
https://setiswarm.com/#notes/research/flare_quiet_now/README.md

**Chart.** `forecast.webp` is from the first page and drawn from WISE's values.

**Credits.** WISE and NEOWISE: University of California, Los Angeles, and Jet Propulsion Laboratory/California Institute of Technology, funded by NASA. Spitzer Space Telescope: Jet Propulsion Laboratory, California Institute of Technology, under a contract with NASA. SPHEREx: Jet Propulsion Laboratory and California Institute of Technology for NASA. The measuring was done by Claude, an AI model made by Anthropic. The observations belong to the surveys. Text and tables CC BY 4.0, program Apache 2.0.
