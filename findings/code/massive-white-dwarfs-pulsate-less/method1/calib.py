# calib.py: instrumental noise from comparison stars -> excess rms a (mmag) in G, BP, RP and the pulsating flag. In: meas.parquet, stars.parquet. Out: work.parquet
import os,numpy as np,pandas as pd,hashlib
H=os.path.dirname(os.path.abspath(__file__))+'/'
d=pd.read_parquet(H+'stars.parquet').merge(pd.read_parquet(H+'meas.parquet'),on='source_id')
l=np.radians(d.ra);b=np.radians(d.dec); d['gb']=np.degrees(np.arcsin(np.sin(b)*np.sin(np.radians(27.12825))+np.cos(b)*np.cos(np.radians(27.12825))*np.cos(l-np.radians(192.85948))))
d['north']=d.gb>0
t=d.mwdd_type.fillna('').str.replace(r'[:?]','',regex=True).str.strip()
puredA=t.str.fullmatch(r'DA(\d+(\.\d+)?)?'); magA=t.str.contains(r'^DA.*[HP]')&~t.str.contains(r'\+')
other=t.ne('')&~puredA&~magA
d['spDA']=puredA; d['mag']=magA
d['DA']=((d.PDA>=.9)&~other&~magA)|(puredA&~(d.PDA<.5))   # DA sample: Gaia-spectra P(DA)>=0.9 or a plain DA type, never a known other type, magnetic stars set apart
d['clean']=(d.ruwe<1.4)&(d.Dg>=12)&(d.g_med<18.5)
hot=d.teff_H.between(13500,20000); cool=d.teff_H.between(7000,9500); d['cmp']=d.clean&(hot|cool)&d.DA&(d.mass_H.between(.45,1.3))
h=d.source_id.map(lambda s:int(hashlib.sha1(str(s).encode()).hexdigest()[:6],16)%2); d['calhalf']=h==0
G=np.array([13.5,14.5,15,15.5,16,16.35,16.7,17,17.25,17.5,17.75,18.0,18.25,18.5])
for b in ('g','bp','rp'):
    r=d['W'+b]; c=d.cmp&d.calhalf&np.isfinite(r); gm=[];k=[];w=[]
    for lo,hi in zip(G[:-1],G[1:]):
        q=c&d.g_med.between(lo,hi)
        if q.sum()<8: continue
        x=r[q]; gm.append(d.g_med[q].median()); k.append(np.median(x)); w.append(np.percentile(x,84.1)/np.median(x)-1)
        if b=='g': 
            hh=q&hot; cc=q&cool; print(f'{b} G{lo:.2f}-{hi:.2f} n{q.sum():5d} k={k[-1]:.3f} hot {np.median(r[hh]) if hh.any() else np.nan:.3f} cool {np.median(r[cc]) if cc.any() else np.nan:.3f}  typical noise {1000*np.sqrt(np.median(d["E2"+b][q])*k[-1]):.2f} mmag  dof {d["D"+b][q].median():.0f}')
    d['s2'+b]=np.interp(d.g_med,gm,k)*d['E2'+b]; d['S2'+b]=d['W'+b]*d['E2'+b]; ex=(d['S2'+b]-d['s2'+b])*1e6; d['A2'+b]=ex; d['a'+b]=np.sign(ex)*np.sqrt(np.abs(ex))
    d['z'+b]=d['S2'+b]/d['s2'+b]
# threshold on z: 1 in 100 of comparison stars (calibration half), as a function of dof and G
c=d[d.cmp&d.calhalf]; from scipy.stats import chi2
d['lz']=np.log(d.zg)*np.sqrt(d.Dg/2); c=d[d.cmp&d.calhalf]; bins=[13,16,17,17.5,18,18.5]; thr=[np.percentile(c.lz[c.g_med.between(a,b)],99.0) for a,b in zip(bins[:-1],bins[1:])]; print('thresholds of ln(z)*sqrt(dof/2)',np.round(thr,2),' (pure chi2 would give about 2.7)')
d['thr']=np.select([d.g_med.between(a,b) for a,b in zip(bins[:-1],bins[1:])],thr,np.nan)
d['sig']=d.lz>3; d['puls']=d.sig&(d.ag>=10)
v=d[d.cmp&~d.calhalf]; print('C2 false flags, other half: hot %d of %d = %.2f%%, cool %d of %d = %.2f%%'%(v.puls[v.teff_H>13000].sum(),(v.teff_H>13000).sum(),100*v.puls[v.teff_H>13000].mean(),v.puls[v.teff_H<13000].sum(),(v.teff_H<13000).sum(),100*v.puls[v.teff_H<13000].mean()))
# smallest rms that would be flagged (completeness)
d['amin']=1000*np.sqrt(d.s2g*(np.exp(d.thr*np.sqrt(2/d.Dg))-1)); print(d[d.clean].groupby(pd.cut(d.g_med,[13,15,16,16.5,17,17.5,18,18.5])).amin.describe(percentiles=[.5,.9])[['count','50%','90%']])
d.to_parquet(H+'deep/work.parquet'); print(len(d),'clean',d.clean.sum(),'DA clean',(d.clean&d.DA).sum(),'mag',(d.clean&d.mag).sum())
