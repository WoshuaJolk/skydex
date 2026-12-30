"""Planted copies of our star with a known second light, fitted from the passes alone. How often would the light be missed?"""
import sys
from real import *
if __name__=='__main__':
    d=getd();z=np.load('zf.npy');d['ja'],z=z[-2],z[:-2];s=float(sys.argv[1])
    with Pool(9) as p:
        r=scan(z[:7],d,z[7],z[8],45.);print('our star, passes alone, width 45: light %.3f (%.3f to %.3f)'%r[:3])
        for F in(0.,.03,.05,.08,.12):
            Q=np.array(p.map(pl,[(z,d,F,k,s) for k in range(45)],chunksize=1));print('true image width %.0f, planted light %.2f: found %.3f (%.3f to %.3f), found below .003 in %.0f%%, no light costs more than 4 in %.0f%%'%(s,F,*np.percentile(Q[:,0],[50,16,84]),100*np.mean(Q[:,0]<.003),100*np.mean(Q[:,3]>4)),flush=True)
