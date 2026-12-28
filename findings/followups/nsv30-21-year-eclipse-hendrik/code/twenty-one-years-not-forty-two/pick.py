import pandas as pd,numpy as np,io
L=[l for l in open('nsvs_all.tsv') if l[0]!='#' and l.strip()];h=L[0].strip('\n').split('\t');d=pd.DataFrame([l.strip('\n').split('\t') for l in L[3:]],columns=h)
for c in('RAJ2000','DEJ2000','Rmag','Per','Amp','Ksmag'):d[c]=pd.to_numeric(d[c],errors='coerce')
d.to_csv('nsvs_all.csv',index=False);print(len(d));me=d[d.NSVS.str.contains('0006406')];print(me.to_string())
q=d[(d.Amp<.9)&d.Rmag.between(10.7,12.7)&((d.Rmag-d.Ksmag).between(4.3,6.6))];print(len(q));q=q.sample(150,random_state=1);q[['NSVS','RAJ2000','DEJ2000']].to_csv('cal.txt',sep=' ',index=False,header=False)
