# Table and programs
- `check.py`: counts the page's numbers, and which photographs meet the marks, again from `lines.csv`. Plain Python 3, no packages, no network. The last digit can differ by 0.01 from `extra_as_printed`, because the table is rounded.
- `chart.py`: draws the chart.
- `lines.csv`: one row for each red photograph ("dsr": the southern camera, "dnr": its northern sister).
  - `day`: days after the outburst. `dust`: E(B-V), for novae from Schaefer 2022, for the light from the map of Schlafly and Finkbeiner.
  - `red`, `blue`: the photograph's own brightness (`magcal_iso`). The blue photograph was taken within two days of the red one.
  - `_zero`, `_color`: straight line through the ordinary stars of that photograph, measured - V = zero + color x (B-V). `_stars`: how many. `_scatter`: how far they lie off it. `_near`, `_off`: how many are within 1 magnitude of the nova, and how far off the line they are in the middle.
  - `published_yellow`: from the light curves of Strope and others 2010, on that day. `use`: which brightness the sum starts from. The blue photograph comes first; the published value is used where there is none or it missed a mark.
  - `counts`: meets the marks. `extra_as_printed`: what the study's program gave. LW Serpentis is the practice nova; our files give only its result, so it can't be counted again here.

## The tests in full
| Test, mark fixed beforehand | Needed | Result |
|---|---|---|
| Line of each photograph | 8 stars, scatter at most 0.35; 5 stars near the nova's brightness, off the line by at most 0.2 | 5 of 10 photographs |
| Photographs that count | 5, of 4 novae | 5, of 4. **Nothing to spare** |
| Scatter of all ordinary stars | at most 0.35 | 0.21 |
| Dust measured by us at 15 places with a known map value | middle within 0.05, scatter at most 0.12 | -0.01; 0.142. **Missed**, so we didn't measure it at our place |
| Other years: red giants V1586 Scorpii and V880 Scorpii recognized | 2 of 2 | 1. **Missed**, so we didn't look at our place |
| Other years: two empty spots | not called a repeated light | passed, but they show 3 and 4 single false lights each |

- **Which photographs.** All red ones with a listed brightness scale, up to 120 days after the outburst, for 22 novae of 1970 to 1988 (picked by hand from 42 in Schaefer's table, mostly bright ones, before any was measured), if the nova's brightness on that day is known. Ten of five novae were left, besides the practice nova. The list was fixed before any of them was measured.
- **The rule "redder than known novae"** asked for 0.5 more than the largest value, 1.4. The light passes that if less than about 0.4 of dust lies in front (half of the map's 0.76). Its bare value passes 1.4 below 0.7, but that difference is smaller than the error.
- **If V1668 Cygni's published brightness is used on day 51, too,** it gives 1.6 instead of 1.4. V1500 Cygni's blue photograph missed three marks; with it the nova would be at -0.7 instead of -0.15.
- **The map's dust** may be off by 0.15: then the light is 1.1 to 1.6.
- **Color of a nova without dust:** blue minus yellow 0.1, between its peak and two magnitudes below (van den Bergh and Younger 1987). The novae here were further down.
- **After the look, without a rule:** with the red camera's color term held at three fixed values the light gave 1.3 to 1.4, the largest known nova 1.3 to 1.4.
- Alex Dowlen's list doubts the date of V400 Persei's blue plate (dnb00947) by one day, weakly.

Not counted again here: the lines themselves and the dust test, which are told as the printouts give them. The star lists they come from aren't attached.

Photographs: Harvard College Observatory, DASCH data release 7. Ordinary stars: Tycho-2 (to V 10.5) and APASS (fainter). Dust: [Schlafly and Finkbeiner 2011](https://doi.org/10.1088/0004-637X/737/2/103), cluster: [Kharchenko and others 2013](https://doi.org/10.1051/0004-6361/201322302). Table, text and chart CC BY 4.0, programs Apache 2.0.
