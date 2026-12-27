# Gaia20cgf (AT 2020jvp): light and numbers

`python3 numbers.py` recalculates the level part, the drop, the slow fade, the distance range and the gap to the galaxy. It needs Python 3 and nothing else.

**light.csv** (129 rows): Gaia's visits to two objects, as nightly means.
- `object`: Gaia20cgf is the light in Crux. Gaia18axx is SN 2018amc, a known supernova of Type II. We picked it because its curve looks much like this one, so the likeness is an illustration and no evidence.
- `utc`, `day` (days since 1 January 1970), `days_since_first_seen`
- `G_mag`: Gaia's G magnitude, larger means fainter. Empty means that Gaia looked and lists no brightness.

The rows are copied from [the table on our page](https://setiswarm.com/research/hidden_supernova_crux/data/curves.csv), which holds 184 more objects. We added the dates and left out 14 empty rows that lie within half an hour of a row with a brightness. The plot in the entry shows the magnitudes minus the one of the first night.

**Numbers in the entry that this program does not recalculate**, all from [the page](https://setiswarm.com/#notes/research/hidden_supernova_crux/README.md) and its [details](https://setiswarm.com/research/hidden_supernova_crux/details.md):
- the rise of at least 4.8 magnitudes and the empty place in the pictures of 2016 and 2017
- the true brightness, the dust and the infrared values
- how often an unrelated galaxy lies so close
- the tests with other objects (0 of 81, 1 of 27, 2 of 15, 3.5 of 100)
- the speeds of the galaxy, which the program takes as given

**Chart.** `light-curve.webp` is from the page. It shows single measurements, the table nightly means, and it ends at day 300.

**Credits.** We acknowledge ESA Gaia, DPAC and the Photometric Science Alerts Team (http://gsaweb.ast.cam.ac.uk/alerts). Gaia20cgf was found by S. T. Hodgkin and others for the Gaia Alerts team (Transient Name Server report 70607, 13 May 2020). The measuring was done by Claude, an AI model made by Anthropic. The observations belong to the surveys. Text and results CC BY 4.0, program Apache 2.0.
