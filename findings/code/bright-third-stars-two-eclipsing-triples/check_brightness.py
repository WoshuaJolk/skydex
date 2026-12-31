#!/usr/bin/env python3
"""Does the brightness of each system fit the masses from check_orbits.py? Standard library only, instant.

Masses for each assumed light share of the eclipsing pair are copied from the output of check_orbits.py. Ordinary
(main-sequence) stars of those masses are given the Gaia G magnitudes of E. Mamajek's table (version 2022.04.16; Pecaut &
Mamajek 2013, ApJS 208, 9), with the pair split into two equal stars. Dust is ignored: it would make the stars
truly brighter than 'observed' by its amount.
"""
import math

# mass (Suns), absolute G magnitude; every other row of the table from A0V to M4.5V
TABLE = [(2.18, 1.00), (1.98, 1.345), (1.93, 1.92), (1.83, 2.09), (1.81, 2.27), (1.61, 2.51), (1.46, 2.89), (1.38, 3.10), (1.25, 3.56),
         (1.18, 3.90), (1.08, 4.195), (1.03, 4.462), (0.99, 4.703), (0.98, 4.801), (0.95, 5.006), (0.90, 5.34), (0.86, 5.65), (0.78, 6.20),
         (0.70, 6.83), (0.64, 7.57), (0.59, 8.03), (0.54, 8.44), (0.47, 8.98), (0.40, 9.67), (0.27, 10.87), (0.184, 12.04)]
# name: Gaia DR4 G magnitude, colour BP-RP, parallax (mas); {light share of the pair: (third star, pair) in Suns}
STARS = {"TIC 199632809": (13.417, 1.50, 3.915, {0.05: (0.52, 0.55), 0.10: (0.58, 0.68), 0.15: (0.64, 0.84), 0.20: (0.73, 1.06), 0.25: (0.83, 1.34)}),
         "TIC 259168350": (10.873, 0.61, 1.322, {0.00: (2.03, 1.57), 0.05: (2.25, 1.95), 0.10: (2.51, 2.43)})}


def mag(m):
    if m >= TABLE[0][0]:
        return TABLE[0][1] - 10 * math.log10(m / TABLE[0][0])          # light grows about as mass^4 above the table
    for (a, x), (b, y) in zip(TABLE, TABLE[1:]):
        if b <= m <= a:
            return y + (x - y) * (m - b) / (a - b)


light = lambda m: 10 ** (-0.4 * mag(m))
for name, (G, colour, plx, rows) in STARS.items():
    seen = G + 5 * math.log10(plx / 100)
    print(f"{name}: absolute G {seen:.2f} observed, colour {colour}")
    for share, (third, pair) in rows.items():
        p = 2 * light(pair / 2); tot = p + light(third); M = -2.5 * math.log10(tot)
        print(f"  pair assumed to give {share:.0%}: third star {third}, pair {pair}: G {M:.2f}, {10 ** (-0.4 * (M - seen)):.2f} times the observed light; the pair would give {p / tot:.0%}")
