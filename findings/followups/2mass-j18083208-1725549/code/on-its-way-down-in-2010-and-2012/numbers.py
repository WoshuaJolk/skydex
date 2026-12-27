#!/usr/bin/env python3
"""Prints the numbers of the follow-up from brightness.csv. Python 3, nothing to install.

brightness.csv: K = 2.1 to 2.2 micrometers, H = 1.6 to 1.7; new = 1 for the two pictures of this follow-up, the other
values are those of the parent entry. The value of 2010 already has the 0.09 magnitudes for the narrow filter taken off.
Not worked out here: the two measurements themselves, the tests on hidden stars and the temperatures."""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
ROWS = {(r['band'], r['year']): (float(r['year']), float(r['magnitude']), float(r['error']))
        for r in csv.DictReader(open(os.path.join(here, 'brightness.csv'), encoding='utf-8'))}


def times(a, b):
    return 10 ** (0.4 * (b[1] - a[1]))


def fading(a, b, label):
    years = b[0] - a[0]
    print(f'{label}: {(b[1] - a[1]) / years:.2f} +- {(a[2] ** 2 + b[2] ** 2) ** 0.5 / years:.2f} magnitudes a year')


k1998, k2006, k2010, k2012, k2016 = (ROWS['K', y] for y in ('1998.29', '2006.56', '2010.62', '2012.32', '2016.55'))
h1998, h2006, h2012 = (ROWS['H', y] for y in ('1998.29', '2006.56', '2012.56'))
print(f'August 2010, 2.2 micrometers: {k2010[1]:.2f} +- {k2010[2]:.2f}; 1998 {k1998[1]:.2f} and {ROWS["K", "1998.65"][1]:.2f}; '
      f'{times(k2006, k2010):.1f} times fainter than in July 2006')
print(f'July 2012, 1.6 micrometers: {h2012[1]:.2f} +- {h2012[2]:.2f}; 1/{times(h1998, h2012):.0f} of 1998, 1/{times(h2006, h2012):.0f} of July 2006')
fading(k2006, k2010, 'Fading, July 2006 to August 2010')
fading(k2010, k2012, 'Fading, August 2010 to April 2012')
fading(k2012, k2016, 'Fading, April 2012 to July 2016')
line = k2006[1] + (k2012[1] - k2006[1]) * (k2010[0] - k2006[0]) / (k2012[0] - k2006[0])
print(f'A straight line between July 2006 and April 2012 gives {line:.2f} for August 2010')
