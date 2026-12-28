"""Infrared against visible fades, and the present state (ASAS-SN)"""
import pandas as pd,numpy as np,warnings,json;warnings.filterwarnings('ignore')
from astropy.io import ascii
from astropy.time import Time
from slope import rd,tls,boot
def wise(n):
    t=ascii.read(f'ep/{n}.neo',format='ipac');T=np.array(t['mjd'],float);f=lambda k:np.ma.filled(np.ma.asarray(t[k],float),np.nan);k=np.round(T/20);o=[]
    for q in np.unique(k):
        j=k==q
        if j.sum()>4:o.append((T[j].mean(),*[z for b in('w1mpro','w2mpro') for z in(np.nanmedian(f(b)[j]),1.25*1.48*np.nanmedian(abs(f(b)[j]-np.nanmedian(f(b)[j])))/j.sum()**.5)]))
    return np.array(o)
def asas(s):
    a=pd.read_csv(f'asn_{s}.csv');a=a[(a.quality==0)&(a.detected==1)].copy();a['t']=a.bjd-2400000.5;return a
def line(x,y):
    q=np.isfinite(x)&np.isfinite(y);x,y=x[q],y[q];A=np.c_[x-x.mean(),np.ones(len(x))];c,_,_,_=np.linalg.lstsq(A,y,rcond=None);r=y-A@c;return c[0],r.std()*np.sqrt(len(x)/(len(x)-2))/np.sqrt(((x-x.mean())**2).sum()),len(x),r.std()
N={'J1814':'4497703053893461120','g19fru':'5876060893578968576','J0103':'371336584580064256'}
if __name__=='__main__':
    P={}
    for n,s in N.items():
        d=rd(s);a=asas(s);w=wise(n);print('==',n)
        cut={'J1814':57900,'g19fru':58330,'J0103':0}[n];z=d[d.t>cut];print('fade only (after MJD %d): BP/RP %.2f +- %.2f, G/RP %.2f, visits %d'%(cut,tls(z.rp.values,z.bp.values)[0],boot(z.rp.values,z.bp.values),tls(z.rp.values,z.g.values)[0],len(z)))
        b0=np.nanpercentile(d.g,10);j=d.g<b0+.05;print('brightest: G %.2f BP %.2f RP %.2f; faintest: G %+.2f BP %+.2f RP %+.2f'%(d.g[j].median(),d.bp[j].median(),d.rp[j].median(),*[d[c].iloc[d.g.argmax()]-d[c][j].median() for c in('g','bp','rp')]))
        P[n]=[[round(float(x-d.rp[j].median()),3),round(float(y-d.bp[j].median()),3)] for x,y in zip(d.rp,d.bp)]
        at=lambda T,b,h:np.array([np.median(a.mag[(a.band==b)&(abs(a.t-c)<h)]) if ((a.band==b)&(abs(a.t-c)<h)).sum()>2 else np.nan for c in T])
        V=at(d.t.values,'V',5);print('ASAS-SN V against Gaia G: slope %.2f +- %.2f (n %d)'%line(d.g.values,V)[:3])
        for b in('V','g'):
            m=at(w[:,0],b,15)
            for k,c in((1,'W1'),(3,'W2')):
                if np.isfinite(m).sum()>4:print('  %s against %s: slope %.3f +- %.3f, visits %d, scatter %.3f'%(c,b,*line(m,w[:,k])))
        g=a[a.band=='g'];k=np.round(g.t/20);q=g.groupby(k).agg(t=('t','mean'),m=('mag','median'),n=('mag','size'));q=q[q.n>5]
        f=q.loc[q.m.idxmax()];h=q.iloc[-1];print('g: faintest %.2f on %s; brightest %.2f on %s; last %.2f on %s'%(f.m,Time(f.t,format='mjd').iso[:10],q.m.min(),Time(q.t[q.m.idxmin()],format='mjd').iso[:10],h.m,Time(h.t,format='mjd').iso[:10]))
        for y in range(2018,2027):
            v=q[(q.t>58119+365.25*(y-2018))&(q.t<58119+365.25*(y-2017))];print('   %d: %.2f to %.2f'%(y,v.m.min(),v.m.max()),end=';')
        print()
    json.dump(P,open('plot.json','w'))
