# same profile with the noise levels free (likelihood with ln terms), run as: jit.py own|entry
import json,numpy as np, prof as F
from multiprocessing import Pool
from scipy.optimize import minimize_scalar
D={(a,b):(c,q) for a,b,c,q in json.load(open('prof2_%s.json'%F.SET))}
ev=np.array([r['err'] for r in F.R]+[float(r['err_ms']) for r in F.E]); sg0=F.d['s']
def setj(j): 
    F.e=np.hypot(ev,[j[i] for i in F.ins]); F.sg=np.hypot(sg0,j['G']); F.AG=np.vstack([F.BG/F.sg[:,None],F.hg/F.eHG[:,None]])
def m2(q): return (F.res(np.array(q))**2).sum()+2*np.log(F.e).sum()+2*np.log(F.sg).sum()
def job(a):
    P,em=a; best=None
    for k in sorted(D,key=lambda k:abs(np.log(k[0]/P)))[:9]:
        j=dict(F.J,G=.03); q=D[k][1]; last=1e9
        for it in range(6):
            setj(j); r=F.pol((P,em,[q])); q=r[4]
            for n in j:
                def f(x): z=dict(j); z[n]=x; setj(z); return m2(q)
                j[n]=float(minimize_scalar(f,bounds=(.0005,.2) if n=='G' else (.2,30),method='bounded').x)
            setj(j); c=m2(q)
            if last-c<.05: break
            last=c
        if best is None or c<best[2]: best=(P,em,c,q,j)
    return best
if __name__=='__main__':
    G=[11,12,13,14,16,18,20,25,32,42,60,100,250]
    with Pool(9) as p: o=p.map(job,[(P,em) for P in G for em in(.45,.75,.95)],chunksize=1)
    o={(b[0],b[1]):b for b in o}; m={em:min(o[P,em][2] for P in G) for em in(.45,.75,.95)}; print(F.SET,'best',m)
    for P in G: print('%4d '%P,' | '.join('%5.1f e%.2f m%5.2f'%(o[P,em][2]-m[em],o[P,em][3][1],np.exp(o[P,em][3][6])) for em in m),{k:round(v,3) for k,v in o[P,.95][4].items()})
    json.dump(list(o.values()),open('jit_%s.json'%F.SET,'w'),default=float)
