# Omicron Piscium's faint companion

`python3 reproduce.py` prints every number on the page from the small tables here. It needs numpy and takes a second.

| File | What it is |
| :--- | :--- |
| `gaia_dr4.csv`, `gaia_dr3.csv`, `hipparcos.csv` | Archive rows for the star and the companion |
| `surveys_raw.csv` | The companion in 2MASS, UKIDSS LAS DR9 and Pan-STARRS1, from VizieR |
| `lookalikes.csv` | Every Gaia DR4 star within 6 degrees with a similar distance and motion |
| `bhac15.csv` | Part of the Baraffe et al. 2015 model grid: mass against J and K brightness at 0.3 to 1 billion years |
| `companions.csv` | The 60 companions of bright stars found in none of the lists checked; `strong` marks the 37 unlikely to be chance |
| `fetch.py`, `archive.py` | Rebuild the first four tables |
| `figure.py` | Draws the graph (needs matplotlib) |
| `search/` | The full search; `search/run.sh` runs it from the start in about 45 minutes |

## Choices that matter

- **Stars searched around:** Gaia DR4 brighter than G 6.6, plus Hipparcos for stars too bright for Gaia, within 500 parsecs. 12,215 stars.
- **What counts as a match:** parallaxes within 3 sigma, difference in motion below the pair's escape speed allowing 2 sigma of error, less than 30,000 au apart.
- **What counts as unlisted:** not in the Washington Double Star catalogue or its supplement, El-Badry et al. 2021, Kervella et al. 2022 or any of Gaia DR4's own pair tables. Other catalogues were checked by hand for Omicron Piscium only, so some of the other 59 may be known elsewhere.
- **`strong`:** fewer than 1 in 1,000 odds of an unrelated star matching as well, counted from real stars within 1 degree. Omicron Piscium's companion is so far from its star that this simple count gives 1.4 in 1,000; the 6 degree count in `reproduce.py` is the better test and finds no look-alike.
- **Colours:** Gaia's BP and RP bands are spoiled by the glare of a bright star nearby, so the table gives Gaia's `pseudocolour` instead.

## Repeat run

The whole search was run again from the start on 27 December 2026 with the scripts in `search/`. It returned all 60 companions and one more, Gaia DR4 3017361069726478976 near the Orion Nebula. That one has a 14% chance of being unrelated, so it was not added.

## Not claimed

- That the pair is bound. The motions differ by about the escape speed.
- That it is a brown dwarf rather than a very small star. The mass range crosses the border.
- Alcor's faint companion, which also turned up. It is already in Gaia DR4's pair tables and in a public list of ultracool dwarfs.
