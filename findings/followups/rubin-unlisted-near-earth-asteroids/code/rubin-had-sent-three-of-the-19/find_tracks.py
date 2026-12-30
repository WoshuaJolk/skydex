"""Which of the page's dots stand in the Minor Planet Center's file of isolated tracklets?

python3 find_tracks.py itf.txt.gz detections.csv single-night-leads.csv     plain Python, about a minute
itf.txt.gz: the Minor Planet Center's public file (about 130 MB). The two tables: the page's code folder.
Writes nights.csv into the folder where it is started.

A dot counts as found if one of Rubin's lines (station X05) has the same time within 5 seconds and the same
place within 1 arcsecond. As a control, all dots are moved by two minutes, a day or 0.01 degrees and searched again.
"""
import csv, gzip, sys
from collections import Counter, defaultdict
from datetime import date, timedelta
from math import cos, hypot, radians
ZERO = date(1858, 11, 17)
name = lambda mjd: (ZERO + timedelta(days=int(mjd))).isoformat()

lines = []
for l in gzip.open(sys.argv[1], 'rt', errors='replace'):
    if l[77:80] != 'X05' or l[14] != 'C' or l[15:19] != '2026': continue
    t = (date(2026, int(l[20:22]), int(l[23:25])) - ZERO).days + float('0' + l[25:32].strip())
    ra = 15 * (int(l[32:34]) + int(l[35:37]) / 60 + float(l[38:44]) / 3600)
    dec = (-1 if l[44] == '-' else 1) * (int(l[45:47]) + int(l[48:50]) / 60 + float(l[51:56]) / 3600)
    lines.append((t, ra, dec, l[5:12].strip()))
by_time, tracks, per_day = defaultdict(list), defaultdict(list), Counter(name(q[0]) for q in lines)
for q in lines: by_time[round(q[0] * 8640)].append(q); tracks[q[3]].append(q)
dots = [(d['label'], float(d['mjd_tai']) - 37 / 86400, float(d['ra_deg']), float(d['dec_deg'])) for d in csv.DictReader(open(sys.argv[2]))]


def search(dt=0, dra=0, ddec=0):
    found = defaultdict(list)
    for label, t, ra, dec in dots:
        t, ra, dec = t + dt, ra + dra, dec + ddec; k = round(t * 8640)
        near = [(3600 * hypot((q[1] - ra) * cos(radians(dec)), q[2] - dec), q[3]) for b in (k - 1, k, k + 1) for q in by_time.get(b, ()) if abs(q[0] - t) * 86400 <= 5]
        if near and min(near)[0] < 1: found[label, name(t)].append(min(near))
    return found


found, seen = search(), Counter((label, name(t)) for label, t, _, _ in dots)
with open('nights.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['asteroid', 'date_utc', 'dots_on_page', 'dots_in_file', 'track', 'middle_miss_arcsec', 'rubin_lines_in_file_that_day'])
    for (label, day), n in sorted(seen.items()):
        m = sorted(found.get((label, day), [])); w.writerow([label, day, n, len(m), ' '.join(sorted({q[1] for q in m})), f'{m[len(m) // 2][0]:.3f}' if m else '', per_day[day]])
print(sum(map(len, found.values())), 'of', len(dots), 'dots found; moved by two minutes, a day either way, 0.01 degrees four ways:',
      *(sum(map(len, search(*a).values())) for a in ((2 / 1440,), (1,), (-1,), (0, .01), (0, -.01), (0, 0, .01), (0, 0, -.01))))
for s in csv.DictReader(open(sys.argv[3])):                             # the leads have a middle place and a speed only
    for k, q in tracks.items():
        if int(q[0][0] - .5) != int(float(s['night'])) or len(q) < 3: continue     # the page names a night by its evening
        ra, dec = (sum(p[i] for p in q) / len(q) for i in (1, 2)); q = sorted(q)
        speed = hypot((q[-1][1] - q[0][1]) * cos(radians(dec)), q[-1][2] - q[0][2]) / (q[-1][0] - q[0][0])
        if hypot((ra - float(s['ra'])) * cos(radians(dec)), dec - float(s['dec'])) < .02: print(f"lead {s['']} of {name(q[0][0])}, {float(s['rate']):.3f} degrees a day: track {k}, {len(q)} dots, {speed:.3f}")
