# one row per star: pair scatter statistics
import pandas as pd,numpy as np
t=pd.read_pickle('tmp/transits.pkl'); s=pd.read_parquet('tmp/sample.parquet')
t=t[t.g_flux.notna()&(t.g_flux>0)&(t.g_n_obs>=7)&(t.g_flux_error>0)].sort_values(['source_id','t'])
# drop transits with an unusual processing word (keep the common one and those with missing BP/RP): share printed
sid=t.source_id.values; tt=t.t.values; mag=-2.5*np.log10(t.g_flux.values.astype(float)); fe=1.0857*(t.g_flux_error/t.g_flux).values
# transits with an internal error over 4 times the star's median are bad measurements (cosmic ray, neighbour)
med=pd.Series(fe).groupby(sid).transform('median').values; ok=fe<4*med
print('dropped for internal error',(~ok).mean()); sid,tt,mag,fe=sid[ok],tt[ok],mag[ok],fe[ok]
gap=np.diff(tt); same=np.diff(sid)==0; h=np.histogram(gap[same&(gap<0.6)]*24,bins=np.arange(0,14,.5)); print('gap hours',dict(zip(h[1][:-1],h[0])))
use=np.zeros(len(tt),bool); I=[]
g2=(same&(gap<0.2)); i=0; n=len(tt)
while i<n-1:
    if g2[i]: I.append(i); i+=2
    else: i+=1
I=np.array(I); d=mag[I]-mag[I+1]; ps=sid[I]; pe2=(fe[I]**2+fe[I+1]**2)/2
P=pd.DataFrame(dict(source_id=ps,d=d,pe2=pe2,t=tt[I])); P.to_pickle('tmp/pairs.pkl'); print('pairs',len(P))
P['a']=P.d.abs(); P=P.sort_values(['source_id','a']); g=P.groupby('source_id')
r=pd.DataFrame(dict(n=g.size(),s2all=g.d.apply(lambda x:np.mean(x**2)/2),s2=g.d.apply(lambda x:np.mean(np.sort(x**2)[:-1])/2 if len(x)>1 else np.nan),
  mad=g.a.median()/0.6745/np.sqrt(2),int2=g.pe2.median())).reset_index()
o=s.merge(r,on='source_id',how='left',validate='1:1'); print('stars',len(s),'with pairs',o.n.notna().sum(),'n>=12',(o.n>=12).sum()); print(o.n.describe())
o.to_parquet('tmp/stars.parquet')
