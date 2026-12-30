"""Is the star brighter than single stars of its colour?"""
import csv,numpy as np
f=lambda r,k:float(r[k] or 'nan');R=list(csv.DictReader(open('nearby.csv')));A=np.array([[f(r,'bp_rp'),f(r,'phot_g_mean_mag')+5*np.log10(f(r,'parallax')/100),f(r,'ruwe')] for r in R]);m=(abs(A[:,0]-3.016)<.05)&(A[:,2]<1.4);x=A[m,1]
print('nearby dwarfs of the same colour:',m.sum(),'M_G median %.2f, 68%% %.2f to %.2f; LP 797-73 11.80, brighter than it: %.0f%%'%(np.median(x),*np.percentile(x,[16,84]),100*np.mean(x<11.80)))
