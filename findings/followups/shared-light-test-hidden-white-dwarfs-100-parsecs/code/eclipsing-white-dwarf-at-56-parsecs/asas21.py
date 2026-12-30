# ASAS-SN blue light at the predicted eclipse of each of the 21 stars
import json,re,warnings
from screen import *
warnings.filterwarnings('ignore')
L=re.findall(r'^(\d{17,19}) ',open('entry.txt').read(),re.M); R={r['s']:r for r in json.load(open('screen.json')) if 'err' not in r}
for s in L:
    if s not in R: print(s,'none'); continue
    r=orbit(s); B=prep(s,r['P']); best=max((one(B,r['P'],r['Tbehind']+x*r['P'],r['D']*.85) for x in np.arange(-.03,.031,.01)),key=lambda q:q[0]); print(s,'blind: gain %.0f next %.0f, from predicted eclipse %+.3f | within 0.03 of the predicted eclipse: gain %.0f'%(R[s]['gain'],R[s]['rest'],R[s]['off_behind'],best[0]),{b:'%.1f+-%.1f%% (%d)'%(100*v[0],100*v[1],v[2]) for b,v in best[1].items()})
