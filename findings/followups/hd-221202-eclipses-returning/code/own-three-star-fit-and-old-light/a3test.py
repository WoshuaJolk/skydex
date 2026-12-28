"""Old light: ASAS-3 single images 2001-2009 against the fitted system, with moved-clock controls."""
import json;from var import *;import sys
from a3 import a3
V=json.load(open('var.json'));q=np.array(next(x for n,c,x in V if n=='best, restart'))
gt=np.arange(-8200,-4200,.02)
def light(t,q,tilt=True):
    if tilt:T=traj(par(q),t,h);x=np.hypot(T[:,0],T[:,1]);s=T[:,2]
    else:   # rival: the same clock, but always the full depth of 2020
        T=traj(par(q),t,h);v=np.array([1.]);p=2*np.pi;tc,b,f=CC;j=np.clip(np.searchsorted(tc,t),1,len(tc)-1);j=np.where(abs(tc[j]-t)<abs(tc[j-1]-t),j,j-1);x=np.hypot((t-tc[j])*VV/RS,.2/RS);s=np.where(f[j],-1.,1.)
    z=np.zeros((len(t),7));z[:,0]=x;z[:,2]=s;return 1-q[16]*(1-flux(z,q[14],q[14]*q[15],q[17]*q[15]**2,0.,(.40,.20)))
CC=ecl(par(q),-9000,-4000,h);T=traj(par(q),CC[0][:50],h);VV=np.hypot(T[:,3],T[:,4]).mean()*RS
a=a3('asas3.txt')
def run(ap,gr):
    d=a[a.g.isin(list(gr))&(a[ap]<20)&(a.ds!=1)].copy();d['r']=d[ap]-d.groupby('ds')[ap].transform('median')
    s=1.4826*d.r.abs().median();d=d[d.r.abs()<.12];t=d.mjd.values+2400000.5-T0;r=d.r.values;k=d.ds.values
    def fit(m):   # size of the model's dips in the data; offset per data set
        A=np.array([m]+[(k==u)*1. for u in np.unique(k)]).T;w=np.ones(len(r))
        for _ in range(15):
            b=np.linalg.lstsq(A*w[:,None]**.5,r*w**.5,rcond=None)[0];z=r-A@b;w=1/(1+(z/(2*s))**2)
        C=np.linalg.inv(A.T@(A*w[:,None]));e=1.4826*np.median(abs(z))*C[0,0]**.5;return b[0],e,np.log1p((z/(2*s))**2).sum()*4
    return d,t,r,s,fit
if __name__=='__main__':
    g=np.random.default_rng(3);sh=g.uniform(.25,5.4,300)
    for ap,gr in(('m2','AB'),('m1','AB'),('m3','AB'),('m2','A')):
        d,t,r,s,fit=run(ap,gr);M=-2.5*np.log10(light(t,q));F=-2.5*np.log10(light(t,q,False));L0=fit(M*0+g.normal(size=len(M))*1e-9)[2]
        b,e,L=fit(M);bf,ef,Lf=fit(F);S=np.array([fit(-2.5*np.log10(light(t+x,q)))[:3] for x in sh]);n=(M>.02).sum()
        yy=yr(t);dim=(F>.02)&(M<.02);y0=r[dim];print(f'{ap} {gr} n={len(t)} scatter {s:.4f} images in forecast dips>2%: {n}; size {b:.2f}+-{e:.2f}, gain {L0-L:.1f}; constant-depth rival size {bf:.2f}+-{ef:.2f} gain {L0-Lf:.1f}; moved clocks size sd {S[:,0].std():.2f}, best gain {(L0-S[:,2]).max():.1f}; {dim.sum()} images where only the rival dips: mean {100*np.median(r[dim]):.2f}% vs rival {100*F[dim].mean():.1f}%',flush=True)
