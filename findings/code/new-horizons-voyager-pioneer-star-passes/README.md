# Stars the five outbound spacecraft will pass: how it was worked out

- `passes.csv` is the result: 80 passes within 1.15 parsecs (3.75 light-years) in the next 1.5 million years, with 90% ranges.
- `reproduce.py` rebuilds `passes.csv` and prints every number in the entry, except the count of planetary systems. Needs numpy and pandas, about 20 seconds, no internet.
- `output.txt` is what it prints.
- `passes.py` works out each pass, including the shared motion of doubles and triples. `galaxy.py` follows a star and a spacecraft through the Milky Way. `probes.py` works out where each spacecraft is heading.
- `planets.py` checks the known planetary systems and writes `planets.csv`. Needs the internet.
- `search.py` repeats the search of Gaia DR4, and `archive.py` runs its queries. Needs the internet, about 5 minutes.
- `figure.py` draws the figure. Needs matplotlib.

Inputs: `hz_*.txt` are the spacecraft states from JPL Horizons. `shortlist.csv` and `stars.csv` come from the Gaia search, `nearby.csv` from Gaia DR4's table of stars within 10 parsecs, `companions.csv` and `g203-47.csv` from Gaia DR4. `stars-2019.csv` holds the older Gaia DR2 numbers used for the check.

Choices that matter:

- The search needs a Gaia speed toward us from 3 or more visits, with signal-to-noise of 10 or more, and a distance good to 2%. Stars without such a speed are missing, apart from the nearest ones, whose speeds come from Gaia DR4's own table of the nearest stars.
- Six stars were dropped because Gaia's distance is false: they are blended doubles, far too faint for how near they seem. Two more were dropped by hand. Gaia DR4 2019818429550952576 looks like a pass 0.7 light-years from Voyager 1, but it is a very tight pair whose shared motion is not known. The speed of Gaia DR4 5250219394751014912 is uncertain by 43 km/s.
- Companions were looked for only for stars passing within 1 parsec. The `note` column marks stars that may have an unseen one.
- A second run of `search.py` on 27 December 2026 found every star on the shortlist again, and one more that passes outside the limits of the table.
- The mass shares used for doubles and triples, and the errors on them, are written in `passes.py`. They are judgements based on brightness or published masses.
