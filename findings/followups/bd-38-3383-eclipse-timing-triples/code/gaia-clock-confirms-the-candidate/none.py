"""TYC 3926-1844-1: does Gaia see any eclipse at the 1.055 d period of the claimed pair? Deepest box dip at any phase and nearby period; planted dips"""
from six_ import *
t,f,e=phot('tyc3926');P0=1.0549826;R=np.random.default_rng(1);print('n',len(t),'scatter %.2f%% , faintest pass %.2f%% below the middle'%(100*1.4826*np.median(abs(f-1)),100*(1-f.min())))
PP=P0+np.linspace(-3e-4,3e-4,25)   # Gaia's own period error allows about this range
def deep(y,w=.08):
    b=0
    for P in PP:
        ph=(t/P)%1
        for c in np.arange(0,1,.02):
            k=abs((ph-c+.5)%1-.5)<w/2
            if k.sum()>=3:
                d=(np.mean(y[~k])-np.mean(y[k]));b=max(b,d*np.sqrt(k.sum())) 
    return b
r=deep(f);sh=[deep(R.permutation(f)) for _ in range(60)];print('strongest dip signal %.4f; shuffled data: median %.4f, 95%% %.4f'%(r,np.median(sh),np.quantile(sh,.95)))
for D in(.003,.005,.01,.02):
    o=[]
    for _ in range(40):y=R.permutation(f).copy();ph=(t/P0-R.random())%1;y[ph<.08]-=D;o.append(deep(y)>np.quantile(sh,.95))
    print('planted dips of %.1f%%: found in %.0f%% of trials'%(100*D,100*np.mean(o)))
