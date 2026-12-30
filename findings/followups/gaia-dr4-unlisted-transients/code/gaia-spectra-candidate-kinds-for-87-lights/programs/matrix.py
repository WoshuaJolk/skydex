"""One matrix from physical light to Gaia's coefficients: column k = coefficients of a flat box 5 nm wide (energy flux per nm) at wavelength W[k]. GaiaXPy's simulator is linear apart from a small brightness correction, which is switched off by asking for boxes of the same size and checked against a smooth spectrum."""
import numpy as np,pandas as pd,os
import gaiaxpy.simulator.simulator as sim
sim.anti_correct_data=lambda d,*a,**k:d   # the brightness correction belongs to the published mean spectra, not to single passes
simulate=sim.simulate
S=np.arange(320.,1100.1,1.); W=np.arange(325.,1100.,5.); A=1e-17
F=[A*np.interp(S,[w-5,w,w+5],[0,1,0]) for w in W]   # triangles: any spectrum given every 5 nm is their sum
smooth=np.interp(S,W,A*(W/600.)**-2*(1+.3*np.sin(W/40.)),0,0)
df=pd.DataFrame(dict(source_id=np.arange(1,len(F)+2),flux=F+[smooth]))
o,_=simulate(df,S,save_file=False,disable_info=True)
B=np.array(o['bp_coefficients'].tolist()); R=np.array(o['rp_coefficients'].tolist()); print(B.shape,R.shape)
v=np.interp(W,S,smooth)/A
for n,m in(('bp',B),('rp',R)):
    p=v@m[:-1]; t=m[-1]; print(n,'smooth spectrum, sum of triangles against direct: largest difference / largest coefficient',np.abs(p-t).max()/np.abs(t).max())
np.savez('matrix.npz',W=W,B=B[:-1].T/A,R=R[:-1].T/A)
