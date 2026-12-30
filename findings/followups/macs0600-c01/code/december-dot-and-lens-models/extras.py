"""extras.py: the cluster's small galaxies in Webb's piece of the sky around the explosion (small-galaxies.csv, measured by us in F200W and F090W), added to the rebuilt model with the paper's rule.
Kept: F090W minus F200W between 0.75 and 1.35 (the clean known member has 1.15), brighter than 24.3 in F090W, not already in the paper's printed list, not pointlike.
'near' is the galaxy 3.1 arcsec from the explosion: its color (1.55) is redder than the cluster's, so it probably lies behind the cluster; it is added only as a trial."""
import csv,numpy as np,rebuilt as r
O=[[float(v) for v in q] for q in list(csv.reader(open('small-galaxies.csv')))[1:]]
def one(x,y,m9): l=10**(-.4*(m9-20.45)); return [x,y,230*l**.488,.2*l**.406/r.KPC,62*l**.592/r.KPC]
KN=[(m['x'],m['y']) for m in r.default()[4:]]
def make(near=False,scale=1.,lo=.75,hi=1.35):
    L=[]
    for x,y,m2,m9,c,area,peak in O:
        if m9>24.3 or peak>15 or min(np.hypot(x-a,y-b) for a,b in KN)<1.5: continue
        nb=np.hypot(x+3.39,y+46.08)<.5
        if (nb and near) or (not nb and lo<c<hi): L.append(one(x,y,m9))
    L=np.array(L); L[:,2]*=np.sqrt(scale); return L
def bend(L,x,y):
    "round galaxies with core and cut, all in one go"
    x,y=np.asarray(x,float),np.asarray(y,float); ax=np.zeros(x.shape); ay=np.zeros(x.shape)
    if x.size>5000:   # big maps: one galaxy after the other, to save memory
        for q in L: b=_one(q,x,y); ax+=b[0]; ay+=b[1]
        return ax,ay
    X=x[...,None]-L[:,0]; Y=y[...,None]-L[:,1]; q=X*X+Y*Y+1e-10; g=r.G4*L[:,2]**2*(np.sqrt(L[:,3]**2+q)-L[:,3]-np.sqrt(L[:,4]**2+q)+L[:,4])/q; return (g*X).sum(-1),(g*Y).sum(-1)
def _one(q,x,y):
    X=x-q[0]; Y=y-q[1]; d=X*X+Y*Y+1e-10; g=r.G4*q[2]**2*(np.sqrt(q[3]**2+d)-q[3]-np.sqrt(q[4]**2+d)+q[4])/d; return g*X,g*Y
_a=r.alpha; NOW=[None]
def alpha(M,x,y):
    a=_a(M,x,y)
    if NOW[0] is None: return a
    b=bend(NOW[0],x,y); return a[0]+b[0],a[1]+b[1]
r.alpha=alpha
if __name__=='__main__':
    L=make(); print(len(L),'small galaxies added; the nearest to the explosion:'); d=np.hypot(L[:,0]-r.SN[0],L[:,1]-r.SN[1]); print(np.c_[d,L][np.argsort(d)][:10].round(2))
    m=dict(x=0,y=0,s=200.,rc=.03,rt=10.,e=0,t=0); print('same as the slow way:',_a([m],np.array([3.,8.]),np.array([1.,-5.])),bend(np.array([[0,0,200.,.03,10.]]),[3.,8.],[1.,-5.]))
