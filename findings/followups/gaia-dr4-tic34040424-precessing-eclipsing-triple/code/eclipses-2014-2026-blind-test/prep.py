"""Needs asassn_all.csv (ASAS-SN Sky Patrol V3, Gaia DR3 id 2334050846881528576) and asas3_raw.txt (ASAS-3, 235516-2751.7).
Clean the survey data: asassn.csv, asas3.csv. Each reading minus the median of the same camera within 20 days (other nights only)."""
import numpy as np,pandas as pd,os
H=os.path.dirname(os.path.abspath(__file__));d=pd.read_csv(H+'/asassn_all.csv',comment='#');print(len(d));print(d.groupby(['camera','band']).agg(n=('mag','size'),good=('quality',lambda v:(v==0).sum()),a=('bjd','min'),b=('bjd','max'),m=('mag','median')).round(3));print(d.quality.value_counts().head(8))
o=[]
for k,x in d[(d.detected==1)].groupby(['camera','field','band']):
    x=x.sort_values('bjd').copy();t,m,q=x.bjd.values,x.mag.values,x.quality.values==0;r=np.full(len(x),np.nan)
    for i in range(len(x)):
        j=(abs(t-t[i])<20)&(abs(t-t[i])>.6)&q
        if j.sum()>=6:r[i]=m[i]-np.median(m[j])
    x['r']=r;o.append(x)
o=pd.concat(o).dropna(subset=['r']);g=o[o.quality==0];s=g.groupby('camera').r.agg(lambda v:1.4826*np.median(abs(v-v.median())));print(s.round(4).to_dict());o['s']=np.hypot(o.camera.map(s),.004)
print(len(o),(o.quality==0).sum());o[o.quality==0][['bjd','r','s','camera','band']].round(4).to_csv(H+'/asassn.csv',index=False)
ds=0;w=[]
for l in open(H+'/asas3_raw.txt'):
    if l.startswith('#dataset'):ds=int(l.split('=')[1].split(';')[0])
    if l[0]=='#' or not l.strip():continue
    q=l.split();w.append([float(q[0])+2450000,float(q[1+0]),float(q[2]),q[11],ds])
w=pd.DataFrame(w,columns=['hjd','m2','m0','g','ds']);w=w[w.g.isin(['A','B'])&(w.m2<20)];w['r']=w.m2-w.groupby('ds').m2.transform('median');w=w[w.groupby('ds').m2.transform('size')>20];print('ASAS-3',len(w),'scatter',1.4826*np.median(abs(w.r)),w.hjd.min(),w.hjd.max());w.to_csv(H+'/asas3.csv',index=False)
