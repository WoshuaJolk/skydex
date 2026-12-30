"""Loads the supernova model spectra (Vincenzi 2019 with host dust removed, Hsiao, Nugent) through sncosmo and writes one file per model: phase (days from the peak), wavelength (nm), flux per wavelength."""
import sncosmo,numpy as np,time,os,warnings; warnings.filterwarnings('ignore')
from sncosmo.models import _SOURCES
H=os.path.dirname(os.path.abspath(__file__)); sncosmo.conf.data_dir=H+'/tmpl/raw'; os.makedirs(H+'/tmpl/raw',exist_ok=True)
want=[(m['name'],m['version'],m['type']) for m in _SOURCES.get_loaders_metadata() if (m['name'].startswith('v19-') and m['name'].endswith('-corr')) or m['name'] in('nugent-sn91t','nugent-sn91bg','nugent-sn2n','nugent-sn2l','nugent-sn2p','nugent-sn1a') or (m['name']=='hsiao' and m['version']=='3.0')]
print(len(want))
for n,v,t in want:
    o=f'{H}/tmpl/{n}.npz'
    if os.path.exists(o): continue
    s=sncosmo.get_source(n,version=v); ph=s._phase; w=np.arange(3000.,11001.,20.); w=w[(w>=s.minwave())&(w<=s.maxwave())]; p=np.arange(np.ceil(s.minphase()),min(s.maxphase(),400)+1,2.)
    f=s.flux(p,w); pk=s.peakphase('bessellv'); np.savez_compressed(o,phase=p-pk,wave=w/10,flux=f,type=t,name=n); print(n,t,f.shape,'peak V at',round(pk,1),'phases',p[0]-pk,p[-1]-pk,'wave',w[0],w[-1],flush=True); time.sleep(3)
