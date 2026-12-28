"""Does the detection limit fake a grey slope? Made-up nights with a known dg/dr, noise and the real limits go through the same slope fit"""
import json,re,numpy as np,pandas as pd
src=open('fin.py').read();exec(src[src.index('from scipy.optimize'):src.index("s=slope(")]);rng=np.random.default_rng(5)
d=json.load(open('al.json'));D=pd.DataFrame([dict(mjd=x['mjd'],b=x['fid'],m=x['magpsf'],e=x['sigmapsf'],lim=x.get('diffmaglim')) for x in d['detections']]).drop_duplicates(['mjd','b']);N=pd.DataFrame(d['non_detections'])[['mjd','fid','diffmaglim']].rename(columns=dict(fid='b',diffmaglim='lim'))
print('detections with a limit: %d of %d'%(D.lim.notna().sum(),len(D)));A=pd.concat([D,N[N.mjd>58955]]).sort_values('mjd');A['k']=A.mjd//20;A['lim']=A.lim.astype(float)
for b in(1,2):x=A[A.b==b];g=x[x.m.notna()];print('band',b,'epochs',len(x),'detected %.2f'%x.m.notna().mean(),'median limit %.2f'%x.lim.median(),'limit minus magnitude at detections: 5%% %.2f median %.2f'%tuple((g.lim-g.m).quantile([.05,.5])))
for lm in(20,20.4,20.8):x=A[(A.b==1)&A.lim.between(lm-.2,lm+.2)];print('  g limit %.1f: %d epochs, detected %.2f'%(lm,len(x),x.m.notna().mean()))
rm=D[D.b==2].groupby(D.mjd//20).m.median();A['r0']=A.k.map(rm);A=A[A.r0.notna()].copy();r0=rm.median();sm=lambda v:v
def fit(q):
    a=q.groupby(['k','b']).m.agg(['median','size']).reset_index();a['e']=np.where(a.b==2,.13,.19)*1.25/a['size']**.5;R,G=[a[(a.b==b)&(a['size']>=3)].set_index('k') for b in(2,1)];i=R.index.intersection(G.index);return slope(R['median'][i].values,G['median'][i].values,R.e[i].values,G.e[i].values)
print('real data %.2f'%fit(D.assign(k=D.mjd//20)))
sg=.2171/.2171
for st in(.7,.9,1.,1.1,1.2,1.35):
    o=[];h=[]
    for _ in range(40):
        q=A.copy();t=np.where(q.b==2,q.r0,20.08+st*(q.r0-r0));fl=10**(-.4*t);sig=10**(-.4*q.lim)/5
        fo=fl+rng.normal(0,1,len(q))*sig;q['m']=np.where(fo>5*sig*.8,-2.5*np.log10(np.clip(fo,1e-30,None)),np.nan);q=q.dropna(subset=['m']);o.append(fit(q));h.append((q.b==1).sum())
    print('put in dg/dr %.2f -> measured %.2f +- %.2f (g detections %d)'%(st,np.mean(o),np.std(o),np.mean(h)))
