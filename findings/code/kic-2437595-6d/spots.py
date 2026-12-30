"""spots.py : is any left-over spot seen at the same place in both colours and with both ways of removing the star? Reads map_*.npy (of hubble_stack.py)."""
import numpy as np
g=np.arange(-48,49)*.04; X,Y=np.meshgrid(g,g); R=np.hypot(X,Y); M={}; Q={}
for c in ('green','red'):
    for t in ('turn180','turn90'):
        A=np.load('map_%s_%s.npy'%(c,t)); Z=np.full(A.shape,np.nan); Q[c,t]=A
        for r in np.arange(.2,1.72,.04):
            k=np.abs(R-r)<.04; v=A[k]; m=np.median(v); s=1.4826*np.median(np.abs(v-m)); q=np.abs(R-r)<=.021; Z[q]=(A[q]-m)/s
        M[c,t]=Z
K=list(M); from scipy.ndimage import maximum_filter
low=np.nanmin([maximum_filter(np.nan_to_num(M[k],nan=-9),3) for k in K],0); low[(R<.2)|(R>1.7)]=-9
print('smallest of the four signals (each the best within 0.04 arcsec); the five highest places:')
for n in range(5):
    j,i=np.unravel_index(low.argmax(),low.shape); print('%+.2f E %+.2f N  smallest %.1f sigma | '%(X[j,i],Y[j,i],low[j,i])+' '.join('%s %s %.1f'%(*k,maximum_filter(np.nan_to_num(M[k],nan=-9),3)[j,i]) for k in K)); low[np.hypot(X-X[j,i],Y-Y[j,i])<.1]=-9
print('spots above 5 sigma, map by map:')
for k in K:
    Z=np.nan_to_num(M[k],nan=-9).copy()
    while Z.max()>5:
        j,i=np.unravel_index(Z.argmax(),Z.shape); o=[maximum_filter(np.nan_to_num(M[q],nan=-9),3)[j,i] for q in K]; print('%-5s %-7s %+.2f E %+.2f N (%.2f arcsec) %.1f sigma, %.1f mag fainter | in the four maps: %s'%(*k,X[j,i],Y[j,i],R[j,i],Z[j,i],1.30-2.5*np.log10(max(Q[k][j,i],1e-9)),' '.join('%.1f'%v for v in o))); Z[np.hypot(X-X[j,i],Y-Y[j,i])<.1]=-9
