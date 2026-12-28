"""Orbits from the Gaia velocities at the known dip clocks"""
import pandas as pd,numpy as np,sys
def rv(i):
    d=pd.read_csv(f'rv_{i}.csv');d['t']=d.obs_time_rv-1802.5;d['v']=d.radial_velocity;d['e']=np.maximum(d.radial_velocity_error,d.radial_velocity_mc_error.fillna(0));return d
if __name__=='__main__':
    for i in('1768638601593132032','2813440493572665088'):
        d=rv(i);print(i);print(d[['t','v','radial_velocity_error','radial_velocity_mc_error','rv_validity_flag','grvs_mag','vbroad']].round(2).to_string())
