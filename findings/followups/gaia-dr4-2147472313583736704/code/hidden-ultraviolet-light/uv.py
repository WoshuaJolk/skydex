"""How much near-ultraviolet light do giants like this one give, and how much would normal hidden stars add?"""
import numpy as np,pandas as pd
rn,rg,rc=7.24,2.5,1.3   # A(NUV), A(G), E(BP-RP) per E(B-V)
def load(f):
    d=pd.read_csv(f+'.csv');n=pd.read_csv(f+'_nuv.csv');n=n[(n.nuv>0)&(n.fov<.55)&(n.sep<4)&(n.enuv<.25)]
    n=n.sort_values('enuv').groupby('source_id').first().reset_index();return d.merge(n,on='source_id')
G=load('giants');D=load('dwarfs');G=G[G.ebv<.08];print('giants with NUV',len(G),'dwarfs',len(D),'median errors',G.enuv.median(),D.enuv.median())
# giants: NUV - G against colour and metals
E=.0377;T=dict(col=1.327-rc*E,mh=.25,c=21.089-rn*E-(11.901-rg*E))
x=G.bp_rp-rc*G.ebv;y=G.nuv-rn*G.ebv-(G.gm-rg*G.ebv);use=(abs(x-T['col'])<.07).values
A=np.c_[np.ones(len(G)),x-T['col'],G.mh-T['mh']];k=use.copy()
for _ in range(6):
    p=np.linalg.lstsq(A[k],y[k],rcond=None)[0];r=y-A@p;s=1.4826*np.median(abs(r[k]-np.median(r[k])));k=use&(abs(r)<4*s)
r=r.values;print('giants near the colour',use.sum(),'fit of NUV-G: %.2f + %.1f dcol %+.2f dmh, scatter %.2f'%(*p,s),'| target %.2f, expected for its colour and metals %.2f, target minus expected %.2f'%(T['c'],p[0],T['c']-p[0]),'| 5, 16, 50, 84, 95%% of residuals: %s'%np.percentile(r[use],[5,16,50,84,95]).round(2))
# dwarfs: absolute NUV against mass and metals
m=D.nuv+5*np.log10(D.parallax/100);ok=(D.mass.notna()).values;B=lambda M,h:np.c_[np.ones(len(M)),M-.95,(M-.95)**2,h]
a=B(D.mass.values,D.mh.values);k=ok.copy()
for _ in range(6):
    pd_=np.linalg.lstsq(a[k],m[k],rcond=None)[0];rr=(m-a@pd_).values;sd=1.4826*np.median(abs(rr[k]));k=ok&(abs(rr)<4*sd)
print('dwarfs: M_NUV = %.2f %+.1f (M-0.95) %+.1f (M-0.95)^2 %+.2f [M/H], scatter %.2f'%(*pd_,sd),'n',k.sum(),'mass range',D.mass.min(),D.mass.max())
dm=5*np.log10(1000/(.5426+.0541))-5;tot=21.089-rn*E-dm;tot2=20.736-rn*E-dm;print('target absolute NUV: deep image %.2f, short image %.2f (Sun 10.16 in the tables of Willmer 2018)'%(tot,tot2))
f=lambda M,h:10**(-.4*(B(np.atleast_1d(M).astype(float),np.full(np.size(M),h))@pd_))
g=np.random.default_rng(1);res=g.choice(r[use],200000);giant=10**(-.4*(p[0]+res+(11.901-rg*E)-dm))
for h in(.25,0.,-.3):
    print('[M/H] %.2f'%h)
    for nm,L in(('one normal star',[(M,) for M in(.8,.9,1.,1.05,1.1)]),('two equal stars',[(M,M) for M in(.8,.866,.9,.95,.975,1.,1.05,1.1)])):
        for c in L:
            q=sum(f(M,h)[0]*10**(-.4*sd*g.normal(size=200000)) for M in c);w=(q)/10**(-.4*tot);mag=-2.5*np.log10(q+giant);obs=tot+.12*0
            t=mag+.12*g.normal(size=len(mag));print('   %s total %.2f: share of all measured light %.2f; chance that giant + stars are as faint as measured %.3f'%(nm,sum(c),np.median(w),(t>=tot).mean()))
