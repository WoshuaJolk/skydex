import subprocess,csv,numpy as np
q="SELECT source_id,ra,dec,phot_g_mean_mag FROM gaiadr4.gaia_source WHERE ra BETWEEN 337.0 AND 340.0 AND dec BETWEEN -33.4 AND -30.9 AND phot_g_mean_mag<12.5"
subprocess.run([__import__('sys').executable,'tap.py','near.csv',q],stdout=subprocess.DEVNULL)
R=np.array([[float(r[k]) for k in('ra','dec','phot_g_mean_mag')] for r in csv.DictReader(open('near.csv'))]); area=3*np.cos(np.radians(32.15))*2.5
print(len(R),'area %.2f'%area,'density %.1f'%(len(R)/area),'max G',R[:,2].max()); 
for x in(1,5.4): print('chance within',x,'arcsec %.1e'%(len(R)/area*np.pi*(x/3600)**2))
