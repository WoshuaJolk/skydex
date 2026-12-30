"""Old proper motions against Gaia DR4 for normal stars around ours"""
import csv,numpy as np
G=[r for r in csv.DictReader(open('field.csv')) if r['ruwe'] and float(r['ruwe'])<1.15 and r['pmra']];ga=np.array([[float(r[k]) for k in('ra','dec','pmra','pmdec','phot_g_mean_mag','bp_rp')] for r in G if r['bp_rp']])
c0=np.cos(np.radians(-69.42687));P0=(291.62481,-69.42687)
def cal(f,cols,lab):
    T=[l.rstrip('\n').split('\t') for l in open(f) if l.strip()];h=T[0];o=[]
    for r in T[3:]:
        try:v=[float(r[h.index(k)]) for k in cols]
        except ValueError:continue
        dt=17.5;d=np.hypot((ga[:,0]-ga[:,2]*dt/3.6e6/np.cos(np.radians(ga[:,1]))-v[0])*np.cos(np.radians(v[1])),ga[:,1]-ga[:,3]*dt/3.6e6-v[1])*3600;j=d.argmin()
        if d[j]<.6:o.append([*(np.array(v[2:4])-ga[j,2:4]),v[4],v[5],ga[j,4],ga[j,5],np.hypot((v[0]-P0[0])*c0,v[1]-P0[1]),v[6]])
    o=np.array(o);O=o[(abs(o[:,0])<15)&(abs(o[:,1])<15)];s=lambda x:(np.percentile(x,84)-np.percentile(x,16))/2;out=None
    for n,m in(('all',O[:,0]<99),('G 12.2-13.0',abs(O[:,4]-12.6)<.4),('and within 0.6 deg',(abs(O[:,4]-12.6)<.4)&(O[:,6]<.6)),('and similar colour',(abs(O[:,4]-12.6)<.4)&(abs(O[:,5]-.807)<.12)),('and own errors like ours',(abs(O[:,4]-12.6)<.4)&(O[:,2]<=(1.05 if lab=='UCAC5' else 1.4))&(O[:,3]<=(1.05 if lab=='UCAC5' else 1.4)))):
        x=O[m];r=(np.median(x[:,0]),s(x[:,0]),np.median(x[:,1]),s(x[:,1]));print('%s %-26s %4d stars: old minus Gaia RA %+.2f scatter %.2f, Dec %+.2f scatter %.2f'%(lab,n,len(x),*r));out=r
    return out
U=cal('ucac.tsv',('RAJ2000','DEJ2000','pmRA','pmDE','e_pmRA','e_pmDE','EPucac'),'UCAC5')
sp=open('spm.tsv').read();S=cal('spm.tsv',('RAJ2000','DEJ2000','pmRA','pmDE','e_pmRA','e_pmDE','Ep1'),'SPM4')
