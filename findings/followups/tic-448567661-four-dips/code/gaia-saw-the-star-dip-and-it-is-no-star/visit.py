"""Is the Gaia visit of July 2019 good? The same visit for stars of similar brightness, and how often such a low value happens"""
import pandas as pd,numpy as np,glob
T0,P=4101.6425,41.2845
def rd(i):
    d=pd.read_csv(f'ep/{i}.csv');d['t']=d.mjd-56999.5
    for b in('g','bp','rp'):m=d[b+'_flux'].median();d['e'+b]=d[b+'_flux_error']/m;d[b]=d[b+'_flux']/m
    return d
tg=rd('5846221006993914240');s=1.48*np.median(abs(tg.g-1));print('target: %d visits, scatter G %.5f; visit %s'%(len(tg),s,tg[abs(tg.t-1665.747)<.01][['t','g','eg','bp','ebp','rp','erp','g_n_obs']].round(5).values.tolist()))
A={}
for i in open('ball.txt').read().split():
    try:d=rd(i)
    except Exception:continue
    if len(d)>=40:
        q=1.48*np.nanmedian(abs(d.g-1))
        if q<=.0012:A[i]=d
print(len(A),'quiet comparison stars (scatter 0.12% or less), G',sorted(round(25.6874-2.5*np.log10(pd.read_csv(f'ep/{i}.csv').g_flux.median())+.0,1) for i in A))
for tt in(1665.7474,1665.9236,220.9075,220.9815):
    for b in('g','bp','rp'):
        v=np.array([d[b][abs(d.t-tt)<.02].iloc[0]-1 for d in A.values() if (abs(d.t-tt)<.02).any()]);v=v[np.isfinite(v)]
        x=tg[b][abs(tg.t-tt)<.003].iloc[0]-1;print('visit %.2f %-2s: target %+.2f per mille; %d comparison stars middle %+.2f, scatter %.2f, lowest %+.2f'%(tt,b,1e3*x,len(v),1e3*np.median(v),1.48e3*np.median(abs(v-np.median(v))),1e3*v.min()))
# how often is a good visit of a quiet star this low? A visit is called bad when 20% or more of the stars are 0.2% low
al=pd.concat([d.assign(i=i,k=(d.t*20).round()) for i,d in A.items()]);bad=al.groupby('k').g.apply(lambda v:(v<.998).mean());n=al.groupby('k').g.size();al['bad']=al.k.map(bad);u=al[(al.eg<.001)&(al.bad<.2)];lo=u[u.g<.9972];print('good visits of quiet stars: %d, of them 0.28%% or more low: %d (%.2f%%), from %d stars'%(len(u),len(lo),100*len(lo)/len(u),lo.i.nunique()));print(lo[['i','t','g','eg']].round(4).to_string())
k=(tg.t*20).round();print('target: low visits',[(round(t,2),round(g,4),round(bad.get(q,np.nan),2)) for t,g,q in zip(tg.t,tg.g,k) if g<.9985])
h=(tg.t-T0)/P;h=(h-h.round())*P*24;print('target visits within 6 h of the 41.28 d clock',[(round(t,2),round(x,1),round(g,4)) for t,x,g in zip(tg.t,h,tg.g) if abs(x)<9])
