"""Shape of the target against stars of like brightness, and how many other uncatalogued objects that bright the cutout holds."""
import sys,numpy as np,pandas as pd,look,phot
from scipy.ndimage import map_coordinates,maximum_filter,gaussian_filter
from scipy.spatial import cKDTree
k=sys.argv[1]
for p in sys.argv[2].split(','):
    e=pd.read_csv(f'tables/exps_{k}.csv'); e['p']=e.series+e.platenum.astype(str).str.zfill(5); e=e.set_index('p'); have={n.split('_')[0]:n for n in look.names(k)}
    o=phot.run(k,look.load(k,have[p]),phot.yrof(p,e)[0],full=True); z,F,X,Y,B=[o[q] for q in('z','F','X','Y','B')]
    def mom(x,y):
        px,py,_=phot.cen(gaussian_filter(z,2),x,y,4); g=np.arange(-10,11); U,V=np.meshgrid(g,g); a=map_coordinates(z,[py+V,px+U],order=1); a=a-np.median(a[np.hypot(U,V)>9]); w=np.exp(-(U**2+V**2)/2/16.); q=a*w; s=q.sum()
        xx,yy,xy=(q*U*U).sum()/s,(q*V*V).sum()/s,(q*U*V).sum()/s; c=1/16.
        M=np.linalg.inv(np.linalg.inv([[xx,xy],[xy,yy]])-np.eye(2)*c) if s>0 else np.full((2,2),np.nan); ev,V2=np.linalg.eigh(M) if np.isfinite(M).all() else (np.full(2,np.nan),np.zeros((2,2)))
        return np.sqrt(abs(ev[1]))*1.44*2.35,np.sqrt(abs(ev[0]))*1.44*2.35,a[9:12,9:12].mean()
    t=mom(o['TX'],o['TY']); T=cKDTree(np.c_[X[B<17.5],Y[B<17.5]]); b=o.get('Beq') or 99
    lk=[i for i in np.where((abs(B-b)<.5)&(X>30)&(X<805)&(Y>30)&(Y<805))[0] if T.query((X[i],Y[i]),2)[0][1]>12]; S=np.array([mom(X[i],Y[i]) for i in lk])
    print(k,p,f'Beq={b:.2f} target fwhm {t[0]:.1f}x{t[1]:.1f} peak density {t[2]:.0f}; {len(S)} like stars {np.nanmedian(S[:,0]):.1f}x{np.nanmedian(S[:,1]):.1f} (16-84% major {np.nanpercentile(S[:,0],16):.1f}-{np.nanpercentile(S[:,0],84):.1f}, minor {np.nanpercentile(S[:,1],16):.1f}-{np.nanpercentile(S[:,1],84):.1f}) peak {np.nanmedian(S[:,2]):.0f} ({np.nanpercentile(S[:,2],16):.0f}-{np.nanpercentile(S[:,2],84):.0f})')
    f0=map_coordinates(F,[[o['TY']],[o['TX']]],order=1)[0]; pk=np.argwhere((F==maximum_filter(F,9))&(F>.8*f0)); pk=pk[(pk>25).all(1)&(pk<810).all(1)]
    dm=b+1.5; T2=cKDTree(np.c_[X[B<dm],Y[B<dm]]); dd=T2.query(pk[:,::-1])[0]; un=pk[dd>6]; un=un[np.hypot(un[:,1]-o['TX'],un[:,0]-o['TY'])>6]
    area=(785*1.44/60)**2; n=len(un); print(f'   peaks >=0.8x target: {len(pk)}, without a star B<{dm:.1f} within 8.6": {n} in {area:.0f} sq arcmin -> chance within 3" = {max(n,1)*np.pi*9/3600/area:.1e}', [(round(float((c[1]-o["TX"])*-1.44)),round(float((c[0]-o["TY"])*1.44))) for c in un[:8]])
