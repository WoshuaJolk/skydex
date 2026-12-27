"""Order of the two stars in the planted-companion tests of Marquart (2026): real star images with a companion added; same archive.  -> order_planted.csv (here: planted_pairs.csv, recovered pairs only)"""
import numpy as np,glob,os
from astropy.table import Table,vstack
R=[]
for d in sorted(glob.glob('zen/x/data/epoch_image/*inject*')):
    tf=os.path.join(d,'truth.ecsv')
    if not os.path.exists(tf): print('no truth',d); continue
    T=Table.read(tf); print(os.path.basename(d),len(T),T.colnames); key=[c for c in T.colnames if c in('target','name','id','inj_id')][0]; tr={str(r[key]):r for r in T}
    for f in glob.glob(d+'/lin/*_joint.ecsv'):
        F=Table.read(f)[0]; r=tr.get(str(F['target']))
        if r is None: continue
        c={k.lower():k for k in T.colnames}; rho=float(r[c.get('rho','rho')]); pa=np.degrees(np.arctan2(float(r['dra']),float(r['ddec'])))%360; ft=float(r[c['f']])
        if not ft>0: continue
        R.append(dict(test=os.path.basename(d),target=str(F['target']),rho_true=rho,pa_true=pa,f_true=ft,rho=float(F['rho']),pa=float(F['pa'])%360,f=float(F['f']),order_chi2=float(F['chi2_opp']-F['chi2']),n_win=int(F['n_win']),d_win=float((F['chi2_single']-F['chi2'])/F['n_win'])))
T=Table(rows=R); T['off']=np.abs((T['pa']-T['pa_true']+180)%360-180); T.write('order_planted.csv',overwrite=True); print(len(T)); f=T['f_true']; print('f quantiles',np.quantile(f,[0,.25,.5,.75,1]),'rho',np.quantile(T['rho_true'],[0,.5,1]))
ok=(np.abs(T['rho']-T['rho_true'])<.3*T['rho_true'])&((T['off']<30)|(T['off']>150)); fl=ok&(T['off']>150)
for a,b in ((0,.1),(.1,.3),(.3,.58),(.58,1.01)):
    for lo,hi in ((0,25),(25,100),(100,1000),(1000,1e9)):
        m=ok&(f>=a)&(f<b)&(T['order_chi2']>=lo)&(T['order_chi2']<hi)
        if m.sum(): print('f %.2f-%.2f order chi2 %5g-%5g : %4d recovered, reversed %3d'%(a,b,lo,hi,m.sum(),(fl&m).sum()))
