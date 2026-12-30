"""Type Ia models of different width (SALT3 near-infrared, x1 = -2..2) for tmpl/."""
import sncosmo,numpy as np,os,warnings; warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__)); sncosmo.conf.data_dir=H+'/tmpl/raw'
s=sncosmo.get_source('salt3-nir'); w=np.arange(max(3000.,s.minwave()),11001.,20.); p=np.arange(-18,51,2.)
print(s.minwave(),s.maxwave(),s.minphase(),s.maxphase())
for x in(-2,-1,0,1,2):
    s.set(x0=1.,x1=float(x),c=0.); f=np.clip(s.flux(p,w),0,None); np.savez_compressed(f'{H}/tmpl/salt3-x{x:+d}.npz',phase=p,wave=w/10,flux=f,type='SN Ia',name=f'salt3-x{x:+d}'); print(x,f.shape)
