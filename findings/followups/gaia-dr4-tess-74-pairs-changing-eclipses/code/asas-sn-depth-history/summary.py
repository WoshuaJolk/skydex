"""The counts of the report, from the tables next to this script."""
import pandas as pd
R=pd.read_csv('control.csv',dtype={'n':str});R=R[R.nights>=4]
for nm,q in(('74 list',R[~R.n.str.startswith('P')]),('21 list',R[R.n.str.startswith('P')])):
    g=q.groupby('n')[['true_gain','reversed_gain']].sum();print(nm,'testable',len(g),'| TESS history beats constant depth (gain > 9):',(g.true_gain>9).sum(),'| same history run backwards:',(g.reversed_gain>9).sum(),'| true better than backwards:',(g.true_gain>g.reversed_gain).sum())
    print('   gain below 9:',', '.join('%s (%.0f)'%(n,v) for n,v in g.true_gain.items() if v<=9))
C=pd.read_csv('calib.csv');C['q']=C.got/C.true;C['nights_']=pd.cut(C.nights,[1,2,3,4,99],labels=['2','3','4','5+'])
print('\nseason depth / known TESS depth, by number of eclipse nights');print(C.groupby('nights_',observed=True).q.agg(seasons='size',median='median',below_half=lambda v:(v<.5).mean(),below_fifth=lambda v:(v<.2).mean()).round(3).to_string())
W=pd.read_csv('windows.csv',dtype={'n':str})
print('\nafter the last TESS season (depth in TESS units)');print(W[W.n.isin(['46','51','54','56','21'])][['n','eclipse','y_last','last','y_post','nights_post','post_s','e_post_s']].round(2).to_string(index=False))
print('\nbefore the first TESS season');print(W[W.n.isin(['51','9','70','60','48','43','17','7'])][['n','eclipse','y_first','first','y_pre','nights_pre','pre_s','e_pre_s']].round(2).to_string(index=False))
