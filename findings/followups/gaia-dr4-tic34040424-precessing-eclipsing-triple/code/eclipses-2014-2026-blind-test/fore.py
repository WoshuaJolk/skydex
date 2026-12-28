"""Forecast from Gaia+TESS for each ASAS-SN and ASAS-3 image, compared with the readings."""
from fit import *;import pandas as pd,multiprocessing as mp,json
A=pd.read_csv('asassn.csv');A['t']=A.bjd-T0;A['set']='SN';A['quality']=0;B=pd.read_csv('asas3.csv').rename(columns={'hjd':'bjd'});B['t']=B.bjd-T0;B['s']=.0025+.022;B['quality']=0;B['band']='V';B['set']='A3';B['camera']='asas3'
D=pd.concat([A,B],ignore_index=True);D['yr']=yr(D.t);t=D.t.values;V=(D.band=='V').values
def mod(x):
    o=traj(x,t,.08);R=x[15];return np.where(V,-2.5*np.log10(flux(o,R,K*R,u=(.47,.23))),-2.5*np.log10(flux(o,R,K*R,u=(.60,.17))))
def ev(x):return ecl(x,-6600,5400,.08)
if __name__=='__main__':
    C=np.loadtxt('chain.txt').reshape(-1,16);X=C[np.random.default_rng(3).choice(len(C),200)];x0=np.loadtxt('best.txt')
    with mp.Pool(10) as p:M=np.array(p.map(mod,X));E=p.map(ev,X[:100])
    D['mod']=mod(x0);D['mean']=M.mean(0);D['sd']=M.std(0);D.to_pickle('D.pkl')
    q=D[(D.quality==0)];q=q[(q['mod']>.01)]
    print('ASAS-SN good',((D.quality==0)&(D.set=='SN')).sum(),'in eclipse',(q.set=='SN').sum(),'ASAS-3',(q.set=='A3').sum())
    def sc(x):
        w=1/x.s**2;S=(w*x['mod']**2).sum();a=(w*x['mod']*x.r).sum()/S;return pd.Series(dict(n=len(x),nights=x.bjd.round(0).nunique(),fore=np.average(x['mod'],weights=w),obs=np.average(x.r,weights=w),scale=a,err=S**-.5,chi2_none=(w*x.r**2).sum(),chi2=(w*(x.r-x['mod'])**2).sum(),fsd=x.sd.mean()))
    print(q.groupby(['set',q.yr.astype(int)]).apply(sc,include_groups=False).round(3).to_string());print(q.groupby('set').apply(sc,include_groups=False).round(3).to_string())
    print(q[q.set=='A3'][['bjd','yr','r','mod','mean','sd']].round(3).to_string())
    for Y in(2000.9,2003,2006,2009.9,2012,2014,2015,2016,2017,2018,2019,2020,2022,2024,2025,2026,2027,2028,2029,2030,2031):
        b=np.array([np.interp((Y-2017.5)*365.25,e[0][e[2]],e[1][e[2]]) for e in E])/C[:,15].mean();b2=np.array([np.interp((Y-2017.5)*365.25,e[0][~e[2]],e[1][~e[2]]) for e in E])/C[:,15].mean();print(Y,'primary b/R1 %.2f +- %.2f  secondary %.2f +- %.2f'%(b.mean(),b.std(),b2.mean(),b2.std()))
