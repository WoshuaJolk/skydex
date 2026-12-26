import pandas as pd,numpy as np
A=pd.read_csv('windows.csv',dtype={'n':str});C=pd.read_csv('calib.csv');c=C[C.nights.between(3,4)].q;print('3-4 nights: share below .7 of the true depth %.3f, below .5 %.3f, above 1.3 %.3f'%((c<.7).mean(),(c<.5).mean(),(c>1.3).mean()))
c=C[C.nights>=4].q;print('4+ nights: N %d below .5 %.3f below .7 %.3f above 1.3 %.3f'%(len(c),(c<.5).mean(),(c<.7).mean(),(c>1.3).mean()))
B=A[(A.nights_tess>=4)&(A.tess>.2)].copy();O=[]
for w,ref in(('pre','first'),('post','last')):
    q=B[(B['nights_'+w]>=4)&(B[ref]>2)].copy();q['r']=q[w+'_s']/q[ref];q['er']=np.hypot(q['e_'+w+'_s']/q[ref],.1);q['w']=q.er**-2
    g=q.groupby('n').apply(lambda d:pd.Series(dict(r=(d.r*d.w).sum()/d.w.sum(),er=d.w.sum()**-.5,ne=len(d),nights=d['nights_'+w].sum(),year=d['y_'+w].mean())),include_groups=False);g['z']=(g.r-1)/g.er
    k=B.drop_duplicates('n').set_index('n');g['kind']=['grow' if k.loc[n,'last']>k.loc[n,'first']*1.05 else 'fade' for n in g.index];g['list']=['21' if n[0]=='P' else '74' for n in g.index];g['change']=[k.loc[n,'change'] for n in g.index]
    print('\n####',w,len(g));print(g[g.list=='74'].groupby('kind').apply(lambda d:pd.Series(dict(N=len(d),deeper=(d.z>2).sum(),shallower=(d.z<-2).sum(),same=(abs(d.z)<=2).sum(),median=d.r.median())),include_groups=False));print(g[abs(g.z)>2].round(2).sort_values('z').to_string())
    g.to_csv(f'tally_{w}.csv')
