# seven validated planets whose period differs from the one on ExoFOP: which one do the light curves show?
import csv,numpy as np
from lc import *; from load import cat
from concurrent.futures import ProcessPoolExecutor
X={r['TIC ID']+r['TOI'][-3:]:(float(r['Epoch (BJD)']),float(r['Period (days)'])) for r in csv.DictReader(open('toi.csv')) if r['Epoch (BJD)'] and r['Period (days)']}
for r in csv.DictReader(open('ctoi.csv')):
    try: X.setdefault(r['CTOI'],(float(r['Transit Epoch (BJD)']),float(r['Period (days)'])))
    except ValueError: pass
N=['TIC 141160020.01','TIC 148835042.01','TIC 15853568.01','TIC 241175657.01','TIC 331459722.01','TIC 464308305.01','TOI-7070.01']; C={c['object_name']:c for c in cat()}
def job(n):
    c=C[n]; P,t0,dur=float(c['period_days']),float(c['transit_bjd_tdb']),float(c['duration_hours'])/24; t,y,e,s=star(c['tic'],dur); w=1/e**2; o=[]
    e0,P2=X[c['tic']+n[-3:]]; o.append('%s sectors %s dur %.1f h; ExoFOP epoch %.3f'%(n,sorted(set(s.tolist())),24*dur,e0))
    for nm,p,z in(('entry',P,t0),('ExoFOP',P2,e0)):
        d,er,m=depth(t,y,w,p,z,dur); ph,D,Er=scan(t,y,w,p,dur); sc=1.4826*np.nanmedian(abs(D-np.nanmedian(D))); per=['s%d:%.0f+-%.0f'%(k,-depth(t[s==k],y[s==k],w[s==k],p,z,dur)[0],depth(t[s==k],y[s==k],w[s==k],p,z,dur)[1]) for k in sorted(set(s.tolist()))]
        o.append('  %-6s P %.5f depth %.0f, over scatter of other phases %.1f | %s'%(nm,p,-d,-d/max(sc,er),' '.join(per)))
    span=np.ptp(t); f=np.arange(1/(max(P,P2)*1.02),1/(min(P,P2)*.98),dur/6/span); r=[]
    for q in 1/f: ph,D,Er=scan(t,y,w,q,dur); z=D/Er; j=np.nanargmax(z); r.append((z[j],q,ph[j]))
    r.sort(reverse=True); k=[]
    for x in r:
        if all(abs(x[1]-v[1])/x[1]>2*dur/span for v in k): k.append(x)
        if len(k)==5: break
    o.append('  best periods within 2%%: %s'%' '.join('%.5f (%.1f)'%(x[1],x[0]) for x in k)); return '\n'.join(o)
if __name__=='__main__':
    with ProcessPoolExecutor(7) as ex: print('\n'.join(ex.map(job,N)))
