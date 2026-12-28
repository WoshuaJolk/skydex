"""Neighbour: one position for all images; its brightness per band from the shift of the light centre; corrected colours and depth"""
import json,numpy as np,pandas as pd
from scipy.optimize import least_squares
O=json.load(open('two.json'));rng=np.random.default_rng(2)
# 1. position from the images: star + neighbour at distance X (east negative); use fitted values of the r and i images, weights from chi2 is replaced by scatter between images
k=[o for o in O if o['filt'] in('r_SDSS','i_SDSS')];X=np.array([o['two']['east'] for o in k]);Y=np.array([o['two']['north'] for o in k]);print('neighbour in',len(k),'r and i images: east',X.round(2),'north',Y.round(2),'mean %.2f +- %.2f, %.2f +- %.2f'%(X.mean(),X.std(ddof=1)/len(k)**.5,Y.mean(),Y.std(ddof=1)/len(k)**.5))
for o in k:print('  ',o['filt'],int(o['mjd']),'chi2 one-two %.0f'%(o['one']['chi2']-o['two']['chi2']),'field stars of G>15.5, median drop %.0f'%np.median([c[1] for c in o['ctl'] if c[0]>15.5]))
# 2. PS1 centre shift: x = x0 + X * Fn/F  -> X*Fn per band
p=pd.read_csv('det.csv');p=p[(p.psfFlux>0)&(p.psfQfPerfect>.9)];p['f']=p.filterID.map({1:'g',2:'r',3:'i',4:'z',5:'y'});p['mag']=8.9-2.5*np.log10(p.psfFlux);p['x']=(p.ra-281.2247226)*np.cos(np.radians(8.538))*3600;p['y']=(p.dec+8.5381123)*3600;p=p[np.hypot(p.x,p.y)<1]
print('PS1: shift west (arcsec), bright and faint half of each band, and neighbour brightness if %.2f arcsec away'%-X.mean());mn={}
for b in'grizy':
    q=p[p.f==b];u=1/q.psfFlux.values
    def_=lambda j:np.polyfit(u[j],q.x.values[j],1);a=def_(np.arange(len(q)));B=[]
    for _ in range(1000):
        j=rng.integers(0,len(q),len(q))
        if np.ptp(u[j])>0:B.append(def_(j)[0])
    f=q.mag>q.mag.median();mag=lambda s:8.9-2.5*np.log10(np.clip(-s/-X.mean(),1e-9,None));mn[b]=mag(a[0]);lo,hi=mag(np.percentile(B,[2.5,97.5]));print('  %s n %d  bright %.3f  faint %.3f | north bright %.3f faint %.3f | correlation %.2f | neighbour %.2f (%.2f to %.2f)'%(b,len(q),q.x[~f].median(),q.x[f].median(),q.y[~f].median(),q.y[f].median(),np.corrcoef(u,q.x)[0,1],mn[b],lo,hi))
# 3. from the VPHAS+ images in June 2018, same position fixed: share of light = shift / X
for o in O:
    if o['mjd']>58000:s=o['one']['east']/X.mean();print('  June 2018',o['filt'],'shift %.3f -> neighbour share %.2f'%(o['one']['east'],s))
# 4. correct ZTF
d=pd.read_csv('e_photometry.csv');z=d[d.survey=='ZTF']
def corr(m,b,dn=0):f=10**(-.4*m)-10**(-.4*(mn[b]+dn));return np.where(f>0,-2.5*np.log10(np.clip(f,1e-30,None)),np.nan)
R=z[z.band=='r'];print('r range: as measured %.2f to %.2f; faint level 2018-19 (median) %.2f -> star alone %.2f (neighbour +-0.3 mag: %.2f to %.2f)'%(R.mag.min(),R.mag.max(),R.mag[R.year<2020].median(),corr(R.mag[R.year<2020].median(),'r'),corr(R.mag[R.year<2020].median(),'r',.3),corr(R.mag[R.year<2020].median(),'r',-.3)))
print('bright %.2f -> %.2f'%(R.mag.min(),corr(R.mag.min(),'r')))
for b in'gi':
    o=[]
    for _,q in z[z.band==b].iterrows():
        k=R[abs(R.year-q.year)<3/365.25]
        if len(k):o.append((k.mag.mean(),q.mag,int(q.year*2)))
    o=np.array(o);P=lambda a,w:np.polyfit(a,w,1)[0]
    def sl(o,dg,dr,on=1):
        r,m=(corr(o[:,0],'r',dr),corr(o[:,1],b,dg)) if on else (o[:,0],o[:,1]);k=np.isfinite(r)&np.isfinite(m);return P(r[k],m[k])
    u=np.unique(o[:,2]);B=[[sl(q,rng.normal(0,.25),rng.normal(0,.25)),sl(q,0,0,0)] for q in(np.concatenate([o[o[:,2]==v] for v in rng.choice(u,len(u))]) for _ in range(500))];print('slope d%s/dr: measured %.3f +- %.3f, neighbour removed %.3f +- %.3f'%(b,sl(o,0,0,0),np.std(B,0)[1],sl(o,0,0),np.std(B,0)[0]))
# 5. H-alpha / r, June 2018, against field stars
