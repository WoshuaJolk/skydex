from load import *
g=gaia();print('Gaia error of G: median %.4f; visits with error over 0.03:'%g.eg.median());print(g[g.eg>.03][['mjd','g','eg','bp','rp']].round(3).to_string())
print('eclipse');q=abs(g.mjd-57232.8)<1;print(g[q][['mjd','g','bp','ebp','rp','erp']].round(3).to_string());print('scatter outside',g[~q][['g','bp','rp']].apply(lambda x:1.48*np.nanmedian(abs(x-np.nanmedian(x)))).round(3).to_dict())
n=nights();print('ATLAS nights',len(n),n.F.value_counts().to_dict())
for F in'oc':
    x=n[n.F==F];print(F,'night scatter (light) %.3f; nights below 0.80:'%(1.48*np.median(abs(x.l-1))));y=x[x.l<.8].copy();y['ph']=ph(y.t);print(y.round(3).to_string())
a=atlas();print(a[(a.MJD>61375)&(a.MJD<61387)][['MJD','F','uJy','duJy','chi/N','mag5sig','l']].round(3).to_string())
raw=pd.read_csv('atlas_forced.csv');print('all exposures Dec 2026');print(raw[(raw.MJD>61376)&(raw.MJD<61385)].to_string())
for nm,p0 in(('2026-12-06',ph(61380.2)),):
    print('phase',p0)
    for k in range(-9,1):
        t=61380.2+k*P;o=[]
        for s,d,tc,mc in(('G',g,'mjd','g'),('ZTF',ztf(),'mjd','dm'),('PS1',ps1(),'obsTime','dm')):
            w=d[abs(d[tc]-t)<4];o+=[(s,round(x-t,2),round(y,2)) for x,y in zip(w[tc],w[mc])]
        w=n[abs(n.t-t)<4];o+=[('A'+f,round(x-t,2),round(-2.5*np.log10(max(l,.05)),2)) for x,f,l in zip(w.t,w.F,w.l)];print(k,round(t,1),o)
o=(ph(n.t)+.5)%1*P-P/2;print('ATLAS nights below 0.8 light, away from the main eclipse: %d; above 1.2: %d; all: %d'%(((n.l<.8)&(abs(o)>1)).sum(),(n.l>1.2).sum(),len(n)))
