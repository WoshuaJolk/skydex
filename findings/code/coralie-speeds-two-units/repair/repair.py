"""Repairs CORALIE speeds of version 3.3.12 for one star.
  repair.py TABLE.json OUT.csv MOTION_EAST MOTION_NORTH
TABLE.json: the archive's answer for target/NAME/timeseries/radial-velocities. Motions: the star's real ones, thousandths of an arcsecond a year (Gaia: pmra, pmdec).
OUT.csv: date, camera, speed as in the archive, false part, repaired speed (m/s)."""
import sys,csv,numpy as np
from measure import cols,fl
from sky import earth,berv
C=cols(sys.argv[1]); pa,pd=float(sys.argv[3])/1000,float(sys.argv[4])/1000
I=[i for i in range(len(C['rjd'])) if C['instrument_name'][i].startswith('CORALIE') and C['is_latest_drs'][i] and C['rv_extraction_method'][i]=='CCF' and (C['version_major'][i],C['version_minor'][i],C['version_patch'][i])==(3,3,12) and np.isfinite([fl(C[k][i]) for k in('rjd','rv','cal_berv')]).all()]
t,v,b=(np.array([fl(C[k][i]) for i in I]) for k in('rjd','rv','cal_berv')); ra,de=C['ra_deg'][I[0]],C['dec_deg'][I[0]]; V,y=earth(t,ra,de); false=1000*(b-berv(V,y,ra,de,pa,pd))
w=csv.writer(open(sys.argv[2],'w')); w.writerow(['date_minus_2400000','camera','speed_archive','false_part','speed_repaired']); w.writerows([('%.6f'%a,C['instrument_name'][i],'%.2f'%c,'%.2f'%d,'%.2f'%(c-d)) for a,i,c,d in zip(t,I,v,false)])
print(len(I),'speeds; false part from %.0f to %.0f m/s'%(false.min(),false.max()))
