"""Mass limits of the three companions: error scale from the controls, eccentric orbits, random clocks, halves"""
from joint import *;from kep2 import basis
from multiprocessing import Pool
import json
BIAS=float(sys.argv[1]) if len(sys.argv)>1 else 0.
BEST={'405406938':('HD189733',8,.92),'55093314':('HD189733',0,.76),'339908175':('HD189733',0,.93)};INF=1.5;MJ=.00095459
def Km(m,M,P,e=0):return 212.9*m/(M+m)**(2/3)*P**(-1/3)/(1-e*e)**.5
def run(n):
    s,P,T0=TG[n];t,b,M=BEST[n];z=S(s,t,b);r=fit(z,P,T0);o=[];g=np.arange(r['gam']-40,r['gam']+40.1,1.)
    o.append('TIC %s circular K %.1f +- %.1f, with the control-based error +- %.1f'%(n,r['mu'],r['sd'],r['sd']*INF))
    u=np.flatnonzero(z.good)
    for h in(0,1):q=fit(z,P,T0,use=u[h::2],g=g);o.append('   half %d: K %.1f +- %.1f'%(h,q['mu'],q['sd']*INF))
    R=np.random.default_rng(5);A=[]
    for _ in range(300):q=fit(z,R.uniform(3,9),R.uniform(3000,3010),g=g);A.append((q['mu']/q['sd'],q['mu']))
    A=np.array(A);o.append('   300 random clocks: K/error rms %.2f, K rms %.1f km/s'%((A[:,0]**2).mean()**.5,A[:,1].std()))
    m=np.arange(0,.4005,.001);ref=r['gain'];out={}
    for lab,Es in(('circular',(0,)),('e 0-0.4 allowed',np.arange(0,.41,.1))):
        L=np.zeros(len(m));best=np.full(len(m),-9e9);c=0
        for e in Es:
            for w in(np.radians(np.arange(0,360,30)) if e else (0,)):
                a,_=z.gain(basis(z.T,T0,P,e,w),Km(m,M,P,e)+BIAS,g);l=np.exp((a-ref)/2/INF**2).sum(1);wt=1/(12 if e else 1);L+=l*wt;best=np.maximum(best,a.max(1))
        c=np.cumsum(L)/L.sum();i80=80;d=(best.max()-best)/INF**2
        o.append('   %s: mass below %.0f Jupiters (95%%), %.0f (99%%), %.0f (99.7%%); chance of 0.080 Suns or more %.2f%%; rescaled chi2 loss at 0.080: %.1f, at 0.1: %.1f; most likely %.0f MJ'%(lab,*(m[np.searchsorted(c,q)]/MJ for q in(.95,.99,.997)),100*(1-c[79]),d[80],d[100],m[L.argmax()]/MJ))
        out[lab]=(L/L.max()).tolist()
    o.append('   a 0.08-Sun star would give K %.1f km/s, 0.1 Suns %.1f'%(Km(.08,M,P),Km(.1,M,P)))
    return o,n,out['e 0-0.4 allowed']
if __name__=='__main__':
    PL={}
    with Pool(3) as p:
        for o in p.map(run,['55093314','339908175','405406938'],1):print('\n'.join(o[0]));PL[o[1]]=[[round(i*.001/MJ,1),round(v,4)] for i,v in enumerate(o[2]) if i%4==0 and i<=240]
    if not BIAS:json.dump(PL,open('plot.json','w'))
