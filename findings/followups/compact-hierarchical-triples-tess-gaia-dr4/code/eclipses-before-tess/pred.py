from model import *
d=pd.concat([asas3(),asn()]).sort_values('t').reset_index(drop=True)
for b in('PRO_gt90','RET_gt90'):
    rc,o,f=ev(S[b]['map_polished']['theta'],d.t,d.b,int(b[:3]=='RET'));print(b,'rc',rc,'logp here',round(o[0],2),'published',round(S[b]['map_polished']['logp'],2));d[b]=-2.5*np.log10(f)
d['yr']=2000+(d.t-2451544.5)/365.25;d.to_csv('pred.csv',index=False)
for s,g in d.groupby('src'):
    sc=(g.dm.quantile(.84)-g.dm.quantile(.16))/2;print(s,len(g),'%.1f-%.1f'%(g.yr.min(),g.yr.max()),'scatter %.3f'%sc)
    for b in('PRO_gt90','RET_gt90'):
        i=g[b]>.08;print('  ',b,'in eclipse',i.sum(),'chi2 no-eclipse',round(((g.dm/sc).clip(-20,20)**2)[i].sum()),'chi2 model',round((((g.dm-g[b])/sc)**2)[i].sum()))
g=d[(d.src=='ASAS-3')&((d.PRO_gt90>.05)|(d.dm>.2))];print(g[['t','yr','dm','err','PRO_gt90','RET_gt90']].round(3).to_string())
