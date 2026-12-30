# fake planets with a known period in the same light curves (true transits masked, planted a third of an orbit later, with the depth found in QLP): how often does an alias win?
from alias2 import *; import alias2
def job4(a):
    c,sd=a; rng=np.random.default_rng(sd); P,t0,dur,t,y,e,s=clean(c); w=1/e**2; d,er,m=depth(t,y,w,P,t0,dur); k=abs((t-t0+P/2)%P-P/2)>dur/2+.03; t,y,e,s=t[k],y[k].copy(),e[k],s[k]; q=t0+P*rng.uniform(.25,.75); y[abs((t-q+P/2)%P-P/2)<dur/2]-=max(-d,0)
    f=dict(c); f['transit_bjd_tdb']=str(q); return alias(f,lambda c_,du:(t,y,e,s))[6]
if __name__=='__main__':
    with ProcessPoolExecutor(7) as ex: G=np.array(list(ex.map(job4,[(c,1) for c in A],chunksize=2)))
    R=np.array([float(r['dchi2']) for r in csv.DictReader(open('alias2.csv'))]); f=lambda g:'alias wins %d, by more than 5: %d; gain below 9: %d of %d'%((g<0).sum(),(g<-5).sum(),(g<9).sum(),len(g)); print('planted, true period known:',f(G)); print('validated planets:',f(R))
