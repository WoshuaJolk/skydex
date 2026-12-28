"""Same as hpair.py, but the added faint stars are REAL red dwarfs (mean of three observed APOGEE spectra per type; no model), cooler than every pattern used in the search. Groups down to one 0.30-sun star."""
import glob
import hpair as H
from hpair import *
def real(t):
    L=[]
    for p in glob.glob(f'sp/m/{t}_*.fits'):
        h=fits.open(p);a=h[1].data.astype(float);m=h[3].data.astype(float);L.append(np.where((a>.1)&(a<1.4)&(h[2].data<.1),a,np.where(m>0,m,1.)))
    assert len(L)==3;return np.median(L,0)
T_=dict(T3500=real(3500),T3350=real(3350))
MH2={.45:6.15,.37:6.6,.30:7.1};TT2={.45:'T3500',.37:'T3350',.30:'T3350'};sh2=lambda m:10**(-.4*(MH2[m]-G))
GR2={'one 0.45':[(.45,0)],'0.45+0.45':[(.45,.45)],'three pairs of 0.37':[(.37,.37)]*3,'one 0.37':[(.37,0)],'one 0.30':[(.30,0)],'0.30+0.30':[(.30,.30)]}
if __name__=='__main__':
    H.GR=GR2;H.TT=TT2;H.sh=sh2;T0=list(T)
    st=H.Star.__init__
    def init(z,i):
        k={n:T.pop(n) for n in T_ if n in T};st(z,i);T.update(T_)
    H.Star.__init__=init
    print({m:'%.2f%%'%(100*sh2(m)) for m in MH2})
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(H.job,range(len(S)),1),[]),columns='set id grp P znear zfar'.split())
    d.to_csv(f'hreal_{ABS}.csv',index=False);c=d[d.grp=='none'];t=c[c.set=='target'].iloc[0];k=c[c.set=='control'];print('target',t.znear)
    x=d[d.grp!='none'];x=x.assign(quiet=x.znear<=t.znear,o10=x.znear>10);print('controls quiet',(k.znear<=t.znear).mean().round(3));print(x.groupby(['grp','set'])[['quiet','o10','znear']].agg('mean').round(3))
