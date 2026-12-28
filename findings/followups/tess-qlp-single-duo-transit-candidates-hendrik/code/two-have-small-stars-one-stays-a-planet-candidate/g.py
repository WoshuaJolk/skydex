"""Gaia visits and velocities against the clocks"""
import pandas as pd,numpy as np
C={'60649942':('1768638601593132032',2799.6257,20.37054,5.5),'91638966':('4953642797616088192',1384.7937,32.22733,4.5)}
def rd(i):
    d=pd.read_csv(f'ep/{i}.csv');d['t']=d.mjd-56999.5
    for b in('g','bp','rp'):m=d[b+'_flux'].median();d['e'+b]=d[b+'_flux_error']/m;d[b]=d[b+'_flux']/m
    return d
if __name__=='__main__':
    for k,(i,T,P,D) in C.items():
        d=rd(i);h=(d.t-T)/P;h=(h-h.round())*P*24;print(k,len(d),'scatter %.5f'%(1.48*np.median(abs(d.g-1))));d['h']=h;print(d[(abs(h)<9)|(d.g<.996)][['t','h','g','eg','bp','ebp','rp','erp','g_n_obs']].round(4).to_string())
    for k,i in(('435235950','2813440493572665088'),):
        d=rd(i);print(k,len(d),'scatter %.5f'%(1.48*np.median(abs(d.g-1))));print(d.nsmallest(12,'g')[['t','g','eg','bp','ebp','rp','erp','g_n_obs']].round(4).to_string())
    for i in('1768638601593132032','4953642797616088192','2813440493572665088'):
        r=pd.read_csv(f'rv_{i}.csv')
        if len(r):print(i,len(r),'rv scatter %.2f err %.2f'%(r.radial_velocity.std(),r.radial_velocity_error.median()))
        else:print(i,'no velocities')
