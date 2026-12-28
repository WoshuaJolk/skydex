"""Colour slope in bright and faint state"""
import pandas as pd,numpy as np
d=pd.read_csv('e_photometry.csv');z=d[d.survey=='ZTF']
def pr(b,days=3):
    r=z[z.band=='r'];o=[]
    for _,q in z[z.band==b].iterrows():
        k=r[abs(r.year-q.year)<days/365.25]
        if len(k):o.append((q.year,k.mag.mean(),q.mag,q.err))
    return np.array(o)
for b in'gi':
    p=pr(b)
    for lo,hi in((15,20),(15,17.5),(15,18),(17.5,20),(18,20)):
        k=p[(p[:,1]>lo)&(p[:,1]<hi)]
        if len(k)>4:
            B=[np.polyfit(*k[np.random.default_rng(i).integers(0,len(k),len(k))][:,1:3].T,1)[0] for i in range(500)];print(b,lo,hi,len(k),'slope %.3f +- %.3f'%(np.polyfit(k[:,1],k[:,2],1)[0],np.std(B)),'median colour %.2f'%np.median(k[:,2]-k[:,1]))
g=pd.read_csv('gaia_visits.csv')
for c in('bp','rp'):
    k=g[[ 'g_flux',c+'_flux',c+'_flux_error']].dropna();k=k[k[c+'_flux']<9e3];a=np.polyfit(k.g_flux,k[c+'_flux'],1);zp=dict(bp=25.3385,rp=24.7479)[c];print(c,'flux = %.2f G + %.0f'%tuple(a),'constant part mag %.2f'%(zp-2.5*np.log10(a[1])),'scatter %.0f'%np.std(k[c+'_flux']-np.polyval(a,k.g_flux)))
