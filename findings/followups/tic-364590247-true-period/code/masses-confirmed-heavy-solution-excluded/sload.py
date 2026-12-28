"""Gaia RVS visit spectra -> spec.npz"""
import glob,re,numpy as np,pandas as pd
r=pd.read_csv(glob.glob('rv_*.csv')[0]).set_index('transit_id');F,E,T,V,VE=[],[],[],[],[]
for f in glob.glob('sp/*.csv'):
    i=int(re.search(r'-(\d+)\.csv',f)[1]);d=pd.read_csv(f)
    if i not in r.index:print('no time for',i);continue
    F.append(d.flux.values);E.append(d.flux_error.values);T.append(r.obs_time_rv[i]-1802.5);V.append(r.radial_velocity[i]);VE.append(r.radial_velocity_error[i])
o=np.argsort(T);F,E,T,V,VE=[np.array(x,float)[o] for x in(F,E,T,V,VE)];lam=d.wavelength.values
P,T0=139.93723,1341.10318;ph=((T-T0)/P+.5)%1-.5
for t,p,v,e,f,g in zip(T,ph,V,VE,F,E):print('%.3f phase %+.4f  day from eclipse %+.1f v %.1f+-%.1f  S/N per pixel %.0f'%(t,p,p*P,v,e,np.nanmedian(f/g)))
np.savez('spec.npz',lam=lam,F=F,E=E,T=T,V=V,VE=VE);print(F.shape,lam[0],lam[-1],np.nanmedian(F))
