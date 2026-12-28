"""KIC 7879399: eclipse clock in every data set from one TESS light-curve shape. Delay in minutes against the entry's Kepler clock."""
import numpy as np,pandas as pd
from astropy.io import fits
P,T0=.392697,-1924.1805349998176
def tess(s):
    h=fits.open(f't/{s}.fits')[1].data;k=(h['QUALITY']==0)&np.isfinite(h['PDCSAP_FLUX'])&np.isfinite(h['TIME']);return h['TIME'][k].astype(float),h['PDCSAP_FLUX'][k].astype(float)
K=24
def H(ph,n=K):a=2*np.pi*np.outer(ph,np.arange(1,n+1));return np.c_[np.ones(len(ph)),np.cos(a),np.sin(a)]
def shape(s,oc):
    t,f=tess(s);ph=(t-oc/1440-T0)/P;f=f/np.median(f)
    for _ in range(3):
        c=np.linalg.lstsq(H(ph),f,rcond=None)[0];r=f-H(ph)@c;k=abs(r)<4*r.std();ph,f=ph[k],f[k]
    return c
kc=lambda t:.69-(t-1696)*1.05e-4   # the entry subtracts this straight line, fitted to its Kepler offsets
def fit(t,f,e,c,exp=0,D=np.arange(-20,60,.25)):   # flux = a + b*shape(phase - delay); returns best delay, error
    n=np.arange(1,K+1);sm=np.sinc(n*exp/P);cc=c.copy();cc[1:K+1]*=sm;cc[K+1:]*=sm;w=1/e;x=[]
    for d in D:
        m=H((t-d/1440-T0)/P)@cc;A=np.c_[np.ones(len(t)),m];q=np.linalg.lstsq(A*w[:,None],f*w,rcond=None)[0];x.append((((f-A@q)*w)**2).sum())
    x=np.array(x);j=x.argmin();l,h=max(0,j-3),j+4;z=np.polyfit(D[l:h]-D[j],x[l:h],2);s2=max(1,x[j]/max(1,len(t)-3));return D[j]-z[1]/2/z[0],np.sqrt(s2/z[0]),x[j],len(t)
def gaia(i):
    d=pd.read_csv(f'ep/{i}.csv');t=d.mjd.values-56999.5-19.5/86400;return d,t   # TCB -> TDB
if __name__=='__main__':
    L=pd.read_csv('lead.csv');c=shape(54,float(L.mid[L.sector==54].iloc[0]));R=[]
    for s in(14,54,82):
        t,f=tess(s);d=fit(t,f/np.median(f),np.full(len(t),.003),c,D=np.arange(0,50,.25));o=float(L.mid[L.sector==s].iloc[0]);print('TESS',s,'delay %.2f +- %.2f, entry %.2f'%(d[0],d[1],o));R.append(('TESS',2000+(t.mean()+5455)/365.25,d[0]-kc(t.mean()),max(d[1],.3)))
    k=np.loadtxt('t/kep.txt',usecols=(0,6,7),comments='#');t=k[:,0]+(2400000-2457000 if k[0,0]<1e5 else -2457000);f=k[:,1];f=f/np.median(f)
    for a in np.arange(t.min(),t.max()-50,100):
        m=(t>=a)&(t<a+100)&np.isfinite(f)
        if m.sum()<800:continue
        d=fit(t[m],f[m],np.full(m.sum(),.003),c,exp=.0204,D=np.arange(-15,15,.25));R.append(('Kepler',2000+(t[m].mean()+5455)/365.25,d[0],max(d[1],.3)))
    kk=[(r[1],r[2]) for r in R if r[0]=='Kepler'];q=np.polyfit(*np.array(kk).T,1);print('Kepler own times: straight line %.2f + %.3f/yr'%(np.polyval(q,2011.5),q[0]),'scatter %.2f'%np.std([b-np.polyval(q,a) for a,b in kk]))
    d,tg=gaia('2105626305482465280')
    for b in('g','bp','rp'):
        fl=d[f'{b}_flux'].values.astype(float);ok=np.isfinite(fl)&(fl>0);fl=fl/np.nanmedian(fl)
        for a in np.arange(2014.5,2020.1,1):
            y=2000+(tg+5455)/365.25;m=ok&(y>=a)&(y<a+1)&(fl>.4)&(fl<1.4)
            if m.sum()<8:continue
            z=fit(tg[m],fl[m],np.full(m.sum(),.01),c);print(b,'%.2f'%y[m].mean(),'delay %.1f +- %.1f  chi2 %.0f n %d'%z)
            if b=='g':R.append(('Gaia',y[m].mean(),z[0]-kc(tg[m].mean()),z[1]))
    d=pd.read_csv('ztf.csv')
    for (o,y0),g in d.assign(y=2000+(d.hjd-2451545)/365.25).assign(k=lambda x:np.floor(x.y)).groupby(['oid','k']):
        if len(g)<10:continue
        f=10**(-.4*(g.mag-g.mag.median())).values;z=fit(g.hjd.values-2457000+69.2/86400,f,np.full(len(g),.02),c);print('ZTF',o,'%.2f'%g.y.mean(),'delay %.1f +- %.1f chi2 %.0f n %d'%z)
    pd.DataFrame(R,columns='src year oc err'.split()).to_csv('oc.csv',index=False);print(pd.DataFrame(R).round(2).to_string())
