# FASHI DR2: does an area of exactly 3.5 x 3.5 arcminutes (columns ell_maj, ell_min) mark the entries that were extracted at the place of a known galaxy?
import pandas as pd,numpy as np
from scipy.spatial import cKDTree
F=pd.read_csv('fashi_dr2.csv',low_memory=False)
H=pd.read_csv('hecate.csv',low_memory=False)
c={x.lower():x for x in H.columns}; ra=next(c[x] for x in('ra','raj2000','_ra') if x in c); de=next(c[x] for x in('dec','dej2000','de','_de') if x in c)
H=H[H[ra].notna()&H[de].notna()]
def v(a,d): a,d=np.radians(a),np.radians(d); return np.c_[np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]
t=cKDTree(v(H[ra].values,H[de].values)); s,_=t.query(v(F.ra.values,F.dec.values)); s=2*np.degrees(np.arcsin(s/2))*3600
b=(F.ell_maj==3.5)&(F.ell_min==3.5)
print(len(F),'entries;',len(H),'HECATE galaxies; area 3.5x3.5:',b.sum(),round(b.mean(),3),'; pa==0 among them',round((F.ell_pa[b]==0).mean(),3))
for n,m in(('3.5x3.5',b),('others',~b)):
    x=s[m]; print(n,'HECATE galaxy within 2":',(x<2).sum(),' within 3 arcmin:',(x<180).sum(),' share of those within 2":',round((x<2).sum()/(x<180).sum(),3),' median offset of those (arcsec):',round(np.median(x[x<180]),1))
for M in(3.3,3.4,3.5,3.6,3.7): print(M,((F.ell_maj==M)&(F.ell_min==M)).sum())
print('by speed, share of 3.5x3.5:',F.assign(b=b).groupby(pd.cut(F.v_opt,[0,1000,2000,5000,10000,15000,20000,30000])).b.agg(['mean','size']).round(3).to_string())
n=F.v_opt.between(200,2500)&(F.W_50<=45); print('near and narrow (200-2500 km/s, W50<=45):',n.sum(),'of them 3.5x3.5:',(n&b).sum())
n2=lambda M:(n&(F.ell_maj==M)&(F.ell_min==M)).sum(); print('near and narrow at 3.3 to 3.7:',[n2(M) for M in(3.3,3.4,3.5,3.6,3.7)])
r=F.ell_maj==F.ell_min; print('round areas:',r.sum()); print('expected at 3.5 from 3.4 and 3.6:',(((F.ell_maj==3.4)&r).sum()+((F.ell_maj==3.6)&r).sum())/2)
print('of the 60 dwarfs:'); D=pd.read_csv('dwarfs.csv'); m=D.merge(F.assign(fast_name='FASHI '+F['name'])[['fast_name','ell_maj','ell_min','ra','dec']],on='fast_name',suffixes=('','_f')); g=(m.ell_maj==3.5)&(m.ell_min==3.5); o=np.hypot((m.ra-m.ra_f)*np.cos(np.radians(m.dec)),m.dec-m.dec_f)*3600; print(len(m),'with this area',g.sum(),'within 2 arcsec',(o<2).sum(),'both',(g&(o<2)).sum())
# Wentao Li's list of the entries within 1 arcsecond of a DESI or SDSS galaxy (24 December 2026, made without looking at this area) and the entries at the exact place of an ALFALFA signal. Both files are public on Skydex: near_optical_ids.csv in the follow-up wallaby-offset-test, exact.csv in the entry fashi-alfalfa-position-dependence
for name,file,col in(('entries near a galaxy (Li)','../../followups/fashi-alfalfa-position-dependence/code/wallaby-offset-test/near_optical_ids.csv','fid'),('entries at the place of an ALFALFA signal (Li)','../fashi-alfalfa-position-dependence/exact.csv','FASHI_DR2')):
    i=F.fashi_id.isin(pd.read_csv(file)[col]); print(name,i.sum(),'with 3.5x3.5:',(i&b).sum(),'%.1f%%'%(100*(i&b).sum()/i.sum()),'; all others',(~i).sum(),'with 3.5x3.5:',(~i&b).sum(),'%.1f%%'%(100*(~i&b).sum()/(~i).sum()))
# how the 60 dwarfs are linked: how many were probably looked for at that galaxy, how many signals are weak
m['at']=g&(o<2); m['weak']=m.radio_signal<10; print(m.groupby('how')[['at','weak']].agg(['sum','size']).to_string()); print('signals below 10 times the noise:',m.weak.sum(),'weakest',m.radio_signal.min())
# the search at known galaxies could only work where DESI and SDSS have galaxies: far from the band of the Milky Way
a,d=np.radians(F.ra),np.radians(F.dec); gb=np.degrees(np.arcsin(np.sin(d)*np.sin(np.radians(27.12825))+np.cos(d)*np.cos(np.radians(27.12825))*np.cos(a-np.radians(192.85948)))); k=pd.cut(abs(gb),[0,10,20,30,45,90])
print('share in percent by distance from the band of the Milky Way (degrees):'); print(pd.DataFrame({'entries':F.groupby(k).size(),**{'%.1f'%M:(100*((F.ell_maj==M)&r).groupby(k).mean()).round(1) for M in(3.3,3.4,3.5,3.6,3.7)}}).to_string())
