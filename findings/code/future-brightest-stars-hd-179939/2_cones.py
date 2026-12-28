# Gaia DR4 rows for every Hipparcos star that might get brighter than magnitude 1.5, looked up by position
from lib import *; import archive,os
h=rd('hip',['HIP','Vmag','B-V']).merge(rd('hip2',['HIP','RArad','DErad','Plx','e_Plx','pmRA','e_pmRA','pmDE','e_pmDE']),on='HIP').merge(rd('xhip',['HIP','RV','e_RV'])[['HIP','RV','e_RV']],on='HIP',how='left')
P=np.maximum(h.Plx-h.e_Plx,.5); pm2=np.maximum(np.hypot(h.pmRA,h.pmDE)-2*np.hypot(h.e_pmRA,h.e_pmDE),.0)**2; vt2=22.472*pm2/np.maximum(h.Plx+h.e_Plx,.5)**2
rv=(h.RV.abs()+2*h.e_RV.fillna(5)).fillna(40); pk=h.Vmag-2.5*np.log10(1+rv**2/np.maximum(vt2,.01)); t=977.8/np.maximum(h.Plx,.5)*rv/(rv**2+vt2)
s=h[(pk<1.)&(t<9)&(h.Plx>0)].copy(); s['norv']=s.RV.isna(); print('Hipparcos stars to look up',len(s),'without any speed',s.norv.sum())
T=2017.5-1991.25; s['r4']=s.RArad+s.pmRA*T/3.6e6/np.cos(np.radians(s.DErad)); s['d4']=s.DErad+s.pmDE*T/3.6e6; s.to_csv('hipcand.csv',index=False); K=60
S="source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,radial_velocity,radial_velocity_error,rv_nb_transits,rv_expected_sig_to_noise,ruwe,phot_g_mean_mag,bp_rp"
Q={f'raw/c{i:04d}':f"SELECT {S} FROM gaiadr4.gaia_source WHERE phot_g_mean_mag<12 AND ("+" OR ".join(f"1=CONTAINS(POINT(ra,dec),CIRCLE({a:.6f},{b:.6f},0.0012))" for a,b in zip(s.r4[i:i+K],s.d4[i:i+K]))+")" for i in range(0,len(s),K)}; Q={k:q for k,q in Q.items() if not os.path.exists(k+'.csv')}; print(len(Q),'queries',flush=True); archive.many(Q,8)
