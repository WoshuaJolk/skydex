"""Do published SOAR velocities look like spectra with moonlight left in? Add back a share of the sky under the star, measure again."""
import csv,numpy as np, soarv
from soarv import Z,N,R,AIR,vb
P=np.array([float(r['published_velocity_read_from_figure']) for r in csv.DictReader(open('entry/soar_2018.csv'))]); pe=np.array([float(r['error']) for r in csv.DictReader(open('entry/soar_2018.csv'))])
sg=np.array([float(r['seeing_fwhm_arcsec']) for r in R])/2.355/.30; f0={n:Z[n+'_f'].copy() for n in N}
D={k:Z[k].copy() for k in Z.files}; soarv.Z=D; o={}
for a in(0,.1,.2,.35,.5,.75,1.,1.5):
    for n,s in zip(N,sg): D[n+'_f']=f0[n]+a*Z[n+'_s']*2*np.sqrt(np.pi)*s
    v,e,red=soarv.vel(AIR); v=v+vb; o[a]=v; d=P-v; w=1/(pe**2+e**2); m=(d*w).sum()/w.sum(); print(f'moonlight left in {a:4.2f}: published minus ours, constant {m:5.1f}, chi2 about it {((d-m)**2*w).sum():5.1f}; ',np.round(v).astype(int),flush=True)
print('published',P.round().astype(int)); np.save('moon.npy',np.array([[a,*v] for a,v in o.items()]))
