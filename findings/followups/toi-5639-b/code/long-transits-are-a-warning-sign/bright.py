# is the star brighter than nearby single stars of its colour? with and without the dust correction of Gaia DR3 (A_G 0.145, E(BP-RP) 0.076)
import csv,numpy as np
M=np.array([[float(r['phot_g_mean_mag'])+5*np.log10(float(r['parallax'])/100),float(r['bp_rp'])] for r in csv.DictReader(open('ms.csv'))])
for nm,mg,c in(('as seen',6.647,1.393),('without dust',6.647-.145,1.393-.076)): k=(abs(M[:,1]-c)<.015)&(M[:,0]>5); d=M[k,0]; print('%s: M_G %.2f, colour %.2f; %d stars, median %.2f, share as bright or brighter %.3f'%(nm,mg,c,k.sum(),np.median(d),(d<=mg).mean()))
