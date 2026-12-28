"""Empty places in MAXI, treated exactly like the source. usage: maxi_blanks.py OUT.csv FIT.npz TARGET.npz A.npz B.npz ...   (box photometry of maxi_tables.py; other places of the image fit)"""
import sys, numpy as np
from eclipse import *
from maxi_tables import box, chunks
L = ['method,place,inside,err,outside,err']; ref = None
for f in sys.argv[3:]:
    t, ex, S = box(f); r = ratio(t, S['4_10'][0], ex, S['4_10'][1]); ref = ref or r['out']; L.append('box,%s,%.3f,%.3f,%.3f,%.3f' % (f.split('tr_')[-1][:-4], r['in'] / ref, r['ein'] / ref, r['out'] / ref, r['eout'] / ref))
ref = None
for j in range(len(np.load(sys.argv[2])['pos'])):
    t, N, a, e, p = chunks(sys.argv[2], j); r = ratio(t, a, N, e ** 2); ref = ref or r['out']; L.append('image fit,"%+.1f %+.1f deg",%.3f,%.3f,%.3f,%.3f' % (p[0], p[1], r['in'] / ref, r['ein'] / ref, r['out'] / ref, r['eout'] / ref))
open(sys.argv[1], 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
