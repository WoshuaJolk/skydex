"""december.py: four pictures of the same place, laid on each other: the older dot and the explosion."""
import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as p; from scipy.ndimage import gaussian_filter
Z=np.load('dot.npz'); g=Z['g']; sn=Z['sn']; old=Z['old']; T=[('f200w_2024-01','January 2024, F200W\n(24 months before)'),('f210m_2025-11','29 November 2025, F210M\n(7 weeks before)'),('f200w_2026-01','16 January 2026, F200W\nthe explosion'),('f210m_2026-12','3 December 2026, F210M\n(46 weeks after)')]
p.rcParams.update({'font.size':10,'font.family':'Helvetica'}); f,a=p.subplots(1,4,figsize=(11,3.4))
for x,(k,t) in zip(a,T):
    z=Z[k]; X,Y=np.meshgrid(g,g); m=np.nanmedian(z[np.hypot(X,Y)>.33]); n=np.isfinite(z); s=gaussian_filter(np.where(n,z-m,0),1)/np.maximum(gaussian_filter(n.astype(float),1),.3); s[~n]=np.nan; q=5200 if '2026-01' not in k else 26000
    c=p.get_cmap('gray_r').copy(); c.set_bad('#d9dde3'); x.imshow(s,origin='lower',extent=[g[0],g[-1],g[0],g[-1]],cmap=c,vmin=-.1*q,vmax=q); x.plot(*sn,'+',ms=15,mew=1.6,c='#eb6834'); x.plot(*old,'o',ms=15,mew=1.6,mfc='none',mec='#2a78d6'); x.set_title(t,fontsize=10); x.set_xticks([]); x.set_yticks([]); x.set_xlim(.42,-.42) if False else x.set_xlim(-.42,.42); x.set_ylim(-.42,.42)
a[0].plot([-.36,-.16],[-.36,-.36],c='#1f2430',lw=2); a[0].text(-.26,-.33,'0.2 arcsec',ha='center',va='bottom',fontsize=9)
a[1].text(.40,-.40,'gray: outside\nthe picture',ha='right',va='bottom',fontsize=8,color='#4a5160')
f.text(.5,.03,'orange cross: place of the explosion      blue circle: the older dot      (north is up, west to the right; third picture 5 times less contrast)',ha='center',fontsize=9.5,color='#1f2430'); p.subplots_adjust(left=.01,right=.99,top=.84,bottom=.11,wspace=.04); f.savefig('december.png',dpi=150)
for k,_ in T: print(k,np.nanmax(Z[k]))
