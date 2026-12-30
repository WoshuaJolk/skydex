"""Refit every orbit from detections.csv and compare with catalog.csv, then do the same for three known asteroids (controls.csv).
Needs numpy, scipy, pandas and astropy. About a minute on 6 cores: python3 refit.py"""
import os,warnings; warnings.filterwarnings('ignore'); H=os.path.dirname(os.path.abspath(__file__))
import signal,multiprocessing as mp; from orb import *
KNOWN={'2006 XO4':(.8389,.3013,8.47),'2026 DY42':(2.613,.472,24.24),'2026 DA28':(1.841,.1445,25.04)}
class Slow(Exception): pass
def bad(*a): raise Slow
def run(x):
    l,s=x; d=pd.concat([g.drop_duplicates('visit').pipe(lambda g:g.iloc[np.linspace(0,len(g)-1,min(len(g),40)).astype(int)]) for _,g in s.groupby('night')]); signal.signal(signal.SIGALRM,bad)
    F=Fit(d.mjd_tai.values,d.ra_deg.values,d.dec_deg.values,.12); best=None
    for z in (.05,.1,.25,.6):
        signal.alarm(9)
        try: r=F.fit(z)
        except (Exception,Slow): continue
        finally: signal.alarm(0)
        if best is None or r.cost<best.cost: best=r
    for _ in range(2):
        rr=F.res(best.x); n=len(d); q=np.hypot(rr[:n],rr[n:]); d=d[q<max(3.5,3*np.median(q))]; F=Fit(d.mjd_tai.values,d.ra_deg.values,d.dec_deg.values,.12); best=F.fit(np.exp(best.x[4]),best.x[5])
    e=elements(F.state(best.x)); rr=F.res(best.x); return l,e['a'],e['e'],e['i'],e['q'],np.sqrt(np.mean(rr**2))*.12
if __name__=='__main__':
    c=pd.read_csv(H+'/catalog.csv').set_index('label'); d=pd.read_csv(H+'/detections.csv'); k=pd.read_csv(H+'/controls.csv'); assert d.measurement_id.is_unique and (d.groupby('label').size()==c.dots).all()
    mp.set_start_method('fork')
    with mp.Pool(6) as p: R=p.map(run,[x for t in (d,k) for x in t.groupby('label')],chunksize=1)
    worst=0
    for l,a,e,i,q,s in R:
        if l in c.index: r=c.loc[l]; w=max(abs(a-r.a_au),abs(e-r.e),abs(q-r.perihelion_au)); worst=max(worst,w); print(f'{l}  a {a:.3f} e {e:.3f} i {i:.2f} q {q:.3f}  fit {s:.2f}"  largest difference from catalog {w:.4f}')
        else: print(f'control {l}: a {a:.3f} e {e:.3f} i {i:.2f}  NASA',KNOWN[l])
    print(len(c),'objects,',len(d),'dots, all with perihelion under 1.3 au:',all(r[4]<1.3 for r in R if r[0] in c.index),'| worst difference',round(worst,4))
