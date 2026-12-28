"""V2173 Cyg: does the Gaia light centre move with the brightness of the pair? (hidden steady neighbour)"""
import csv,sys,numpy as np,pandas as pd,orbit
csv.field_size_limit(10**9);_a=orbit._arr;B=orbit.base
def passes(path):
    o=[]
    for r in csv.DictReader(open(path)):
        if r['blended'].strip().lower()=='true' or not r['g_mag'].strip():continue
        y,s=_a(r['centroid_pos_al'])[1:10],_a(r['centroid_pos_error_al'])[1:10];t,psi=_a(r['obs_time_tcb'])[1:10],_a(r['scan_pos_angle'])[1:10]
        u=np.array([x.strip().lower().startswith('t') for x in r['used_by_agis_al'].strip('()').split(',')])[1:10]
        ok=np.isfinite(y)&np.isfinite(s)&(s>0)&u
        if ok.sum()<4:continue
        ok&=abs(y-np.median(y[ok]))<5*max(1.4826*np.median(abs(y[ok]-np.median(y[ok]))),.05)
        w=1/s[ok]**2;m=(w*y[ok]).sum()/w.sum();p=np.radians(psi[ok])
        o.append((2010+(np.sum(w*t[ok])/w.sum()+float(r['obs_time_bary_corr']))/86400e9/365.25,m,max(w.sum()**-.5,y[ok].std(ddof=1)/ok.sum()**.5),np.arctan2(np.sin(p).mean(),np.cos(p).mean()),float(r['parallax_factor_al'])))
    a=np.array(sorted(o)).T;return dict(t=a[0]-2017.5,y=a[1],s=a[2],psi=a[3],f=a[4])
def bt(g):return (g['t']+7.5)*365.25+2455197.5-2457000
def match(g,tp,F):
    tg=bt(g);j=np.array([abs(tp-x).argmin() for x in tg]);ok=(abs(tp[j]-tg)<.02)&np.isfinite(F[j]);g={k:v[ok] for k,v in g.items()};g['F']=F[j][ok];return g
def fit(A,g,ex):
    w=1/np.hypot(g['s'],ex);p,c=orbit.lsq(A,g['y'],w);return p,c,np.sqrt(np.diag(np.linalg.inv((A*w[:,None]).T@(A*w[:,None])))*c/(len(w)-A.shape[1])),(g['y']-A@p)
def target():
    g=passes('EA.dat');p=pd.read_csv('par/gaia.csv');return match(g,p.time.values-17000,10**(-.4*(p.g_mag.values-6.567)))
if __name__=='__main__':
    g=target();t=g['t'];S,C=np.sin(g['psi']),np.cos(g['psi']);u=1/g['F']-1;print(len(t),'passes; F',g['F'].min().round(3),g['F'].max().round(3),'err',np.median(g['s']).round(3))
    P=.6313364;ph=2*np.pi*((bt(g)+17000-20381.694)/P);o=lambda k:np.c_[S*np.cos(k*ph),C*np.cos(k*ph),S*np.sin(k*ph),C*np.sin(k*ph)]
    for nm,A in(('5 par',B(g,1)),('jerk',B(g,3)),('5+vim',np.c_[B(g,1),S*u,C*u]),('jerk+vim',np.c_[B(g,3),S*u,C*u]),('jerk+vim moving',np.c_[B(g,3),S*u,C*u,S*u*t,C*u*t]),('jerk+orb phase',np.c_[B(g,3),o(1)]),('jerk+half phase',np.c_[B(g,3),o(2)]),('jerk+vim+orb',np.c_[B(g,3),S*u,C*u,o(1)])):
        p,c,e,r=fit(A,g,.1);print('%-17s %d chi2 %.0f rms %.3f plx %.2f+-%.2f'%(nm,A.shape[1],c,r.std(),p[2],e[2]),'|',p[5:].round(2),'+-',e[5:].round(2))
    R=np.random.default_rng(1);A0=B(g,3);print('shuffled best',min(fit(np.c_[A0,S*v,C*v],g,.1)[1] for v in(R.permutation(u) for _ in range(500))))
    pd.DataFrame(dict(yr=t+2017.5,F=g['F'],psi=np.degrees(g['psi']),r=fit(A0,g,.1)[3],s=g['s'])).to_csv('res.csv',index=False)
