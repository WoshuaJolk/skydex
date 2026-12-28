import pandas as pd,numpy as np
P,T0=759.66,57232.77
FL={'o':10**(-.4*(16.45-23.9)),'c':10**(-.4*(17.0-23.9))}
def gaia():
    d=pd.read_csv('gaia_visits.csv')
    for b in('g','bp','rp'):
        m=np.nanmedian(d[f'{b}_flux']);d[b]=-2.5*np.log10(d[f'{b}_flux']/m);d['e'+b]=1.0857*d[f'{b}_flux_error']/d[f'{b}_flux']
    return d
def atlas():
    a=pd.read_csv('atlas_forced.csv');a=a[(a.duJy<60)&(a.mag5sig>18)].copy();a['f']=a.uJy-a.groupby('F').uJy.transform('median');a['l']=1+a.f/a.F.map(FL);a['n']=np.floor(a.MJD-.5).astype(int);return a
def nights():
    a=atlas();g=a.groupby(['n','F']);n=g.agg(t=('MJD','mean'),k=('l','size'),l=('l','median'),s=('l','std'),lo=('l','min'),hi=('l','max'),chi=('chi/N','median'),d=('duJy','median'),m5=('mag5sig','median')).reset_index();return n[n.k>=3]
def ztf():
    z=pd.read_csv('ztf.csv');z=z[(z.catflags==0)&(z.magerr<.1)];z=z[z.groupby('oid').mag.transform('size')>=20].copy();z['dm']=z.mag-z.groupby('oid').mag.transform('median');return z
def ps1():
    p=pd.read_csv('ps1_dr2.csv');p=p[(p.psfFlux>0)&(p.psfQfPerfect>.85)].copy();p['m']=-2.5*np.log10(p.psfFlux);p['dm']=p.m-p.groupby('filterID').m.transform('median');return p
ph=lambda t:((t-T0)/P)%1
