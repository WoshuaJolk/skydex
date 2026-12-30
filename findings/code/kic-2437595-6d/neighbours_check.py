"""neighbours_check.py : three faint stars that Hubble shows and Gaia does not list, each tried as the only source of the missing light (images_part*.npy from measure_images.py, noise as in place_check.py)."""
import glob,numpy as np; from measure_images import base,FL,TG
R=sorted([r for f in sorted(glob.glob('images_part*.npy')) for r in np.load(f,allow_pickle=True)],key=lambda r:r['Q']); S=[('KIC 2437595',0,0),('cluster member, 2.5 arcsec',2.23,-1.17),('Hubble star, 1.9 arcsec',-1.32,-1.40),('Hubble star, 3.7 arcsec',1.94,-3.14),('Hubble star, 4.2 arcsec',3.00,2.94),('place 0.52 E 0.22 N',.52,.22)]; a=b=0
for r in R:
    n=len(r['real']); d=np.mean([x for _,x in r['real']],0); P=np.array([(e,m) for _,e,m in S])@r['jac'].T; g=(base((r['X'][None]-P[:,:1]).ravel(),(r['Y'][None]-P[:,1:]).ravel())@r['c']*FL[TG]).reshape(len(S),-1); N=r['fake'][1]; k=np.cov(N.T); f=(len(N)-len(d)-2)/(len(N)-1); I=np.linalg.inv(.9*k+.1*np.diag(np.diag(k)))*f; a=a+g@I@d*n; b=b+np.einsum('ij,jk,ik->i',g,I,g)*n
c=np.where(a>0,a*a/b,0)
for (s,e,m),x,l in zip(S,c,a/b): print('%-28s worse than KIC 2437595 by chi2 %6.1f | loss %5.0f ppm of the light of KIC 2437595'%(s,c[0]-x,1e6*l))
