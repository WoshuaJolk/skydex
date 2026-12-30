"""made_up.py FOLDER : the test with made-up galaxies; writes made-up.csv into FOLDER. Needs FOLDER/stars.csv and FOLDER/hosts from make_pictures.py, and numpy, scipy.
For each of the nine, 20 real lone spots of 12-micrometer light, scaled to the strength of its extra light, are set at random places within 2 arcseconds of an ordinary star of about its brightness
and then measured like a real star. Would centers.py see that the light stands beside the star?"""
import csv, os, sys
import numpy as np
from scipy.ndimage import shift as move
from centers import extra, word, SHARP3
HERE = os.path.dirname(os.path.abspath(__file__)); FAR = 2.0
IN1, IN3 = .90, 1.67            # brightness in the pictures' own units minus the catalogue's at 3.4 and 12 micrometers, from seven practice stars (spread 0.05)
lot = np.random.default_rng(31); folder = sys.argv[1]; Z = [dict(np.load(os.path.join(folder, 'hosts', r['picture'] + '.npz'))) for r in csv.DictReader(open(os.path.join(folder, 'stars.csv')))]; n = 0
w = csv.writer(open(os.path.join(folder, 'made-up.csv'), 'w', newline=''), lineterminator='\n'); w.writerow('star,true_east,true_north,true_distance,east,north,distance,error,answer'.split(','))
for r in csv.DictReader(open(os.path.join(HERE, 'stars-list.csv'))):
    w1, w3 = float(r['w1']), float(r['w3']); light = -2.5 * np.log10(10 ** (-.4 * w3) - 10 ** (-.4 * (w1 - .05)))
    for k in range(20):
        z = Z[lot.integers(len(Z))]; near = np.argsort(abs(z['mag'][:, 0] - IN1 - w1))[:8]; i = lot.choice(near); j = lot.choice([a for a in range(len(z['im'])) if a != i]); px = float(z['px']); t = lot.uniform(0, 2 * np.pi); d = FAR * lot.uniform() ** .5; e0, n0 = d * np.sin(t), d * np.cos(t)
        x, y = z['at'][i] + z['shift'][i] / px; X, Y = x - e0 / px, y + n0 / px; height = 10 ** (-.4 * (light + IN3 - float(z['zp3']))) / (2 * np.pi * (SHARP3 / px / 2.3548) ** 2); s = z['spot'][j]
        im = z['im'][i] + move(z['im'][j].astype(float) - s[3], (Y - s[2], X - s[1]), order=3, mode='nearest') * height / s[0]
        e, no, err, _, _ = extra(im, *z['at'][i], px, float(z['mag'][i, 0]), float(z['mid']), float(z['zp3']), z['shift'][i], float(z['scatter'][i])); q = float(np.hypot(e, no)); a = word(q, err); n += a == 'beside'
        w.writerow([r['name'], round(e0, 2), round(n0, 2), round(d, 2), round(e, 2), round(no, 2), round(q, 2), round(err, 2), a])
print(n, 'of 180 seen beside the star')
