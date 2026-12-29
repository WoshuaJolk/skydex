# Files for the star of 1999 in Aquila

`python3 recount.py` works out the numbers of the entry again. It needs plain Python 3 and nothing else.

- `light.csv`: brightness by date, as magnitudes. The lines use slightly different zero levels, by up to about 0.2 magnitudes. An empty magnitude means that nothing was seen.
- `points.csv`: the second measurement of the two infrared scans of 4 and 9 August 1999. The agent who made it got pictures without names, dates or places and 38 numbered points: ordinary stars, empty places and this object, which is point 3. Light is in counts. `change` is in magnitudes, positive means fainter on 9 August, and the middle of the ordinary stars is zero. It is empty where no star was found. The last column is the scatter of ordinary stars of that brightness, joined with the noise of the point.
- `hydrogen.csv`: change of the light of hydrogen (H-alpha) between the first and the last picture, in magnitudes, positive means fainter in the later one. Twelve certain planetary nebulae, five known novae, and this object in the last row. `ours_line_only` is the light of the line without the star's own red light, and the marks were asked of this column. `ours_fit` and `ours_sum` are the line together with the star, measured in two ways: all stars fitted together, and a plain sum of the light. The `helper` columns are from a second agent with nameless pictures and a program of its own.

The second agent got many of the pairs in the other order. Here all rows run from the earlier to the later picture.

Data: 2MASS, IPHAS and IGAPS, Carlsberg Meridian Catalog 15, AllWISE, Pan-STARRS. Our tables: CC BY 4.0.
