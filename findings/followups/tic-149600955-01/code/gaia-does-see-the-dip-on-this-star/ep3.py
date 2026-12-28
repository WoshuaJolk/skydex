"""Gaia brightness of three stars at the moments when the dip should happen"""
import pandas as pd,numpy as np
for n,s,P,T0,dep,dur in(('TIC 149600955','4758540850179081472',10.40139,2046.3909,8.,3.4),('TIC 279215008','5497420498065431424',6.077263,2176.4540,10.6,2.3),('TIC 308544372','5275600796032214144',3.334111,1328.2474,8.,2.8)):
    d=pd.read_csv(f'ep/{s}.csv');t=(d.mjd-56999.5).values;h=((((t-T0)/P+.5)%1)-.5)*P*24;i=abs(h)<dur/2;o=abs(h)>dur
    D={b:(1-d[b+'_flux']/np.nanmedian(d[b+'_flux'][o])).values*1000 for b in('g','bp','rp')};S={b:1.48*np.nanmedian(abs(D[b][o])) for b in D}
    k=int((i&np.isfinite(D['g'])).sum());print(n,len(d),'visits; in the dip',k,'| scatter ppt',{b:round(v,1) for b,v in S.items()})
    for j in np.flatnonzero(abs(h)<dur*.75):print('   hour %+.2f G %.1f BP %.1f RP %.1f'%(h[j],D['g'][j],D['bp'][j],D['rp'][j]),d.transit_proc_flags[j])
    if k:
        m=np.nanmean(D['g'][i]);print('   faintest other visits, G ppt:',np.sort(D['g'][o])[-6:].round(1));R=np.random.default_rng(1);z=[]
        for _ in range(20000):
            hh=((((t-T0)/P+R.uniform(1.5*dur/24/P,1-1.5*dur/24/P)+.5)%1)-.5)*P*24;q=abs(hh)<dur/2
            if q.sum()>=k:z.append(np.nanmean(D['g'][q]))
        print('   random clocks with at least',k,'visits:',len(z));print('   mean G depth %.1f +- %.1f, entry %.1f; %.2f%% of random clocks do as well'%(m,S['g']/k**.5,dep,100*np.mean(np.array(z)>=m)))
