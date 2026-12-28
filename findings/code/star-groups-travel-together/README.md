# Files for "Gaia's star groups really travel together"

- `numbers.py`: recalculates all counts, the two limits and the two middle values of the figure from the tables. Plain Python 3: `python3 findings/code/star-groups-travel-together/numbers.py`
- `groups.csv`: one row for each of the 683 groups. `kind`: o cluster, m moving group, by Hunt and Reffert. `speeds`: number of good Gaia DR4 speeds. `verdict`: together, open, or apart (fewer than about a third share one speed). `sure`: how sure the program is that a third or more share one speed. `share` and `own_spread`: part of the stars in the narrow part of the best fit and its width in km/s; only a width of up to 3 km/s counts as one speed. For Berkeley 59 the width is 20 km/s, so its share of 0.95 means no common speed. `practice_or_test`: filled for the 54 famous clusters that built or tested the rule.
- `packed.csv`, `simple.txt`: the simple count of the figure, made after the main result.
- `bygroup.py`: the rule as it was fixed beforehand. It needs numpy, scipy and the speeds of the members from ESA's archive, which aren't attached.

What `numbers.py` doesn't recalculate: the outcome for each single group, the tests with mixed groups and wider errors, the reviewer's count. For the limits it takes from those tests how often a mixed group is noticed (90.7% below the line of 5%, 92.3% as low as HSC 1542).

Licenses: tables and text CC BY 4.0, programs Apache 2.0. Gaia data: ESA/Gaia/DPAC.
