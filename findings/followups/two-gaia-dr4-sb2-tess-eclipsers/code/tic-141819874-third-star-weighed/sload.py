"""Gaia RVS visit spectra and times -> spec.npz"""
import glob,re,numpy as np,pandas as pd
a=pd.read_csv(glob.glob('rv_*.csv')[0]).set_index('transit_id');b=pd.read_csv('RvsEpochParametersDouble.csv').set_index('transit_id');F,E,T,D=[],[],[],[]
for f in glob.glob('sp/*.csv'):
    i=int(re.search(r'-(\d+)\.csv',f)[1]);d=pd.read_csv(f);t=a.obs_time_rv.get(i,b.obs_time_rv.get(i));
    if t is None:print('no time',i);continue
    F.append(d.flux.values);E.append(d.flux_error.values);T.append(t-1802.5);D.append([b.radial_velocity_primary.get(i,np.nan),b.radial_velocity_primary_error.get(i,np.nan),b.radial_velocity_secondary.get(i,np.nan),b.radial_velocity_secondary_error.get(i,np.nan),b.is_reordered.get(i,False)])
o=np.argsort(T);F,E,T,D=[np.array(x,float)[o] for x in(F,E,T,D)];np.savez('spec.npz',lam=d.wavelength.values,F=F,E=E,T=T,D=D)
for t,f,e,q in zip(T,F,E,D):print('%.4f phase %.3f S/N %.0f Gaia velocities'%(t,((t-1953.23695)/4.4267628)%1,np.nanmedian(f/e)),q.round(1))
