"""How often would a single control star WITH a hidden companion look as quiet as the target? 'clean' = no Gaia DR3 sign of a binary (flags.csv)"""
import pandas as pd,os
F=pd.read_csv('flags.csv').set_index('APOGEE').flag
for f,g,m in(('pair_0','pair',('zin','zout')),('pair_8','pair',('zin','zout')),('vpair','pair',('stat',)),('hpair_0','grp',('znear',)),('hpair_8','grp',('znear',)),('hreal_0','grp',('znear',)),('hreal_8','grp',('znear',))):
    if not os.path.exists(f+'.csv'):continue
    d=pd.read_csv(f+'.csv');c=d[d[g]=='none'];t=c[c.set=='target'].iloc[0];d['q']=100*(d[list(m)]<=t[list(m)].astype(float)).all(axis=1);d['top']=d[list(m)].max(axis=1);d['clean']=d.id.map(F)==0
    n=d[(d[g]=='none')&(d.set=='control')];quiet=set(n[n.q>0].id);d['own']=d.id.isin(quiet)
    print('\n==',f,'target',t[list(m)].astype(float).round(1).to_dict(),'| nothing added, as quiet: %d of %d controls, %d of %d clean'%((n.q>0).sum(),len(n),(n[n.clean].q>0).sum(),n.clean.sum()))
    x=d[d[g]!='none'];k=x[x.set=='control'];a=pd.DataFrame({'all':k.groupby(g).q.mean(),'clean':k[k.clean].groupby(g).q.mean(),'n_clean':k[k.clean].groupby(g).size(),'quiet_without':k[k.own].groupby(g).q.mean(),'n_quiet':k[k.own].groupby(g).size(),'stars':k[k.own].groupby(g).id.nunique()});y=x[x.set=='target'].groupby(g).top;a['target_median']=y.median();a['target_min']=y.min();print(a.round(1).to_string())
