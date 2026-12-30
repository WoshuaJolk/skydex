# images_part*.npy -> four parts with an error per quarter (from point-to-point changes)
import glob,numpy as np
R=sorted([r for f in glob.glob('images_part*.npy') for r in np.load(f,allow_pickle=True)],key=lambda r:r['Q']); t,y=(np.concatenate([r[k] for r in R]) for k in ('t','lc')); q=np.concatenate([np.full(len(r['t']),r['Q']) for r in R]); n=0
for k,(a,b) in enumerate(((1,5),(6,9),(10,13),(14,17)),1):
    with open('light_curve_%d.csv'%k,'w',newline='') as f:
        f.write('bjd_tdb_minus_2454833,relative_flux,error,quarter\n')
        for Q in range(a,b+1):
            i=q==Q; d=np.diff(y[i]); s=1.4826*np.median(np.abs(d-np.median(d)))/2**.5; r=np.array([np.median(y[i][max(0,j-24):j+25]) for j in range(i.sum())]); g=np.abs(y[i]-r)<8*s; n+=(~g).sum()
            for u,v in zip(t[i][g],y[i][g]): f.write('%.5f,%.6f,%.6f,%d\n'%(u,v,s,Q))
print(len(t),'points,',n,'outliers left out')
