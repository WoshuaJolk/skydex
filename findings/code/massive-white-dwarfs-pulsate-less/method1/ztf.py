# ztf.py: Q3, the same measurement in ZTF (light curves from the SNAD mirror). Out: ztf.parquet and widths
import os,sys,json,glob,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__))+'/'; U='DATA/'; sys.path.insert(0,U); from ztflib import load
from scipy.stats import norm
if not os.path.exists(H+'ztf.parquet'):
    R=[]; TR=.10; q=norm.ppf(1-TR/2); fac=1-2*q*norm.pdf(q)/(1-TR)
    for f in glob.glob(U+'ztf/[0-9]*.json'):
        i=int(os.path.basename(f)[:-5]); 
        try: D=load(i,U+'ztf/')
        except Exception: continue
        r=[i]
        for b in 'gr':
            x=D[D.f==b]
            if len(x)<40: r+=[np.nan,np.nan,0]; continue
            # difference from the median of the same light curve within +-30 d would remove slow drifts; here: neighbouring points less than 6 d apart, as in Gaia (white differences)
            a=x.sort_values(['oid','mjd']); dt=a.mjd.diff().values; same=(a.oid.values[1:]==a.oid.values[:-1])&(dt[1:]<6)&(dt[1:]>.005); y=(np.diff(a.mag.values)[same])**2/2
            if len(y)<30: r+=[np.nan,np.nan,0]; continue
            k=int(np.ceil(len(y)*(1-TR))); r+=[np.sort(y)[:k].mean()/fac,a.mag.median(),len(y)]
        R.append(r)
    pd.DataFrame(R,columns=['source_id','vg','mg','ng','vr','mr','nr']).to_parquet(H+'ztf.parquet')
z=pd.read_parquet(H+'ztf.parquet'); d=pd.read_parquet(H+'work2.parquet').merge(z,on='source_id'); d=d[d.DA&(d.ruwe<1.4)]; print('ZTF stars',len(d))
h=d.teff_H.between(13300,17100)
for b in 'gr':
    ok=h&(d['n'+b]>60)&np.isfinite(d['v'+b]); e=np.array([13,14.5,15.3,15.8,16.2,16.5,16.8,17.1,17.4,17.7,18.2]); gm=[];lv=[];sc=[]
    for lo,hi in zip(e[:-1],e[1:]):
        s=ok&d['m'+b].between(lo,hi)
        if s.sum()<12: continue
        v=d['v'+b][s]; gm.append(d['m'+b][s].median()); lv.append(np.median(np.log(v))); sc.append((np.percentile(np.log(v),84)-np.median(np.log(v))))
    d['n2'+b]=np.exp(np.interp(d['m'+b],gm,lv)); ex=(d['v'+b]-d['n2'+b])*1e6; d['az'+b]=np.where(d['n'+b]>60,np.sign(ex)*np.sqrt(np.abs(ex)),np.nan); d['sc'+b]=np.interp(d['m'+b],gm,sc); d['zz'+b]=np.log(d['v'+b]/d['n2'+b])/d['sc'+b]
    print(b,'noise (mmag) at mag',[(round(m,1),round(1000*np.exp(l/2),1),round(s,2)) for m,l,s in zip(gm,lv,sc)])
d.to_parquet(H+'zwork.parquet')
from scipy.stats import spearmanr
s=d.puls&np.isfinite(d.azg); print('pulsating in Gaia with ZTF g:',s.sum(),'rank correlation of strengths',spearmanr(d.ag[s],d.azg[s]).statistic.round(2),'median ZTF g / Gaia G strength',np.median(d.azg[s]/d.ag[s]).round(2),' ZTF g >=12 mmag:',(d.azg[s]>=12).mean().round(2)); 
n=(d.ag<5)&d.teff_H.between(10500,12500)&np.isfinite(d.azg)&(d.g_med<17.5); print('strip temperature but quiet in Gaia (<5 mmag, G<17.5):',n.sum(),'median ZTF',d.azg[n].median().round(1),' >=12:',(d.azg[n]>=12).mean().round(2))
TB=np.arange(10000,12501,500)
for am in (12,15,20,30):
  for lab,x in (('all G<17.85',d[d.g_med<17.85]),):
    y=(x.azg>=am)&(x.zzg>2.5); x=x[np.isfinite(x.azg)]; y=y[x.index]; o=[]; 
    for a,b in ((.45,.55),(.55,.65),(.65,.7),(.7,.95),(.95,1.3)):
        q=x.mass_H.between(a,b); fo=y[q&x.teff_H.between(13300,17100)]; fp=(fo.sum()+.3)/(len(fo)+.6); w=v=0;N0=0
        for t0,t1 in zip(TB[:-1],TB[1:]): c=q&(x.teff_H>=t0)&(x.teff_H<t1); N=max(c.sum(),1); N0+=N; Y=y[c].sum(); p=(Y+.5)/(N+1); w+=500*(Y/N-fp); v+=500**2*p*(1-p)/N
        o.append((w,np.sqrt(v+2500**2*fp/(len(fo)+1)),N0,fp))
    print(f'ZTF g >= {am} mmag, {lab}: '+' '.join(f'{w:4.0f}+-{e:3.0f}(n{n},off {100*f:.0f}%)' for w,e,n,f in o)+f'  ratio .70-.95/.55-.65 {o[3][0]/o[1][0]:.2f}+-{abs(o[3][0]/o[1][0])*np.hypot(o[3][1]/o[3][0],o[1][1]/o[1][0]):.2f}')
