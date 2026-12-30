# all public CORALIE speeds of the star (file headers), usual jumps between the three periods taken out
import csv,numpy as np
from astropy.io import fits
import glob
Z=[0.,47.5,47.3]; o=[]
for f in sorted(glob.glob('sp/ADP.2026-11*.fits')):
    H=fits.open(f)[0].header; g=lambda k:float(H['HIERARCH ESO QC '+k]); b=g('BJD'); k=int(np.digitize(b,[2454272,2456975])); o.append((b-2457000,k,g('CCF RV')*1000-Z[k],g('CCF RV ERROR')*1000,g('CCF BIS SPAN')*1000,g('CCF FWHM'),g('CCF CONTRAST'),H['SNR']))
o.sort(); csv.writer(open('cor.csv','w'),lineterminator='\n').writerows([['btjd','period','ms','err','bis','fwhm','contrast','snr']]+[['%.5f'%r[0],r[1]]+['%.3f'%x for x in r[2:]] for r in o])
a=np.array(o)
for k in range(3): m=a[:,1]==k; print(k,m.sum(),'median %.1f scatter %.1f std %.1f'%(np.median(a[m,2]),1.4826*np.median(abs(a[m,2]-np.median(a[m,2]))),a[m,2].std()),'median error %.1f'%np.median(a[m,3]))
for r in o: print('%.3f p%d %.1f +- %.1f bis %.0f fwhm %.3f snr %.0f'%(r[0],r[1],r[2],r[3],r[4],r[5],r[7]))
